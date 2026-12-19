import pathlib, re, subprocess, unittest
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
