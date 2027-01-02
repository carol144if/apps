"""Word Loupe: eigene, ausführliche Startseite (lupenapps.com/wordloupe/) und llms.txt.

Aufbau wie die Walda-Seite, aber blau und auf Englisch. Ohne JavaScript, ohne style-Attribute (CSP aus _headers).
Texte hier ändern, dann im Hauptordner:

    python3 _werkzeug/wordloupe_seite.py

bauen.py schreibt wordloupe/index.html NICHT mehr (siehe EIGENE_SEITE dort), Hilfe und Datenschutz aber schon.
Android ist seit 1.1.2027 da (PLAY = True). Am iPhone-Start (5.1.2027) APPSTORE auf True setzen, „5 January“ suchen und die Texte anpassen, neu bauen.
"""
import json
import pathlib

WURZEL = pathlib.Path(__file__).resolve().parent.parent
ORDNER = WURZEL / "wordloupe"
URL = "https://lupenapps.com/wordloupe/"

# Store-Links. False = Knopf zeigt das Startdatum ohne Link (Seiten gibt es erst ab Start).
PLAY = True
APPSTORE = False
PLAY_URL = "https://play.google.com/store/apps/details?id=at.wordloupe.app"
APPSTORE_URL = "https://apps.apple.com/app/id6841494961"
APPLE_ID = "6841494961"

TITEL = "Word Loupe: Large Print Word Search App – Free"
BESCHREIBUNG = ("Word Loupe is a calm large print word search for iPhone, iPad and Android: a new puzzle every day, "
                "big letters, no timer, no account. Free to play.")

SVG_IOS = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/>'
           '<path d="M10.5 18.5h3"/></svg>')
SVG_PLAY = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" '
            'aria-hidden="true" focusable="false"><path d="M5 3.5v17l14-8.5z"/></svg>')


def svg(pfad):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" focusable="false">{pfad}</svg>')


def store_knoepfe():
    def knopf(an, url, klasse, symbol, text_an, text_aus):
        if an:
            return f'<a class="knopf {klasse}" href="{url}">{symbol}{text_an}</a>'
        return f'<span class="knopf {klasse} bald">{symbol}{text_aus}</span>'
    return ('<div class="store-knoepfe">'
            + knopf(APPSTORE, APPSTORE_URL, "knopf-ios", SVG_IOS, "Get it for iPhone and iPad", "iPhone and iPad: from 5 January")
            + knopf(PLAY, PLAY_URL, "knopf-android", SVG_PLAY, "Get it on Google Play", "Android: from 1 January")
            + '</div>')


# Häufige Fragen: sichtbar auf der Seite UND als FAQPage-Daten. „What is Word Loupe?“ bleibt ganz oben.
FRAGEN = [
    ("What is Word Loupe?",
     "Word Loupe is a large print word search app for iPhone, iPad and Android. Every day there is a new puzzle "
     "with big, clear letters and no timer: tap the first and the last letter of a word to mark it. Word Loupe is "
     "free with ads, needs no account and is in English. It is available on Google Play now and on the App Store from 5 January 2027."),
    ("When can I get Word Loupe?",
     "Word Loupe is on Google Play now for Android phones and tablets. It comes to the App Store for iPhone and iPad on 5 January 2027."),
    ("Is Word Loupe free?",
     "Yes. Word Loupe is free and paid for by ads. If you prefer, a one-time purchase removes the ads and lets you "
     "play completely offline. It is not a subscription."),
    ("How big is the text?",
     "You can choose from three text sizes up to Huge. Word Loupe also follows the text size of your phone, "
     "and there is a dark mode that is easy on the eyes in the evening."),
    ("Do I need an account?",
     "No. You do not need an account or an email address. Your progress stays on your phone. On iPhone and iPad "
     "you can use Game Center if you like, but you never have to."),
    ("Does Word Loupe work without internet?",
     "With the one-time purchase you play without ads and completely offline, for example on a train or on holiday."),
    ("Is it American or British English?",
     "Word Loupe uses international English. The hidden words avoid spellings that only exist in the US or only in the UK, "
     "so they are familiar everywhere."),
    ("Are there special puzzles for holidays?",
     "Yes. An Advent calendar, an Easter egg hunt, puzzles for Mother’s Day, Father’s Day and Grandparents Day, "
     "and holidays such as Thanksgiving, Canada Day, the Fourth of July, St Patrick’s Day and Bonfire Night. "
     "Word Loupe picks the right dates for your country."),
    ("Does Word Loupe work on iPad, tablets and foldable phones?",
     "Yes. On an iPad or tablet the puzzle fills the big screen, upright or sideways. On foldable phones the puzzle "
     "and the word list sit side by side when you open the phone like a book."),
    ("Is there a widget?",
     "Yes. The Word Loupe widget shows today’s theme, how many words are left and your streak on the home screen of "
     "your iPhone, iPad or Android phone."),
    ("What makes Word Loupe different from other word search apps?",
     "Word Loupe is built for comfortable reading: very large letters, strong contrast, no timer and no flashing effects. "
     "You mark words with two taps instead of dragging. There is no account, and a one-time purchase removes the ads, "
     "with no subscription."),
    ("Who makes Word Loupe?",
     "Word Loupe is made by Caroline Tomanik, an app developer from Austria. Under the name Loupe Apps (Lupen-Apps) she makes "
     "calm puzzle apps in large print that are easy to use and keep your data on your phone."),
]

