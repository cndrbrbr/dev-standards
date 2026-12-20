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

## Polyglot v2 – Abschlussinkrement, 19.12.2026
- [Runner-Lauf 10](https://github.com/cndrbrbr/dev-standards/actions/runs/50483674154) vollständig erfolgreich: Python, Maven, Bash, Node, CMake 4, .NET Linux/Windows, Arduino Compile und Hosttests, Browser, Dokumentation und beide Gates. Die vorherige CMake-Störung ist behoben.
- Lokal: 25 unittest-Tests erfolgreich, keine Fehler/Skips; JSON-Schema und Workflow-YAML syntaktisch validiert. Node, Browser, TypeScript: npm ci mit Lockfiles und ESLint erfolgreich; TS-Compile und Node-Test erfolgreich. Node und TypeScript: jeweils sechs tatsächliche Adapter-Shellprüfungen in Fixture-Kopien bestanden (positive Kontrolle, fehlgeschlagener Test, keine Tests, Skip, leere Testdatei, fehlendes Lockfile bzw. Typfehler). Alle negativen Fälle lieferten erwarteten Nichtnull-Exit.
- Neue sieben Runner-Negativ-Fixture-Jobs und TypeScript-Positivjob noch nicht auf diesem neuen Head ausgeführt. Lokale Toolchains für Bats, Chrome, CMake, .NET und Arduino fehlen; Live-Runner-Nachweis erforderlich. Keine pauschale Merge-Bereitschaft: CI auf diesem Head, erneute menschliche Abschlussreview, kein produktiver Pilot/Flash/Deployment.
- Native Auto-Merge, App-Installation und neue Merge-Policy sind nicht Teil dieses PRs; AGENTS.md auf main ist bis zur tatsächlichen Annahme der separaten Policy unverändert wirksam.

## Verifizierte Annahme von Polyglot v2 und ADR-007
- PR #3: [Run 11](https://github.com/cndrbrbr/dev-standards/actions/runs/50486087424), 20/20 Jobs auf Implementierungs-Head erfolgreich; Merge 3ce59c43c69689b1bee9fee2c4065d5bbd0cecdc.
- PR #5 nach Branch-Update: [Run 13](https://github.com/cndrbrbr/dev-standards/actions/runs/50490925332), 20/20 Jobs erfolgreich; Merge 453fb34adf3b02b6daa67ff8518af49f91213cc4. Lokale Evidenzmodell-Tests sind kein Live-Merge-Nachweis.
- Die älteren Abschnitte dokumentieren Zwischenstände; die beiden PRs sind angenommen. Hardwaretests und konkrete Projektrollouts weiterhin offen.

## ADR-008 – Umsetzung im PR #6
- Lokal: `python -m unittest discover -s tests -v`: 33 Tests erfolgreich, keine Fehler/Skips. Enthält acht Gate-2-Tests inklusive menschlicher Reviewer = letzter Pusher, fehlendem optionalem Pusher und Negativfällen bei ungültiger Autorisierung.
- V1-/V2-Dokumentationschecker jeweils sechs Prüfungen erfolgreich (self.json und polyglot-example.json), keine Warnungen. Ein anfänglicher lokaler Report-Datei-Ausgabepfad /tmp war nicht vorhanden; Prüfung ohne Output-Datei erfolgreich wiederholt.
- GitHub CI für den neuen Implementierungs-Head noch ausstehend; Nachweis wird im PR verlinkt. Kein Live-KI-Merge, keine Rechte- oder Ruleset-Änderung, keine Projektintegration. Menschliche Gate-2-Review auf finalem Head noch erforderlich.

## ADR-009 – Minecraft-Ausnahme, PR #7
- Lokal: `python -m unittest discover -s tests -v`: 39 Tests erfolgreich, 0 Fehler, 0 Skips. Sechs zusätzliche Tests decken M09a–d mit mehreren positiven und negativen Subfällen ab; Standardregression, Checkursprung als vertrauenswürdige Eingabe und Register-/Template-Konsistenz geprüft. Das Modell verlangt expliziten Schutzstatus und separat verifizierten Kontext; es erhebt keine Live-Evidenz und führt keine Merges aus.
- `python scripts/check-standards.py --profile profiles/self.json` und `--profile profiles/polyglot-example.json`: jeweils sechs Strukturprüfungen erfolgreich, keine Fehler/Warnungen.
- GitHub Self-CI: auf Implementierungs-Head noch nicht verifiziert; vollständiger Runnernachweis wird im PR dokumentiert. Keine Wiederholung aller sprachspezifischen Builds lokal; keine Live-Merges, kein Rollout, keine Änderung bestehender GitHub-Regeln. Abschließende menschliche Review und menschlicher Merge nach bisheriger Policy erforderlich.

## ADR-009 – Registererweiterung, PR #8
Gate 1 am 20.12.2026 für Entwurfs-SHA `72a12c5338a831dafa3f2310ec379448d7321dff` erteilt. Sieben Namen ergänzt; Modelllogik unverändert; Regression für alle sieben und Register-/Template-Konsistenz erweitert. Lokale vollständige Regression und Dokumentationschecks noch nicht nachgewiesen; Self-CI auf finalem Head noch nicht verifiziert. Tatsächliche Ergebnisse werden im PR dokumentiert; fehlende Nachweise blockieren Abschluss und Merge. Keine lokale Adoption, keine Live-Regeländerungen, kein Merge.

## Maven-Profilnamen mit Punkt, PR #9 (20.12.2026)
Gate 1 für Entwurfs-SHA `7e0d981ddcf8c1de0a6180b3b1f52bffe2b5efa8` erteilt.
- Lokal: `python3 -m unittest discover -s tests`: 44 Tests erfolgreich, 0 Fehler, 0 Skips (40 bisherige, 4 neue).
- Gegenprobe: Die neuen Tests schlagen mit dem bisherigen Stand von Workflow, Checker, Schema und Fixture erwartungsgemäß fehl.
- `scripts/check-standards.py` mit `profiles/self.json` und `profiles/polyglot-example.json`: Exit 0.
- Nicht lokal ausgeführt: Maven (nicht installiert), Workflow-YAML- und JSON-Schema-Validierung (PyYAML und jsonschema nicht installiert), sprachspezifische Adapter.
- GitHub Self-CI auf dem Implementierungs-Head bei Erstellung dieses Berichts ausstehend; Ergebnis und Nachweis zu D5 werden im PR dokumentiert. Gate 2 offen.
