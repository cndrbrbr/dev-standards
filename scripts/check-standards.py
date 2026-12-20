"""Small deterministic, fail-closed structural validator; no network or dependencies."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

KEYS = {"agents", "architecture", "adr", "admin", "user", "test_report"}
RUNTIMES = {"python": {"3.11", "3.12", "3.13"}, "java-maven": {"17", "21", "25"}}
FIELDS = {"version", "stack", "runtime", "build_profile", "paths", "required_checks", "exceptions"}
# Keep in sync with java-maven-ci.yml and profiles/schema.json. No leading
# hyphen: Maven reads "-P-name" as "deactivate profile name".
BUILD_PROFILE = re.compile(r"([A-Za-z0-9_][A-Za-z0-9_.-]*)?")
def confined(root, raw):
    if not isinstance(raw, str) or not raw or "\\" in raw or any(c in raw for c in "\r\n\x00"):
        raise ValueError("invalid path")
    p = Path(raw)
    if p.is_absolute() or ".." in p.parts:
        raise ValueError("path must remain inside repository")
    resolved = (root / p).resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise ValueError("path escapes repository")
    return resolved

def validate(root, profile, today):
    errors, warnings, checks = [], [], {}
    if not isinstance(profile, dict) or set(profile) != FIELDS:
        return ["invalid profile fields"], warnings, checks
    stack, runtime, build = profile["stack"], profile["runtime"], profile["build_profile"]
    if (type(profile["version"]) is not int or profile["version"] != 1
        or not isinstance(stack, str) or stack not in RUNTIMES
        or not isinstance(runtime, str) or runtime not in RUNTIMES.get(stack, set())
        or not isinstance(build, str) or not BUILD_PROFILE.fullmatch(build)
        or (stack == "python" and build != "")
        or profile["required_checks"] != ["build", "documentation"]):
        errors.append("invalid version, stack, runtime, build profile or required checks")
    paths = profile["paths"]
    if not isinstance(paths, dict) or set(paths) != KEYS:
        return errors + ["invalid document paths"], warnings, checks
    exceptions = {}
    if not isinstance(profile["exceptions"], list):
        return errors + ["invalid exceptions"], warnings, checks
    for ex in profile["exceptions"]:
        try:
            if not isinstance(ex, dict) or set(ex) != {"check", "reason", "owner", "expires"}: raise ValueError()
            k = ex["check"]
            if not isinstance(k,str) or k not in KEYS or k in exceptions: raise ValueError()
            if not all(isinstance(ex[x],str) and ex[x].strip() for x in ("reason","owner")): raise ValueError()
            expiry = date.fromisoformat(ex["expires"])
            if expiry.isoformat() != ex["expires"] or expiry < today: raise ValueError()
            exceptions[k] = ex
        except (ValueError,TypeError):
            errors.append("invalid, duplicate or expired exception")
    for k in sorted(KEYS):
        problems=[]
        try:
            p=confined(root, paths[k])
            if not p.is_file(): raise ValueError("missing document")
            content=p.read_text(encoding="utf-8")
            if not content.strip(): problems.append("empty document")
            if k=="architecture" and not set(range(1,13)).issubset(set(map(int,re.findall(r"^#{1,6}\s+(\d{1,2})\.",content,re.M)))):
                problems.append("arc42 chapters 1–12 missing")
            if k=="adr":
                if not re.search(r"(?i)\b(proposed|accepted|superseded|rejected)\b",content) or not all(re.search(r"(?i)\b"+x+r"\b",content) for x in ("Kontext","Entscheidung","Alternativen","Begründung","Konsequenzen")):
                    problems.append("ADR metadata incomplete")
            # Deliberately limited to inline Markdown relative links, outside fenced blocks.
            prose=re.sub(r"(?ms)^ *(```|~~~).*?^ *\1[^\n]*","",content)
            for raw in re.findall(r"\]\(([^\s()]+)\)",prose):
                url=urlsplit(raw)
                if url.scheme or url.netloc or not url.path: continue
                target=(p.parent / unquote(url.path)).resolve()
                if not target.is_relative_to(root.resolve()) or not target.exists():
                    problems.append("broken relative link")
        except (ValueError,OSError,UnicodeError):
            problems.append("missing, unreadable or unsafe document path")
        if problems:
            if k in exceptions:
                warnings.append(f"{k}: exception valid through {exceptions[k]['expires']}")
                checks[k]="waived"
            else:
                errors.extend(f"{k}: {problem}" for problem in problems)
                checks[k]="failed"
        else:
            checks[k]="passed"
    return errors,warnings,checks

def validate_any(root, profile, today):
    if isinstance(profile, dict) and profile.get("version") == 2:
        from polyglot import expected_ids
        try:
            expected_ids(root, profile)
        except ValueError as exc:
            return [str(exc)], [], {}
        # Reuse unchanged v1 policy for the common documentation fields.
        legacy = {"version":1,"stack":"python","runtime":"3.12","build_profile":"",
                  "required_checks":["build","documentation"],"paths":profile["paths"],
                  "exceptions":profile["exceptions"]}
        return validate(root, legacy, today)
    return validate(root, profile, today)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,default=Path("."))
    parser.add_argument("--profile",default="profiles/self.json")
    parser.add_argument("--output",type=Path)
    parser.add_argument("--project-sha",default="local")
    parser.add_argument("--policy-sha",default="local")
    parser.add_argument("--results", help="JSON object of exact needs results (v2 only)")
    parser.add_argument("--documentation-result")
    args=parser.parse_args()
    from polyglot import load_json, expected_ids, require_results
    try:
        profile=load_json(confined(args.root.resolve(),args.profile).read_text(encoding="utf-8"))
        errors,warnings,checks=validate_any(args.root.resolve(),profile,date.today())
        expected=expected_ids(args.root.resolve(),profile) if args.results is not None else None
    except (ValueError,OSError,UnicodeError):
        errors,warnings,checks=["unable to load valid profile"],[],{}
    else:
        # Valid profile: report outcome problems as such, still fail closed.
        if expected is not None:
            try:
                results=load_json(args.results)
            except ValueError:
                errors=[*errors,"invalid results JSON"]
            else:
                try:
                    require_results(expected,results,args.documentation_result)
                except ValueError as exc:
                    errors=[*errors,str(exc)]
    report={"project_sha":args.project_sha,"policy_sha":args.policy_sha,"passed":not errors,"errors":errors,"warnings":warnings,"checks":checks,"scope":"structural policy and, if supplied, caller job results; not human approval or independent functional test evidence"}
    data=json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)
    print(data)
    if args.output: args.output.write_text(data+"\n",encoding="utf-8")
    return 1 if errors else 0
if __name__=="__main__":
    sys.exit(main())
