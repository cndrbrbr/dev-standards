import copy
import importlib.util
import pathlib
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("merge_evidence",ROOT/"scripts/merge-evidence.py")
model=importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

class MergeEvidenceTest(unittest.TestCase):
    def setUp(self):
        head="a"*40
        self.good={key:True for key in model.FLAGS}
        self.good.update(state="open",draft=False,head_sha=head,expected_head_sha=head,
            review_sha=head,reviewer="human-b",author="human-a",last_pusher="human-a",
            review_state="APPROVED",required_checks=["github-actions:gate / quality-gate-v1"],
            check_results={"github-actions:gate / quality-gate-v1":"success"})
    def test_valid(self):
        self.assertTrue(model.eligible(self.good))
    def test_human_reviewer_may_be_last_pusher(self):
        for pusher in ("human-b", "HUMAN-B", None):
            with self.subTest(pusher=pusher):
                self.assertTrue(model.eligible(dict(self.good,last_pusher=pusher)))
        without_pusher=dict(self.good)
        del without_pusher["last_pusher"]
        self.assertTrue(model.eligible(without_pusher))
    def test_last_pusher_still_requires_human_current_approval(self):
        for bad in (dict(human_verified=False),dict(reviewer_authorized=False),
                    dict(reviewer="human-a"),dict(review_sha="b"*40),
                    dict(review_state="COMMENTED"),dict(rules_verified=False),
                    dict(no_bypass=False),dict(threads_resolved=False),
                    dict(check_results={})):
            with self.subTest(bad=bad):
                self.assertFalse(model.eligible(dict(self.good,last_pusher="human-b",**bad)))
    def test_every_missing_or_negative_flag(self):
        for flag in model.FLAGS:
            for value in (False,None,1):
                with self.subTest(flag=flag,value=value):
                    self.assertFalse(model.eligible(dict(self.good,**{flag:value})))
            missing=dict(self.good)
            del missing[flag]
            self.assertFalse(model.eligible(missing))
    def test_review_and_identity(self):
        for bad in (dict(reviewer="HUMAN-A"),dict(reviewer=" human-a"),dict(reviewer=""),dict(author=None),
                    dict(review_state="COMMENTED"),dict(review_state="DISMISSED"),
                    dict(review_state="CHANGES_REQUESTED"),dict(human_verified=False)):
            with self.subTest(bad=bad): self.assertFalse(model.eligible(dict(self.good,**bad)))
    def test_sha_and_pr(self):
        for bad in (dict(head_sha="b"*40),dict(review_sha="b"*40),dict(expected_head_sha="b"*40),
                    dict(head_sha=None),dict(draft=True),dict(state="closed")):
            with self.subTest(bad=bad): self.assertFalse(model.eligible(dict(self.good,**bad)))
    def test_checks_fail_closed(self):
        key=self.good["required_checks"][0]
        for result in ("failure","skipped","cancelled","pending","neutral","",None):
            with self.subTest(result=result): self.assertFalse(model.eligible(dict(self.good,check_results={key:result})))
        for bad in (dict(check_results={}),dict(required_checks=[]),dict(required_checks=[key,key])):
            self.assertFalse(model.eligible(dict(self.good,**bad)))
    def test_template_consistent(self):
        for name in ("AGENTS.md","templates/AGENTS.md"):
            body=(ROOT/name).read_text()
            self.assertIn("Never self-approve or bypass checks",body)
            self.assertIn("expected_head_sha",body)
            self.assertIn("the reviewer may be the last pusher",body)
            self.assertIn("Never submit or impersonate a human approval",body)
            self.assertIn("must be merged by a human",body)
