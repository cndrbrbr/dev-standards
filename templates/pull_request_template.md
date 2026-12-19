## Ziel / Akzeptanzkriterien
## Ist- und Zielarchitektur (arc42)
## ADRs / Auswirkungen
## Implementierungsplan und Umfang
## Testkonzept, Risiken, Handbücher
## Gate 1
- [ ] Autorisierte Freigabe mit PR, Entwurfs-SHA und Umfang dokumentiert
## Implementierungsnachweis (nach Gate 1)
- [ ] Architektur, Tests, Admin- und Benutzerhandbuch synchronisiert
- [ ] Testbericht (ausgeführt, erfolgreich, fehlgeschlagen, nicht ausgeführt)
- [ ] Abweichungen / Ausnahmen dokumentiert
## Gate 2
- [ ] Unabhängige menschliche GitHub-APPROVED-Review auf aktuellem Head; Reviewer berechtigt, nicht PR-Autor; darf letzter Pusher sein; tatsächliche menschliche Freigabe verifiziert (Review-URL und SHA)
- [ ] Vollständige Pflichtchecks aus akzeptierter Policy und bestehenden Regeln erfolgreich; Diskussionen gelöst, PR aktuell, mergebar und kein Draft
- [ ] Aktive Schutzregeln verifiziert; nur bei akzeptierter ADR-009-Ausnahme: exakte Registrierung, tatsächlicher Regelzustand und Einhaltung aller bestehenden Regeln unabhängig verifiziert und dokumentiert
- [ ] Kein Bypass, keine Selbstfreigabe; bei Änderung/unklarem Nachweis stoppen
- [ ] Nach Annahme der Merge-Policy: Mensch oder KI mit bestehender Identität und expected_head_sha; Merge-SHA/Akteur dokumentiert
- [ ] Bei erstmaliger Annahme dieser Policy: menschlicher Merge nach bisherigem Standard
