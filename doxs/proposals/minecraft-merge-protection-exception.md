# ADR-009 (Proposed) – Minecraft-Ausnahme vom technischen Merge-Schutz

Status: Gate 1 freigegeben, Implementierungskandidat; wirksam erst nach menschlicher Annahme. Datum: 2026-12-19.

## Kontext und Ziel
Die Eigentümerin möchte Minecraft-Projekte ohne verpflichtenden technischen Merge-Schutz betreiben. GitHub Actions sollen weiterhin Qualitätsnachweise liefern. Die menschliche Entscheidung über einen KI-Merge bleibt verbindlich. Ergänzt ADR-002, ADR-003, ADR-007 und ADR-008 ausschließlich hinsichtlich der technischen Durchsetzung. [Ist-Architektur](../architecture/arc42/README.md), [ADRs](../architecture/adr/README.md).

## Entscheidungsvorschlag / exakter Zusatz für AGENTS.md und templates/AGENTS.md

> **Minecraft repository exception (ADR-009).** Only repositories explicitly designated as Minecraft projects in the owner-approved exception register on the accepted policy branch may omit GitHub-enforced PR review and required status-check merge protection. This exception does not authorize removal or bypass of existing rules. Do not activate mandatory merge protection for these repositories during standard rollout. Continue running configured GitHub Actions and reporting their real results; a human may merge according to the repository's actual permissions and rules. For AI-executed merges, Gate 1 and Gate 2 still apply: independently verify an authorized human GitHub APPROVED review of the exact final head by someone other than the PR author (the reviewer may be the last pusher), successful all policy-required checks even when GitHub does not enforce them, resolved discussions, a current mergeable non-draft PR, and no bypass of any existing rules. Verify the exception against the trusted accepted target-branch policy and verify the actual applicable rules, including their absence where authorized; only the requirement for active technical merge protection is waived. The accepted policy may reside on an unprotected target branch for a registered exception. Use the existing authorized identity and exact expected_head_sha. Missing, stale, failed, skipped or unknown evidence blocks an AI merge. Never self-approve, impersonate human approval, change rules to enable a merge, push directly to main, or automatically merge without human approval. Record the exception decision, rule state, human review URL, head, required check results, actor and resulting merge SHA. All other repositories retain the existing protection requirement. This policy adoption PR itself must be merged by a human under the previously effective policy.

Geltungsbereich: exakte Repository-Identität, überprüfter Minecraft-Hauptzweck und Eigentümerfreigabe; keine Freigabe über PR-kontrollierte Profile, Namensheuristiken oder selbst gemeldete Flags. Bei unbekannter Zuordnung gilt der bisherige Standard. Registrierte Ausnahmen werden bei Änderung des Zwecks oder auf Anforderung der Eigentümerin überprüft, ohne automatisch bestehende GitHub-Regeln zu ändern.

Vorschlag für initiales Register (alle unter cndrbrbr; Minecraft-Bezug in README verifiziert):
- minecraftDash, minecraftUtils, minecraftHostingServer, javascriptMinecraftWorkshopServer
- cubbermine, mineback, webscriptcraft, StudendcontrolsServer
- buildcontest, geomaptools, script4kids, cavecompass
- BlockWatch, bedwars, vapvp, WorldMystery

Weitere mögliche Projekte (z.B. prometheus4spigot, CommandPulse) werden erst nach Zweckprüfung und expliziter Registrierung aufgenommen. Das Register muss mit dieser Freigabe bestätigt werden; keine ungeprüfte automatische Klassifizierung. Die zentrale Bibliothek dev-standards und Nicht-Minecraft-Projekte bleiben unverändert geschützt.

