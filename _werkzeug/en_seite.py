"""Englische Startseite (lupenapps.com/en/) und englischer Pressebereich für Word Loupe (lupenapps.com/wordloupe/press/).

Caroline 17.12.2026: Alle Apps zeigen, Englisch zuerst (Word Loupe groß oben), deutsche Apps darunter als „In German“.
Nutzt das Stylesheet von Word Loupe (wordloupe/wordloupe.css). Ohne JavaScript, ohne style-Attribute.

    python3 _werkzeug/en_seite.py

bauen.py schreibt en/index.html NICHT mehr (EIGENE_PFADE dort).
"""
import json
import pathlib

WURZEL = pathlib.Path(__file__).resolve().parent.parent
DOMAIN = "https://lupenapps.com"
TEILEN_DE = DOMAIN + "/bilder/teilen-lupenapps.png"  # Vorschaubild beim Teilen (1200 × 630), aus _werkzeug/teilen-bild.html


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


def kopf(titel, beschreibung, url, hoch, bild, extra_daten=(), aktiv="", de=False):
    if de:
        start = "" if not hoch else f"{hoch}index.html"
        nav = [("Apps", f"{start}#apps"), ("Über uns", f"{start}#ueber-uns"), ("Presse", f"{hoch}presse/")]
    else:
        nav = [("Apps", f"{hoch}en/index.html#apps"), ("About", f"{hoch}en/index.html#about"),
               ("Press", f"{hoch}wordloupe/press/")]
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if n == aktiv else ""}>{n}</a></li>' for n, h in nav)
    sprache = (f'<li><a href="{hoch}en/index.html" lang="en" hreflang="en">English</a></li>' if de
               else f'<li><a href="{hoch}index.html" lang="de" hreflang="de">Deutsch</a></li>')
    liste = f"<ul>{links}{sprache}</ul>"
    if de:  # am Handy hinter „Menü“ (ohne JavaScript, <details>), am Computer nebeneinander
        menue = (f'<nav class="nur-breit" aria-label="Hauptmenü">{liste}</nav>'
                 f'<details class="menue nur-schmal"><summary>Menü</summary><nav aria-label="Hauptmenü">{liste}</nav></details>')
    else:
        menue = f'<nav aria-label="Main menu">{liste}</nav>'
    marke = f"{hoch}index.html" if de else f"{hoch}en/index.html"
    return f"""<!doctype html>
<html lang="{'de' if de else 'en'}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="8ac6fca6f1a1fc43f9d83e2928c11206">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F4F7FB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F1A2A" media="(prefers-color-scheme: dark)">
<title>{titel}</title>
<meta name="description" content="{beschreibung}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Loupe Apps">
<meta property="og:locale" content="{'de_AT' if de else 'en_GB'}">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{beschreibung}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{bild}">
<meta name="twitter:card" content="summary_large_image">
{chr(10).join(json_ld(d) for d in (ORG, *extra_daten))}
<link rel="icon" href="{hoch}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{hoch}favicon.png">
<link rel="preload" href="{hoch}schrift/hanken-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{hoch}wordloupe/wordloupe.css?v=15">
</head><body{' class="gruen"' if de else ''}>
<!--email_off-->
<a class="skip" href="#inhalt">{'Zum Inhalt springen' if de else 'Skip to content'}</a>
<header class="kopf"><div class="huelle">
<a class="marke" href="{marke}"><img src="{hoch}favicon.png" alt="" width="44" height="44">{'Lupen-Apps' if de else 'Loupe Apps'}</a>
{menue}
</div></header>
"""


