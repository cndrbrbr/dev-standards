# Architektur- und Implementierungsentwurf: Polyglot CI v2

Status: Proposed · 19.12.2026 · Basis: main, 3614cfafcae3aca053f98c542689360ab57a2bdc. Kein Implementierungscode. Private Portfolio-Inventare bleiben außerhalb dieses öffentlichen Repositorys.

## A. Ziele und Abnahmekriterien
P1: Python und Java/Maven (bestehende v1) unverändert nutzbar. Ergänzend Java/Gradle (falls Pilot nachweist), Bash, JavaScript/TypeScript (Node/npm und browser-only getrennt), C (CMake/CTest; Make nur bei explizit dokumentiertem Testtarget), C#/.NET (Linux und Windows). C++/Arduino als gesonderter Embedded-Modus, nicht mit reinem C gleichsetzen.
P2: Ein Repository darf mehrere explizit deklarierte Komponenten mit eigenen Pfaden, Toolchains, Runnern und Pflichtchecks enthalten.
P3: Alle erwarteten Pflichtchecks, inklusive nicht-leerer Testausführung, erfolgreich; fehlende, unbekannte, übersprungene oder abgebrochene Checks sperren Gate. Bestehender Name gate / quality-gate-v1 im Standards-Repo bis bewusst genehmigter Migration erhalten.
P4: Read-only Runner, keine produktiven Endpunkte, SSH-Schlüssel, Secrets, Hardwareflash oder Deployments. Synthetische Daten und minimale Testartefakte im Caller-Repo.
P5: Pro neuem Stack mindestens eine kleine generische positive und negative Test-Fixture auf GitHub-Runnern. Projekte erst in separaten, genehmigten Rollout-PRs.
P6: Profile und Workflows sind per Commit-SHA gepinnt; Migration und Rollback ohne Abschalten von Schutzregeln.

## B. Ausgangssituation
Python und Java/Maven vorhanden. Profil v1 akzeptiert genau einen Stack und wenige Runtimewerte; Python erwartet unittest unter tests/, Maven Surefire. Quality Gate aggregiert einen Build und Dokumentation; eigene CI nutzt beide vorhandenen Buildjobs. Der Standardbranch wurde administrativ durch ein aktives Ruleset geschützt. Alle weiteren Sprache-Workflows und Multi-Stack-Profile sind noch nicht implementiert.
Quellen: [Schema](../../profiles/schema.json), [Workflow-Verzeichnis](../../.github/workflows), [Administration](../manuals/administration/README.md), [arc42](../architecture/arc42/README.md). Vorhandene Repositories behalten Struktur, Build-Werkzeuge und akzeptierte ADRs.

## C. Zielarchitektur
Versioniertes Profil v2: Komponentenliste mit eindeutiger ID, stack, Toolchain-Version, erlaubtem Runner, relativer Arbeits-/Test-/Projektdatei, festem Testmodus und Pflichtstatus. Legacy-v1-Profil bleibt unterstützt, unveränderte Check-Namen und Ergebnisse. Keine Shell-Strings aus Profilen, kein dynamisches eval, keine beliebige Runner-/Action-Referenz. Pfade gegen Traversal und Symlink-Ausbruch prüfen. Caller deklariert feste, explizite Jobs pro Komponente, kein dynamisches Ausführen beliebiger Profilbefehle. Validierter erwarteter Jobsatz muss mit Ergebnissatz exakt übereinstimmen, einschließlich Mehrkomponentenfällen; kein Ersatz durch willkürliche übergebene Erfolgsmeldungen. Caller bleibt geschützt und menschlich geprüft; dies ersetzt keinen unabhängigen Approval-Verifier. Dokumentenchecker bleibt sprachübergreifend.

