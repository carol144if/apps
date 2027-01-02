"""Startseite, Presse und Datenschutz des Studios auf Deutsch und Englisch, dazu der Pressebereich für Word Loupe.

Caroline 2.1.2027: Die englische Webseite ist genau die deutsche, nur auf Englisch. Die Startseiten kommen deshalb aus
EINER Vorlage (studio_startseite, Texte in START_TEXT). Presse und Datenschutz gibt es je Sprache; gleicher_aufbau()
bricht ab, wenn eine Sprache einen Abschnitt hat, der in der anderen fehlt.

    python3 _werkzeug/en_seite.py
"""
import json
import os
import pathlib
import re

WURZEL = pathlib.Path(__file__).resolve().parent.parent
DOMAIN = "https://lupenapps.com"
TEILEN_DE = DOMAIN + "/bilder/teilen-lupenapps.jpg"  # Vorschaubild beim Teilen (1200 × 630), aus _werkzeug/teilen-bild.html
TEILEN_EN = DOMAIN + "/bilder/teilen-loupeapps.jpg"  # dasselbe auf Englisch, aus _werkzeug/teilen-bild-en.html


def json_ld(d):
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"


ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": "https://lupenapps.com/#organisation",
       "name": "Lupen-Apps", "alternateName": "Loupe Apps", "legalName": "Immografik e.U.",
       "url": "https://lupenapps.com/", "logo": "https://lupenapps.com/favicon.png", "email": "hallo@lupenapps.com",
       "address": {"@type": "PostalAddress", "addressCountry": "AT"},
       "founder": {"@type": "Person", "name": "Caroline Tomanik", "jobTitle": "App developer",
                   "url": "https://lupenapps.com/wordloupe/press/"}}

PFEIL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
LADEN = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 4v11m-5-5 5 5 5-5M5 20h14"/></svg>')


HELL_DUNKEL = """<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F4F7FB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F1A2A" media="(prefers-color-scheme: dark)">"""


def html_kopf(titel, beschreibung, url, hoch, bild, extra_daten=(), de=False, farben=HELL_DUNKEL, schrift=700,
              css="wordloupe/wordloupe.css?v=17", paar=None):
    """paar: (deutsche Adresse, englische Adresse), wenn es die Seite in beiden Sprachen gibt (hreflang)."""
    alt = "" if not paar else (f'<link rel="alternate" hreflang="de" href="{paar[0]}">\n'
                               f'<link rel="alternate" hreflang="en" href="{paar[1]}">\n')
    return f"""<!doctype html>
<html lang="{'de' if de else 'en'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="8ac6fca6f1a1fc43f9d83e2928c11206">
{farben}
<title>{titel}</title>
<meta name="description" content="{beschreibung}">
<link rel="canonical" href="{url}">
{alt}<meta property="og:type" content="website">
<meta property="og:site_name" content="Loupe Apps">
<meta property="og:locale" content="{'de_AT' if de else 'en_GB'}">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{beschreibung}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{bild}">
<meta name="twitter:card" content="summary_large_image">
{chr(10).join(json_ld(d) for d in (ORG, *extra_daten))}
<link rel="icon" href="{hoch}favicon.png?v=2" type="image/png">
<link rel="apple-touch-icon" href="{hoch}apple-touch-icon.png?v=2">
<link rel="preload" href="{hoch}schrift/hanken-{schrift}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{hoch}{css}">
"""


def kopf(titel, beschreibung, url, hoch, bild, extra_daten=(), aktiv="", de=False, paar=None, gruen=None):
    if de:
        start = f"{hoch}index.html"
        nav = [("Apps", f"{start}#apps"), ("Über uns", f"{start}#ueber-uns"), ("Presse", f"{hoch}presse/")]
    else:
        nav = [("Apps", f"{hoch}en/index.html#apps"), ("About", f"{hoch}en/index.html#about"),
               ("Press", f"{hoch}en/press/")]
    marke = f"{hoch}index.html" if de else f"{hoch}en/index.html"
    datei, name, breite = ("logo-lupenapps", "Lupen-Apps", 186) if de else ("logo-loupeapps", "Loupe Apps", 190)
    # L-Symbol und Schriftzug, im dunklen Modus weiß
    logo = (f'<a class="marke schriftzug" href="{marke}"><img class="zeichen" src="{hoch}favicon.png?v=2" alt="" width="40" height="40"><picture><source srcset="{hoch}bilder/{datei}-hell.svg" media="(prefers-color-scheme: dark)"><img src="{hoch}bilder/{datei}.svg" alt="{name}" width="{breite}" height="36"></picture></a>')
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if n == aktiv else ""}>{n}</a></li>' for n, h in nav)
    sprache = (f'<li><a href="{hoch}en/index.html" lang="en" hreflang="en">English</a></li>' if de
               else f'<li><a href="{hoch}index.html" lang="de" hreflang="de">Deutsch</a></li>')
    liste = f"<ul>{links}{sprache}</ul>"
    # am Handy hinter „Menü“ (ohne JavaScript, <details>), am Computer nebeneinander
    menue_wort, menue_name = ("Menü", "Hauptmenü") if de else ("Menu", "Main menu")
    menue = (f'<nav class="nur-breit" aria-label="{menue_name}">{liste}</nav>'
             f'<details class="menue nur-schmal"><summary>{menue_wort}</summary><nav aria-label="{menue_name}">{liste}</nav></details>')
    gruen = de if gruen is None else gruen
    return html_kopf(titel, beschreibung, url, hoch, bild, extra_daten, de, paar=paar) + f"""</head><body{' class="gruen"' if gruen else ''}>
<!--email_off-->
<a class="skip" href="#inhalt">{'Zum Inhalt springen' if de else 'Skip to content'}</a>
<header class="kopf"><div class="huelle">
{logo}
{menue}
</div></header>
"""


def fuss(hoch):
    return f"""<footer class="fuss"><div class="huelle">
<p>Loupe Apps · Caroline Tomanik, app developer from Austria.<br>Questions? <a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
<ul>
<li><a href="{hoch}wordloupe/">Word Loupe</a></li>
<li><a href="{hoch}wortlupe/">Wortlupe</a></li>
<li><a href="{hoch}zahlenlupe/">Zahlenlupe</a></li>
<li><a href="https://walda.lupenapps.com/">Walda</a></li>
<li><a href="{hoch}gaertnermond/">Gärtnermond</a></li>
<li><a href="{hoch}walda-merkt/">Walda merkt</a></li>
<li><a href="{hoch}en/press/">Press</a></li>
<li><a href="{hoch}en/legal.html">Legal notice</a></li>
<li><a href="{hoch}en/privacy.html">Privacy</a></li>
<li><a href="{hoch}en/accessibility.html">Accessibility</a></li>
<li><a href="{hoch}index.html" lang="de" hreflang="de">Deutsch</a></li>
</ul>
</div></footer>
<!--/email_off-->
</body></html>
"""


def deutscher_fuss(hoch):
    return f"""<footer class="fuss"><div class="huelle">
<p>Lupen-Apps · Caroline Tomanik, Entwicklerin aus Österreich.<br>Fragen? <a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
<ul>
<li><a href="{hoch}wortlupe/">Wortlupe</a></li>
<li><a href="{hoch}zahlenlupe/">Zahlenlupe</a></li>
<li><a href="https://walda.lupenapps.com/">Walda</a></li>
<li><a href="{hoch}gaertnermond/">Gärtnermond</a></li>
<li><a href="{hoch}walda-merkt/">Walda merkt</a></li>
<li><a href="{hoch}presse/">Presse</a></li>
<li><a href="{hoch}impressum.html">Impressum</a></li>
<li><a href="{hoch}datenschutz.html">Datenschutz</a></li>
<li><a href="{hoch}barrierefreiheit.html">Barrierefreiheit</a></li>
<li><a href="{hoch}en/index.html" lang="en" hreflang="en">English</a></li>
</ul>
</div></footer>
<!--/email_off-->
</body></html>
"""


