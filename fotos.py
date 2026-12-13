#!/usr/bin/env python3
"""fotos.py – Inhaltsaufträge für das Familienalbum (aus dem Cockpit, E-045: gehen direkt live).

    python3 fotos.py liste [<album>]                           Alben bzw. Fotos eines Albums mit ihren Kennungen
    python3 fotos.py entfernen <album> <foto>… [--probe]       Fotos aus dem Album nehmen
    python3 fotos.py drehen <album> rechts|links|180 <foto>… [--probe]
    python3 fotos.py umbenennen <album> "<Jahr> <Titel>" [--probe]
    python3 fotos.py album-entfernen <album> [--probe]
    python3 fotos.py titelbild <album> <foto> [--probe]           Foto für die Übersicht festlegen

<album> und <foto> sind die Kennungen der Seite (z. B. 2025-anja, dsc02216 – wie in der Adresse
heger.earth/photos/#/2025-anja/dsc02216). Neue Alben und neue Fotos: node album-neu.mjs (siehe .hermes.md).

Nichts wird endgültig gelöscht: Entferntes wandert nach Bilder/_entfernt/<Album>/ (erscheint nicht auf der Seite,
wiederherstellbar durch Zurückschieben). Drehen ändert das Original nicht (Bilder/<Album>/_drehen.json).
Danach: ./veroeffentlichen.sh "…" – erzeugt die Webfassungen neu und stellt reinen Inhalt direkt live.
Letzte Zeile immer „ERGEBNIS: …“.
"""
import importlib.util
import json
import os
import re
import shutil
import sys
from datetime import datetime

BASIS = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("aufbereiten", os.path.join(BASIS, "bilder-aufbereiten.py"))
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)

ENTFERNT = os.path.join(A.QUELLE, "_entfernt")
GRAD = {"rechts": 90, "links": 270, "180": 180}


class Fehler(Exception):
    pass


def alben():
    """{kennung: ordner} aller Alben unter Bilder/."""
    return {A.kennung(o): o for o in sorted(os.listdir(A.QUELLE)) if A.ist_album(o)}


def album(kennung):
    a = alben()
    if kennung not in a:
        raise Fehler(f"Album „{kennung}“ gibt es nicht (vorhanden: {', '.join(a)})")
    return a[kennung]


def fotos(ordner, kennungen):
    zuordnung = dict(A.album_fotos(ordner))
    fehlt = [k for k in kennungen if k not in zuordnung]
    if fehlt:
        raise Fehler(f"Im Album „{ordner}“ nicht gefunden: {', '.join(fehlt)}")
    if len(set(kennungen)) != len(kennungen):
        raise Fehler("Ein Foto ist doppelt angegeben")
    return [(k, zuordnung[k]) for k in kennungen]


def freier_pfad(pfad):
    """Ziel in _entfernt/, ohne etwas zu überschreiben."""
    if not os.path.exists(pfad):
        return pfad
    stamm, endung = os.path.splitext(pfad)
    return f"{stamm} (entfernt {datetime.now():%Y-%m-%d %H%M%S}){endung}"


def verschieben(quelle, ziel, probe):
    ziel = freier_pfad(ziel)
    if not probe:
        os.makedirs(os.path.dirname(ziel), exist_ok=True)
        shutil.move(quelle, ziel)
    return ziel


def drehen_lesen(ordner):
    p = os.path.join(A.QUELLE, ordner, A.DREHEN)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def drehen_schreiben(ordner, daten):
    p = os.path.join(A.QUELLE, ordner, A.DREHEN)
    daten = {k: v for k, v in sorted(daten.items()) if v % 360}
    if daten:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(daten, f, ensure_ascii=False, indent=1)
            f.write("\n")
    elif os.path.exists(p):
        os.remove(p)


def titelbild_lesen(ordner):
    return A.titelbild(os.path.join(A.QUELLE, ordner))


def titelbild_schreiben(ordner, rel):
    p = os.path.join(A.QUELLE, ordner, A.TITELBILD)
    if rel:
        with open(p, "w", encoding="utf-8") as f:
            f.write(rel + "\n")
    elif os.path.exists(p):
        os.remove(p)


def name_pruefen(name):
    name = " ".join(name.split())
    m = re.match(r"^(\d{4})(?: (.+))?$", name)
    if name != "sonst" and not (m and 1900 <= int(m.group(1)) <= 2100):
        raise Fehler(f"Albumname „{name}“ passt nicht: „<Jahr> <Titel>“ (z. B. „2026 Weihnacht“, „2026 11“) oder „sonst“")
    if "/" in name or name.startswith((".", "_")):
        raise Fehler(f"Albumname „{name}“ enthält unerlaubte Zeichen")
    return name


def beschreibung(ordner):
    titel, jahr = A.titel(ordner)
    return f"{titel} {jahr}" if jahr and titel != str(jahr) else titel


# ---------------------------------------------------------------- Befehle

def cmd_liste(args, probe):
    if not args:
        for k, o in alben().items():
            print(f"{k:28} {len(A.album_fotos(o)):4} Fotos  „{o}“")
        return f"{len(alben())} Alben"
    ordner = album(args[0])
    gedreht = drehen_lesen(ordner)
    basis = os.path.join(A.QUELLE, ordner)
    for k, q in A.album_fotos(ordner):
        rel = os.path.relpath(q, basis)
        print(f"{k:32} {rel}" + (f"  (gedreht {gedreht[rel]}°)" if rel in gedreht else ""))
    return f"Album „{ordner}“"


