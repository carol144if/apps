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
CSS = 3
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
    return bild(n, *masse(n), lazy=False)  # sofort laden, sonst fehlen Bilder beim Umschalten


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
            fertig = ('<p>Alle vier gefunden. Walda kann einkaufen gehen!</p>'
                      '<button class="knopf" type="reset">Noch einmal spielen</button>')
        runden += f"""<div class="runde runde{i} anzahl{len(liste)}">
<div class="merken"><h2>Merken Sie sich diese {zahl}.</h2><ul>{zettel}</ul>
<label class="knopf"><input type="checkbox" class="gemerkt">Gemerkt!</label></div>
<div class="suchen"><h2>Was stand auf der Liste?</h2><p class="tipp">Tippen Sie {zahl} Dinge an.</p>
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
           "screenshot": [URL + f"bilder/app-{n}.webp" for n in ("reise",)],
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
    spiele = {i: (g, i, t, satz) for g, (_, l) in enumerate(GRUPPEN, 1) for i, t, satz in l}
    karten = "".join(f'<li class="g{g}">{bild("spiel-" + i, *masse("spiel-" + i))}<h3>{t}</h3><p>{satz}</p></li>'
                     for g, i, t, satz in [spiele[i] for i in REIHE])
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
<header class="leiste">
<a class="marke" href="./"><img src="symbol.png" alt="" width="40" height="40">Walda merkt</a>
<nav aria-label="Hauptmenü"><a class="breit" href="#spiele">Spiele</a><a class="breit" href="#kosten">Preis</a><a class="breit" href="#fragen">Fragen</a><a href="../">Alle Apps</a></nav>
</header>
<main id="inhalt">
<section class="start">
<div class="start-text">
<h1>Was stand noch auf der Liste?</h1>
<p class="lead">17 ruhige Merkspiele mit Walda, dem vergesslichen Igel. Ohne Werbung, ohne Abo.</p>
{start_hinweis()}
<p><a class="knopf{" hell" if PLAY else ""}" href="#probieren">Gleich ausprobieren</a></p>
</div>
{bild("szene-breit", 1809, 1179, "Igel Walda und Rabe Memo sitzen am Tisch und spielen Karten. Zwei Karten zeigen einen Apfel, eine ist noch verdeckt.", False, "szene")}
</section>

<section class="flaeche probieren" id="probieren" aria-label="Kleines Spiel zum Ausprobieren">
{spiel()}
<p class="spiel-ersatz">Ihr Browser kann das kleine Spiel leider nicht zeigen. In der App läuft es ab 23. Februar 2027.</p>
</section>

<section class="spiele" id="spiele" aria-labelledby="t-spiele">
<h2 id="t-spiele">17 Spiele zum Merken und Knobeln</h2>
<div class="reihe" role="region" tabindex="0" aria-label="Alle 17 Spiele, seitlich blättern"><ul>{karten}</ul></div>
</section>

<section class="flaeche reise" aria-labelledby="t-reise">
<div class="reise-text"><h2 id="t-reise">Jeden Tag ein Stück weiter</h2>
<p>120 Etappen, vom Supermarkt bis zum Wintermarkt. Und jeden Tag eine neue Liste.</p></div>
{bild("app-reise", 660, 1117, "App-Bildschirm: Waldas Reise mit den Etappen 26 bis 30 auf einem gestrichelten Weg.", klasse="schirm")}
</section>

<section class="ruhe" aria-labelledby="t-ruhe">
{bild("memo", *masse("memo"), "Rabe Memo mit seiner Lupe", True, "memo")}
<h2 id="t-ruhe">Verlieren kann man hier nicht.</h2>
<p>Sie wählen das Tempo, von Ruhig bis Turbo. Und wenn Sie nicht weiterwissen, hilft Rabe Memo.</p>
</section>

<section class="flaeche kosten" id="kosten" aria-labelledby="t-kosten">
<h2 id="t-kosten">Gratis spielen, solange Sie möchten.</h2>
<p>Wer alles möchte, zahlt einmal <strong>9,99 €</strong> für „Walda merkt Pro“, in der Schweiz 8,00 CHF. Ein Abo gibt es nicht.</p>
<details><summary>Was ist gratis, was ist Pro?</summary>
<h3>Gratis</h3><ul><li>Die Liste des Tages</li><li>Vier Spiele: Kassenband, Gartenbeet, Teich-Paare und Was fehlt?</li><li>Fünf weitere Spiele, jeden Tag einmal</li><li>Drei Stufen, zwei Orte und die ersten 15 Etappen</li></ul>
<h3>Walda merkt Pro</h3><ul><li>Alle 17 Spiele, so oft Sie möchten</li><li>Alle sechs Stufen, alle sechs Orte, alle 120 Etappen</li><li>Die Tagesrunde mit drei Spielen</li><li>Bis zu fünf Spieler, jeder mit eigenem Spielstand</li><li>Mehr Sachen für Waldas Zimmer und Garten</li></ul>
</details>
</section>

<section class="fragen" id="fragen" aria-labelledby="t-fragen">
<h2 id="t-fragen">Fragen?</h2>
{fragen}
<p class="kontakt">Noch eine? <a href="mailto:hallo@lupenapps.com?subject=Walda%20merkt">hallo@lupenapps.com</a></p>
</section>
</main>

<footer>
<p>Walda merkt · Lupen-Apps, gemacht in Österreich</p>
<nav aria-label="Fußzeile"><a href="../">Alle Apps</a><a href="https://walda.lupenapps.com/">Walda</a><a href="datenschutz.html">Datenschutz</a><a href="../impressum.html">Impressum</a><a href="../barrierefreiheit.html">Barrierefreiheit</a></nav>
</footer>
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
