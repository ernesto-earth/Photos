# Projektstatus – Photos

Alleinige aktuelle Statusquelle dieses registrierten Projekts.

| Feld | Wert |
|---|---|
| Projekt | Photos |
| Arbeitsstatus | aktiv; Vorprod (heger.earth/vorprod/photos/) und Prod (heger.earth/photos/) live. |
| Letzte Statusaktualisierung | 2026-12-12T15:41:29+01:00 |
| Zuletzt erledigt | 12.12.2026: eingang/-Workflow für neue Fotoalben angelegt (album-neu.mjs, Vorlage, .gitignore, README – analog Rezepte); Veröffentlichung auf main läuft mit diesem Commit. |
| Nächster Schritt | Status-Commit mit Commit-Nr.; COS-Prüfungsmeldung zu COS-044; CLAUDE.md-Notiz zum Workflow wartet auf Freigabe der Sicherheitsabfrage. |
| Offene Entscheidung | keine |
| Inhaltsstand | geprüft: 10 Alben mit 226 Fotos aus Bilder/, Webfassungen ohne Metadaten (seite-pruefen.mjs bestanden). |
| Prüfstand | geprüft: Prod-Deploy 45478164145 erfolgreich; Prod HTTP 200, version.json bestätigt d14bf4c. |
| Site-Stand | veröffentlicht: https://www.heger.earth/photos/ aus d14bf4c (Branch prod); Vorprod https://www.heger.earth/vorprod/photos/. |
| Site-Projekt-ID | GitHub ernesto-earth/photos |
| Site-Version | Commit d14bf4c / 2026-11-24T20:11:42.633Z (Prod) |
| Site-URL | http://heger.earth/photos/ |
| Zuletzt aktualisiert durch | Claude Code |

## Belege

- 24.11.2026: Entscheidungen Ernesto – Seite und Repo öffentlich ohne Passwort, Adresse /photos/, nur JPG/JPEG, Repo in Git und Steuerung über den Chief of Staff.
- 24.11.2026: Erste Freigabe nach prod. Der Branch prod wurde mit `git push origin d14bf4c:prod` angelegt (das Skript setzt einen vorhandenen prod voraus); der Deploy lief per workflow_dispatch, weil der Pfadfilter beim Anlegen des Branches keinen Lauf auslöste.
- 12.12.2026: eingang/-Workflow angelegt (COS-044, analog Rezepte): album-neu.mjs übernimmt jpg/jpeg-Ordner nach Bilder/<Album> (bestehende Alben werden ergänzt, Originale werden nie überschrieben), die Quelle wandert nach eingang/erledigt/; eingang/ ist lokal (.gitignore); Vorlage eingang/_vorlage/README.txt. Tests 12.12.2026 bestanden: Probe, Übernahme, Ergänzung, Kollisions-Schutz, Jahres-Register, Nicht-JPG-Filter.
- 12.12.2026: CLAUDE.md-Notiz zum Workflow nicht gefasst – die Hermes-Sicherheitsabfrage für die geschützte Datei lief offen (Timeout); bei Bedarf nachtragen.
