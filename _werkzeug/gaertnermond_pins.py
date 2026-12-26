#!/usr/bin/env python3
"""Pinterest-Pins für Gärtnermond (1000 × 1500, nur Farben der App).

Aufruf im Hauptordner:  python3 _werkzeug/gaertnermond_pins.py [Name …]
Schreibt gaertnermond/pins/<name>.jpg. Braucht Node mit Playwright.
Mondtage kommen aus MONDDATEN in gaertnermond_ratgeber.py, nie von Hand eintragen.
Texte der Pins ab März 2027: gaertnermond_monate.py. Schreibt auch gaertnermond_pin-plan.json.
"""
import datetime
import json
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gaertnermond_ratgeber as g  # noqa: E402

WURZEL = pathlib.Path(__file__).resolve().parent.parent
ZIEL = WURZEL / "gaertnermond" / "pins"
MOND = '<svg class="sichel" viewBox="0 0 100 100" aria-hidden="true"><path d="M47 3A49 49 0 1 0 97 78A42 42 0 0 1 47 3Z" fill="#F3CC5C"/></svg>'

CSS = """
@font-face{font-family:H;font-weight:500;src:url(SCHRIFT/hanken-500.woff2)}
@font-face{font-family:H;font-weight:600;src:url(SCHRIFT/hanken-600.woff2)}
@font-face{font-family:H;font-weight:700;src:url(SCHRIFT/hanken-700.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1000px;height:1500px;font-family:H;font-weight:500;color:#2E3166;background:#FBF8F2;overflow:hidden;position:relative}
body.nacht{background:#2E3166;color:#fff}
header{background:#2E3166;color:#fff;padding:70px 64px 56px;position:relative}
.pille{display:inline-block;background:#F3CC5C;color:#2E3166;font-weight:700;font-size:23px;letter-spacing:1.6px;padding:10px 24px;border-radius:30px;line-height:29px;text-transform:uppercase}
h1{font-weight:700;font-size:75px;line-height:82px;margin-top:26px;letter-spacing:-.5px}
.platz{float:right;width:124px;height:60px}
h1 b{color:#F3CC5C}
.lang h1{font-size:62px}
.kal h1{font-size:67px;line-height:71px}
.sichel{position:absolute;right:70px;top:64px;width:104px}
.inhalt{position:absolute;left:64px;right:64px;bottom:190px;display:flex;flex-direction:column;justify-content:center;gap:30px}
.karte{background:#fff;border:2px solid #E2DEEB;border-radius:28px;padding:40px 44px 42px}
.karte.hell{background:#E9E7F7;border-color:#E9E7F7}
.karte small{display:block;font-weight:700;font-size:26px;letter-spacing:1.6px;color:#6460AE;text-transform:uppercase;margin-bottom:12px}
.karte.hell small{color:#4A4D6B}
.karte p{font-size:52px;line-height:61px;font-weight:600}
table{width:912px;margin:6px 44px 0;border-spacing:8px;border-collapse:separate;table-layout:fixed}
th{font-size:25px;font-weight:600;color:#4A4D6B;height:42px}
td{background:#fff;border:2px solid #E2DEEB;border-radius:14px;height:128px;vertical-align:top;padding:12px 0 0 10px;position:relative}
.sechs td{height:112px;padding-top:8px}
td.leer{background:none;border:0}
td b{display:block;font-size:35px;line-height:40px;font-weight:700}
td span{font-size:24px;font-weight:700;color:#6460AE}
i{display:inline-block;width:28px;height:28px;border-radius:50%;border:3px solid #2E3166;background:#2E3166;vertical-align:-4px}
i.voll{background:#F3CC5C}
td i{position:absolute;right:12px;top:12px;width:26px;height:26px}
.legende{margin:28px 64px 0;font-size:29px;font-weight:600;display:flex;gap:30px}
.legende i{margin-right:14px}
.hinweis{margin:22px 64px 0;font-size:29px;line-height:39px;color:#4A4D6B}
.zitat{position:absolute;left:64px;right:64px;top:240px}
.zitat blockquote{font-weight:700;font-size:86px;line-height:103px}
.zitat blockquote b{color:#F3CC5C}
.zitat p{font-size:36px;line-height:50px;color:#C6C5DE;margin-top:52px}
.nacht .pille{margin:0}
.liste{margin:34px 64px 0;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.liste div{background:#23243F;border:2px solid #3A3C62;border-radius:22px;padding:15px 26px;font-size:37px;line-height:46px;font-weight:600}
.liste small{display:block;color:#F3CC5C;font-size:24px;line-height:30px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase}
.phasen{margin:36px 64px 0}
.phasen div{background:#23243F;border:2px solid #3A3C62;border-radius:24px;padding:34px 38px;margin-bottom:28px;font-size:42px;line-height:73px;font-weight:600}
.phasen small{display:block;color:#F3CC5C;font-size:26px;line-height:34px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase}
.phasen i{width:52px;height:52px;margin-right:22px;vertical-align:-14px;background:#17182B;border-color:#C6C5DE}
.phasen i.voll{background:#F3CC5C;border-color:#F3CC5C}
.nacht .hinweis{color:#C6C5DE}
footer{position:absolute;left:40px;right:40px;bottom:36px;height:124px;background:#fff;border-radius:32px;box-shadow:0 10px 30px rgba(46,49,102,.16);display:flex;align-items:center;padding:0 24px;color:#2E3166}
footer img{width:80px;height:80px;border-radius:18px;margin-right:20px}
footer strong{font-size:32px;line-height:38px;display:block}
footer span{font-size:24px;color:#4A4D6B}
footer em{margin-left:auto;font-style:normal;font-weight:700;font-size:25px;background:#F3CC5C;border-radius:36px;padding:19px 26px}
"""


