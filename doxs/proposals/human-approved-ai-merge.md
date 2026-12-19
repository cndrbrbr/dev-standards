# Architekturentwurf: menschliche Merge-Freigabe, KI als ausführende Instanz

**Historischer Entwurf:** ADR-007 wurde mit PR #5 gemergt. Die Einschränkung zum letzten Pusher wird durch [ADR-008-Entwurf](two-developer-review-policy.md) nach dessen Annahme auf main abgelöst; alle übrigen Gate-2-Anforderungen bleiben gültig.

Status: Proposed · 19.12.2026 · Basis: main 3614cfafcae3aca053f98c542689360ab57a2bdc. Kein Implementierungscode. Keine Änderung der Berechtigungen oder des geltenden AGENTS.md.

## Kontext
Mehrere menschliche Entwickler arbeiten gemeinsam. Die Eigentümerin hat entschieden: Nach unabhängiger menschlicher Freigabe darf die KI den Merge über die bestehende GitHub-Identität ausführen; keine separate KI-Identität ist zwingend. Der App-Pilot aus PR #4 wird nicht weiterverfolgt, solange kein separater Bedarf besteht. PR-Autor und letzte pushende Identität dürfen nicht selbst die erforderliche unabhängige Freigabe erteilen. Der bestehende Ruleset auf main bleibt aktiv und unverändert.

## ADR – Proposed: Trennung von Entscheidung und Ausführung, nicht zwingend von Konten
**Entscheidung:** Gate 1 bleibt unverändert. Gate 2 erfordert ein explizites GitHub-Review APPROVED einer autorisierten, unabhängigen menschlichen Person auf dem aktuellen PR-Stand, vollständige erfolgreiche Pflichtchecks, aufgelöste Diskussionen und wirksame Schutzregeln ohne Bypass. Die KI darf ausschließlich die bereits freigegebene Änderung mergen, mit vorhandener berechtigter Identität und expected_head_sha. Der CI-Status ist keine menschliche Entscheidung. Eine andere Person muss freigeben, wenn die bisherige Identität PR-Autor oder letzter Pusher ist. Kein Wechsel von Konten, keine zusätzlichen Schlüssel, keine Selbstfreigabe. Die bisherige geltende AGENTS.md untersagt der KI den Merge; diese Regel gilt bis zur menschlichen Annahme der Änderung.
**Alternativen:** Menschlicher manueller Merge (mehr Klicks); native GitHub-Auto-Merge-Funktion (optional nach eigener Entscheidung); getrennte GitHub-App (bessere Actor-Zuordnung, zusätzlicher Berechtigungs- und Schlüsselbetrieb). Gewählt: bestehender Connector, gezielter SHA-gebundener Merge nach unabhängiger Freigabe.
**Begründung:** Teamreview und bestehende Schutzregeln gewährleisten unabhängige Entscheidung bei geringerem Betriebsaufwand.
**Konsequenzen:** GitHub-Audit weist die tatsächlich verwendete Kontoidentität aus und kann KI-Aktivitäten nicht immer eindeutig von unmittelbaren menschlichen Aktionen trennen. Die KI protokolliert PR, freigegebenen SHA, Reviewer, Pflichtcheck-Nachweise und resultierenden Merge-SHA. GitHub-Review muss tatsächlich durch einen Menschen erfolgen; bei unklarer Identität nicht mergen. Kein Zugriff auf Produktionsumgebungen, keine Bypass-Einträge oder Erweiterung von Tokenrechten. Keine pauschale Merge-Autorisierung für andere Repositories.

## Anforderungen an Ausführung
1. PR/Repo, Zielbranch, aktuelle Head-SHA, Status open und non-draft neu lesen. Prüfen, dass der Entwurf und Implementierung vollständig autorisiert und getestet sind.
2. Aktuelles unabhängiges GitHub-Review APPROVED auf freigegebenem Head und Reviewer-Berechtigung überprüfen; veraltete, zurückgezogene oder nur kommentierende Reviews nicht als Gate 2 behandeln. Fehlender Nachweis, neuer Push, requested changes, offene Diskussionen oder fehlende Prüferdaten: Stopp; keine KI-Review.
3. Erforderliche Checks aus wirksamen Regeln verifizieren; keine fehlenden, abgebrochenen, übersprungenen oder fehlgeschlagenen Pflichtchecks als Erfolg akzeptieren. Aktive Schutzregeln ohne Bypass, Zielbranch aktuell, mergebar. Wenn API-Sicht nicht genügt, GitHub-UI oder menschliche Prüfung; kein Merge bei Unsicherheit.
4. Einmalig mit erwarteter Head-SHA und zugelassener Merge-Methode mergen. Bei Race, Konflikt oder Ablehnung stoppen; keine Wiederholung ohne neue Verifikation. Keine Force-Pushes, keine Review-Dismissal, keine Regeländerung und keine direkte main-Änderung.
5. Resultat und Quellen dokumentieren; kein automatischer Merge ohne neue menschliche Freigabe nach relevantem Push.

## Geplanter Änderungsumfang nach Gate 1
AGENTS.md, arc42, ADR-Register (neuer ADR, vorherige Entscheidungen nicht löschen), Benutzer- und Adminhandbuch, Teststrategie und Testfälle. Gate-2-Abschnitt und PR-Template präzisieren; bestehender Ruleset und CI-Checkname unverändert. Keine App, keine neuen Credentials und kein automatisches Aktivieren von Auto-Merge. Änderungen nur auf diesem PR-Branch. Erster Merge der Regeländerung durch Menschen gemäß geltender AGENTS.md.

## Abnahmetests
- Positiv: separater menschlicher Reviewer, APPROVED auf finalem SHA, Pflichtchecks grün, keine offenen Diskussionen, erwartete SHA stimmt. Gezielter Merge erst nach Annahme des neuen Standards im Pilot.
- Negativ: Selbstreview, reiner Kommentar, Bot-Review/unklare Menschlichkeit, stale review, neuer Push, changes requested, Draft, fehlender/roter/skipped/cancelled Check, offener Reviewthread, nicht bestätigte Regeln, SHA-Konflikt. In jedem Fall kein Merge.
- Audit: Review-URL, freigegebener Head, Pflichtchecks, Merge-Akteur und Merge-SHA dokumentieren; keine vertraulichen Daten.
- Rollback: Rückkehr zu manuellem menschlichem Merge über reviewed PR, Schutzregeln bleiben aktiv.
- Status: keine Umsetzung oder Live-Merge-Tests; Gate 1 und finale menschliche Annahme ausstehend.

Quellen: [GitHub Rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [Merge API und SHA](https://docs.github.com/en/rest/pulls/pulls#merge-a-pull-request).

## Gate 1 und Umsetzung

Gate 1 wurde für den konkreten Entwurf 0e85fc8afe35f952417e6ab07336def5fa4b92ba durch die Eigentümerin erteilt: [Review](https://github.com/cndrbrbr/dev-standards/pull/5#pullrequestreview-6423313822). Umsetzung: AGENTS und Templates, arc42, ADR-007, Handbücher und Tests. Das lokale Evidenzmodell prüft nur bereits vertrauenswürdig verifizierte Eingaben und führt keine API-Schreiboperation aus. Keine App, keine Berechtigungsänderung. Gate 2 ausstehend; Erstmerge durch Menschen.
