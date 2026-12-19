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

## ADR-007 – Menschliche Entscheidung, KI als Merge-Ausführung
**Status:** Implementierungskandidat; Gate 1 genehmigt, menschliche Gate-2-Annahme ausstehend. Die Anwendung beginnt erst nach menschlichem Merge dieser Policy. Ergänzt ADR-002 nur hinsichtlich Ausführung, nicht hinsichtlich unabhängiger Freigaben.
**Kontext:** Mehrere Entwickler ermöglichen unabhängige Reviews ohne separate KI-App.
**Entscheidung:** Menschliches APPROVED auf finaler Head-SHA, unabhängiger berechtigter Reviewer, Pflichtchecks grün, Diskussionen gelöst, aktive Schutzregeln ohne Bypass. Die KI darf anschließend mit bestehender berechtigter Identität ausschließlich den freigegebenen SHA mergen. Kein Konto-/Tokenwechsel, kein selbst erteiltes Review. Kein autonomes, ereignisgetriebenes Auto-Merge.
**Alternativen:** Manueller Merge; native Auto-Merge-Funktion; separate App-Identität.
**Begründung:** Entscheidung bleibt menschlich; technische Ausführung kann im bestehenden Teamprozess erfolgen.
**Konsequenzen:** Konto-Audit trennt KI und Mensch nicht durchgängig. Aktuelle Review- und Regeldaten extern verifizieren, bei Unklarheit stoppen. Keine neue App, keine Änderung an Schutzregeln. Erstmalige Annahme des Standards durch menschlichen Merge; kein Pilot-Live-Merge vor Annahme. [Entwurf und Abnahmeplan](../../proposals/human-approved-ai-merge.md).
