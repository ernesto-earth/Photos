#!/usr/bin/env python3
"""Tests für fotos.py und die Drehung in bilder-aufbereiten.py – in einer Wegwerf-Kopie: python3 test_fotos.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

HIER = os.path.dirname(os.path.abspath(__file__))


class FotosTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="fotos-test-")
        for f in ("fotos.py", "bilder-aufbereiten.py"):
            shutil.copy(os.path.join(HIER, f), self.d)
        self.bild("2025 Anja/IMG 1.jpg", (40, 20))
        self.bild("2025 Anja/IMG_2.JPG", (40, 20))
        self.bild("2025 Anja/sub/img-1.jpg", (40, 20))   # gleiche Kennung → img-1-2
        self.bild("2026 11/a.jpg", (10, 10))
        self.lauf("bilder-aufbereiten.py")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def bild(self, rel, groesse):
        p = os.path.join(self.d, "Bilder", rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        Image.new("RGB", groesse, (200, 10, 10)).save(p)

    def lauf(self, skript, *args):
        r = subprocess.run([sys.executable, os.path.join(self.d, skript), *args], capture_output=True, text=True)
        return r.returncode, r.stdout

    def index(self):
        with open(os.path.join(self.d, "seite", "alben.json"), encoding="utf-8") as f:
            return {a["id"]: a for a in json.load(f)["alben"]}

    def test_liste_und_kennungen(self):
        rc, out = self.lauf("fotos.py", "liste", "2025-anja")
        self.assertEqual(rc, 0, out)
        self.assertIn("img-1-2", out)
        self.assertEqual([f["datei"] for f in self.index()["2025-anja"]["fotos"]], ["img-1", "img-1-2", "img-2"])

    def test_entfernen_verschiebt_nach_entfernt(self):
        rc, out = self.lauf("fotos.py", "entfernen", "2025-anja", "img-2", "--probe")
        self.assertEqual(rc, 0, out); self.assertIn("PROBE", out)
        self.assertTrue(os.path.exists(os.path.join(self.d, "Bilder/2025 Anja/IMG_2.JPG")))
        rc, out = self.lauf("fotos.py", "entfernen", "2025-anja", "img-2")
        self.assertEqual(rc, 0, out)
        self.assertTrue(os.path.exists(os.path.join(self.d, "Bilder/_entfernt/2025 Anja/IMG_2.JPG")))
        self.lauf("bilder-aufbereiten.py")
        idx = self.index()
        self.assertNotIn("_entfernt", [a["ordner"] for a in idx.values()])
        self.assertEqual([f["datei"] for f in idx["2025-anja"]["fotos"]], ["img-1", "img-1-2"])
        self.assertFalse(os.path.exists(os.path.join(self.d, "seite/alben/2025-anja/gross/img-2.jpg")))

    def test_entfernen_fehler(self):
        rc, out = self.lauf("fotos.py", "entfernen", "2025-anja", "gibtsnicht")
        self.assertEqual(rc, 1); self.assertIn("nicht gefunden", out)
        rc, out = self.lauf("fotos.py", "entfernen", "2026-11", "a")
        self.assertEqual(rc, 1); self.assertIn("album-entfernen", out)

    def test_drehen_ohne_original_zu_aendern(self):
        original = open(os.path.join(self.d, "Bilder/2025 Anja/IMG 1.jpg"), "rb").read()
        rc, out = self.lauf("fotos.py", "drehen", "2025-anja", "rechts", "img-1")
        self.assertEqual(rc, 0, out)
        self.lauf("bilder-aufbereiten.py")
        f = next(x for x in self.index()["2025-anja"]["fotos"] if x["datei"] == "img-1")
        self.assertEqual((f["b"], f["h"], f["grad"]), (20, 40, 90))
        with Image.open(os.path.join(self.d, "seite/alben/2025-anja/gross/img-1.jpg")) as b:
            self.assertEqual(b.size, (20, 40))
        self.assertEqual(open(os.path.join(self.d, "Bilder/2025 Anja/IMG 1.jpg"), "rb").read(), original)
        self.lauf("fotos.py", "drehen", "2025-anja", "links", "img-1")   # zurück → Eintrag weg
        self.assertFalse(os.path.exists(os.path.join(self.d, "Bilder/2025 Anja/_drehen.json")))
        self.lauf("bilder-aufbereiten.py")
        f = next(x for x in self.index()["2025-anja"]["fotos"] if x["datei"] == "img-1")
        self.assertEqual((f["b"], f["h"], "grad" in f), (40, 20, False))

    def test_umbenennen(self):
        rc, out = self.lauf("fotos.py", "umbenennen", "2025-anja", "Anja")
        self.assertEqual(rc, 1); self.assertIn("passt nicht", out)
        rc, out = self.lauf("fotos.py", "umbenennen", "2025-anja", "2026 11")
        self.assertEqual(rc, 1); self.assertIn("gibt es schon", out)
        rc, out = self.lauf("fotos.py", "umbenennen", "2025-anja", "2024 Anja & Co")
        self.assertEqual(rc, 0, out)
        self.lauf("bilder-aufbereiten.py")
        idx = self.index()
        self.assertIn("2024-anja-co", idx); self.assertNotIn("2025-anja", idx)
        self.assertEqual(idx["2024-anja-co"]["titel"], "Anja & Co")

    def test_titelbild(self):
        rc, out = self.lauf("fotos.py", "titelbild", "2025-anja", "img-2")
        self.assertEqual(rc, 0, out)
        self.assertEqual(open(os.path.join(self.d, "Bilder/2025 Anja/_titelbild.txt")).read().strip(), "IMG_2.JPG")
        self.lauf("bilder-aufbereiten.py")
        self.assertEqual(self.index()["2025-anja"]["titelbild"], "img-2")
        self.assertNotIn("titelbild", self.index()["2026-11"])
        # Umbenennen nimmt das Titelbild mit
        self.lauf("fotos.py", "umbenennen", "2025-anja", "2024 Anja")
        self.lauf("bilder-aufbereiten.py")
        self.assertEqual(self.index()["2024-anja"]["titelbild"], "img-2")
        # Titelbild entfernen → zurück zum ersten Foto
        rc, out = self.lauf("fotos.py", "entfernen", "2024-anja", "img-2")
        self.assertIn("Titelbild wird entfernt", out)
        self.lauf("bilder-aufbereiten.py")
        self.assertNotIn("titelbild", self.index()["2024-anja"])
        # erstes Foto wählen = Standard, keine Datei
        self.lauf("fotos.py", "titelbild", "2024-anja", "img-1-2")
        self.lauf("fotos.py", "titelbild", "2024-anja", "img-1")
        self.assertFalse(os.path.exists(os.path.join(self.d, "Bilder/2024 Anja/_titelbild.txt")))
        rc, out = self.lauf("fotos.py", "titelbild", "2024-anja", "gibtsnicht")
        self.assertEqual(rc, 1)

    def test_album_entfernen(self):
        rc, out = self.lauf("fotos.py", "album-entfernen", "2026-11")
        self.assertEqual(rc, 0, out)
        self.assertTrue(os.path.isdir(os.path.join(self.d, "Bilder/_entfernt/2026 11")))
        self.lauf("bilder-aufbereiten.py")
        self.assertEqual(list(self.index()), ["2025-anja"])
        rc, out = self.lauf("fotos.py", "album-entfernen", "2025-anja")
        self.assertEqual(rc, 1); self.assertIn("letzte Album", out)


if __name__ == "__main__":
    unittest.main(verbosity=1)
