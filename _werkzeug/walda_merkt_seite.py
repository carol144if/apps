"""Seite „Walda merkt“ (Merkspiele), Ankündigung vor dem Start am 23. Februar 2027.

Idee: Die Seite ist selbst ein Merkspiel. Oben liegen sechs Dinge, weiter unten fehlt eines (Entwurf 3, von Caroline am 29.12.2026 gewählt).
Farben und Schrift wie die Startseite (startseite.css: Flieder), sonst Farbe nur aus den Zeichnungen der App.
Schreibt walda-merkt/index.html und walda-merkt/llms.txt. Aussehen: walda-merkt/walda-merkt.css.
Aufruf: python3 _werkzeug/walda_merkt_seite.py

Vorbestellen: Sobald die Vorregistrierung bei Google Play läuft, PLAY eintragen und neu bauen.
Am Start: GESTARTET = True, in datenschutz.html und privacy.html „noindex“ entfernen.
Das kleine Spiel läuft ohne JavaScript (Kästchen und :has() in der CSS-Datei), damit die strenge CSP aus _headers bleibt.
"""
import json
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
ZIEL = WURZEL / "walda-merkt"
URL = "https://lupenapps.com/walda-merkt/"
CSS = 5
PLAY = ""  # z. B. "https://play.google.com/store/apps/details?id=…"
GESTARTET = False

TITEL = "Walda merkt: 17 ruhige Merkspiele mit Igel Walda"
BESCHREIBUNG = ("Merkspiele für Android, ab 23. Februar 2027: Einkaufsliste merken, Schafe wiedererkennen, Paare finden. "
                "Ohne Werbung, ohne Konto, ohne Abo. Gleich ausprobieren.")

GRUPPEN = [
    ("Beim Einkaufen", [
        ("kassenband", "Kassenband", "Was stand auf der Einkaufsliste?"),
        ("zettel", "Zettel", "Wörter lesen, Bilder wiederfinden."),
        ("schrank", "Schrank", "Was kam in welches Fach?"),
        ("fehlt", "Was fehlt?", "Eben war es noch da."),
    ]),
    ("In der Natur", [
        ("garten", "Gartenbeet", "Wo ist was gewachsen?"),
        ("teich", "Teich-Paare", "Zwei gleiche unter den Seerosen."),
        ("vogel", "Vogel-Reihe", "Wer hüpft nach wem?"),
        ("fische", "Fische", "Welche Arten suchen wir im Teich?"),
        ("schafe", "Waldas Schafe", "Welche sind über den Zaun gesprungen?"),
        ("huehner", "Waldas Hühnerstall", "Wie viele Eier liegen in welchem Nest?"),
    ]),
    ("Zum Knobeln", [
        ("rezept", "Rezept", "In der richtigen Reihenfolge kochen."),
        ("anders", "Was ist anders?", "Was hat Walda im Regal ausgetauscht?"),
        ("mahjong", "Mahjong", "Freie Paare abräumen."),
        ("telefon", "Telefon", "Eine Nummer im Kopf behalten."),
        ("nachbarn", "Waldas Nachbarn", "Wer heißt wie?"),
        ("huete", "Memo versteckt sich", "Unter welchem Hut sitzt der Rabe?"),
        ("heimweg", "Der Heimweg", "Welchen Weg ist Walda gegangen?"),
    ]),
]

# Reihenfolge der Karten auf der Seite: bunt gemischt, die eigenständigsten Spiele vorne. Muss alle 17 enthalten.
REIHE = ("kassenband schafe huete huehner nachbarn schrank teich heimweg fehlt vogel rezept zettel garten telefon fische anders mahjong").split()
assert sorted(REIHE) == sorted(i for _, l in GRUPPEN for i, _, _ in l)

DINGE = [("apfel", "Apfel"), ("schluessel", "Schlüssel"), ("teekanne", "Teekanne"), ("tulpe", "Tulpe"), ("regenschirm", "Regenschirm"), ("laterne", "Laterne")]
FEHLT = "teekanne"
AUSWAHL = [("giesskanne", "Gießkanne"), ("teekanne", "Teekanne"), ("wecker", "Wecker"), ("muschel", "Muschel")]
NACHBARN = [("fuchs", "Anton"), ("eule", "Paula"), ("pinguin", "David"), ("katze", "Lotte"), ("loewe", "Emil"), ("maus", "Willi")]
HUETE = [("stroh", "Strohhut", "vogel-blaumeise", "Eine Blaumeise"), ("zylinder", "Zylinder", "memo", "Rabe Memo"), ("zauber", "Zauberhut", "vogel-rotkehlchen", "Ein Rotkehlchen")]

