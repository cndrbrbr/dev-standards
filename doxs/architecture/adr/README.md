# Architekturentscheidungen – Implementierungsvorschlag freigegeben

ADR-001 bis ADR-003: Implementierungsentwurf freigegeben für Schritte 1–5; endgültige Annahme durch menschliche Abschlussreview ausstehend. ADR-004 bleibt Proposed (Folgephase). Datum: 2026-12-19.

## ADR-001 – Zentralisierte Workflows mit unveränderlichen Referenzen
**Kontext:** Unterschiedliche Projekte duplizieren CI-Konfigurationen. Öffentliche und private Projekte sollen gemeinsame generische Standards nutzen.
**Entscheidung:** Öffentliches dev-standards mit reusable workflows, versionierten Profilen und Commit-SHA-Pins. Private projektspezifische Informationen verbleiben im Projekt.
**Alternativen:** Copy/Paste-Templates (einfach, aber Drift), private zentrale Bibliothek (öffentliche Projekte können nicht darauf zugreifen), externe CI-Plattform (zusätzlicher Betrieb).
**Begründung:** Weniger Duplikation, kontrollierter Rollout und Rollback.
**Konsequenzen:** Veröffentlichung nur generischer Inhalte; zentrale Releases und geprüfte Pin-Updates nötig.

## ADR-002 – Zweistufige menschliche Freigaben und getrennte Vertrauensgrenzen
**Kontext:** Die Verhaltensregeln alleine sind keine Zugriffssperren; PR-Code kann lokale Checks verändern.
**Entscheidung:** Gate 1 dokumentiert autorisierte Planfreigabe mit Repo, PR, Entwurfs-SHA und Umfang; Gate 2 verlangt menschliche Prüfung des finalen Codes. Pilot zunächst formale Nachweisprüfung und Merge-Schutz, spätere technische Schreibrechtevergabe separat entwerfen.
**Alternativen:** Nur AGENTS.md (nicht technisch durchgesetzt), pauschale Label-Freigabe (unklarer Umfang), vollständige automatische Freigabe (widerspricht Human in Control).
**Begründung:** Nachvollziehbarkeit, keine Selbstfreigabe; Sicherheit durch separate vertrauenswürdige Policy.
**Konsequenzen:** Berechtigungsmodell und unabhängige Reviewer vor verbindlicher Aktivierung prüfen; fehlende Durchsetzung sichtbar machen. Kein PR-Code in privilegiertem Kontext; kein automatischer Merge.

## ADR-003 – Profile, gradueller Rollout und explizite Ausnahmen
**Kontext:** Nicht alle Repositories haben gleiche Build-Tools oder Dokumentationsstruktur.
**Entscheidung:** Kleiner gemeinsamer Mindeststandard, erweiterbare Profile und begründete Ausnahmen mit Eigentümerin, Gültigkeit und Ablaufdatum; bestehende Pfade bleiben erhalten.
**Alternativen:** Erzwungene Verzeichnisstruktur (hoher Migrationsaufwand), völlig freie Projekte (kein vergleichbarer Audit).
**Begründung:** Realistischer Einstieg, weniger Störungen und objektive Verbesserung.
**Konsequenzen:** Schema und Negativtests nötig; abgelaufene Ausnahmen melden/blockieren, erst nach Pilot verbindlich.

## ADR-004 – Trennung von öffentlicher CI und privatem Portfolio-Audit
**Kontext:** Projektübergreifende Metadaten können vertraulich sein; GitHub-Token ist repositorybezogen.
**Entscheidung:** Audit als separates privates Folgeprojekt mit minimaler lesender GitHub-App-Berechtigung, keine Veröffentlichung privater Inventare oder Reports in dev-standards.
**Alternativen:** Öffentliche Dashboard-Ausgabe (Datenschutzrisiko), breit berechtigter persönlicher Token (unnötig großes Schadenspotenzial), manuelle Berichte (kein kontinuierlicher Überblick).
**Begründung:** Begrenzung der Berechtigungen und eindeutige Vertrauensgrenze.
**Konsequenzen:** App, Berechtigung und Reporting-Lösung erst nach gesonderter Freigabe einrichten.