def kopf(pille, titel):
    """titel: **so** wird gelb."""
    return f'<header>{MOND}<span class="pille">{pille}</span><h1><span class="platz"></span>{gelb(titel)}</h1></header>'


def gelb(t):
    teile = t.split("**")
    return "".join(f"<b>{x}</b>" if i % 2 else x for i, x in enumerate(teile))


def kalender(jahr, monat, hinweis):
    typen, neu, voll = g.MONDDATEN[(jahr, monat)]
    neu = neu if isinstance(neu, tuple) else (neu,)
    leer = datetime.date(jahr, monat, 1).weekday()
    zellen = ['<td class="leer"></td>'] * leer
    for tag, k in enumerate(typen, 1):
        punkt = "<i></i>" if tag in neu else '<i class="voll"></i>' if tag == voll else ""
        zellen.append(f"<td><b>{tag}</b><span>{g.TYPEN[k][1]}</span>{punkt}</td>")
    zellen += ['<td class="leer"></td>'] * (-len(zellen) % 7)
    reihen = [zellen[i:i + 7] for i in range(0, len(zellen), 7)]
    tab = "".join("<tr>" + "".join(r) + "</tr>" for r in reihen)
    kopfzeile = "".join(f"<th>{w[:2]}</th>" for w in g.WOCHENTAGE)
    return (f'<body class="kal{" lang" if len(g.MONATE[monat - 1]) > 7 else ""}">{kopf("Zum Merken", f"Mondkalender {g.MONATE[monat - 1]} {jahr}: **alle Aussaattage**")}'
            f'<table class="{"sechs" if len(reihen) > 5 else ""}"><tr>{kopfzeile}</tr>{tab}</table>'
            f'<div class="legende"><span><i></i>Neumond</span><span><i class="voll"></i>Vollmond</span></div>'
            f'<p class="hinweis">Nach überliefertem Gärtnerwissen. {hinweis}</p>')


def karten(pille, titel, eintraege, hell):
    inhalt = "".join(f'<div class="karte{" hell" if i == hell else ""}"><small>{a}</small><p>{b}</p></div>'
                     for i, (a, b) in enumerate(eintraege))
    return f'<body>{kopf(pille, titel)}<div class="inhalt">{inhalt}</div>'


def zitat(pille, spruch, text):
    return (f'<body class="nacht">{MOND}<div class="zitat" style="top:180px"><span class="pille">{pille}</span>'
            f'<blockquote style="margin-top:60px"><b>„</b>{spruch}<b>“</b></blockquote><p>{text}</p></div>')


def phasen(titel, monate, hinweis):
    t = ""
    for jahr, m in monate:
        _, neu, voll = g.MONDDATEN[(jahr, m)]
        for art, tag, kl in (("Neumond", neu, ""), ("Vollmond", voll, "voll")):
            t += (f'<div><small>{g.MONATE[m - 1]} {jahr}</small>' if art == "Neumond" else "<br>")
            t += f'<i class="{kl}"></i>{art}: {g.wochentag(jahr, m, tag)[:2]}, {tag}. {g.MONATE[m - 1]}'
        t += "</div>"
    return f'<body class="nacht">{kopf("Mondphasen 2027", titel).replace(MOND, "").replace('<span class="platz"></span>', "")}<div class="phasen">{t}</div><p class="hinweis">{hinweis}</p>'


