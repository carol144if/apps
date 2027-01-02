#!/usr/bin/env python3
"""Pinterest-Pins für Wortlupe und Zahlenlupe (1000 × 1500, Stil der Rätselbücher).

Aufruf im Hauptordner:  python3 _werkzeug/raetsel_pins.py [Name …]
Schreibt wortlupe/pins/, zahlenlupe/pins/ und raetsel_pin-plan.json (Titel, Texte, Termine für Metricool).
Die Rätsel kommen aus raetsel_pdf.py: dieselben wie in den Gratis-PDFs, mit derselben Prüfung.
Braucht reportlab, Pillow und Node mit Playwright.
"""
import json
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import raetsel_pdf as r  # noqa: E402

WURZEL = pathlib.Path(__file__).resolve().parent.parent
BILDER = (pathlib.Path(__file__).resolve().parent / "raetsel-pins-bilder").as_uri()
BASIS = "https://lupenapps.com/"

CSS = """
@font-face{font-family:H;font-weight:500;src:url(SCHRIFT/hanken-500.woff2)}
@font-face{font-family:H;font-weight:600;src:url(SCHRIFT/hanken-600.woff2)}
@font-face{font-family:H;font-weight:700;src:url(SCHRIFT/hanken-700.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1000px;height:1500px;font-family:H;font-weight:500;color:#FBF6E9;background:var(--g);overflow:hidden;position:relative}
.wortlupe{--g:#1E4532;--d:#1F3A33;--h:#DCE5DA}.zahlenlupe{--g:#17345A;--d:#1B3A66;--h:#DCE6F2}
small.ober{position:absolute;left:60px;top:50px;font-size:27px;font-weight:700;letter-spacing:3px;color:#EDBE4F;text-transform:uppercase}
h1{position:absolute;left:60px;top:94px;width:650px;font-weight:700;font-size:78px;line-height:86px;letter-spacing:-1.2px}
h1 b{color:#EDBE4F;white-space:nowrap}
.lupe{position:absolute;right:26px;top:30px;width:270px}
.zeichen{position:absolute;right:140px;top:42px;width:150px;height:160px;line-height:160px;text-align:center;font-size:112px;font-weight:700;color:var(--d)}
.feld{position:absolute;left:90px;top:318px;background:#FFFDF6;border-radius:8px;color:#1A1A17}
.feld svg{display:block}.reihe svg{flex:none}
.worte{position:absolute;left:90px;right:90px;top:1158px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px 20px;font-size:36px;line-height:46px;font-weight:600}
.worte span{display:flex;align-items:center;gap:14px}
.worte span::before{content:"";width:26px;height:26px;border:3px solid #EDBE4F;border-radius:6px;flex:none}
.satz{position:absolute;left:60px;right:60px;font-size:40px;line-height:52px;font-weight:600;text-align:center}
.satz b{color:#EDBE4F}
.reihe{position:absolute;left:60px;right:60px;top:330px;bottom:190px;display:flex;flex-direction:column;justify-content:space-between}
.reihe div{background:#FFFDF6;color:#1A1A17;border-radius:14px;display:flex;align-items:center;gap:28px;padding:0 32px;flex:1;margin-bottom:16px;font-size:40px;line-height:47px;font-weight:600}
.reihe div:last-child{margin-bottom:0}
.reihe i{font-style:normal;flex:none;width:72px;height:72px;border-radius:50%;background:#EDBE4F;color:#1A1A17;font-weight:700;font-size:42px;line-height:72px;text-align:center}
.reihe strong{display:block;font-size:50px;line-height:60px;font-weight:700;color:var(--d)}
.handy{position:absolute;left:265px;top:430px;width:470px;height:1121px;border:12px solid #0B0D10;border-radius:62px;overflow:hidden;background:#FBF8F2}
.handy img{width:100%;display:block}
footer{position:absolute;left:0;right:0;bottom:0;height:148px;background:#FBF6E9;display:flex;align-items:center;padding:0 60px;color:#1A1A17}
footer img{width:92px;height:92px;border-radius:20px;border:1px solid #D9CFB4;margin-right:22px}
footer strong{font-size:38px;line-height:44px;display:block;color:var(--d)}
footer span{font-size:28px;line-height:36px}
footer em{margin-left:auto;font-style:normal;font-weight:700;font-size:30px;background:#EDBE4F;border-radius:40px;padding:18px 30px}
"""


