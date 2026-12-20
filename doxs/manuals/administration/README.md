# Administratorhandbuch – v0.1 Implementierungskandidat

## Systemübersicht und Voraussetzungen
GitHub.com Repository, GitHub-hosted Ubuntu Runner, GitHub Actions aktiviert, Python 3.11–3.13 (lokal empfohlen 3.12), Maven und Temurin JDK 17/21/25 für Java. Keine produktiven Datenbanken, eigene Ports oder Dienste. Testartefakte in den jeweiligen Caller-Repositories, 7 Tage Aufbewahrung. Tarif/Minuten und Actions-Richtlinien vor Pilot prüfen.

## Installation und Konfiguration
Nach menschlichem Merge und Veröffentlichung der geprüften Version im Zielprojekt ein Profil nach `profiles/schema.json` und einen lokalen Caller auf Feature-Branch anlegen. Bestehende Pfade und ADRs respektieren, nicht überschreiben. Pinne jeden reusable Workflow auf denselben vollständigen SHA; verwende diesen SHA auch als policy-sha. Keine Secrets oder internen Projekte in der öffentlichen Standardbibliothek. Inputs sind erlaubte Runtime, Maven-Profil, Projektverzeichnis, Python Install-Option und Profilpfad. Python v1 erwartet unittest-discover in tests; Maven v1 erwartet Surefire-Berichte. Andere Testframeworks erst nach projektspezifischem Entwurf.

Beispiel (PLATZHALTER_SHA überall durch denselben geprüften 40-stelligen Commit ersetzen; vor Pilot nicht aktivieren):
```yaml
name: Project CI
on: [pull_request]
permissions:
  contents: read
jobs:
  build:
    uses: cndrbrbr/dev-standards/.github/workflows/python-ci.yml@PLATZHALTER_SHA
    with:
      python-version: '3.12'
  docs:
    uses: cndrbrbr/dev-standards/.github/workflows/documentation.yml@PLATZHALTER_SHA
    with:
      policy-sha: PLATZHALTER_SHA
      profile: profiles/self.json
  gate:
    if: always()
    needs: [build, docs]
    uses: cndrbrbr/dev-standards/.github/workflows/quality-gate.yml@PLATZHALTER_SHA
    with:
      build-result: ${{ needs.build.result }}
      documentation-result: ${{ needs.docs.result }}
```
Für Maven den Build-Workflow und seine Inputs ersetzen. Ein lokaler Caller muss die fest verdrahteten build/docs Ergebnisse mit always() weiterreichen. Die Profilruntime ist dokumentarisch; der Caller muss konsistent konfiguriert und reviewed werden. Gleiche Policy-SHA und Workflow-Pins sind manuell zu prüfen. Dokumentationschecker nutzt keine externen Bibliotheken. Markdown-Prüfung umfasst einfache relative Inline-Links, nicht Anker, Referenzlinks, URLs oder vollständige Markdown-Semantik.

## Betrieb und Berechtigungen
Standardjobs: contents: read, kein persistiertes Checkout-Token, keine Secrets, keine selbst gehosteten Runner, keine produktiven Endpunkte. Änderungen an Caller, Regeln und Policy-Pins nur nach menschlicher Review. Keine PR-Ausführung mit pull_request_target oder privilegierten Tokens. Vertraulichkeit der Caller-Logs und Artefakte vor Test mit privaten Projekten prüfen; keine echten Geheimnisse in Fixtures.
Nach erfolgreichem und absichtlich fehlerhaftem Testlauf kann Admin den tatsächlich angezeigten Gate-Check in Branch Protection/Rulesets als verpflichtend setzen (abhängig von Tarif/Sichtbarkeit). Require PR/Review, keine Force-Pushes, Bypass minimieren. Der Workflow selbst kann lokale Änderungen nicht sperren, und ein manipulierbarer Caller kann Resultate falsch übergeben. Deshalb nie als unabhängige Freigabe ausgeben. Gate 1 und Gate 2 sind weiterhin manuell. Keine Einstellung wird in v1 automatisch geändert.

