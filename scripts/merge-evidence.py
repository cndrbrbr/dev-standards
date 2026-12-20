"""Pure Gate-2 decision model; does not collect trusted evidence or merge.

Callers must obtain every fact independently from trusted current GitHub state,
not from PR-controlled files or self-reported JSON. No API/token/network access.
A successful model evaluation is not authorization. The exception context must
be supplied separately by a trusted caller from accepted policy and live rules;
never construct it from evidence JSON, PR files, or a name heuristic.
"""
import re

FLAGS = ("policy_accepted", "implementation_complete", "human_verified",
         "reviewer_authorized", "rules_verified", "no_bypass", "threads_resolved",
         "up_to_date", "mergeable", "no_blocking_reviews")

# ADR-009: canonical full names; keep synchronized with the accepted ADR register.
MINECRAFT_EXCEPTIONS = frozenset((
    "cndrbrbr/minecraftDash",
    "cndrbrbr/minecraftUtils",
    "cndrbrbr/minecraftHostingServer",
    "cndrbrbr/javascriptMinecraftWorkshopServer",
    "cndrbrbr/cubbermine",
    "cndrbrbr/mineback",
    "cndrbrbr/webscriptcraft",
    "cndrbrbr/StudendcontrolsServer",
    "cndrbrbr/buildcontest",
    "cndrbrbr/geomaptools",
    "cndrbrbr/script4kids",
    "cndrbrbr/cavecompass",
    "cndrbrbr/BlockWatch",
    "cndrbrbr/bedwars",
    "cndrbrbr/vapvp",
    "cndrbrbr/WorldMystery",
    "cndrbrbr/RoboFortress",
    "cndrbrbr/securitycam",
    "cndrbrbr/meckhub",
    "cndrbrbr/inigresso",
    "cndrbrbr/correctness",
    "cndrbrbr/theDocks",
    "cndrbrbr/prometheus4spigot",
))

def _check_names(value, *, allow_empty=False):
    return (isinstance(value, (list, tuple))
            and (allow_empty or bool(value))
            and all(isinstance(x, str) and x.strip() and x == x.strip() for x in value)
            and len(set(value)) == len(value))

def _exception_valid(evidence, context):
    if not isinstance(context, dict) or set(context) != {
        "repository", "policy_accepted", "policy_checks", "rule_checks",
        "existing_rules_satisfied",
    }:
        return False
    repo = context["repository"]
    if (not isinstance(repo, str) or repo not in MINECRAFT_EXCEPTIONS
            or evidence.get("repository") != repo
            or context["policy_accepted"] is not True
            or context["existing_rules_satisfied"] is not True):
        return False
    policy_checks, rule_checks = context["policy_checks"], context["rule_checks"]
    if not _check_names(policy_checks) or not _check_names(rule_checks, allow_empty=True):
        return False
    required = evidence.get("required_checks")
    return (_check_names(required)
            and set(required) == set(policy_checks) | set(rule_checks))

def eligible(evidence, *, trusted_exception=None):
    if not isinstance(evidence, dict):
        return False
    if any(evidence.get(key) is not True for key in FLAGS):
        return False
    # rules_verified and no_bypass are mandatory in both paths; unknown
    # protection state is never equivalent to confirmed missing protection.
    protection = evidence.get("protection_active")
    if protection is not True:
        if protection is not False or not _exception_valid(evidence, trusted_exception):
            return False
    if evidence.get("state") != "open" or evidence.get("draft") is not False:
        return False
    head = evidence.get("head_sha")
    if not isinstance(head, str) or not re.fullmatch(r"[0-9a-f]{40}", head):
        return False
    if evidence.get("expected_head_sha") != head or evidence.get("review_sha") != head:
        return False
    # ADR-008: last_pusher is optional audit metadata, not an authorization fact.
    # An authorized human may approve another author's PR after updating its branch.
    identities = [evidence.get(key) for key in ("reviewer", "author")]
    if not all(isinstance(x, str) and x.strip() and x == x.strip() for x in identities):
        return False
    reviewer, author = (x.casefold() for x in identities)
    if reviewer == author or evidence.get("review_state") != "APPROVED":
        return False
    required = evidence.get("required_checks")
    results = evidence.get("check_results")
    if not isinstance(required, list) or not _check_names(required):
        return False
    if len(set(required)) != len(required) or not isinstance(results, dict):
        return False
    return all(results.get(key) == "success" for key in required)