def gold(t):
    return "".join(f"<b>{x}</b>" if i % 2 else x for i, x in enumerate(t.split("**")))


def kopf(ober, titel, zeichen, lupe=True):
    g = f'<img class="lupe" src="{BILDER}/lupe.png"><span class="zeichen">{zeichen}</span>' if lupe else ""
    return f'<small class="ober">{ober}</small><h1>{gold(titel)}</h1>{g}'


def svg_suchsel(g, px):
    n, rand = len(g), px * .02
    f = (px - 2 * rand) / n
    linien = "".join(f"M{rand + f * k:.1f} {rand}V{px - rand}M{rand} {rand + f * k:.1f}H{px - rand}" for k in range(1, n))
    text = "".join(f'<text x="{rand + (s + .5) * f:.1f}" y="{rand + (z + .5) * f + f * .225:.1f}">{g[z][s]}</text>' for z in range(n) for s in range(n))
    return (f'<svg width="{px}" height="{px}"><path d="{linien}" stroke="#DDD5BF" stroke-width="1.5"/>'
            f'<g font-family="H" font-weight="700" font-size="{f * .64:.1f}" text-anchor="middle" fill="#1A1A17">{text}</g></svg>')


def svg_sudoku(f, px, farbe="#14233A", gelb=()):
    a, z = 3, (px - 6) / 9
    flaeche = "".join(f'<rect x="{a + i % 9 * z:.1f}" y="{a + i // 9 * z:.1f}" width="{z:.1f}" height="{z:.1f}" fill="#F3CC5C"/>' for i in gelb)
    linien = "".join(f'<path d="M{a + k * z:.1f} {a}V{px - a}M{a} {a + k * z:.1f}H{px - a}" stroke="{farbe if k % 3 == 0 else "#A9B3C2"}" stroke-width="{px / 180 if k % 3 == 0 else px / 420}"/>'
                     for k in sorted(range(10), key=lambda k: k % 3 == 0))
    text = "".join(f'<text x="{a + (i % 9 + .5) * z:.1f}" y="{a + (i // 9 + .5) * z + z * .24:.1f}">{d}</text>' for i, d in enumerate(f) if d)
    return (f'<svg width="{px}" height="{px}">{flaeche}{linien}'
            f'<g font-family="H" font-weight="700" font-size="{z * .68:.1f}" text-anchor="middle" fill="{farbe}">{text}</g></svg>')


def pin_suchsel(ober, titel, raetsel, zeichen):
    _, stufe, n, woerter, start = raetsel
    g, _ = r.suchsel(woerter, stufe, n, start)
    liste = "".join(f"<span>{w}</span>" for w in sorted(woerter))
    return f'{kopf(ober, titel, zeichen)}<div class="feld">{svg_suchsel(g, 820)}</div><div class="worte">{liste}</div>'


def pin_sudoku(ober, titel, feld, zeichen, satz, gelb=()):
    return f'{kopf(ober, titel, zeichen)}<div class="feld">{svg_sudoku(feld, 820, gelb=gelb)}</div><p class="satz" style="top:1168px">{gold(satz)}</p>'


def pin_liste(ober, titel, punkte, zeichen):
    return kopf(ober, titel, zeichen) + '<div class="reihe">' + "".join(f"<div><i>{i}</i><span>{p}</span></div>" for i, p in enumerate(punkte, 1)) + "</div>"


def pin_regeln():
    def mini(z):
        return svg_sudoku([0] * 81, 250, gelb=z)
    teile = [("Zeile", "Jede Zahl von 1 bis 9 steht genau einmal.", range(36, 45)),
             ("Spalte", "Auch hier steht jede Zahl genau einmal.", range(4, 81, 9)),
             ("Block", "Ebenso in jedem der neun dick umrandeten Blöcke.", [z * 9 + s for z in range(3, 6) for s in range(3, 6)])]
    return kopf("Sudoku für Anfänger", "So geht Sudoku: **3 Regeln**", "3") + '<div class="reihe">' + "".join(
        f"<div>{mini(list(z))}<span><strong>{a}</strong>{b}</span></div>" for a, b, z in teile) + "</div>"


