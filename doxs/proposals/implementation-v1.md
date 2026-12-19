# Implementierungs- und Testentwurf – Phase 1
STATUS: IMPLEMENTATION AUTHORIZED – REVIEW PENDING

## A. Zielsetzung
R1–R7 aus [arc42](../architecture/arc42/README.md). v1 umfasst generische Standards und CI-Prüfung, nicht produktives Deployment, automatische Releases, App-Tokens, Repository-Audit oder Schreibrechtevermittlung.

## B. Ausgangssituation
Neues Repository mit einer README, ohne belegte Workflows und Tests. Bereits etablierte AGENTS-Regeln verlangen Architektur, ADRs, explizite Planfreigabe, automatisierte Tests, Admin-/Benutzerhandbuch und menschlichen Merge. Vor Pilotänderung bestehende Architektur, ADRs, Handbücher, Workflow- und Testdateien des jeweiligen Projekts lesen. Keine Projektänderung ohne separaten dokumentierten Entwurf.

## C. Zielarchitektur
Siehe [arc42](../architecture/arc42/README.md); öffentliche zentrale Standards, projektspezifische Caller, versionierte Referenzen, unprivilegierte Prüfungen.

## D. Architecture Decisions
ADR-001 bis ADR-004 sind [Proposed](../architecture/adr/README.md). Annahmen überprüfen und nach menschlicher Zustimmung Status aktualisieren.

## E. Implementierungsplan (erst nach Gate 1)
1. Standardvorlagen anlegen (generische AGENTS.md, ADR, PR, arc42, Handbücher); angemessene projektspezifische Ergänzung anstatt Überschreiben vorhandener Regeln.
2. Versioniertes Profilschema definieren (Stack, Runtime, Build-Profil, Dokumentationspfade, Pflichtchecks, Ausnahmen). Sichere Defaults, unbekannte/ungültige Werte ablehnen.
3. Deterministischen Python-Checker und Unit-Tests implementieren: Struktur, erforderliche Metadaten, Links, Ausnahmen, Testbericht; keine fachliche Richtigkeit vortäuschen.
4. Reusable python-ci, java-maven-ci, documentation und quality-gate erstellen. Explizite, beschränkte Inputs; Actions an SHA pinnen. Testbefehle erst nach Pilotinventar wählen. Kein untrusted Code mit Secrets oder Write-Token.
5. Eigene CI und harmlose Fixture-Repositories/Beispielprofile testen. Testbericht und Admin-/Benutzerhandbuch erstellen.
6. Version 0.1 zur menschlichen Review; erst nach Merge/Release separate Pilot-PRs (Python, Java/Maven). Zunächst beobachtende Checks, dann erforderliche stabile Check-Namen und geschützte Branches nach Freigabe.
7. Gate-1-Automatisierung als getrennten Vorschlag entwickeln: überprüfte Identität, Entwurfs-SHA, Zeitpunkt, Umfang, Re-Approval; vertrauenswürdige Basisregeln und unabhängige Statusquelle. Solange nicht implementiert, manuell verifizieren und als nicht technisch erzwungen kennzeichnen.

Geplante Dateien:
- AGENTS.md, README.md, .github/pull_request_template.md
- .github/workflows/{python-ci,java-maven-ci,documentation,quality-gate,ci}.yml
- templates/, profiles/schema.json, scripts/check-standards.py
- tests/unit/, tests/integration/, tests/fixtures/
- doxs/manuals/{administration,user}/README.md
- doxs/testing/{test-strategy,test-cases,traceability}.md

Keine dieser ausführbaren Dateien wird vor Freigabe erstellt. Kein Rollout auf bestehende Repositories in diesem Draft.

