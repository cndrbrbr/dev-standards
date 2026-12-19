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
**Status:** Implementierungskandidat, Gate 1 genehmigt; Gate 2 erst nach vollständigen CI-Nachweisen und menschlicher Review.
**Kontext:** Mehrsprachige Repositories benötigen verschiedene Toolchains und prüfbare Ergebnisse.
**Entscheidung:** V2-Komponentenliste mit festen IDs, erlaubten Toolchains/Runnern, relativen Pfaden und verpflichtenden Resultaten; separate Adapter und exakter Ergebnismengenabgleich, V1-Defaults und stabiler Gate-Check bleiben erhalten. Positive und negative generische Fixtures in eigener CI. Kein produktives Deployment und keine Flash-Operationen.
**Alternativen:** Universal-Shell-Input oder kopierte projektspezifische Workflows (zu offen beziehungsweise Drift).
**Begründung:** Reuse, begrenzte Konfiguration, überprüfbare Resultate und Rückrollbarkeit.
**Konsequenzen:** Projektcaller und Policy-Pins separat reviewen; generische Fixtures sind kein fachlicher Produktnachweis. [Entwurf und Abnahme](../../proposals/polyglot-ci-v2.md).