def jahresliste(pille, titel, eintraege, hinweis):
    t = "".join(f"<div><small>{a}</small>{b}</div>" for a, b in eintraege)
    return f'<body class="nacht">{kopf(pille, titel)}<div class="liste" style="margin-top:0">{t}</div><p class="hinweis">{hinweis}</p>'


FUSS = ('<footer><img src="SYMBOL"><div><strong>Gärtnermond</strong><span>Mondkalender-App · gratis</span></div>'
        '<em>lupenapps.com/gaertnermond</em></footer>')

PINS = {
    "pin1_mondkalender_jaenner_2027": lambda: kalender(2027, 1, "Im Jänner wird vor allem auf der Fensterbank gesät."),
    "pin6_mondkalender_februar_2027": lambda: kalender(2027, 2, "Im Februar werden Paprika, Chili und Sellerie auf der Fensterbank vorgezogen."),
    "pin8_obstbaeume_schneiden": lambda: karten("Februar 2027", "Obstbäume schneiden **nach dem Mond**", [
        ("Abnehmender Mond", "1.–5. und 22.–28. Februar"), ("Besonders gut", "1., 2., 27. und 28. Februar"),
        ("Wichtig", "Nur an frostfreien Tagen")], 0),
    "pin10_neumond_vollmond_2027": lambda: phasen("Vollmond und Neumond 2027: **Jänner und Februar**", [(2027, 1), (2027, 2)],
        "Nach der Überlieferung: zunehmender Mond für alles, was oben wächst, abnehmender Mond für Schnitt und Wurzeln."),
}



def neue_pins():
    """Je Monat (März bis Dezember) vier Pins, dazu die Jahresübersicht. Liefert die Liste für Metricool."""
    plan = [dict(datei="pin12_vollmond_2027", datum="2027-01-04T20:00:00", link=g.BASIS + "mondkalender-2027/",
                 titel="Vollmond 2027: alle Termine mit Wochentag",
                 alt="Liste aller zwölf Vollmonde 2027 mit Wochentag",
                 text="Wann ist Vollmond 2027? Alle zwölf Termine mit Wochentag zum Merken, vom 22. Jänner bis zum 13. Dezember. "
                      "Auf unserer Seite finden Sie auch alle Neumonde und die Aussaattage für jeden Monat. #Vollmond2027 #Vollmond #Mondkalender2027")]
    PINS["pin12_vollmond_2027"] = lambda: jahresliste(
        "Zum Merken", "Vollmond 2027: **alle Termine**",
        [(g.MONATE[m - 1], f"{g.wochentag(2027, m, g.MONDDATEN[(2027, m)][2])[:2]}, {g.MONDDATEN[(2027, m)][2]}. {m}.") for m in range(1, 13)], "")
    nr = 13
    for m, d in g.MONATE_2027.items():
        name, seite, werte = g.MONATE[m - 1], g.BASIS + g.monat_pfad(m) + "/", g.Platzhalter(2027, m)
        f = lambda t, w=werte: t.format_map(w)  # noqa: E731
        # Veröffentlicht wird vor dem Monat: Kalender 18. (zwei Monate vorher), Themen 28. und 10., „3 Dinge“ am 24.
        vor2, vor1 = [(2027, m - 2), (2027, m - 1)]
        termine = [f"{j}-{mo:02d}-{t:02d}T20:00:00" for (j, mo), t in ((vor2, 18), (vor2, 28), (vor1, 10), (vor1, 24))]
        neu = " und ".join(f"{t}." for t in g.neumonde(2027, m))
        voll = g.MONDDATEN[(2027, m)][2]
        datei = f"pin{nr}_mondkalender_{g.monat_pfad(m).split('-')[1]}_2027"
        PINS[datei] = lambda m=m, d=d: kalender(2027, m, d["hinweis"])
        plan.append(dict(datei=datei, datum=termine[0], link=seite, titel=f"Mondkalender {name} 2027: alle Aussaattage für den Garten",
                         alt=f"Mondkalender {name} 2027 mit Tagestyp für jeden Tag, Neumond {neu} und Vollmond {voll}. {name}",
                         text=f"Mondkalender {name} 2027 zum Merken: alle Wurzel-, Blatt-, Blüten- und Fruchttage auf einen Blick. "
                              f"Neumond ist am {neu} {name}, Vollmond am {voll}. {name}. {d['hinweis']} #Mondkalender2027 #Aussaatkalender #GärtnernNachDemMond"))
        nr += 1
        for termin, pin in zip(termine[1:], d["pins"], strict=True):
            kurz, art, pille, *rest = pin
            datei = f"pin{nr}_{kurz}"
            if art == "zitat":
                spruch, erklaerung, titel, text, thema = rest
                PINS[datei] = lambda a=pille, b=spruch, c=erklaerung: zitat(a, b, c)
                alt = f"Bauernregel: {spruch}"
            else:
                ueber, eintraege, titel, text, thema = rest
                eintraege = [(a, f(b)) for a, b in eintraege]
                hell = next((i for i, (a, _) in enumerate(eintraege) if "tage" in a.lower()), 2)
                PINS[datei] = lambda a=pille, b=ueber, c=eintraege, h=hell: karten(a, b, c, h)
                alt = ueber.replace("**", "") + ". " + "; ".join(f"{a}: {b}" for a, b in eintraege)
            plan.append(dict(datei=datei, datum=termin, link=f"{g.BASIS}{thema}/" if thema else seite, titel=titel, alt=alt, text=f(text)))
            nr += 1
    for p in plan:
        assert len(p["titel"]) <= 100 and len(p["text"]) <= 500 and len(p["alt"]) <= 500, p
    assert len({p["datum"] for p in plan}) == len(plan)
    return sorted(plan, key=lambda p: p["datum"])


