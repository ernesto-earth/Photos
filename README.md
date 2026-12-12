# Photos – Familienalbum

Statische Fotoseite: http://heger.earth/photos/ · Vorprod: http://heger.earth/vorprod/photos/

## Neues Album

1. Foto-Ordner nach `eingang/` legen, z. B. `eingang/2026 Weihnacht` (Vorlage und Kurzanleitung: `eingang/_vorlage/`).
   Vom iPhone: als JPEG exportieren und über iCloud Drive › Dokumente › a.5. Projekte › Photos › eingang/ ablegen.
2. Übernehmen: `node album-neu.mjs eingang/2026 Weihnacht --probe` (nur prüfen), dann ohne `--probe`.
   Die Fotos landen in `Bilder/2026 Weihnacht/` – bestehende Alben werden ergänzt, Originale werden nie
   überschrieben –, der eingang-Ordner wandert nach `eingang/erledigt/`.
3. `./veroeffentlichen.sh "Album Weihnacht 2026 ergänzt"` – erzeugt die Webfassungen, prüft, pusht auf `main`
   und prüft Vorprod.
4. Nach Ansicht auf Vorprod live schalten: `./veroeffentlichen.sh --freigeben <commit>`.

Nur ansehen (ohne Veröffentlichen): `python3 bilder-aufbereiten.py`, dann `cd seite && python3 -m http.server 8765`
und http://localhost:8765/ öffnen.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `Bilder/` | Originale, nur lokal (nicht im Repo) |
| `eingang/` | neue Alben von Mac/iPhone, nur lokal; Übernahme mit `album-neu.mjs` |
| `album-neu.mjs` | verschiebt Foto-Ordner aus `eingang/` nach `Bilder/` (ergänzt bestehende Alben) |
| `bilder-aufbereiten.py` | erzeugt `seite/alben/<album>/{gross,klein}/*.jpg` (2000/640 px, ohne Metadaten) und `seite/alben.json` |
| `seite/` | die veröffentlichte Seite: `index.html`, `app.js`, `style.css`, `alben.json`, `alben/` |
| `seite-pruefen.mjs` | Prüfung vor jedem Veröffentlichen (lokal und in der Action) |
| `deploy-pruefen.mjs` | prüft nach dem Deploy Erreichbarkeit und `version.json` |
| `veroeffentlichen.sh` | Veröffentlichen wie in allen COS-Projekten (E-035) |
| `.github/workflows/deploy.yml` | Push auf `main` → Vorprod, auf `prod` → live (FTPS) |

Adressen in der Seite: `#/` Übersicht, `#/<album>` Album, `#/<album>/<foto>` Foto im Leuchtkasten.
