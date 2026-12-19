# Architekturentwurf: Review im Zweierteam (ADR-008, Proposed)

Status: Entwurf, Gate 1 ausstehend · 19.12.2026 · Basis: main 453fb34adf3b02b6daa67ff8518af49f91213cc4.

## Ausgangslage und Entscheidung
PR #3 (Polyglot CI) und PR #5 (ADR-007) sind menschlich gemergt. PR #5: 453fb34adf3b02b6daa67ff8518af49f91213cc4. Die Eigentümerin hat Variante A gewählt: Im aktiven Ruleset dev-standards-main-quality wurde die zusätzliche Pflicht zur Freigabe durch eine andere Person als den letzten Pusher deaktiviert. Eine gültige Fremdfreigabe, Stale-Review-Dismissal, aufgelöste Diskussionen, aktueller Zielbranch, Pflichtchecks und kein Bypass bleiben. Die auf main geltende AGENTS.md und das lokale Entscheidungsmodell sind noch strenger als die neue GitHub-Konfiguration.

**Vorgeschlagene Entscheidung:** ADR-008 ergänzt ADR-007 ausschließlich hinsichtlich der zulässigen menschlichen Reviewer-Rolle: Ein autorisierter menschlicher Reviewer darf zugleich letzter Pusher sein, sofern er nicht PR-Autor ist. Der Reviewer muss die finale Head-SHA ausdrücklich und tatsächlich als Mensch freigeben. Die KI darf niemals ein Review als Mensch ausgeben, sich selbst freigeben oder fehlende Evidenz als Freigabe werten; sie darf nur nach dieser menschlichen Entscheidung den bereits freigegebenen SHA mergen. Die GitHub-Identität allein beweist keine Menschlichkeit. Keine zusätzliche App oder Konto-/Tokenänderung. Gate 1 unverändert; eine veraltete Freigabe, unbekannte Evidenz oder neue Änderung bleibt ein Stoppsignal. Diese Änderung gilt erst nach Annahme auf main; ihre Annahme nach der aktuell strengeren Policy, vorzugsweise menschlicher Merge.

## Alternativen und Risiken
- Strikte letzte-Pusher-Trennung beibehalten: im Zweierteam nach einem Update des Reviewers dritte Person nötig.
- Keine Pflichtreviews: abgelehnt, da kein technisch erzwungenes menschliches Review mehr.
- Gewählt: weiterhin mindestens eine Fremdfreigabe, zusätzliche letzte-Pusher-Trennung entfällt. Der menschliche Reviewer kann eigene Nachträge am fremden PR freigeben. Die menschliche Prüfung auf die finale SHA, Stale-Review-Dismissal und Pflichtchecks bleiben zentral. Keine zusätzliche Ruleset-Änderung oder Ausnahme für diesen PR. Ein Textstandard ersetzt keine technische Sperre.

## Implementierungsumfang nach Gate 1
- AGENTS.md und templates/AGENTS.md: nur letzte-Pusher-Ausschluss entfernen; PR-Autor, KI-Selbstfreigabe sowie alle anderen Voraussetzungen unverändert. Eindeutige Bedeutung der Human-Verified-Evidenz.
- scripts/merge-evidence.py und tests/unit/test_merge_evidence.py: autorisierter menschlicher Reviewer=letzter Pusher erlaubt; reviewer=author (auch case-insensitive), KI-Review/unklare Menschlichkeit, Kommentar, stale oder abweichende SHA, fehlende Berechtigung und Pflichtchecks bleiben fail-closed. Last-Pusher-Daten optional als Auditmetadatum, nicht Autorisierungskriterium.
- doxs/architecture/adr/README.md: ADR-008 ergänzen und ADR-007 als angenommen dokumentieren, historischen Inhalt nicht löschen; arc42, Benutzer-/Adminhandbuch, PR-Templates und Teststrategie/-fälle/-traceability/-report konsistent aktualisieren. Historischen PR-5-Entwurf als überholt kennzeichnen. Bei zusammengeführten Dokumenten auf main die nachweislich verlorenen Polyglot-v2-Abschnitte aus dem gemergten PR #3 wiederherstellen, ohne neue CI-Funktionalität zu implementieren.
- Keine Änderungen an Workflow-Code, zentralem Checknamen, Credentials, Rechten, Ruleset oder Zielprojekten. Rollouts in Zielprojekten sind separat zu genehmigen.

## Abnahme
1. Positiv: menschlicher autorisierter Reviewer unterscheidet sich vom PR-Autor, ist zugleich letzter Pusher; positives Entscheidungsmodell bei validem aktuellen SHA, grünem Gate und allen weiteren Voraussetzungen.
2. Positiv: Reviewer ist weder Autor noch Pusher; bisheriger Standardfall funktioniert weiterhin.
3. Negativ: PR-Autor als Reviewer, KI-Selbstfreigabe/unklare menschliche Identität, Kommentar oder zurückgezogenes Review, stale/fehlender/abweichender SHA, fehlende Rechte, fehlgeschlagene oder unbekannte Pflichtchecks, offene Diskussionen, nicht aktuelle Basis, Draft, fehlende Schutzregeln oder Bypass.
4. Vollständige lokale unittest-Regression und Dokumentationscheck, tatsächlicher GitHub CI-Lauf auf Implementierungs-Head; keine Live-Merge-Operation durch Tests.
5. Menschliche Gate-2-Review auf finalem Implementierungs-Head. Bei Änderung der Policy auf dem Zielbranch weiterhin keine rückwirkende Autorisierung.

Nachweis: [PR #3](https://github.com/cndrbrbr/dev-standards/pull/3), [PR #5](https://github.com/cndrbrbr/dev-standards/pull/5), [Ruleset](https://github.com/cndrbrbr/dev-standards/settings/rules/29980126), [GitHub Review-Regeln](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/approving-a-pull-request-with-required-reviews).

Rollback: reviewed PR, der ADR-008 und seine Änderungen zurücknimmt; Schutzregeln nicht temporär umgehen. Falls danach technische und textliche Regeln abweichen, explizite Admin-Abstimmung. Bis Gate 1 keine Implementierungsänderung.

## Gate 1 und Umsetzung
Freigabe zur Implementierung am 19.12.2026 durch UmaruDoma ([Review](https://github.com/cndrbrbr/dev-standards/pull/6#pullrequestreview-6423956412)) und Eigentümerin im Chat, bezogen auf Entwurfs-SHA 427b043366e81351cd2cdf08df1f18eeb56c0679. Gate 2 erfordert neue menschliche finale Freigabe nach Implementierung. Testnachweise siehe [Testbericht](../testing/test-report.md).