# ---------------------------------------------------------------------------
# Store-Links je App auf der deutschen Startseite (Caroline 21.12.2026).
# Am Store-Start: STORE_LIVE = True, fehlende Links eintragen, neu bauen (en_seite.py, dann bauen.py).
# Walda ist schon jetzt vorbestellbar und zeigt deshalb immer die Knöpfe.
# ---------------------------------------------------------------------------
STORE_LIVE = True
STORE = {
    # name: (Google Play, App Store, schon vor dem Start verlinken?)
    "Wortlupe": ("https://play.google.com/store/apps/details?id=at.wortlupe.app", "", False),
    "Zahlenlupe": ("https://play.google.com/store/apps/details?id=at.zahlenlupe.app", "", False),
    "Walda": ("https://play.google.com/store/apps/details?id=at.walda.app", "https://apps.apple.com/app/id6844600222", True),
    "Gärtnermond": ("https://play.google.com/store/apps/details?id=at.gaertnermond.app", "https://apps.apple.com/app/id6842170813", False),
    # iPhone ab 5.1.2027: "https://apps.apple.com/app/id6841494961" eintragen und neu bauen.
    "Word Loupe": ("https://play.google.com/store/apps/details?id=at.wordloupe.app", "", False),
}


# Seiten des Studios in den Stores (alle Apps auf einen Blick): (Google Play, App Store). Gibt es erst nach dem Start.
# Google und Apple erlauben ihre Abzeichen nur mit Link in den Store, darum erscheinen sie erst mit STORE_LIVE und Link.
STORE_STUDIO = ("", "https://apps.apple.com/developer/id6840541669")


def start_abzeichen(de=True, hoch=""):
    """Offizielle Store-Abzeichen im Kopfbereich der Startseite (Caroline 29.12.2026: erst ab 1. Jänner 2027)."""
    vorschau = os.environ.get("STORE_VORSCHAU")   # nur für Vorschaubilder, wie in bauen.py
    if not ((STORE_LIVE and all(STORE_STUDIO)) or vorschau):   # erst mit beiden Studio-Links, sonst fehlt Android
        return ""
    teile = ""
    for link, dateien, alt in ((STORE_STUDIO[1], ("app-store-de.svg", "app-store-en.png") if de else ("app-store-en.svg", "app-store-en.png"),
                                "Laden im App Store" if de else "Download on the App Store"),
                               (STORE_STUDIO[0], ("google-play-de.png",) if de else ("google-play-en.png",),
                                "Jetzt bei Google Play" if de else "Get it on Google Play")):
        datei = next(d for d in dateien if (WURZEL / "bilder" / "store" / d).exists())
        if link or vorschau:
            teile += f'<a href="{link or "#"}"><img src="{hoch}bilder/store/{datei}" alt="{alt}" height="56"></a>'
    return f'\n<p class="abzeichen-reihe">{teile}</p>' if teile else ""


def store_liste(t):
    """Store-Links auf der Startseite: vor dem Start nur, was schon vorbestellbar ist, danach alle Apps mit eingetragenem Link."""
    zeilen = ""
    for a in START_APPS:
        name = a[0]
        if name not in STORE:
            continue
        play, appstore, vorab = STORE[name]
        if not (STORE_LIVE or vorab):
            continue
        links = (f'<a href="{appstore}"><span class="unsichtbar">{name} </span>{t["iphone"]}</a>' if appstore else "") + (
            f'<a href="{play}"><span class="unsichtbar">{name} </span>Android</a>' if play else "")
        if links:
            zeilen += f"<li><strong>{name}</strong>{links}</li>"
    text = t["laden_live"] if STORE_LIVE else t["laden_bald"]
    return f"<p>{text}</p><ul>{zeilen}</ul>"


# Karten beider Startseiten: (Name, was es ist (Deutsch, Englisch), Symbol, Link, Thema, (Bild, Breite, Höhe)). Neue App = eine Zeile mehr.
# „Walda merkt“ startet am 23. Februar 2027: dann „Bald: “ und „Soon: “ löschen und die App in STORE eintragen.
START_APPS = [
    ("Walda", ("Wohlbefinden", "Wellbeing"), "walda/symbol.png", "https://walda.lupenapps.com/", "wohl", ("bilder/start/karte-walda.webp?v=2", 417, 905)),
    ("Wortlupe", ("Wortsuche", "Word search"), "wortlupe/symbol.png", "wortlupe/", "raetsel", ("bilder/handy/wortlupe-spiel.webp", 900, 2116)),
    ("Zahlenlupe", ("Sudoku", "Sudoku"), "zahlenlupe/symbol.png", "zahlenlupe/", "raetsel", ("bilder/handy/zahlenlupe-start.webp", 900, 2116)),
    ("Gärtnermond", ("Gartenkalender", "Garden calendar"), "bilder/weitere/gaertnermond.png", "gaertnermond/", "garten",
     ("gaertnermond/bilder/handy/02_kalender.webp", 600, 1414)),
    ("Word Loupe", ("Auf Englisch", "In English"), "wordloupe/symbol.png", "wordloupe/", "raetsel", ("bilder/wordloupe-hell.webp", 540, 1282)),
    ("Walda merkt", ("Bald: Merkspiele", "Soon: memory games"), "walda-merkt/symbol.png", "walda-merkt/", "raetsel",
     ("bilder/start/karte-walda-merkt.webp", 670, 1458)),
]
START_THEMEN = [("alle", ("Alle", "All")), ("raetsel", ("Rätsel", "Puzzles")), ("wohl", ("Wohlfühlen", "Wellbeing")),
                ("garten", ("Garten", "Garden"))]  # Filter in startseite.css
# Schräge Wand im Kopfbereich, Bilder aus bilder/start/ganz/. Walda steht genau in der Mitte (Caroline 29.12.2026):
# mittlere Spalte drei Bilder, außen je vier, gut zu sehen sind außen nur das zweite und dritte.
START_WAND = [["mond-heute", "zahl-spiel"],
              ["merkt-zuhause", "wort-spiel", "walda-stimmung"],
              ["zahl-start", "walda-pause", "mond-kalender"],
              ["walda-garderobe", "merkt-nachbarn", "wort-start"],
              ["walda-heute", "merkt-kassenband"]]
# Breite und Höhe je Bild: ganze Bildschirme, nichts abgeschnitten (Caroline 30.12.2026)
WAND_MASS = {'walda-stimmung': (560, 1275), 'walda-heute': (417, 905), 'walda-pause': (417, 905), 'walda-garderobe': (417, 905), 'merkt-zuhause': (560, 1219), 'merkt-kassenband': (560, 1219), 'merkt-nachbarn': (560, 1219), 'mond-heute': (560, 1320), 'mond-kalender': (560, 1320), 'wort-start': (560, 1317), 'wort-spiel': (560, 1317), 'zahl-start': (560, 1317), 'zahl-spiel': (560, 1317)}


# Zu welcher App ein Bild gehört: erster Teil des Dateinamens
WAND_APP = {"walda": "Walda", "wort": "Wortlupe", "zahl": "Zahlenlupe", "mond": "Gärtnermond", "merkt": "Walda merkt"}
# Auf der englischen Seite steht in der Wand Word Loupe, wo auf der deutschen die Wortlupe steht: gleiche Ansicht, englisches Rätsel.
WAND_EN = {"wort-start": ("wordloupe/bilder/handy/start.webp", 540, 1273), "wort-spiel": ("bilder/wordloupe-hell.webp", 540, 1282)}


