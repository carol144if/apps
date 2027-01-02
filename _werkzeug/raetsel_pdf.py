#!/usr/bin/env python3
"""Gratis-Rätsel zum Ausdrucken (A4, große Schrift) für Wortlupe und Zahlenlupe.

Aufruf im Hauptordner: python3 _werkzeug/raetsel_pdf.py   (braucht reportlab und pdftoppm + cwebp/Pillow)
Schreibt die PDFs und Vorschaubilder in die Seitenordner. Die Startwerte sind fest: gleiche Rätsel bei jedem Lauf.
Geprüft wird automatisch: jedes Wort steht genau einmal im Gitter, jedes Sudoku hat genau eine Lösung.
"""
import io
import random
import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

WURZEL = Path(__file__).resolve().parent.parent
SCHRIFT = Path(__file__).resolve().parent / "raetsel-pdf-schrift"
pdfmetrics.registerFont(TTFont("H", SCHRIFT / "HankenGrotesk-500.ttf"))
pdfmetrics.registerFont(TTFont("HB", SCHRIFT / "HankenGrotesk-700.ttf"))
B, H = A4
RAND = 48

RECHTS, RUNTER, SCHRAEG = (0, 1), (1, 0), (1, 1)
STUFEN = {"Leicht": [RECHTS, RUNTER], "Mittel": [RECHTS, RUNTER, SCHRAEG],
          "Knifflig": [(z, s) for z in (-1, 0, 1) for s in (-1, 0, 1) if (z, s) != (0, 0)]}
FUELL = "EEEEEEENNNNIIIISSSRRRAAATTTDDHHUULLCGGMMOOBWFKZPV"
# Wörter, die zufällig nicht im Gitter stehen sollen
UNERWUENSCHT = ["SEX", "NAZI", "TOD", "TOT", "HURE", "ARSCH", "MIST", "KOT", "PENIS", "DUMM", "IDIOT", "FICK", "KRIEG",
                "HASS", "MORD", "SAU", "POPO", "PISS", "HITLER", "SS", "SA", "KZ", "NS", "AIDS", "KREBS", "TUMOR"]


def schreibweise(w):
    return w.replace("ß", "SS").upper().replace(" ", "").replace("-", "")


def vorkommen(gitter, wort):
    n, orte = len(gitter), []
    for z in range(n):
        for s in range(n):
            for dz, ds in STUFEN["Knifflig"]:
                ez, es = z + dz * (len(wort) - 1), s + ds * (len(wort) - 1)
                if 0 <= ez < n and 0 <= es < n and all(gitter[z + dz * i][s + ds * i] == c for i, c in enumerate(wort)):
                    orte.append((z, s, ez, es))
    return orte


def suchsel(woerter, stufe, n, startwert):
    """Gitter n×n. Jedes Wort genau einmal, keine unerwünschten Zufallswörter."""
    z = random.Random(startwert)
    worte = sorted((schreibweise(w) for w in woerter), key=len, reverse=True)
    for _ in range(4000):
        g = [[""] * n for _ in range(n)]
        for w in worte:
            plaetze = []
            for dz, ds in STUFEN[stufe]:
                for r in range(n):
                    for c in range(n):
                        ez, es = r + dz * (len(w) - 1), c + ds * (len(w) - 1)
                        if 0 <= ez < n and 0 <= es < n and all(g[r + dz * i][c + ds * i] in ("", b) for i, b in enumerate(w)):
                            plaetze.append((dz, ds, r, c))
            if not plaetze:
                break
            richtung = z.choice(sorted({(p[0], p[1]) for p in plaetze}))
            dz, ds, r, c = z.choice([p for p in plaetze if (p[0], p[1]) == richtung])
            for i, b in enumerate(w):
                g[r + dz * i][c + ds * i] = b
        else:
            fest = [zeile[:] for zeile in g]
            for _ in range(60):
                g = [[b or z.choice(FUELL) for b in zeile] for zeile in fest]
                if all(len(vorkommen(g, w)) == 1 for w in worte) and not any(
                        vorkommen(g, u) for u in UNERWUENSCHT if len(u) > 2 and not any(u in w or u in w[::-1] for w in worte)):
                    return g, {w: vorkommen(g, w)[0] for w in worte}
    raise SystemExit(f"Kein Gitter für {woerter}")