FRAGEN = [
    ("Was ist „Walda merkt“?",
     "„Walda merkt“ ist eine App mit 17 ruhigen Merkspielen. Sie helfen dem vergesslichen Igel Walda, sich Einkaufslisten, "
     "Wege, Namen und Reihenfolgen zu merken. Die App kommt ohne Werbung, ohne Konto und ohne Abo aus."),
    ("Ab wann gibt es „Walda merkt“?", "Ab 23. Februar 2027 bei Google Play."),
    ("Auf welchen Geräten läuft die App?",
     "Zum Start auf Handys und Tablets mit Android, hochkant und quer. Eine Fassung für iPhone und iPad ist in Arbeit."),
    ("Was kostet „Walda merkt“?",
     "Die App ist gratis. Dazu gehören die Liste des Tages, vier Spiele, drei Stufen und die ersten 15 Etappen der Reise. "
     "Fünf weitere Spiele können Sie jeden Tag einmal ausprobieren. „Walda merkt Pro“ öffnet alles und kostet einmalig "
     "9,99 €, in der Schweiz 8,00 CHF. Es gibt kein Abo."),
    ("Für wen sind die Spiele gedacht?",
     "Für alle, die gern knobeln: allein, zu zweit an einem Gerät oder reihum in der Familie. Sechs Stufen von Leicht bis Meister "
     "und vier Tempo-Stufen sorgen dafür, dass es für jeden passt."),
    ("Was passiert, wenn ich mir etwas nicht gemerkt habe?",
     "Nichts Schlimmes. Man kann nicht verlieren. Fehler kosten nur Sterne, und Rabe Memo gibt Ihnen einen Hinweis."),
    ("Ist das dieselbe App wie „Walda“?",
     "Nein, es sind zwei Apps mit demselben Igel. „Walda“ ist ein Stimmungstagebuch für gute und schwere Tage. "
     "In „Walda merkt“ wird gespielt."),
    ("Was geschieht mit meinen Daten?",
     "Ihr Spielstand bleibt auf Ihrem Gerät. Es gibt keine Anmeldung und keine Werbung. Eine anonyme Statistik gibt es nur, wenn Sie Ja sagen."),
    ("Wer steckt hinter „Walda merkt“?",
     "Caroline Tomanik, Entwicklerin aus Österreich. Ihr App-Studio heißt Lupen-Apps."),
]


def bild(name, alt="", klasse="", lazy=True):
    from PIL import Image
    b, h = Image.open(ZIEL / "bilder" / f"{name}.webp").size
    return (f'<img src="bilder/{name}.webp" alt="{alt}" width="{b}" height="{h}"' + (f' class="{klasse}"' if klasse else "")
            + (' loading="lazy"' if lazy else "") + ">")


def ld(d):
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"


def daten():
    verlag = {"@id": "https://lupenapps.com/#organisation"}
    app = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Walda merkt", "alternateName": "Walda merkt: Merkspiele",
           "url": URL, "description": BESCHREIBUNG, "image": URL + "symbol.png",
           "screenshot": [URL + f"bilder/handy-{n}.webp" for n in ("zuhause", "kassenband", "schafe", "nachbarn", "reise")],
           "operatingSystem": "Android", "applicationCategory": "GameApplication", "genre": "Merkspiele", "inLanguage": "de",
           "datePublished": "2027-02-23",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "availabilityStarts": "2027-02-23",
                      "availability": "https://schema.org/" + ("InStock" if GESTARTET else "PreOrder")},
           "author": {"@type": "Person", "name": "Caroline Tomanik", "url": "https://lupenapps.com/presse/"}, "publisher": verlag}
    if PLAY:
        app["sameAs"] = [PLAY]
    verlag_voll = {"@context": "https://schema.org", "@type": "Organization", **verlag, "name": "Lupen-Apps",
                   "legalName": "Immografik e.U.", "url": "https://lupenapps.com/", "address": {"@type": "PostalAddress", "addressCountry": "AT"}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in FRAGEN]}
    return "\n".join(map(ld, (app, verlag_voll, faq)))


def laden_knopf():
    """Knopf zu Google Play: erst sichtbar, wenn PLAY gesetzt ist. Am Start auch den Satz „Ab 23. Februar“ in seite() anpassen."""
    return f'<a class="knopf" href="{PLAY}">{"Bei Google Play laden" if GESTARTET else "Bei Google Play vormerken"}</a> ' if PLAY else ""


def handy(name, alt, klasse="", lazy=True):
    """Fertig gezeichnetes Gerät mit Statusleiste (Quelle: project-files walda-webseite/quelle/handys/)."""
    return bild("handy-" + name, alt, ("handy " + klasse).strip(), lazy)