IPHONE = ["A new puzzle every day", "Large letters, easy to read", "No timer, share your result",
          "Text as big as you like", "Light or dark mode", "A picture for your album"]


def presse():
    url = DOMAIN + "/wordloupe/press/"
    besch = ("Word Loupe press kit: facts, texts, app icon, iPhone and iPad screenshots, preview video and a photo "
             "of developer Caroline Tomanik, free to use.")
    seite_daten = {"@context": "https://schema.org", "@type": "WebPage", "name": "Word Loupe press kit", "url": url,
                   "inLanguage": "en", "dateModified": "2026-12-17", "publisher": {"@id": "https://lupenapps.com/#organisation"},
                   "about": {"@type": "MobileApplication", "name": "Word Loupe", "url": DOMAIN + "/wordloupe/"}}
    def galerie(art, b, h):
        return "".join(f'<li><a href="images/word-loupe-{art}-{i}.jpg" download><img src="preview/{art}-{i}.webp" '
                       f'alt="{t}" width="{b}" height="{h}" loading="lazy"></a></li>' for i, t in enumerate(IPHONE, 1))
    fakten = [
        ("App", "Word Loupe: Word Search"),
        ("What it is", "A calm daily word search in large print. Tap the first and the last letter of a word to find it."),
        ("Developer", "Caroline Tomanik, Loupe Apps (Lupen-Apps), Austria"),
        ("Platforms", "iPhone, iPad, Android phones and tablets, foldable phones"),
        ("Launch", "Google Play: 1 January 2027, App Store: 5 January 2027, worldwide"),
        ("Language", "International English"),
        ("Price", "Free with ads. A one-time purchase removes the ads and allows offline play. No subscription."),
        ("Highlights", "New puzzle every day, text up to Huge, no timer, home screen widget, holiday puzzles by country, "
                       "Game Center achievements, iPad and foldable layouts"),
        ("Privacy", "No account, no sign-in. Progress stays on the device."),
        ("Accessibility", "Follows the phone’s text size, dark mode, VoiceOver and TalkBack, never colour alone"),
    ]
    fakten_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in fakten)
    inhalt = kopf("Press Kit | Word Loupe: Large Print Word Search", besch, url, "../../",
                  DOMAIN + "/wordloupe/bilder/teilen.png", (seite_daten,)) + f"""
<main id="inhalt"><div class="huelle presse">
<section class="presse-kopf" aria-labelledby="titel">
<h1 id="titel">Word Loupe press kit</h1>
<p class="einstieg">Everything about Word Loupe at a glance. You may use all texts, photos, images and the video freely for coverage of Word Loupe.</p>
<p><a class="knopf" href="word-loupe-press-kit.zip" download>{LADEN}Download everything (ZIP, 4 MB)</a></p>
</section>

<section class="presse-block" aria-labelledby="fakten"><h2 id="fakten">Facts</h2>
<dl class="fakten">{fakten_html}</dl>
<p class="leise">Web: <a href="../">lupenapps.com/wordloupe</a></p>
</section>

<section class="presse-block" aria-labelledby="ueber"><h2 id="ueber">About Word Loupe</h2>
<p>Word Loupe is a word search app for people who love puzzles but not small print. Every day there is a new puzzle with big, clear letters and a friendly theme, the same for everyone. There is no timer and no pressure, and words are found with two simple taps instead of dragging across the screen.</p>
<p>Through the year, Word Loupe brings extra puzzles for special days, matched to the player’s country: an Advent calendar, an Easter egg hunt, puzzles to solve with the grandchildren on Mother’s Day, Father’s Day and Grandparents Day, and holidays such as Thanksgiving, Canada Day and Bonfire Night.</p>
<p>Word Loupe is the English sister of Wortlupe, a large print word search for German speakers by the same developer.</p>
</section>

<section class="presse-block entwicklerin" aria-labelledby="caroline">
<figure><a href="caroline-tomanik.jpg" download><img src="preview/caroline-tomanik.webp" alt="Caroline Tomanik, developer of Word Loupe" width="480" height="480" loading="lazy"></a><figcaption class="leise">Click to download the photo</figcaption></figure>
<div><h2 id="caroline">The developer</h2>
<p>Word Loupe is made by Caroline Tomanik, an independent app developer from Austria. Under the name Loupe Apps she makes calm apps in large print, mainly for people aged 50 and over, and for everyone who wants an app that is simply easy to read.</p>
<p>Accessibility comes first: text up to 200 %, dark mode, increased contrast, reduced motion and never colour alone. Privacy matters just as much: no account, and progress stays on the device.</p>
</div></section>

<section class="presse-block" aria-labelledby="symbol"><h2 id="symbol">App icon</h2>
<p><a class="symbol-bild" href="word-loupe-icon-1024.png" download><img src="preview/icon.webp" alt="The Word Loupe app icon: a magnifying glass over the letters ABC" width="240" height="240" loading="lazy"></a></p>
<p class="leise">PNG, 1024 × 1024 pixels</p>
</section>

<section class="presse-block" aria-labelledby="video"><h2 id="video">Preview video</h2>
<p><a href="../vorschau.mp4" download>Download the preview video</a> <span class="leise">(MP4, 18 seconds, no sound)</span></p>
</section>

<section class="presse-block" aria-labelledby="bilder-iphone"><h2 id="bilder-iphone">Screenshots iPhone</h2>
<p class="leise">Click to download. JPG, 1320 × 2868 pixels.</p>
<ul class="presse-galerie hoch">{galerie("iphone", 360, 782)}</ul>
</section>

<section class="presse-block" aria-labelledby="bilder-ipad"><h2 id="bilder-ipad">Screenshots iPad</h2>
<p class="leise">Click to download. JPG, 2064 × 2752 pixels.</p>
<ul class="presse-galerie hoch ipad">{galerie("ipad", 560, 747)}</ul>
</section>

<section class="presse-block" aria-labelledby="kontakt"><h2 id="kontakt">Contact</h2>
<p>Caroline Tomanik<br><a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
</section>
</div></main>
""" + fuss("../../")
    (WURZEL / "wordloupe" / "press" / "index.html").write_text(inhalt, encoding="utf-8")



# Echte Stimmen aus den Stores oder von Testerinnen: (Zitat, Name/Herkunft, App). Leer = Abschnitt wird nicht gezeigt.
STIMMEN = []


def stimmen_html():
    if not STIMMEN:
        return ""
    lis = "".join(f'<li><blockquote><p>„{z}“</p></blockquote><p class="leise">{wer} · {app}</p></li>'
                  for z, wer, app in STIMMEN)
    return f"""<section class="abschnitt" aria-labelledby="titel-stimmen"><div class="huelle">
<h2 id="titel-stimmen">Das sagen unsere Nutzerinnen und Nutzer</h2>
<ul class="stimmen">{lis}</ul>
</div></section>"""


# ---------------------------------------------------------------------------
# Zentrale Presseseite (lupenapps.com/presse/) für das Studio und alle Apps.
# ---------------------------------------------------------------------------
PRESSE_KURZ = ("Lupen-Apps ist das unabhängige App-Studio der österreichischen Entwicklerin Caroline Tomanik. "
               "Es macht ruhige Apps in großer Schrift, vor allem für Menschen ab 50: die Rätsel-Apps Wortlupe, "
               "Zahlenlupe und Word Loupe, den Begleiter Walda und den Gartenkalender Gärtnermond. "
               "Alle Apps erscheinen im Jänner 2027 für iPhone, iPad und Android.")