## Monitoring und Fehlerbehebung
Actions-Tab: Job-Logs und Artefakte python-test-report, maven-test-report, documentation-report prüfen. Fehlender Test, Skip oder Build-/Dokufehlermeldung blockiert das Gate. Profilfehler korrigieren, bei Änderung des genehmigten Umfangs erneut Freigabe einholen. Unvollständige Run-Daten nicht als Erfolg interpretieren. Maven/Runner-Fehler separat vom Codefehler bewerten. Keine generelle Aussage zur Sicherheit oder Architekturkonformität aus einem grünen Strukturcheck ableiten.

## Backup, Updates, Rollback und Deinstallation
Code, Profile, Regeln und Dokumentation sind versioniert; GitHub-Konfiguration separat dokumentieren. Neue Version zunächst an Fixtures testen, pin-update PR mit menschlicher Review. Rollback per PR auf früheren bekannten SHA; bei fehlerhafter Policy keine Schutzregeln abschalten. Zum Entfernen Caller und erforderlichen Check koordiniert durch Admin ändern; keine automatische Deinstallation.

## Polyglot v2 – Inkrement 1 (nicht für produktiven Rollout freigegeben)
Beispiel: [Profil](../../../profiles/polyglot-example.json), [Schema](../../../profiles/schema-v2.json). Komponenten-IDs müssen exakt den Caller-Job-IDs entsprechen; documentation ist reserviert. Feste Adapterjobs erhalten directory, component-id und runtime aus reviewed Konfiguration. Gate v2 muss always() und needs mit sämtlichen Komponenten und documentation setzen; needs-json ist unverändert `toJSON(needs)`, policy-sha derselbe gepinnte Standard-Commit. Kein manueller Erfolgsstring. Profile und Caller-Konsistenz müssen weiterhin reviewed werden. Bestehende v1-Caller unverändert. Kein Aktivieren neuer Pflichtchecks vor positiven und negativen Runnernachweisen. Bash 5, Node 22/24 und CMake 3.21–3.x werden zunächst auf Ubuntu erprobt, Runner-Pakete nicht vollständig patchgepinnt. Keine produktive Integration bis Abschluss der fehlenden Adapter und Tests. Arduino-Board und Core separat ermitteln; niemals flashen.

### Inkrement 2
`dotnet-ci.yml`: runtime 8.0, runner ubuntu-latest/windows-latest, .NET-8-Projekt oder Solution im Komponentenverzeichnis, restore/build/test und TRX. Hosted Runner wird aus fester Allowlist gewählt. Echte Windows-UI-Tests sind nicht Bestandteil der generischen Fixture. `arduino-ci.yml`: runtime uno-avr-1.8.6 entspricht Arduino CLI 1.5.1, AVR-Core 1.8.6 und FQBN arduino:avr:uno. Sketch-Verzeichnis und host-tests/CMakeLists.txt erforderlich, kein Upload, kein Hardwaretest. Für andere Boards Core/FQBN und Abhängigkeiten per reviewed Änderung aufnehmen, nicht ungeprüft verallgemeinern. CMake-Adapter wählt explizit /usr/bin/cmake und /usr/bin/ctest aus Ubuntu-Paketen mit Versionskontrolle. Alle neuen Komponenten müssen im v2-Gate direkt in needs enthalten sein.

### Inkrement 3
V2-Komponenten python (3.11/3.12/3.13, unittest) und java-maven (17/21/25, surefire) nutzen die bestehenden wiederverwendbaren Workflows mit optionalem project-directory und component-id. Die bisherigen Artifact-Namen ohne ID bleiben erhalten; v2-Caller setzen eindeutige IDs. Maven führt clean verify aus, um alte Reports nicht mitzuwerten. CMake runtime 3 (>=3.21) oder 4 explizit wählen; Example nutzt 4, System-CMake-3 war auf dem aktuellen Runner nicht verfügbar, keine stillschweigende Version-Fallback-Regel. Browser-Komponente javascript-browser (Node 22/24, chrome-dom) benötigt tests/index.html und einen finalen pre-Report mit id standards-test-report, JSON-Array eindeutiger Testnamen und status passed; fehlende/leere/fehlerhafte/skipped Reports blockieren. Der HTTP-Testserver bindet ausschließlich an 127.0.0.1; keine produktive URL, keine Browser- oder API-Secrets. Syntaxprüfung ist kein vollständiges Lint. Der Browser stammt vom Runner, keine vollständige Browser-Patch-Pinnung. Nicht für produktiven Rollout freigegeben.