def fuss(hoch):
    return f"""<footer class="fuss"><div class="huelle">
<p>Loupe Apps (Lupen-Apps) · Caroline Tomanik, app developer from Austria.<br>Questions? <a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
<ul>
<li><a href="{hoch}wordloupe/">Word Loupe</a></li>
<li><a href="{hoch}wordloupe/press/">Press</a></li>
<li><a href="{hoch}en/legal.html">Legal notice</a></li>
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
STORE_LIVE = False
STORE = {
    # name: (Google Play, App Store, schon vor dem Start verlinken?, Hinweis vor dem Start)
    "Wortlupe": ("https://play.google.com/store/apps/details?id=at.wortlupe.app", "", False, "Ab 1. Jänner 2027"),
    "Zahlenlupe": ("", "", False, "Ab 1. Jänner 2027"),
    "Walda": ("https://play.google.com/store/apps/details?id=at.walda.app", "https://apps.apple.com/app/id6844600222", True,
              "Ab 1. Jänner 2027"),
    "Gärtnermond": ("", "https://apps.apple.com/app/id6842170813", False, "Ab Jänner 2027"),
    "Word Loupe": ("https://play.google.com/store/apps/details?id=at.wordloupe.app", "https://apps.apple.com/app/id6841494961",
                   False, "Ab 1. Jänner 2027"),
}
SVG_IOS = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/>'
           '<path d="M10.5 18.5h3"/></svg>')
SVG_PLAY = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" '
            'aria-hidden="true" focusable="false"><path d="M5 3.5v17l14-8.5z"/></svg>')


def store_zeile(name):
    if name not in STORE:
        return ""
    play, appstore, vorab, hinweis = STORE[name]
    if STORE_LIVE or vorab:
        vor = not STORE_LIVE
        teile = []
        if appstore:
            teile.append(f'<a class="store-link" href="{appstore}">{SVG_IOS}{"Fürs iPhone vorbestellen" if vor else "Im App Store laden"}</a>')
        if play:
            teile.append(f'<a class="store-link" href="{play}">{SVG_PLAY}{"Für Android vorbestellen" if vor else "Bei Google Play laden"}</a>')
        if teile:
            return '<p class="store-zeile">' + "".join(teile) + "</p>"
    return f'<p class="store-hinweis">{SVG_IOS}{SVG_PLAY}<span>{hinweis} gratis bei Google Play und im App Store</span></p>'


# Deutsche Apps, auf Englisch beschrieben. Sprache steht immer dabei.
DEUTSCH = [
    ("Wortlupe", "wortlupe/symbol.png", "wortlupe/index.html",
     "The German sister of Word Loupe: a calm daily word search in large print, with German words."),
    ("Zahlenlupe", "zahlenlupe/symbol.png", "zahlenlupe/index.html",
     "A calm daily Sudoku with big numbers and big keys, from easy to tricky. Menus in German."),
    ("Walda", "walda/symbol.png", "https://walda.lupenapps.com/",
     "A little hedgehog for good days and hard days: mood journal, small goals and evening questions. "
     "No pressure, no account, no ads."),
    ("Gärtnermond", "bilder/weitere/gaertnermond.png", "gaertnermond/",
     "Garden and moon calendar: what to do in the garden or on the balcony each day, with frost warnings. "
     "For Germany, Austria and Switzerland."),
]


# Große App-Reihen (Caroline 17.12.2026: statt dunkler Box mit kleinen Bildern jede App groß,
# mit sanfter Bewegung beim Scrollen – nur CSS, abgeschaltet bei „Bewegung reduzieren“).
APPS_DE = [
    dict(name="Wortlupe", farbe="sand", symbol="wortlupe/symbol.png", link="wortlupe/",
         bild=("bilder/handy/wortlupe-spiel.webp", 900, 2116, "Wortlupe am Handy: Wortsuchrätsel zum Thema Pferde mit großen Buchstaben, drei von fünf Wörtern gefunden"),
         de=("Wortsuche in großer Schrift", "Jeden Tag ein neues Wortsuchrätsel. Ersten Buchstaben antippen, dann den letzten, fertig.",
             ["Drei Schriftgrößen bis Riesig", "Kein Zeitdruck, kein Konto", "Auch auf Tablet und iPad"]),
         en=("Word search in large print", "A new German word search every day. Tap the first letter, then the last.",
             ["Three text sizes up to Huge", "No timer, no account", "Also on tablets and iPad"]),
         sprache_en="In German"),
    dict(name="Zahlenlupe", farbe="himmel", symbol="zahlenlupe/symbol.png", link="zahlenlupe/",
         bild=("bilder/handy/zahlenlupe-spiel.webp", 900, 2116, "Zahlenlupe am Handy: Sudoku mit großen Zahlen und großen Tasten"),
         de=("Sudoku mit großen Zahlen", "Jeden Tag ein neues Sudoku, von leicht bis knifflig. Feld antippen, Zahl antippen.",
             ["Große Ziffern, große Tasten", "Tipps, die erklären, warum", "Notizen wie auf Papier"]),
         en=("Sudoku with big numbers", "A new Sudoku every day, from easy to tricky. Tap a square, tap a number.",
             ["Big digits, big keys", "Hints that explain why", "Pencil notes like on paper"]),
         sprache_en="Menus in German"),
    dict(name="Walda", farbe="flieder", symbol="walda/symbol.png", link="https://walda.lupenapps.com/",
         bild=("walda/bilder/walda-handy.webp", 600, 1366, "Walda am Handy: Wie fühlst du dich gerade? Der Igel Walda und die Antwort Ganz gut"),
         de=("Dein Igel für gute und schwere Tage", "Stimmungstagebuch, kleine Ziele und Abendfragen. Ohne Druck, ohne Konto, ohne Werbung.",
             ["Pausen sind erlaubt", "Daten bleiben am Handy", "Gratis, Walda Plus freiwillig"]),
         en=("A hedgehog for good days and hard days", "Mood journal, small goals and evening questions. No pressure, no account, no ads.",
             ["Breaks are allowed", "Data stays on the phone", "Free, Walda Plus optional"]),
         sprache_en="In German"),
    dict(name="Gärtnermond", farbe="garten", symbol="bilder/weitere/gaertnermond.png", link="gaertnermond/",
         bild=("gaertnermond/bilder/handy/01_heute.webp", 600, 1414, "Gärtnermond am Handy: heute ein Fruchttag, Wetter und was im Garten zu tun ist"),
         de=("Garten- und Mondkalender", "Jeden Tag sehen, was im Garten oder auf dem Balkon zu tun ist.",
             ["Mond- und Bauernkalender", "Frostwarnung", "Für Deutschland, Österreich und die Schweiz"]),
         en=("Garden and moon calendar", "See each day what to do in the garden or on the balcony.",
             ["Moon and farmers’ calendar", "Frost warnings", "For Germany, Austria and Switzerland"]),
         sprache_en="In German"),
    dict(name="Word Loupe", farbe="blau", symbol="wordloupe/symbol.png", link="wordloupe/",
         bild=("bilder/wordloupe-hell.webp", 540, 1282, "Word Loupe on a phone: a word search in large letters, two words already found"),
         clip=("bilder/handy/wordloupe-clip.mp4", 540, 1288, "bilder/handy/wordloupe-clip-start.webp"),
         de=("Wortsuche auf Englisch", "Die englische Schwester der Wortlupe, für alle, die Englisch rätseln möchten.",
             ["Widget am Startbildschirm", "Feiertags-Rätsel je Land", "iPhone, iPad und Android"]),
         en=("A calm daily word search in large print", "Tap the first and the last letter of a word, and it is found. No timer, no account.",
             ["Home screen widget", "Holiday puzzles for your country", "iPhone, iPad and Android"]),
         sprache_de="Auf Englisch"),
]


# Angekündigte Apps, noch nicht im Store (Caroline 29.12.2026). Nur auf der deutschen Startseite: Hinweisband oben und
# große Reihe am Ende. Unabhängig von STORE_LIVE. Am Start (23. Februar 2027) nach APPS_DE und STORE umziehen.
BALD_DE = [
    dict(name="Walda merkt", farbe="garten", symbol="walda-merkt/symbol.png", link="walda-merkt/",
         illustration=True,
         bild=("walda-merkt/bilder/szene.webp", 1206, 1356, "Igel Walda und Rabe Memo sitzen am Tisch und spielen Karten"),
         de=("17 ruhige Merkspiele", "Walda ist ein vergesslicher Igel. Helfen Sie beim Merken: Einkaufslisten, Schafe, Wege und Namen.",
             ["Auf der Seite gleich ausprobieren", "Ohne Werbung, ohne Konto, ohne Abo", "Allein oder zu zweit"]),
         termin="Ab 23. Februar 2027", sprache_de="Bald neu"),
]


def bald_zeile(a):
    return f'<p class="store-hinweis">{SVG_PLAY}<span>{a["termin"]} gratis bei Google Play</span></p>'


def bald_band():
    return "".join(
        f'<section class="bald-band" aria-label="Bald neu"><div class="huelle"><a href="{a["link"]}"><img src="{a["symbol"]}" alt="" width="56" height="56">'
        f'<span><strong>Bald neu: {a["name"]}</strong> {a["de"][0]}, {a["termin"].replace("Ab ", "ab ", 1)}</span>{PFEIL}</a></div></section>\n' for a in BALD_DE)


def app_reihen(de, hoch):
    # Deutsch: Walda zuerst (als einzige schon vorbestellbar, Caroline 21.12.2026). Englisch: Word Loupe zuerst.
    walda = [a for a in APPS_DE if a["name"] == "Walda"]
    reihe = (walda + [a for a in APPS_DE if a["name"] != "Walda"] + BALD_DE) if de else [APPS_DE[-1]] + APPS_DE[:-1]
    teile = []
    for i, a in enumerate(reihe):
        titel, text, punkte = a["de"] if de else a["en"]
        marke = a.get("sprache_de") if de else a.get("sprache_en")
        marke_html = f'<span class="sprache">{marke}</span>' if marke else ""
        link = a["link"] if a["link"].startswith("http") else hoch + a["link"]
        mehr = f"{a['name']} ansehen" if de else f"About {a['name']}"
        src, b, h, alt = a["bild"]
        if de is False and a["name"] != "Word Loupe":
            pass
        if a.get("illustration"):
            bild = f'<img class="illustration" src="{hoch}{src}" alt="{alt}" width="{b}" height="{h}" loading="lazy">'
        elif a.get("clip"):
            # Kurzes echtes Bedienvideo (höchstens 5 s, spielt einmal, ohne Ton). Bei „Bewegung reduzieren“ nur das Standbild.
            clip, vb, vh, poster = a["clip"]
            bild = (f'<div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span>'
                    f'<video class="clip" src="{hoch}{clip}" poster="{hoch}{poster}" width="{vb}" height="{vh}" autoplay muted playsinline '
                    f'preload="metadata" aria-label="{alt}"></video>'
                    f'<img class="standbild" src="{hoch}{src}" alt="{alt}" width="{b}" height="{h}" loading="lazy"></div></div>')
        else:
            bild = (f'<div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span>'
                    f'<img src="{hoch}{src}" alt="{alt}" width="{b}" height="{h}" loading="lazy"></div></div>')
        lis = "".join(f"<li>{p}</li>" for p in punkte)
        teile.append(f"""<section class="app-reihe {a['farbe']}{' gespiegelt' if i % 2 else ''}" aria-labelledby="app-{i}"><div class="huelle app-reihe-raster">