PRESSE_LANG = [
    "Viele Apps sind schwer zu lesen und voller Druck: kleine Schrift, Zeitlimits, blinkende Werbung und Konten, "
    "die man anlegen muss. Lupen-Apps geht den anderen Weg. Die Apps des österreichischen Studios haben große "
    "Buchstaben, starke Kontraste und große Tasten, folgen der Schriftgröße des Handys und funktionieren mit "
    "VoiceOver und TalkBack. Es gibt keinen Zeitdruck und keine Anmeldung, und was man in den Apps tut, bleibt auf dem Gerät.",
    "Zum Start im Jänner 2027 gehören fünf Apps dazu: Wortlupe (Wortsuche) und Zahlenlupe (Sudoku) bringen jeden Tag "
    "ein neues Rätsel, Word Loupe ist die englische Schwester der Wortlupe. Walda ist ein kleiner Igel für gute und "
    "schwere Tage, mit Stimmungstagebuch, kleinen Zielen und Abendfragen. Gärtnermond sagt jeden Morgen, was im Garten "
    "oder auf dem Balkon zu tun ist. Alle Apps sind kostenlos nutzbar. Bei den Rätsel-Apps entfernt ein einmaliger "
    "Kauf die Werbung, Walda bietet ein freiwilliges Abo.",
    "Hinter Lupen-Apps steht Caroline Tomanik, Entwicklerin aus Österreich. Das Studio gehört zur Immografik e.U.",
]

PRESSE_APPS = [
    ("Walda", "walda/symbol.png", "Igel-Begleiter: Stimmungstagebuch, kleine Ziele, Abendfragen",
     "Deutsch · DE, AT, CH · Start 1. Jänner 2027", "https://walda.lupenapps.com/presse/", "Pressebereich Walda", ""),
    ("Gärtnermond", "bilder/weitere/gaertnermond.png", "Garten- und Mondkalender mit Frostwarnung",
     "Deutsch · DE, AT, CH, LU · Start Jänner 2027", "gaertnermond/presse/", "Pressebereich Gärtnermond", ""),
    ("Word Loupe", "wordloupe/symbol.png", "Tägliche Wortsuche in großer Schrift, auf Englisch",
     "Englisch · weltweit · Android seit 1. Jänner, iPhone ab 5. Jänner 2027", "wordloupe/press/", "Press kit Word Loupe", "en"),
    ("Wortlupe", "wortlupe/symbol.png", "Tägliche Wortsuche in großer Schrift",
     "Deutsch · Start 1. Jänner 2027", "wortlupe/", "Zur App-Seite", ""),
    ("Zahlenlupe", "zahlenlupe/symbol.png", "Tägliches Sudoku mit großen Zahlen und Tasten",
     "Deutsch · Start Jänner 2027", "zahlenlupe/", "Zur App-Seite", ""),
]


def presse_zip(de=True):
    """Studio-Paket: Foto, Texte, App-Symbole in 1024 px. Feste Zeitstempel, damit sich die Datei nur bei echten Änderungen ändert."""
    import zipfile
    if de:
        ziel = WURZEL / "presse" / "lupen-apps-presse.zip"
        textdatei, ordner = "pressetexte-lupen-apps.txt", "app-symbole"
        text = ("Lupen-Apps – Pressetexte\n\nKurz:\n" + PRESSE_KURZ + "\n\nLang:\n" + "\n\n".join(PRESSE_LANG)
                + "\n\nKontakt: Caroline Tomanik, hallo@lupenapps.com\nWeb: https://lupenapps.com/presse/\n"
                "Alle Texte und Bilder dürfen für Berichte über Lupen-Apps frei verwendet werden.\n")
    else:
        ziel = WURZEL / "en" / "press" / "loupe-apps-press-kit.zip"
        textdatei, ordner = "press-texts-loupe-apps.txt", "app-icons"
        text = ("Loupe Apps – press texts\n\nShort:\n" + PRESS_SHORT + "\n\nLong:\n" + "\n\n".join(PRESS_LONG)
                + "\n\nContact: Caroline Tomanik, hallo@lupenapps.com\nWeb: https://lupenapps.com/en/press/\n"
                "All texts and images may be used freely for coverage of Loupe Apps.\n")
    dateien = [("caroline-tomanik.jpg", "wordloupe/press/caroline-tomanik.jpg"),
               (ordner + "/walda-1024.png", "walda/presse/walda-icon-1024.png"),
               (ordner + "/gaertnermond-1024.png", "gaertnermond/presse/gaertnermond-icon-1024.png"),
               (ordner + "/word-loupe-1024.png", "wordloupe/press/word-loupe-icon-1024.png")]
    with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as z:
        def rein(name, daten):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 21, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, daten)
        rein(textdatei, text.encode("utf-8"))
        for name, quelle in dateien:
            rein(name, (WURZEL / quelle).read_bytes())
    return max(1, round(ziel.stat().st_size / 1_000_000))


# ---------------------------------------------------------------------------
# Datenschutz für die Webseite lupenapps.com (die Apps haben eigene Erklärungen).
# ---------------------------------------------------------------------------
APP_DATENSCHUTZ = [("Wortlupe", "wortlupe/datenschutz.html"), ("Zahlenlupe", "zahlenlupe/datenschutz.html"),
                   ("Walda", "walda/datenschutz.html"), ("Gärtnermond", "gaertnermond/datenschutz.html"),
                   ("Word Loupe", "wordloupe/privacy.html")]


def deutscher_datenschutz():
    url = DOMAIN + "/datenschutz"
    besch = "Datenschutzerklärung der Webseite lupenapps.com: welche Daten beim Besuch verarbeitet werden und welche Rechte Sie haben."
    links = "".join(f'<li><a href="{l}"{" lang=\"en\"" if n == "Word Loupe" else ""}>{n}</a></li>'
                    for n, l in APP_DATENSCHUTZ if (WURZEL / l).exists())
    inhalt = kopf("Datenschutz | Lupen-Apps", besch, url, "", TEILEN_DE, (), de=True, paar=(url, DOMAIN + "/en/privacy")) + f"""
<main id="inhalt"><div class="huelle presse">
<section class="presse-kopf" aria-labelledby="titel">
<h1 id="titel">Datenschutz</h1>
<p class="einstieg">Diese Erklärung gilt für die Webseite lupenapps.com. Für die Apps gibt es eigene Datenschutzerklärungen, die Links stehen unten.</p>
</section>
<section class="presse-block" aria-labelledby="d1"><h2 id="d1">1. Wer verantwortlich ist</h2>
<p>Caroline Tomanik, Immografik e.U., Österreich. Die vollständige Anschrift steht im <a href="impressum.html">Impressum</a>. E-Mail: <a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
</section>
<section class="presse-block" aria-labelledby="d2"><h2 id="d2">2. Hosting</h2>
<p>Die Webseite liegt bei Cloudflare Pages (Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA). Beim Aufruf verarbeitet Cloudflare technisch nötige Daten wie Ihre IP-Adresse, um die Seite auszuliefern und vor Angriffen zu schützen (Art. 6 Abs. 1 lit. f DSGVO). Cloudflare ist nach dem EU-US Data Privacy Framework zertifiziert. Mehr in <a href="https://www.cloudflare.com/de-de/privacypolicy/">Cloudflares Datenschutzerklärung</a>.</p>
</section>
<section class="presse-block" aria-labelledby="d3"><h2 id="d3">3. Besucherstatistik</h2>
<p>Wir nutzen Cloudflare Web Analytics, um zu sehen, wie viele Menschen welche Seiten aufrufen. Dafür lädt die Seite ein kleines Skript von Cloudflare. Es setzt keine Cookies, speichert nichts auf Ihrem Gerät und erstellt keine Profile. Ausgewertet werden nur zusammengefasste Angaben wie aufgerufene Seite, verweisende Seite, Browser, Gerätetyp, Land und Ladezeit (Art. 6 Abs. 1 lit. f DSGVO, unser Interesse: die Seite verbessern).</p>
</section>
<section class="presse-block" aria-labelledby="d4"><h2 id="d4">4. Keine Cookies, keine Werbung, keine fremden Schriften</h2>
<p>Die Webseite setzt keine Cookies, zeigt keine Werbung und lädt Schriften von unserem eigenen Server. Es gibt kein Kontaktformular und kein Konto.</p>
</section>
<section class="presse-block" aria-labelledby="d5"><h2 id="d5">5. Wenn Sie uns schreiben</h2>
<p>Schreiben Sie an hallo@lupenapps.com, verwenden wir Ihre Nachricht und Adresse nur, um zu antworten (Art. 6 Abs. 1 lit. b und f DSGVO), und löschen sie, wenn sie nicht mehr gebraucht wird.</p>
</section>
<section class="presse-block" aria-labelledby="d6"><h2 id="d6">6. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung, Datenübertragbarkeit und Widerspruch. Schreiben Sie dazu an hallo@lupenapps.com. Sie können sich auch bei der Österreichischen Datenschutzbehörde beschweren (<a href="https://www.dsb.gv.at/">dsb.gv.at</a>).</p>
</section>
<section class="presse-block" aria-labelledby="d7"><h2 id="d7">7. Datenschutz in den Apps</h2>
<ul>{links}</ul>
<p class="leise">Stand: 21. Dezember 2026</p>
</section>
</div></main>
""" + deutscher_fuss("")
    (WURZEL / "datenschutz.html").write_text(inhalt, encoding="utf-8")