### Abschlussinkrement (Kandidat)
Node und Browser: npm ci --ignore-scripts und verpflichtender lint-Befehl, Fixture ESLint 10.17.0; Node >=22.13 oder 24 aus freigegebener Release-Linie. TypeScript: stack typescript-node, test_mode typescript-compiled-test, npm-Lockfile, lint und build mit tsc (5.9.3), anschließend Node-Test-Runner über dist/**/*.test.js. dist wird vor Build in der ephemeren Arbeitskopie bereinigt; eine symbolische Verknüpfung wird abgelehnt. Leere/fehlende Tests, auch reine Datei-Subtests ohne benannte Tests, blockieren. Browser-Tests benötigen tests/index.html; keine entfernten Produktivressourcen. Positive und echte negative Adapter-Shellschritte laufen mit festen Fixtures im Self-CI-Matrixjob; jeder erwartete Nichtnull-Exit muss passende Fehlerdiagnose enthalten, sonst blockiert der stabile Gate. Kein erwarteter-Fehler-Modus in produktiven Adaptern. [V2-Profilvorlage](../../../templates/profile-v2.json) anpassen, keine unverifizierten Caller- oder Rule-Änderungen.

Polyglot v2 ist seit PR #3 in main verfügbar; [Run 11](https://github.com/cndrbrbr/dev-standards/actions/runs/50486087424) war vollständig grün. Historische Zwischenstände sind keine aktuellen offenen generischen Adaptertests. Projektspezifische Integration weiterhin separat genehmigen.

## Gate-2-Ausführung (ADR-007 angenommen; ADR-008 Kandidat)

Die bestehende Identität und deren Rechte unverändert nutzen. Vor einem KI-Merge: auf geschütztem Zielbranch wirksame Policy, unabhängige aktuelle menschliche APPROVED-Review mit Schreibberechtigung und verschieden vom PR-Autor (nach Annahme von ADR-008 darf der Reviewer letzter Pusher sein), tatsächliche Menschlichkeit, alle Pflichtchecks mit vertrauenswürdigem Ursprung, Gesprächsauflösung, up-to-date und mergeable prüfen; kein Draft und kein Bypass. Fehlende/unklare Metadaten oder nicht erfolgreiche Check-Resultate sperren. Merge-API mit exakter expected_head_sha; bei Konflikt oder Ablehnung stoppen, nicht blind erneut ausführen. Keine Regeländerung, Review-Dismissal, Force-Push oder zusätzliche App-/Token-Rechte. Review-URL, SHA, Checks, tatsächlicher Actor und Merge-SHA erfassen, private Daten privat halten. Konto-Attribution allein belegt keine menschliche Prüfung. ADR-007 ist angenommen. Die technische Variante A ist aktiv: mindestens eine Fremdfreigabe, Stale-Review-Dismissal, Gesprächsauflösung, aktueller Branch, Pflichtcheck gate / quality-gate-v1 und keine Bypass-Einträge; Require approval of the most recent reviewable push ist deaktiviert. ADR-008 synchronisiert die KI-Regel nach Annahme auf main. Keine weiteren administrativen Änderungen in diesem PR.

