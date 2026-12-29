"""Dritter Entwurf für die Walda-merkt-Seite (Caroline 29.12.2026: „zu farbig, zu leer, zu wenig reduziert“).

Idee: Die Seite ist selbst ein Merkspiel. Oben liegen sechs Dinge, weiter unten fehlt eines.
Farben und Schrift wie die neue Startseite (Flieder), sonst Farbe nur aus den Zeichnungen der App. Kein JavaScript.
Schreibt walda-merkt/entwurf-3/index.html (noindex). Fragen und Spieleliste kommen aus walda_merkt_seite.py.
"""
from PIL import Image

import walda_merkt_seite as w

ORDNER = w.ZIEL / "entwurf-3"
DINGE = [("apfel", "Apfel"), ("schluessel", "Schlüssel"), ("teekanne", "Teekanne"), ("tulpe", "Tulpe"), ("regenschirm", "Regenschirm"), ("laterne", "Laterne")]
FEHLT = "teekanne"
AUSWAHL = [("giesskanne", "Gießkanne"), ("teekanne", "Teekanne"), ("wecker", "Wecker"), ("muschel", "Muschel")]
NACHBARN = [("fuchs", "Anton"), ("eule", "Paula"), ("pinguin", "David"), ("katze", "Lotte"), ("loewe", "Emil"), ("maus", "Willi")]
HUETE = [("stroh", "Strohhut", "vogel-blaumeise", "Eine Blaumeise"), ("zylinder", "Zylinder", "memo", "Rabe Memo"), ("zauber", "Zauberhut", "vogel-rotkehlchen", "Ein Rotkehlchen")]


def bild(name, alt="", klasse="", lazy=True, ordner="bilder"):
    b, h = Image.open(ORDNER / ordner / f"{name}.webp").size
    return (f'<img src="{ordner}/{name}.webp" alt="{alt}" width="{b}" height="{h}"' + (f' class="{klasse}"' if klasse else "")
            + (' loading="lazy"' if lazy else "") + ">")


def handy(name, alt, klasse="", lazy=True):
    return bild("handy-" + name, alt, ("handy " + klasse).strip(), lazy, "../bilder")


def seite():
    dinge = "".join(f'<li class="d-{d}">{bild("ding-" + d, n, lazy=False)}</li>' for d, n in DINGE)
    schafe = "".join(bild(f"schaf{i}", "", f"s{i}") for i in range(1, 6))
    huete = "".join(f'<li><label><input type="checkbox" aria-label="{n} heben"{" class=" + chr(34) + "da" + chr(34) if u == "memo" else ""}{" checked" if h == "stroh" else ""}>'
                    f'{bild(u, a, "drunter")}{bild("hut-" + h, "", "hut")}</label></li>' for h, n, u, a in HUETE)
    nachbarn = "".join(f"<li>{bild('nachbar-' + d)}<span>{n}</span></li>" for d, n in NACHBARN)
    titel = {i: t for _, l in w.GRUPPEN for i, t, _ in l}
    spiele = " ".join(f'<li>{bild("spiel-" + i, ordner="../bilder")}{titel[i]}</li>' for i in w.REIHE)
    rest = "".join(f'<li>{bild("ding-" + d, n)}</li>' if d != FEHLT else '<li class="luecke"><span aria-label="Hier fehlt etwas">?</span>' + bild("ding-" + d, "", "loesung") + "</li>"
                   for d, n in DINGE)
    wahl = "".join(f'<li><label><input type="radio" name="fehlt"{" class=" + chr(34) + "richtig" + chr(34) if d == FEHLT else ""}>'
                   f'{bild("ding-" + d)}<span>{n}</span></label></li>' for d, n in AUSWAHL)
    fragen = "\n".join(f"<details><summary>{f}</summary><p>{a}</p></details>" for f, a in w.FRAGEN)
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#D0D1F6">
<title>{w.TITEL}</title>
<meta name="description" content="{w.BESCHREIBUNG}">
<link rel="canonical" href="{w.URL}">
<link rel="icon" href="../symbol.png" type="image/png">
<link rel="preload" href="../../schrift/hanken-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="seite.css?v=2">
</head>
<body>
<!--email_off-->
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header><a class="marke" href="./"><img src="../symbol.png" alt="" width="40" height="40">Walda merkt</a>
<nav aria-label="Hauptmenü"><a class="breit" href="#spiele">Spiele</a><a class="breit" href="#preis">Preis</a><a class="breit" href="#fragen">Fragen</a><a href="../../">Alle Apps</a></nav></header>
<main id="inhalt">
<section class="start">
<h1>Was war da noch?</h1>
<p>Igel Walda vergisst alles. Helfen Sie ihm mit 17 ruhigen Merkspielen, ohne Werbung und ohne Abo.</p>
<p class="termin">Ab 23. Februar 2027 gratis bei Google Play</p>
<a class="knopf" href="#probieren">Gleich ausprobieren</a>
<div class="buehne">
<ul class="dinge" aria-label="Sechs Dinge zum Merken">{dinge}</ul>
<div class="handys">{handy("nachbarn-links", "", "links", False)}{handy("zuhause", "Walda merkt am Handy: Igel Walda und Rabe Memo sitzen zu Hause am Tisch und spielen Karten.", "mitte", False)}{handy("schafe-rechts", "", "rechts", False)}</div>
</div>
<p class="merke">Sechs Dinge liegen hier herum. Merken Sie sie sich, wir fragen später nach.</p>
</section>

