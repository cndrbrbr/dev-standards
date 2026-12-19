"""Run actual adapter shell steps on disposable fixture copies on hosted runners.

A failed negative expectation itself fails CI. Never used in production callers.
No fixture can set an expected-failure override on a reusable adapter.
"""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import yaml

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "tests/fixtures"
STEPS = {
    "bash": ("bash-ci.yml", "Syntax, lint and Bats tests"),
    "node": ("javascript-ci.yml", "Install, lint, build and test"),
    "typescript": ("javascript-ci.yml", "Install, lint, build and test"),
    "browser": ("browser-ci.yml", "Syntax and isolated browser tests"),
    "c": ("c-ci.yml", "Configure, build and test"),
    "dotnet": ("dotnet-ci.yml", "Restore, build and test"),
    "arduino": ("arduino-ci.yml", "Compile sketch without flashing and run host tests"),
}
def step_script(stack):
    filename, name = STEPS[stack]
    workflow = yaml.load((ROOT/".github/workflows"/filename).read_text(), Loader=yaml.BaseLoader)
    matches = [step["run"] for job in workflow["jobs"].values()
               for step in job["steps"] if step.get("name") == name]
    if len(matches) != 1:
        raise RuntimeError(f"Expected exactly one adapter step for {stack}")
    return matches[0]

def replace(root, path, old, new):
    p = root/path
    content = p.read_text()
    if old not in content:
        raise RuntimeError(f"Fixture changed: {path} lacks expected text {old!r}")
    p.write_text(content.replace(old, new, 1))

def mutation(root, stack, case):
    if stack == "bash":
        if case == "failure": replace(root, "tests/example.bats", '= 3', '= 4')
        elif case == "empty": (root/"tests/example.bats").write_text("#!/usr/bin/env bats\n")
        elif case == "skip": replace(root,"tests/example.bats","  run add_one 2",'  skip "negative fixture"\n  run add_one 2')
        elif case == "lint": (root/"bad.sh").write_text("#!/usr/bin/env bash\necho $UNQUOTED\n")
    elif stack in {"node", "typescript"}:
        ext = "ts" if stack == "typescript" else "js"
        path = f"example.test.{ext}"
        if case == "failure": replace(root,path,"addOne(2), 3","addOne(2), 4")
        elif case == "empty": (root/path).unlink()
        elif case == "empty_file": (root/path).write_text("// deliberately empty test file\n")
        elif case == "skip": replace(root,path,"test('increments'","test.skip('increments'")
        elif case == "lock": (root/"package-lock.json").unlink()
        elif case == "type": replace(root,"example.ts","=> n + 1",'=> "wrong"')
    elif stack == "browser":
        if case == "failure": replace(root,"tests/test.mjs","=== '3'","=== '4'")
        elif case == "empty": replace(root,"tests/test.mjs","JSON.stringify(result)","JSON.stringify([])")
        elif case == "skip": replace(root,"tests/test.mjs","'passed' : 'failed'","'skipped' : 'failed'")
        elif case == "lint": (root/"bad.mjs").write_text("debugger;\n")
    elif stack in {"c", "arduino"}:
        folder = Path("host-tests") if stack == "arduino" else Path(".")
        file = "host_test.cpp" if stack == "arduino" else "increment_test.c"
        if case == "failure": replace(root,folder/file,"== 3","== 4")
        elif case == "empty":
            p = root/folder/"CMakeLists.txt"
            p.write_text(re.sub(r"^add_test\(.*\)\s*$","",p.read_text(),flags=re.M))
        elif case == "skip":
            with (root/folder/"CMakeLists.txt").open("a") as out:
                out.write("\nset_tests_properties(increment PROPERTIES DISABLED TRUE)\n")
    elif stack == "dotnet":
        if case == "failure": replace(root,"IncrementTest.cs","Equal(3","Equal(4")
        elif case == "empty": replace(root,"IncrementTest.cs","    [Fact]\n","")
        elif case == "skip": replace(root,"IncrementTest.cs","[Fact]",'[Fact(Skip = "negative fixture")]')

MARKERS = {
    "bash": {"failure": r"not ok", "empty": r"No tests|1\.\.0|Missing, failed or skipped Bats tests", "skip": r"Missing, failed or skipped Bats tests|# skip", "lint": r"SC2086|SC2154"},
    "node": {"failure": r"not ok|AssertionError", "empty": r"Empty, failed or skipped Node tests", "skip": r"Empty, failed or skipped Node tests", "empty_file": r"Empty, failed or skipped Node tests", "lock": r"test -f package-lock\.json"},
    "typescript": {"failure": r"not ok|AssertionError", "empty": r"Empty, failed or skipped Node tests|Could not find|No tests", "skip": r"Empty, failed or skipped Node tests", "empty_file": r"Empty, failed or skipped Node tests", "type": r"TS2322"},
    "browser": {"failure": r"Invalid, failed or skipped browser test", "empty": r"No browser tests", "skip": r"Invalid, failed or skipped browser test", "lint": r"no-debugger"},
    "c": {"failure": r"0% tests passed|\(Failed\)", "empty": r"No tests were found", "skip": r"Empty, failed or skipped CTest suite|Not Run|No tests were found"},
    "arduino": {"failure": r"0% tests passed|\(Failed\)", "empty": r"No tests were found", "skip": r"Empty, failed or skipped host tests|Not Run|No tests were found"},
    "dotnet": {"failure": r"Failed|Assert.Equal", "empty": r"No TRX reports|Missing test results|No test is available", "skip": r"Empty, failed or skipped .NET tests|Missing test results"},
}
def run_case(stack, case):
    with tempfile.TemporaryDirectory(prefix="standards-negative-") as directory:
        root = Path(directory)
        fixture = root/stack
        shutil.copytree(FIX/stack, fixture, ignore=shutil.ignore_patterns("node_modules","dist","bin","obj","__pycache__"))
        if case != "positive":
            mutation(fixture,stack,case)
        env = dict(os.environ, RUNNER_TEMP=str(root), RUNTIME="4",
                   TEST_MODE="typescript-compiled-test" if stack=="typescript" else "node-test")
        # xtrace only for missing lockfile: it has no diagnostic otherwise.
        command = ["bash","-e","-o","pipefail"]
        if case == "lock": command.append("-x")
        command += ["-c",step_script(stack)]
        result = subprocess.run(command,cwd=fixture,env=env,stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT,text=True,timeout=300)
        if case == "positive":
            ok = result.returncode == 0
        else:
            ok = result.returncode != 0 and bool(re.search(MARKERS[stack][case],result.stdout,re.I))
        print(f"{stack}/{case}: exit={result.returncode}; {'PASS' if ok else 'FAIL'}")
        if not ok:
            print(result.stdout[-10000:])
            raise SystemExit(1)

if __name__ == "__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in STEPS:
        sys.exit("Invalid test stack")
    stack=sys.argv[1]
    run_case(stack,"positive")
    for case in MARKERS[stack]:
        run_case(stack,case)
