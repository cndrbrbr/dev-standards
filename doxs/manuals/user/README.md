# Benutzerhandbuch – v0.1 Implementierungskandidat

## Zielgruppen und Nutzen
Entwickler, Repository-Verantwortliche und KI-Agenten verwenden gemeinsame CI-Standards, ohne Architektur und menschliche Kontrolle auszulagern.

## Erste Schritte
1. Bestehende arc42-Dokumentation, ADRs, Handbücher und Tests lesen.
2. Draft PR mit Architektur, Testkonzept, Änderungsumfang und Risiken erstellen.
3. Menschliche Freigabe für konkrete Entwurfs-SHA und Umfang einholen (Gate 1).
4. Implementieren und testen auf dem PR-Branch. Bei wesentlicher Abweichung neue Freigabe.
5. Actions-Checks öffnen, Ergebnisse und Artefakte prüfen. Fehlgeschlagene und nicht ausgeführte Tests offen berichten.
6. Aktuelle Dokumentation, Tests, Risiken und Abweichungen im PR nachweisen.
7. Unabhängige menschliche finale GitHub-APPROVED-Review auf aktuellem Head (Gate 2). Erst nach Annahme von ADR-007 darf die KI den freigegebenen Head über bestehende Identität mergen.

## Funktionen / Beispiele
- Python: unittest entdecken und ausführen; keine Tests oder übersprungene Tests gelten als Fehler.
- Maven: verify mit erlaubtem Maven-Profil, JDK und Projektpfad; fehlende oder übersprungene Surefire-Tests gelten als Fehler.
- Dokumentation: Profil auswählen und formale Pfade, zwölf arc42-Kapitel, ADR-Metadaten, einfache relative Links prüfen.
- Ausnahmen: benannten Dokumentcheck, Begründung, Verantwortliche und ISO-Ablaufdatum im Profil eintragen. Im JSON-Bericht als waived sichtbar. Abgelaufene/ungültige Ausnahmen sind Fehler. Keine Ausnahmen für Build- und Gate-Pflichtchecks.
- Quality Gate: Erfolg nur wenn Build und Dokumentation success melden; Skips, Fehler, Abbruch oder fehlende Werte führen zum Fehler.

## Fehler und Einschränkungen
Check-Status ist keine menschliche Freigabe. Inhaltliche Dokumentqualität und Architekturkonformität bedürfen der Review. Nicht alle Projekte sind mit unittest/Maven kompatibel; eigene Profile und fachlich geeignete Build-/Testbefehle müssen beim Pilot geprüft werden. Keine automatische Einrichtung von Branch-Schutz, keine private Audit-Übersicht, kein Release oder Deployment. Ein Angreifer mit Schreibrechten am Caller kann die lokale Policy umgehen, wenn diese nicht separat geschützt ist.

## Merge nach Gate 2 (Kandidat)

Autor oder letzter Pusher können die erforderliche unabhängige Freigabe nicht selbst erteilen. Ein berechtigtes Teammitglied reviewt den finalen Stand in GitHub mit Approve; bloßer Kommentar und Gate-1-Freigabe genügen nicht. Die KI prüft anschließend alle Pflichtchecks, offene Reviewthreads und aktive Schutzregeln. Bei Änderungen am Head ist neue Prüfung/Freigabe erforderlich. Nur der genehmigte Head wird per SHA-gebundener Merge-API gemergt; die KI meldet Reviewer, freigegebenen SHA und Merge-Commit. Keine separate App, kein Auto-Merge-Schalter. Die Annahme dieses Standards selbst sowie bislang nicht migrierte Projekte verlangen weiterhin menschlichen Merge.
