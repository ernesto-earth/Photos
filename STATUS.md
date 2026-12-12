# Projektstatus – Photos

Alleinige aktuelle Statusquelle dieses registrierten Projekts.

| Feld | Wert |
|---|---|
| Projekt | Photos |
| Arbeitsstatus | aktiv; Prod (heger.earth/photos/) live aus aabee71, Vorprod mit Qualitätskorrekturen aus 8234cf2. |
| Letzte Statusaktualisierung | 2026-12-12T21:21:17+01:00 |
| Zuletzt erledigt | 12.12.2026: Qualitätsprüfung; korrigiert auf Vorprod (8234cf2): 99 Fotos mit Adobe-RGB/P3-Profil nach sRGB umgerechnet (vorher blass), Großansicht schließt per Verlauf-Zurück, Seite dahinter gesperrt. |
| Nächster Schritt | Korrekturen auf Vorprod durch Ernesto abnehmen lassen und auf Anweisung nach prod freigeben (./veroeffentlichen.sh --freigeben 8234cf2). |
| Offene Entscheidung | keine |
| Inhaltsstand | geprüft: 10 Alben mit 226 Fotos aus Bilder/, Webfassungen in sRGB und ohne Metadaten (seite-pruefen.mjs bestanden). |
| Prüfstand | geprüft: Vorprod-Deploy 49020706405 erfolgreich, version.json bestätigt 8234cf2; Großansicht lokal im Browser getestet. |
| Site-Stand | veröffentlicht: https://www.heger.earth/photos/ aus aabee71 (Branch prod); Vorprod aus 8234cf2 noch nicht freigegeben. |
| Site-Projekt-ID | GitHub ernesto-earth/photos |
| Site-Version | Prod aabee71 (version.json d14bf4c); Vorprod 8234cf2 / 2026-12-12T20:11:46.668Z |
| Site-URL | http://heger.earth/photos/ |
| Zuletzt aktualisiert durch | Claude Code |

## Belege

- 24.11.2026: Entscheidungen Ernesto – Seite und Repo öffentlich ohne Passwort, Adresse /photos/, nur JPG/JPEG, Repo in Git und Steuerung über den Chief of Staff.
- 24.11.2026: Erste Freigabe nach prod. Der Branch prod wurde mit `git push origin d14bf4c:prod` angelegt (das Skript setzt einen vorhandenen prod voraus); der Deploy lief per workflow_dispatch, weil der Pfadfilter beim Anlegen des Branches keinen Lauf auslöste.
- 12.12.2026: eingang/-Workflow angelegt (COS-044, analog Rezepte, Commit aabee71): album-neu.mjs übernimmt jpg/jpeg-Ordner nach Bilder/<Album> (bestehende Alben werden ergänzt, Originale werden nie überschrieben), die Quelle wandert nach eingang/erledigt/; eingang/ ist lokal (.gitignore); Vorlage eingang/_vorlage/README.txt. Tests 12.12.2026 bestanden: Probe, Übernahme, Ergänzung, Kollisions-Schutz, Jahres-Register, Nicht-JPG-Filter.
- 12.12.2026: CLAUDE.md-Notiz zum Workflow nicht gefasst – die Hermes-Sicherheitsabfrage für die geschützte Datei lief offen (Timeout); bei Bedarf nachtragen.
- 12.12.2026: COS-044 live: Ernesto hat den Auftrag auf „geprüft“ gesetzt, Hermes freigegeben: prod von d14bf4c auf aabee71 vorgespult (3 Commits: 07c9edc, e843713, aabee71). Keine Deploy-Action seit d14bf4c (keine Seitenpfade geändert); Prod HTTP 200, version.json bestätigt d14bf4c940b76cd5b242aaee9c0edaa6b1bc6be0 (inhaltlich gleich mit aabee71).
- 12.12.2026: Qualitätsprüfung (Claude). Vorherige Werte: Zuletzt erledigt: 12.12.2026: COS-044 live: prod auf aabee71 vorgespult (kein Site-Deploy, nur Code/Doku); Prod HTTP 200, version.json bestätigt d14bf4c (inhaltlich gleich).; Prüfstand: geprüft: COS-044-Freigabe erfolgreich (prod → aabee71); Prod HTTP 200, version.json bestätigt d14bf4c (inhaltlich gleich mit aabee71).; Site-Stand: veröffentlicht: https://www.heger.earth/photos/ aus aabee71 (Branch prod); Vorprod https://www.heger.earth/vorprod/photos/.
