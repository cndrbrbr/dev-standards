import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"scripts"))
from polyglot import expected_ids, load_json, require_results, safe_directory
class PolyglotTest(unittest.TestCase):
    def setUp(self):
        self.profile=json.loads((ROOT/"profiles/polyglot-example.json").read_text())
    def test_exact_results(self):
        ids=expected_ids(ROOT,self.profile)
        self.assertEqual(ids,{"bash","node","c","dotnet_linux","dotnet_windows","arduino","python","maven","browser","typescript"})
        good={i:"success" for i in ids}
        require_results(ids,good,"success")
        missing=dict(good)
        del missing["arduino"]
        for bad in [missing,dict(good,extra="success"),dict(good,node="skipped"),dict(good,node="cancelled"),dict(good,node="failure")]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                require_results(ids,bad,"success")
        with self.assertRaises(ValueError):
            require_results(ids,{i:"success" for i in ids},"skipped")
    def test_duplicate_json(self):
        with self.assertRaises(ValueError): load_json('{"bash":"success","bash":"failure"}')
    def test_invalid_component(self):
        for key,value in [("runtime","$(id)"),("runner","self-hosted"),("directory","../other"),("directory","/tmp"),("test_mode","eval"),("stack","unknown"),("id","documentation"),("id","node")]:
            p=copy.deepcopy(self.profile)
            p["components"][0][key]=value
            with self.subTest(key=key,value=value),self.assertRaises(ValueError): expected_ids(ROOT,p)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"link").symlink_to(ROOT,target_is_directory=True)
            with self.assertRaises(ValueError): safe_directory(root,"link")

class ReportTest(unittest.TestCase):
    def verify(self, workflow, content, expected):
        import re, subprocess, textwrap
        src=(ROOT/".github/workflows"/workflow).read_text()
        block=re.findall(r"python3? - [^\n]+ <<'PYCODE'\n(.*?)\n +PYCODE",src,re.S)[-1]
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"report"
            if workflow == "dotnet-ci.yml":
                p.mkdir()
                if content: (p/"test.trx").write_text(content)
            else: p.write_text(content)
            result=subprocess.run([sys.executable,"-c",textwrap.dedent(block),str(p)],capture_output=True)
            self.assertEqual(result.returncode == 0,expected,result.stderr.decode())
    def test_bats_report(self):
        for report,passed in [("1..1\nok 1 good\n",True),("1..0\n",False),("1..1\nok 1 bad # skip disabled\n",False),("1..1\nnot ok 1 bad\n",False),("",False)]:
            with self.subTest(report=report): self.verify("bash-ci.yml",report,passed)
    def test_node_report(self):
        positive="# Subtest: increments\n# tests 1\n# pass 1\n# fail 0\n# cancelled 0\n# skipped 0\n# todo 0\n"
        for report,passed in [(positive,True),(positive.replace("increments","empty.test.js"),False),(positive.replace("# skipped 0","# skipped 1"),False),(positive.replace("# tests 1","# tests 0"),False),(positive.replace("# fail 0","# fail 1"),False),("",False)]:
            with self.subTest(report=report): self.verify("javascript-ci.yml",report,passed)
    def test_c_report(self):
        for report,passed in [("<testsuite><testcase/></testsuite>",True),("<testsuite/>",False),("<testsuite><testcase><skipped/></testcase></testsuite>",False),("<testsuite><testcase><failure/></testcase></testsuite>",False),("",False)]:
            with self.subTest(report=report): self.verify("c-ci.yml",report,passed)
    def test_dotnet_report(self):
        positive='<TestRun xmlns="urn:trx"><Results><UnitTestResult outcome="Passed"/></Results><ResultSummary><Counters total="1" executed="1" passed="1" failed="0"/></ResultSummary></TestRun>'
        for report,passed in [(positive,True),(positive.replace('outcome="Passed"','outcome="NotExecuted"'),False),(positive.replace('executed="1"','executed="0"'),False),(positive.replace('failed="0"','failed="1"'),False),("",False)]:
            with self.subTest(report=report): self.verify("dotnet-ci.yml",report,passed)
    def test_arduino_report(self):
        for report,passed in [("<testsuite><testcase/></testsuite>",True),("<testsuite/>",False),("<testsuite><testcase><skipped/></testcase></testsuite>",False),("<testsuite><testcase><failure/></testcase></testsuite>",False),("",False)]:
            with self.subTest(report=report): self.verify("arduino-ci.yml",report,passed)
    def test_browser_report(self):
        positive='<pre id="standards-test-report">[{"name":"click","status":"passed"}]</pre>'
        for report,passed in [(positive,True),(positive.replace('passed','failed'),False),(positive.replace('passed','skipped'),False),('<pre id="standards-test-report">[]</pre>',False),(positive+positive,False),("",False)]:
            with self.subTest(report=report): self.verify("browser-ci.yml",report,passed)
