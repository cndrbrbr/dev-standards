"""Pure Gate-2 decision model; does not collect trusted evidence or merge.

Callers must obtain every fact independently from trusted current GitHub state,
not from PR-controlled files or self-reported JSON. No API/token/network access.
A successful model evaluation is not authorization.
"""
import re

FLAGS = ("policy_accepted", "implementation_complete", "human_verified",
         "reviewer_authorized", "rules_verified", "no_bypass", "threads_resolved",
         "up_to_date", "mergeable", "no_blocking_reviews")

def eligible(evidence):
    if not isinstance(evidence, dict):
        return False
    if any(evidence.get(key) is not True for key in FLAGS):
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
    if not isinstance(required, list) or not required or not all(isinstance(x, str) and x.strip() for x in required):
        return False
    if len(set(required)) != len(required) or not isinstance(results, dict):
        return False
    return all(results.get(key) == "success" for key in required)
