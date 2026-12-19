"""Version 2 profile and result policy. No user-defined commands."""
import json
from pathlib import Path
import re

# First increment: allow only implemented adapters, never silently accept an
# unsupported stack. Versions are toolchain release lines, not exact patches.
MODES = {
    "bash": ({"5"}, {"ubuntu-latest"}, "bats"),
    "typescript-node": ({"22", "24"}, {"ubuntu-latest"}, "typescript-compiled-test"),
    "javascript-node": ({"22", "24"}, {"ubuntu-latest"}, "node-test"),
    "python": ({"3.11", "3.12", "3.13"}, {"ubuntu-latest"}, "unittest"),
    "java-maven": ({"17", "21", "25"}, {"ubuntu-latest"}, "surefire"),
    "javascript-browser": ({"22", "24"}, {"ubuntu-latest"}, "chrome-dom"),
    "c-cmake": ({"3", "4"}, {"ubuntu-latest"}, "ctest"),
    "dotnet": ({"8.0"}, {"ubuntu-latest", "windows-latest"}, "trx"),
    "arduino": ({"uno-avr-1.8.6"}, {"ubuntu-latest"}, "compile-host-ctest"),
}
FIELDS = {"id", "stack", "runtime", "runner", "directory", "test_mode"}
ID = re.compile(r"[a-z][a-z0-9_]{0,39}")

def load_json(text):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=unique)

def safe_directory(root, raw):
    if not isinstance(raw, str) or not re.fullmatch(r"[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*", raw):
        raise ValueError("invalid component directory")
    if raw != "." and any(p in {".", ".."} for p in raw.split("/")):
        raise ValueError("invalid component directory")
    current = root.resolve()
    for part in raw.split("/"):
        current = current / part
        if current.is_symlink():
            raise ValueError("symlink component directory")
    if not current.is_dir() or not current.resolve().is_relative_to(root.resolve()):
        raise ValueError("missing or unsafe component directory")
    return current

def expected_ids(root, profile):
    if not isinstance(profile, dict) or type(profile.get("version")) is not int or profile["version"] != 2:
        raise ValueError("expected profile version 2")
    if set(profile) != {"version", "components", "paths", "exceptions"}:
        raise ValueError("invalid v2 profile fields")
    components = profile["components"]
    if not isinstance(components, list) or not 1 <= len(components) <= 32:
        raise ValueError("expected 1–32 components")
    ids = set()
    for item in components:
        if not isinstance(item, dict) or set(item) != FIELDS:
            raise ValueError("invalid component fields")
        if not all(isinstance(v, str) for v in item.values()):
            raise ValueError("component values must be strings")
        ident = item["id"]
        if not ID.fullmatch(ident) or ident == "documentation" or ident in ids:
            raise ValueError("invalid or duplicate component id")
        mode = MODES.get(item["stack"])
        if not mode or item["runtime"] not in mode[0] or item["runner"] not in mode[1] or item["test_mode"] != mode[2]:
            raise ValueError("unsupported stack, runtime, runner or test mode")
        safe_directory(root, item["directory"])
        ids.add(ident)
    return ids

def require_results(expected, results, documentation):
    if not isinstance(results, dict) or set(results) != expected:
        raise ValueError("component result set differs from profile")
    if documentation != "success" or any(v != "success" for v in results.values()):
        raise ValueError("mandatory check not successful")