| Stack / Variante | Geplante Prüfungen | Runner |
|---|---|---|
| Python | bestehender Workflow; später begrenzte Discovery-Pfade/Framework-Modi | Ubuntu |
| Java/Maven | bestehendes verify/Surefire; JDK passend zum Projekt | Ubuntu |
| Java/Gradle (optional) | Wrapper geprüft, Testreports vorhanden, build/test ohne Deployment | Ubuntu |
| Bash | bash -n, ShellCheck, Bats mit temporären Verzeichnissen und Mocks; Syntax allein ist kein Test | Ubuntu |
| JavaScript/TypeScript Node | npm ci bei vorhandenem Lockfile; festes Test-/Build-/Lint-Profil, maschinenlesbarer Testnachweis, kein --if-present für Pflichtprüfungen | Ubuntu |
| JavaScript browser-only | Syntax-/Lint-Prüfung und browserbasierte Tests in isoliertem lokalen Testserver; keine produktive URL | Ubuntu |
| C | CMake configure/build, CTest --no-tests=error (Version verifizieren); warnings und optional sanitizers; Make-Variante nur mit klarer Suite | Ubuntu |
| C#/.NET | dotnet restore/build/test mit TRX und >0 Tests; Windows für WinForms/WPF, Linux für geeignete plattformneutrale Projekte | Ubuntu/Windows |
| C++/Arduino Embedded (separat) | explizite Board-/Toolchain-Auswahl, Compile und isolierte Host-Tests; Hardwaretests gesondert lokal nachweisen | Ubuntu |

Erwartete Jobmenge pro Projekt: bewusst begrenzte IDs, einheitliche Dokumentprüfung, aggregiertes Gate über festes needs, always(), fehlende Ergebnisse/Skips strikt ablehnen. Multi-Stack muss auch ausfallenden Job/Matrix-Teil erkennen. GitHub-Checknamen dürfen nicht kollidieren. Runner- und Tool-Versionen vor Umsetzung nach Manifesten und aktueller Herstellerdokumentation festlegen.

## D. ADR-006 – Proposed: Sprachadapter und Multi-Stack-Profile
Kontext: v1 unterstützt nur Python/Maven; heterogene Projekte brauchen mehrere Stack-/Runner-Kombinationen. Entscheidung: kleiner gemeinsamer Policy-Kern und getrennte, gepinnte Sprachadapter; versionskompatibles Profilschema, explizite Testresultate, kein frei definierbarer Shell-Befehl, keine dynamisch frei auswählbaren Runner. Alternativen: universeller Shell-Workflow (zu offen); Kopien pro Projekt (Drift); ein großer Workflow für alle (hohe Kopplung). Begründung: Wiederverwendbarkeit, Sicherheit, reproduzierbarer Rollback. Konsequenzen: neue Fixture pro Adapter, CI-Zeit/Kosten messen, lokale Plattformgrenzen sichtbar, bestehende ADR-001 bis -004 unverändert. Separate Merge-Policy ist eigenständige Entscheidung, keine Rechteerweiterung.

## E. Geplanter Implementierungsumfang nach Gate 1
1. Profile: profiles/schema-v2.json, Beispielprofile und Checker-Erweiterung mit v1-Fallback; Testmodus und Runtime je Stack validieren. Konkrete erlaubte Tool-Versionen im Entwurf vor Umsetzung dokumentieren. Neue Pfad- und Eingabe-Negativtests.
2. .github/workflows/bash-ci.yml, javascript-ci.yml (ggf. separate browser-ci.yml), c-ci.yml, dotnet-ci.yml; optional java-gradle-ci.yml und embedded-ci.yml zunächst separat nach verifiziertem Bedarf. Bestehende Python-/Maven-Workflows kompatibel halten. Prüfen offizieller Actions und vollständige Commit-Pins; keine auto-Deploys, keine secret inheritance, Checkout ohne persistente Credentials.
3. Neue synthetische fixtures je Stack unter tests/fixtures/; positive und negative Cases inklusive Nulltests, Skips, fehlerhaften Resultaten, falschen Pfaden, Tool- und Plattformfehlern. Externe Paketabhängigkeiten minimal, Lockfiles wo vorhanden.
4. Aggregator für explizite Mehrkomponenten-Ergebnisse (separate v2-Schnittstelle, v1 unverändert). Eigene ci.yml erweitert um neue Jobs, vorhandener gate / quality-gate-v1 darf die neue CI nicht als erfolgreich melden, wenn verpflichtende Adapter fehlen.
5. Templates, Administrator-/Benutzerhandbuch, Teststrategie, Testfälle, Traceability und Testbericht aktualisieren. Keine Portfolio-Daten im öffentlichen Repo. Separate Rollout-Entwürfe je Projekt nach erfolgreicher CI, nicht ungefragt vorhandene Projekt-CI ersetzen.

