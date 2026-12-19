# Testfälle
Siehe T01–T12 im [Implementierungsplan](../proposals/implementation-v1.md). Automatisierte Tests liegen in tests/unit und tests/integration. Maven-Fixture in tests/fixtures/maven. Fehlende Live-Tests und Grenzen im [Testbericht](test-report.md).

L01, L03–L07: lokale Regression, Reportparser (positive/negative/empty/skip), Mehrkomponenten-Ergebnis, Typ-/Pfad-/Symlink-Eingaben und statische Checks. L02/L08/L10–L12: vollständige Runner-Läufe/Negativfixtures und fehlende Adapter noch offen. L09: lokale Schema- und Dokumentprüfung; Rollback-Pilot offen.

L02/L03/L11 Inkrement 2: .NET 8 auf Ubuntu und Windows mit echtem TRX; Arduino Uno-Firmwarecompile, Host-CTest, keine Hardware. Parser-Negativfälle lokal; vollständige Runner-Negativtests offen. CMake-3-Korrektur durch neuen CI-Lauf verifizieren.

L01/L04: Python und Maven direkt im v2-Self-Profil und needs. L02/L03: Browser DOM-Test und positive/negative/empty/duplicate Reportfälle. L08: CMake-Line 4 nach dokumentiertem Runner-Mismatch. GitHub-Lauf ausstehend; echte browserbasierte Tests lokal nicht verfügbar.