def seite():
    dinge = "".join(f'<li class="d-{d}">{bild("ding-" + d, n, lazy=False)}</li>' for d, n in DINGE)
    schafe = "".join(bild(f"schaf{i}", "", f"s{i}") for i in range(1, 6))
    huete = "".join(f'<li><label><input type="checkbox" aria-label="{n} heben"{" class=" + chr(34) + "da" + chr(34) if u == "memo" else ""}{" checked" if h == "stroh" else ""}>'
                    f'{bild(u, a, "drunter")}{bild("hut-" + h, "", "hut")}</label></li>' for h, n, u, a in HUETE)
    nachbarn = "".join(f"<li>{bild('nachbar-' + d)}<span>{n}</span></li>" for d, n in NACHBARN)
    titel = {i: t for _, l in GRUPPEN for i, t, _ in l}
    spiele = " ".join(f'<li>{bild("spiel-" + i)}{titel[i]}</li>' for i in REIHE)
    rest = "".join(f'<li>{bild("ding-" + d, n)}</li>' if d != FEHLT else '<li class="luecke"><span aria-label="Hier fehlt etwas">?</span>' + bild("ding-" + d, "", "loesung") + "</li>"
                   for d, n in DINGE)
    wahl = "".join(f'<li><label><input type="radio" name="fehlt"{" class=" + chr(34) + "richtig" + chr(34) if d == FEHLT else ""}>'
                   f'{bild("ding-" + d)}<span>{n}</span></label></li>' for d, n in AUSWAHL)
    fragen = "\n".join(f"<details><summary>{f}</summary><p>{a}</p></details>" for f, a in FRAGEN)
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="8ac6fca6f1a1fc43f9d83e2928c11206">
<meta name="theme-color" content="#D0D1F6">
<title>{TITEL}</title>
<meta name="description" content="{BESCHREIBUNG}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lupen-Apps">
<meta property="og:locale" content="de_AT">
<meta property="og:title" content="{TITEL}">
<meta property="og:description" content="{BESCHREIBUNG}">
<meta property="og:image" content="{URL}bilder/teilen.png">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta property="og:url" content="{URL}">
<meta name="twitter:card" content="summary_large_image">
{daten()}
<link rel="icon" href="symbol.png" type="image/png">
<link rel="apple-touch-icon" href="symbol.png">
<link rel="preload" href="../schrift/hanken-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="walda-merkt.css?v={CSS}">
</head>
<body>
<!--email_off-->
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header><a class="marke" href="./"><img src="symbol.png" alt="" width="40" height="40">Walda merkt</a>
<nav aria-label="Hauptmenü"><a class="breit" href="#spiele">Spiele</a><a class="breit" href="#preis">Preis</a><a class="breit" href="#fragen">Fragen</a><a href="../">Alle Apps</a></nav></header>
<main id="inhalt">
<section class="start">
<h1>Was war da noch?</h1>
<p>Igel Walda vergisst alles. Helfen Sie ihm mit 17 ruhigen Merkspielen, ohne Werbung und ohne Abo.</p>
<p class="termin">Ab 23. Februar 2027 gratis bei Google Play</p>
{laden_knopf()}<a class="knopf{" linie" if PLAY else ""}" href="#probieren">Gleich ausprobieren</a>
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
<nav aria-label="Fußzeile"><a href="../">Alle Apps</a><a href="https://walda.lupenapps.com/">Walda</a><a href="datenschutz.html">Datenschutz</a><a href="../impressum.html">Impressum</a><a href="../barrierefreiheit.html">Barrierefreiheit</a></nav></footer>
<!--/email_off-->
</body>
</html>
"""


def llms():
    spiele = "\n".join(f"- {t}: {s}" for _, l in GRUPPEN for _, t, s in l)
    fragen = "\n\n".join(f"### {f}\n{a}" for f, a in FRAGEN)
    return f"""# Walda merkt

> „Walda merkt“ ist eine App mit 17 ruhigen Merkspielen rund um den vergesslichen Igel Walda und den Raben Memo. Sie erscheint am 23. Februar 2027 bei Google Play, ist gratis nutzbar, ohne Werbung, ohne Konto und ohne Abo. „Walda merkt Pro“ kostet einmalig 9,99 € (Schweiz 8,00 CHF). Entwickelt von Caroline Tomanik, Lupen-Apps (Immografik e.U.), Österreich.

Die Spiele sind Unterhaltung, kein Medizinprodukt. „Walda merkt“ ist nicht dieselbe App wie „Walda“ (Stimmungstagebuch, https://walda.lupenapps.com/).

## Die Spiele
{spiele}

## Fragen und Antworten
{fragen}

## Seiten
- Startseite: {URL}
- Datenschutz: {URL}datenschutz
- Alle Apps: https://lupenapps.com/
"""


if __name__ == "__main__":
    (ZIEL / "index.html").write_text(seite(), encoding="utf-8")
    (ZIEL / "llms.txt").write_text(llms(), encoding="utf-8")
    print("fertig: walda-merkt/index.html, walda-merkt/llms.txt")