## ADR-009 – Minecraft-Projekte ohne verpflichtende technische Merge-Sperre
Vor Rollout exakten Repository-Namen und Minecraft-Zweck gegen das eigentümergenehmigte [ADR-009-Register](../../architecture/adr/README.md) und die akzeptierte Zielbranch-Policy prüfen. Bei registrierten Projekten keine verpflichtende Merge-Sperre neu aktivieren; vorhandene Regeln bleiben unverändert und werden eingehalten. Keine Regeln zur Ermöglichung eines konkreten Merge abschalten. Nicht registrierte Projekte wie bisher schützen. CI-Caller und Quality Gate unverändert ausführen und Ergebnisse melden. Für einen KI-Merge unabhängig vom GitHub-Enforcement alle Soll-Checks (nichtleere Vereinigung aus akzeptierter Projekt-Policy und vorhandenen Regeln) mit vertrauenswürdigem Ursprung auf dem aktuellen SHA nachweisen. Tatsächliche Regelkonfiguration einschließlich etwaiger fehlender Schutzregeln sowie Einhaltung aller bestehenden Regeln verifizieren; bei Unklarheit stoppen. Das reine Modell `scripts/merge-evidence.py` verlangt explizites `protection_active` (bool); für die Ausnahme zusätzlich den separat verifizierten Kontext `trusted_exception` mit Repository, akzeptierter Ausnahmepolicy, Policy-/Regelchecks und Einhaltung bestehender Regeln. Niemals aus PR-Daten ableiten. Alle weiteren Gate-2-Bedingungen und Audit unverändert; Entscheidung, Regelzustand und Checknachweise dokumentieren. Ohne technische Sperre können Menschen ggf. ohne Review/bei roter CI mergen. Lokale Modelltests ersetzen keinen Live-Nachweis. Erst nach menschlicher Annahme der Policy und lokaler Adoption wirksam; dieses PR ändert keine GitHub-Einstellungen.

### Registererweiterung und lokale Adoption (PR #8)
Der Kandidat erweitert das Register auf 23 exakte Namen. Vor lokaler Adoption menschlichen zentralen Merge und akzeptierte Revision prüfen; Ist-Policy, arc42, ADRs, Handbücher, PR-Templates, CI und tatsächliche Regeln lesend inventarisieren. RoboFortress zuerst, weitere registrierte Projekte nach Ist-Prüfung; bereits korrekte Adoption nicht wiederholen. Je Projekt gesonderten Draft mit Gate 1, Regression, vollständigen grünen Sollchecks und unabhängiger Gate-2-Review vorbereiten; menschlicher Adoptionsmerge nach bisheriger Policy. Akzeptierte zentrale Revision lokal dokumentieren. CI und vorhandene Regeln unverändert; keine Ausnahmeevidenz aus PR-Daten, fehlende Adoption sperrt KI-Merge ohne aktiven Schutz. Audit mit Review-URL, Head, Check-Ergebnissen, tatsächlichem Regelzustand, Actor und Merge-SHA. Kein lokaler Rollout in PR #8; administrative Änderungen nur nach gesonderter ausdrücklicher Freigabe. Hosting-, Backup- und Monitoring-Risiken gesondert beurteilen.

## Maven-Profilnamen und Gate-Meldungen (PR #9, Kandidat)
`maven-profile` (Workflow) und `build_profile` (V1-Profil): leer oder Buchstabe, Ziffer oder `_` am Anfang, danach zusätzlich `.` und `-`, zum Beispiel `mc-26.3`. Nicht erlaubt sind ein führender Bindestrich, mehrere Profile mit Komma und Sonderzeichen. Schreibweise gegen die `pom.xml` prüfen: Bei einem unbekannten Profil warnt Maven nur und baut die Standardvariante.

| Meldung des Checkers | Bedeutung |
|---|---|
| `unable to load valid profile` | Profildatei fehlt, ist unlesbar oder ungültig |
| `mandatory check not successful` | Profil gültig, aber mindestens ein Komponenten- oder Dokumentationsjob nicht erfolgreich; dessen Log prüfen |
| `component result set differs from profile` | Job-IDs im Caller (`needs`) und Komponenten-IDs im Profil stimmen nicht überein |
| `invalid results JSON` | `needs-json` ist kein gültiges `toJSON(needs)` |

Jede Meldung sperrt das Gate. Projekte erhalten die Änderung erst nach menschlichem Merge und eigenem reviewten Pin-Update.
