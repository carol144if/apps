"""Seite „Walda merkt“ (Merkspiele), Ankündigung vor dem Start am 23. Februar 2027.

Schreibt walda-merkt/index.html und walda-merkt/llms.txt. Aussehen: walda-merkt/walda-merkt.css.
Aufruf: python3 _werkzeug/walda_merkt_seite.py

Vorbestellen: Sobald die Vorregistrierung bei Google Play läuft, PLAY eintragen und neu bauen.
Am Start: GESTARTET = True, in datenschutz.html und privacy.html „noindex“ entfernen.
Das kleine Spiel läuft ohne JavaScript (Kästchen und :has() in der CSS-Datei), damit die strenge CSP aus _headers bleibt.
"""
import html
import json
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
ZIEL = WURZEL / "walda-merkt"
URL = "https://lupenapps.com/walda-merkt/"
CSS = 1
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

# Kleines Spiel: (Name, Bild, steht auf der Liste?)
RUNDEN = [
    ("drei", ["Milch", "Apfel", "Brot"], ["Banane", "Milch", "Käse", "Brot", "Eier", "Apfel"]),
    ("vier", ["Karotte", "Tulpe", "Kerze", "Teekanne"],
     ["Tulpe", "Tasse", "Karotte", "Laterne", "Teekanne", "Pilz", "Tomate", "Kerze"]),
]
DATEI = {"Käse": "kaese"}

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


def bild(name, b, h, alt="", lazy=True, klasse=""):
    return (f'<img src="bilder/{name}.webp" alt="{html.escape(alt)}" width="{b}" height="{h}"'
            f'{f" class={chr(34)}{klasse}{chr(34)}" if klasse else ""}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>')


def masse(name):
    from PIL import Image
    return Image.open(ZIEL / "bilder" / f"{name}.webp").size


def ware(name):
    n = "ware-" + DATEI.get(name, name.lower())
    return bild(n, *masse(n))


def spiel():
    runden = ""
    for i, (zahl, liste, band) in enumerate(RUNDEN, 1):
        zettel = "".join(f"<li>{ware(n)}<span>{n}</span></li>" for n in liste)
        waren = "".join(
            f'<li><label class="ware {"ja" if n in liste else "nein"}"><input type="checkbox">{ware(n)}<span class="name">{n}</span>'
            f'<span class="antwort">{"Stimmt!" if n in liste else "Stand nicht drauf"}</span></label></li>' for n in band)
        if i < len(RUNDEN):
            fertig = ('<p>Alle drei gefunden. Schaffen Sie auch vier?</p>'
                      '<label class="knopf"><input type="checkbox" class="weiter">Nächste Liste</label>')
        else:
            fertig = ('<p>Alle vier gefunden. Walda kann einkaufen gehen! In der App wartet jeden Tag eine neue Liste.</p>'
                      '<button class="knopf" type="reset">Noch einmal spielen</button>')
        runden += f"""<div class="runde runde{i} anzahl{len(liste)}">
<div class="merken"><div class="zettel"><h3>Waldas Einkaufsliste</h3><ul>{zettel}</ul></div>
<div class="daneben"><p>Merken Sie sich diese {zahl}. Lassen Sie sich Zeit.</p>
<label class="knopf"><input type="checkbox" class="gemerkt">Gemerkt!</label></div></div>
<div class="suchen"><h3>Was stand auf der Liste? Tippen Sie {zahl} Dinge an.</h3>
<ul class="kassenband">{waren}</ul>
<div class="geschafft" role="status">{fertig}</div></div>
</div>
"""
    return f'<form class="spiel" autocomplete="off">\n{runden}</form>'


def ld(d):
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"


def daten():
    verlag = {"@id": "https://lupenapps.com/#organisation"}
    app = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Walda merkt", "alternateName": "Walda merkt: Merkspiele",
           "url": URL, "description": BESCHREIBUNG, "image": URL + "symbol.png",
           "screenshot": [URL + f"bilder/app-{n}.webp" for n in ("liste", "schafe", "huehner", "reise")],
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


def start_hinweis():
    if GESTARTET:
        return f'<p class="termin"><a class="knopf" href="{PLAY}">Bei Google Play laden</a></p>'
    knopf = f'<a class="knopf" href="{PLAY}">Bei Google Play vormerken</a>' if PLAY else ""
    return f'<p class="termin"><strong>Ab 23. Februar 2027</strong> gratis bei Google Play</p>{knopf}'


def seite():
    gruppen = ""
    for name, spiele in GRUPPEN:
        lis = "".join(f'<li>{bild("spiel-" + i, *masse("spiel-" + i))}<div><h4>{t}</h4><p>{s}</p></div></li>' for i, t, s in spiele)
        gruppen += f'<div class="gruppe"><h3>{name}</h3><ul>{lis}</ul></div>\n'
    fragen = "\n".join(f"<details><summary>{f}</summary><p>{a}</p></details>" for f, a in FRAGEN)
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="8ac6fca6f1a1fc43f9d83e2928c11206">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#BDD7E3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1B2940" media="(prefers-color-scheme: dark)">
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
<link rel="preload" href="../schrift/gabarito-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="walda-merkt.css?v={CSS}">
</head>
<body>
<!--email_off-->
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="himmel">
<header class="huelle kopf">
<a class="marke" href="./"><img src="symbol.png" alt="" width="48" height="48">Walda merkt</a>
<nav aria-label="Hauptmenü"><a href="#spiele">Spiele</a><a href="#kosten">Gratis und Pro</a><a href="#fragen">Fragen</a><a href="../">Alle Apps</a></nav>
</header>
<main id="inhalt">
<section class="huelle start">
<div class="start-text">
<h1>Was stand noch auf der Liste?</h1>
<p class="lead">Walda ist ein vergesslicher Igel und braucht Ihre Hilfe. „Walda merkt“ ist eine App mit 17 ruhigen Merkspielen, ohne Werbung und ohne Abo.</p>
{start_hinweis()}
<p><a class="knopf{" hell" if PLAY else ""}" href="#probieren">Gleich hier ausprobieren</a></p>
</div>
{bild("szene", 1206, 1356, "Igel Walda und Rabe Memo sitzen am Tisch und spielen Karten. Zwei Karten zeigen einen Apfel, eine ist noch verdeckt.", False, "szene")}
</section>
</div>

