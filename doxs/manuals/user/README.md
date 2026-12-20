# Benutzerhandbuch – v0.1 Implementierungskandidat

## Zielgruppen und Nutzen
Entwickler, Repository-Verantwortliche und KI-Agenten verwenden gemeinsame CI-Standards, ohne Architektur und menschliche Kontrolle auszulagern.

## Erste Schritte
1. Bestehende arc42-Dokumentation, ADRs, Handbücher und Tests lesen.
2. Draft PR mit Architektur, Testkonzept, Änderungsumfang und Risiken erstellen.
3. Menschliche Freigabe für konkrete Entwurfs-SHA und Umfang einholen (Gate 1).
4. Implementieren und testen auf dem PR-Branch. Bei wesentlicher Abweichung neue Freigabe.
5. Actions-Checks öffnen, Ergebnisse und Artefakte prüfen. Fehlgeschlagene und nicht ausgeführte Tests offen berichten.
6. Aktuelle Dokumentation, Tests, Risiken und Abweichungen im PR nachweisen.
7. Unabhängige menschliche finale GitHub-APPROVED-Review auf aktuellem Head (Gate 2). ADR-007 erlaubt der KI den Merge des exakt freigegebenen Head über bestehende Identität. Nach Annahme von ADR-008 darf der menschliche Reviewer letzter Pusher sein, aber nicht PR-Autor; ein neues reviewbares Update erfordert erneute Freigabe. Die KI erteilt niemals das menschliche Review.

## Funktionen / Beispiele
- Python: unittest entdecken und ausführen; keine Tests oder übersprungene Tests gelten als Fehler.
- Maven: verify mit erlaubtem Maven-Profil, JDK und Projektpfad; fehlende oder übersprungene Surefire-Tests gelten als Fehler.
- Dokumentation: Profil auswählen und formale Pfade, zwölf arc42-Kapitel, ADR-Metadaten, einfache relative Links prüfen.
- Ausnahmen: benannten Dokumentcheck, Begründung, Verantwortliche und ISO-Ablaufdatum im Profil eintragen. Im JSON-Bericht als waived sichtbar. Abgelaufene/ungültige Ausnahmen sind Fehler. Keine Ausnahmen für Build- und Gate-Pflichtchecks.
- Quality Gate: Erfolg nur wenn Build und Dokumentation success melden; Skips, Fehler, Abbruch oder fehlende Werte führen zum Fehler.

## Fehler und Einschränkungen
Check-Status ist keine menschliche Freigabe. Inhaltliche Dokumentqualität und Architekturkonformität bedürfen der Review. Nicht alle Projekte sind mit unittest/Maven kompatibel; eigene Profile und fachlich geeignete Build-/Testbefehle müssen beim Pilot geprüft werden. Keine automatische Einrichtung von Branch-Schutz, keine private Audit-Übersicht, kein Release oder Deployment. Ein Angreifer mit Schreibrechten am Caller kann die lokale Policy umgehen, wenn diese nicht separat geschützt ist.

## Polyglot v2 – Inkrement 1
Mehrere deklarierte Komponenten mit eindeutiger ID und sicherem relativem Arbeitsverzeichnis. Bash erfordert .sh-Dateien und Bats-Tests; Node erfordert package-lock.json, lint/build-Skripte und Node-Test-Runner-Tests; CMake erfordert registrierte CTest-Fälle. Nulltests, Skips und fehlende Ergebnisse sind Fehler. V2 ist noch kein vollständiges Release; Python/Java weiter über v1, .NET, Browser und Arduino folgen. Siehe [Plan](../../proposals/polyglot-ci-v2.md).

### Inkrement 2
C#/.NET 8 mit synthetischen xUnit-Tests, TRX-Auswertung und Linux-/Windows-Testjobs; Arduino Uno: Sketch kompilieren und reine Logik auf dem Host mit CTest testen, kein Flashen. Das Uno-Board ist nur eine generische Fixture, keine Festlegung für deine Projekte. Bis Runnernachweise vorliegen kein produktiver Einsatz.

### Inkrement 3
Python und Java/Maven lassen sich nun im selben v2-Profil neben .NET, Bash, Node, Arduino und C deklarieren. Browser-only JavaScript wird mit einem lokal gestarteten Testserver, einem echten Headless-Browser und einem maschinenlesbaren, nichtleeren Testreport geprüft. Nicht mit einem vollständigen projektbezogenen Lint-/TypeScript-Build verwechseln. Keine produktive Integration vor Runnernachweisen.

### Abschlussinkrement
Node/npm, Browser-JavaScript und TypeScript verlangen einen echten lint-Befehl und ein Lockfile. TypeScript wird gebaut; nur kompilierte Testdateien werden getestet. Fehlende, leere, fehlgeschlagene oder übersprungene Testfälle sperren die komponentenübergreifende Freigabe. Der Self-CI-Negativtestjob überprüft mit synthetischen Testkopien, dass echte Adapterfehler nicht durchrutschen. Keine Projektmigration ohne eigenen genehmigten Rollout.

## ADR-009 – Minecraft-Ausnahme
Für ausdrücklich im [Register](../../architecture/adr/README.md) freigegebene Projekte ist nach menschlicher Annahme und lokaler Adoption der Policy kein verpflichtender technischer Merge-Schutz mehr erforderlich. GitHub Actions laufen weiterhin und melden echte Ergebnisse. Menschen entscheiden über Merges im Rahmen der tatsächlichen Repository-Regeln; die KI darf weiterhin nur nach Gate 1, unabhängiger autorisierter menschlicher APPROVED-Review (nicht der PR-Autor) auf dem finalen Head und vollständig erfolgreichen Soll-Checks mergen. Auch vorhandene Regeln, Gesprächsauflösung, Aktualität und SHA-Bindung bleiben Pflicht. Ohne technische Sperre kann GitHub menschliche Merges trotz fehlender Review oder roter CI zulassen; dies ist keine Freigabe für KI-Merges. Keine Selbstfreigabe oder Regelumgehung. Unklare Ausnahmeevidenz sperrt die KI; übrige Projekte unverändert.

PR #8 schlägt sieben zusätzliche Minecraft-Repositories vor (Ziel: 23); erst nach menschlichem zentralem Merge und lokaler Adoption gilt die Ausnahme für das jeweilige Projekt. Alle bisherigen CI- und menschlichen Freigabepflichten für KI-Merges bleiben bestehen. Die Registrierung allein ändert keine Schutzregeln. Ohne technische Sperre kann ein Mensch ggf. trotz roter CI oder fehlender Review mergen; die KI darf dies nicht. Kein Projektrollout in diesem PR.

## Maven-Profile mit Versionsnummer (PR #9, Kandidat)
Profilnamen mit Punkt wie `mc-26.3` sind in der Maven-CI zulässig, sobald das Projekt auf eine Standardversion mit dieser Änderung gepinnt ist. Meldet das Quality Gate `mandatory check not successful`, ist das Profil in Ordnung und ein vorgelagerter Job fehlgeschlagen oder übersprungen: zuerst dessen Log öffnen. Weitere Meldungen stehen im [Administratorhandbuch](../administration/README.md).