## ADR-006 – Polyglot CI und Multi-Stack-Profile
**Status:** Angenommen durch [PR #3](https://github.com/cndrbrbr/dev-standards/pull/3), Merge-SHA 3ce59c43c69689b1bee9fee2c4065d5bbd0cecdc; projektspezifische Rollouts separat.
**Kontext:** Mehrsprachige Repositories benötigen verschiedene Toolchains und prüfbare Ergebnisse.
**Entscheidung:** V2-Komponentenliste mit festen IDs, erlaubten Toolchains/Runnern, relativen Pfaden und verpflichtenden Resultaten; separate Adapter und exakter Ergebnismengenabgleich, V1-Defaults und stabiler Gate-Check bleiben erhalten. Positive und negative generische Fixtures in eigener CI. Kein produktives Deployment und keine Flash-Operationen.
**Alternativen:** Universal-Shell-Input oder kopierte projektspezifische Workflows (zu offen beziehungsweise Drift).
**Begründung:** Reuse, begrenzte Konfiguration, überprüfbare Resultate und Rückrollbarkeit.
**Konsequenzen:** Projektcaller und Policy-Pins separat reviewen; generische Fixtures sind kein fachlicher Produktnachweis. [Entwurf und Abnahme](../../proposals/polyglot-ci-v2.md).
**Nachtrag PR #9 (20.12.2026, Implementierungskandidat, wirksam erst nach menschlichem Merge):** Maven-Profilnamen sind leer oder folgen `[A-Za-z0-9_][A-Za-z0-9_.-]*`, identisch in `java-maven-ci.yml`, Checker und V1-Schema. Damit sind versionierte Namen wie `mc-26.3` zulässig; ein führender Bindestrich ist gesperrt, weil Maven damit Profile deaktiviert. Der Checker meldet nicht erfolgreiche Pflichtchecks getrennt von Profilfehlern und bleibt fail-closed. [Entwurf](../../proposals/maven-profile-names-with-dots.md).

## ADR-007 – Menschliche Entscheidung, KI als Merge-Ausführung
**Status:** Angenommen durch [PR #5](https://github.com/cndrbrbr/dev-standards/pull/5), Merge-SHA 453fb34adf3b02b6daa67ff8518af49f91213cc4. ADR-008 präzisiert die Reviewer-Rolle. Ergänzt ADR-002 nur hinsichtlich Ausführung, nicht hinsichtlich unabhängiger Freigaben.
**Kontext:** Mehrere Entwickler ermöglichen unabhängige Reviews ohne separate KI-App.
**Entscheidung:** Menschliches APPROVED auf finaler Head-SHA, unabhängiger berechtigter Reviewer, Pflichtchecks grün, Diskussionen gelöst, aktive Schutzregeln ohne Bypass. Die KI darf anschließend mit bestehender berechtigter Identität ausschließlich den freigegebenen SHA mergen. Kein Konto-/Tokenwechsel, kein selbst erteiltes Review. Kein autonomes, ereignisgetriebenes Auto-Merge.
**Alternativen:** Manueller Merge; native Auto-Merge-Funktion; separate App-Identität.
**Begründung:** Entscheidung bleibt menschlich; technische Ausführung kann im bestehenden Teamprozess erfolgen.
**Konsequenzen:** Konto-Audit trennt KI und Mensch nicht durchgängig. Aktuelle Review- und Regeldaten extern verifizieren, bei Unklarheit stoppen. Keine neue App, keine Änderung an Schutzregeln. Erstmalige Annahme des Standards durch menschlichen Merge; kein Pilot-Live-Merge vor Annahme. [Entwurf und Abnahmeplan](../../proposals/human-approved-ai-merge.md).

## ADR-008 – Menschliche Freigabe im Zweierteam
**Status:** Implementierungskandidat, Gate 1 genehmigt; Gate 2 ausstehend. Ergänzt ADR-007 nach Annahme auf main.
**Kontext:** Die zusätzliche letzte-Pusher-Trennung verhinderte bei einem Branch-Update durch den Reviewer die Freigabe im Zweierteam. Variante A wurde im Ruleset durch die Eigentümerin autorisiert.
**Entscheidung:** Ein tatsächlich menschlicher, autorisierter Reviewer darf letzter Pusher sein, aber nicht PR-Autor. Die KI darf kein menschliches Review erteilen oder vortäuschen und ausschließlich den menschlich freigegebenen finalen SHA mergen. Alle anderen Gate-2-Voraussetzungen bleiben unverändert. Nach neuem reviewbarem Push ist die Freigabe erneut erforderlich.
**Alternativen:** Dritte Person erzwingen (zu unflexibel); Pflichtreviews abschaffen (abgelehnt).
**Begründung:** Zwei Entwickler können den Prozess abschließen; menschliche Entscheidungsverantwortung bleibt erhalten.
**Konsequenzen:** Reviewer kann eigene Nachträge an einem fremden PR freigeben. Kontoidentität allein belegt Menschlichkeit nicht; bei unklarer Evidenz kein KI-Merge. Keine weiteren Rechte- oder Ruleset-Änderungen. [Entwurf und Abnahme](../../proposals/two-developer-review-policy.md).

## ADR-009 – Minecraft-Ausnahme vom technischen Merge-Schutz
**Status:** Ursprünglicher ADR-009 durch PR #7 am 19.12.2026 angenommen (Merge-SHA `205413b2e01451615561cb204611b03a2769266a`). Registererweiterung auf 23 Einträge: Implementierungskandidat PR #8, Gate 1 für Entwurfs-SHA `72a12c5338a831dafa3f2310ec379448d7321dff` am 20.12.2026 erteilt; wirksam erst durch menschlichen Merge und lokale Adoption. [Erweiterungsentwurf](../../proposals/minecraft-register-extension.md).
**Kontext:** Minecraft-Projekte sollen ohne verpflichtende GitHub-Merge-Sperre betrieben werden, ohne CI oder menschliche KI-Merge-Freigabe abzuschaffen.
**Entscheidung:** Ausschließlich die Pflicht zu aktivem technischem Schutz wird für die unten explizit registrierten Repositories aufgehoben; Gate 1, unabhängige menschliche Fremdfreigabe des finalen SHA, grüne Policy-Sollchecks (auch ohne GitHub-Enforcement), vorhandene Regeln ohne Bypass, aktuelle mergeable PRs und Audit bleiben Pflicht. Alle anderen Repositories einschließlich dev-standards behalten aktiven Schutz. Erst nach menschlicher Annahme und lokaler Adoption auf dem Zielbranch wirksam. Vor jedem KI-Merge die tatsächlichen Regeln und ihre Einhaltung sowie Prüfung der vollständigen Soll-Checkliste aus akzeptierter Policy und bestehenden Regeln unabhängig verifizieren. Kein Regelabbau in diesem PR.
**Alternativen:** Überall verpflichtender Schutz (abgelehnt); rein manuelle Merge-Ausführung.
**Begründung:** Weniger administrativer Aufwand bei Minecraft-Projekten, menschliche Entscheidung bleibt verbindlich.
**Konsequenzen:** Ohne technische Sperre kann ein Mensch mit Schreibrechten unter Umständen trotz roter Checks oder fehlender Review mergen; Race Conditions sind nicht vollständig vermeidbar. Keine automatische Autorisierung durch das Modell; bei unklarer Evidenz kein KI-Merge. Eigentümerin bestätigt das Register; bei Zweckänderung überprüfen. Neue Namen nur nach Eigentümerfreigabe und dokumentierter Zweckprüfung; keine automatische Klassifizierung. Siehe [Entwurf](../../proposals/minecraft-merge-protection-exception.md).

### ADR-009 – Ausnahmeregister (exakte Repository-Namen)
- `cndrbrbr/minecraftDash`
- `cndrbrbr/minecraftUtils`
- `cndrbrbr/minecraftHostingServer`
- `cndrbrbr/javascriptMinecraftWorkshopServer`
- `cndrbrbr/cubbermine`
- `cndrbrbr/mineback`
- `cndrbrbr/webscriptcraft`
- `cndrbrbr/StudendcontrolsServer`
- `cndrbrbr/buildcontest`
- `cndrbrbr/geomaptools`
- `cndrbrbr/script4kids`
- `cndrbrbr/cavecompass`
- `cndrbrbr/BlockWatch`
- `cndrbrbr/bedwars`
- `cndrbrbr/vapvp`
- `cndrbrbr/WorldMystery`
- `cndrbrbr/RoboFortress`
- `cndrbrbr/securitycam`
- `cndrbrbr/meckhub`
- `cndrbrbr/inigresso`
- `cndrbrbr/correctness`
- `cndrbrbr/theDocks`
- `cndrbrbr/prometheus4spigot`