## F. Testkonzept (alle neu geplanten Tests noch nicht ausgeführt)
| ID | Test | Erwartung |
|---|---|---|
| L01 | Legacy-v1-Profile und bisherige Tests | gleiches Verhalten, kein Regression |
| L02 | Je Stack: gültige Fixture auf korrekter Plattform | Build/Test/Report erfolgreich |
| L03 | Je Stack: absichtlich fehlerhafter Test, Nulltests/Skips | Pflichtjob rot, auch bei fehlendem Report |
| L04 | Mehrstack: alle erwarteten Ergebnisse grün | Gate grün |
| L05 | Mehrstack: fehlt, doppelt, unbekannt, falsch, skip/cancel | Gate rot |
| L06 | Eingaben: Traversal, Symlink, ungültige Runtime/Runner, Shell-Injektion | abgelehnt |
| L07 | Untrusted PR, Pins, minimale Rechte, keine produktiven Ausführungen | statisch + in Runner ohne sensible Daten |
| L08 | Node ohne Lockfile / ungültiges Testscript; Bash mit ShellCheck-Fehler; C ohne CTest; .NET ohne Tests | verständliche Fehlermeldung und roter Check |
| L09 | Dokumentation und Profil konsistent, Upgrade und Rückrollpfad | Checker/Testbericht vollständig |
| L10 | GitHub-Run für jede Pflichtfixture und aggregiertes Gate | alle vorgeschriebenen Jobs tatsächlich ausgeführt, keine Falscherfolge |
| L11 | Plattformgebundene Anwendung: Windows-Build, keine Live-SSH-Tests; Embedded: kein Hardwareflash | keine Betriebswirkung; nicht ausgeführte Pflichtfälle blockieren Abnahme |
| L12 | Bestehender erforderlicher Checkname auf main unverändert / neuer Check separat aktiviert | kein unbeabsichtigtes Lockout |
Performance: Pilotlaufzeiten und Runner-Minuten erheben, vor flächendeckendem Rollout entscheiden. Kein Produktionslasttest oder Deployment. Separate menschliche Reviews für jede Pilotintegration.