def deutsche_presse():
    (WURZEL / "presse").mkdir(exist_ok=True)
    mb = presse_zip()
    url = DOMAIN + "/presse/"
    besch = ("Pressebereich von Lupen-Apps: Fakten zum Studio, fertige Pressetexte, Foto der Entwicklerin Caroline "
             "Tomanik und alle Apps auf einen Blick, frei verwendbar.")
    seite_daten = {"@context": "https://schema.org", "@type": "WebPage", "name": "Presse | Lupen-Apps", "url": url,
                   "inLanguage": "de", "dateModified": "2026-12-21", "about": {"@id": "https://lupenapps.com/#organisation"},
                   "publisher": {"@id": "https://lupenapps.com/#organisation"}}
    fakten = [
        ("Name", "Lupen-Apps (englisch: Loupe Apps)"),
        ("Was wir machen", "Ruhige Apps in großer Schrift: Rätsel, ein Begleiter für jeden Tag und ein Gartenkalender"),
        ("Für wen", "Vor allem Menschen ab 50 und alle, die große Schrift schätzen"),
        ("Gegründet von", "Caroline Tomanik, Entwicklerin"),
        ("Sitz", "Österreich, gehört zur Immografik e.U."),
        ("Apps", "Wortlupe, Zahlenlupe, Word Loupe, Walda, Gärtnermond"),
        ("Plattformen", "iPhone, iPad und Android"),
        ("Start", "Jänner 2027 bei Google Play und im App Store"),
        ("Preise", "Alle Apps kostenlos nutzbar. Rätsel-Apps: einmaliger Kauf ohne Werbung. Walda: freiwilliges Abo Walda Plus."),
        ("Grundsätze", "Kein Konto, Daten bleiben auf dem Gerät, kein Zeitdruck, große Schrift und starke Kontraste"),
    ]
    fakten_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in fakten)
    apps_html = "".join(
        f'<li class="app-karte"><img src="../{sym}" alt="" width="72" height="72"><div><h3>{n}</h3>'
        f'<p>{t}</p><p class="leise">{info}</p><p><a href="{l if l.startswith("http") else "../" + l}"'
        f'{" lang=\"en\" hreflang=\"en\"" if spr else ""}>{lt}</a></p></div></li>'
        for n, sym, t, info, l, lt, spr in PRESSE_APPS)
    lang_html = "".join(f"<p>{a}</p>" for a in PRESSE_LANG)
    inhalt = kopf("Presse | Lupen-Apps: ruhige Apps in großer Schrift", besch, url, "../",
                  TEILEN_DE, (seite_daten,), aktiv="Presse", de=True, paar=(url, DOMAIN + "/en/press/")) + f"""
<main id="inhalt"><div class="huelle presse">
<section class="presse-kopf" aria-labelledby="titel">
<p class="abzeichen">Für Presse, Blogs und Partner</p>
<h1 id="titel">Presse</h1>
<p class="einstieg">Alles über Lupen-Apps auf einen Blick: Fakten, fertige Texte, ein Foto der Entwicklerin und die Pressebereiche der einzelnen Apps. Sie dürfen alles frei für Berichte verwenden.</p>
<p><a class="knopf" href="lupen-apps-presse.zip" download>{LADEN}Alles herunterladen (ZIP, {mb} MB)</a></p>
</section>

<section class="presse-block" aria-labelledby="fakten"><h2 id="fakten">Fakten</h2>
<dl class="fakten">{fakten_html}</dl>
</section>

<section class="presse-block" aria-labelledby="texte"><h2 id="texte">Pressetexte zum Übernehmen</h2>
<h3>Kurz (ein Absatz)</h3>
<div class="textbox"><p>{PRESSE_KURZ}</p></div>
<h3>Lang</h3>
<div class="textbox">{lang_html}</div>
</section>

<section class="presse-block" aria-labelledby="apps-presse"><h2 id="apps-presse">Die Apps</h2>
<p>Zu Walda, Gärtnermond und Word Loupe gibt es eigene Pressebereiche mit Bildern in Druckqualität. Bilder zu Wortlupe und Zahlenlupe schicken wir gerne auf Anfrage.</p>
<ul class="app-karten">{apps_html}</ul>
</section>

<section class="presse-block entwicklerin" aria-labelledby="caroline">
<figure><a href="../wordloupe/press/caroline-tomanik.jpg" download><img src="../wordloupe/press/preview/caroline-tomanik.webp" alt="Porträt von Caroline Tomanik, schwarz-weiß" width="480" height="480" loading="lazy"></a><figcaption class="leise">Foto zum Herunterladen anklicken</figcaption></figure>
<div><h2 id="caroline">Die Entwicklerin</h2>
<p>Caroline Tomanik ist unabhängige App-Entwicklerin aus Österreich. Unter dem Namen Lupen-Apps entwickelt sie ruhige, gut lesbare Apps, vor allem für Menschen ab 50, und für alle, die eine App wollen, die einfach gut zu lesen ist.</p>
<p>Barrierefreiheit steht an erster Stelle: große Schrift, dunkle Ansicht, erhöhter Kontrast, weniger Bewegung und nie nur Farbe. Genauso wichtig ist der Datenschutz: kein Konto, und alles bleibt auf dem Gerät.</p>
</div></section>

<section class="presse-block" aria-labelledby="kontakt"><h2 id="kontakt">Kontakt</h2>
<p>Caroline Tomanik<br><a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
<p class="leise">Interviews, Testzugänge und weitere Bilder gerne auf Anfrage. English: <a href="../en/press/" lang="en" hreflang="en">press kit in English</a>.</p>
</section>
</div></main>
""" + deutscher_fuss("../")
    (WURZEL / "presse" / "index.html").write_text(inhalt, encoding="utf-8")



# ---------------------------------------------------------------------------
# Englische Studio-Presse (/en/press/) und Datenschutz der Webseite (/en/privacy): Übersetzung der deutschen Seiten oben.
# Wer oben etwas ändert, ändert es auch hier.
# ---------------------------------------------------------------------------
PRESS_SHORT = ("Loupe Apps is the independent app studio of Austrian developer Caroline Tomanik. "
               "It makes calm apps in large print, mainly for people aged 50 and over: the puzzle apps Wortlupe, "
               "Zahlenlupe and Word Loupe, the companion Walda and the garden calendar Gärtnermond. "
               "All apps launch in January 2027 for iPhone, iPad and Android.")