## F. Testkonzept und Rückverfolgbarkeit
| Test-ID | Anforderung | Szenario | Erwartung |
|---|---|---|---|
| T01 | R1 | Python- und Maven-Fixture mit realem Test | Build und Tests erfolgreich, Berichte verfügbar |
| T02 | R4 | Fehlgeschlagener Test oder übersprungener Pflichtjob | Gate fehlschlägt |
| T03 | R2 | Fehlendes Pflichtdokument oder gebrochener interner Link | Klare Meldung und Policy-Fehler |
| T04 | R6 | Alternativer bestehender Pfad im validen Profil | Prüfung akzeptiert |
| T05 | R6 | Abgelaufene/fehlerhafte Ausnahme | Fehler; nicht als bestanden markieren |
| T06 | R5 | Untrusted PR und manipulierte Eingabe | Keine Secret-/Schreibberechtigung, keine Shell-Injektion |
| T07 | R7 | Unterschiedliche gepinnte Versionen und Rückkehr zum vorherigen SHA | Kontrollierbare Migration/Rollback |
| T08 | R3 | Planfreigabe durch unberechtigte Identität, falscher SHA oder geänderter Umfang | Manuell verweigert; später maschinell negativ prüfen |
| T09 | R3/R4 | Merge-Versuch mit fehlender finaler Review oder fehlgeschlagenem Check | Blockiert, sofern Schutzfunktion verfügbar; sonst Warnmodus dokumentieren |
| T10 | R2/R4 | Nicht ausgeführte Tests | Testsummary nennt sie ausdrücklich |
| T11 | R5 | Privater Pilot und öffentlicher Workflow | Keine privaten Inhalte in zentralem Repo/öffentlichen Logs |
| T12 | R4/R7 | Zentraler Workflow mit bewusst fehlendem/umbenanntem Job | Kein falscher Erfolg; kontrollierter Versionswechsel |

T08–T09 beinhalten zunächst manuelle Validierung der Einstellungen; spätere technische Gate-1-Durchsetzung nicht als implementiert behaupten. Sicherheits-, Unit-, Integrations-, Architektur- und Regressionstests am Fixture; keine Produktionsdaten. E2E: PR mit Erfolg/Fehler/Freigabe; Performance: kurze PR-Prüfung messen. Abnahmebericht: Befehle, Anzahlen bestanden/fehlgeschlagen/nicht ausgeführt, Abdeckung soweit messbar, relevante Risiken. Aktuelle Ergebnisse: siehe [Testbericht](../testing/test-report.md).

## G. Risiken, Dokumentationsbedarf und Folgephasen
Adminhandbuch: Installation, Profile, GitHub-Einstellungen, Tokens/Permissions, Kosten, Betrieb, Troubleshooting, Updates/Rollback, Security. Benutzerhandbuch: Agent/Entwickler/Rollen, Entwurf, Freigabe, Actions-Auswertung, Ausnahmen, Review. Beide Handbücher erst nach tatsächlicher Implementierung als Ist-Stand dokumentieren; Entwürfe klar kennzeichnen.
Folgephasen: Web/Docker, Releases und manuelle Deployment-Gates, privates Audit-Dashboard; jeweils separate Freigabe.
Rollout-Stopp bei fehlgeschlagenen Pflichtchecks, inkompatiblen ADRs oder unklarem Tarif/Berechtigungsmodell. Keine Anwendungsschutzregeln stillschweigend ändern.

## H. Freigabestatus
```text
STATUS: IMPLEMENTATION AUTHORIZED – REVIEW PENDING
Architecture analysis: Completed for new repository baseline
arc42 documentation: Prepared
ADR compliance: No accepted ADRs found in new repository; proposed ADRs pending
Implementation proposal: Completed
Test concept: Prepared
Implementation authorized: YES (steps E1–E5 only)
```
Gate 1: Berechtigte Entwicklerin kommentiert nach Prüfung im Draft-PR beispielsweise **APPROVED FOR IMPLEMENTATION – proposal SHA: <konkreter Entwurfs-Commit> – scope: v1 gemäß Abschnitt E, Schritte 1–5**. Weitere Schritte erfordern eigene Freigabe. Wesentliche Abweichung → aktualisierter Entwurf und erneute Freigabe. Gate 2: menschliche abschließende Review und Merge nach bestandenen Pflichtprüfungen; kein Agent-Merge.

## Gate-1-Nachweis
Die Repository-Eigentümerin erteilte am 19.12.2026 im Chat ausdrücklich die Implementierungsfreigabe für den unveränderten Entwurf in PR #1 (SHA 13d126dc001c2733a666ee2b1f73fc55460b00d3). GitHub bestätigt Owner-Admin-Rechte; im PR lag zum Beginn kein Freigabekommentar vor. Umfang E1–E5, keine Pilotmigration oder Mergefreigabe. Gate 2 bleibt ausstehend.
