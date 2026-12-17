"""Setzt eine echte Handy-Statusleiste (9:41, Netz, WLAN, Akku) über einen App-Screenshot
und einen Home-Balken darunter. So verschwindet nichts unter der Kamera-Insel des Handyrahmens.

Aufruf: python3 _werkzeug/statusleiste.py QUELLE ZIEL [QUELLE ZIEL ...]
Die Farbe der Leiste wird aus der obersten Bildzeile genommen, Schrift dunkel oder hell je nach Hintergrund.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SCHRIFT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
OBEN = 0.135   # Höhe der Statusleiste im Verhältnis zur Bildbreite (Platz für die Kamera-Insel)
UNTEN = 0.05   # Streifen für den Home-Balken


def mittelfarbe(bild, y):
    zeile = [bild.getpixel((x, y)) for x in range(0, bild.width, max(1, bild.width // 60))]
    zeile.sort(key=sum)
    return zeile[len(zeile) // 2][:3]


def leiste(quelle, ziel):
    bild = Image.open(quelle).convert("RGB")
    b, h = bild.size
    oben, unten = round(b * OBEN), round(b * UNTEN)
    farbe_oben, farbe_unten = mittelfarbe(bild, 1), mittelfarbe(bild, h - 2)
    neu = Image.new("RGB", (b, oben + h + unten), farbe_oben)
    neu.paste(Image.new("RGB", (b, unten), farbe_unten), (0, oben + h))
    neu.paste(bild, (0, oben))
    d = ImageDraw.Draw(neu)
    hell = sum(farbe_oben) > 380
    tinte = (22, 24, 30) if hell else (245, 245, 245)
    e = b / 600  # Maßstab
    schrift = ImageFont.truetype(SCHRIFT, round(25 * e))
    mitte = oben * 0.5
    d.text((round(48 * e), mitte), "9:41", font=schrift, fill=tinte, anchor="lm")
    # Netz
    x = b - round(150 * e)
    for i, hh in enumerate((7, 10, 13, 16)):
        d.rounded_rectangle((x + i * 8 * e, mitte + 8 * e - hh * e, x + i * 8 * e + 5 * e, mitte + 8 * e), round(e), fill=tinte)
    # WLAN
    cx, cy = b - round(97 * e), mitte + 9 * e
    for r in (19, 13, 7):
        r *= e
        d.pieslice((cx - r, cy - r, cx + r, cy + r), 225, 315, fill=tinte)
        if r > 7 * e:
            d.pieslice((cx - r + 3.5 * e, cy - r + 3.5 * e, cx + r - 3.5 * e, cy + r - 3.5 * e), 225, 315, fill=farbe_oben)
    # Akku
    bx = b - round(75 * e)
    d.rounded_rectangle((bx, mitte - 8 * e, bx + 34 * e, mitte + 8 * e), round(4 * e), outline=tinte, width=max(1, round(2 * e)))
    d.rounded_rectangle((bx + 3.5 * e, mitte - 4.5 * e, bx + 27 * e, mitte + 4.5 * e), round(2 * e), fill=tinte)
    d.rectangle((bx + 36 * e, mitte - 3.5 * e, bx + 38.5 * e, mitte + 3.5 * e), fill=tinte)
    # Home-Balken
    hell_u = sum(farbe_unten) > 380
    balken = (22, 24, 30) if hell_u else (245, 245, 245)
    y = neu.height - unten / 2
    d.rounded_rectangle((b / 2 - 72 * e, y - 3 * e, b / 2 + 72 * e, y + 3 * e), round(3 * e), fill=balken)
    Path(ziel).parent.mkdir(parents=True, exist_ok=True)
    neu.save(ziel, quality=88)
    return neu.size


if __name__ == "__main__":
    a = sys.argv[1:]
    for q, z in zip(a[::2], a[1::2]):
        print(z, leiste(q, z))
