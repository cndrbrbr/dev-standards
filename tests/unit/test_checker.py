import importlib.util
import json
from pathlib import Path
from datetime import date
import tempfile
import unittest
SPEC=importlib.util.spec_from_file_location("checker",Path(__file__).resolve().parents[2]/"scripts/check-standards.py")
checker=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)
class CheckerTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.profile={"version":1,"stack":"python","runtime":"3.12","build_profile":"","paths":{k:f"alt/{k}.md" for k in checker.KEYS},"required_checks":["build","documentation"],"exceptions":[]}
        (self.root/"alt").mkdir()
        for k,path in self.profile["paths"].items():
            (self.root/path).write_text("# Document\ncontent")
        (self.root/self.profile["paths"]["architecture"]).write_text("\n".join(f"## {i}. Chapter" for i in range(1,13)))
        (self.root/self.profile["paths"]["adr"]).write_text("Proposed Kontext Entscheidung Alternativen Begründung Konsequenzen")
        self.today=date(2026,12,19)
    def errors(self):
        return checker.validate(self.root,self.profile,self.today)[0]
    def test_valid_alternate_paths(self): self.assertEqual(self.errors(),[])
    def test_missing_document(self):
        (self.root/self.profile["paths"]["admin"]).unlink()
        self.assertTrue(self.errors())
    def test_missing_arc42_chapter_with_extra_number(self):
        (self.root/self.profile["paths"]["architecture"]).write_text("\n".join(f"## {i}. Chapter" for i in range(2,14)))
        self.assertTrue(self.errors())
    def test_broken_link(self):
        (self.root/self.profile["paths"]["user"]).write_text("[broken](absent.md)")
        self.assertTrue(self.errors())
    def test_bad_adr(self):
        (self.root/self.profile["paths"]["adr"]).write_text("Proposed")
        self.assertTrue(self.errors())
    def test_exception_expired(self):
        self.profile["exceptions"]=[{"check":"admin","reason":"migration","owner":"owner","expires":"2026-12-18"}]
        self.assertTrue(self.errors())
    def test_valid_exception_visible(self):
        (self.root/self.profile["paths"]["admin"]).unlink()
        self.profile["exceptions"]=[{"check":"admin","reason":"migration","owner":"owner","expires":"2026-12-20"}]
        errors,warnings,checks=checker.validate(self.root,self.profile,self.today)
        self.assertEqual(errors,[]);self.assertTrue(warnings);self.assertEqual(checks["admin"],"waived")
    def test_unknown_field(self):
        self.profile["typo"]=True
        self.assertTrue(self.errors())
    def test_runtime_injection(self):
        self.profile["runtime"]="3.12; echo nope"
        self.assertTrue(self.errors())
    def test_path_escape(self):
        self.profile["paths"]["admin"]="../outside.md"
        self.assertTrue(self.errors())
    def test_symlink_escape(self):
        (self.root/"alt"/"escape.md").symlink_to("/etc/passwd")
        self.profile["paths"]["admin"]="alt/escape.md"
        self.assertTrue(self.errors())
    def test_mandatory_checks_cannot_be_removed(self):
        self.profile["required_checks"]=["documentation"]
        self.assertTrue(self.errors())
    def test_invalid_type(self):
        self.profile["stack"]=[]
        self.assertTrue(self.errors())
