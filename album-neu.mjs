#!/usr/bin/env node
// album-neu.mjs – übernimmt neue Fotoalben aus eingang/ nach Bilder/ (analog rezept-neu.mjs).
//
// Aufruf:
//   node album-neu.mjs eingang/<ordnername> [album-name] [--probe]
//   node album-neu.mjs <beliebiger Ordnerpfad> [album-name] [--probe]
//
//   quelle:      Ordner mit Fotos (jpg/jpeg); auch als Name innerhalb von eingang/ angebbar.
//   album-name:  Zielordner unter Bilder/; ohne Angabe der Quellen-Ordnername.
//                Namenskonvention (siehe README): „<Jahr> <Titel>" wie „2026 Weihnacht",
//                Monat wie „2026 11" (= November), oder „sonst".
//   --probe:     nur prüfen und melden, nichts verschieben.
//
// Die Fotos (inkl. Unterordner) werden nach Bilder/<album-name>/ verschoben; besteht das
// Album schon, wird es ergänzt. Originale werden nie überschrieben (Dateikollisionen => Fehler).
// Der Quellen-Ordner wandert danach (wenn er in eingang/ lag) nach eingang/erledigt/.
// Die Webfassungen erzeugt anschließend ./veroeffentlichen.sh (bilderaufbereitung läuft automatisch).