PRESS_LONG = [
    "Many apps are hard to read and full of pressure: small print, time limits, flashing ads and accounts you have to "
    "create. Loupe Apps goes the other way. The apps of this Austrian studio have big letters, strong contrast and large "
    "buttons, follow the text size of the phone and work with VoiceOver and TalkBack. There is no time pressure and no "
    "sign-in, and what you do in the apps stays on your device.",
    "Five apps are part of the launch in January 2027: Wortlupe (word search) and Zahlenlupe (Sudoku) bring a new puzzle "
    "every day, and Word Loupe is the English sister of Wortlupe. Walda is a little hedgehog for good days and hard days, "
    "with a mood journal, small goals and evening questions. Gärtnermond tells you every morning what to do in the garden "
    "or on the balcony. Word Loupe is in English, the other apps are in German. All apps can be used for free. In the "
    "puzzle apps a one-time purchase removes the ads, and Walda offers an optional subscription.",
    "Behind Loupe Apps is Caroline Tomanik, a developer from Austria. The studio is part of Immografik e.U.",
]

PRESS_APPS = [
    ("Walda", "walda/symbol.png", "Hedgehog companion: mood journal, small goals, evening questions",
     "German · DE, AT, CH · launch 1 January 2027", "https://walda.lupenapps.com/presse/#english", "Walda press kit", ""),
    ("Gärtnermond", "bilder/weitere/gaertnermond.png", "Garden and moon calendar with frost warnings",
     "German · DE, AT, CH, LU · launch January 2027", "gaertnermond/presse/#english", "Gärtnermond press kit", ""),
    ("Word Loupe", "wordloupe/symbol.png", "Daily word search in large print, in English",
     "English · worldwide · Android since 1 January, iPhone from 5 January 2027", "wordloupe/press/", "Word Loupe press kit", ""),
    ("Wortlupe", "wortlupe/symbol.png", "Daily word search in large print",
     "German · launch 1 January 2027", "wortlupe/", "Go to the app page", "de"),
    ("Zahlenlupe", "zahlenlupe/symbol.png", "Daily Sudoku with big numbers and keys",
     "German · launch January 2027", "zahlenlupe/", "Go to the app page", "de"),
]


def englischer_datenschutz():
    url = DOMAIN + "/en/privacy"
    besch = "Privacy policy of the website lupenapps.com: which data is processed when you visit and which rights you have."
    links = "".join(f'<li><a href="../{l}"{"" if n == "Word Loupe" else " lang=\"de\""}>{n}</a></li>'
                    for n, l in APP_DATENSCHUTZ if (WURZEL / l).exists())
    inhalt = kopf("Privacy | Loupe Apps", besch, url, "../", TEILEN_EN, (), gruen=True,
                  paar=(DOMAIN + "/datenschutz", url)) + f"""
<main id="inhalt"><div class="huelle presse">
<section class="presse-kopf" aria-labelledby="titel">
<h1 id="titel">Privacy</h1>
<p class="einstieg">This policy covers the website lupenapps.com. The apps have their own privacy policies, linked below.</p>
</section>
<section class="presse-block" aria-labelledby="d1"><h2 id="d1">1. Who is responsible</h2>
<p>Caroline Tomanik, Immografik e.U., Austria. You will find the full address in the <a href="legal.html">legal notice</a>. Email: <a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
</section>
<section class="presse-block" aria-labelledby="d2"><h2 id="d2">2. Hosting</h2>
<p>The website is hosted by Cloudflare Pages (Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA). When you visit, Cloudflare processes technically necessary data such as your IP address to deliver the page and protect it from attacks (Art. 6(1)(f) GDPR). Cloudflare is certified under the EU-US Data Privacy Framework. More in <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare’s privacy policy</a>.</p>
</section>
<section class="presse-block" aria-labelledby="d3"><h2 id="d3">3. Visitor statistics</h2>
<p>We use Cloudflare Web Analytics to see how many people visit which pages. For this, the page loads a small script from Cloudflare. It sets no cookies, stores nothing on your device and creates no profiles. Only aggregated data is evaluated, such as page visited, referring page, browser, device type, country and loading time (Art. 6(1)(f) GDPR, our interest: improving the website).</p>
</section>
<section class="presse-block" aria-labelledby="d4"><h2 id="d4">4. No cookies, no ads, no third-party fonts</h2>
<p>The website sets no cookies, shows no ads and loads its fonts from our own server. There is no contact form and no account.</p>
</section>
<section class="presse-block" aria-labelledby="d5"><h2 id="d5">5. When you write to us</h2>
<p>If you write to hallo@lupenapps.com, we use your message and address only to reply (Art. 6(1)(b) and (f) GDPR) and delete them when they are no longer needed.</p>
</section>
<section class="presse-block" aria-labelledby="d6"><h2 id="d6">6. Your rights</h2>
<p>You have the right to access, rectification, erasure, restriction, data portability and objection. To use these rights, write to hallo@lupenapps.com. You can also lodge a complaint with the Austrian Data Protection Authority (<a href="https://www.dsb.gv.at/">dsb.gv.at</a>).</p>
</section>
<section class="presse-block" aria-labelledby="d7"><h2 id="d7">7. Privacy in the apps</h2>
<ul>{links}</ul>
<p class="leise">Last updated: 21 December 2026</p>
</section>
</div></main>
""" + fuss("../")
    (WURZEL / "en" / "privacy.html").write_text(inhalt, encoding="utf-8")