def pin_app(ober, titel, satz, bild):
    return (kopf(ober, titel, "", False).replace("<h1>", '<h1 style="width:880px">')
            + f'<p class="satz" style="top:296px;text-align:left;font-weight:500">{gold(satz)}</p><div class="handy"><img src="{(WURZEL / "bilder" / bild).as_uri()}"></div>')


# Kleines Rätsel ohne Wortliste: Es darf kein weiterer Vogel zufällig im Gitter stehen.
VOEGEL = ("Vögel", "Leicht", 7, ["Amsel", "Meise", "Eule", "Specht", "Storch"], 41)
ANDERE_VOEGEL = ("UHU FINK STAR SPATZ ENTE GANS RABE HAHN HUHN KAUZ EMU LERCHE ARA PUTE PFAU TAUBE KIWI IBIS ALK ADLER FALKE HENNE "
                 "REIHER KRANICH ZEISIG GIMPEL PIROL HABICHT MILAN GEIER BUSSARD DOHLE ELSTER STRAUSS SCHWAN DROSSEL WACHTEL FASAN").split()


def pin_voegel():
    g, _ = r.suchsel(VOEGEL[3], *VOEGEL[1:3], VOEGEL[4])
    assert not any(r.vorkommen(g, v) for v in ANDERE_VOEGEL), "Weiterer Vogel im Gitter"
    return (f'{kopf("Kleines Suchrätsel", "Finden Sie alle **5 Vögel**?", "5")}<div class="feld">{svg_suchsel(g, 820)}</div>'
            '<p class="satz" style="top:1180px">Nur waagrecht und senkrecht.<br><b>Lösung in der Beschreibung</b></p>')


