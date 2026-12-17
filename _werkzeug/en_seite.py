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


def kopf(titel, beschreibung, url, hoch, bild, extra_daten=(), aktiv=""):
    nav = [("Apps", f"{hoch}en/index.html#apps"), ("About", f"{hoch}en/index.html#about"),
           ("Press", f"{hoch}wordloupe/press/")]
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if n == aktiv else ""}>{n}</a></li>' for n, h in nav)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F4F7FB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F1A2A" media="(prefers-color-scheme: dark)">
<title>{titel}</title>
<meta name="description" content="{beschreibung}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Loupe Apps">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{beschreibung}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{bild}">
<meta name="twitter:card" content="summary_large_image">
{chr(10).join(json_ld(d) for d in (ORG, *extra_daten))}
<link rel="icon" href="{hoch}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{hoch}favicon.png">
<link rel="preload" href="{hoch}schrift/hanken-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{hoch}wordloupe/wordloupe.css?v=5">
</head><body>
<!--email_off-->
<a class="skip" href="#inhalt">Skip to content</a>
<header class="kopf"><div class="huelle">
<a class="marke" href="{hoch}en/index.html"><img src="{hoch}favicon.png" alt="" width="44" height="44">Loupe Apps</a>
<nav aria-label="Main menu"><ul>{links}<li><a href="{hoch}index.html" lang="de" hreflang="de">Deutsch</a></li></ul></nav>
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
<img src="../bilder/wordloupe-hell.webp" alt="Word Loupe on a phone: a word search in large letters, two words already found" width="540" height="1282" fetchpriority="high"></div></div></div>
</div></section>

<section class="abschnitt" id="apps" aria-labelledby="titel-apps"><div class="huelle">
<h2 id="titel-apps">Our apps</h2>
<div class="vorzeige">
<div class="vorzeige-text">
<p class="abzeichen hell">In English · From 1 January 2027</p>
<h3><img src="../wordloupe/symbol.png" alt="" width="64" height="64">Word Loupe</h3>
<p>A calm daily word search in large print. Tap the first and the last letter of a word, and it is found. No timer, no account, a home screen widget and holiday puzzles for your country.</p>
<p>For iPhone, iPad and Android. Free with ads, one purchase removes them.</p>
<p><a class="knopf gold" href="../wordloupe/">See Word Loupe {PFEIL}</a></p>
</div>
<ul class="vorzeige-bilder" aria-label="Pictures from Word Loupe">
<li><img src="../bilder/galerie-wordloupe-2.webp" alt="Large letters. Easy to read. Tap first and last letter." width="540" height="960" loading="lazy"></li>
<li><img src="../bilder/galerie-wordloupe-4.webp" alt="Text as big as you like. Up to extra large." width="540" height="960" loading="lazy"></li>
<li><img src="../bilder/galerie-wordloupe-6.webp" alt="Collect a picture every day. Your album grows." width="540" height="960" loading="lazy"></li>
</ul>
</div>
<h3 class="zwischen-titel">Also from us, in German</h3>
<p class="leise">These apps are written in German. We describe them here for everyone who would like to know what else we do.</p>
<ul class="app-karten">{karten}</ul>
</div></section>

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


if __name__ == "__main__":
    startseite()
    presse()
    print("fertig: en/index.html, wordloupe/press/index.html")
