# Teststrategie
Unit: Checker mit temporären harmlosen Dateien. Integration: Gate-Entscheidungsmatrix gegen tatsächlichen Shell-Code, Pins und read-only Permissions statisch. E2E: eigener CI-Run mit Python- und Maven-Fixture, Documentation-Workflow und aggregiertem Gate. Negativfälle: fehlende Dateien, abgelaufene Ausnahme, falsche Typen/Runtimes, fehlende/übersprungene Checks, Link- und Pfadfehler. Keine produktiven Daten. Live-Pilot-Tests, Schutzregeln, Rechte und Laufzeiten erst nach separat genehmigter Migration.

Polyglot v2: L01–L12 gemäß [Plan](../proposals/polyglot-ci-v2.md). Unit-Tests für Profil, Ergebnismenge und echte eingebettete Reportparser; Positiv-Fixtures Bash/Node/CMake. Fehlerhafte Reportbeispiele sind keine vollständigen Runner-E2E-Negativtests; diese bleiben Pflicht vor Abnahme.

Inkrement 2: .NET-TRX und Arduino-Host-CTest Reportparser mit Erfolgs-, Fehler-, Skip- und fehlenden Berichten; synthetische positive Fixtures auf Linux/Windows bzw. Ubuntu. Compile ohne Gerät; lokale GCC-Hostlogik allein ist kein Firmware-Compile-Nachweis.

Inkrement 3: tatsächlicher DOM-Test per Chrome aus lokalem HTTP-Server; Reportparser-Positiv/Negativtests, kein Ersatz für Runner-E2E. Python/Maven im exakten v2-Ergebnissatz und mit v1-Defaultverhalten. CMake 4 explizit im Profil. Vollständige Negativ-Fixtures auf Runnern weiter Pflicht.

Abschlussinkrement: read-only Matrix negative_fixtures (Bash, Node, TypeScript, Browser, C, .NET, Arduino), tatsächlicher Adapter-Testschritt aus reviewed Workflow-YAML gegen temporäre Fixture-Kopien, positive Kontrolle, negative Failure/Empty/Skip und passende Fehlerdiagnose. Kein PR-gesteuerter Sollfehlerinput für Produktionscaller. Gate-v1 aggregiert zusätzlich den Matrixerfolg. Lokal Node/TS auf Node 24, Runner-Matrix auf Ubuntu mit passenden Toolchains; Windows-Positivfixture separat.

ADR-008: deterministisches lokales Gate-2-Modell mit vertrauenswürdig zu erhebender Evidenz. Positiv: menschlicher Reviewer ist letzter Pusher, aber nicht Autor; Pusher-Auditmetadatum optional. Negativ: Selbstreview, unklare Menschlichkeit, fehlerhafte Identitäten, stale/fehlender SHA, fehlende Rechte, Checks/Regeln, offene Threads und Draft. Keine API-Schreiboperation oder Live-Merge im Test. Vollständige lokale Regression und GitHub Self-CI; Ergebnis des exakten Implementierungs-Heads im PR dokumentieren.
