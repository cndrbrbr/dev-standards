# Testbericht – Stand 19.12.2026
- Lokal: `python -m unittest discover -s tests -v` — 15 Tests erfolgreich, 0 fehlgeschlagen, 0 übersprungen (davon 7 Gate-Subfälle).
- T02/T03/T04/T05/T12: lokale formale/negative Tests erfolgreich. T06: statische Permissions, Pins und Pfad-/Input-Tests erfolgreich, keine Live-Sicherheitsprüfung.
- T01: Python-Testlauf erfolgreich; Maven-Integration nicht lokal ausgeführt (Maven nicht installiert); GitHub Actions ausstehend.
- T07/T08/T09/T11: nicht ausgeführt; erfordern Pilot, GitHub-Einstellungen oder menschliche Freigabeverifikation. T10: Gate prüft leere/übersprungene Ergebnisse; vollständige Auswertung in GitHub noch nicht verifiziert.
- YAML: fünf Workflows mit PyYAML BaseLoader syntaktisch geladen; Profil und Schema mit jsonschema validiert; Selbstprüfung: sechs Dokumentprüfungen erfolgreich. Keine vollständige GitHub-Actions-Semantikprüfung.
- Coverage nicht gemessen; kein produktiver Deployment-/Lasttest.
- Status: Implementierungskandidat, kein Nachweis vollständig bestandener verpflichtender CI. Review/Merge erst nach erfolgreicher CI und menschlicher Prüfung.

## ADR-007 – 19.12.2026
21 lokale unittest-Tests erfolgreich, keine Fehler/Skips (15 v1-Regression + 6 neue Gate-2-Evidenz- und Template-Tests). Positiver und zahlreiche negative Fälle zu Freigabe, Identität, Regeln, SHA, Check-Ergebnissen. Das Modell ist rein lokal/synthetisch; es erhebt keine Live-GitHub-Evidenz und ruft keine Merge-API auf. Reale GitHub-CI ausstehend; GitHub-Pilot M07 erst nach menschlichem Erstmerge. Kein App-Zugriff, keine Änderung an Branch-Schutz oder Auto-Merge. Kein produktiver Merge durch KI vor Annahme der neuen Policy.
