import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from datetime import date
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[2]
# Shared with tests/integration/test_gate.py, which checks the workflow regex.
ALLOWED=("","mc-26.3","mc-26.4","release","a_b-1.0")
DENIED=("-x",".x","!x","a,b","a b","a/b","$(id)","a;b","a\nb","mc-26.3\n")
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
    def test_build_profile_names(self):
        self.profile.update(stack="java-maven",runtime="21")
        for value in ALLOWED:
            with self.subTest(allowed=value):
                self.profile["build_profile"]=value
                self.assertEqual(self.errors(),[])
        for value in DENIED:
            with self.subTest(denied=value):
                self.profile["build_profile"]=value
                self.assertTrue(self.errors())
    def run_checker(self,profile_text,results,documentation="success"):
        (self.root/"profile.json").write_text(profile_text)
        run=subprocess.run([sys.executable,str(ROOT/"scripts/check-standards.py"),"--root",str(self.root),"--profile","profile.json",
                            "--results",results,"--documentation-result",documentation],capture_output=True,text=True)
        return run.returncode,json.loads(run.stdout)
    def test_result_errors_are_not_reported_as_profile_errors(self):
        component={"id":"maven_a","stack":"java-maven","runtime":"25","runner":"ubuntu-latest","directory":".","test_mode":"surefire"}
        valid=json.dumps({"version":2,"components":[component],"paths":self.profile["paths"],"exceptions":[]})
        good='{"maven_a":"success"}'
        code,report=self.run_checker(valid,good)
        self.assertEqual((code,report["passed"],report["errors"]),(0,True,[]))
        unsuccessful="mandatory check not successful"
        mismatch="component result set differs from profile"
        for results,docs,message in [('{"maven_a":"failure"}',"success",unsuccessful),('{"maven_a":"skipped"}',"success",unsuccessful),
                                     (good,"failure",unsuccessful),(good,"missing",unsuccessful),("{}","success",mismatch),
                                     ('{"maven_a":"success","extra":"success"}',"success",mismatch),("[]","success",mismatch),
                                     ("not json","success","invalid results JSON"),
                                     ('{"maven_a":"failure","maven_a":"success"}',"success","invalid results JSON")]:
            with self.subTest(results=results,docs=docs):
                code,report=self.run_checker(valid,results,docs)
                self.assertEqual((code,report["passed"],report["errors"]),(1,False,[message]))
        for broken in ("not json",json.dumps(self.profile),json.dumps({"version":2})):
            with self.subTest(profile=broken[:20]):
                code,report=self.run_checker(broken,good)
                self.assertEqual((code,report["passed"],report["errors"]),(1,False,["unable to load valid profile"]))