<section class="weide" aria-labelledby="t-schafe">
<h2 id="t-schafe">Wer ist gesprungen?</h2>
<p>Schal, Mütze oder Herz im Fell: Gut hinschauen, dann erkennen Sie jedes Schaf wieder.</p>
<div class="herde">{schafe}</div>
</section>

<div class="paar">
<section class="kachel" aria-labelledby="t-huete">
<h2 id="t-huete">Wo steckt Memo?</h2>
<p class="hinweis">Unter dem Strohhut nicht. Heben Sie den nächsten.</p><p class="treffer" role="status"><span>Gefunden!</span></p>
<ul class="huete">{huete}</ul>
</section>
<section class="kachel" aria-labelledby="t-nachbarn">
<h2 id="t-nachbarn">Wie hieß der gleich?</h2>
<p>Waldas Nachbarn stellen sich vor.</p>
<ul class="nachbarn">{nachbarn}</ul>
</section>
</div>

<section class="taeglich" aria-labelledby="t-tag">
<div><h2 id="t-tag">Jeden Tag eine neue Liste.</h2>
<p>Dazu eine Reise mit 120 Etappen. Sie wählen Stufe und Tempo. Verlieren kann man nicht.</p></div>
{handy("kassenband", "App-Bildschirm Kassenband: Walda an der Kasse, auf dem Band liegen Paprika, Zitrone und Erdbeere.")}{handy("reise", "App-Bildschirm Waldas Reise: die Etappen 26 bis 30 auf einem gestrichelten Weg.")}
</section>

<section class="alle" id="spiele" aria-labelledby="t-alle"><h2 id="t-alle">Alle 17 Spiele</h2><ul>{spiele}</ul></section>

<form class="finale" id="probieren" autocomplete="off" aria-labelledby="t-finale">
<h2 id="t-finale">Was fehlt?</h2>
<p>Ganz oben lagen sechs Dinge. Wissen Sie noch, welches hier fehlt?</p>
<ul class="rest">{rest}</ul>
<ul class="wahl">{wahl}</ul>
<div role="status"><p class="falsch">Das war nicht dabei. Probieren Sie es noch einmal.</p><p class="stimmt">Stimmt, die Teekanne! Genau so spielt sich Walda merkt.</p></div>
</form>

<section class="preis" id="preis" aria-labelledby="t-preis">
<h2 id="t-preis">Gratis. Oder einmal 9,99 €.</h2>
<p>Die Liste des Tages, vier Spiele und die ersten 15 Etappen sind gratis, fünf weitere Spiele jeden Tag einmal. „Walda merkt Pro“ öffnet alles: einmal zahlen, kein Abo. In der Schweiz 8,00 CHF.</p>
</section>

<section class="fragen" id="fragen" aria-labelledby="t-fragen"><h2 id="t-fragen">Fragen</h2><div>
{fragen}
<p class="kontakt">Noch eine? <a href="mailto:hallo@lupenapps.com?subject=Walda%20merkt">hallo@lupenapps.com</a></p></div></section>
</main>
<footer><p>Walda merkt · Lupen-Apps, gemacht in Österreich</p>
<nav aria-label="Fußzeile"><a href="../../">Alle Apps</a><a href="https://walda.lupenapps.com/">Walda</a><a href="../datenschutz.html">Datenschutz</a><a href="../../impressum.html">Impressum</a><a href="../../barrierefreiheit.html">Barrierefreiheit</a></nav></footer>
<!--/email_off-->
</body>
</html>
"""


if __name__ == "__main__":
    (ORDNER / "index.html").write_text(seite(), encoding="utf-8")
    print("fertig: walda-merkt/entwurf-3/index.html")
