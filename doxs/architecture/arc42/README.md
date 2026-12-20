# arc42 – dev-standards
**Status: Implementierungskandidat · 19.12.2026 · Version 0.1**

## 1. Einführung und Ziele
Ist-Stand: Das neue Repository enthält auf main lediglich eine README (Initialcommit 0d6bcb1). Es existieren dort keine belegten CI-Regeln, ADRs, Handbücher oder Tests. Die nachfolgenden Aussagen beschreiben die Zielarchitektur, nicht implementierte Fähigkeiten.

Ziel ist eine persönliche Software Factory: wiederverwendbare GitHub Actions, verifizierbare Qualitätsnachweise und menschlich kontrollierte KI-Entwicklung für heterogene Projekte.
| ID | Ziel / Abnahmekriterium |
|---|---|
| R1 | Ein versionierter, wiederverwendbarer CI-Kern für Python, Java/Maven; Pilotprojekte verwenden schlanke Caller. |
| R2 | Architektur, ADR, Testkonzept und beide Handbücher werden als versionierte Liefergegenstände nachgewiesen. |
| R3 | Freigabe des konkreten Entwurfs durch einen berechtigten Menschen vor Implementierung; separate menschliche Merge-Freigabe. |
| R4 | Build/Test/Policy-Ergebnisse sind pro PR reproduzierbar, nachvollziehbar und blockieren bei Pflichtfehlern den Merge, soweit die Repository-Konfiguration dies erlaubt. |
| R5 | Kein Geheimnis und kein privater Projektinhalt wird über die öffentliche Standardbibliothek veröffentlicht. |
| R6 | Abweichungen sind explizit dokumentiert; bestehende Projektstrukturen und akzeptierte ADRs bleiben erhalten. |
| R7 | Standards können kontrolliert aktualisiert, getestet und zurückgerollt werden. |

Stakeholder: Repository-Eigentümerin (Architektur, Freigaben, Merge), Entwickler, KI-Agenten (Entwurf/Implementierung, nach Annahme der Policy auch Merge-Ausführung), GitHub Actions (Prüfung), Administratoren (Betrieb).

## 2. Randbedingungen
- GitHub-gehostete Workflows und unterschiedliche öffentliche/private Repositories; keine Annahme eines bezahlten Tarifs.
- Policy nach Architecture First / Documentation Before Implementation / Human in Control; bestehende lokale Regeln haben Vorrang. Entscheidungen für den Implementierungsumfang wurden im Chat freigegeben; endgültige Review ausstehend.
- Default-Zielstruktur ist doxs/; vorhandene Dokumentationspfade werden über Profile abgebildet, nicht zwangsweise verschoben.
- Zentrale generische Workflows sollen öffentlich sein; dev-standards ist öffentlich. Sichtbarkeitsänderung ist eigenständige administrative Aufgabe.
- Keine produktiven Zugangsdaten, Kundendaten, internen Inventare oder Deployments in v1.
- Architekturprüfung und fachliche Aktualität bleiben menschliche Aufgaben; bloße Dateiexistenz ist kein Qualitätsnachweis.

## 3. Kontextabgrenzung
```mermaid
flowchart LR
  H[Mensch] -->|Entwurf freigeben / Review| P[Projekt-Pull-Request]
  A[KI-Agent] -->|Entwurf; freigegebene Änderung| P
  P -->|workflow_call, gepinnte Version| S[dev-standards]
  S --> J[GitHub Actions Runner]
  J -->|Checks und Testartefakte| P
  P -->|nach menschlichem Review| M[Geschützter Hauptbranch]
  Q[Privates Audit-System - später] -->|Lesender API-Zugriff| P
```
Schnittstellen: PR-Metadaten/Reviews/Commit-SHAs, Workflow-Inputs, Check Runs, Actions-Artefakte, GitHub Repository-Regeln. Kein direkter Zugriff auf produktive Systeme in v1.

