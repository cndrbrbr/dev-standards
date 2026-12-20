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
        self.good.update(protection_active=True,state="open",draft=False,head_sha=head,expected_head_sha=head,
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

    def exception(self):
        repo="cndrbrbr/minecraftDash"
        evidence=dict(self.good,repository=repo,protection_active=False)
        context=dict(repository=repo,policy_accepted=True,
                     policy_checks=list(self.good["required_checks"]),rule_checks=[],
                     existing_rules_satisfied=True)
        return evidence,context

    def test_registered_exception(self):
        e,c=self.exception()
        self.assertTrue(model.eligible(e,trusted_exception=c))
        self.assertFalse(model.eligible(e))

    def test_unprotected_standard_or_untrusted_exception_denied(self):
        e,c=self.exception()
        for repo in ("cndrbrbr/dev-standards","other/minecraftDash",
                     "cndrbrbr/fakeMinecraft","cndrbrbr/CommandPulse",
                     "cndrbrbr/minecraftDash ",None):
            with self.subTest(repo=repo):
                self.assertFalse(model.eligible(dict(e,repository=repo),
                                               trusted_exception=dict(c,repository=repo)))
        self.assertFalse(model.eligible(dict(e,trusted_exception=c,exception_verified=True)))
        for protection in (None,0,1,"false"):
            self.assertFalse(model.eligible(dict(e,protection_active=protection),trusted_exception=c))
        missing=dict(e)
        del missing["protection_active"]
        self.assertFalse(model.eligible(missing,trusted_exception=c))

    def test_exception_context_fail_closed(self):
        e,c=self.exception()
        for bad in (dict(policy_accepted=False),dict(policy_accepted=1),
                    dict(existing_rules_satisfied=False),dict(existing_rules_satisfied=None),
                    dict(repository="cndrbrbr/minecraftUtils"),dict(repository=[]),
                    dict(policy_checks=[]),dict(policy_checks="gate"),dict(policy_checks=[{}]),
                    dict(rule_checks=None),dict(rule_checks=["unknown"]),
                    dict(rule_checks=["a","a"]),dict(extra=True)):
            with self.subTest(bad=bad):
                self.assertFalse(model.eligible(e,trusted_exception=dict(c,**bad)))
        for key in c:
            incomplete=dict(c)
            del incomplete[key]
            self.assertFalse(model.eligible(e,trusted_exception=incomplete))
        for bad in (None,True,[],{}):
            self.assertFalse(model.eligible(e,trusted_exception=bad))

    def test_exception_combines_policy_and_rule_checks(self):
        e,c=self.exception()
        check="github-actions:extra / check"
        c["rule_checks"]=[check]
        self.assertFalse(model.eligible(e,trusted_exception=c))
        e["required_checks"]=e["required_checks"]+[check]
        self.assertFalse(model.eligible(e,trusted_exception=c))
        e["check_results"]=dict(e["check_results"],**{check:"success"})
        self.assertTrue(model.eligible(e,trusted_exception=c))
        self.assertFalse(model.eligible(dict(e,check_results={check:"success"}),trusted_exception=c))
        c["rule_checks"]+=c["policy_checks"]
        self.assertTrue(model.eligible(e,trusted_exception=c))

    def test_exception_keeps_all_gate2_checks(self):
        e,c=self.exception()
        for flag in model.FLAGS:
            for value in (False,None,1):
                self.assertFalse(model.eligible(dict(e,**{flag:value}),trusted_exception=c))
            missing=dict(e)
            del missing[flag]
            self.assertFalse(model.eligible(missing,trusted_exception=c))
        for bad in (dict(reviewer=e["author"]),dict(review_sha="b"*40),
                    dict(expected_head_sha="b"*40),dict(review_state="COMMENTED"),
                    dict(draft=True),dict(state="closed"),dict(required_checks=[]),
                    dict(check_results={})):
            self.assertFalse(model.eligible(dict(e,**bad),trusted_exception=c))
        key=e["required_checks"][0]
        for result in ("failure","skipped","pending","neutral","cancelled",None):
            self.assertFalse(model.eligible(dict(e,check_results={key:result}),trusted_exception=c))

    def test_new_minecraft_exceptions(self):
        for name in ("RoboFortress", "securitycam", "meckhub", "inigresso", "correctness", "theDocks", "prometheus4spigot"):
            repo="cndrbrbr/"+name
            e,c=self.exception()
            e=dict(e,repository=repo)
            c=dict(c,repository=repo)
            with self.subTest(repo=repo):
                self.assertTrue(model.eligible(e,trusted_exception=c))
                self.assertFalse(model.eligible(e))
                self.assertTrue(model.eligible(dict(e,protection_active=True)))
            for bad in (dict(policy_accepted=False),dict(human_verified=False),
                        dict(reviewer_authorized=False),dict(reviewer=e["author"]),
                        dict(review_state="COMMENTED"),dict(review_sha="b"*40),
                        dict(rules_verified=False),dict(protection_active=None),
                        dict(no_bypass=False),dict(required_checks=[]),
                        dict(check_results={}),dict(threads_resolved=False),
                        dict(up_to_date=False),dict(mergeable=False),dict(draft=True)):
                with self.subTest(repo=repo,bad=bad):
                    self.assertFalse(model.eligible(dict(e,**bad),trusted_exception=c))
            for bad in (dict(policy_accepted=False),dict(existing_rules_satisfied=False),
                        dict(policy_checks=[]),dict(rule_checks=None),
                        dict(rule_checks=["github-actions:extra / check"])):
                with self.subTest(repo=repo,context=bad):
                    self.assertFalse(model.eligible(e,trusted_exception=dict(c,**bad)))
            for status in ("failure","skipped","pending","neutral","cancelled"):
                with self.subTest(repo=repo,status=status):
                    self.assertFalse(model.eligible(dict(e,check_results={
                        e["required_checks"][0]:status}),trusted_exception=c))
            for wrong in ("other/"+name,repo+" ",repo.lower()+"-unknown"):
                with self.subTest(repo=repo,wrong=wrong):
                    self.assertFalse(model.eligible(dict(e,repository=wrong),
                                                    trusted_exception=dict(c,repository=wrong)))

    def test_register_and_templates_match(self):
        import re
        adr=(ROOT/"doxs/architecture/adr/README.md").read_text()
        register=adr.split("### ADR-009 – Ausnahmeregister",1)[1]
        entries=re.findall(r"^- `([^\n`]+)`$",register,re.M)
        self.assertEqual(len(entries),23)
        self.assertEqual(len(entries),len(set(entries)))
        self.assertEqual(set(entries),model.MINECRAFT_EXCEPTIONS)
        self.assertNotIn("cndrbrbr/dev-standards",model.MINECRAFT_EXCEPTIONS)
        for left,right in (("AGENTS.md","templates/AGENTS.md"),
                           (".github/pull_request_template.md","templates/pull_request_template.md")):
            self.assertEqual((ROOT/left).read_text(),(ROOT/right).read_text())
            self.assertIn("ADR-009",(ROOT/left).read_text())