def eine_zahl():
    """Leichtes Sudoku mit einem Feld, in das nach Zeile, Spalte und Block nur eine Zahl passt."""
    f, voll = r.sudoku(40, 51)
    gut = []
    for i in range(81):
        z, s = divmod(i, 9)
        block = [z // 3 * 27 + s // 3 * 3 + k // 3 * 9 + k % 3 for k in range(9)]
        einheiten = [[z * 9 + k for k in range(9)], [k * 9 + s for k in range(9)], block]
        weg = {f[j] for e in einheiten for j in e} - {0}
        if not f[i] and len(weg) == 8:
            gut.append((abs(z - 4) + abs(s - 4), i))
    i = min(gut)[1]
    assert set(range(1, 10)) - {f[j] for j in range(81) if j // 9 == i // 9 or j % 9 == i % 9 or (j // 27, j % 9 // 3) == (i // 27, i % 9 // 3)} == {voll[i]}
    return f, i, voll[i]


def sudoku_nr(nr):
    _, vorgaben, start = r.SUDOKUS[nr - 1]
    return r.sudoku(vorgaben, start)[0]


FRAGE = eine_zahl()
WL, ZL = "wortlupe", "zahlenlupe"
# Name: (App, Bild, Termin, Seite, Titel, Text, Bildbeschreibung)
PINS = {
    "winter-suchsel": (WL, lambda: pin_suchsel("Gratis zum Ausdrucken", "Winter-Suchsel in **großer Schrift**", r.WINTER[0], "W"),
        "2027-01-05", "wortlupe/suchsel-winter/", "Winter-Suchsel zum Ausdrucken für Erwachsene, große Schrift, gratis",
        "Ein Winter-Suchsel in großer Schrift: 9 Wörter rund um Schnee, Schal und Kamin, nur waagrecht und senkrecht. Auf unserer Seite gibt es 3 Winter-Suchsel als PDF zum Ausdrucken, gratis und mit Lösungen, ohne Anmeldung. #Suchsel #RätselZumAusdrucken #Winter",
        "Suchsel Winterzeit mit 10 mal 10 großen Buchstaben und 9 Winterwörtern zum Abhaken"),
    "sudoku-leicht": (ZL, lambda: pin_sudoku("Gratis zum Ausdrucken", "Leichtes Sudoku, **große Zahlen**", sudoku_nr(1), "9", "6 Sudokus mit Lösungen als PDF.<br>**Gratis und ohne Anmeldung**"),
        "2027-01-07", "zahlenlupe/sudoku-zum-ausdrucken/", "Sudoku zum Ausdrucken für Erwachsene: leicht, große Zahlen, gratis",
        "Ein leichtes Sudoku mit großen Zahlen, gut zum Anfangen. Auf unserer Seite gibt es 6 Sudokus als PDF zum Ausdrucken: leicht, mittel und knifflig, ein Sudoku je A4-Seite. Gratis, mit Lösungen und ohne Anmeldung. #Sudoku #SudokuZumAusdrucken #Rätsel",
        "Leichtes Sudoku mit großen Zahlen zum Ausdrucken"),
    "suchsel-kaffeehaus": (WL, lambda: pin_suchsel("Gratis zum Ausdrucken", "Suchsel für die **Kaffeepause**", r.SUCHSEL[1], "K"),
        "2027-01-09", "wortlupe/suchsel-zum-ausdrucken/", "Suchsel zum Ausdrucken für Erwachsene: Kaffeehaus, große Schrift",
        "Melange, Kipferl, Torte: In diesem Suchsel sind 9 Wörter aus dem Kaffeehaus versteckt, nur waagrecht und senkrecht. Auf unserer Seite gibt es 6 Suchsel in großer Schrift als PDF, gratis und mit Lösungen. #Suchsel #Wortsuche #RätselZumAusdrucken",
        "Suchsel Kaffeehaus mit 10 mal 10 großen Buchstaben und 9 Wörtern wie Melange, Kipferl und Torte"),
    "sudoku-regeln": (ZL, pin_regeln, "2027-01-11", "zahlenlupe/sudoku-regeln/", "So geht Sudoku: die 3 Regeln einfach erklärt",
        "Sudoku hat nur drei Regeln: In jeder Zeile, jeder Spalte und jedem Block steht jede Zahl von 1 bis 9 genau einmal. Rechnen muss man dabei nicht. Auf unserer Seite finden Sie die Anleitung Schritt für Schritt, auch für Ihr erstes Sudoku. #Sudoku #SudokuRegeln #Rätsel",
        "Die drei Sudoku-Regeln für Zeile, Spalte und Block, jeweils mit markiertem Feld"),
    "voegel-finden": (WL, pin_voegel, "2027-01-13", "wortlupe/suchsel-zum-ausdrucken/", "Wortsuche: Finden Sie alle 5 Vögel?",
        "Kleines Suchrätsel für zwischendurch: 5 Vögel sind im Buchstabenfeld versteckt, nur waagrecht und senkrecht. Lösung: Amsel, Meise, Eule, Specht und Storch. Mehr Suchsel in großer Schrift gibt es auf unserer Seite, gratis zum Ausdrucken. #Wortsuche #Suchsel #Rätsel",
        "Buchstabenfeld mit 7 mal 7 großen Buchstaben, darin sind 5 Vögel versteckt"),
    "welche-zahl": (ZL, lambda: pin_sudoku("Kleines Zahlenrätsel", "Welche Zahl **fehlt hier**?", FRAGE[0], "?", "Zeile, Spalte und Block anschauen.<br>**Lösung in der Beschreibung**", (FRAGE[1],)),
        "2027-01-15", "zahlenlupe/sudoku-tipps/", "Sudoku-Rätsel: Welche Zahl passt ins gelbe Feld?",
        f"Schauen Sie auf Zeile, Spalte und Block: Ins gelbe Feld passt nur eine einzige Zahl. Lösung: Es ist die {FRAGE[2]}. Auf unserer Seite finden Sie 6 einfache Kniffe, mit denen Sudoku leichter geht, ganz ohne Raten. #Sudoku #SudokuTipps #Denksport",
        "Sudoku mit großen Zahlen und einem gelb markierten leeren Feld"),
    "suchsel-garten": (WL, lambda: pin_suchsel("Gratis zum Ausdrucken", "Garten-Suchsel in **großer Schrift**", r.SUCHSEL[0], "G"),
        "2027-01-17", "wortlupe/suchsel-zum-ausdrucken/", "Garten-Suchsel zum Ausdrucken: Wortsuche in großer Schrift, gratis",
        "Rose, Tulpe, Hecke: 9 Gartenwörter sind in diesem Suchsel versteckt, nur waagrecht und senkrecht. Auf unserer Seite gibt es 6 Suchsel in großer Schrift als PDF, gratis, mit Lösungen und ohne Anmeldung. #Suchsel #Garten #RätselZumAusdrucken",
        "Suchsel Im Garten mit 10 mal 10 großen Buchstaben und 9 Gartenwörtern zum Abhaken"),
    "sudoku-tipps": (ZL, lambda: pin_liste("Sudoku für Anfänger", "Sudoku lösen: **6 Kniffe**", [
            "Häufige Zahlen zuerst suchen", "Fast volle Reihen fertig machen", "Gedachte Linien durch Zeilen ziehen",
            "Block für Block anschauen", "Kleine Notizen ins Feld schreiben", "Nach jeder Zahl neu schauen"], "6"),
        "2027-01-19", "zahlenlupe/sudoku-tipps/", "Sudoku-Tipps für Anfänger: 6 einfache Kniffe",
        "Mit welcher Zahl fängt man beim Sudoku an? Mit der, die am öftesten schon da steht. Dieser und fünf weitere einfache Kniffe helfen beim Lösen, ohne Raten. Auf unserer Seite sind alle sechs mit einem kleinen Beispiel erklärt. #SudokuTipps #Sudoku #Denksport",
        "Liste mit 6 Sudoku-Tipps für Anfänger"),
    "suchsel-tipps": (WL, lambda: pin_liste("Wortsuche leicht gemacht", "Suchsel lösen: **7 Tipps**", [
            "Seltene Buchstaben zuerst: Z, K, P", "Auf Paare achten: CH, CK, LL", "Mit langen Wörtern beginnen", "Zeile für Zeile suchen",
            "Auch von hinten lesen", "Gefundene Wörter abhaken", "Kurz wegschauen, dann weiter"], "7"),
        "2027-01-21", "wortlupe/suchsel-tipps/", "Suchsel lösen: 7 Tipps, mit denen Sie Wörter schneller finden",
        "Ein Z fällt viel schneller auf als ein E. Darum beginnt man beim Suchsel am besten mit seltenen Buchstaben. Alle 7 Tipps für die Wortsuche, auf Papier und am Handy, finden Sie auf unserer Seite. #Suchsel #Wortsuche #RätselTipps",
        "Liste mit 7 Tipps zum Lösen von Suchseln"),
    "sudoku-knifflig": (ZL, lambda: pin_sudoku("Gratis zum Ausdrucken", "Kniffliges Sudoku, **große Zahlen**", sudoku_nr(6), "8", "Genau eine Lösung, ohne Raten.<br>**6 Sudokus gratis als PDF**"),
        "2027-01-23", "zahlenlupe/sudoku-zum-ausdrucken/", "Sudoku schwer zum Ausdrucken: große Zahlen, mit Lösung, gratis",
        "Nur 28 Zahlen sind schon da: ein kniffliges Sudoku mit genau einer Lösung, ganz ohne Raten. Auf unserer Seite gibt es 6 Sudokus mit großen Zahlen als PDF zum Ausdrucken, gratis und mit Lösungen. #SudokuSchwer #Sudoku #RätselZumAusdrucken",
        "Kniffliges Sudoku mit großen Zahlen zum Ausdrucken"),
    "app-wortlupe": (WL, lambda: pin_app("Wortlupe für Android", "Jeden Tag ein Suchsel in **großer Schrift**", "Gratis, ohne Konto, ohne Zeitdruck", "wortlupe-hell.webp"),
        "2027-01-25", "wortlupe/", "Wortsuche-App mit großer Schrift: jeden Tag ein neues Suchsel",
        "Wortlupe ist die Wortsuche-App in großer Schrift: jeden Tag ein neues Rätsel, gratis, ohne Konto und ohne Zeitdruck. Mit Tipps, wenn ein Wort nicht auftauchen will. Für Android, gemacht in Österreich. #Wortsuche #Suchsel #RätselApp",
        "Die App Wortlupe auf einem Handy mit dem Rätsel Apfel und Birne"),
    "app-zahlenlupe": (ZL, lambda: pin_app("Zahlenlupe für Android", "Jeden Tag ein Sudoku mit **großen Zahlen**", "Gratis, ohne Konto, ohne Zeitdruck", "zahlenlupe-hell.webp"),
        "2027-01-27", "zahlenlupe/", "Sudoku-App mit großen Zahlen: jeden Tag ein neues Sudoku",
        "Zahlenlupe ist die Sudoku-App mit großen Zahlen und großen Tasten: jeden Tag ein neues Sudoku, gratis, ohne Konto und ohne Zeitdruck. Die Hilfe erklärt, warum eine Zahl passt. Für Android, gemacht in Österreich. #Sudoku #SudokuApp #Rätsel",
        "Die App Zahlenlupe auf einem Handy mit einem Sudoku und großen Zifferntasten"),
}
NAMEN = {WL: ("Wortlupe", "Wortsuche in großer Schrift"), ZL: ("Zahlenlupe", "Sudoku mit großen Zahlen")}

JS = """
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const l=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1000,height:1500}});let fehler=0;
for(const [von,nach] of l){await p.goto('file://'+von);await p.evaluate(()=>document.fonts.ready);
 const f=await p.evaluate(()=>{const f=[],R=e=>e.getBoundingClientRect(),u=R(document.querySelector('footer')).top;
  const t=document.createRange();t.selectNodeContents(document.querySelector('h1'));const h=R(t);
  const naechst=document.querySelector('.feld,.reihe,.satz');if(h.bottom>R(naechst).top)f.push('Titel zu lang');
  const z=document.querySelector('.zeichen');if(z&&[...t.getClientRects()].some(r=>r.right>R(document.querySelector('.lupe')).left+4))f.push('Titel berührt Lupe');
  for(const e of document.querySelectorAll('.worte,.satz,.reihe'))if(R(e).bottom>u-12)f.push(e.className+' ragt in die Fußleiste');
  for(const e of document.querySelectorAll('.worte span,.reihe div,footer'))if(e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1)f.push('zu voll: '+e.textContent);
  for(const i of document.images)if(!i.naturalWidth)f.push('Bild fehlt: '+i.src);return f;});
 if(f.length){fehler++;console.log('PROBLEM',nach,f.join('; '));}
 await p.screenshot({path:nach,type:'jpeg',quality:92});}
await b.close();console.log(l.length+' Pins, '+fehler+' mit Problemen');process.exit(fehler?1:0)})();
"""


def bauen(namen):
    with tempfile.TemporaryDirectory() as ordner:
        o, liste = pathlib.Path(ordner), []
        css = CSS.replace("SCHRIFT", (WURZEL / "schrift").as_uri())
        for n in namen:
            app, bild = PINS[n][:2]
            name, unter = NAMEN[app]
            fuss = f'<footer><img src="{BILDER}/icon-{app}.png"><div><strong>{name}</strong><span>{unter}</span></div><em>lupenapps.com</em></footer>'
            (o / f"{n}.html").write_text(f'<!doctype html><html lang="de"><meta charset="utf-8"><style>{css}</style><body class="{app}">{bild()}{fuss}', encoding="utf-8")
            liste.append([str(o / f"{n}.html"), str(WURZEL / app / "pins" / f"{n}.jpg")])
        (o / "liste.json").write_text(json.dumps(liste))
        (o / "pins.js").write_text(JS)
        return subprocess.run(["node", str(o / "pins.js"), str(o / "liste.json")]).returncode


if __name__ == "__main__":
    plan = []
    for n, (app, _, tag, seite, titel, text, alt) in PINS.items():
        assert len(titel) <= 100 and len(text) <= 500 and len(alt) <= 500, n
        assert (WURZEL / seite / "index.html").exists(), seite
        plan.append(dict(datei=f"{app}/pins/{n}.jpg", pinnwand=NAMEN[app][0], datum=f"{tag}T20:00:00", link=BASIS + seite, titel=titel, text=text, alt=alt))
    (WURZEL / "_werkzeug" / "raetsel_pin-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    sys.exit(bauen(sys.argv[1:] or list(PINS)))