def cmd_entfernen(args, probe):
    if len(args) < 2:
        raise Fehler("Aufruf: entfernen <album> <foto>…")
    ordner = album(args[0])
    liste = fotos(ordner, args[1:])
    if len(liste) == len(A.album_fotos(ordner)):
        raise Fehler("Das wären alle Fotos des Albums – dafür „album-entfernen“ verwenden")
    basis = os.path.join(A.QUELLE, ordner)
    gedreht = drehen_lesen(ordner)
    for k, q in liste:
        rel = os.path.relpath(q, basis)
        ziel = verschieben(q, os.path.join(ENTFERNT, ordner, rel), probe)
        gedreht.pop(rel, None)
        print(f"  {k}: {rel} → {os.path.relpath(ziel, BASIS)}")
    entfernt_titel = titelbild_lesen(ordner) in {os.path.relpath(q, basis) for _, q in liste}
    if entfernt_titel:
        print("  Das Titelbild wird entfernt – die Übersicht zeigt dann wieder das erste Foto.")
    if not probe:
        drehen_schreiben(ordner, gedreht)
        if entfernt_titel:
            titelbild_schreiben(ordner, None)
    return f"{len(liste)} Foto(s) aus „{beschreibung(ordner)}“ {'würden ' if probe else ''}entfernt (nach Bilder/_entfernt/)"


def cmd_drehen(args, probe):
    if len(args) < 3 or args[1] not in GRAD:
        raise Fehler("Aufruf: drehen <album> rechts|links|180 <foto>…")
    ordner, grad = album(args[0]), GRAD[args[1]]
    liste = fotos(ordner, args[2:])
    basis = os.path.join(A.QUELLE, ordner)
    gedreht = drehen_lesen(ordner)
    for k, q in liste:
        rel = os.path.relpath(q, basis)
        gedreht[rel] = (gedreht.get(rel, 0) + grad) % 360
        print(f"  {k}: jetzt {gedreht[rel]}° gegenüber dem Original")
    if not probe:
        drehen_schreiben(ordner, gedreht)
    return f"{len(liste)} Foto(s) in „{beschreibung(ordner)}“ {'würden ' if probe else ''}gedreht ({args[1]})"


def cmd_umbenennen(args, probe):
    if len(args) != 2:
        raise Fehler('Aufruf: umbenennen <album> "<Jahr> <Titel>"')
    ordner, neu = album(args[0]), name_pruefen(args[1])
    if neu == ordner:
        raise Fehler("Name ist unverändert")
    andere = {k: o for k, o in alben().items() if o != ordner}
    if A.kennung(neu) in andere or os.path.exists(os.path.join(A.QUELLE, neu)):
        raise Fehler(f"Ein Album „{neu}“ gibt es schon")
    if not probe:
        os.rename(os.path.join(A.QUELLE, ordner), os.path.join(A.QUELLE, neu))
    print(f"  Bilder/{ordner} → Bilder/{neu} (neue Adresse #/{A.kennung(neu)})")
    return f"Album „{beschreibung(ordner)}“ {'würde ' if probe else ''}umbenannt in „{beschreibung(neu)}“"


def cmd_album_entfernen(args, probe):
    if len(args) != 1:
        raise Fehler("Aufruf: album-entfernen <album>")
    ordner = album(args[0])
    if len(alben()) == 1:
        raise Fehler("Das ist das letzte Album")
    n = len(A.album_fotos(ordner))
    ziel = verschieben(os.path.join(A.QUELLE, ordner), os.path.join(ENTFERNT, ordner), probe)
    print(f"  Bilder/{ordner} → {os.path.relpath(ziel, BASIS)}")
    return f"Album „{beschreibung(ordner)}“ ({n} Fotos) {'würde ' if probe else ''}entfernt (nach Bilder/_entfernt/)"


def cmd_titelbild(args, probe):
    if len(args) != 2:
        raise Fehler("Aufruf: titelbild <album> <foto>")
    ordner = album(args[0])
    (k, q), = fotos(ordner, [args[1]])
    rel = os.path.relpath(q, os.path.join(A.QUELLE, ordner))
    erstes = A.album_fotos(ordner)
    erstes = sorted(erstes, key=lambda f: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", f[0])])[0][0]
    if not probe:
        titelbild_schreiben(ordner, None if k == erstes else rel)   # erstes Foto = Standard, keine Datei nötig
    print(f"  Titelbild: {k} ({rel})")
    return f"Titelbild von „{beschreibung(ordner)}“ {'würde ' if probe else ''}auf {k} gesetzt"


BEFEHLE = {"liste": cmd_liste, "entfernen": cmd_entfernen, "drehen": cmd_drehen,
           "umbenennen": cmd_umbenennen, "album-entfernen": cmd_album_entfernen,
           "titelbild": cmd_titelbild}


def main(argv):
    probe = "--probe" in argv
    args = [a for a in argv if a != "--probe"]
    if not args or args[0] not in BEFEHLE:
        print(__doc__)
        print("ERGEBNIS: FEHLER – unbekannter Befehl")
        return 2
    try:
        ergebnis = BEFEHLE[args[0]](args[1:], probe)
    except Fehler as e:
        print(f"ERGEBNIS: FEHLER – {e}. Nichts geändert.")
        return 1
    if args[0] != "liste":
        ergebnis += ". PROBE – nichts geändert." if probe else ". Jetzt ./veroeffentlichen.sh \"…\" ausführen."
    print(f"ERGEBNIS: {ergebnis}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
