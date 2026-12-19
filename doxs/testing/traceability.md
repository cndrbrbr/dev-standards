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

| ADR-007 | M01–M06 | scripts/merge-evidence.py, test_merge_evidence.py, AGENTS und Templates; nur synthetische Evidenz |
| ADR-007 Live | M07 | Open: reale GitHub-Review, Ruleset, Merge-API und Audit nach Annahme |
