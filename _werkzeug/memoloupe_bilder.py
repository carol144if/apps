"""Bilder und Schriften für memoloupe/ aus dem App-Projekt erzeugen.

Aufruf: python3 _werkzeug/memoloupe_bilder.py <Ordner des App-Projekts memoloupe> <Icon 1024 px>
Braucht: pillow, fonttools, brotli. Danach teilen.png mit _werkzeug/memoloupe_rendern.js neu machen.
Die Standpunkte der Dinge kommen aus lib/ui/raum_orte.dart, der Aufbau ist derselbe wie in lib/ui/raumbild.dart.
"""
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

APP, ICON = Path(sys.argv[1]), Path(sys.argv[2])
WEB = Path(__file__).resolve().parent.parent / "memoloupe"
BILDER = WEB / "bilder"
RAUM = APP / "assets/raum"

ORTE = {}
for m in re.finditer(r"RaumOrt\('(\w+)', ([\d.]+), ([\d.]+), ([\d.]+), [^)]*\)([^)]*)\)", (APP / "lib/ui/raum_orte.dart").read_text()):
    ORTE[m[1]] = (float(m[2]), float(m[3]), float(m[4]), "steckt: true" in m[5], "schmal: true" in m[5])


def szene(ort, ding=None):
    bild = Image.open(RAUM / f"ort-{ort}.webp").convert("RGB")
    b, h = bild.size
    x, y, e, steckt, schmal = ORTE[ort]
    e *= b
    if ding:
        art = "" if steckt else ("-nah" if schmal else "-boden")
        kante = round((3.349 if steckt else 4.143) * e)
        d = Image.open(RAUM / f"ding-{ding}{art}.webp").convert("RGBA").resize((kante, kante), Image.LANCZOS)
        bild.paste(d, (round(x * b - kante / 2), round(y * h - kante / 2 - 0.974 * e)), d)
    if steckt:
        v = Image.open(RAUM / f"ort-{ort}-vorne.webp").convert("RGBA")
        bild.paste(v, (0, 0), v)
    return bild


def ausschnitt(ort, ding, name, hoehe=1000, breite=720):
    """Hochformat rund um den Standpunkt; mit und ohne Ding genau gleich."""
    b = szene(ort, ding)
    oben = max(0, min(b.height - hoehe, round(ORTE[ort][1] * b.height) - round(hoehe * 0.76)))
    b = b.crop((0, oben, b.width, oben + hoehe))
    b.resize((breite, round(hoehe * breite / b.width)), Image.LANCZOS).save(BILDER / f"{name}.webp", quality=82, method=6)


BILDER.mkdir(parents=True, exist_ok=True)
# Der Spaziergang auf der Startseite: jeder Ort einmal mit und einmal ohne Ding.
for ort, ding in [("g0", "brot"), ("g1", "milch"), ("g2", "kaese"), ("g3", "eier"), ("g4", "erdbeeren")]:
    ausschnitt(ort, ding, f"weg-{ort}")
    ausschnitt(ort, None, f"weg-{ort}-leer")
# Übungsblatt: ein Weg durch die Wohnung.
for ort, ding in [("w0", "karotten"), ("w1", "tee"), ("w2", "schokolade"), ("w3", "zitronen"), ("w4", "kekse")]:
    ausschnitt(ort, ding, f"wohnung-{ort}")
    ausschnitt(ort, None, f"wohnung-{ort}-leer")

for name in ["memo-gross-tag", "memo-froh-tag", "memo-froh-nacht"]:
    Image.open(APP / f"assets/szenen/{name}.webp").resize((900, 900), Image.LANCZOS).save(BILDER / f"{name}.webp", quality=88, method=6)
Image.open(APP / "assets/szenen/gartenfeld-tag.webp").save(BILDER / "gartenfeld.webp", quality=86, method=6)
for k in "einkauf namen telefon termine wo vergessen arzt lesen pin vortrag unterwegs einmaleins palast".split():
    Image.open(APP / f"assets/szenen/kap-{k}.webp").save(BILDER / f"kap-{k}.webp", quality=90, method=6)
for quelle, ziel in [("1-heute", "app-heute"), ("9-meine-namen", "app-namen"), ("7-garten", "app-garten"), ("4-erledigt", "app-erledigt")]:
    Image.open(APP / f"test/vorschau/bilder/{quelle}.png").convert("RGB").save(BILDER / f"{ziel}.webp", quality=88, method=6)

icon = Image.open(ICON).convert("RGB")
icon.resize((192, 192), Image.LANCZOS).save(WEB / "symbol.png")
icon.resize((180, 180), Image.LANCZOS).save(BILDER / "apple-touch-icon.png")

(WEB / "schrift").mkdir(exist_ok=True)
for f in ["Atkinson-400", "Atkinson-700", "Gabarito-700", "Gabarito-800"]:
    subprocess.run([sys.executable, "-m", "fontTools.subset", str(APP / f"assets/fonts/{f}.ttf"), "--unicodes=U+0020-007E,U+00A0-017F,U+2010-2026,U+20AC,U+2212,U+00D7",
                    "--layout-features=*", "--flavor=woff2", f"--output-file={WEB}/schrift/{f.lower()}.woff2"], check=True)
for f in ["OFL-Atkinson.txt", "OFL-Gabarito.txt"]:
    (WEB / "schrift" / f).write_bytes((APP / "assets/fonts" / f).read_bytes())