<div class="app-reihe-text">
<p class="app-name"><img src="{hoch}{a['symbol']}" alt="" width="56" height="56"><span id="app-{i}">{a['name']}</span>{marke_html}</p>
<h3>{titel}</h3>
<p>{text}</p>
<ul class="haekchen">{lis}</ul>
<p><a class="knopf" href="{link}">{mehr} {PFEIL}</a></p>
{(bald_zeile(a) if "termin" in a else store_zeile(a["name"])) if de else ""}
</div>
<div class="app-reihe-bild"><span class="kreis" aria-hidden="true"></span>{bild}</div>
</div></section>""")
    return "\n".join(teile)


def startseite():
    url = DOMAIN + "/en/"
    besch = ("Loupe Apps makes calm apps in large print, made in Austria: Word Loupe, a daily word search in English, "
             "plus Wortlupe, Zahlenlupe, Walda and Gärtnermond in German.")
    website = {"@context": "https://schema.org", "@type": "WebSite", "name": "Loupe Apps", "alternateName": "Lupen-Apps",
               "url": url, "inLanguage": "en", "publisher": {"@id": "https://lupenapps.com/#organisation"}}
    karten = "".join(
        f'<li class="app-karte"><img src="../{s}" alt="" width="72" height="72">'
        f'<div><h3>{n} <span class="sprache">In German</span></h3><p>{t}</p>'
        f'<p><a href="{l if l.startswith("http") else "../" + l}">About {n}</a></p></div></li>'
        for n, s, l, t in DEUTSCH)
    werte = [
        ('<path d="M4 19 9.5 5h1L16 19M6.3 14h7.4"/><path d="M17 11h4M19 9v4"/>', "Large print, for real",
         "Big text, strong contrast and large buttons. Every app follows the text size of your phone and works with screen readers."),
        ('<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><rect x="9.5" y="9" width="5" height="4" rx="1"/><path d="M10.5 9V7.8a1.5 1.5 0 0 1 3 0V9"/>',
         "Your data stays with you", "No account, no sign-in. What you do in our apps stays on your phone."),
        ('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', "Calm, not pushy",
         "No timers, no flashing effects, no guilt when you take a break."),
        ('<path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/>', "Free to start, fair to keep",
         "Every app can be used for free. In our puzzle apps one purchase removes the ads for good. "
         "Walda keeps everything for every day free and offers an optional subscription, Walda Plus."),
    ]
    werte_html = "".join(
        f'<li><span class="symbol"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{p}</svg></span>'
        f'<h3>{h}</h3><p>{t}</p></li>' for p, h, t in werte)
    inhalt = kopf("Loupe Apps: Calm Apps in Large Print, Made in Austria", besch, url, "../",
                  DOMAIN + "/wordloupe/bilder/teilen.png", (website,)) + f"""
