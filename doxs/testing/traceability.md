# Rückverfolgbarkeit
| Ziel | Testfälle | Implementierung |
|---|---|---|
| R1 | T01 | python-ci / java-maven-ci |
| R2 | T03, T10 | check-standards / documentation |
| R3 | T08, T09 | AGENTS / PR-Template; manuelle Freigabe |
| R4 | T02, T09, T10, T12 | quality-gate / ci |
| R5 | T06, T11 | read-only Runner, Pins, getrennte Checkouts |
| R6 | T04, T05 | Profilschema / Checker |
| R7 | T07, T12 | SHA-Pins und Gate |
Ergebnis siehe [Testbericht](test-report.md).

| Polyglot-Ziel | Nachweis Inkrement 1 |
|---|---|
| P1 | v1 Regression; Bash/Node/CMake-Adapter, andere Stacks offen |
| P2/P3 | schema-v2, polyglot.py, quality-gate-v2, test_polyglot; Caller-Review und Runnernachweis offen |
| P4 | statische Pins/Berechtigungen, synthetische Fixtures; keine Deployments |
| P5/P6 | erste Fixtures, Reportparser-Tests; Runner-Negativtests, Rollout/Rollback offen |

Inkrement 2: P1/P4 – dotnet-ci, arduino-ci und synthetische Fixtures; P2/P3 – erweiterte Profilkombinationen und exakte needs-IDs; P5 – test_polyglot Report-Negativfälle, Runner-Nachweis ausstehend.

Inkrement 3: P1/P2/P3 – python/java-maven und javascript-browser in V2-Profilschema, Caller und exakter Ergebnismenge; P5 – Browser-Positivfixture und lokale negative Reportfälle; Live-Negativfixtures und TypeScript/Lint noch offen.

Abschlussinkrement: P1/P5 – TS- und ESLint-Fixtures, tests/integration/run_negative_fixtures.py, Matrix negative_fixtures; P2/P3 – zehn Komponenten im v2-Profil, strikter Ergebnischeck und Matrixpflicht im stabilen v1-Gate; P6 – V2-Profilvorlage und manuelle Pilot-/Rollback-Anleitung.

| ADR-008 | Nachweis |
|---|---|
| M08a | tests/unit/test_merge_evidence.py – test_human_reviewer_may_be_last_pusher |
| M08b | test_last_pusher_still_requires_human_current_approval, test_review_and_identity, übrige Negativtests |
| M08c | test_template_consistent, Dokumentationscheck, tatsächliche Actions-Nachweise und menschliches Gate 2 im PR #6 |

| ADR-009 | Nachweis |
|---|---|
| M09a | test_unprotected_standard_or_untrusted_exception_denied, test_exception_context_fail_closed |
| M09b | test_registered_exception, test_exception_combines_policy_and_rule_checks |
| M09c | test_exception_context_fail_closed, test_exception_keeps_all_gate2_checks |
| M09d | test_register_and_templates_match, bisherige Standard-Regressionsfälle |
| M09e | lokale Regression, Dokumentationschecker, GitHub Self-CI auf finalem Implementierungs-Head; siehe Testbericht und PR #7 |

| PR #8 | Nachweis |
|---|---|
| M09a–c | test_new_minecraft_exceptions; test_unprotected_standard_or_untrusted_exception_denied; test_exception_context_fail_closed |
| M09d | test_register_and_templates_match; geschützter Standardpfad in test_new_minecraft_exceptions |
| M09e | Vollständige Regression, beide Dokumentationsprofile, Self-CI und menschliche Abschlussreview separat |

| PR #9 | Nachweis |
|---|---|
| D1/D2 | test_build_profile_names, test_maven_profile_rule_is_identical_everywhere |
| D3 | test_maven_profile_rule_is_identical_everywhere |
| D4 | test_result_errors_are_not_reported_as_profile_errors |
| D5 | CI-Job maven_dotted_profile mit Surefire-Artefakt; test_dotted_profile_job_is_mandatory |
| D6 | Vollständige Regression, beide Dokumentationsprofile, Self-CI auf finalem Head |
