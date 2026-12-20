# ADR-009 – Erweiterung des Minecraft-Ausnahmeregisters (Entwurf)
Datum: 2026-12-20. STATUS: Gate 1 erteilt; Implementierungskandidat, Gate 2 ausstehend.
Die Eigentümerin genehmigte zunächst die Draft-Vorbereitung und am 20.12.2026 ausdrücklich Gate 1 für den zentralen Umfang in PR #8 auf Entwurfs-SHA 72a12c5338a831dafa3f2310ec379448d7321dff. Keine lokale Adoption, keine Änderungen an Schutzregeln oder Repository-Einstellungen, kein Merge ohne Gate 2.

## Ausgangslage und Entscheidungsvorschlag
[PR #7](https://github.com/cndrbrbr/dev-standards/pull/7) wurde am 19.12.2026 gemergt (205413b2e01451615561cb204611b03a2769266a). [ADR-009](../architecture/adr/README.md) und scripts/merge-evidence.py enthalten 16 identische Einträge. Sieben weitere Projekte sind fachlich belegt:
| Exakter Repository-Name | Beleg / Hauptzweck |
|---|---|
| cndrbrbr/RoboFortress | [README](https://github.com/cndrbrbr/RoboFortress/blob/main/README.md): Minecraft PvE/Spigot/Paper |
| cndrbrbr/securitycam | [README](https://github.com/cndrbrbr/securitycam/blob/main/README.md): Spigot-Kameras |
| cndrbrbr/meckhub | [README](https://github.com/cndrbrbr/meckhub/blob/main/README.md): Minecraft-Lobby |
| cndrbrbr/inigresso | [README](https://github.com/cndrbrbr/inigresso/blob/main/README.md): Spigot-Territorialspiel |
| cndrbrbr/correctness | [README](https://github.com/cndrbrbr/correctness/blob/main/README.md): Minecraft-Chatmoderation |
| cndrbrbr/theDocks | [README](https://github.com/cndrbrbr/theDocks/blob/main/README.md): Minecraft/BungeeCord-Docker-Infrastruktur |
| cndrbrbr/prometheus4spigot | [Architektur](https://github.com/cndrbrbr/prometheus4spigot/blob/a74ba975b84da57dbac4e6b6cd6fa7511649fe47/architecture.md): Spigot-Metriken |

16 bestehende Einträge bleiben unverändert, Ziel: 23. CommandPulse bleibt unregistriert (Zweck nicht verifiziert). Inventarisierung nicht abschließend; weitere Kandidaten nur nach neuer Prüfung und Freigabe. dev-standards und Nicht-Minecraft-Projekte bleiben geschützt. Keine Namensheuristik.

## Geplanter Implementierungsumfang (erst nach Gate 1)
- doxs/architecture/adr/README.md: sieben exakte Namen hinzufügen, Annahme von PR #7 historisch nachtragen, Erweiterung bis menschlichem Merge als Kandidat kennzeichnen.
- scripts/merge-evidence.py: ausschließlich MINECRAFT_EXCEPTIONS um dieselben Namen erweitern; eligible(), _exception_valid(), _check_names() unverändert.
- tests/unit/test_merge_evidence.py: erwartete Registergröße 16 -> 23; prometheus4spigot im Negativtest durch nicht registriertes CommandPulse ersetzen; positive und negative Subtests für alle sieben, exakte Identität und unveränderte Standardregression.
- doxs/architecture/arc42/README.md: Registererweiterung und getrennten Adoptionsprozess erläutern.
- doxs/manuals/administration/README.md und doxs/manuals/user/README.md: Geltungsbereich, Adoptionsschritte, Risiken und CI-/Review-Nachweise.
- doxs/testing/test-cases.md, test-strategy.md, traceability.md, test-report.md: Testfälle, Strategie, Zuordnung und tatsächliche Ergebnisse.
- Diese Entwurfsdatei: Freigabe- und Implementierungsnachweise ergänzen.
- AGENTS.md, templates/AGENTS.md, beide PR-Templates und CI-Workflows bleiben unverändert; Konsistenz prüfen. Historischen PR-7-Entwurf erhalten.

## Architektur und Sicherheitsgrenzen
Zwei Vertrauenspfade nach ADR-009; nur Verpflichtung zu aktivem technischem Schutz entfällt für registrierte und lokal adoptierte Projekte. Gate 1, unabhängige autorisierte tatsächliche menschliche APPROVED-Review (nicht PR-Autor) auf finalem SHA, vollständige nichtleere Soll-Checkliste aus akzeptierter Policy und bestehenden Regeln, erfolgreiche vertrauenswürdige Checks, aktuelle mergeable Nicht-Draft-PRs, gelöste Diskussionen, kein Bypass und SHA-Bindung bleiben Pflicht. Unbekannte oder negative Evidenz sperrt. Keine PR-kontrollierten Ausnahmedaten. Keine direkte Änderung von main, keine Selbstfreigabe. Vorhandene Schutzregeln bleiben aktiv und werden eingehalten. Ohne technische Sperre können Menschen ggf. trotz roter CI oder fehlender Review mergen; Race Conditions bleiben möglich. Hosting-, Backup- und Monitoring-Infrastruktur besonders berücksichtigen.

## Lokale Adoption (separater späterer Auftrag, nicht Teil der Implementierung dieses PR)
Nach menschlichem zentralem Merge, RoboFortress zuerst: Ist-Policy, arc42, ADRs, Handbücher, PR-Templates, Tests, CI und tatsächliche Regeln lesend prüfen. AGENTS.md §§14/19 und Vorrangregel §15 mit ADR-009 harmonisieren, ohne projektspezifische Anforderungen zu löschen; akzeptierte zentrale Revision referenzieren. Lokalen ADR, Architektur, Handbücher und ggf. PR-Template synchronisieren. CI unverändert, Sollchecks aus akzeptierter Policy und Regeln. Eigener Draft, Gate 1, Tests, unabhängiges Gate 2 und menschlicher Adoptionsmerge nach bisheriger Policy. Übrige 22 registrierte Projekte nach Ist-Prüfung analog, bereits korrekte Adoption nicht erneut ändern. Keine lokale Änderung in diesem PR. Keine Schutzregel-, Ruleset-, Rechte-, Auto-Merge- oder sonstige Repository-Einstellungsänderung; dafür wäre gesonderte ausdrückliche Freigabe erforderlich.

## Abnahme / Testplan
M09a–e erhalten. Für alle sieben neuen Namen positive Evidenz und Negativfälle: fehlende Policy-Annahme oder lokaler Adoptionsnachweis (durch vertrauenswürdigen Caller, Modell erhebt keine Live-Evidenz), falscher Owner/Name, fehlende oder stale menschliche Review, Selbstreview, unbekannte Regeln, Bypass, fehlende/rote/übersprungene Checks, leere Soll-Liste, bestehende Regelverletzung. Unregistrierte Projekte ohne Schutz gesperrt; geschützter Standard unverändert. Register exakt 23 und identisch zur Konstante; AGENTS-/PR-Templates identisch.
- python -m unittest discover -s tests -v
- python scripts/check-standards.py --profile profiles/self.json
- python scripts/check-standards.py --profile profiles/polyglot-example.json
- Vollständige GitHub Self-CI auf finalem Implementierungs-Head; tatsächlich ausgeführte, fehlgeschlagene, übersprungene und nicht ausgeführte Tests dokumentieren.
Testnachweise werden im Testbericht und PR dokumentiert; bis zur Verifikation keine Freigabebehauptung. Historische PR-7-Ergebnisse sind keine Nachweise für diesen Entwurf.

## Freigaben
Gate 1 erteilt im Chat für cndrbrbr/dev-standards#8, Entwurfs-SHA 72a12c5338a831dafa3f2310ec379448d7321dff, zentralen Implementierungsumfang mit sieben Ergänzungen, Tests und Dokumentation; wesentliche Abweichungen erneut freigeben. Gate 2 ausstehend: unabhängige autorisierte menschliche APPROVED-Review auf finalem Head und sämtliche bisher geltenden Prüfungen. Dieser Policy-Adoptions-PR wird ausschließlich durch einen Menschen nach bisher wirksamer Policy gemergt.