<main id="inhalt">
<section class="held"><div class="huelle held-raster">
<div class="held-text">
<p class="abzeichen">Independent app studio from Austria</p>
<h1><span class="wortmarke">Loupe Apps</span> Calm apps in large print</h1>
<p class="einstieg">We make apps that are easy to read and easy to use: daily puzzles, a gentle companion for good and hard days, and a garden calendar. Made for everyone, and especially for people who prefer big letters.</p>
<div class="store-knoepfe"><a class="knopf" href="../wordloupe/">Discover Word Loupe {PFEIL}</a><a class="knopf knopf-android" href="#apps">All our apps</a></div>
</div>
<div class="held-bild"><div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span>
<img src="../wordloupe/bilder/handy/start.webp" alt="Word Loupe on a phone: Good morning and today’s theme Christmas Market" width="540" height="1273" fetchpriority="high"></div></div></div>
</div></section>

<section class="apps-kopf" id="apps" aria-labelledby="titel-apps"><div class="huelle">
<h2 id="titel-apps">Our apps</h2>
<p class="einleitung">Word Loupe is in English. Our other apps are in German, and here is what they do.</p>
</div></section>
{app_reihen(False, "../")}

<section class="abschnitt zart" aria-labelledby="titel-werte"><div class="huelle">
<h2 id="titel-werte">What all our apps have in common</h2>
<ul class="versprechen vier">{werte_html}</ul>
</div></section>