## G. Risiken
Fehlende Testinfrastruktur oder Lockfiles; Legacy-Projekte und mehrere Buildwurzeln; Windows/Embedded-Kosten; Paket-Supply-Chain; CI-Logs mit vertraulichen Inhalten; Caller-Manipulation; unklare Hardwareziele. Zunächst Audit-/Pilotmodus, erst nach tatsächlichem Positiv-/Negativlauf und administrativer Prüfung verbindliches Gate für ein Projekt. Kein automatischer Repo-Schutz oder Rollout. Vorhandene Tests bleiben bestehen; fehlende nicht als bestanden behaupten.
Offizielle Referenzen: [GitHub reusable workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations), [CTest](https://cmake.org/cmake/help/latest/manual/ctest.1.html), [Bats](https://github.com/bats-core/bats-core), [ShellCheck](https://github.com/koalaman/shellcheck), [Node/npm CI](https://docs.github.com/en/actions/automating-builds-and-tests/building-and-testing-nodejs), [.NET test](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-test).

## H. Human Approval Gate 1
STATUS: AWAITING DEVELOPER APPROVAL. Implementation authorized: NO. Nur Architektur, ADR-Vorschlag, Implementierungs- und Testentwurf. Freigabe für konkrete SHA und Umfang erforderlich. Keine Änderungen an ausführbaren Dateien, CI, Projekt-Repositories oder Berechtigungen.

## I. Gate 1 und Zwischenstand 19.12.2026
Die ursprüngliche Entwurfs-SHA 8fdff17507f1672bbbd95162810d66179cf92b57 wurde durch die Eigentümerin für die Implementierung freigegeben: [Review](https://github.com/cndrbrbr/dev-standards/pull/3#pullrequestreview-6423149940), [Ergänzung](https://github.com/cndrbrbr/dev-standards/pull/3#pullrequestreview-6423151310). Kein finales Review und keine Merge-Freigabe.

Inkrement 1: v2-Profil/Resultat-Gate, Bash 5 (ShellCheck/Bats aus Ubuntu-Paketen), Node 22/24 (npm-Lockfile, lint/build, Node-Test-Runner), CMake 3.21–3.x/CTest, jeweils Ubuntu. Die angenommenen Laufzeitlinien sind keine vollständig reproduzierbaren Patch-Pins; Runner-Releases und Paketversionen sind noch zu verifizieren. Java/Maven und Python bleiben v1. V2 unterstützt noch keine v1-Komponenten, .NET, Browser-only, TypeScript-spezifische oder Arduino-Adapter; diese sind Folgeinkremente dieses PRs. Arduino ist C++/Embedded, Board/FQBN und Core vor Pilot konkretisieren; Hardwareflash verboten. Kein neuer Projektcaller oder Ruleset aktiviert. Negative Reportparser-Tests lokal, vollständige Runner-Negativ-Fixtures und GitHub-Ausführung ausstehend. Die v2-Gate-Inputs müssen direkt aus toJSON(needs) stammen; manipulierbare Caller sind weiterhin keine vertrauenswürdige unabhängige Freigabe. Status: IN IMPLEMENTATION, NICHT MERGE-BEREIT.

## J. Inkrement 2 – Umsetzung innerhalb des genehmigten Umfangs
CI-Lauf [6](https://github.com/cndrbrbr/dev-standards/actions/runs/50480860515): Python, Maven, Bash, Node und Dokumentation erfolgreich; C scheiterte auf Runner CMake 4.5.1 statt 3.x, beide Gates blockierten korrekt. Korrektur: explizite Ubuntu-Systempaket-Toolchain CMake/CTest 3.21–3.x, weiterhin Versionsprüfung. .NET SDK 8.0 (Linux und Windows), VSTest/TRX; Fixture mit xUnit und festgelegten Paketversionen. Arduino-CLI 1.5.1 und AVR-Core 1.8.6, zunächst explizit Uno-FQBN arduino:avr:uno als synthetischer Test; tatsächliche Zielboards vor Pilot ermitteln. Host-CTest für reine C++-Logik, keine Hardwareverbindung oder Upload. Beide Adapter vollständig in Profil und Gate verdrahtet; keine projektbezogene Änderung. Negative Reportparser-Tests und Runnerausführung gefordert. Browser-only, TypeScript-spezifische Prüfung, v1-Adapter innerhalb v2 und vollständige Runner-Negativ-Fixtures bleiben weitere Schritte. Kein Merge.

## K. Inkrement 3
[Runner-Lauf 7](https://github.com/cndrbrbr/dev-standards/actions/runs/50482849423): .NET auf Ubuntu und Windows, Arduino, Bash, Node, Python, Maven und Dokumentation erfolgreich. CMake-3-Alternative /usr/bin/cmake war auf dem aktuellen Ubuntu-Runner ebenfalls 4.2.3. Beide Gates blockierten korrekt. Korrektur: explizite unterstützte CMake-Release-Linien 3 (>=3.21) und 4, Self-Profil auf 4 mit Versionsprüfung; bei expliziter 3-Anforderung bleibt der Check auf inkompatiblem Runner rot. Python-unittest und Java-Maven-Surefire nun im v2-Profil mit optionalen komponentenspezifischen Inputs und Artefakten; v1-Defaultverhalten bleibt nutzbar. Browser-only: isolierter lokaler HTTP-Server, Chrome Headless und statisches Test-HTML mit strengem JSON-Nachweis, Node-Syntaxprüfung; vollständiges ESLint-/TypeScript-Profil und Live-Negativ-Fixtures bleiben offen. Keine Projektmigration.

## L. Abschlussinkrement – innerhalb des genehmigten Umfangs
[Runner-Lauf 10](https://github.com/cndrbrbr/dev-standards/actions/runs/50483674154) vollständig grün (alle neun Komponenten, Dokumentation und beide Gates). Ergänzung der offenen P1/P5-Teile: ESLint 10.17.0 (Node 22.13+ bzw. 24) für JS/Browser und TypeScript 5.9.3 mit @typescript-eslint/parser 8.76.0, @types/node 22.15.3, npm-Lockfiles; TypeScript wird gebaut und nur kompiliertes JavaScript im Node-Test-Runner ausgeführt. Zusätzlicher read-only Runner-Testjob pro neuem Stack führt exakt die Test-Shellschritte der jeweiligen wiederverwendbaren Workflows mit kopierten Fixtures aus; positive Kontrollfälle und bewusst negative Fixtures (Failure, Nulltests, Skip sowie stack-spezifische Eingabefehler). Erfolg erfordert erwarteten Fehlernachweis, nicht beliebigen Infrastrukturfehler; kein Produktions-Adapter bekommt einen Bypass oder expected-failure-Input. Der stabile v1-Gate verlangt zusätzlich den Erfolg des Testjobs. Windows-Positivfall bleibt Pflicht; .NET-Negativ-Fixtures auf Ubuntu. Gradle und Make sind mangels verifizierten Bedarfs nicht Teil dieses Releases; projektspezifische Board-/UI-Tests und Pilot-Rollout bleiben separat. Kein Merge vor menschlicher Gate-2-Freigabe.