import { existsSync, readdirSync, statSync, mkdirSync, renameSync } from 'node:fs';
import { join, basename, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = fileURLToPath(new URL('.', import.meta.url)); // Projektordner (mit /)
const BILDER = join(ROOT, 'Bilder');
const EINGANG = join(ROOT, 'eingang');
const ERLEDIGT = join(EINGANG, 'erledigt');
const AUSGESCHLOSSEN = new Set(['images', 'assets']); // alte Galerie-Exporte (siehe CLAUDE.md)
const MONATE = ['', 'Januar', 'Februar', 'März', 'April', 'Mai', 'Juni',
  'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];

const stop = (msg) => { console.log(`ERGEBNIS: FEHLER – ${msg}`); process.exit(1); };
const fotoText = (n) => `${n} Foto${n === 1 ? '' : 's'}`;

const argv = process.argv.slice(2);
const probe = argv.includes('--probe');
const pos = argv.filter((a) => a !== '--probe');
if (pos.length < 1 || pos.length > 2) {
  console.log('Aufruf: node album-neu.mjs eingang/<ordnername> [album-name] [--probe]');
  console.log('  Übernahme von Foto-Ordnern (jpg/jpeg) nach Bilder/<album-name> – siehe README „Neues Album aus eingang/".');
  process.exit(1);
}

// --------------------------------------------------------------- Quelle
let quelle = resolve(pos[0]);
if (!existsSync(quelle)) {
  // auch als Name innerhalb von eingang/ oder relativ zum Projektordner suchen
  const treffer = [join(EINGANG, pos[0]), resolve(ROOT, pos[0])].find((v) => existsSync(v));
  if (treffer) quelle = resolve(treffer);
  else stop(`Ordner nicht gefunden: ${pos[0]} (weder als Pfad noch als Name in eingang/).`);
}
if (!statSync(quelle).isDirectory()) stop(`„${pos[0]}" ist kein Ordner.`);

// --------------------------------------------------------------- Album-Name
let name = (pos[1] ?? basename(quelle)).trim();
if (!name || name === '.' || name === '..' || name.includes('/')) stop(`Ungültiger Album-Name „${name}".`);
if (!/^(\d{4})(\s+.*)?$/.test(name) && name.toLowerCase() !== 'sonst') {
  stop(`Album-Name „${name}" beginnt nicht mit dem Jahr. Konvention: „<Jahr> <Titel>" (z. B. „2026 Weihnacht", Monat „2026 11") oder „sonst" – siehe README.`);
}
if (existsSync(join(BILDER, name)) && !statSync(join(BILDER, name)).isDirectory()) {
  stop(`Bilder/${name} existiert als Datei, nicht als Ordner.`);
}

// Anzeige-Titel wie bilder-aufbereiten.py (nur für die Meldung)
function titelAnzeige(n) {
  const m = n.match(/^(\d{4})\s+(.+)$/);
  if (m) {
    const rest = m[2].trim();
    if (/^\d{1,2}$/.test(rest) && +rest >= 1 && +rest <= 12) return `${MONATE[+rest]} ${m[1]}`;
    return `${rest} ${m[1]}`;
  }
  if (/^sonst/i.test(n)) return 'Sonstiges';
  return n;
}

// --------------------------------------------------------------- Fotos sammeln
const fotos = []; // { von, rel } – jpg/jpeg
const andere = []; // { von, rel } – alles andere (wird mitverschoben, aber nicht veröffentlicht)
function walking(dir, rel) {
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    if (e.name.startsWith('.')) continue; // versteckte Einträge (auch .DS_Store)
    const voll = join(dir, e.name);
    const r = rel ? `${rel}/${e.name}` : e.name;
    if (e.isDirectory()) {
      if (AUSGESCHLOSSEN.has(e.name.toLowerCase())) continue; // Galerie-Exporte ignorieren
      walking(voll, r);
    } else if (e.isFile()) {
      (/\.(jpe?g)$/i.test(e.name) ? fotos : andere).push({ von: voll, rel: r });
    }
  }
}
walking(quelle, '');
if (!fotos.length) {
  stop(`Keine Fotos (jpg/jpeg) in „${basename(quelle)}" gefunden${andere.length ? `; da sind nur: ${andere.map((f) => f.rel).join(', ')}` : ''}.`);
}

// --------------------------------------------------------------- Ziel prüfen (nichts überschreiben)
const ziel = join(BILDER, name);
const existiert = existsSync(ziel);
const kollisionen = [...fotos, ...andere].filter((f) => existsSync(join(ziel, f.rel))).map((f) => f.rel);
if (kollisionen.length) {
  stop(`In Bilder/${name}/ existieren diese Dateien schon: ${kollisionen.slice(0, 5).join(', ')}${kollisionen.length > 5 ? ` … (${kollisionen.length} gesamt)` : ''}. Originale werden nicht überschrieben – bitte in der Quelle umbenennen.`);
}

// --------------------------------------------------------------- Probe oder Übernahme
const alter = existiert ? `Album „${name}" existiert schon – es wird ergänzt.` : `Neues Album „${name}".`;
if (probe) {
  console.log('== Probe – nichts verschoben.');
  console.log(`Quelle: ${quelle}`);
  console.log(`${alter} ${fotoText(fotos.length)} (jpg/jpeg), auf der Seite als „${titelAnzeige(name)}".`);
  if (andere.length) console.log(`Wird mitverschoben, aber nicht veröffentlicht: ${andere.map((f) => f.rel).join(', ')}`);
  const wohinText = dirname(quelle) === EINGANG ? ', die Quelle nach eingang/erledigt/' : '';
  console.log(`ERGEBNIS: OK – Probe, nichts verändert. Ohne --probe: Fotos nach Bilder/${name}/${wohinText} wandern.`);
  process.exit(0);
}

mkdirSync(ziel, { recursive: true });
const alle = [...fotos, ...andere];
let verschoben = 0;
try {
  for (const f of alle) {
    const nach = join(ziel, f.rel);
    mkdirSync(dirname(nach), { recursive: true });
    renameSync(f.von, nach); // gleiche Volume – atomar und schnell
    verschoben++;
  }
} catch (e) {
  stop(`Nach ${verschoben} von ${alle.length} Dateien abgebrochen: ${e.message}. Der Rest liegt noch in ${quelle}.`);
}

// Leeren Quellen-Ordner wegräumen (nur wenn er in eingang/ lag) – analog eingang/erledigt/ aus Rezepte
let erledigt = '';
if (dirname(quelle) === EINGANG) {
  mkdirSync(ERLEDIGT, { recursive: true });
  const d = new Date();
  const pad = (n) => String(n).padStart(2, '0');
  const ts = `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}`;
  const wohin = join(ERLEDIGT, `${basename(quelle)}-${ts}`);
  renameSync(quelle, wohin);
  erledigt = ` Der Ordner liegt in eingang/erledigt/${basename(quelle)}-${ts}/.`;
}

console.log(`ERGEBNIS: OK – Album „${titelAnzeige(name)}": ${fotoText(fotos.length)} in Bilder/${name}/${existiert ? ' ergänzt' : ' angelegt'}.${erledigt}`);
console.log(`Weiter mit: ./veroeffentlichen.sh "Album ${name} ${existiert ? 'ergänzt' : 'neu'} (${fotoText(fotos.length)})"`);