<section class="probieren" id="probieren" aria-labelledby="t-probe"><div class="huelle">
<h2 id="t-probe">Probieren Sie es aus</h2>
<p class="einleitung">So beginnt das Spiel „Kassenband“.</p>
{spiel()}
<p class="spiel-ersatz">Ihr Browser kann das kleine Spiel leider nicht zeigen. In der App läuft es ab 23. Februar 2027.</p>
</div></section>

<section class="spiele" id="spiele" aria-labelledby="t-spiele"><div class="huelle">
<h2 id="t-spiele">17 Spiele zum Merken und Knobeln</h2>
{gruppen}</div></section>

<section class="einblick" aria-labelledby="t-einblick"><div class="huelle">
<h2 id="t-einblick">Jeden Tag ein bisschen, solange Sie mögen</h2>
<ul class="bilder">
<li>{bild("app-liste", 660, 1117, "App-Bildschirm: Merken Sie sich diese drei. Paprika, Erdbeere, Kürbis. Darunter der Knopf Gemerkt!")}<h3>Die Liste des Tages</h3><p>Merken Sie sich Waldas Liste und schauen Sie, was Sie am Ende noch wissen. Morgen gibt es eine andere.</p></li>
<li>{bild("app-schafe", 660, 1117, "App-Bildschirm: Im Spiel Waldas Schafe springt ein Schaf mit Herz im Fell über einen weißen Zaun.")}<h3>Von Leicht bis Meister</h3><p>Sechs Stufen je Spiel. Auf der Meisterstufe tauschen die Hennen ihre Nester, und das Rezept wird rückwärts gekocht.</p></li>
<li>{bild("app-reise", 660, 1117, "App-Bildschirm: Waldas Reise mit den Etappen 26 bis 30 auf einem gestrichelten Weg.")}<h3>Waldas Reise</h3><p>120 Etappen durch sechs Orte, vom Supermarkt bis zum Wintermarkt. Der Weg passt sich an Sie an.</p></li>
</ul>
</div></section>

<section class="gut" aria-labelledby="t-gut"><div class="huelle gut-raster">
{bild("memo", *masse("memo"), "Rabe Memo mit seiner Lupe", True, "memo")}
<div>
<h2 id="t-gut">So, wie es Ihnen guttut</h2>
<ul class="punkte">
<li><strong>Ihr Tempo.</strong> Vier Stufen von Ruhig bis Turbo, auch mitten im Spiel.</li>
<li><strong>Kein Verlieren.</strong> Fehler kosten nur Sterne, und Rabe Memo hilft weiter.</li>
<li><strong>Gut zu sehen und zu hören.</strong> Große Knöpfe, klare Bilder, und Walda liest Aufgaben auf Wunsch laut vor.</li>
<li><strong>Allein oder gemeinsam.</strong> Zu zweit an einem Gerät, miteinander oder gegeneinander.</li>
<li><strong>Ihre Daten bleiben bei Ihnen.</strong> Keine Anmeldung, der Spielstand bleibt auf Ihrem Gerät.</li>
</ul>
</div>
</div></section>

<section class="kosten" id="kosten" aria-labelledby="t-kosten"><div class="huelle">
<h2 id="t-kosten">Gratis spielen, einmal kaufen, kein Abo</h2>
<div class="zwei">
<div class="gratis"><h3>Gratis</h3><p class="preis">0 €</p><ul>
<li>Die Liste des Tages</li><li>Vier Spiele: Kassenband, Gartenbeet, Teich-Paare und Was fehlt?</li><li>Fünf weitere Spiele, jeden Tag einmal</li><li>Drei Stufen und zwei Orte</li><li>Die ersten 15 Etappen der Reise</li></ul></div>
<div class="pro"><h3>Walda merkt Pro</h3><p class="preis">9,99 € <span>einmalig</span></p><ul>
<li>Alle 17 Spiele, so oft Sie möchten</li><li>Alle sechs Stufen und alle sechs Orte</li><li>Alle 120 Etappen der Reise</li><li>Die Tagesrunde mit drei Spielen</li><li>Bis zu fünf Spieler, jeder mit eigenem Spielstand</li><li>Mehr Sachen für Waldas Zimmer und Garten</li></ul>
<p class="klein">In der Schweiz 8,00 CHF.</p></div>
</div>
</div></section>

<section class="fragen" id="fragen" aria-labelledby="t-fragen"><div class="huelle schmal">
<h2 id="t-fragen">Häufige Fragen</h2>
{fragen}
<p class="kontakt">Noch eine Frage? <a href="mailto:hallo@lupenapps.com?subject=Walda%20merkt">hallo@lupenapps.com</a></p>
</div></section>
</main>

<footer><div class="huelle">
<p>Walda merkt · Lupen-Apps, gemacht in Österreich</p>
<nav aria-label="Fußzeile"><a href="../">Alle Apps</a><a href="https://walda.lupenapps.com/">Walda</a><a href="datenschutz.html">Datenschutz</a><a href="../impressum.html">Impressum</a><a href="../barrierefreiheit.html">Barrierefreiheit</a></nav>
</div></footer>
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