def loesungen(f, grenze=2):
    """Zählt Lösungen (höchstens grenze) und gibt die erste zurück."""
    f, erste, zahl = f[:], [None], [0]

    def frei(i):
        r, c = divmod(i, 9)
        b = (r // 3 * 3) * 9 + c // 3 * 3
        weg = {f[r * 9 + k] for k in range(9)} | {f[k * 9 + c] for k in range(9)} | {f[b + k // 3 * 9 + k % 3] for k in range(9)}
        return [d for d in range(1, 10) if d not in weg]

    def los():
        best = None
        for i in range(81):
            if not f[i]:
                m = frei(i)
                if best is None or len(m) < len(best[1]):
                    best = (i, m)
                    if len(m) < 2:
                        break
        if best is None:
            zahl[0] += 1
            erste[0] = erste[0] or f[:]
            return
        for d in best[1]:
            f[best[0]] = d
            los()
            f[best[0]] = 0
            if zahl[0] >= grenze:
                return
    los()
    return zahl[0], erste[0]


def nur_einzelne(f):
    """Lösbar nur mit „nur eine Zahl passt“ und „nur ein Platz bleibt“ (Technik der Ratgeberseite)?"""
    f = f[:]
    einheiten = ([[r * 9 + k for k in range(9)] for r in range(9)] + [[k * 9 + c for k in range(9)] for c in range(9)]
                 + [[(b // 3 * 3 + k // 3) * 9 + b % 3 * 3 + k % 3 for k in range(9)] for b in range(9)])
    while 0 in f:
        kand = {i: {d for d in range(1, 10) if not any(i in e and any(f[j] == d for j in e) for e in einheiten)}
                for i in range(81) if not f[i]}
        zug = next(((i, min(k)) for i, k in kand.items() if len(k) == 1), None)
        if not zug:
            zug = next(((p[0], d) for e in einheiten for d in range(1, 10)
                        if len(p := [i for i in e if i in kand and d in kand[i]]) == 1), None)
        if not zug:
            return False
        f[zug[0]] = zug[1]
    return True


def sudoku(vorgaben, startwert):
    z = random.Random(startwert)
    while True:
        zeilen = [b * 3 + r for b in z.sample(range(3), 3) for r in z.sample(range(3), 3)]
        spalten = [b * 3 + r for b in z.sample(range(3), 3) for r in z.sample(range(3), 3)]
        ziffern = z.sample(range(1, 10), 9)
        voll = [ziffern[(3 * (r % 3) + r // 3 + c) % 9] for r in zeilen for c in spalten]
        f = voll[:]
        for i in z.sample(range(81), 81):
            if sum(map(bool, f)) <= vorgaben:
                break
            j = 80 - i  # punktsymmetrisch, sieht ruhiger aus
            alt = f[i], f[j]
            f[i] = f[j] = 0
            if not nur_einzelne(f):
                f[i], f[j] = alt
        if sum(map(bool, f)) <= vorgaben + 1:
            zahl, erste = loesungen(f)
            assert zahl == 1 and erste == voll
            return f, voll


class Blatt:
    def __init__(self, ziel, titel, app, farbe, satz):
        self.ziel, self.app, self.farbe, self.satz = ziel, app, HexColor(farbe), satz
        ziel.parent.mkdir(parents=True, exist_ok=True)
        self.c = canvas.Canvas(str(ziel), pagesize=A4, invariant=1)
        self.c.setTitle(titel)
        self.c.setAuthor("Lupen-Apps, Caroline Tomanik")
        self.c.setSubject(satz)
        self.seite = 0

    def kopf(self, titel, unter):
        c = self.c
        c.setFillColor(self.farbe)
        c.setFont("HB", 30)
        c.drawString(RAND, H - 66, titel)
        c.setFont("H", 15)
        c.drawString(RAND, H - 90, unter)

    def fuss(self):
        c, url = self.c, f"https://lupenapps.com/{self.app.lower()}/"
        self.seite += 1
        c.setFillColor(self.farbe)
        c.setFont("HB", 14)
        c.drawString(RAND, 62, self.satz)
        c.setFont("H", 13)
        c.drawString(RAND, 43, f"Kostenlose App {self.app}: {url[8:-1]}")
        qr = QrCodeWidget(url)
        x0, y0, x1, y1 = qr.getBounds()
        g = 58
        d = Drawing(g, g, transform=[g / (x1 - x0), 0, 0, g / (y1 - y0), 0, 0])
        d.add(qr)
        renderPDF.draw(d, c, B - RAND - g, 30)
        c.linkURL(url, (RAND, 36, B - RAND, 88))
        c.showPage()


def zeichne_suchsel(c, farbe, g, x, oben, breite, wege=(), schrift=None):
    n, f = len(g), breite / len(g)
    if wege:
        c.setStrokeColor(HexColor("#F3CC5C"))
        c.setLineWidth(f * .62)
        c.setLineCap(1)
        for z, s, ez, es in wege:
            c.line(x + (s + .5) * f, oben - (z + .5) * f, x + (es + .5) * f, oben - (ez + .5) * f)
        c.setLineCap(0)
    c.setStrokeColor(farbe)
    c.setLineWidth(1.5)
    c.roundRect(x, oben - breite, breite, breite, 10 if breite > 300 else 5)
    gr = schrift or f * .66
    c.setFont("HB", gr)
    c.setFillColor(farbe)
    for z in range(n):
        for s in range(n):
            c.drawCentredString(x + (s + .5) * f, oben - (z + .5) * f - gr * .35, g[z][s])


def suchsel_heft(ziel, titel, raetsel):
    b = Blatt(ziel, titel, "Wortlupe", "#1F3A33", "Jeden Tag ein neues Rätsel in großer Schrift")
    fertig = []
    for thema, stufe, n, woerter, start in raetsel:
        g, wege = suchsel(woerter, stufe, n, start)
        fertig.append((thema, g, wege))
        c = b.c
        b.kopf(thema, {"Leicht": "Leicht: Die Wörter stehen waagrecht oder senkrecht.",
                       "Mittel": "Mittel: Die Wörter stehen waagrecht, senkrecht oder schräg.",
                       "Knifflig": "Knifflig: Die Wörter stehen in alle Richtungen, auch rückwärts."}[stufe])
        breite = B - 2 * RAND
        zeichne_suchsel(c, b.farbe, g, RAND, H - 112, breite)
        y = H - 112 - breite - 36
        c.setFont("HB", 21)
        c.setFillColor(b.farbe)
        for i, w in enumerate(woerter):
            x, zy = RAND + (i % 3) * breite / 3, y - (i // 3) * 32
            c.setStrokeColor(b.farbe)
            c.setLineWidth(1.3)
            c.roundRect(x, zy - 2, 17, 17, 4)
            c.drawString(x + 26, zy, w)
        b.fuss()
    b.kopf("Lösungen", "Die gefundenen Wörter sind gelb markiert.")
    gr = (B - 2 * RAND - 30) / 2 if len(fertig) > 2 else 300
    gr = min(gr, 178 if len(fertig) > 4 else 236)
    for i, (thema, g, wege) in enumerate(fertig):
        x, o = RAND + (i % 2) * (B / 2 - RAND + 10), H - 140 - (i // 2) * (gr + 30)
        b.c.setFont("HB", 15)
        b.c.setFillColor(b.farbe)
        b.c.drawString(x, o + 8, thema)
        zeichne_suchsel(b.c, b.farbe, g, x, o, gr, wege.values())
    b.fuss()
    b.c.save()


def zeichne_sudoku(c, farbe, f, voll, x, oben, breite, loesung=False):
    z = breite / 9
    c.setStrokeColor(farbe)
    for k in range(10):
        c.setLineWidth((3 if breite > 300 else 1.6) if k % 3 == 0 else (1 if breite > 300 else .5))
        c.line(x + k * z, oben, x + k * z, oben - breite)
        c.line(x, oben - k * z, x + breite, oben - k * z)
    c.setFillColor(farbe)
    for i in range(81):
        d = f[i] or (voll[i] if loesung else 0)
        if d:
            r, s = divmod(i, 9)
            c.setFont("HB" if f[i] else "H", z * .68)
            c.drawCentredString(x + (s + .5) * z, oben - (r + .5) * z - z * .24, str(d))


def sudoku_heft(ziel, titel, raetsel):
    b = Blatt(ziel, titel, "Zahlenlupe", "#1B3A66", "Jeden Tag ein neues Sudoku mit großen Zahlen")
    fertig = []
    for nr, (stufe, vorgaben, start) in enumerate(raetsel, 1):
        f, voll = sudoku(vorgaben, start)
        fertig.append((nr, f, voll))
        b.kopf(f"Sudoku {nr}: {stufe}", f"{sum(map(bool, f))} Zahlen sind schon da. Genau eine Lösung, ohne Raten.")
        breite = B - 2 * RAND
        zeichne_sudoku(b.c, b.farbe, f, voll, RAND, H - 130, breite)
        b.c.setFont("H", 15)
        b.c.setFillColor(b.farbe)
        b.c.drawString(RAND, H - 130 - breite - 34, "Platz für Notizen:")
        b.fuss()
    b.kopf("Lösungen", "Die vorgegebenen Zahlen sind fett gedruckt.")
    for i, (nr, f, voll) in enumerate(fertig):
        x, o = RAND + (i % 2) * (B / 2 - RAND + 10), H - 140 - (i // 2) * 208
        b.c.setFont("HB", 15)
        b.c.setFillColor(b.farbe)
        b.c.drawString(x, o + 8, f"Sudoku {nr}")
        zeichne_sudoku(b.c, b.farbe, f, voll, x, o, 178, True)
    b.fuss()
    b.c.save()


def vorschau(pdf, seiten):
    """Vorschaubilder <name>-<seite>.webp neben das PDF (620 px breit)."""
    for s in seiten:
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(s), "-l", str(s), "-singlefile", pdf, f"{t}/b"], check=True)
            bild = Image.open(f"{t}/b.png").convert("RGB")
            bild.resize((620, 877), Image.LANCZOS).save(pdf.with_name(f"{pdf.stem}-{s}.webp"), quality=82)


# Themen und Wörter aus der App (wortlupe/lib/raetsel/themen*.dart)
SUCHSEL = [
    ("Im Garten", "Leicht", 10, ["Rose", "Tulpe", "Spaten", "Hecke", "Gurke", "Salat", "Zwiebel", "Knospe", "Zaun"], 11),
    ("Kaffeehaus", "Leicht", 10, ["Melange", "Torte", "Zucker", "Tasse", "Löffel", "Zeitung", "Kellner", "Kipferl", "Mokka"], 12),
    ("In der Küche", "Mittel", 10, ["Pfanne", "Kelle", "Gabel", "Messer", "Deckel", "Kochbuch", "Rezept", "Krug", "Toaster"], 13),
    ("Vögel", "Mittel", 10, ["Amsel", "Meise", "Specht", "Storch", "Schwalbe", "Kuckuck", "Adler", "Eule", "Drossel"], 14),
    ("Am Herd", "Knifflig", 11, ["Auflauf", "Backform", "Bräter", "Trichter", "Reibe", "Spachtel", "Vorrat", "Rühren", "Kochen"], 15),
    ("Gartenjahr", "Knifflig", 11, ["Frühbeet", "Kompost", "Schaufel", "Kürbis", "Kresse", "Rasen", "Spalier", "Harke", "Saatgut"], 16),
]
WINTER = [
    ("Winterzeit", "Leicht", 10, ["Schnee", "Mütze", "Schal", "Punsch", "Flocke", "Kamin", "Hütte", "Ofen", "Decke"], 21),
    ("Wintersport", "Mittel", 10, ["Rodel", "Piste", "Gondel", "Langlauf", "Slalom", "Schanze", "Eisbahn", "Loipe", "Curling"], 22),
    ("Draußen im Schnee", "Knifflig", 11, ["Schneemann", "Schlitten", "Eiszapfen", "Raufrost", "Fäustling", "Iglu", "Skilift", "Nordpol", "Frost"], 23),
]
SUDOKUS = [("Leicht", 42, 31), ("Leicht", 40, 32), ("Mittel", 35, 33), ("Mittel", 34, 34), ("Knifflig", 29, 35), ("Knifflig", 28, 36)]

if __name__ == "__main__":
    a = WURZEL / "wortlupe/suchsel-zum-ausdrucken/suchsel-grosse-schrift.pdf"
    suchsel_heft(a, "6 Suchsel in großer Schrift zum Ausdrucken", SUCHSEL)
    vorschau(a, [1, 4])
    w = WURZEL / "wortlupe/suchsel-winter/suchsel-winter.pdf"
    suchsel_heft(w, "Winter-Suchsel in großer Schrift zum Ausdrucken", WINTER)
    vorschau(w, [1, 2])
    s = WURZEL / "zahlenlupe/sudoku-zum-ausdrucken/sudoku-grosse-zahlen.pdf"
    sudoku_heft(s, "6 Sudokus mit großen Zahlen zum Ausdrucken", SUDOKUS)
    vorschau(s, [1, 5])
    print("fertig")
