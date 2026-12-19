# Architekturentwurf: Mensch entscheidet, KI führt Merge aus

Status: Proposed – 19.12.2026. Abhängig von PR #1 (Kandidat 0db46e51b16307907cd4940ac3bf458bbeff392d). Keine Änderung der bestehenden AGENTS-Regeln oder Berechtigungen vor Freigabe.

## A. Ziel
Der berechtigte Mensch entscheidet über den finalen Code. Die KI darf ausschließlich als technischer Ausführer den genehmigten Merge auslösen. Keine automatische oder eigene Freigabe; Gate 1 (Plan) und Gate 2 (Code) bleiben getrennt.

## B. Ausgangslage
AGENTS.md und ADR-002 verlangen bislang menschliche Review und Merge. Planfreigaben, gewöhnliche Kommentare und Chat-Nachrichten sind keine formale GitHub-Review. PR-Autor und Reviewer müssen getrennt sein, wenn GitHub eine unabhängige Review erzwingt. Keine verifizierte Ruleset-Konfiguration.

## C. Vorgeschlagene Zielarchitektur (arc42 4, 6, 8, 9, 10)
Menschliche Review in GitHub genehmigt exakten finalen Head-SHA; identifizierte Person berechtigt und nicht Agent/Autor. Separat authentisierter Merge-Ausführer mit minimalen Rechten liest PR/Reviews/Checks/Rulesets, verifiziert offenen nicht-Draft-PR, unveränderte SHA, Zielbranch, aktuelle freigegebene Änderung, erfolgreiche Pflichtjobs, keine offenen blockierenden Reviews, aktive Schutzregeln. Erst danach GitHub-Merge-API mit expected_head_sha, niemals Admin-Bypass. Beim kleinsten Zweifel Abbruch. GitHub-Schutz bleibt eigenständige letzte Barriere; keine eigenständige Änderung von Regeln durch den Ausführer.

## D. ADR-005 – Proposed – Trennung von Entscheidung und Ausführung
Kontext: Mensch möchte nach unabhängiger Freigabe nicht selbst technisch mergen. Entscheidung: Nur nach nachweisbarer Gate-2-Freigabe darf der Agent den technischen Merge des exakt genehmigten Commits auslösen. Ergänzt/ersetzt nach Annahme ausschließlich die Ausführungsregel in ADR-002 und AGENTS.md; Freigabe bleibt menschlich. Alternativen: rein manueller Merge (sicher, mehr Bedienung); unkontrolliertes Auto-Merge (abgelehnt); GitHub Auto-Merge nach menschlicher Aktivierung (prüfen, wenn kompatibel). Begründung: weniger manueller Aufwand ohne Verlagerung der Entscheidung. Konsequenzen: separate Identitäten und least privilege, vertrauenswürdige Prüfquelle, geschützte Workflow-Dateien, Audit und Abbruch bei fehlender Review oder veränderter SHA. Ein-Personen-Konstellation muss vor Erzwingung eines Reviews geklärt sein; keine Selbstfreigabe-Ausnahme oder Bypass.

## E. Implementierungsplan (erst nach Freigabe)
1. AGENTS.md und Vorlage, arc42, ADR-Register, PR-Vorlage und Handbücher konsistent auf human-approved agent merge anpassen.
2. Vertrauenswürdige Ausführung mit prüfbarer GitHub-Review, Reviewer-Berechtigung, exakt gebundenem Head-SHA, Pflichtchecks und aktiven Schutzregeln entwerfen; keine Ausführung von PR-Code im privilegierten Kontext. Falls API/Identitäten fehlen, menschlichen Merge beibehalten, nicht Schutz reduzieren.
3. Negativtests und Audit-Nachweis. Erst nach separater administrativer Freigabe produktive Berechtigungen/Automation aktivieren. Kein Token in Repository oder Logs.

## F. Testkonzept (nicht ausgeführt)
- T1: gültige unabhängige Review, korrekte SHA, alle Pflichtchecks, aktive Regeln -> Merge zulässig.
- T2: fehlende Review, nur Gate-1-Kommentar, Selbstreview, unberechtigte Identität -> verweigert.
- T3: neuer Commit nach Review, SHA-Mismatch, stale Review -> verweigert; erneute Freigabe.
- T4: fehlende, neutrale, übersprungene oder fehlgeschlagene Pflichtprüfung -> verweigert.
- T5: Ruleset unbekannt, inaktiv, blockierende Review, Draft, falscher Branch -> verweigert.
- T6: Race zwischen Verifikation und Merge -> GitHub expected_head_sha / Schutzregel verweigert.
- T7: Audit protokolliert ausschließlich PR, SHA, Reviewer, Checks und Ergebnis; keine Secrets.
- T8: keine PR-Code-Ausführung, keine Bypass- oder Administrationsrechte beim Ausführer.

## G. Risiken
GitHub kann Eigenreviews des PR-Autors nicht als unabhängige Freigabe anerkennen. Die aktuelle Connector-Identität war bei PR #1 der Repository-Owner. Daher ist das Identitätsmodell vor Aktivierung zwingend zu prüfen; andernfalls keine automatische Ausführung. Änderungen an genehmigten Commits führen zu erneuter Review. Keine Änderung von Repository-Schutzregeln in dieser Entwurfsphase.

## H. Human Approval Gate 1
STATUS: AWAITING DEVELOPER APPROVAL. Implementation authorized: NO. Nur Entwurf. Keine ausführbare Änderung, kein Merge, keine Berechtigungsvergabe. Freigabe dieses konkreten PR-Entwurfs erforderlich. Die bisherigen Regeln gelten bis zur angenommenen Policy-Änderung.