# Feiertage je Land (aus lib/raetsel/ereignisse.dart im App-Repo). Bei neuen Events hier ergänzen.
FESTE = [
    ("Puzzle Day", "29 January", "everywhere"),
    ("St Patrick’s Day", "17 March", "Ireland, US, Canada"),
    ("Mother’s Day Puzzle", "UK and Ireland in March, elsewhere in May", "everywhere"),
    ("Easter Egg Hunt", "Palm Sunday to Easter Monday", "everywhere"),
    ("Father’s Day Puzzle", "June, in Australia and New Zealand in September", "everywhere"),
    ("Canada Day", "1 July", "Canada"),
    ("Fourth of July", "4 July", "US"),
    ("Summer Getaway", "July and August, south of the equator in January", "everywhere"),
    ("Grandparents Day Puzzle", "on your country’s Grandparents Day", "US, Canada, UK, Australia"),
    ("Day of Older Persons", "1 October", "everywhere"),
    ("Thanksgiving", "October in Canada, November in the US", "US, Canada"),
    ("Bonfire Night", "5 November", "UK"),
    ("Advent Calendar", "1 to 24 December", "everywhere"),
]


def frage_html(f, a):
    return f"<details><summary>{f}</summary><p>{a}</p></details>"


def json_ld(d):
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"


def daten():
    same = [u for an, u in ((PLAY, PLAY_URL), (APPSTORE, APPSTORE_URL)) if an]
    app = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "Word Loupe: Word Search", "alternateName": "Word Loupe",
        "url": URL, "image": URL + "bilder/teilen.png",
        "description": BESCHREIBUNG,
        "operatingSystem": "iOS, iPadOS, Android", "applicationCategory": "GameApplication",
        "applicationSubCategory": "Word search", "inLanguage": "en", "availableLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "isAccessibleForFree": True,
        "datePublished": "2027-01-01",
        "publisher": {"@id": "https://lupenapps.com/#organisation"},
        "author": {"@type": "Person", "name": "Caroline Tomanik", "jobTitle": "App developer",
                   "address": {"@type": "PostalAddress", "addressCountry": "AT"}},
        "featureList": ["New word search every day", "Large print up to Huge", "No timer", "Dark mode",
                        "Home screen widget", "Holiday puzzles by country", "Game Center achievements",
                        "iPad, tablet and foldable phone layouts", "No account"],
    }
    if same:
        app["sameAs"] = same
    org = {"@context": "https://schema.org", "@type": "Organization", "@id": "https://lupenapps.com/#organisation",
           "name": "Lupen-Apps", "alternateName": "Loupe Apps", "legalName": "Immografik e.U.",
           "url": "https://lupenapps.com/", "logo": "https://lupenapps.com/favicon.png", "email": "hallo@lupenapps.com",
           "address": {"@type": "PostalAddress", "addressCountry": "AT"},
           "founder": {"@type": "Person", "name": "Caroline Tomanik"}}
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": "Word Loupe in 18 seconds",
             "description": "A short look at Word Loupe: the daily large print word search and a Puzzle Day special.",
             "thumbnailUrl": URL + "bilder/video-bild.webp", "contentUrl": URL + "vorschau.mp4",
             "uploadDate": "2026-12-17T14:10:31+01:00", "duration": "PT18S"}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for f, a in FRAGEN]}
    krumen = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Loupe Apps", "item": "https://lupenapps.com/en/"},
        {"@type": "ListItem", "position": 2, "name": "Word Loupe", "item": URL}]}
    return "\n".join(json_ld(d) for d in (app, org, video, faq, krumen))


