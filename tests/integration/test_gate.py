import json, os, pathlib, re, subprocess, unittest
from tests.unit.test_checker import ALLOWED, DENIED, checker
ROOT=pathlib.Path(__file__).resolve().parents[2]
class GateTest(unittest.TestCase):
    def test_gate_matrix(self):
        script=re.search(r"run: \|\n( +printf[^\n]*\n +\[\[[^\n]*)",(ROOT/".github/workflows/quality-gate.yml").read_text()).group(1)
        for build,docs,want in [("success","success",0),("failure","success",1),("success","skipped",1),("cancelled","success",1),("","success",1),("success","",1),("success","failure",1)]:
            with self.subTest(build=build,docs=docs):
                run=subprocess.run(["bash","-c",script],env={"BUILD":build,"DOCS":docs},capture_output=True)
                self.assertEqual(run.returncode,want)
    def test_pins_and_permissions(self):
        for path in (ROOT/".github/workflows").glob("*.yml"):
            content=path.read_text()
            self.assertIn("contents: read",content)
            self.assertNotIn("pull_request_target",content)
            self.assertNotIn("secrets: inherit",content)
            for ref in re.findall(r"uses: ([^\s]+)",content):
                if not ref.startswith("./"):
                    self.assertRegex(ref,r"@[0-9a-f]{40}$")
    def test_maven_profile_rule_is_identical_everywhere(self):
        workflow=(ROOT/".github/workflows/java-maven-ci.yml").read_text()
        line=re.search(r'^ +(\[\[ "\$PROFILE" =~ .* \]\])$',workflow,re.M).group(1)
        pattern=json.loads((ROOT/"profiles/schema.json").read_text())["properties"]["build_profile"]["pattern"]
        self.assertIn(f"=~ {pattern} ]]",line)
        self.assertEqual(f"^{checker.BUILD_PROFILE.pattern}$",pattern)
        # JSON Schema uses ECMAScript: "$" does not match before a final newline.
        schema=re.compile(pattern[:-1]+r"\Z")
        for values,want in ((ALLOWED,True),(DENIED,False)):
            for value in values:
                with self.subTest(value=value):
                    run=subprocess.run(["bash","-c",line],env={"PATH":os.environ["PATH"],"PROFILE":value},capture_output=True)
                    self.assertEqual((run.returncode==0,bool(schema.search(value)),bool(checker.BUILD_PROFILE.fullmatch(value))),(want,)*3)
    def test_dotted_profile_job_is_mandatory(self):
        ci=(ROOT/".github/workflows/ci.yml").read_text()
        self.assertIn("maven-profile: fixture-1.0",ci)
        gate=ci.split("\n  gate:\n",1)[1]
        self.assertRegex(gate,r"needs: \[[^\]]*\bmaven_dotted_profile\b")
        self.assertIn("needs.maven_dotted_profile.result == 'success'",gate)
        self.assertIn("<id>fixture-1.0</id>",(ROOT/"tests/fixtures/maven/pom.xml").read_text())