<section class="abschnitt" id="about" aria-labelledby="titel-about"><div class="huelle ueber">
<figure><img src="../wordloupe/press/preview/caroline-tomanik.webp" alt="Caroline Tomanik, developer of Loupe Apps" width="480" height="480" loading="lazy"></figure>
<div>
<h2 id="titel-about">Who is behind Loupe Apps?</h2>
<p>Loupe Apps (in German: Lupen-Apps) is the small app studio of Caroline Tomanik, an app developer from Austria. It started with a simple observation: many apps are hard to read and full of pressure. Her apps go the other way: big letters, calm design and nothing that rushes you.</p>
<p>Accessibility comes first in every app, and so does privacy: no account, and your data stays on your device. Loupe Apps is part of Immografik e.U., based in Austria.</p>
<p><a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
</div>
</div></section>

<section class="schluss" aria-labelledby="titel-presse"><div class="huelle">
<h2 id="titel-presse">For press and bloggers</h2>
<p>Facts, texts, the app icon, screenshots, the preview video and a photo of the developer, free to use for coverage.</p>
<div class="store-knoepfe"><a class="knopf" href="../wordloupe/press/">Word Loupe press kit {PFEIL}</a><a class="knopf knopf-android" href="https://walda.lupenapps.com/presse/#english">Walda press kit</a></div>
</div></section>
</main>
""" + fuss("../")
    (WURZEL / "en" / "index.html").write_text(inhalt, encoding="utf-8")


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
        ("Launch", "1 January 2027 on the App Store and Google Play, worldwide"),
        ("Language", "International English"),
        ("Price", "Free with ads. A one-time purchase removes the ads and allows offline play. No subscription."),
        ("Highlights", "New puzzle every day, text up to Huge, no timer, home screen widget, holiday puzzles by country, "
                       "Game Center achievements, iPad and foldable layouts"),
        ("Privacy", "No account, no sign-in. Progress stays on the device."),
        ("Accessibility", "Follows the phone’s text size, dark mode, VoiceOver and TalkBack, never colour alone"),
    ]
    fakten_html = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in fakten)
    inhalt = kopf("Press Kit | Word Loupe: Large Print Word Search", besch, url, "../../",
                  DOMAIN + "/wordloupe/bilder/teilen.png", (seite_daten,), aktiv="Press") + f"""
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



