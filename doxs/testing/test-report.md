# Testbericht – Stand 19.12.2026
- Lokal: `python -m unittest discover -s tests -v` — 15 Tests erfolgreich, 0 fehlgeschlagen, 0 übersprungen (davon 7 Gate-Subfälle).
- T02/T03/T04/T05/T12: lokale formale/negative Tests erfolgreich. T06: statische Permissions, Pins und Pfad-/Input-Tests erfolgreich, keine Live-Sicherheitsprüfung.
- T01: Python-Testlauf erfolgreich; Maven-Integration nicht lokal ausgeführt (Maven nicht installiert); GitHub Actions ausstehend.
- T07/T08/T09/T11: nicht ausgeführt; erfordern Pilot, GitHub-Einstellungen oder menschliche Freigabeverifikation. T10: Gate prüft leere/übersprungene Ergebnisse; vollständige Auswertung in GitHub noch nicht verifiziert.
- YAML: fünf Workflows mit PyYAML BaseLoader syntaktisch geladen; Profil und Schema mit jsonschema validiert; Selbstprüfung: sechs Dokumentprüfungen erfolgreich. Keine vollständige GitHub-Actions-Semantikprüfung.
- Coverage nicht gemessen; kein produktiver Deployment-/Lasttest.
- Status: Implementierungskandidat, kein Nachweis vollständig bestandener verpflichtender CI. Review/Merge erst nach erfolgreicher CI und menschlicher Prüfung.

## Polyglot v2 – Inkrement 1, 19.12.2026
- Lokal: 22 unittest-Tests erfolgreich, einschließlich 7 neuer Tests für Profil, Resultate und eingebettete Reportparser (positive, leere, fehlgeschlagene, übersprungene Reports); keine Skips. V1-Regression enthalten.
- Node v24.24.0: npm ci --ignore-scripts, lint, build und node --test (1 Test erfolgreich, 0 Fehler/Skips); Node 22 noch nicht ausgeführt.
- C: GCC mit -Wall -Wextra -Werror und Fixture-Binary erfolgreich; CMake/CTest nicht verfügbar und nicht ausgeführt.
- Bash: bash -n erfolgreich; ShellCheck/Bats lokal nicht installiert, noch nicht ausgeführt.
- Schema v2 und Workflow-YAML syntaktisch validiert (jsonschema, PyYAML); strukturelle Dokumentprüfung und synthetischer Gate-Positivfall lokal erfolgreich. Kein Nachweis der GitHub-Actions-Semantik oder unabhängiger Jobresultate.
- GitHub-Runner: Positiv-/Negativläufe, Maven, tatsächlicher Gate-Checkstatus und Pilot ausstehend; weitere Adapter (.NET, browser-only, Arduino, v1 im v2-Profil) fehlen. Kein Hardware-/Deploymenttest, keine Produktivdaten.
- Status: Zwischenstand; nicht merge-bereit, endgültige Freigabe und Tests ausstehend.

## Polyglot v2 – Inkrement 2, 19.12.2026
- [Runner-Lauf 6](https://github.com/cndrbrbr/dev-standards/actions/runs/50480860515): Python, Maven, Node 22, Bash/ShellCheck/Bats und Dokumentation erfolgreich. C fehlgeschlagen: bereitgestellte CMake-Version 4.5.1 statt erlaubter 3.x. Polyglot- und v1-Gates fehlgeschlagen wie vorgesehen. Explizite Auswahl des Ubuntu-CMake-3-Systempakets implementiert, Korrektur noch nicht auf GitHub nachgewiesen.
- Lokal: 24 unittest-Tests erfolgreich, keine Skips; inklusive neuer TRX-/Arduino-Host-Reportparser mit positiven, fehlenden, übersprungenen und fehlgeschlagenen Testberichten. Schema/YAML syntaktisch validiert. C++-Hostfixture mit g++ -Wall -Wextra -Werror gebaut und erfolgreich ausgeführt.
- .NET SDK, Arduino CLI sowie CMake/CTest lokal nicht vorhanden: .NET-Restore/Build/Test auf Ubuntu und Windows, Arduino-Firmwarecompile/-Host-CTest und CMake-Korrektur in nächstem Runnerlauf ausstehend.
- Fehlende vollständige Negativ-Fixtures und weitere Adapter (browser-only/TypeScript/v1-in-v2) verhindern finale Abnahme. Keine Hardwaretests, kein Flashen, kein Deployment.

## Polyglot v2 – Inkrement 3, 19.12.2026
- [Runner-Lauf 7](https://github.com/cndrbrbr/dev-standards/actions/runs/50482849423): .NET Linux und Windows, Arduino-Firmwarecompile/Host-CTest, Bash, Node, Python, Maven und Dokumentation erfolgreich. C fehlgeschlagen: /usr/bin/cmake 4.2.3 statt geforderter 3.x. Beide Gates blockierten korrekt. CMake 4 als ausdrücklich zulässige Release-Linie ergänzt und Self-Profil auf 4 gesetzt; neue Runner-Ausführung ausstehend.
- Lokal: 25 unittest-Tests erfolgreich, keine Fehler/Skips (einschließlich Browser-Reportparser positiv, leer, fehlgeschlagen, skipped, doppelt, fehlend); beide Browser-JS-Module mit node --check erfolgreich. YAML und v2-Schema syntaktisch validiert. GitHub-Runner-Browsertest lokal nicht ausgeführt (Chrome nicht verfügbar).
- Python/Maven v2 und Browser-Positivfixture im neuen CI-Self-Profil; Runner-Nachweis ausstehend. Vollständige Runner-Negativ-Fixtures, vollständiger Browser-Lint-/TypeScript-Stack und projektspezifische Rollouts offen; keine finale Merge-Freigabe.