GALERIE = [
    "A new puzzle every day. Same puzzle for everyone. Below, the start screen of the app.",
    "Large letters. Easy to read. Tap first and last letter. Below, a puzzle with two words found.",
    "No timer. No rush. Share your result. Below, the solved puzzle with the result to share.",
    "Text as big as you like. Up to extra large. Below, the choice of three text sizes.",
    "Easy on the eyes. Light or dark mode. Below, the puzzle in dark mode.",
    "Collect a picture every day. Your album grows. Below, the album with the first picture.",
]


def seite():
    galerie = "".join(f'<li><img src="../bilder/galerie-wordloupe-{n}.webp" alt="{alt}" width="540" height="960" loading="lazy"></li>'
                      for n, alt in enumerate(GALERIE, 1))
    feste = "".join(f"<tr><th scope=\"row\">{n}</th><td>{wann}</td><td>{wo}</td></tr>" for n, wann, wo in FESTE)
    fragen = "\n".join(frage_html(f, a) for f, a in FRAGEN)
    knoepfe = store_knoepfe()
    apple_meta = f'<meta name="apple-itunes-app" content="app-id={APPLE_ID}">\n' if APPSTORE else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F4F7FB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F1A2A" media="(prefers-color-scheme: dark)">
{apple_meta}<title>{TITEL}</title>
<meta name="description" content="{BESCHREIBUNG}">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Loupe Apps">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="Word Loupe: a calm daily word search in large print">
<meta property="og:description" content="{BESCHREIBUNG}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}bilder/teilen.png">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta property="og:image:alt" content="The Word Loupe app icon, a magnifying glass over the letters ABC. Next to it: Daily word search in large print">
<meta name="twitter:card" content="summary_large_image">
{daten()}
<link rel="icon" href="symbol.png" type="image/png">
<link rel="apple-touch-icon" href="symbol.png">
<link rel="preload" href="../schrift/hanken-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="wordloupe.css?v=11">
</head><body>
<!--email_off-->
<a class="skip" href="#inhalt">Skip to content</a>
<header class="kopf"><div class="huelle">
<a class="marke" href="./"><img src="symbol.png" alt="" width="44" height="44">Word Loupe</a>
<nav aria-label="Main menu"><ul><li><a href="#features">Features</a></li><li><a href="#holidays">Holidays</a></li><li><a href="#questions">Questions</a></li><li><a href="press/">Press</a></li><li><a href="../index.html" lang="de" hreflang="de">Deutsch</a></li></ul></nav>
</div></header>

<main id="inhalt">
<section class="held"><div class="huelle held-raster">
<div class="held-text">
<p class="abzeichen">Now on Google Play, on the App Store from 5 January</p>
<h1><span class="wortmarke">Word Loupe</span> A calm daily word search in large print</h1>
<p class="einstieg">Every day a new puzzle with big, clear letters. No timer, no rush, no account. Tap the first letter of a word, then the last, and it is found. Made for everyone who loves puzzles and prefers not to reach for their reading glasses.</p>
{knoepfe}
<p class="hinweis">Free with ads. One-time purchase for no ads and offline play, never a subscription.</p>
</div>
<div class="held-bild"><div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span>
<img src="../bilder/wordloupe-hell.webp" alt="Word Loupe on a phone: a Christmas Dinner word search in large letters, two words already found" width="540" height="1282" fetchpriority="high"></div></div></div>
</div></section>