## 4. Lösungsstrategie
Reusable Workflows mit workflow_call, expliziten Inputs für Runtime, Build-Tool und Dokumentationspfade; keine frei ausführbaren Shell-Inputs. Aufruf per immutable Commit-SHA; Update über geprüften PR, Release-Tag dient der Orientierung. Ein stabil benannter Quality-Gate-Check aggregiert erwartete Teilchecks und meldet fehlende oder übersprungene Pflichtprüfungen als Fehler. PR-Caller gehören zum jeweiligen Projekt und müssen gegen unautorisierte Änderung geschützt werden.
Zunächst Audit/Warnmodus zur Bestandsaufnahme, dann verbindliche Gates nach erfolgreichem Negativtest. Altprojekte erhalten begründete zeitlich befristete Ausnahmen. Keine generelle Pflicht zur Umstrukturierung.

## 5. Bausteinsicht
| Baustein (geplant) | Verantwortung |
|---|---|
| .github/workflows/python-ci.yml | Python installieren, projektspezifische Tests und optional Lint ausführen, Ergebnisse speichern |
| .github/workflows/java-maven-ci.yml | Maven-Build und Tests mit definiertem JDK/Profil |
| .github/workflows/documentation.yml | Markdown-Links, Profilpfade, Pflichtkapitel und ADR-Metadaten prüfen |
| .github/workflows/quality-gate.yml | Stabile aggregierte Entscheidung und Check-Zusammenfassung |
| scripts/check-standards.py | Deterministische Policy-Prüfung mit Fehlercodes/JSON |
| templates/ | AGENTS-, ADR-, PR-, Profil- und Handbuchvorlagen |
| Projektprofil | Version, Stack, Pfade, verpflichtende Checks, begründete Ausnahmen |
| Approval-Verifier (später) | Vertrauenswürdige Prüfung von Freigabeidentität, Entwurfs-SHA und Geltungsbereich |
| Audit (später, privat) | Lesender Inventar- und Qualitätsbericht ohne Veröffentlichung privater Metadaten |

## 6. Laufzeitsicht
```mermaid
sequenceDiagram
  participant A as Agent
  participant H as Mensch
  participant G as GitHub
  participant C as CI
  A->>G: Draft PR mit Architektur/ADR/Testentwurf
  C->>G: Formale Entwurfsprüfung (nur Dokumentation)
  H->>G: Explizite Freigabe des Entwurfs-SHA und Umfangs
  A->>G: Implementierungscommits im selben PR
  C->>G: Build, Test, Dokumentation und Policy-Status
  H->>G: Review des aktuellen Stands
  A->>G: Merge mit erwarteter Head-SHA nach menschlicher Freigabe und erfolgreichen Pflichtchecks
```
Gate 1 ist eine Freigabe des Plans, nicht des späteren Code-SHA. Wesentliche Abweichungen invalidieren die Planfreigabe. Nach Gate 2 werden Reviews bei neuer relevanter Änderung erneut erforderlich (je nach GitHub-Einstellungen). Der Verifier muss vertrauenswürdige Basisregeln verwenden, nicht PR-veränderte Policy. Ein Agent mit bereits erteilten Schreibrechten kann lokal schreiben oder auf Feature-Branches pushen; CI erkennt nachträglich, verhindert das nicht. Strikte Schreibsperre erfordert getrennte Identitäten und eine außerhalb des Agenteneinflusses kontrollierte Berechtigungsvergabe; nicht Teil von v1.

## 7. Verteilungssicht
GitHub.com beherbergt zentrale Workflows und Projekt-Repositories. GitHub-hosted Runner führen PR-Tests mit minimalen Berechtigungen (contents: read) aus. Separater vertrauenswürdiger Kontext für Freigabe-Metadaten, niemals PR-Code mit erhöhten Rechten ausführen. Keine Self-hosted Runner, privaten Tokens oder Produktionsnetzwerke in untrusted PR-Jobs. Artefakte bleiben im jeweiligen Repository; Aufbewahrung und private Minutenkontingente werden pro Pilot festgelegt.