# ---------------------------------------------------------------------------
# Zahlen und Belege (Caroline 21.12.2026: Auftritt aufwerten). Nur echte, prüfbare Angaben.
# Nach dem Store-Start: die Start-Kachel gegen Bewertung tauschen (z. B. ("4,8 ★", "Bewertung bei Google Play")),
# sobald es genug echte Bewertungen gibt, und STIMMEN mit echten Rezensionen füllen (nur mit Erlaubnis/öffentlich).
# ---------------------------------------------------------------------------
KENNZAHLEN = [
    # (Zahl, Text am Computer, Kurzform am Handy)
    ("5", "Apps für Rätsel, Wohlbefinden und Garten", "5 Apps"),
    ("Ohne Konto", "Keine Anmeldung, Daten bleiben am Handy", "Ohne Konto"),
    ("3", "Plattformen: iPhone, iPad und Android", "iPhone, iPad, Android"),
    ("1.1.2027", "Start bei Google Play und im App Store", "Start 1.1.2027"),
]
# Nach dem Start (STORE_LIVE) ersetzt diese Kachel die Datums-Kachel. Später gern gegen die echte Sterne-Bewertung tauschen.
KENNZAHL_NACH_START = ("Gratis", "bei Google Play und im App Store", "Gratis im Store")

# Echte Stimmen aus den Stores oder von Testerinnen: (Zitat, Name/Herkunft, App). Leer = Abschnitt wird nicht gezeigt.
STIMMEN = []


def kennzahlen_html():
    zahlen = KENNZAHLEN[:-1] + [KENNZAHL_NACH_START] if STORE_LIVE else KENNZAHLEN
    lis = "".join(f'<li><strong>{z}</strong><span>{t}</span><b class="kurz">{k}</b></li>' for z, t, k in zahlen)
    return f"""<section class="kennzahlen" aria-label="Lupen-Apps in Zahlen"><div class="huelle">
<ul>{lis}</ul>
</div></section>"""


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
     "Englisch · weltweit · Start 1. Jänner 2027", "wordloupe/press/", "Press kit Word Loupe", "en"),
    ("Wortlupe", "wortlupe/symbol.png", "Tägliche Wortsuche in großer Schrift",
     "Deutsch · Start 1. Jänner 2027", "wortlupe/", "Zur App-Seite", ""),
    ("Zahlenlupe", "zahlenlupe/symbol.png", "Tägliches Sudoku mit großen Zahlen und Tasten",
     "Deutsch · Start 1. Jänner 2027", "zahlenlupe/", "Zur App-Seite", ""),
]


