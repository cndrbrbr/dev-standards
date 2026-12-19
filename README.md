# dev-standards
Architecture-driven AI Software Engineering — v0.1 implementation candidate.

Generische, wiederverwendbare CI-Standards für Python und Maven mit formalem Dokumentationscheck. Noch kein Rollout, keine automatische Freigabe und kein Deployment.

- [Architektur](doxs/architecture/arc42/README.md)
- [ADRs](doxs/architecture/adr/README.md)
- [Implementierungsentwurf](doxs/proposals/implementation-v1.md)
- [Administration](doxs/manuals/administration/README.md)
- [Benutzerhandbuch](doxs/manuals/user/README.md)
- [Testbericht](doxs/testing/test-report.md)

Lokal (Python 3.12): `python -m unittest discover -s tests -v` und `python scripts/check-standards.py --root . --profile profiles/self.json`.

## Polyglot v2 (in Arbeit)
[Entwurf und Zwischenstand](doxs/proposals/polyglot-ci-v2.md) für Mehrkomponentenprofile und Sprachadapter. Keine produktive Freigabe; v1 bleibt verwendbar.