## 8. Querschnittliche Konzepte
- **Identität:** menschliche Freigabe mit überprüfter Berechtigung und dokumentiertem Entwurfs-Commit, keine Freigabe durch den Agenten.
- **Konfiguration:** versioniertes Profil; sichere Defaults; keine Secrets in Profilen.
- **Supply Chain:** externe Actions auf volle SHAs pinnen; Updates reviewen; minimale Permissions, keine automatische Secret-Vererbung.
- **Dokumentation:** vorhandene Pfade respektieren; arc42, ADR, Testnachweise und Handbücher getrennt prüfen. Inhaltliche Prüfung explizit im Review.
- **Betrieb:** kurze PR-Checks, Timeout/Concurrency, längere Prüfungen geplant; Testberichte ohne Geheimnisse.
- **Fehlerbehandlung:** Pflichtchecks fail-closed; vor Aktivierung erforderlicher Checks erfolgreicher und absichtlich fehlerhafter Testlauf; keine stille Ausnahme.

## 9. Architekturentscheidungen
Siehe [ADRs](../adr/README.md). Die Entscheidungen wurden als Entwurf für Schritte 1–5 freigegeben; separate Folgephasen bleiben Proposed. Es gibt keine belegten bestehenden akzeptierten ADRs im neuen Repository. Projekte müssen eigene ADRs berücksichtigen.

## 10. Qualitätsanforderungen
| Qualität | Prüfbares Szenario |
|---|---|
| Reproduzierbarkeit | Derselbe Commit und dieselbe gepinnte Standardversion ergeben dieselbe Build-Konfiguration. |
| Sicherheit | Untrusted PR erhält keine Secrets und keine Schreibrechte; manipulierte Policy erzeugt keine vertrauenswürdige Freigabe. |
| Wartbarkeit | Änderung am zentralen Workflow benötigt keinen duplizierten Workflow-Code in Piloten. |
| Nachvollziehbarkeit | Check-Ergebnis enthält Projekt-SHA, Policy-Version, ausgeführte/nicht ausgeführte Tests und Ausnahmen. |
| Verfügbarkeit | Bei fehlerhafter neuer Standardversion bleibt der zuvor gepinnte Stand verfügbar. |
| Performance | Zielwert für kurze PR-Prüfungen: < 10 Minuten je Pilot, erst nach Messung verbindlich. |

## 11. Risiken und technische Schulden
- Unbekannte bestehende Workflows, Tarife und Schutzregeln: vor Pilot inventarisieren; bei fehlender technischer Sperre ausdrücklich nur Warnmodus.
- Ein einziger menschlicher Owner kann GitHub-Review-Voraussetzungen nicht in jedem Fall als alleiniger PR-Autor erfüllen: Identitäten und unabhängige Freigabe vor Gate-Aktivierung prüfen.
- Prüfer im selben beschreibbaren Branch manipulierbar: Vertrauensgrenze und geschützte Standardversion erforderlich.
- Formale Dokumentationsprüfung erkennt keine fachliche Richtigkeit: menschliche Review.
- Workflow-Versionen und Abhängigkeiten verursachen Wartungsaufwand: kontrollierte Pin-Updates.
- Private Audit-Metadaten nicht in öffentlichem Repository/Pages/Logs speichern.
- Kosten/Minuten, vertrauliche Testdaten, kompatible Build-Befehle erst im Pilot ermitteln.

## 12. Glossar
CI: Continuous Integration. CD: Continuous Delivery/Deployment. ADR: Architecture Decision Record. Caller: lokaler Aufruf eines wiederverwendbaren Workflows. Gate 1: Planfreigabe. Gate 2: unabhängige finale Freigabe. Policy: versionierte formale Prüfregeln. Profile: projektspezifische Parameter und Ausnahmen. SHA: unveränderliche Commit-Referenz.