def presse_zip():
    """Studio-Paket: Foto, Texte, App-Symbole in 1024 px. Feste Zeitstempel, damit sich die Datei nur bei echten Änderungen ändert."""
    import zipfile
    ziel = WURZEL / "presse" / "lupen-apps-presse.zip"
    text = ("Lupen-Apps – Pressetexte\n\nKurz:\n" + PRESSE_KURZ + "\n\nLang:\n" + "\n\n".join(PRESSE_LANG)
            + "\n\nKontakt: Caroline Tomanik, hallo@lupenapps.com\nWeb: https://lupenapps.com/presse/\n"
            "Alle Texte und Bilder dürfen für Berichte über Lupen-Apps frei verwendet werden.\n")
    dateien = [("caroline-tomanik.jpg", "wordloupe/press/caroline-tomanik.jpg"),
               ("app-symbole/walda-1024.png", "walda/presse/walda-icon-1024.png"),
               ("app-symbole/gaertnermond-1024.png", "gaertnermond/presse/gaertnermond-icon-1024.png"),
               ("app-symbole/word-loupe-1024.png", "wordloupe/press/word-loupe-icon-1024.png")]
    with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as z:
        def rein(name, daten):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 21, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, daten)
        rein("pressetexte-lupen-apps.txt", text.encode("utf-8"))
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
    inhalt = kopf("Datenschutz | Lupen-Apps", besch, url, "", TEILEN_DE, (), de=True) + f"""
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
                  TEILEN_DE, (seite_daten,), aktiv="Presse", de=True) + f"""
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
<p class="leise">Interviews, Testzugänge und weitere Bilder gerne auf Anfrage. English: <a href="../wordloupe/press/" lang="en" hreflang="en">press kit Word Loupe</a>.</p>
</section>
</div></main>
""" + deutscher_fuss("../")
    (WURZEL / "presse" / "index.html").write_text(inhalt, encoding="utf-8")

# ---------------------------------------------------------------------------
# Deutsche Startseite (lupenapps.com/) – Caroline 17.12.2026: alle Apps + kurz, was die Firma macht. Grün.
# ---------------------------------------------------------------------------
def deutsche_startseite():
    url = DOMAIN + "/"
    besch = ("Lupen-Apps aus Österreich: ruhige Apps in großer Schrift. Wortsuche (Wortlupe), Sudoku (Zahlenlupe), "
             "Walda für Wohlbefinden, Gärtnermond für den Garten und Word Loupe auf Englisch.")
    website = {"@context": "https://schema.org", "@type": "WebSite", "name": "Lupen-Apps", "alternateName": "Loupe Apps",
               "url": url, "inLanguage": "de", "publisher": {"@id": "https://lupenapps.com/#organisation"}}
    # Start (Caroline 24.12.2026): schlicht, viel Weißraum, ein Motiv, sanfte Kacheln, kein langer Text
    def kachel(farbe, name, was, symbol, link):
        return (f'<li><a class="kachel {farbe}" href="{link}"><img src="{symbol}" alt="" width="64" height="64">'
                f'<strong>{name}</strong><span>{was}</span></a></li>')
    kacheln = (
        '<li class="gross"><a class="kachel creme" href="https://walda.lupenapps.com/">'
        '<span class="kachel-text"><strong>Walda</strong><span>Für gute und schwere Tage</span></span>'
        '<span class="start-handy"><img src="walda/bilder/walda-handy.webp" alt="Walda am Handy: Wie fühlst du dich gerade? '
        'Der Igel Walda und die Antwort Ganz gut" width="600" height="1366" fetchpriority="high"></span></a></li>'
        + kachel("pfirsich", "Wortlupe", "Wortsuche", "wortlupe/symbol.png", "wortlupe/")
        + kachel("himmel", "Zahlenlupe", "Sudoku", "zahlenlupe/symbol.png", "zahlenlupe/")
        + kachel("salbei", "Gärtnermond", "Gartenkalender", "bilder/weitere/gaertnermond.png", "gaertnermond/")
        + kachel("vanille", "Word Loupe", "Auf Englisch", "wordloupe/symbol.png", "wordloupe/"))
    werte = [
        ('<path d="M4 19 9.5 5h1L16 19M6.3 14h7.4"/><path d="M17 11h4M19 9v4"/>', "Große Schrift, wirklich",
         "Große Buchstaben, starke Kontraste und große Tasten. Jede App folgt der Schriftgröße Ihres Handys und funktioniert mit Vorlese-Funktionen."),
        ('<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><rect x="9.5" y="9" width="5" height="4" rx="1"/><path d="M10.5 9V7.8a1.5 1.5 0 0 1 3 0V9"/>',
         "Ihre Daten bleiben bei Ihnen", "Kein Konto, keine Anmeldung. Was Sie in unseren Apps tun, bleibt auf Ihrem Handy."),
        ('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', "Ruhig statt hektisch",
         "Kein Zeitdruck, nichts blinkt, und niemand schimpft, wenn Sie einmal Pause machen."),
        ('<path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/>', "Gratis starten, fair bleiben",
         "Alle Apps sind kostenlos nutzbar. Bei den Rätsel-Apps entfernt ein einmaliger Kauf die Werbung, ganz ohne Abo. "
         "Walda bleibt für jeden Tag gratis und bietet ein freiwilliges Abo, Walda Plus."),
    ]
    werte_html = "".join(
        f'<li><span class="symbol"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{p}</svg></span>'
        f'<h3>{h}</h3><p>{t}</p></li>' for p, h, t in werte)
    inhalt = kopf("Lupen-Apps: Apps in großer Schrift – Wortsuche, Sudoku & mehr", besch, url, "",
                  TEILEN_DE, (website,), de=True) + f"""