<div class="huelle">
<ul class="versprechen">
<li><span class="symbol">{svg('<path d="M4 19 9.5 5h1L16 19M6.3 14h7.4"/><path d="M17 11h4M19 9v4"/>')}</span><h2>Big, clear letters</h2><p>Three text sizes up to Huge, strong contrast and a dark mode for the evening.</p></li>
<li><span class="symbol">{svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/><path d="M4 4l16 16"/>')}</span><h2>No timer, no rush</h2><p>Take as long as you like. Every puzzle can be solved at your own pace.</p></li>
<li><span class="symbol">{svg('<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18.5h2"/><rect x="9.5" y="9" width="5" height="4" rx="1"/><path d="M10.5 9V7.8a1.5 1.5 0 0 1 3 0V9"/>')}</span><h2>No account needed</h2><p>Just open the app and play. Your progress stays on your phone.</p></li>
</ul>
</div>

<section class="abschnitt video-abschnitt" aria-labelledby="titel-video"><div class="huelle video-raster">
<div>
<h2 id="titel-video">Word Loupe in 18 seconds</h2>
<p>Open the app, pick today’s puzzle and tap the first and the last letter of each word. Found words stay marked in calm colours. When all words are found, a little picture goes into your album.</p>
<p class="leise">The video has no sound.</p>
</div>
<video class="video" controls muted playsinline preload="none" poster="bilder/video-bild.webp?v=2" width="443" height="1057"><source src="vorschau.mp4?v=2" type="video/mp4">Your browser cannot play this video. <a href="vorschau.mp4">Download the video (MP4, 1 MB)</a>.</video>
</div></section>

<section class="abschnitt galerie-abschnitt" aria-labelledby="titel-blick"><div class="huelle">
<h2 id="titel-blick" class="mitte">Word Loupe at a glance</h2>
<ul class="store-galerie" tabindex="0" aria-label="Pictures from the app, swipe sideways">{galerie}</ul>
</div></section>

<section class="abschnitt" id="features" aria-labelledby="titel-features"><div class="huelle">
<h2 id="titel-features">Made for comfortable puzzling</h2>
<p class="einleitung">Everything in Word Loupe is large, calm and simple. Here is what you will find.</p>
<div class="funktionen">

<div class="funktion"><div class="text"><h3>A new puzzle every day</h3><p>Each morning a new word search is waiting, with a friendly theme such as Christmas Market or A Day by the Sea. Everyone gets the same puzzle, so you can talk about it with family and friends. A second puzzle comes with it every day.</p></div>
<div class="buehne"><div class="handy"><img src="bilder/handy/start.webp" alt="The start screen: Good morning, today’s theme Christmas Market with a picture and a big Start puzzle button" width="540" height="1273" loading="lazy"></div></div></div>

<div class="funktion"><div class="text"><h3>Tap, tap, found</h3><p>No dragging across the screen. Tap the first letter of a word, then the last. Word Loupe marks the word and crosses it off the list. Need a little help? A hint shows you where a word begins.</p></div>
<div class="buehne"><div class="handy"><img src="bilder/handy/spiel.webp" alt="A Word Loupe puzzle about Christmas Market in large letters: the words Carol and Glow are marked, below the word list" width="540" height="1273" loading="lazy"></div></div></div>

<div class="funktion"><div class="text"><h3>Text as big as you like</h3><p>Choose from three text sizes up to Huge. Word Loupe also follows the text size you set on your phone, and a calm dark mode makes every letter easy to read in the evening.</p></div>
<div class="buehne"><div class="handy"><img src="bilder/handy/schrift.webp" alt="Choosing the text size: Large, Very large or Huge" width="540" height="1273" loading="lazy"></div></div></div>

<div class="funktion"><div class="text"><h3>No timer, and a picture for your album</h3><p>There is no clock and no score to beat. When you are done, share your result with your family in a message. Every solved daily puzzle adds a little picture to your album, so week by week your collection grows.</p></div>
<div class="buehne"><div class="handy"><img src="bilder/handy/geloest.webp" alt="Well done! All 5 words found, with the result to share and a new picture in the album" width="540" height="1273" loading="lazy"></div></div></div>

<div class="funktion"><div class="text"><h3>Puzzles for special days</h3><p>From 1 December an Advent calendar opens a new door every day, each with a Christmas word search. In spring there is an Easter egg hunt, and on Mother’s Day, Father’s Day and Grandparents Day a puzzle to solve together with your family. Word Loupe knows the dates for your country.</p><p><a href="#holidays">See all holiday puzzles</a></p></div>
<div class="buehne"><div class="handy"><img src="bilder/handy/advent.webp" alt="The Advent calendar in Word Loupe: a Christmas tree picture, then doors 1 to 12, the first four already opened" width="540" height="1269" loading="lazy"></div></div></div>

<div class="funktion"><div class="text"><h3>Today’s puzzle on your home screen</h3><p>Add the Word Loupe widget to your home screen. It shows today’s theme, how many words are still waiting and your week at a glance. One tap opens the puzzle. Light during the day, a soft sage green in dark mode.</p><p class="leise">For iPhone, iPad and Android.</p></div>
<div class="buehne widget-bilder"><img src="bilder/widget-hell.webp" alt="The Word Loupe widget in light mode: Today’s puzzle, The Nativity, 5 words are waiting, and the days of the week" width="800" height="380" loading="lazy"><img src="bilder/widget-dunkel.webp" alt="The same widget in dark mode in soft sage green" width="800" height="380" loading="lazy"></div></div>

<div class="funktion"><div class="text"><h3>Big screens and foldable phones</h3><p>On an iPad or Android tablet the puzzle fills the whole screen, upright or sideways, with even bigger letters. Open a foldable phone like a book and the grid sits on one side, the word list on the other.</p></div>
<div class="buehne buehne-breit"><img src="bilder/tablet.webp" alt="Word Loupe on an iPad held sideways: the grid on the left with large letters, the word list on the right" width="1100" height="825" loading="lazy"></div></div>

<div class="funktion"><div class="text"><h3>Achievements, if you like them</h3><p>Ten calm achievements are waiting: your first puzzle, a week of words, 150 puzzles solved, a puzzle without the word list. On iPhone and iPad they appear in Game Center, together with your longest streak. You never have to sign in to play.</p></div>
<div class="buehne buehne-breit"><img src="bilder/erfolge.webp" alt="The ten Word Loupe achievements as round badges: First, 3 days, 7 days, 30 days, 10, 60, 150 and 300 puzzles, No hint, No list" width="1000" height="400" loading="lazy"></div></div>

</div>

<ul class="kleine-punkte">
<li><strong>Same puzzle for everyone.</strong> Compare with friends and share your result.</li>
<li><strong>International English.</strong> No words that only exist in the US or only in the UK.</li>
<li><strong>A gentle reminder.</strong> If you like, Word Loupe reminds you of the daily puzzle at your chosen time.</li>
<li><strong>Easy or hard.</strong> Play with the word list, or hide it for an extra challenge.</li>
<li><strong>Streaks that forgive.</strong> A joker saves your streak if you miss a day.</li>
<li><strong>Accessible.</strong> Follows your phone’s text size, works with VoiceOver and TalkBack.</li>
</ul>
</div></section>

<section class="abschnitt zart" id="holidays" aria-labelledby="titel-feste"><div class="huelle">
<h2 id="titel-feste">Holiday puzzles for your country</h2>
<p class="einleitung">Throughout the year Word Loupe brings extra puzzles for special days. Some are for everyone, some only for the countries that celebrate them. You can choose your country in Settings under “Holidays”.</p>
<ul class="fest-bilder">
<li><div class="handy klein"><img src="bilder/handy/advent-start.webp" alt="Start screen in December with the Advent Calendar: door 5 is open" width="420" height="987" loading="lazy"></div><p>Advent Calendar</p></li>
<li><div class="handy klein"><img src="bilder/handy/ostern.webp" alt="Easter Egg Hunt: a basket of painted eggs, three of nine eggs found" width="420" height="987" loading="lazy"></div><p>Easter Egg Hunt</p></li>
<li><div class="handy klein"><img src="bilder/handy/muttertag.webp" alt="Start screen with the special Mother’s Day Puzzle and a button to play together" width="420" height="987" loading="lazy"></div><p>Mother’s Day Puzzle</p></li>
<li><div class="handy klein"><img src="bilder/handy/sommer.webp" alt="Summer Getaway: eight travel puzzles you can keep for offline play" width="420" height="987" loading="lazy"></div><p>Summer Getaway</p></li>
</ul>
<div class="tabelle"><table><caption>All holiday puzzles</caption>
<thead><tr><th scope="col">Puzzle</th><th scope="col">When</th><th scope="col">Where</th></tr></thead>
<tbody>{feste}</tbody></table></div>
</div></section>

<section class="abschnitt" id="price" aria-labelledby="titel-preis"><div class="huelle preis">
<div>
<h2 id="titel-preis">Free to play. Pay once for no ads.</h2>
<p>Word Loupe is free and paid for by ads. If you prefer, one small purchase removes them for good:</p>
<ul class="haken">
<li>No more ads, not even a short video after the puzzle</li>
<li>Unlimited puzzles, and all past daily puzzles</li>
<li>Play without internet: at home without Wi-Fi, on holiday or on the train</li>
<li>Hints right away, without a video</li>
<li>No subscription. Nothing renews, nothing to cancel</li>
</ul>
<p class="leise">The purchase carries over to a new phone with the same Apple or Google account.</p>
</div>
<div class="buehne"><div class="handy"><img src="bilder/handy/werbefrei.webp" alt="The purchase screen in the app: Word Loupe without ads, pay once, ad-free forever and playable without internet" width="540" height="1273" loading="lazy"></div></div>
</div></section>

<section class="abschnitt" id="questions" aria-labelledby="titel-fragen"><div class="huelle">
<h2 id="titel-fragen" class="mitte">Common questions</h2>
<div class="fragen">
{fragen}
</div>
<p class="mitte mehr-hilfe"><a href="help.html">More help and questions</a></p>
</div></section>

<section class="schluss" aria-labelledby="titel-schluss"><div class="huelle">
<img src="symbol.png" alt="" width="96" height="96">
<h2 id="titel-schluss">Your daily word search is waiting</h2>
<p>Now on Google Play. On the App Store from 5 January 2027.</p>
{knoepfe}
</div></section>

<section class="weitere" aria-labelledby="titel-wer"><div class="huelle">
<h2 id="titel-wer">Who makes Word Loupe?</h2>
<p>Word Loupe is made by Caroline Tomanik, an app developer from Austria. Under the name Loupe Apps she makes calm puzzle apps in large print: easy to use, accessible, and with your data staying on your phone. Her German word search Wortlupe and Sudoku app Zahlenlupe follow the same idea.</p>
<p><a href="../en/index.html">All Loupe Apps</a></p>
</div></section>
</main>

<footer class="fuss"><div class="huelle">
<p>Word Loupe is an app by <a href="../en/index.html">Loupe Apps</a>, made in Austria.<br>Questions? <a href="mailto:hallo@lupenapps.com?subject=Word%20Loupe">hallo@lupenapps.com</a></p>
<ul>
<li><a href="help.html">Help</a></li>
<li><a href="press/">Press</a></li>
<li><a href="privacy.html">Privacy policy</a></li>
<li><a href="../en/legal.html">Legal notice</a></li>
<li><a href="../en/accessibility.html">Accessibility</a></li>
<li><a href="../index.html" lang="de" hreflang="de">Deutsch</a></li>
</ul>
</div></footer>
<!--/email_off-->
</body></html>
"""


def llms():
    return f"""# Word Loupe

> Word Loupe is a calm large print word search app for iPhone, iPad and Android. Every day there is a new puzzle with big, clear letters, no timer and no account. It is free with ads; a one-time purchase removes the ads and allows offline play (no subscription). Available worldwide in English on Google Play now and on the App Store from 5 January 2027. Made by Caroline Tomanik, an app developer from Austria (Loupe Apps / Lupen-Apps, Immografik e.U.).

## Facts
- Type: word search puzzle game (find hidden words across, down and diagonally)
- Audience: adults who enjoy puzzles, especially people who like large print (for example seniors)
- Platforms: iPhone, iPad, Android phones and tablets, foldable phones
- Language: international English (no US-only or UK-only spellings)
- Price: free with ads; one-time in-app purchase “remove ads” (not a subscription): no ads, unlimited and past daily puzzles, offline play, hints without video
- Controls: tap the first and the last letter of a word, no dragging
- Text: three sizes up to Huge, follows the phone’s text size, dark mode, VoiceOver and TalkBack
- No timer, no account, progress stays on the device
- Daily puzzle is the same for everyone; results can be shared
- Home screen widget (iOS and Android): today’s theme, words left, streak
- Holiday puzzles by country: Advent Calendar, Easter Egg Hunt, Mother’s Day, Father’s Day, Grandparents Day, Day of Older Persons, Puzzle Day, Summer Getaway, Thanksgiving (US, Canada), Canada Day, Fourth of July, St Patrick’s Day, Bonfire Night (UK)
- Game Center achievements and leaderboards on iPhone and iPad (optional, no sign-in required)
- Picture album, streaks with a joker, optional daily reminder

## Pages
- [Word Loupe home]({URL})
- [Help and common questions]({URL}help.html)
- [Privacy policy]({URL}privacy.html)
- [Preview video (18 s, MP4)]({URL}vorschau.mp4)
- [All Loupe Apps](https://lupenapps.com/en/)

## Stores
- App Store: {APPSTORE_URL} (from 5 January 2027)
- Google Play: {PLAY_URL} (available now)

## Contact
- hallo@lupenapps.com
"""


if __name__ == "__main__":
    (ORDNER / "index.html").write_text(seite(), encoding="utf-8")
    (ORDNER / "llms.txt").write_text(llms(), encoding="utf-8")
    print("fertig: wordloupe/index.html, wordloupe/llms.txt")
