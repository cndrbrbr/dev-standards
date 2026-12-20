# Testfälle
Siehe T01–T12 im [Implementierungsplan](../proposals/implementation-v1.md). Automatisierte Tests liegen in tests/unit und tests/integration. Maven-Fixture in tests/fixtures/maven. Fehlende Live-Tests und Grenzen im [Testbericht](test-report.md).

L01, L03–L07: lokale Regression, Reportparser (positive/negative/empty/skip), Mehrkomponenten-Ergebnis, Typ-/Pfad-/Symlink-Eingaben und statische Checks. L02/L08/L10–L12: vollständige Runner-Läufe/Negativfixtures und fehlende Adapter noch offen. L09: lokale Schema- und Dokumentprüfung; Rollback-Pilot offen.

L02/L03/L11 Inkrement 2: .NET 8 auf Ubuntu und Windows mit echtem TRX; Arduino Uno-Firmwarecompile, Host-CTest, keine Hardware. Parser-Negativfälle lokal; vollständige Runner-Negativtests offen. CMake-3-Korrektur durch neuen CI-Lauf verifizieren.

L01/L04: Python und Maven direkt im v2-Self-Profil und needs. L02/L03: Browser DOM-Test und positive/negative/empty/duplicate Reportfälle. L08: CMake-Line 4 nach dokumentiertem Runner-Mismatch. GitHub-Lauf ausstehend; echte browserbasierte Tests lokal nicht verfügbar.

L02/L03/L08: Negative Fixtures pro neuem Stack (fehlgeschlagene Assertion, Nulltests/fehlende Suite und Skip, plus fehlendes Node-Lockfile, TS-Typfehler, ShellCheck- und Browser-Lint-Fehler). Positive Kontrolle mit demselben Shellschritt und überprüfte Fehlerdiagnosen. L04/L05/L10: v2-Ergebnismenge inklusive TypeScript; stabiles v1-Gate erfordert auch Matrixerfolg. L06/L07: lokale Eingabe- und Pin-Prüfungen, hosted read-only Runner.

M08a: berechtigter tatsächlich menschlicher Reviewer = letzter Pusher, Reviewer ≠ Autor, gültiger aktueller SHA, alle Pflichtchecks grün → zulässig; auch mit fehlendem optionalem Pusher-Auditmetadatum.
M08b: Reviewer = Autor (case-insensitive), KI-Review/unklare Menschlichkeit, fehlende Berechtigung, stale SHA, Kommentar, fehlende/negative Schutz- oder Checkevidenz → gesperrt, auch wenn Reviewer letzter Pusher ist.
M08c: AGENTS und Templates konsistent; tatsächliche menschliche Freigabe und SHA-Bindung unverändert. Keine tatsächliche Merge-Ausführung im Unit-Test. Menschliche Abschlussreview separat.

M09a–e gemäß [ADR-009-Entwurf](../proposals/minecraft-merge-protection-exception.md): Standard ohne aktiven Schutz, unbekannte/fehlende Ausnahmeevidenz, manipulierte Registrierung und fehlende Policy-Annahme sperren. Registrierte Ausnahme bei verifizierter fehlender technischer Sperre, vollständigen grünen Policy-/Regelchecks und übriger Gate-2-Evidenz zulässig. Selbstreview, stale head, unbekannter Regelzustand, Bypass, leere oder manipulierte Checkliste, rote/fehlende/übersprungene Checks sperren. Register-/Template-Gleichheit und Standardregression prüfen; Self-CI und menschliche Abschlussreview separat.

PR #8 / M09a–e: alle sieben neuen Namen mit vollständiger vertrauenswürdiger Evidenz positiv, ohne Kontext bzw. bei nicht akzeptierter lokaler Policy, falscher Identität, fehlender/stale Review, Selbstreview, unbekannten Regeln, Bypass, fehlenden/roten/übersprungenen Checks oder bestehender Regelverletzung negativ. Geschützter Standardpfad unverändert; Register 23 eindeutige Einträge, Templates konsistent. Lokaler Adoptionsnachweis ist vom vertrauenswürdigen Caller zu erheben; kein Live-Nachweis im Unit-Test.

D1–D6 gemäß [Entwurf PR #9](../proposals/maven-profile-names-with-dots.md): erlaubte und gesperrte Maven-Profilnamen (D1/D2), gleiche Entscheidung in Workflow, Checker und Schema (D3), getrennte Meldungen für Profil- und Ergebnisfehler bei weiterhin Exit 1 (D4), Maven-Fixture mit Profil `fixture-1.0` (D5), vollständige Regression und Self-CI (D6).