<main id="inhalt">
<section class="start" aria-labelledby="titel-start"><div class="huelle">
<h1 id="titel-start">Ruhige Apps <span>in großer Schrift</span></h1>
<ul class="start-kacheln">{kacheln}</ul>
</div></section>
{bald_band()}{kennzahlen_html()}

<section class="apps-kopf" id="apps" aria-labelledby="titel-apps"><div class="huelle">
<h2 id="titel-apps">Unsere Apps</h2>
<p class="einleitung">Tägliche Rätsel, ein freundlicher Begleiter für gute und schwere Tage und ein Gartenkalender. Gut lesbar und einfach zu bedienen, für alle, die große Schrift schätzen.</p>
</div></section>
{app_reihen(True, "")}

<section class="abschnitt zart" aria-labelledby="titel-werte"><div class="huelle">
<h2 id="titel-werte">Was alle unsere Apps gemeinsam haben</h2>
<ul class="versprechen vier">{werte_html}</ul>
</div></section>

{stimmen_html()}
<section class="abschnitt" id="ueber-uns" aria-labelledby="titel-ueber"><div class="huelle ueber">
<figure><img src="wordloupe/press/preview/caroline-tomanik.webp" alt="Caroline Tomanik, Entwicklerin von Lupen-Apps" width="480" height="480" loading="lazy"></figure>
<div>
<h2 id="titel-ueber">Wer steckt hinter Lupen-Apps?</h2>
<p>Lupen-Apps ist das kleine App-Studio von Caroline Tomanik, Entwicklerin aus Österreich. Am Anfang stand eine einfache Beobachtung: Viele Apps sind schwer zu lesen und voller Druck. Ihre Apps gehen den anderen Weg: große Schrift, ruhige Gestaltung und nichts, was hetzt.</p>
<p>Barrierefreiheit steht in jeder App an erster Stelle, genauso der Datenschutz: kein Konto, und Ihre Daten bleiben auf Ihrem Gerät. Lupen-Apps gehört zur Immografik e.U. in Österreich.</p>
<p><a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
</div>
</div></section>

<section class="abschnitt zart" aria-labelledby="titel-buch"><div class="huelle zwei-karten">
<div class="karte-einfach"><h2 id="titel-buch">Aus dem Rätselbuch?</h2><p>Schön, dass Sie da sind. In der App Wortlupe wartet jeden Tag ein neues Rätsel in derselben großen Schrift. {"Sie finden sie" if STORE_LIVE else "Ab 1. Jänner 2027 finden Sie sie"} bei Google Play und im App Store, suchen Sie einfach nach „Wortlupe“.</p></div>
<div class="karte-einfach"><h2>Fragen oder Ideen?</h2><p>Schreiben Sie an <a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a>. Wir antworten meist innerhalb weniger Tage.</p></div>
</div></section>

<section class="schluss" id="presse" aria-labelledby="titel-presse"><div class="huelle">
<h2 id="titel-presse">Für Presse und Blogs</h2>
<p>Fakten zum Studio, fertige Pressetexte, ein Foto der Entwicklerin und alle Apps auf einen Blick, frei verwendbar für Berichte.</p>
<div class="store-knoepfe"><a class="knopf" href="presse/">Zum Pressebereich {PFEIL}</a><a class="knopf knopf-android" href="presse/lupen-apps-presse.zip" download>Alles als ZIP</a></div>
</div></section>
</main>
""" + deutscher_fuss("")
    (WURZEL / "index.html").write_text(inhalt, encoding="utf-8")


if __name__ == "__main__":
    startseite()
    presse()
    deutsche_startseite()
    deutsche_presse()
    deutscher_datenschutz()
    print("fertig: en/index.html, wordloupe/press/index.html, index.html, presse/index.html")