## Architektur, Alternativen und Risiken
Zwei Vertrauenspfade: Standard verlangt verifizierte aktive Regeln; registrierte Ausnahme verlangt verifizierten tatsächlichen Regelzustand und alle übrigen Gate-2-Evidenzen. Soll-Checks werden aus akzeptierter Policy/Projektkonfiguration und vorhandenen Regeln ermittelt (nicht leere Liste, auch ohne enforced checks); PR-Änderungen können sie nicht eigenmächtig abwählen. Die zentrale CI, Adapter, Quality Gates und Check-Ergebnisse werden nicht abgeschwächt. Kein API-Schreiben für Regeln, kein neuer Token, keine GitHub-App oder Auto-Merge. Die technische Sperre fehlt bei Ausnahmeprojekten: Menschen mit Schreibrechten können ggf. ohne Review oder bei roten Checks mergen; Race Conditions (z.B. paralleles Pushen, veränderte Review-/Regelzustände) sind ohne technische Enforcement nicht vollständig vermeidbar. Insbesondere Hosting-/Backup-Repositories haben erhöhtes Betriebsrisiko. Bei unklarer Evidenz ist ein KI-Merge verboten. Alternativen: überall verpflichtender Schutz (vom Nutzer für Minecraft abgelehnt) oder rein manuelle Merge-Ausführung (bewahrt menschliche Entscheidung, aber weniger Automatisierung).

## Implementierungsplan (erst Gate 1)
- AGENTS.md und templates/AGENTS.md: obiger Zusatz und eindeutige Vorrangregel, identische Texte.
- ARC42, ADR-Register, Admin-/Benutzerhandbuch und beide PR-Templates: Standard vs. Ausnahme, autorisierte Liste und Überprüfungsverfahren; Checks immer sichtbar, KI weiterhin fail-closed.
- scripts/merge-evidence.py und tests/unit/test_merge_evidence.py: explizite Ausnahme-Evidenz, tatsächliche Regeln verifizieren, keine pauschale Lockerung von rules_verified/no_bypass; positive und negative Fälle; Entscheidung aus vertrauenswürdiger akzeptierter Policy, nicht selbst gemeldeten PR-Werten. Keine Live-Merge-Funktion.
- doxs/testing/test-cases.md, test-strategy.md, traceability.md, test-report.md: Nachweise und Grenzen. Detaillierte Umsetzung gemäß akzeptiertem Register.
- Keine Änderung von Projekt-Repositories oder vorhandenen GitHub-Regeln; separater Rollout und ggf. administrativer Auftrag erforderlich.

## Abnahme / Testplan
- M09a: Nicht-Minecraft, unbekannte/fehlende Ausnahmeevidenz oder nicht akzeptierte Policy ohne aktiven Schutz bleiben gesperrt.
- M09b: Registrierte Ausnahme, verifiziert ungeschützt, aktuelle echte menschliche Fremdfreigabe, vollständige grüne Soll-Checks und übrige Gate-2-Bedingungen erfüllt: Modell zulässig.
- M09c: Selbstreview, stale head, fehlgeschlagene/fehlende/übersprungene Checks, leere Soll-Checkliste, unbekannte Regeln, Bypass oder manipulierte Ausnahme: Modell gesperrt, auch Minecraft.
- M09d: Bestehende Regeln werden eingehalten, nicht abgebaut; protected Standard unverändert; identische AGENTS-/PR-Templates.
- M09e: lokale Unit-Regression und Dokumentationschecks, GitHub Self-CI auf finalem Implementierungs-Head; keine Live-Merges, kein Produktivrollout und keine GitHub-Regeländerung als Test. Bestehende Pflichtchecks werden nicht geändert. Ergebnis aktuell: noch nicht ausgeführt (Entwurf).
- Menschliche Abschlussreview des finalen Heads und menschlicher Merge nach bisheriger Policy erforderlich.

## Gate 1
Gate 1: Eigentümerin bestätigte im Chat PR #7 und ADR-009 samt Entwurfsumfang auf Commit 9ac3cff83ba290eb552c2632ab6109ef37ba9a78. Gate 2 bleibt ausstehend; dieser PR muss durch einen Menschen gemergt werden.
