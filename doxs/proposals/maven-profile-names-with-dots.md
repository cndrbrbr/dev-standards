# Maven-Profilnamen mit Punkt und eindeutige Gate-Fehlermeldung (Entwurf)
Datum: 2026-12-20. STATUS: Gate 1 erteilt; Implementierungskandidat, Gate 2 ausstehend.

## Ausgangslage
Basis: main `f2e60e2f0a11225deab6996c5f24a5afe690d12d`. Anlass: [CaveCompass PR #1](https://github.com/cndrbrbr/cavecompass/pull/1), Head `bb7423cee5a5a52955153d39774ad5a68095547a`, [CI-Lauf](https://github.com/cndrbrbr/cavecompass/actions/runs/50621026214).

1. **Profilname abgelehnt:** `java-maven-ci.yml` prüft `maven-profile` gegen `^[A-Za-z0-9_-]*$`. `mc-26.3` und `mc-26.4` enthalten einen Punkt; beide Jobs enden im Schritt „Validate parameters“ mit Exit 1, bevor Maven startet. Der Job ohne Profil ist grün. Dieselbe Zeichenmenge steht in `scripts/check-standards.py` (V1 `build_profile`) und `profiles/schema.json`.
2. **Irreführende Folgemeldung:** `quality-gate-v2` sperrt zu Recht, meldet aber „unable to load valid profile“. `main()` behandelt Profil-Ladefehler und nicht erfolgreiche Pflichtchecks in demselben `except`. Lokal reproduziert: gleiches Profil mit drei `success`-Ergebnissen besteht, mit zwei `failure`-Ergebnissen erscheint diese Meldung.

Betroffene registrierte Repositories laut Lesen ihrer `pom.xml` auf dem Standardbranch (20.12.2026): `cavecompass`, `geomaptools`, `script4kids`, jeweils mit `mc-26.3` und `mc-26.4`. Nicht registrierte Repositories wurden nicht geprüft.

## Entscheidungsvorschlag
Nachtrag zu ADR-006, kein neuer ADR: Die Adapterarchitektur bleibt, nur die erlaubte Zeichenmenge wird präzisiert.

- Neue Regel an allen drei Stellen: leer oder `[A-Za-z0-9_][A-Za-z0-9_.-]*`.
- Der Punkt ist ab dem zweiten Zeichen erlaubt. Komma, `!`, `+`, `?`, Leerzeichen, Zeilenumbruch und Shell-Zeichen bleiben gesperrt.
- **Bewusste Verschärfung:** Ein führender Bindestrich war bisher erlaubt und wird gesperrt, weil Maven `-P-name` als Deaktivierung eines Profils versteht.
- Der Wert bleibt Umgebungsvariable und wird weiterhin als ein gequotetes Argument übergeben.

Alternativen: Maven-Profile in den Projekten umbenennen (ändert je Projekt `pom.xml` und Build-/Release-Workflow, nicht ursächlich); Profilprüfung entfernen (abgelehnt, Eingaben bleiben begrenzt); feste Liste erlaubter Profile (Pflegeaufwand je Minecraft-Version).

## Geplanter Umfang (erst nach Gate 1)
| Pfad | Änderung |
|---|---|
| `.github/workflows/java-maven-ci.yml` | Regex für `PROFILE` |
| `scripts/check-standards.py` | Regex für `build_profile`; Profil-Ladefehler und Ergebnisfehler getrennt melden, z. B. „mandatory check not successful“. Weiterhin fail-closed, Exit 1, gleiche Report-Felder |
| `profiles/schema.json` | gleiches Muster für `build_profile` |
| `tests/unit/test_checker.py` | Positiv-/Negativfälle für `build_profile`, Fehlermeldungen |
| `tests/integration/test_gate.py` | Regex aus dem Workflow extrahieren und in Bash ausführen; Gleichheit der drei Stellen prüfen |
| `tests/fixtures/maven/pom.xml` | Profil `fixture-1.0` |
| `.github/workflows/ci.yml` | zusätzlicher Job `maven_dotted_profile` mit diesem Profil, verpflichtend im stabilen `gate`; bestehender Job ohne Profil bleibt |
| `doxs/architecture/adr/README.md`, `doxs/architecture/arc42/README.md` | Nachtrag zu ADR-006 |
| `doxs/manuals/administration/README.md`, `doxs/manuals/user/README.md` | erlaubte Profilnamen, Bedeutung der Fehlermeldungen |
| `doxs/testing/` (vier Dateien) | Testfälle, Strategie, Zuordnung, tatsächliche Ergebnisse |
| diese Datei | Freigabe- und Implementierungsnachweise |

Nicht im Umfang: Ausnahmeregister, `merge-evidence.py`, AGENTS.md, Templates, V2-Profilschema, Schutzregeln, Einstellungen und Änderungen in Projekt-Repositories.

## Testplan
| ID | Abnahme |
|---|---|
| D1 | Erlaubt: leer, `mc-26.3`, `mc-26.4`, `release`, `a_b-1.0` |
| D2 | Gesperrt: `-x`, `.x`, `!x`, `a,b`, `a b`, `a/b`, `$(id)`, `a;b`, Wert mit Zeilenumbruch |
| D3 | Workflow, Checker und Schema entscheiden für alle Werte aus D1/D2 gleich |
| D4 | Gültiges Profil mit `failure`, `skipped` oder fehlendem Ergebnis: Exit 1 und Meldung zum Pflichtcheck; defektes Profil: Exit 1 und Meldung zum Profil; ungültiges Ergebnis-JSON: Exit 1 |
| D5 | `maven_dotted_profile` läuft mit nichtleerem Surefire-Report; Aktivierung von `fixture-1.0` nachweisen |
| D6 | `python -m unittest discover -s tests -v`, Checker mit `profiles/self.json` und `profiles/polyglot-example.json`, vollständige Self-CI auf finalem Head |

## Auswirkungen und Risiken
- Bestehende Nutzer sind an einen Commit-SHA gebunden; nichts ändert sich ohne eigenes Pin-Update.
- Ein Nutzer mit führendem Bindestrich im Profilnamen würde nach dem Pin-Update gesperrt. In den registrierten Repositories wurde keiner gefunden.
- **Bestehende Lücke, hier nicht behoben:** Bei einem unbekannten Profil gibt Maven nur eine Warnung aus und baut die Standardvariante. Ein Tippfehler im Profilnamen könnte so grün werden. Vorschlag: gesondert entscheiden.
- Rücknahme: Revert-PR; Projekte bleiben auf ihrem bisherigen Pin.

## Folgeschritte (eigene Freigaben)
Nach dem Merge den Pin in CaveCompass PR #1 auf den neuen Merge-SHA setzen. Das ist eine Abweichung vom dort freigegebenen Umfang und braucht erneut Gate 1. `geomaptools` und `script4kids` verwenden bei ihrer Adoption direkt den neuen Pin.

## Freigaben
- [x] Gate 1: am 20.12.2026 im Chat ausdrücklich erteilt für cndrbrbr/dev-standards#9, Entwurfs-SHA `7e0d981ddcf8c1de0a6180b3b1f52bffe2b5efa8`, Umfang laut diesem Entwurf. Keine GitHub-Review.
- [ ] Gate 2: unabhängige menschliche APPROVED-Review auf finalem Head, alle Pflichtchecks erfolgreich
