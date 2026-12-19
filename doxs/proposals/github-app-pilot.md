# Entwurf: getrennte GitHub-App-Identität für menschlich kontrollierte KI-Merges

Status: Proposed; keine App registriert, installiert oder autorisiert. Basis: main 3614cfa. Gate 1 ausstehend; Gate 2 und bestehendes AGENTS.md bleiben unverändert.

## Problem und Ziel
Der heutige Connector erstellt PRs im Namen des menschlichen Owners. GitHub akzeptiert keine Selbstfreigabe. Eine dedizierte App soll neue PRs unter eigener Identität eröffnen; die menschliche Eigentümerin reviewt den unveränderten finalen Head. Erst nach echter GitHub-Freigabe darf ein separater vertrauenswürdiger Merge-Prozess den erwarteten Head mergen. Bereits bestehende PRs wechseln dadurch nicht ihren Autor.

## Geplante Registrierung (keine Zugangsdaten)
- Name: dev-standards-ci-agent (Verfügbarkeit prüfen); private App, nur dieses Konto.
- Homepage: https://github.com/cndrbrbr/dev-standards
- Webhooks zunächst deaktiviert, keine OAuth-Callback-URL, keine Benutzerautorisierung.
- Repository permissions: Metadata read (obligatorisch), Contents read/write (Branch/Commit und Merge), Pull requests read/write (PR erstellen, lesen), Checks read und Actions read (Status lesen). Commit statuses read nur sofern benötigt. Keine Administration write, kein Bypass, keine Issues/Secrets/Deployments. Workflows write nur separat begründet und freigegeben, falls die App selbst Workflow-Dateien verändern muss; Pilot für gewöhnliche Codeänderung.
- Installation ausschließlich im ausgewählten Pilotrepository dev-standards; erst nach expliziter Freigabe. Keine anderen Repositories.
- Private Key nur in vertrauenswürdiger, separater Ausführungsumgebung verwahren; keine Schlüssel, Tokens oder Installationsdaten in PR, CI-Logs oder Chat. Kurzlebige Installationstokens auf Zielrepo und Operation begrenzen, Rotation/Widerruf vorsehen.

## Vertrauensgrenze und Entscheidungsprozess
Gates bleiben unabhängig. Aktuell geltendes AGENTS.md fordert menschlichen Merge: Änderung dieser Regel ist ein eigener, menschlich freizugebender ADR/PR, nicht automatisch Teil dieses Entwurfs. Kein Merge durch App bis zur Annahme der neuen Regel. Der operative Merge-Client läuft außerhalb untrusted PR-Code, liest PR, aktuelle Head-SHA, autorisierte menschliche GitHub-APPROVED-Reviews auf diesem Stand, erforderliche Checks, offene Diskussionen und GitHub-Regeln. Bei fehlendem Nachweis, Race, Draft, Änderung am Head, fehlerhaften Checks oder unklarer Identität: stoppen. GitHub Merge API mit expected head SHA; der bestehende Ruleset bleibt ohne Bypass. Die App darf keine selbst ausgestellte Review als menschliche Freigabe werten.

## Abnahme vor Aktivierung
1. Mensch genehmigt Entwurf, Berechtigungen und Pilotumfang.
2. App registrieren und ausschließlich Pilot installieren; separater Runtime-Client muss App-Identität nachweislich verwenden (bestehender Chat-Connector ist nicht automatisch umstellbar).
3. Test-PR unter App-Identität, menschliche Review möglich. Negativ: ohne Review, alte Review, falscher Head, fehlender/roter/skipped Check und direkter Push müssen abgelehnt werden.
4. Positiv: nur menschlich freigegebener Head plus grüne erforderliche Checks. Nachweis der Actor-Identität und Merge-Audit; keine produktive Freigabe im Test.
5. Rollback: App-Installation suspendieren/entfernen und Schlüssel widerrufen; Ruleset unverändert.
6. Erst nach zweitem menschlichem Review und bewusster ADR-/AGENTS.md-Migration produktive Aktivierung. 

Referenzen: [Registrierung](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app), [Berechtigungen](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/choosing-permissions-for-a-github-app), [Merge API](https://docs.github.com/en/rest/pulls/pulls#merge-a-pull-request).