def englische_presse():
    (WURZEL / "en" / "press").mkdir(exist_ok=True)
    mb = presse_zip(de=False)
    url = DOMAIN + "/en/press/"
    besch = ("Press area of Loupe Apps: facts about the studio, ready-to-use press texts, a photo of developer Caroline "
             "Tomanik and all apps at a glance, free to use.")
    seite_daten = {"@context": "https://schema.org", "@type": "WebPage", "name": "Press | Loupe Apps", "url": url,
                   "inLanguage": "en", "dateModified": "2027-01-02", "about": {"@id": "https://lupenapps.com/#organisation"},
                   "publisher": {"@id": "https://lupenapps.com/#organisation"}}
    fakten = [
        ("Name", "Loupe Apps (in German: Lupen-Apps)"),
        ("What we do", "Calm apps in large print: puzzles, a companion for every day and a garden calendar"),
        ("For whom", "Mainly people aged 50 and over, and everyone who likes large print"),
        ("Founded by", "Caroline Tomanik, developer"),
        ("Based in", "Austria, part of Immografik e.U."),
        ("Apps", "Wortlupe, Zahlenlupe, Word Loupe, Walda, Gärtnermond"),
        ("Platforms", "iPhone, iPad and Android"),
        ("Launch", "January 2027 on Google Play and the App Store"),
        ("Prices", "All apps can be used for free. Puzzle apps: one-time purchase removes the ads. Walda: optional subscription Walda Plus."),
        ("Principles", "No account, data stays on the device, no time pressure, large print and strong contrast"),
    ]
    fakten_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in fakten)
    apps_html = "".join(
        f'<li class="app-karte"><img src="../../{sym}" alt="" width="72" height="72"><div><h3>{n}</h3>'
        f'<p>{t}</p><p class="leise">{info}</p><p><a href="{l if l.startswith("http") else "../../" + l}"'
        f'{" hreflang=\"de\"" if spr else ""}>{lt}</a></p></div></li>'
        for n, sym, t, info, l, lt, spr in PRESS_APPS)
    lang_html = "".join(f"<p>{a}</p>" for a in PRESS_LONG)
    inhalt = kopf("Press | Loupe Apps: Calm Apps in Large Print", besch, url, "../../",
                  TEILEN_EN, (seite_daten,), aktiv="Press", gruen=True, paar=(DOMAIN + "/presse/", url)) + f"""
<main id="inhalt"><div class="huelle presse">
<section class="presse-kopf" aria-labelledby="titel">
<p class="abzeichen">For press, blogs and partners</p>
<h1 id="titel">Press</h1>
<p class="einstieg">Everything about Loupe Apps at a glance: facts, ready-to-use texts, a photo of the developer and the press kits of the individual apps. You may use everything freely for coverage.</p>
<p><a class="knopf" href="loupe-apps-press-kit.zip" download>{LADEN}Download everything (ZIP, {mb} MB)</a></p>
</section>

<section class="presse-block" aria-labelledby="fakten"><h2 id="fakten">Facts</h2>
<dl class="fakten">{fakten_html}</dl>
</section>

<section class="presse-block" aria-labelledby="texte"><h2 id="texte">Press texts to use</h2>
<h3>Short (one paragraph)</h3>
<div class="textbox"><p>{PRESS_SHORT}</p></div>
<h3>Long</h3>
<div class="textbox">{lang_html}</div>
</section>

<section class="presse-block" aria-labelledby="apps-presse"><h2 id="apps-presse">The apps</h2>
<p>Walda, Gärtnermond and Word Loupe have their own press kits with images in print quality. We are happy to send images of Wortlupe and Zahlenlupe on request.</p>
<ul class="app-karten">{apps_html}</ul>
</section>

<section class="presse-block entwicklerin" aria-labelledby="caroline">
<figure><a href="../../wordloupe/press/caroline-tomanik.jpg" download><img src="../../wordloupe/press/preview/caroline-tomanik.webp" alt="Portrait of Caroline Tomanik, black and white" width="480" height="480" loading="lazy"></a><figcaption class="leise">Click the photo to download it</figcaption></figure>
<div><h2 id="caroline">The developer</h2>
<p>Caroline Tomanik is an independent app developer from Austria. Under the name Loupe Apps she makes calm, readable apps, mainly for people aged 50 and over, and for everyone who wants an app that is simply easy to read.</p>
<p>Accessibility comes first: large print, dark mode, increased contrast, reduced motion and never colour alone. Privacy matters just as much: no account, and everything stays on the device.</p>
</div></section>

<section class="presse-block" aria-labelledby="kontakt"><h2 id="kontakt">Contact</h2>
<p>Caroline Tomanik<br><a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
<p class="leise">Interviews, test access and more images are available on request. Deutsch: <a href="../../presse/" lang="de" hreflang="de">Pressebereich auf Deutsch</a>.</p>
</section>
</div></main>
""" + fuss("../../")
    (WURZEL / "en" / "press" / "index.html").write_text(inhalt, encoding="utf-8")


# ---------------------------------------------------------------------------
# Startseite, Deutsch (/) und Englisch (/en/) – Caroline 29.12.2026: wie ein App-Studio, alles in Flieder. Aussehen: startseite.css.
# Jeder Text steht hier in beiden Sprachen, der Aufbau darunter ist für beide derselbe.
# ---------------------------------------------------------------------------
START_TEXT = {
    "de": dict(
        pfad="index.html", url="/", hoch="", teilen=TEILEN_DE, name="Lupen-Apps", anders="Loupe Apps",
        titel="Lupen-Apps: Apps in großer Schrift – Wortsuche, Sudoku & mehr",
        besch="Lupen-Apps aus Österreich: ruhige Apps in großer Schrift. Wortsuche (Wortlupe), Sudoku (Zahlenlupe), "
              "Walda für Wohlbefinden, Gärtnermond für den Garten und Word Loupe auf Englisch.",
        logo=("bilder/logo-lupenapps.svg", 155), skip="Zum Inhalt springen", menue="Menü", hauptmenue="Hauptmenü",
        anker="ueber-uns", studio="Studio", presse=("Presse", "presse/"),
        sprache='<a href="en/index.html" lang="en" hreflang="en">English</a>', kontakt="Kontakt",
        h1="Ruhige Apps in großer Schrift.",
        unter="Für alle, die am Handy keine Lust auf winzige Buchstaben und Hektik haben.",
        knopf_apps="Unsere Apps", knopf_studio="Das Studio", apps="Unsere Apps", legende="Apps nach Thema zeigen",
        laden="Jetzt laden", bald="Bald in den Stores", iphone="iPhone und iPad",
        laden_live="Alle Apps sind gratis. Tippen Sie auf Ihr Gerät, dann sind Sie gleich im Store.",
        laden_bald="Ab Jänner 2027 gratis bei Google Play und im App Store. Diese App können Sie schon jetzt vorbestellen:",
        buch='Aus dem Rätselbuch? Schön, dass Sie da sind. In der App <a href="wortlupe/">Wortlupe</a> wartet jeden Tag ein neues Rätsel in derselben großen Schrift.',
        regeln_titel="Ein kleines Studio mit klaren Regeln",
        regeln=[("Große Schrift", "Große Buchstaben, große Tasten und klare Kontraste. Jede App folgt der Schriftgröße Ihres Handys."),
                ("Ohne Konto", "Keine Anmeldung. Was Sie in der App tun, bleibt auf Ihrem Handy."),
                ("Ohne Zeitdruck", "Nichts blinkt, nichts drängt. Pausen sind erlaubt."),
                ("Gratis starten", "Bei den Rätsel-Apps entfernt ein einmaliger Kauf die Werbung. Walda Plus ist ein freiwilliges Abo.")],
        foto="Caroline Tomanik, Entwicklerin von Lupen-Apps",
        zitat="Viele Apps sind schwer zu lesen und voller Druck. Lupen-Apps geht den anderen Weg.",
        rolle="Gründerin und Entwicklerin", schreiben="Schreiben Sie uns.", pressebereich="Pressebereich",
        firma="Lupen-Apps, Immografik e.U., Österreich",
        recht=[("Impressum", "impressum.html"), ("Datenschutz", "datenschutz.html"), ("Barrierefreiheit", "barrierefreiheit.html")]),
    "en": dict(
        pfad="en/index.html", url="/en/", hoch="../", teilen=TEILEN_EN, name="Loupe Apps", anders="Lupen-Apps",
        titel="Loupe Apps: Apps in Large Print – Word Search, Sudoku & More",
        besch="Loupe Apps from Austria: calm apps in large print. Word Loupe, a daily word search in English, plus "
              "Wortlupe, Zahlenlupe (Sudoku), Walda for wellbeing and Gärtnermond for the garden in German.",
        logo=("../bilder/logo-loupeapps.svg", 158), skip="Skip to content", menue="Menu", hauptmenue="Main menu",
        anker="about", studio="Studio", presse=("Press", "press/"),
        sprache='<a href="../index.html" lang="de" hreflang="de">Deutsch</a>', kontakt="Contact",
        h1="Calm apps in large print.",
        unter="For everyone who is tired of tiny letters and hectic apps on their phone.",
        knopf_apps="Our apps", knopf_studio="The studio", apps="Our apps", legende="Show apps by topic",
        laden="Download now", bald="Coming soon to the stores", iphone="iPhone and iPad",
        # Der zweite Satz steht nur auf Englisch: Besucher müssen wissen, dass die meisten Apps auf Deutsch sind.
        laden_live="All apps are free. Word Loupe is in English, the others are in German. Tap your device to go straight to the store.",
        laden_bald="Free on Google Play and the App Store from January 2027. You can already pre-order this app:",
        buch='Here from the puzzle book? Lovely to have you. In the <a href="../wortlupe/" hreflang="de">Wortlupe</a> app, a new puzzle in the same large print is waiting for you every day.',
        regeln_titel="A small studio with clear rules",
        regeln=[("Large print", "Big letters, big buttons and clear contrast. Every app follows the text size of your phone."),
                ("No account", "No sign-in. What you do in the app stays on your phone."),
                ("No time pressure", "Nothing flashes, nothing rushes you. Breaks are allowed."),
                ("Free to start", "In the puzzle apps, a one-time purchase removes the ads. Walda Plus is an optional subscription.")],
        foto="Caroline Tomanik, developer of Loupe Apps",
        zitat="Many apps are hard to read and full of pressure. Loupe Apps goes the other way.",
        rolle="Founder and developer", schreiben="Write to us.", pressebereich="Press area",
        firma="Loupe Apps, Immografik e.U., Austria",
        recht=[("Legal notice", "legal.html"), ("Privacy", "privacy.html"), ("Accessibility", "accessibility.html")]),
}


