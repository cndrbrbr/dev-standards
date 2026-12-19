# Testfälle
Siehe T01–T12 im [Implementierungsplan](../proposals/implementation-v1.md). Automatisierte Tests liegen in tests/unit und tests/integration. Maven-Fixture in tests/fixtures/maven. Fehlende Live-Tests und Grenzen im [Testbericht](test-report.md).

L01, L03–L07: lokale Regression, Reportparser (positive/negative/empty/skip), Mehrkomponenten-Ergebnis, Typ-/Pfad-/Symlink-Eingaben und statische Checks. L02/L08/L10–L12: vollständige Runner-Läufe/Negativfixtures und fehlende Adapter noch offen. L09: lokale Schema- und Dokumentprüfung; Rollback-Pilot offen.
