# Projektstatus – Photos

Alleinige aktuelle Statusquelle dieses registrierten Projekts.

| Feld | Wert |
|---|---|
| Projekt | Photos |
| Arbeitsstatus | aktiv; Prod (heger.earth/photos/) liefert die Seite aus 8fedf21 (COS-045 live); main und prod inhaltlich auf demselben Stand. |
| Letzte Statusaktualisierung | 2026-12-13T09:45:19+01:00 |
| Zuletzt erledigt | 13.12.2026: COS-045 live – Foto innovation-iiii aus Album „Sonstiges“ entfernt (Original nach Bilder/_entfernt/sonst/), direkt live per E-045, Commit 8fedf21. |
| Nächster Schritt | Kein offener Schritt – alles Beauftragte ist erledigt. |
| Offene Entscheidung | keine |
| Inhaltsstand | veröffentlicht: 10 Alben mit 225 Fotos aus Bilder/ (COS-045: 1 Foto aus „Sonstiges“ entfernt), Webfassungen in sRGB und ohne Metadaten (seite-pruefen.mjs bestanden). |
| Prüfstand | geprüft: Prod-Deploy 49088559133 erfolgreich; Prod HTTP 200, version.json bestätigt 8fedf21. |
| Site-Stand | veröffentlicht: https://www.heger.earth/photos/ aus 8fedf21 (Branch prod); Vorprod https://www.heger.earth/vorprod/photos/. |
| Site-Projekt-ID | GitHub ernesto-earth/photos |
| Site-Version | Commit 8fedf21 / 2026-12-13T08:43:04.469Z (Prod) |
| Site-URL | http://heger.earth/photos/ |
| Zuletzt aktualisiert durch | Hermes |

## Belege

- 13.12.2026: COS-045 live (Hermes): Foto innovation-iiii (Innovation_IIII.jpg) aus Album „Sonstiges“ entfernt, Original nach Bilder/_entfernt/sonst/ (wiederherstellbar); Webfassungen aus seite/alben/sonst/ entfernt. Commit 8fedf21 direkt live per E-045 (prod → 8fedf21), Deploy-Action 49088559133 success, Prod HTTP 200, version.json bestätigt 8fedf21a649abb58ef10d20cb984fbef96cc8ed3. Inhaltsstand 226 → 225 Fotos.
- 24.11.2026: Entscheidungen Ernesto – Seite und Repo öffentlich ohne Passwort, Adresse /photos/, nur JPG/JPEG, Repo in Git und Steuerung über den Chief of Staff.
- 24.11.2026: Erste Freigabe nach prod. Der Branch prod wurde mit `git push origin d14bf4c:prod` angelegt (das Skript setzt einen vorhandenen prod voraus); der Deploy lief per workflow_dispatch, weil der Pfadfilter beim Anlegen des Branches keinen Lauf auslöste.
- 12.12.2026: eingang/-Workflow angelegt (COS-044, analog Rezepte, Commit aabee71): album-neu.mjs übernimmt jpg/jpeg-Ordner nach Bilder/<Album> (bestehende Alben werden ergänzt, Originale werden nie überschrieben), die Quelle wandert nach eingang/erledigt/; eingang/ ist lokal (.gitignore); Vorlage eingang/_vorlage/README.txt. Tests 12.12.2026 bestanden: Probe, Übernahme, Ergänzung, Kollisions-Schutz, Jahres-Register, Nicht-JPG-Filter.
- 12.12.2026: CLAUDE.md-Notiz zum Workflow nicht gefasst – die Hermes-Sicherheitsabfrage für die geschützte Datei lief offen (Timeout); bei Bedarf nachtragen.
- 12.12.2026: COS-044 live: Ernesto hat den Auftrag auf „geprüft“ gesetzt, Hermes freigegeben: prod von d14bf4c auf aabee71 vorgespult (3 Commits: 07c9edc, e843713, aabee71). Keine Deploy-Action seit d14bf4c (keine Seitenpfade geändert); Prod HTTP 200, version.json bestätigt d14bf4c940b76cd5b242aaee9c0edaa6b1bc6be0 (inhaltlich gleich mit aabee71).
- 12.12.2026: Qualitätsprüfung (Claude). Vorherige Werte: Zuletzt erledigt: 12.12.2026: COS-044 live: prod auf aabee71 vorgespult (kein Site-Deploy, nur Code/Doku); Prod HTTP 200, version.json bestätigt d14bf4c (inhaltlich gleich).; Prüfstand: geprüft: COS-044-Freigabe erfolgreich (prod → aabee71); Prod HTTP 200, version.json bestätigt d14bf4c (inhaltlich gleich mit aabee71).; Site-Stand: veröffentlicht: https://www.heger.earth/photos/ aus aabee71 (Branch prod); Vorprod https://www.heger.earth/vorprod/photos/.