PLAN = neue_pins()

JS = """
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const l=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1000,height:1500}});let fehler=0;
for(const [von,nach] of l){await p.goto('file://'+von);
 await p.evaluate(async()=>{await document.fonts.ready;
  const k=document.querySelector('header'),i=document.querySelector('.inhalt');if(i)i.style.top=(k.offsetHeight+24)+'px';});
 const probleme=await p.evaluate(()=>{const f=[];const u=document.querySelector('footer').getBoundingClientRect().top;
  for(const e of document.querySelectorAll('.karte,table,.hinweis,.zitat,.liste,.phasen,header')){const r=e.getBoundingClientRect();
   if(r.bottom>u-10)f.push(e.className+' ragt in die Fußleiste');if(r.right>1000||e.scrollWidth>e.clientWidth+1)f.push(e.className+' zu breit');}
  const i=document.querySelector('.inhalt');if(i&&i.scrollHeight>i.clientHeight+1)f.push('Karten zu hoch');
  const s=document.querySelector('.sichel');if(s){const m=s.getBoundingClientRect();const t=document.createRange();
   for(const h of document.querySelectorAll('h1,blockquote')){const w=document.createTreeWalker(h,4);while(w.nextNode()){t.selectNodeContents(w.currentNode);for(const r of t.getClientRects())
    if(r.right>m.left-6&&r.left<m.right&&r.top+12<m.bottom&&r.bottom>m.top)f.push('Titel berührt Mond');}}}
  return [...new Set(f)];});
 if(probleme.length){fehler++;console.log('PROBLEM',nach,probleme.join('; '));}
 await p.screenshot({path:nach,type:'jpeg',quality:90});}
await b.close();console.log(l.length+' Pins, '+fehler+' mit Problemen');process.exit(fehler?1:0)})();
"""


def bauen(namen):
    with tempfile.TemporaryDirectory() as ordner:
        o = pathlib.Path(ordner)
        css = CSS.replace("SCHRIFT", (WURZEL / "schrift").as_uri())
        liste = []
        for n in namen:
            fuss = FUSS.replace("SYMBOL", (WURZEL / "gaertnermond" / "symbol.png").as_uri())
            (o / f"{n}.html").write_text(f'<!doctype html><html lang="de"><meta charset="utf-8"><style>{css}</style>{PINS[n]()}{fuss}', encoding="utf-8")
            liste.append([str(o / f"{n}.html"), str(ZIEL / f"{n}.jpg")])
        (o / "liste.json").write_text(json.dumps(liste))
        (o / "pins.js").write_text(JS)
        return subprocess.run(["node", str(o / "pins.js"), str(o / "liste.json")]).returncode


if __name__ == "__main__":
    # Titel, Texte und Termine für Metricool (Pinnwand „Gärtnermond“, Zeiten in Wien)
    (WURZEL / "_werkzeug" / "gaertnermond_pin-plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    sys.exit(bauen(sys.argv[1:] or list(PINS)))