def studio_startseite(sprache):
    de = sprache == "de"
    i = 0 if de else 1
    t = START_TEXT[sprache]
    hoch, url = t["hoch"], DOMAIN + t["url"]

    def zu(link):
        return link if link.startswith("http") else hoch + link
    website = {"@context": "https://schema.org", "@type": "WebSite", "name": t["name"], "alternateName": t["anders"],
               "url": url, "inLanguage": sprache, "publisher": {"@id": "https://lupenapps.com/#organisation"}}
    nav = (f'<ul><li><a href="#apps">Apps</a></li><li><a href="#{t["anker"]}">{t["studio"]}</a></li>'
           f'<li><a href="{t["presse"][1]}">{t["presse"][0]}</a></li><li>{t["sprache"]}</li>'
           f'<li><a href="mailto:hallo@lupenapps.com">{t["kontakt"]}</a></li></ul>')
    ziel = {a[0]: a[3] for a in START_APPS}

    # Jedes Bild führt zu seiner App. Für Tastatur und Vorleser gibt es dieselben Links bei den Karten darunter.
    def wandbild(b):
        app, (datei, breite, hoehe) = WAND_APP[b.split("-")[0]], (f"bilder/start/ganz/{b}.webp", *WAND_MASS[b])
        if not de and b in WAND_EN:
            app, (datei, breite, hoehe) = "Word Loupe", WAND_EN[b]
        return f'<a href="{zu(ziel[app])}" tabindex="-1"><img src="{hoch}{datei}" alt="" width="{breite}" height="{hoehe}"></a>'
    wand = "".join("<div>" + "".join(wandbild(b) for b in spalte) + "</div>" for spalte in START_WAND)
    filter_html = "".join(f'<input type="radio" name="thema" id="f-{k}"{" checked" if k == "alle" else ""}><label for="f-{k}">{n[i]}</label>'
                          for k, n in START_THEMEN)
    # Ein Kästchen = ein Link, ohne Pfeil (Caroline, 30.12.2026)
    karten = "".join(
        f'<li class="{thema}"><a class="karte" href="{zu(link)}"><span class="kopfzeile"><img src="{hoch}{symbol}" alt="" width="52" height="52">'
        f'<span><strong>{name}</strong><span>{was[i]}</span></span></span>'
        f'<span class="handy"><img src="{hoch}{bild[0]}" alt="" width="{bild[1]}" height="{bild[2]}" loading="lazy"></span></a></li>'
        for name, was, symbol, link, thema, bild in START_APPS)
    regeln = "\n".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["regeln"])
    recht = "".join(f'<li><a href="{l}">{n}</a></li>' for n, l in t["recht"])
    inhalt = html_kopf(t["titel"], t["besch"], url, hoch, t["teilen"], (website,), de=de,
                       farben='<meta name="color-scheme" content="light">\n<meta name="theme-color" content="#D0D1F6">',
                       schrift=600, css="startseite.css?v=9", paar=(DOMAIN + "/", DOMAIN + "/en/")) + f"""</head><body>
<!--email_off-->
<a class="skip" href="#inhalt">{t["skip"]}</a>
<div class="buehne">
<header class="kopf breite">
<a class="marke" href="index.html"><img class="zeichen" src="{hoch}favicon.png?v=2" alt="" width="40" height="40"><img class="wort" src="{t["logo"][0]}" alt="{t["name"]}" width="{t["logo"][1]}" height="30"></a>
<nav class="gross" aria-label="{t["hauptmenue"]}">{nav}</nav>
<details class="klein"><summary>{t["menue"]}</summary><nav aria-label="{t["hauptmenue"]}">{nav}</nav></details>
</header>
<div class="breite held" id="inhalt"><div class="titel"><h1>{t["h1"]}</h1>
<p class="unter">{t["unter"]}</p>
<p class="knoepfe"><a class="knopf" href="#apps">{t["knopf_apps"]}</a><a class="knopf linie" href="#{t["anker"]}">{t["knopf_studio"]}</a></p>{start_abzeichen(de, hoch)}</div></div>
<div class="wand" aria-hidden="true"><div class="schraeg">{wand}</div></div>
</div>
<main>
<section class="breite apps" id="apps" aria-labelledby="titel-apps">
<div class="leiste"><h2 id="titel-apps">{t["apps"]}</h2>
<fieldset class="filter"><legend>{t["legende"]}</legend>{filter_html}</fieldset></div>
<ul class="karten">{karten}</ul>
</section>
<section class="breite laden" aria-labelledby="titel-laden">
<h2 id="titel-laden">{t["laden"] if STORE_LIVE else t["bald"]}</h2>
<div>{store_liste(t)}
<p class="leise">{t["buch"]}</p></div>
</section>
{stimmen_html() if de else ""}
<section class="breite studio" id="{t["anker"]}" aria-labelledby="titel-ueber">
<h2 id="titel-ueber">{t["regeln_titel"]}</h2>
<dl>{regeln}</dl>
<div class="person"><img src="{hoch}wordloupe/press/preview/caroline-tomanik.webp" alt="{t["foto"]}" width="480" height="480" loading="lazy">
<div><p class="gross-text">{t["zitat"]}</p>
<p><strong>Caroline Tomanik</strong><br>{t["rolle"]}</p></div></div>
</section>
</main>
<footer class="fuss"><div class="breite">
<div class="fuss-oben"><h2>{t["schreiben"]}</h2><p class="knoepfe"><a class="knopf" href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a><a class="knopf linie" href="{t["presse"][1]}">{t["pressebereich"]}</a></p></div>
<div class="fuss-unten"><p>{t["firma"]}</p><ul>{recht}</ul></div>
</div></footer>
<!--/email_off-->
</body></html>
"""
    (WURZEL / t["pfad"]).write_text(inhalt, encoding="utf-8")


def gleicher_aufbau():
    """Deutsch und Englisch müssen dieselben Bausteine in derselben Reihenfolge haben (Caroline 2.1.2027)."""
    for a, b in (("index.html", "en/index.html"), ("presse/index.html", "en/press/index.html"),
                 ("datenschutz.html", "en/privacy.html"), ("barrierefreiheit.html", "en/accessibility.html"),
                 ("impressum.html", "en/legal.html")):
        geruest = [re.findall(r'<([a-z][a-z0-9]*)\b(?:[^>]*?\bclass="([^"]*)")?',
                              re.search(r'id="inhalt".*</main>', (WURZEL / p).read_text(encoding="utf-8"), re.S).group(0))
                   for p in (a, b)]
        if geruest[0] != geruest[1]:
            raise SystemExit(f"Deutsch und Englisch sind verschieden aufgebaut: {a} und {b}")


if __name__ == "__main__":
    presse()
    studio_startseite("de")
    studio_startseite("en")
    deutsche_presse()
    englische_presse()
    deutscher_datenschutz()
    englischer_datenschutz()
    gleicher_aufbau()
    print("fertig: Startseite, Presse und Datenschutz auf Deutsch und Englisch, wordloupe/press/index.html")