## Referenzen (GitHub-Dokumentation)
- [Reusable workflow configurations](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations)
- [Protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Securely using pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target)
- [GITHUB_TOKEN](https://docs.github.com/en/actions/concepts/security/github_token)

## Implementierungsstand auf PR-Branch
Vorlagen, Profilschema, Checker, Python-/Maven-CI, Dokumentationsworkflow, aggregierter Gate und eigene CI wurden implementiert. Die Pilotprofile, tatsächliche Merge-Sperre, Gate-1-Automatisierung und privater Audit sind nicht eingerichtet. Der Checker prüft formale Struktur und einfache relative Links; Caller-Konfiguration und Policy-Pins bleiben Review-Aufgabe. Die [Testnachweise](../../testing/test-report.md) dokumentieren lokale und ausstehende Prüfungen.

## Polyglot CI v2 – angenommene Architektur (historische Inkremente)
Stand 19.12.2026: Die v1-Implementierung wurde auf main gemergt (3614cfa); der Standardbranch besitzt ein aktives Ruleset. [Polyglot CI v2](../../proposals/polyglot-ci-v2.md) ist ein nicht freigegebener Entwurf für sprachspezifische Adapter und mehrere Komponenten pro Repository. Ergänzt arc42 Kapitel 2, 4–8, 10–11 ohne vorhandene ADRs zu ersetzen. Bestehende v1-Pins und Gate-Checknamen bleiben kompatibel; geplante neue Workflows sind nicht verfügbar. Freigabe und Implementierung folgen erst nach Prüfung des Entwurfs.

### Zwischenstand Polyglot v2
Gate 1 für den Entwurf von PR #3 wurde erteilt. Inkrement 1 implementiert getrennte Bash/Node/CMake-Adapter, v2-Profilschema, strikte Ergebnismengenprüfung und Aggregation unter Beibehaltung von quality-gate-v1. Der oben beschriebene ursprüngliche Entwurfsstatus ist historisch. Weitere Stacks, Runner-Negativtests und Rollout bleiben ausstehend; siehe [Entwurf und Zwischenstand](../../proposals/polyglot-ci-v2.md).

### Inkrement 2
Erweitert v2 mit .NET SDK 8.0 für Ubuntu/Windows und Arduino-CLI 1.5.1 / AVR-Core 1.8.6 für die synthetische Uno-Fixture. Embedded-Compile und Host-CTest sind Pflicht; Hardware-Upload ist nicht Teil der CI. Die CMake-3-Toolchain wird explizit aus dem Ubuntu-Systempaket gewählt, da der Runner standardmäßig CMake 4.5.1 anbietet. Weitere Adapter und Runnernachweise bleiben offen.

### Inkrement 3
V2 umfasst jetzt auch die existierenden Python-unittest und Java-Maven-Adapter mit optionalen komponentenspezifischen Inputs und Artefakten sowie browser-only JavaScript (lokaler HTTP-Testserver und Chrome Headless DOM-Nachweis). CMake-Release-Linie 4 ist für den Self-Test explizit gewählt; 3.x bleibt mit Versionsprüfung erlaubt, auf inkompatiblem Runner schlägt der Check weiterhin fehl. Node-Browser-Syntax ist kein Ersatz für vollständiges Linting; TypeScript-/Lint-Profil und vollständige Runner-Negativ-Fixtures bleiben offen. Kein Rollout.

### Abschlussinkrement
V2 ergänzt TypeScript kompiliert über tsc und Node-Test-Runner sowie ESLint mit verpflichtendem npm-Lockfile für Node/Browser/TypeScript. Der neue Self-CI-Negativtestjob übt tatsächliche Adapter-Shellschritte in isolierten temporären Kopien aus. Er prüft positive Kontrolle und erwartete absichtliche Fehler, keinen beliebigen Infrastrukturfehler; der stabile v1-Gate verlangt diese Nachweise zusätzlich. Externes Rollout, echte Hardware und projektspezifische UI-Tests bleiben separat. Siehe [ADR-006 und Entwurf](../../proposals/polyglot-ci-v2.md).

Die Polyglot-CI wurde mit PR #3 angenommen; [CI-Lauf 11](https://github.com/cndrbrbr/dev-standards/actions/runs/50486087424) belegt 20 erfolgreiche Jobs einschließlich der Runner-Negativ-Fixtures. Offene Aussagen in den historischen Inkrementen beziehen sich auf damalige Zwischenstände. Projektrollouts, Hardware und fachliche UI-Tests bleiben separat.

## Merge-Ausführung nach unabhängiger Freigabe (ADR-007 angenommen; ADR-008 Kandidat)

Gate 1 bleibt unverändert. Gate 2 ist eine echte menschliche GitHub-APPROVED-Review auf dem aktuellen Head; der PR-Autor ist ausgeschlossen; gemäß ADR-008 darf der tatsächlich menschliche, berechtigte Reviewer gleichzeitig letzter Pusher sein. Annahme von ADR-008 auf main ist Voraussetzung für die geänderte KI-Regel. Nach Annahme dieses Standards auf dem Zielbranch darf auch die KI mit der bereits berechtigten GitHub-Identität den Merge ausführen, gebunden an expected_head_sha. GitHub-Regeln ohne Bypass, erforderliche Checks, aufgelöste Diskussionen und aktueller Head sind vor Ausführung erneut zu verifizieren. Die gleiche Kontoidentität für menschliche und KI-Operationen bedeutet eingeschränkte Actor-Attribution; ein reviewed PR oder Bot-Account allein belegt keine Menschlichkeit. Keine App oder zusätzlichen Schlüssel. Die separat autorisierte technische Variante A verlangt weiterhin mindestens eine Fremdfreigabe; keine weitere Änderung am Branch-Schutz im Implementierungs-PR. Die Erstannahme von ADR-007 erfolgte durch Menschen. Siehe [Entwurf](../../proposals/human-approved-ai-merge.md).

## ADR-009 – Technischer Merge-Schutz als registrierte Ausnahme
Ergänzt Kapitel 4, 6, 8, 10 und 11 sowie ADR-007/008. Zwei Pfade: Standard verlangt verifizierten aktiven technischen Schutz; registriertes Minecraft-Projekt darf ohne diesen Schutz arbeiten, sofern die akzeptierte Zielbranch-Policy die Ausnahme erlaubt und tatsächlicher Regelzustand sowie Einhaltung aller vorhandenen Regeln unabhängig verifiziert wurden. Die vollständige nichtleere Soll-Checkliste ergibt sich aus der akzeptierten Projekt-Policy und vorhandenen Regeln, nicht aus PR-Daten. Gate 1, menschliche aktuelle Fremdfreigabe, grüne Sollchecks, resolved discussions, aktuelle mergeable PRs, SHA-Bindung und kein Bypass bleiben unverändert. Das reine Evidenzmodell führt keine API-Operationen aus und benötigt separat erhobenen vertrauenswürdigen Kontext. Fehlende Evidenz sperrt. Ohne GitHub-Enforcement sind menschliche Fehlmerges und Race Conditions nicht technisch ausgeschlossen. [ADR-009 und Register](../adr/README.md), [Entwurf](../../proposals/minecraft-merge-protection-exception.md). Wirksam erst nach menschlicher Annahme und lokaler Adoption; kein Rollout oder Regelabbau in diesem PR.

PR #8 erweitert das exakte Register von 16 auf 23 Projekte; die Entscheidungslogik, Vertrauensgrenzen und CI bleiben unverändert. Erweiterung erst nach menschlichem Merge akzeptiert; je Projekt separate lokale Adoption mit Referenz auf die akzeptierte zentrale Revision. Siehe [Erweiterungsentwurf](../../proposals/minecraft-register-extension.md). Kein lokaler Rollout und keine administrativen Änderungen in PR #8.

## Maven-Profilnamen und Gate-Meldungen (Nachtrag zu ADR-006, PR #9, Kandidat)
Ergänzt Kapitel 5, 8 und 10. Der Maven-Adapter akzeptiert Profilnamen mit Punkt ab dem zweiten Zeichen; Workflow, Checker und V1-Schema verwenden dieselbe Regel, ein Test sichert die Gleichheit. Das Quality Gate unterscheidet Profilfehler, ungültiges Ergebnis-JSON, abweichende Ergebnismenge und nicht erfolgreiche Pflichtchecks; jeder Fall sperrt. Die Self-CI prüft ein Profil mit Punkt verpflichtend im stabilen Gate. Bekannte Schuld: Ein unbekanntes Profil führt in Maven nur zu einer Warnung, die Standardvariante wird gebaut. Siehe [Entwurf](../../proposals/maven-profile-names-with-dots.md).
