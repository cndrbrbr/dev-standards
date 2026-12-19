# Teststrategie
Unit: Checker mit temporären harmlosen Dateien. Integration: Gate-Entscheidungsmatrix gegen tatsächlichen Shell-Code, Pins und read-only Permissions statisch. E2E: eigener CI-Run mit Python- und Maven-Fixture, Documentation-Workflow und aggregiertem Gate. Negativfälle: fehlende Dateien, abgelaufene Ausnahme, falsche Typen/Runtimes, fehlende/übersprungene Checks, Link- und Pfadfehler. Keine produktiven Daten. Live-Pilot-Tests, Schutzregeln, Rechte und Laufzeiten erst nach separat genehmigter Migration.

Polyglot v2: L01–L12 gemäß [Plan](../proposals/polyglot-ci-v2.md). Unit-Tests für Profil, Ergebnismenge und echte eingebettete Reportparser; Positiv-Fixtures Bash/Node/CMake. Fehlerhafte Reportbeispiele sind keine vollständigen Runner-E2E-Negativtests; diese bleiben Pflicht vor Abnahme.

Inkrement 2: .NET-TRX und Arduino-Host-CTest Reportparser mit Erfolgs-, Fehler-, Skip- und fehlenden Berichten; synthetische positive Fixtures auf Linux/Windows bzw. Ubuntu. Compile ohne Gerät; lokale GCC-Hostlogik allein ist kein Firmware-Compile-Nachweis.
