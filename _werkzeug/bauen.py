#!/usr/bin/env python3
"""Baut die Dach-Webseite lupenapps.com (statisch, ohne Abhängigkeiten).

Aufruf im Hauptordner des Repos:  python3 _werkzeug/bauen.py
Alle Seiten verwenden relative Links, damit sie unter https://lupenapps.com/
und unter https://carol144if.github.io/apps/ gleich funktionieren.

Neue Store-Links: unten in APPS bei "play" bzw. "appstore" eintragen und neu bauen.
"""
import os
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
DOMAIN = "https://lupenapps.com"
MAIL = "hallo@lupenapps.com"
SUPPORT = "hallo@lupenapps.com"
TELEFON = "+43 681 81816131"
TELEFON_LINK = "+4368181816131"
ALT_MAIL = "michcar.tom@gmail.com"
STAND_DE = "1. Dezember 2026"
STAND_EN = "1 December 2026"
STAND_TECHNIK = "3. Dezember 2026"
ADMOB_PUBLISHER = "pub-6153033341491688"

ANSCHRIFT_DE = (f'Caroline Tomanik<br>Alfons Petzold-Straße 48<br>2130 Mistelbach<br>Österreich'
                f'<br><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a>'
                f'<br>Telefon: <a href="tel:{TELEFON_LINK}">{TELEFON}</a>')
ANSCHRIFT_EN = (f'Caroline Tomanik<br>Alfons Petzold-Straße 48<br>2130 Mistelbach<br>Austria'
                f'<br><br>Email: <a href="mailto:{MAIL}">{MAIL}</a>'
                f'<br>Phone: <a href="tel:{TELEFON_LINK}">{TELEFON}</a>')

# ---------------------------------------------------------------------------
# Apps. play/appstore: vollständiger Link oder None (dann "bald erhältlich").
# ---------------------------------------------------------------------------
APPS = [
    dict(ordner="wortlupe", name="Wortlupe", sprache="de",
         kurz="Täglich ein ruhiges Wortsuchrätsel in großer Schrift.",
         kurz_en="A calm daily word search in large print (in German).",
         play="https://play.google.com/store/apps/details?id=at.wortlupe.app",
         appstore=None,
         # Bis zum Store-Start statt der Knöpfe das Datum zeigen. Am 1.1.2027 löschen und neu bauen.
         ab="1. Jänner 2027", ab_en="1 January 2027",
         hilfe="hilfe.html", datenschutz="datenschutz.html",
         punkte=["Jeden Tag ein neues Rätsel, gleich für alle",
                 "Wörter für Deutschland, Österreich und die Schweiz",
                 "Drei Schriftgrößen bis Riesig, dazu ein dunkler Modus",
                 "Auch auf Tablets und dem iPad, hochkant und quer",
                 "Kein Konto, keine Anmeldung"]),
    dict(ordner="zahlenlupe", name="Zahlenlupe", sprache="de",
         kurz="Täglich ein ruhiges Sudoku in großer Schrift.",
         kurz_en="A calm daily sudoku in large print (in German).",
         play=None, appstore=None,
         # Store-Start wie Wortlupe am 1.1.2027: dann Store-Links eintragen, "ab" löschen und neu bauen.
         ab="1. Jänner 2027", ab_en="1 January 2027",
         hilfe="hilfe.html", datenschutz="datenschutz.html",
         punkte=["Jeden Tag ein neues Sudoku, in drei Schwierigkeiten",
                 "Große, klare Ziffern und große Tasten",
                 "Drei Schriftgrößen bis Riesig, dazu ein dunkler Modus",
                 "Auch auf Tablets und dem iPad, hochkant und quer",
                 "Kein Konto, keine Anmeldung"]),
    dict(ordner="wordloupe", name="Word Loupe", sprache="en",
         kurz="A calm daily word search in large print.",
         kurz_de="Täglich ein ruhiges Wortsuchrätsel in großer Schrift (auf Englisch).",
         play=None, appstore=None,
         hilfe="help.html", datenschutz="privacy.html",
         punkte=["A new puzzle every day, the same for everyone",
                 "International English: no US or UK-only spellings",
                 "Big text up to Huge, plus a dark mode",
                 "No account, no sign-in"]),
    # versteckt=True: App erscheint nirgends auf der Webseite (keine Karte, kein Link, nicht in der Sitemap,
    # "noindex" für Google). Ihre Seiten bleiben unter der direkten Adresse erreichbar (Datenschutz-Link im Store).
    # Zum Zeigen einfach versteckt=True löschen und neu bauen.
    dict(ordner="codeloupe", name="Code Loupe", sprache="en", versteckt=True,
         kurz="A daily codeword puzzle in large print.",
         kurz_de="Täglich ein Codewort-Rätsel in großer Schrift (auf Englisch).",
         play=None, appstore=None,
         hilfe="help.html", datenschutz="privacy.html",
         punkte=["A new codeword puzzle every day, the same for everyone",
                 "Every puzzle has exactly one solution",
                 "Big letters and big keys, plus a dark mode",
                 "No account, no sign-in"]),
    dict(ordner="techniklupe", name="Techniklupe", sprache="de", art="hilfe", versteckt=True,
         kurz="Handy, Fernseher und WLAN Schritt für Schritt erklärt, in großer Schrift.",
         kurz_en="Phone, TV and Wi-Fi explained step by step, in large print (in German).",
         play=None, appstore=None,
         hilfe="hilfe.html", datenschutz="datenschutz.html",
         punkte=["Jeder Schritt einzeln, mit Zeichnung und „Schritt 2 von 5“",
                 "Vorlesen auf Knopfdruck",
                 "Klappt es nicht, mit einem Tipp eine vertraute Person anrufen",
                 "Funktioniert ohne Internet, kein Konto, keine Anmeldung"]),
]

# ---------------------------------------------------------------------------
# Weitere Apps von uns (keine Rätsel-Apps, eigene Webseite oder noch keine).
# Erscheinen auf der Startseite erst, wenn "sichtbar=True" gesetzt ist (Caroline 11.12.2026:
# erst ab dem Store-Start). Zum Zeigen: sichtbar=True, ggf. Link eintragen, neu bauen.
# Vorschau ohne Commit: WEITERE_VORSCHAU=1 python3 _werkzeug/bauen.py
# ---------------------------------------------------------------------------
WEITERE = [
    dict(name="Walda", sichtbar=True, symbol="walda/symbol.png",
         text="Ein kleiner Igel für gute und schwere Tage: Stimmungstagebuch, kleine Ziele und Abendfragen. "
              "Ohne Druck, ohne Konto, ohne Werbung.",
         link="https://walda.lupenapps.com/", link_text="Mehr über Walda"),
    dict(name="Gärtnermond", sichtbar=True, symbol="bilder/weitere/gaertnermond.png",
         text="Garten- und Mondkalender: Jeden Tag sehen, was im Garten oder auf dem Balkon zu tun ist, "
              "mit Frostwarnung, Mond- und Bauernkalender. Für Deutschland, Österreich und die Schweiz.",
         link="gaertnermond/", link_text="Mehr über Gärtnermond"),
]


def weitere_apps():
    zeigen = [w for w in WEITERE if w["sichtbar"] or os.environ.get("WEITERE_VORSCHAU")]
    if not zeigen:
        return ""
    def karte(w):
        mehr = (f'<p class="links"><a href="{w["link"]}">{w["link_text"]}</a></p>' if w["link"]
                else '<p class="leise">Bald bei Google Play und im App Store.</p>')
        return (f'<li class="karte app"><img src="{w["symbol"]}" alt="" width="72" height="72">'
                f'<div><h3>{w["name"]}</h3><p>{w["text"]}</p>{mehr}</div></li>')
    return ('<section aria-labelledby="weitere"><h2 id="weitere" class="zwischen">Weitere Apps von uns</h2>'
            '<p class="einstieg">Nicht nur Rätsel: Auch diese Apps kommen von uns.</p>'
            '<ul class="apps">' + "".join(karte(w) for w in zeigen) + "</ul></section>")


# ---------------------------------------------------------------------------
# Suchmaschinen (Google): Titel, Beschreibung, Einleitung und Fragen je App.
# Titel höchstens ~60 Zeichen, Beschreibung ~150 Zeichen, wichtigstes Suchwort vorne.
# Suchwörter DE: Wortsuche, Wortsuchrätsel, Buchstabensalat, Suchsel, Wortgitter,
# Sudoku, große Schrift, große Zahlen, für Senioren, kostenlos, täglich, Android, iPhone.
# ---------------------------------------------------------------------------
SEO = {
    "wortlupe": dict(
        titel="Wortlupe: Wortsuche in großer Schrift – gratis App",
        beschreibung="Wortsuchrätsel in großer Schrift: jeden Tag ein neues Suchsel (Buchstabensalat) "
                     "für Android und iPhone. Gratis, ohne Konto, gut lesbar für Senioren.",
        kategorie="GameApplication", genre="Wortsuche",
        einleitung="Wortlupe ist eine Wortsuche-App in großer Schrift für Android-Handys, das iPhone, Tablets und das iPad. "
                   "Jeden Tag wartet ein neues Wortsuchrätsel, auch Suchsel, Buchstabensalat oder Wortgitter genannt: "
                   "Im Buchstabenfeld verstecken sich Wörter zu einem Thema, waagrecht, senkrecht und diagonal. "
                   "Große Buchstaben, starke Kontraste und einfache Bedienung machen die App angenehm für alle, "
                   "die gern rätseln, besonders für Seniorinnen und Senioren und Menschen ab 50.",
        fragen=[("Ist Wortlupe kostenlos?",
                 "Ja. Wortlupe ist gratis und wird durch Werbung finanziert. Mit einem einmaligen Kauf spielen Sie ohne Werbung und ganz ohne Internet, es ist kein Abo."),
                ("Kann ich Wortlupe auf dem Tablet oder iPad spielen?",
                 "Ja. Wortlupe läuft auf Android-Tablets und dem iPad, hochkant und quer. Im Querformat ordnet sich die App neu an, damit alles groß und gut erreichbar bleibt."),
                ("Kann ich Wortlupe ohne Internet spielen?",
                 "Mit dem Kauf „Ohne Werbung“ spielen Sie ganz ohne Internet. In der Gratis-Version braucht ein neues Rätsel kurz eine Internetverbindung."),
                ("Wie groß ist die Schrift?",
                 "Sie wählen zwischen Groß, Sehr groß und Riesig. Zusätzlich folgt die App der Schriftgröße Ihres Handys."),
                ("Gibt es Wortlupe auch als Buch?",
                 "Ja, das Rätselbuch „Wortlupe“ mit Wortsuchrätseln in großer Schrift gibt es als Taschenbuch bei Amazon.")]),
    "zahlenlupe": dict(
        titel="Zahlenlupe: Sudoku in großer Schrift – gratis App",
        beschreibung="Sudoku mit großen Zahlen: jeden Tag ein neues Sudoku für Android und iPhone, "
                     "von leicht bis knifflig. Gratis, ohne Konto, gut lesbar für Senioren.",
        kategorie="GameApplication", genre="Sudoku",
        einleitung="Zahlenlupe ist eine Sudoku-App mit großen Zahlen für Android-Handys, das iPhone, Tablets und das iPad. "
                   "Jeden Tag gibt es ein neues Tagesrätsel in der Schwierigkeit Ihrer Wahl, von leichtem Sudoku bis knifflig. "
                   "Große Ziffern, große Tasten, Notizen und Tipps mit Erklärung machen Sudoku angenehm, "
                   "besonders für Seniorinnen und Senioren und alle, die gern ohne Lesebrille rätseln.",
        fragen=[("Ist Zahlenlupe kostenlos?",
                 "Ja. Zahlenlupe ist gratis und wird durch Werbung finanziert. Mit einem einmaligen Kauf spielen Sie ohne Werbung und ganz ohne Internet, es ist kein Abo."),
                ("Kann ich Zahlenlupe auf dem Tablet oder iPad spielen?",
                 "Ja. Zahlenlupe läuft auf Android-Tablets und dem iPad, hochkant und quer. Im Querformat ordnet sich die App neu an, damit alles groß und gut erreichbar bleibt."),
                ("Kann ich Zahlenlupe ohne Internet spielen?",
                 "Mit dem Kauf „Ohne Werbung“ spielen Sie ganz ohne Internet. In der Gratis-Version braucht ein neues Rätsel kurz eine Internetverbindung."),
                ("Welche Schwierigkeiten gibt es?",
                 "Sie wählen in den Einstellungen, wie schwer das tägliche Sudoku sein soll, von leicht bis knifflig."),
                ("Hilft mir die App, wenn ich nicht weiterkomme?",
                 "Ja. Ein Tipp zeigt Schritt für Schritt, welches Feld als Nächstes passt und warum.")]),
    "techniklupe": dict(
        titel="Techniklupe: Handy, Fernseher und WLAN einfach erklärt",
        beschreibung="Technik-Hilfe in großer Schrift: Handy, Fernseher und WLAN Schritt für Schritt erklärt, "
                     "mit Vorlesen. Für Senioren, ohne Internet, kostenlos und ohne Werbung.",
        kategorie="ReferenceApplication", genre="Technik-Hilfe",
        einleitung="Die Techniklupe erklärt Handy, Fernseher und WLAN Schritt für Schritt in großer Schrift. "
                   "Jede Anleitung zeigt immer nur einen Schritt, mit Zeichnung und Vorlesen auf Knopfdruck. "
                   "So richten Seniorinnen und Senioren ihr Smartphone, den Fernseher oder das WLAN in Ruhe selbst ein.",
        fragen=[("Kostet die Techniklupe etwas?",
                 "Nein. Die Techniklupe ist kostenlos und zeigt keine Werbung."),
                ("Brauche ich Internet?",
                 "Nein. Alle Anleitungen sind in der App gespeichert.")]),
    "wordloupe": dict(
        titel="Word Loupe: Large Print Word Search – Free App",
        beschreibung="Large print word search for Android and iPhone: a new puzzle every day, big letters, "
                     "high contrast. Free, no account, easy to read for seniors.",
        kategorie="GameApplication", genre="Word search",
        einleitung="Word Loupe is a large print word search app for Android phones and iPhone. "
                   "Every day there is a new word search puzzle: find the hidden words across, down and diagonally. "
                   "Big letters, strong contrast and simple taps make it comfortable for everyone who enjoys puzzles, "
                   "especially seniors and anyone who prefers not to reach for their reading glasses.",
        fragen=[("Is Word Loupe free?",
                 "Yes. Word Loupe is free and paid for by ads. With a one-time purchase you play without ads and completely offline. It is not a subscription."),
                ("How big is the text?",
                 "Choose from three text sizes up to Huge. The app also follows your phone’s text size.")]),
    "codeloupe": dict(
        titel="Code Loupe: Large Print Codeword Puzzle – Free App",
        beschreibung="Large print codeword puzzles for Android and iPhone: a new puzzle every day with exactly one solution. "
                     "Free, no account, easy to read for seniors.",
        kategorie="GameApplication", genre="Codeword",
        einleitung="Code Loupe is a large print codeword puzzle app (also called codebreaker or cipher crossword) "
                   "for Android phones and iPhone. Every day there is a new puzzle with exactly one solution. "
                   "Big letters, big keys and strong contrast make it comfortable for seniors and everyone who loves word puzzles.",
        fragen=[("Is Code Loupe free?",
                 "Yes. Code Loupe is free and paid for by ads. With a one-time purchase you play without ads and completely offline. It is not a subscription.")]),
}

# Bildschirmfotos im Handy-Rahmen (bilder/<ordner>-hell.webp und -dunkel.webp, 540×1170).
# Neue App: Bildschirmfotos dort ablegen und hier den Alternativtext eintragen.
BILDER = {
    "wortlupe": "Wortlupe am Handy: Wortsuchrätsel zum Thema Apfel und Birne mit großen Buchstaben, drei von fünf Wörtern gefunden",
    "zahlenlupe": "Zahlenlupe am Handy: Sudoku mit großen Zahlen, ein Feld ist ausgewählt, darunter große Zifferntasten",
    "wordloupe": "Word Loupe on a phone: a Christmas Dinner word search in large letters, two words already found",
}

# Kurze Vorschau im Handy: erst die Startseite der App, dann wischt das Spiel herein (nur CSS, einmal, unter 3 Sekunden).
# Gibt es bilder/<ordner>-start-hell.webp, wird die Vorschau gezeigt, sonst nur das Spiel-Foto.

# Bildergalerie (die Store-Vorschaubilder, bilder/galerie-<ordner>-<n>.webp, 540×960).
# Der Alternativtext enthält den Text, der im Bild steht.
GALERIE = {
    "wortlupe": [
        "Jeden Tag ein neues Rätsel. Ruhig, ohne Zeitdruck. Leicht, mittel oder knifflig. Darunter die Startseite der App.",
        "Antippen statt Wischen. Ersten Buchstaben antippen, dann den letzten. Fertig. Darunter ein Rätsel mit gefundenen Wörtern.",
        "Schrift so groß, wie Sie möchten. Mit einem Tipp einstellbar. Darunter das Rätsel in sehr großer Schrift.",
        "Geschafft! Mit der Familie teilen. Für jedes Rätsel ein Bild für Ihr Album.",
        "Auch dunkel, sanft für die Augen. Angenehm am Abend. Darunter das Rätsel im dunklen Modus.",
        "Mit Kauf auch ohne Internet. Einmal 5,99 Euro, kein Abo. Im Zug, im Garten, im Urlaub. Flugmodus? Kein Problem.",
    ],
    "wordloupe": [
        "A new puzzle every day. Same puzzle for everyone. Below, the start screen of the app.",
        "Large letters. Easy to read. Tap first and last letter. Below, a puzzle with two words found.",
        "No timer. No rush. Share your result. Below, the solved puzzle with the result to share.",
        "Text as big as you like. Up to extra large. Below, the choice of three text sizes.",
        "Easy on the eyes. Light or dark mode. Below, the puzzle in dark mode.",
        "Collect a picture every day. Your album grows. Below, the album with the first picture.",
    ],
    "zahlenlupe": [
        "Jeden Tag ein neues Sudoku. Ruhig, ohne Zeitdruck. Leicht, mittel oder knifflig. Darunter die Startseite der App.",
        "Große Zahlen, große Tasten. Feld antippen, Zahl antippen. Fertig.",
        "Schrift so groß, wie Sie möchten. Auch mit großer Handyschrift gut spielbar.",
        "Ihr Fortschritt auf einen Blick. Nur für Sie, ohne Rangliste. Darunter ein Kalender mit gelösten Tagesrätseln.",
        "Auch dunkel, sanft für die Augen. Angenehm am Abend. Darunter das Sudoku im dunklen Modus.",
        "Mit Kauf auch ohne Internet. Einmal kaufen, kein Abo. Im Zug, im Garten, im Urlaub. Flugmodus? Kein Problem.",
    ],
}


def galerie(ordner, hoch="", nummern=range(1, 7), paare=None):
    """paare: [(ordner, n), …] für eine gemischte Galerie mehrerer Apps."""
    paare = paare or [(ordner, n) for n in nummern]
    return '<ul class="galerie">' + "".join(
        f'<li><img src="{hoch}bilder/galerie-{o}-{n}.webp" alt="{GALERIE[o][n - 1]}" width="540" height="960" loading="lazy"></li>'
        for o, n in paare) + "</ul>"


# Einfache Strich-Symbole (inline, damit nichts von fremden Servern geladen wird)
SYMBOLE = {
    "schrift": '<path d="M4 20 10 4h1l6 16M6.5 14h8"/><path d="M17 20v-6.5a2.5 2.5 0 0 1 5 0V20M17 16.5h5"/>',
    "kalender": '<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="m9 15 2 2 4-4"/>',
    "ruhe": '<path d="M12 21s-7-4.4-7-10.2A4.3 4.3 0 0 1 12 8a4.3 4.3 0 0 1 7 2.8C19 16.6 12 21 12 21Z"/>',
    "offline": '<path d="M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0"/><circle cx="12" cy="19" r="1.2"/>',
    "tablet": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M11 17h2"/>',
    "handy": '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    "kein-netz": '<path d="M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0"/><circle cx="12" cy="19" r="1.2"/><path d="M3 3l18 18"/>',
    "flugzeug": '<path d="M21 15.5v-1.8l-8-5V4a1.5 1.5 0 0 0-3 0v4.7l-8 5v1.8l8-2.4v4.6l-2 1.5V21l3.5-1 3.5 1v-1.8l-2-1.5v-4.6z"/>',
}


def symbol(name, klasse="symbol"):
    svg = (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
           f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{SYMBOLE[name]}</svg>')
    return f'<span class="{klasse}">{svg}</span>' if klasse else svg


# Höhe der Handy-Fotos (Breite 540). Neue Fotos mit Statusleiste und Home-Leiste: 1288, Word Loupe noch alt: 1170.
THEMA_BLAU = {"wordloupe"}

FOTO_HOEHE = {"wordloupe": 1282}


def foto(name, hoch, alt, klasse="", dunkel_erlaubt=True):
    """Ein Bildschirmfoto, im dunklen Modus das dunkle Foto (falls vorhanden)."""
    dunkel = (f'<source srcset="{hoch}bilder/{name}-dunkel.webp" media="(prefers-color-scheme: dark)">'
              if dunkel_erlaubt and (WURZEL / "bilder" / f"{name}-dunkel.webp").exists() else "")
    k = f' class="{klasse}"' if klasse else ""
    h = FOTO_HOEHE.get(name.split("-")[0], 1288)
    return (f'<picture{k}>{dunkel}'
            f'<img src="{hoch}bilder/{name}-hell.webp" alt="{alt}" width="540" height="{h}"></picture>')


def handy(ordner, hoch="", dekorativ=False, vorschau=True):
    """Bildschirmfoto im Handy-Rahmen. Mit Startseiten-Foto: kurze Vorschau Start › Spiel."""
    alt = "" if dekorativ else BILDER[ordner]
    if vorschau and (WURZEL / "bilder" / f"{ordner}-start-hell.webp").exists():
        # Dunkel nur, wenn es Start und Spiel dunkel gibt (sonst wischt ein dunkles Spiel über einen hellen Start)
        d = (WURZEL / "bilder" / f"{ordner}-start-dunkel.webp").exists()
        return (f'<div class="handy vorschau">{foto(ordner + "-start", hoch, "", "start", d)}'
                f'{foto(ordner, hoch, alt, "spiel", d)}</div>')
    return f'<div class="handy">{foto(ordner, hoch, alt)}</div>'


def ohne_internet(ordner, hoch="", titel_ebene="h2"):
    """Großer Hinweis „Mit Kauf auch ohne Internet spielbar“ (wichtig für Ältere), mit Kauf-Bildschirm."""
    return f"""<section class="offline-bereich" aria-labelledby="offline-{ordner}">
<div class="offline-text">
<p class="chip">{symbol("flugzeug", "")} Flugmodus? Kein Problem.</p>
<{titel_ebene} id="offline-{ordner}">Mit Kauf auch ohne Internet spielbar</{titel_ebene}>
<p>Einmal kaufen, kein Abo. Danach spielen Sie ohne Werbung und ganz ohne Internet:
zu Hause ohne WLAN, im Zug, im Garten oder im Urlaub.</p>
<p class="leise">Gratis spielen geht natürlich auch, dann mit Werbung. Ein neues Rätsel braucht dabei kurz Internet.</p>
</div>
<div class="offline-bild"><span class="netz-zeichen">{symbol("kein-netz", "")}</span>
<div class="handy"><picture><img src="{hoch}bilder/{ordner}-kauf-hell.webp" width="540" height="1288"
alt="Kauf-Bildschirm in der App: einmal zahlen, für immer werbefrei und auch ohne Internet spielbar"></picture></div></div>
</section>"""


def store_kacheln(app, sprache, hoch="../"):
    """Große Store-Kacheln vor dem Store-Start (noch ohne Link)."""
    de = sprache == "de"
    datum = app["ab"] if de else app["ab_en"]
    def kachel(geraet, store):
        return (f'<div class="store-kachel">{symbol("handy", "")}<span><strong>{geraet}</strong>'
                f'<span>{store} · {"ab" if de else "from"} {datum}</span></span></div>')
    return ('<div class="store-kacheln">'
            + kachel("Android", "Google Play")
            + kachel("iPhone und iPad" if de else "iPhone and iPad", "App Store") + "</div>")


SICHTBAR = [a for a in APPS if not a.get("versteckt")]
VERSTECKT = [a["ordner"] for a in APPS if a.get("versteckt")]

HERAUSGEBER = {"@type": "Organization", "name": "Lupen-Apps", "url": DOMAIN + "/",
               "logo": DOMAIN + "/favicon.png", "email": MAIL, "telephone": TELEFON_LINK}


def stil_version():
    """Kurzer Fingerabdruck von stil.css: ändert sich die Datei, laden Browser sie sofort neu (kein alter Zwischenspeicher)."""
    import hashlib
    return hashlib.sha1((WURZEL / "stil.css").read_bytes()).hexdigest()[:8]


def json_ld(daten):
    """Strukturierte Daten für Google (schema.org). Wird nicht ausgeführt, daher mit der CSP verträglich."""
    import json
    roh = json.dumps(daten, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + roh.replace("</", "<\\/") + "</script>\n"


def url_von(pfad):
    # Cloudflare Pages leitet /seite.html auf /seite und /ordner/index.html auf /ordner/ weiter (308).
    # canonical, hreflang, og:url und Sitemap müssen auf die Endadresse zeigen, sonst meldet die
    # Search Console „Duplikat – vom Nutzer nicht als kanonisch festgelegt“ bzw. „Seite mit Weiterleitung“.
    if pfad.endswith("index.html"):
        pfad = pfad[:-10]
    elif pfad.endswith(".html"):
        pfad = pfad[:-5]
    return DOMAIN + "/" + pfad


# ---------------------------------------------------------------------------
# Grundgerüst
# ---------------------------------------------------------------------------
TEXTE = {
    "de": dict(skip="Zum Inhalt springen", alle="Alle Apps", impressum="Impressum",
               barriere="Barrierefreiheit", sprache_link=("English", "en/index.html")),
    "en": dict(skip="Skip to content", alle="All apps", impressum="Legal notice",
               barriere="Accessibility", sprache_link=("Deutsch", "../index.html")),
}


# email_off: Cloudflare soll E-Mail-Adressen nicht verschleiern (das bräuchte JavaScript, die CSP verbietet Skripte).
def seite(pfad, titel, inhalt, sprache="de", beschreibung="", andere=None, bild=None, daten=None, breit=False):
    versteckt = pfad.split("/")[0] in VERSTECKT
    if pfad in EIGENE_PFADE:
        return  # eigene Seite aus eigenem Skript (siehe EIGENE_PFADE)
    """Schreibt eine HTML-Seite. pfad relativ zur Wurzel, z. B. 'wortlupe/index.html'.

    andere: (sprache, pfad) der Seite in der anderen Sprache für hreflang.
    """
    tiefe = pfad.count("/")
    hoch = "../" * tiefe
    # Word Loupe (Englisch) in Blau, damit sie sich klar von der grünen Wortlupe unterscheidet
    thema = ' class="thema-blau"' if pfad.split("/")[0] in THEMA_BLAU else ""
    t = TEXTE[sprache]
    if sprache == "de":
        fuss = [(t["alle"], f"{hoch}index.html"), (t["impressum"], f"{hoch}impressum.html"),
                ("Datenschutz", f"{hoch}datenschutz.html"),
                (t["barriere"], f"{hoch}barrierefreiheit.html"), ("English", f"{hoch}en/index.html")]
    else:
        fuss = [(t["alle"], f"{hoch}en/index.html"), (t["impressum"], f"{hoch}en/legal.html"),
                ("Privacy", f"{hoch}en/privacy.html"),
                (t["barriere"], f"{hoch}en/accessibility.html"), ("Deutsch", f"{hoch}index.html")]
    fuss_html = "".join(
        f'<a href="{h}"' + (' lang="en" hreflang="en"' if n == "English" else
                            ' lang="de" hreflang="de"' if n == "Deutsch" else "") + f">{n}</a>"
        for n, h in fuss)
    # Kopfleiste: Marke links, die Apps der Seitensprache und der Sprachwechsel rechts
    start = f"{hoch}index.html" if sprache == "de" else f"{hoch}en/index.html"
    # L-Symbol und Schriftzug in der Sprache der Seite (dunkler Modus: weiß)
    logo, logo_name, logo_breite = (("logo-lupenapps", "Lupen-Apps", 186) if sprache == "de" else
                                    ("logo-loupeapps", "Loupe Apps", 190))
    marke = (f'<a class="marke schriftzug" href="{start}"><img class="zeichen" src="{hoch}favicon.png?v=2" alt="" width="40" height="40"><picture><source srcset="{hoch}bilder/{logo}-hell.svg" media="(prefers-color-scheme: dark)"><img src="{hoch}bilder/{logo}.svg" alt="{logo_name}" width="{logo_breite}" height="36"></picture></a>')
    oben = [(a["name"], f"{hoch}{a['ordner']}/index.html", a["sprache"]) for a in SICHTBAR if a["sprache"] == sprache]
    oben.append(fuss[-1] + ("en" if sprache == "de" else "de",))
    ordner_hier = pfad.split("/")[0]
    # Browser-Tab: Seiten einer App zeigen das Symbol der App, alle anderen das von Lupen-Apps
    eigenes = "/" in pfad and (WURZEL / ordner_hier / "symbol.png").exists()
    tab = f"{hoch}{ordner_hier}/symbol.png" if eigenes else f"{hoch}favicon.png?v=2"
    touch = tab if eigenes else f"{hoch}apple-touch-icon.png?v=2"
    def oben_link(n, h, spr):
        attr = f' lang="{spr}" hreflang="{spr}"' if spr != sprache else ""
        if h.endswith(f"{ordner_hier}/index.html") and spr == sprache:
            attr += ' aria-current="page"'
        return f'<li><a href="{h}"{attr}>{n}</a></li>'
    leiste = (f'<header class="leiste"><div class="huelle">{marke}'
              f'<nav aria-label="{"Hauptmenü" if sprache == "de" else "Main menu"}"><ul>'
              + "".join(oben_link(*o) for o in oben) + '</ul></nav></div></header>')
    fuss_text = ("Rätsel-Apps in großer Schrift, gemacht in Österreich." if sprache == "de"
                 else "Puzzle apps in large print, made in Austria.")
    kanon = url_von(pfad)
    alt = ""
    if andere:
        a_spr, a_pfad = andere
        a_url = url_von(a_pfad)
        alt = (f'<link rel="alternate" hreflang="{sprache}" href="{kanon}">\n'
               f'<link rel="alternate" hreflang="{a_spr}" href="{a_url}">\n')
    meta_b = f'<meta name="description" content="{beschreibung}">\n' if beschreibung else ""
    if versteckt:
        meta_b += '<meta name="robots" content="noindex">\n'
    # Vorschau beim Teilen (WhatsApp, Facebook) und für Suchmaschinen
    bild_url = DOMAIN + "/" + (bild or "favicon.png")
    og = (f'<meta property="og:type" content="website">\n'
          f'<meta property="og:site_name" content="{"Lupen-Apps" if sprache == "de" else "Loupe Apps"}">\n'
          f'<meta property="og:locale" content="{"de_AT" if sprache == "de" else "en_GB"}">\n'
          f'<meta property="og:title" content="{titel}">\n'
          + (f'<meta property="og:description" content="{beschreibung}">\n' if beschreibung else "")
          + f'<meta property="og:url" content="{kanon}">\n'
          f'<meta property="og:image" content="{bild_url}">\n'
          f'<meta name="twitter:card" content="summary">\n')
    ld = "".join(json_ld(d) for d in (daten or []))
    html = f"""<!doctype html>
<html lang="{sprache}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="8ac6fca6f1a1fc43f9d83e2928c11206">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F7F5F0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#161B1D" media="(prefers-color-scheme: dark)">
<title>{titel}</title>
{meta_b}<link rel="canonical" href="{kanon}">
{alt}{og}{ld}<link rel="icon" href="{tab}" type="image/png">
<link rel="apple-touch-icon" href="{touch}">
<link rel="stylesheet" href="{hoch}stil.css?v={stil_version()}">
</head><body{thema}>
<!--email_off-->
<a class="skip" href="#inhalt">{t["skip"]}</a>
{leiste}
<main id="inhalt"{' class="breit"' if breit else ''}>
{inhalt.strip()}
</main>
<footer class="fuss-bereich"><div class="huelle"><p>© 2026 {marke} · {fuss_text}</p>
<nav class="fuss" aria-label="{'Fußzeile' if sprache == 'de' else 'Footer'}">{fuss_html}</nav></div></footer>
<!--/email_off-->
</body></html>
"""
    ziel = WURZEL / pfad
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(html, encoding="utf-8")


def kopf(bild, titel, unter):
    return (f'<header class="kopf"><img src="{bild}" alt="" width="64" height="64">'
            f'<div><h1>{titel}</h1><p class="leise unter">{unter}</p></div></header>')


# Offizielle Store-Abzeichen (unverändert von Google/Apple). Sie erscheinen nur, wenn der Store-Link
# eingetragen ist und kein "ab"-Datum mehr gesetzt ist: Google und Apple erlauben sie nur mit Link zur App.
# Fehlt eine Datei, steht stattdessen ein Textknopf da.
ABZEICHEN = {
    ("play", "de"): ("google-play-de.png", "Jetzt bei Google Play", "de"),
    ("play", "en"): ("google-play-en.png", "Get it on Google Play", "en"),
    ("appstore", "de"): ("app-store-de.png", "Laden im App Store", "de"),
    ("appstore", "en"): ("app-store-en.png", "Download on the App Store", "en"),
}


def abzeichen(schluessel, sprache, link, hoch):
    datei, alt, spr = ABZEICHEN[(schluessel, sprache)]
    if not (WURZEL / "bilder" / "store" / datei).exists() and sprache == "de":
        datei, alt, spr = ABZEICHEN[(schluessel, "en")]   # z. B. nur englisches App-Store-Abzeichen vorhanden
    if not (WURZEL / "bilder" / "store" / datei).exists():
        return None
    lang = f' lang="{spr}"' if spr != sprache else ""
    return (f'<a class="abzeichen-store" href="{link}"{lang}>'
            f'<img src="{hoch}bilder/store/{datei}" alt="{alt}" height="60"></a>')


def store_knoepfe(app, sprache, hoch="../"):
    de = sprache == "de"
    vorschau = os.environ.get("STORE_VORSCHAU")   # nur für Vorschaubilder: so sieht es ab dem Store-Start aus
    if app.get("ab") and not vorschau:
        return store_kacheln(app, sprache, hoch)
    teile = []
    for schluessel, name_de, name_en in (("play", "Bei Google Play laden", "Get it on Google Play"),
                                         ("appstore", "Im App Store laden", "Download on the App Store")):
        link = app[schluessel] or ("#" if vorschau else None)
        if link:
            teile.append(abzeichen(schluessel, sprache, link, hoch)
                         or f'<a class="knopf" href="{link}">{name_de if de else name_en}</a>')
        else:
            geraet = "Android" if schluessel == "play" else "iPhone"
            teile.append(f'<span class="knopf aus">{geraet}: '
                         f'{"bald erhältlich" if de else "coming soon"}</span>')
    return '<div class="knoepfe">' + "".join(teile) + "</div>"


def app_karte(app, sprache, hoch=""):
    """Karte für die Startseite."""
    de = sprache == "de"
    o = app["ordner"]
    if de:
        text = app["kurz"] if app["sprache"] == "de" else app["kurz_de"]
    else:
        text = app["kurz"] if app["sprache"] == "en" else app["kurz_en"]
    fremd = app["sprache"] != sprache
    lang_attr = f' lang="{app["sprache"]}"' if fremd else ""
    hilfe = "Hilfe" if app["sprache"] == "de" else "Help"
    ds = "Datenschutz" if app["sprache"] == "de" else "Privacy"
    mehr = ("Mehr über " if de else "More about ") + app["name"]
    return f"""<li class="karte app">
<img src="{hoch}{o}/symbol.png" alt="" width="72" height="72">
<div><h3><a href="{hoch}{o}/index.html">{app['name']}</a></h3>
<p>{text}</p>
<p class="links"><a href="{hoch}{o}/index.html" aria-label="{mehr}">{'Mehr' if de else 'More'}</a><a href="{hoch}{o}/{app['hilfe']}"{lang_attr}>{hilfe}</a><a href="{hoch}{o}/{app['datenschutz']}"{lang_attr}>{ds}</a></p></div>
</li>"""


# ---------------------------------------------------------------------------
# Startseiten
# ---------------------------------------------------------------------------
START_HINWEIS_DE = """<div class="kurz"><strong>Ab 1. Jänner 2027 gratis im Store:</strong> Dann gibt es Wortlupe
kostenlos bei Google Play für Android-Handys und im App Store für das iPhone. Suchen Sie dort einfach nach „Wortlupe“.<br><br>
Sie kommen aus dem Rätselbuch „Wortlupe“? Schön, dass Sie da sind. In der App wartet jeden Tag ein neues Rätsel in derselben großen Schrift.</div>"""


def startseiten():
    de_apps = [a for a in SICHTBAR if a["sprache"] == "de"]
    en_apps = [a for a in SICHTBAR if a["sprache"] == "en"]
    technik_sichtbar = "techniklupe" not in VERSTECKT
    start_daten = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": "Lupen-Apps",
         "alternateName": "Loupe Apps", "url": DOMAIN + "/", "inLanguage": ["de", "en"]},
        dict({"@context": "https://schema.org"}, **HERAUSGEBER,
             contactPoint={"@type": "ContactPoint", "contactType": "customer support",
                           "email": SUPPORT, "availableLanguage": ["German", "English"]}),
    ]
    def vorteile(liste):
        return '<ul class="vorteile">' + "".join(
            f"<li>{symbol(sym)}<strong>{titel}</strong><span class='text'>{text}</span></li>" for sym, titel, text in liste) + "</ul>"

    handys_de = "".join(handy(a["ordner"]) for a in de_apps if a["ordner"] in BILDER)
    seite("index.html", "Rätsel-Apps in großer Schrift: Wortsuche & Sudoku | Lupen-Apps", f"""
<section class="held" aria-labelledby="titel">
<div>
<p class="abzeichen">Ab 1. Jänner 2027 gratis im Store</p>
<h1 id="titel">Rätsel-Apps in großer Schrift. <span class="leise">Ruhig, klar, jeden Tag neu.</span></h1>
<p class="einstieg">Wortsuche und Sudoku für Handy und Tablet, Android, iPhone und iPad: jeden Tag ein neues Rätsel,
gut lesbar und ohne Zeitdruck. Gemacht für alle, die gern rätseln, besonders für Seniorinnen und Senioren.</p>
<div class="knoepfe">{''.join(f'<a class="knopf{"" if i == 0 else " zweit"}" href="{a["ordner"]}/index.html">{a["name"]} ansehen</a>' for i, a in enumerate(de_apps))}</div>
</div>
<div class="handys">{handys_de}</div>
</section>

{vorteile([("schrift", "Große Schrift", "Drei Stufen bis Riesig, dazu ein dunkler Modus."),
           ("kalender", "Jeden Tag ein neues Rätsel", "Um Mitternacht wartet das nächste, gleich für alle."),
           ("tablet", "Handy und Tablet", "Auch auf Android-Tablets und dem iPad, hochkant und quer mit eigener Ansicht."),
           ("offline", "Auch ohne Internet", "Mit dem einmaligen Kauf „Ohne Werbung“ spielen Sie ganz offline.")])}
<section class="blick" aria-labelledby="blick">
<h2 id="blick" class="zwischen">So sehen die Apps aus</h2>
<p class="einstieg">Große Buchstaben, große Zahlen und große Tasten. Antippen genügt, Wischen ist nicht nötig.</p>
{galerie(None, paare=[("wortlupe", 2), ("zahlenlupe", 2), ("wortlupe", 3), ("zahlenlupe", 5)])}
</section>
{ohne_internet("wortlupe")}
<section class="tablet-bereich" aria-labelledby="tablet">
<div><h2 id="tablet" class="unter">Auch auf dem Tablet und dem iPad</h2>
<p>Wortlupe und Zahlenlupe laufen auf Android-Tablets und dem iPad, hochkant und quer.
Auf dem großen Bildschirm wird das Rätsel noch größer. Im Querformat ordnet sich die App neu an,
damit alles groß und gut erreichbar bleibt.</p></div>
<img class="tablet" src="bilder/tablet-wortlupe.webp" width="1024" height="768"
alt="Wortlupe auf dem iPad im Querformat: links das große Buchstabenfeld, rechts die Wortliste">
</section>
<h2 class="zwischen">Unsere Apps auf Deutsch</h2>
<ul class="apps">{''.join(app_karte(a, 'de') for a in de_apps)}</ul>
<section class="store-bereich" aria-labelledby="laden">
<h2 id="laden" class="unter">Gratis laden</h2>
<p>Suchen Sie im Store einfach nach „Wortlupe“ oder „Zahlenlupe“.</p>
{''.join(f'<div class="store-zeile"><h3><img src="{a["ordner"]}/symbol.png" alt="" width="56" height="56">{a["name"]}</h3>{store_knoepfe(a, "de", "")}</div>' for a in de_apps)}
</section>
<h2 class="zwischen">Auf Englisch</h2>
<ul class="apps">{''.join(app_karte(a, 'de') for a in en_apps)}</ul>
{weitere_apps()}
<div class="zweispaltig">
<div class="karte"><h2 class="unter">Aus dem Rätselbuch?</h2><p>Schön, dass Sie da sind. In der App Wortlupe wartet jeden Tag ein neues Rätsel
in derselben großen Schrift. Ab 1. Jänner 2027 finden Sie sie bei Google Play und im App Store, suchen Sie einfach nach „Wortlupe“.</p></div>
<div class="karte"><h2 class="unter">Fragen oder Ideen?</h2><p>Schreiben Sie an <a href="mailto:{MAIL}">{MAIL}</a>.
Wir antworten meist innerhalb weniger Tage.</p>
<p class="leise">Die Rätsel-Apps sind kostenlos und werden durch Werbung finanziert. Wer möchte, kauft einmalig die Version ohne Werbung und spielt dann auch ganz ohne Internet.
{"Neu dazu kommt die Techniklupe: Hilfe für Handy, Fernseher und WLAN, Schritt für Schritt." if technik_sichtbar else ""}</p></div>
</div>
""", "de", "Rätsel-Apps in großer Schrift für Android und iPhone: Wortlupe (Wortsuche) und Zahlenlupe (Sudoku), "
          "jeden Tag ein neues Rätsel. Gratis, gut lesbar, für Senioren.",
          andere=("en", "en/index.html"), daten=start_daten, breit=True)

    handys_en = "".join(handy(a["ordner"], "../") for a in en_apps if a["ordner"] in BILDER)
    seite("en/index.html", "Large Print Puzzle Apps: Word Search & Codeword | Loupe Apps", f"""
<section class="held" aria-labelledby="titel">
<div>
<p class="abzeichen">Free puzzles in large print</p>
<h1 id="titel">Puzzle apps in large print. <span class="leise">Calm, clear, new every day.</span></h1>
<p class="einstieg">Large print word search puzzles for Android phones and iPhone, made for seniors and everyone who loves puzzles.
A new puzzle every day, easy to read and without time pressure.</p>
<div class="knoepfe">{''.join(f'<a class="knopf{"" if i == 0 else " zweit"}" href="../{a["ordner"]}/index.html">About {a["name"]}</a>' for i, a in enumerate(en_apps))}</div>
</div>
<div class="handys">{handys_en}</div>
</section>
{vorteile([("schrift", "Large print", "Three text sizes up to Huge, plus a dark mode."),
           ("kalender", "A new puzzle every day", "The next one arrives at midnight, the same for everyone."),
           ("ruhe", "Calm and simple", "No account, no sign-in, big keys, no time pressure."),
           ("handy", "Android and iPhone", "Free with ads. A one-time purchase removes the ads and lets you play offline.")])}
<h2 class="zwischen">In English</h2>
<ul class="apps">{''.join(app_karte(a, 'en', '../') for a in en_apps)}</ul>
<h2 class="zwischen">In German</h2>
<ul class="apps">{''.join(app_karte(a, 'en', '../') for a in de_apps)}</ul>
<div class="karte"><h2 class="unter">Questions or ideas?</h2><p>Write to
<a href="mailto:{MAIL}">{MAIL}</a>. We usually reply within a few days.</p></div>
""", "en", "Large print puzzle apps for Android and iPhone: Word Loupe (word search), plus Wortlupe and Zahlenlupe in German, "
          "a new puzzle every day. Free, easy to read, for seniors.",
          andere=("de", "index.html"), daten=start_daten, breit=True)


# ---------------------------------------------------------------------------
# App-Seiten (Übersicht mit Store-Links)
# ---------------------------------------------------------------------------
FINANZ_SPIEL_DE = " ist kostenlos und wird durch Werbung finanziert. Mit einem einmaligen Kauf spielen Sie ohne Werbung und ganz ohne Internet, es ist kein Abo."
FINANZ_HILFE_DE = "Die Techniklupe ist kostenlos und zeigt keine Werbung."


def app_daten(a):
    """schema.org: die App selbst + Brotkrumen (Startseite › App)."""
    seo = SEO[a["ordner"]]
    de = a["sprache"] == "de"
    url = url_von(f"{a['ordner']}/index.html")
    app = {"@context": "https://schema.org", "@type": "MobileApplication",
           "name": a["name"], "url": url, "description": seo["beschreibung"],
           "image": f"{DOMAIN}/{a['ordner']}/symbol.png", "operatingSystem": "Android, iOS",
           "applicationCategory": seo["kategorie"], "genre": seo["genre"], "inLanguage": a["sprache"],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
           "publisher": HERAUSGEBER, "author": HERAUSGEBER}
    store = [l for l in (a.get("play"), a.get("appstore")) if l and not a.get("ab")]
    if store:
        app["sameAs"] = store
    start = DOMAIN + "/" if de else DOMAIN + "/en/"
    brot = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Lupen-Apps" if de else "Loupe Apps", "item": start},
        {"@type": "ListItem", "position": 2, "name": a["name"], "item": url}]}
    return [app, brot]


def fragen_html(a):
    return "".join(f"<h3>{f}</h3><p>{t}</p>\n" for f, t in SEO[a["ordner"]]["fragen"])


# Apps mit eigener, ausführlicher Startseite aus einem eigenen Skript (Hilfe/Datenschutz baut weiter dieses Skript):
# wordloupe -> _werkzeug/wordloupe_seite.py
EIGENE_SEITE = {"wordloupe"}
# Einzelne Seiten aus eigenen Skripten: en/index.html -> _werkzeug/en_seite.py, wordloupe/index.html -> wordloupe_seite.py
EIGENE_PFADE = {"index.html", "walda-merkt/index.html", "en/index.html", "wordloupe/index.html", "wortlupe/index.html", "zahlenlupe/index.html"}


def app_seiten():
    for a in APPS:
        if a["ordner"] in EIGENE_SEITE:
            continue
        de = a["sprache"] == "de"
        seo = SEO[a["ordner"]]
        punkte = "".join(f"<li>{p}</li>" for p in a["punkte"])
        if de:
            inhalt = f"""{kopf('symbol.png', a['name'], a['kurz'])}
{store_knoepfe(a, 'de')}
{START_HINWEIS_DE if a.get('ab') else ''}
<p>{seo['einleitung']}</p>
<h2>Das bietet {a['name']}</h2>
<ul>{punkte}</ul>
<p>{FINANZ_HILFE_DE if a.get('art') == 'hilfe' else a['name'] + FINANZ_SPIEL_DE}</p>
<h2>Häufige Fragen</h2>
{fragen_html(a)}
<h2>Hilfe und Datenschutz</h2>
<ul class="liste-links">
<li><a href="{a['hilfe']}">Hilfe und häufige Fragen</a></li>
<li><a href="{a['datenschutz']}">Datenschutzerklärung</a></li>
<li><a href="mailto:{SUPPORT}?subject={a['name']}">E-Mail an uns</a></li>
</ul>"""
        else:
            inhalt = f"""{kopf('symbol.png', a['name'], a['kurz'])}
{store_knoepfe(a, 'en')}
<p>{seo['einleitung']}</p>
<h2>What {a['name']} offers</h2>
<ul>{punkte}</ul>
<h2>Common questions</h2>
{fragen_html(a)}
<h2>Help and privacy</h2>
<ul class="liste-links">
<li><a href="{a['hilfe']}">Help and common questions</a></li>
<li><a href="{a['datenschutz']}">Privacy policy</a></li>
<li><a href="mailto:{SUPPORT}?subject={a['name'].replace(' ', '%20')}">Email us</a></li>
</ul>"""
        breit = a["ordner"] in BILDER
        if breit:
            kopfteil, rest = inhalt.split("\n", 1)
            knoepfe = store_knoepfe(a, a["sprache"])
            rest = rest.replace(knoepfe, "", 1)
            extra = ""
            if a["ordner"] in GALERIE:
                ueber = f'So sieht {a["name"]} aus' if de else f'What {a["name"]} looks like'
                extra = (f'<section class="app-galerie" aria-labelledby="galerie"><h2 id="galerie">{ueber}</h2>'
                         f'{galerie(a["ordner"], "../")}</section>' + (ohne_internet(a["ordner"], "../") if de else ""))
            inhalt = (f'<div class="app-seite"><div class="app-kopf">{kopfteil}\n{knoepfe}</div>'
                      f'<div class="app-bild">{handy(a["ordner"], "../")}</div>'
                      f'<div class="app-text">{rest}</div></div>{extra}')
        seite(f"{a['ordner']}/index.html", seo["titel"], inhalt, a["sprache"], seo["beschreibung"],
              bild=f"{a['ordner']}/symbol.png", daten=app_daten(a), breit=breit)


# ---------------------------------------------------------------------------
# Hilfe (DE: Wortlupe/Zahlenlupe, EN: Word Loupe/Code Loupe)
# ---------------------------------------------------------------------------
BARRIERE_DE = """<h2>Barrierefreiheit</h2>
<p>{n} ist für gute Lesbarkeit und einfache Bedienung gebaut. Wir richten uns nach den Regeln WCAG 2.2 (Stufe AA, bei Farben meist die strengere Stufe AAA) und prüfen jede neue Version automatisch.</p>
<ul>
<li>Große Schrift in drei Stufen. Zusätzlich folgt die App der Schriftgröße Ihres Handys bis 200 %.</li>
<li>Fette Schrift, dunkler Modus und „Bewegungen reduzieren“ aus den Handy-Einstellungen werden übernommen.</li>
<li>Alle Tasten sind groß und für die Vorlese-Funktionen TalkBack und VoiceOver beschriftet.</li>
<li>Starke Farbkontraste. Nichts wird nur über Farbe angezeigt.</li>
<li>Alles geht mit einfachem Antippen.</li>
</ul>
<p>Bekannte Einschränkung: Auf sehr kleinen Handys sind die Felder im Spielgitter etwas kleiner als die übrigen Tasten, weil das ganze Rätsel auf den Bildschirm passen muss.</p>
<p>Funktioniert etwas für Sie nicht gut? Schreiben Sie an <a href="mailto:{m}?subject={n}%20Barrierefreiheit">{m}</a>. Wir antworten innerhalb weniger Tage und suchen gemeinsam eine Lösung.</p>"""

BARRIERE_EN = """<h2>Accessibility</h2>
<p>{n} is built to be easy to read and easy to use. We follow the WCAG 2.2 guidelines (level AA, for colours mostly the stricter level AAA) and check every new version automatically.</p>
<ul>
<li>Large text in three sizes. The app also follows your phone’s text size up to 200%.</li>
<li>Bold text, dark mode and “Reduce motion” from your phone’s settings are respected.</li>
<li>All buttons are large and labelled for the screen readers TalkBack and VoiceOver.</li>
<li>Strong colour contrast. Nothing is shown by colour alone.</li>
<li>Everything works with a simple tap.</li>
</ul>
<p>Known limitation: on very small phones the squares in the puzzle grid are a little smaller than the other buttons, because the whole puzzle has to fit on the screen.</p>
<p>Does something not work well for you? Write to <a href="mailto:{m}?subject={n_url}%20accessibility">{m}</a>. We reply within a few days and look for a solution together.</p>"""

KAUF_FRAGEN_DE = """<h3>Wie bekomme ich die App ohne Werbung?</h3><p>Tippen Sie in den Einstellungen auf „Ohne Werbung spielen“. Sie zahlen einmal, es ist kein Abo. Danach spielen Sie ohne Werbung und auch ganz ohne Internet.</p>
<h3>Ich habe ein neues Handy. Ist mein Kauf weg?</h3><p>Nein. Melden Sie sich mit demselben Google- oder Apple-Konto an, öffnen Sie „Ohne Werbung spielen“ und tippen Sie auf „Kauf wiederherstellen“.</p>
<h3>Wie schalte ich die Statistik aus?</h3><p>In den Einstellungen bei „Anonyme Statistik“. Dann wird nichts mehr gesendet.</p>
<h3>Wie ändere ich meine Wahl zur Werbung?</h3><p>In den Einstellungen unter „Datenschutz und Werbung“.</p>
<h3>Wo steht, welche Daten die App verwendet?</h3><p>In der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>"""

KAUF_FRAGEN_EN = """<h3>How do I get the app without ads?</h3><p>In Settings, tap “{kauf}”. You pay once. It is not a subscription. After that you play without ads and also completely offline.</p>
<h3>I have a new phone. Is my purchase lost?</h3><p>No. Sign in with the same Google or Apple account, open “{kauf}” and tap “Restore purchase”.</p>
<h3>How do I turn off the statistics?</h3><p>In Settings under “Anonymous statistics”. Then nothing more is sent.</p>
<h3>How do I change my choice about ads?</h3><p>In Settings under “{wahl}”.</p>
<h3>Where can I read which data the app uses?</h3><p>In the <a href="privacy.html">privacy policy</a>.</p>"""

BARRIERE_HILFE_DE = """<h2>Barrierefreiheit</h2>
<p>Die {n} ist für gute Lesbarkeit und einfache Bedienung gebaut. Wir richten uns nach den Regeln WCAG 2.2 (Stufe AA, bei Farben die strengere Stufe AAA) und prüfen jede neue Version automatisch.</p>
<ul>
<li>Große Schrift. Die App folgt der Schriftgröße Ihres Handys bis 200 %. Bei sehr großer Schrift zeigt sie eine kürzere Fassung jedes Schritts.</li>
<li>Heller und dunkler Modus sowie „Kontrast erhöhen“ und „Bewegungen reduzieren“ aus den Handy-Einstellungen werden übernommen.</li>
<li>Alle Knöpfe sind mindestens 56 Punkte groß und für TalkBack und VoiceOver beschriftet.</li>
<li>Jeder Schritt kann vorgelesen werden.</li>
<li>Nichts wird nur über Farbe angezeigt. Alles geht mit einfachem Antippen, ohne Wischen.</li>
</ul>
<p>Funktioniert etwas für Sie nicht gut? Schreiben Sie an <a href="mailto:{m}?subject={n}%20Barrierefreiheit">{m}</a>. Wir antworten innerhalb weniger Tage und suchen gemeinsam eine Lösung.</p>"""

HILFE_SPEZIAL = {
    "wortlupe": """<h3>Wann gibt es ein neues Rätsel?</h3><p>Jeden Tag um Mitternacht kommt ein neues Tagesrätsel.</p>
<h3>Wie mache ich die Schrift größer?</h3><p>Tippen Sie auf Einstellungen und wählen Sie bei „Schriftgröße“ zwischen Groß, Sehr groß und Riesig.</p>
<h3>Kann ich das Land ändern?</h3><p>Ja, unter Einstellungen › „Land“. Die neuen Rätsel gelten ab dann für das gewählte Land.</p>""",
    "zahlenlupe": """<h3>Wann gibt es ein neues Rätsel?</h3><p>Jeden Tag um Mitternacht kommt ein neues Tagesrätsel.</p>
<h3>Wie mache ich die Schrift größer?</h3><p>Tippen Sie auf Einstellungen und wählen Sie bei „Schriftgröße“ zwischen Groß, Sehr groß und Riesig.</p>
<h3>Kann ich die Schwierigkeit ändern?</h3><p>Ja, unter Einstellungen › „Tagesrätsel“. Die Änderung gilt ab dem nächsten Tag.</p>""",
    "wordloupe": """<h3>When is there a new puzzle?</h3><p>A new daily puzzle arrives every day at midnight, your local time. There is also a second puzzle each day.</p>
<h3>How do I make the text bigger?</h3><p>Tap Settings and choose a size under “Text size”, up to Huge.</p>
<h3>How do I mark a word?</h3><p>Tap the first letter and then the last letter of the word.</p>""",
    "codeloupe": """<h3>How does a codeword puzzle work?</h3><p>Every letter of the alphabet is hidden behind a number. The same number always stands for the same letter. A few letters are given at the start. Find the others and the words in the grid appear one by one.</p>
<h3>When is there a new puzzle?</h3><p>A new daily puzzle arrives every day at midnight, your local time.</p>
<h3>How do I make the text bigger?</h3><p>Tap Settings and choose a size under “Text size”.</p>
<h3>I am stuck. Is there help?</h3><p>Yes. Tap “Help” in the puzzle to see one letter.</p>""",
    "techniklupe": """<h3>Wie finde ich die richtige Anleitung?</h3><p>Tippen Sie auf der Startseite auf das Gerät, zum Beispiel „Lautsprecher“, und dann auf Ihr Problem. Die Anleitung führt Sie Schritt für Schritt.</p>
<h3>Kann die App mir die Schritte vorlesen?</h3><p>Ja. Tippen Sie bei einem Schritt auf „Vorlesen“. In den Einstellungen können Sie „Schritte immer vorlesen“ einschalten.</p>
<h3>Wie kann ich mit einem Tipp jemanden anrufen?</h3><p>Tragen Sie in den Einstellungen Name und Telefonnummer einer vertrauten Person ein. Klappt eine Anleitung nicht, tippen Sie auf „Anrufen“. Die Telefon-App öffnet sich mit der Nummer, Sie entscheiden selbst, ob Sie anrufen.</p>
<h3>Wie mache ich die Schrift größer?</h3><p>Die Techniklupe übernimmt die Schriftgröße Ihres Handys. Stellen Sie sie in den Handy-Einstellungen unter „Anzeige“ oder „Bedienungshilfen“ größer, bis doppelt so groß.</p>
<h3>Brauche ich Internet?</h3><p>Nein. Alle Anleitungen sind in der App gespeichert.</p>
<h3>Wo steht, welche Daten die App verwendet?</h3><p>In der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>""",
}


def hilfe_seiten():
    for a in APPS:
        n, o = a["name"], a["ordner"]
        if a["sprache"] == "de":
            inhalt = f"""{kopf('symbol.png', f'Hilfe zu {n}', a['kurz'])}
<div class="karte"><strong>Sie brauchen Hilfe oder haben eine Idee?</strong><br>Schreiben Sie an <a href="mailto:{SUPPORT}?subject={n}">{SUPPORT}</a>. Wir antworten meist innerhalb weniger Tage.</div>
<h2>Häufige Fragen</h2>
{HILFE_SPEZIAL[o]}
{'' if a.get('art') == 'hilfe' else KAUF_FRAGEN_DE}
{(BARRIERE_HILFE_DE if a.get('art') == 'hilfe' else BARRIERE_DE).format(n=n, m=SUPPORT)}
<p class="leise">Stand: Dezember 2026</p>"""
            seite(f"{o}/hilfe.html", f"Hilfe und häufige Fragen – {n}", inhalt, "de",
                  f"Hilfe zu {n}: Antworten auf häufige Fragen zu Schriftgröße, Rätseln, Kauf ohne Werbung und Barrierefreiheit.",
                  bild=f"{o}/symbol.png")
        else:
            kauf = "Remove ads" if o == "wordloupe" else "Play without adverts"
            wahl = "Privacy and ads" if o == "wordloupe" else "Privacy and adverts"
            inhalt = f"""{kopf('symbol.png', f'{n} help', a['kurz'])}
<div class="karte"><strong>Need help or have an idea?</strong><br>Write to <a href="mailto:{SUPPORT}?subject={n.replace(' ', '%20')}">{SUPPORT}</a>. We usually reply within a few days.</div>
<h2>Common questions</h2>
{HILFE_SPEZIAL[o]}
{KAUF_FRAGEN_EN.format(kauf=kauf, wahl=wahl)}
{BARRIERE_EN.format(n=n, n_url=n.replace(' ', '%20'), m=SUPPORT)}
<p class="leise">Last updated: December 2026</p>"""
            seite(f"{o}/help.html", f"Help and common questions – {n}", inhalt, "en",
                  f"{n} help: answers to common questions about text size, puzzles, the ad-free purchase and accessibility.",
                  bild=f"{o}/symbol.png")


# ---------------------------------------------------------------------------
# Datenschutz
# ---------------------------------------------------------------------------
WEBSEITE_DE = """<h2>{nr}. Diese Webseite</h2>
<p>Diese Webseite ist unter lupenapps.com über Cloudflare Pages erreichbar (Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA) und unter der älteren Adresse carol144if.github.io/apps über GitHub Pages (GitHub Inc., USA). Beim Aufruf verarbeiten diese Anbieter technisch nötige Daten wie Ihre IP-Adresse, um die Seite auszuliefern und vor Angriffen zu schützen (Art. 6 Abs. 1 lit. f DSGVO). Beide Anbieter sind nach dem EU-US Data Privacy Framework zertifiziert. Die Seite setzt keine Cookies. Für eine Besucherstatistik nutzen wir Cloudflare Web Analytics: ohne Cookies, ohne Speicherung auf Ihrem Gerät und ohne Profile, ausgewertet werden nur zusammengefasste Angaben wie aufgerufene Seite, Browser und Land. Mehr in der <a href="https://lupenapps.com/datenschutz">Datenschutzerklärung der Webseite</a>. Mehr unter <a href="https://www.cloudflare.com/de-de/privacypolicy/">Cloudflares Datenschutzerklärung</a> und <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">GitHubs Datenschutzerklärung</a>.</p>"""

WEBSEITE_EN = """<h2>{nr}. This website</h2>
<p>This website is served at lupenapps.com by Cloudflare Pages (Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA) and at the older address carol144if.github.io/apps by GitHub Pages (GitHub Inc., USA). When you visit, these providers process technically necessary data such as your IP address to deliver the page and protect it from attacks (Art. 6(1)(f) GDPR). Both providers are certified under the EU-US Data Privacy Framework. The site sets no cookies. For visitor statistics we use Cloudflare Web Analytics: no cookies, nothing stored on your device and no profiles; only aggregated data such as page visited, browser and country is evaluated. More in <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare’s privacy policy</a> and <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>.</p>"""


def datenschutz_de():
    """Übernimmt die bestehenden deutschen Erklärungen und ersetzt nur Abschnitt 10 (Webseite)."""
    import re
    for o in ("wortlupe", "zahlenlupe"):
        p = WURZEL / o / "datenschutz.html"
        alt = p.read_text(encoding="utf-8")
        main = re.search(r"<main[^>]*>(.*?)(?:<nav class=\"fuss\"|</main>)", alt, re.S).group(1)
        main = re.sub(r"<h2>10\. Diese Webseite</h2>\s*<p>.*?</p>", WEBSEITE_DE.format(nr=10), main, flags=re.S)
        main = main.replace(ALT_MAIL, MAIL)
        main = main.replace('<p class="leise" style="margin:.2rem 0 0">', '<p class="leise unter">')
        main = main.replace('<img src="symbol.png" alt="">', '<img src="symbol.png" alt="" width="64" height="64">')
        app = next(a for a in APPS if a["ordner"] == o)
        seite(f"{o}/datenschutz.html", f"Datenschutz – {app['name']}", main, "de",
              f"Datenschutzerklärung der App {app['name']}: welche Daten die App verwendet und welche Wahl Sie haben.",
              bild=f"{o}/symbol.png")


def datenschutz_techniklupe():
    n = "Techniklupe"
    inhalt = f"""{kopf('symbol.png', 'Datenschutz&shy;erklärung', f'App „{n}“ für Android und iPhone')}
<div class="kurz"><strong>Kurz gesagt:</strong> Die {n} braucht kein Konto und kein Internet für die Anleitungen. Was Sie eintragen, bleibt auf Ihrem Handy. Es gibt keine Werbung und keine Statistik. Nur wenn die App abstürzt, schickt sie einen technischen Fehlerbericht, ohne Namen und ohne Telefonnummern.</div>

<h2>1. Wer ist verantwortlich?</h2>
<div class="karte">{ANSCHRIFT_DE}</div>
<p>Es gibt keine Datenschutzbeauftragte, weil dafür keine Pflicht besteht. Schreiben Sie bei Fragen einfach an die E-Mail-Adresse oben.</p>

<h2>2. Ihre Eingaben bleiben auf Ihrem Handy</h2>
<p>Name und Telefonnummer der Person, die Sie anrufen möchten, sowie Ihre Einstellungen (Vorlesen, Vibration) werden nur auf Ihrem Gerät gespeichert. Wir haben keinen Zugriff darauf, und sie werden nicht übertragen. Wenn Sie die App löschen, sind auch diese Angaben gelöscht.</p>

<h2>3. Anrufen, Vorlesen und Links</h2>
<ul>
<li><strong>Anrufen:</strong> Tippen Sie auf „Anrufen“, öffnet die App die Telefon-App Ihres Handys mit der gespeicherten Nummer. Ob Sie anrufen, entscheiden Sie dort. Wir bekommen davon nichts mit.</li>
<li><strong>Vorlesen:</strong> Die App nutzt die Sprachausgabe Ihres Handys (zum Beispiel von Google oder Apple). Für diese gelten die Einstellungen und Datenschutzregeln des Handy-Herstellers.</li>
<li><strong>Links:</strong> Die Knöpfe „Hilfe im Internet“ und „Datenschutz“ öffnen diese Webseite in Ihrem Browser.</li>
</ul>

<h2>4. Absturzberichte</h2>
<p>Stürzt die App ab oder tritt ein Fehler auf, sendet sie einen technischen Bericht an Google Firebase Crashlytics (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland). So finden und beheben wir Fehler.</p>
<ul>
<li><strong>Was gesendet wird:</strong> Fehlermeldung, betroffene Programmstelle, Handymodell, Version von Android bzw. iOS und der App sowie eine zufällige Installations-Kennung.</li>
<li><strong>Was nicht gesendet wird:</strong> Ihr Name, die gespeicherten Namen und Telefonnummern, E-Mail, Werbe-ID und Standort.</li>
<li><strong>Rechtsgrundlage:</strong> Unser berechtigtes Interesse an einer fehlerfreien App (Art. 6 Abs. 1 lit. f DSGVO). Sie können dem jederzeit per E-Mail widersprechen.</li>
<li><strong>Dauer:</strong> Google löscht die Berichte nach 90 Tagen.</li>
<li><strong>USA:</strong> Google kann Daten auch in den USA verarbeiten. Google ist nach dem EU-US Data Privacy Framework zertifiziert.</li>
</ul>
<p>Mehr dazu: <a href="https://firebase.google.com/support/privacy">firebase.google.com/support/privacy</a></p>

<h2>5. Keine Werbung, keine Statistik</h2>
<p>Die {n} zeigt keine Werbung, verwendet keine Werbe-ID und zählt nicht mit, wie Sie die App benutzen.</p>

<h2>6. Wenn Sie uns schreiben</h2>
<p>Schreiben Sie uns eine E-Mail, verwenden wir Ihre Adresse und Ihre Nachricht nur, um Ihnen zu antworten und unsere Apps zu verbessern (Art. 6 Abs. 1 lit. f DSGVO). Wir löschen die E-Mail, wenn die Sache erledigt ist, spätestens nach 2 Jahren.</p>

{WEBSEITE_DE.format(nr=7)}

<h2>8. Kinder</h2>
<p>Die {n} richtet sich an Erwachsene. Wir sammeln wissentlich keine Daten von Kindern.</p>

<h2>9. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Da wir nicht wissen, wer Sie sind, nennen Sie bei Anfragen zu Absturzberichten bitte Ihr Handymodell und ungefähr den Tag des Absturzes.</p>
<p>Sie können sich auch bei der Aufsichtsbehörde beschweren. In Österreich ist das die Österreichische Datenschutzbehörde, Barichgasse 40–42, 1030 Wien, <a href="https://www.dsb.gv.at">dsb.gv.at</a>.</p>

<h2>10. Änderungen</h2>
<p>Wenn sich die App ändert, zum Beispiel wenn Spickzettel von der Familie dazukommen, passen wir diese Erklärung an. Es gilt immer die Fassung auf dieser Seite.</p>
<p class="leise">Stand: {STAND_TECHNIK}</p>"""
    seite("techniklupe/datenschutz.html", f"Datenschutz – {n}", inhalt, "de",
          f"Datenschutzerklärung der App {n}: welche Daten die App verwendet.", bild="techniklupe/symbol.png")


def datenschutz_en():
    for a in (x for x in APPS if x["sprache"] == "en"):
        n, o = a["name"], a["ordner"]
        word = o == "wordloupe"
        gespeichert = ("Words found, your streak, the album, text size, country and dark mode"
                       if word else "Your puzzles, your streak, the text size and your other settings")
        gezaehlt = ("app opened, puzzle started, solved or stopped, hints, sharing, changed settings (text size, country, dark mode) and errors (only the type of error, no content). Also counted are the theme, the time taken, the app version and the operating system (Android or iOS)."
                    if word else
                    "app opened, puzzle started, solved or stopped, help used, changed settings (text size, dark mode) and errors (only the type of error, no content). Also counted are the time taken, the app version and the operating system (Android or iOS).")
        crash_land = "chosen country and text size" if word else "chosen text size"
        kauf = "Remove ads" if word else "Play without adverts"
        wahl = "Privacy and ads" if word else "Privacy and adverts"
        # Word Loupe: Game Center / Google Play Games und Widget (Featuring-Plan Dez. 2026)
        plus = 1 if word else 0
        zusatz2 = " If you use Google Play Games, a backup copy is also kept in your Play Games account (see section 7). Your phone’s own backup (iCloud or Google) may include it too, as with any app." if word else ""
        spiele = """<h2>7. Game Center, Google Play Games and widgets</h2>
<p>Word Loupe works fully without these services. They are optional and only use the account that is already on your phone.</p>
<ul>
<li><strong>Game Center (iPhone and iPad):</strong> If you are signed in to Game Center on your device, Word Loupe reports achievements (for example “first puzzle solved” or “7-day streak”) and your best streak and number of solved puzzles to the leaderboards. This happens quietly after you solve a puzzle; the app never opens a sign-in window by itself. Apple processes your Game Center name and these results under <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a>. You can turn Game Center off at any time in your device settings.</li>
<li><strong>Google Play Games (Android):</strong> When Google Play Games is available for Word Loupe, the app reports the same achievements and leaderboard values to your Play Games profile and keeps a backup copy of your progress there, so it moves with you to a new phone. Google processes this under <a href="https://policies.google.com/privacy">Google’s privacy policy</a>. You can manage or delete your Play Games profile in the Google Play Games settings.</li>
<li><strong>What we receive:</strong> nothing. We cannot see your Game Center or Play Games name, your results or your backup.</li>
<li><strong>Widgets:</strong> The home screen widget shows today’s puzzle and your streak. This data is shared only between the app and the widget on your own device and is not sent anywhere.</li>
<li><strong>Legal basis:</strong> the performance of the app you use (Art. 6(1)(b) GDPR), at your own request when you use these device services.</li>
</ul>

""" if word else ""
        inhalt = f"""{kopf('symbol.png', 'Privacy policy', f'The “{n}” app for Android and iPhone')}
<div class="kurz"><strong>In short:</strong> {n} needs no account and never asks for your name. Your progress stays on your phone. Anonymous statistics are only sent if you say yes. The app shows ads from Google. If you buy “{kauf}”, you pay through Google Play or the App Store, not to us.</div>

<h2>1. Who is responsible?</h2>
<div class="karte">{ANSCHRIFT_EN}</div>
<p>There is no data protection officer because none is required. If you have questions, just write to the email address above.</p>

<h2>2. Your progress stays on your phone</h2>
<p>{gespeichert} are stored only on your device. We have no access to them. If you delete the app, your progress is deleted too.{zusatz2}</p>

<h2>3. Anonymous statistics (only if you say yes)</h2>
<p>When you first start the app, it asks whether it may count anonymously. Without your yes, nothing is sent.</p>
<h3>What is counted</h3>
<p>{gezaehlt[0].upper() + gezaehlt[1:]}</p>
<h3>What is not counted</h3>
<p>Name, email, phone number, advertising ID, location, screen recordings and anything you type. The app creates a random number so that we can count players without knowing who you are. No personal profile is created, and the IP address is not used for location and is not stored.</p>
<h3>Who processes the statistics</h3>
<p>The statistics are processed by PostHog (PostHog Inc., USA) on servers in the EU (Frankfurt) under a data processing agreement. Any access from the USA, for example for maintenance, is covered by the EU Standard Contractual Clauses. More at <a href="https://posthog.com/privacy">posthog.com/privacy</a>.</p>
<h3>Legal basis, retention and withdrawal</h3>
<p>The legal basis is your consent (Art. 6(1)(a) GDPR and UK GDPR). The data is deleted as soon as it is no longer needed for the statistics, at the latest after 2 years. You can withdraw your consent at any time in the app under Settings › “Anonymous statistics”. Then nothing more is sent and the random number on your phone is deleted.</p>

<h2>4. Crash reports</h2>
<p>If the app crashes or an error occurs, it sends a technical report to Google Firebase Crashlytics (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland). This helps us find and fix errors.</p>
<ul>
<li><strong>What is sent:</strong> the error message, the part of the program affected, phone model, version of Android or iOS and of the app, {crash_land}, and a random installation ID.</li>
<li><strong>What is not sent:</strong> name, email, phone number, advertising ID, location and your progress.</li>
<li><strong>Legal basis:</strong> our legitimate interest in an app that works properly (Art. 6(1)(f) GDPR and UK GDPR). You can object at any time by email.</li>
<li><strong>Retention:</strong> Google deletes the reports after 90 days.</li>
<li><strong>USA:</strong> Google may also process data in the USA. Google is certified under the EU-US Data Privacy Framework and the UK Extension.</li>
</ul>
<p>More: <a href="https://firebase.google.com/support/privacy">firebase.google.com/support/privacy</a></p>

<h2>5. Ads from Google AdMob</h2>
<p>{n} is free and paid for by ads. The ads come from Google AdMob; the provider in Europe is Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland.</p>
<p>To show ads, Google processes data from your device, for example IP address, device type, operating system, language setting and, if you agree, your device’s advertising ID. This is also used to measure whether an ad was shown or tapped and to detect fraud.</p>
<ul>
<li><strong>Your choice:</strong> When you first start the app, Google asks in its own window whether personalised ads may be shown. On iPhone, the system also asks whether the app may track you across apps. If you say no, you only see general ads that are not tailored to you.</li>
<li><strong>Change:</strong> You can change your choice at any time in the app under Settings › “{wahl}”.</li>
<li><strong>Legal basis:</strong> for personalised ads and for storing and reading identifiers on your device, your consent (Art. 6(1)(a) GDPR, § 165(3) Austrian Telecommunications Act 2021, UK PECR). For general ads, our legitimate interest in offering the app for free (Art. 6(1)(f) GDPR).</li>
<li><strong>USA:</strong> Google may also process data in the USA. Google is certified under the EU-US Data Privacy Framework and the UK Extension.</li>
</ul>
<p>More: <a href="https://policies.google.com/privacy">policies.google.com/privacy</a> and <a href="https://policies.google.com/technologies/ads">policies.google.com/technologies/ads</a>.</p>

<h2>6. Purchase “{kauf}”</h2>
<p>If you buy “{kauf}”, payment is handled entirely by Google Play or the Apple App Store. We receive no payment details and no name, only the confirmation that the purchase is valid. The app stores this confirmation on your device. The privacy policies of Google or Apple apply to the payment. The legal basis is the performance of the purchase contract (Art. 6(1)(b) GDPR).</p>

{spiele}<h2>{7 + plus}. If you write to us</h2>
<p>If you send us an email, we use your address and your message only to reply to you (Art. 6(1)(f) GDPR). {'The email the app prepares already contains the app version and phone system so that we can help you better; you can delete this before sending. ' if word else ''}We delete the email once the matter is settled, at the latest after 2 years.</p>

{WEBSEITE_EN.format(nr=8 + plus)}

<h2>{9 + plus}. Children</h2>
<p>{n} is intended for adults. We do not knowingly collect data from children.</p>

<h2>{10 + plus}. Your rights</h2>
<p>You have the right to access, correction, deletion, restriction of processing, data portability and objection. You can withdraw consent at any time. As we do not know who you are, please tell us on which day you switched on the statistics when you contact us about them.</p>
<p>You can also complain to a data protection authority: in Austria the Datenschutzbehörde (<a href="https://www.dsb.gv.at">dsb.gv.at</a>), in the UK the Information Commissioner’s Office (<a href="https://ico.org.uk">ico.org.uk</a>), in Australia the OAIC (<a href="https://www.oaic.gov.au">oaic.gov.au</a>).</p>

<h2>{11 + plus}. Changes</h2>
<p>If the app changes, we update this policy. The version on this page always applies.</p>
<p class="leise">Last updated: {"17 December 2026" if word else STAND_EN}</p>"""
        seite(f"{o}/privacy.html", f"Privacy policy – {n}", inhalt, "en",
              f"Privacy policy of the {n} app: which data the app uses and what choices you have.", bild=f"{o}/symbol.png")


# ---------------------------------------------------------------------------
# Impressum, Barrierefreiheit, 404, app-ads.txt
# ---------------------------------------------------------------------------
def rechtliches():
    alle = [a["name"] for a in SICHTBAR] + [w["name"] for w in WEITERE if w["sichtbar"]]
    namen = ", ".join(alle[:-1]) + " und " + alle[-1]
    def lnk(a, hoch, sprache):
        attr = f' lang="{a["sprache"]}"' if a["sprache"] != sprache else ""
        return f'<a href="{hoch}{a["ordner"]}/{a["hilfe"]}"{attr}>{a["name"]}</a>'
    hilfe_links_de = ", ".join(lnk(a, "", "de") for a in SICHTBAR)
    hilfe_links_en = ", ".join(lnk(a, "../", "en") for a in sorted(SICHTBAR, key=lambda a: a["sprache"] != "en"))
    seite("impressum.html", "Impressum – Lupen-Apps", f"""
<h1>Impressum</h1>
<p>Angaben nach § 5 E-Commerce-Gesetz und Offenlegung nach § 25 Mediengesetz</p>
<div class="karte"><strong>Immografik e.U.</strong><br>Inhaberin: Caroline Tomanik<br>{ANSCHRIFT_DE.split('<br>', 1)[1]}<br><br>Firmenbuchnummer: FN 557712s<br>Firmenbuchgericht: Landesgericht Korneuburg</div>
<p>Tätigkeit: Entwicklung und Veröffentlichung der Apps {namen}.</p>
<p>Grundlegende Richtung: Information zu den Apps, Hilfe und Datenschutz.</p>
""", "de", andere=("en", "en/legal.html"))

    names_en = ", ".join(alle[:-1]) + " and " + alle[-1]
    seite("en/legal.html", "Legal notice – Loupe Apps", f"""
<h1>Legal notice</h1>
<p>Information under § 5 of the Austrian E-Commerce Act and § 25 of the Austrian Media Act</p>
<div class="karte"><strong>Immografik e.U.</strong><br>Owner: Caroline Tomanik<br>{ANSCHRIFT_EN.split('<br>', 1)[1]}<br><br>Commercial register number: FN 557712s<br>Register court: Landesgericht Korneuburg</div>
<p>Activity: development and publication of the apps {names_en}.</p>
<p>Purpose of this website: information about the apps, help and privacy.</p>
""", "en", andere=("de", "impressum.html"))

    seite("barrierefreiheit.html", "Barrierefreiheit – Lupen-Apps", f"""
<h1>Barrierefreiheit</h1>
<p>Unsere Apps und diese Webseite sollen für alle gut lesbar und einfach zu bedienen sein, besonders für Menschen mit nachlassender Sehkraft.</p>
<h2>Diese Webseite</h2>
<p>Wir richten uns nach den Regeln WCAG 2.2, Stufe AA. Bei den Farben erreichen wir die strengere Stufe AAA (Kontrast mindestens 7 zu 1).</p>
<ul>
<li>Große Grundschrift. Sie können die Seite im Browser bis 400 % vergrößern, ohne seitlich scrollen zu müssen.</li>
<li>Heller und dunkler Modus nach Ihrer Geräte-Einstellung (die Startseite ist immer hell), dazu mehr Kontrast, wenn Sie „Kontrast erhöhen“ eingeschaltet haben.</li>
<li>Alle Links sind groß genug zum Antippen und mit der Tastatur erreichbar. Der Fokus ist deutlich sichtbar.</li>
<li>Klare Überschriften, damit Vorlese-Programme die Seite gut gliedern können. Bilder ohne Inhalt werden nicht vorgelesen.</li>
<li>Nur eine kurze Bildvorschau im Handy beim Öffnen der Seite (unter 3 Sekunden). Bei „Bewegungen reduzieren“ entfällt sie. Keine Zeitlimits, keine Cookies.</li>
</ul>
<h2>Die Apps</h2>
<p>Was die einzelnen Apps bieten, steht jeweils in der Hilfe: {hilfe_links_de}.</p>
<h2>Etwas funktioniert nicht gut?</h2>
<p>Schreiben Sie an <a href="mailto:{MAIL}?subject=Barrierefreiheit">{MAIL}</a>. Wir antworten innerhalb weniger Tage und suchen gemeinsam eine Lösung.</p>
<p class="leise">Stand: Dezember 2026</p>
""", "de", "Barrierefreiheit der Lupen-Apps und dieser Webseite: große Schrift, starke Kontraste, Vorlese-Funktion, WCAG 2.2.",
          andere=("en", "en/accessibility.html"))

    seite("en/accessibility.html", "Accessibility – Loupe Apps", f"""
<h1>Accessibility</h1>
<p>Our apps and this website should be easy to read and easy to use for everyone, especially for people whose eyesight is not what it used to be.</p>
<h2>This website</h2>
<p>We follow the WCAG 2.2 guidelines, level AA. For colours we meet the stricter level AAA (contrast of at least 7 to 1).</p>
<ul>
<li>Large base text. You can zoom the page in your browser up to 400% without scrolling sideways.</li>
<li>Light and dark mode following your device setting (the home page is always light), with more contrast if you have turned on “Increase contrast”.</li>
<li>All links are large enough to tap and can be reached with the keyboard. The focus is clearly visible.</li>
<li>Clear headings so that screen readers can structure the page. Decorative images are not read out.</li>
<li>Only a short preview in the phone picture when the page opens (under 3 seconds). It is turned off with “Reduce motion”. No time limits, no cookies.</li>
</ul>
<h2>The apps</h2>
<p>What each app offers is described in its help page: {hilfe_links_en}.</p>
<h2>Something does not work well?</h2>
<p>Write to <a href="mailto:{MAIL}?subject=Accessibility">{MAIL}</a>. We reply within a few days and look for a solution together.</p>
<p class="leise">Last updated: December 2026</p>
""", "en", "Accessibility of the Loupe Apps and this website: large print, strong contrast, screen reader support, WCAG 2.2.",
          andere=("de", "barrierefreiheit.html"))

    # 404: absolute Links, weil die Seite unter jeder Adresse erscheinen kann (nur Cloudflare nutzt sie).
    (WURZEL / "404.html").write_text(f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="p:domain_verify" content="8ac6fca6f1a1fc43f9d83e2928c11206">
<meta name="color-scheme" content="light dark">
<meta name="robots" content="noindex">
<title>Seite nicht gefunden</title>
<link rel="stylesheet" href="/stil.css?v={stil_version()}">
</head><body><main id="inhalt">
<h1>Seite nicht gefunden</h1>
<p>Diese Seite gibt es leider nicht (mehr).</p>
<p><a class="knopf" href="/">Zu allen Apps</a></p>
<h2 lang="en">Page not found</h2>
<p lang="en">Sorry, this page does not exist. <a href="/en/">Go to all apps</a></p>
</main></body></html>
""", encoding="utf-8")

    (WURZEL / "app-ads.txt").write_text(
        f"google.com, {ADMOB_PUBLISHER}, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    # Suchmaschinen und KI-Suchdienste ausdrücklich erlauben (siehe Skill lupen-seo-ki-suche).
    ki_bots = ["OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "ClaudeBot",
               "Claude-SearchBot", "Claude-User", "Google-Extended", "Applebot", "Applebot-Extended", "Bingbot"]
    (WURZEL / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /walda/reels/\n\n"
        + "".join(f"User-agent: {b}\n" for b in ki_bots) + "Allow: /\nDisallow: /walda/reels/\n\n"
        + f"Sitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")

    # Google-Bestätigungsdatei (google*.html) nicht in die Sitemap, sie muss aber liegen bleiben.
    import datetime
    heute = datetime.date.today().isoformat()
    seiten = sorted(p.relative_to(WURZEL).as_posix() for p in WURZEL.rglob("*.html")
                    if p.name != "404.html" and not p.name.startswith("google")
                    and p.relative_to(WURZEL).parts[0] not in VERSTECKT
                    and (p.relative_to(WURZEL).parts[0] not in ("walda-merkt", "walda-1x1", "farbenzeit")  # noindex, bis die App im Store ist
                         or p.relative_to(WURZEL).as_posix() == "walda-merkt/index.html")  # Ankündigung, darf gefunden werden
                    and not p.relative_to(WURZEL).as_posix().startswith(("_", "."))
                    and "/neu/" not in p.relative_to(WURZEL).as_posix()  # Vorschauseiten (lupe_seiten.py, noindex)
                    # Walda hat eigene Adresse + Sitemap (walda.lupenapps.com/sitemap.xml). Die Kopien unter
                    # lupenapps.com/walda/ zeigen per canonical dorthin und gehören nicht in diese Sitemap.
                    # Ausnahme: Datenschutz (diese Adresse steht in den Stores).
                    and (p.relative_to(WURZEL).parts[0] != "walda"
                         or p.relative_to(WURZEL).as_posix() == "walda/datenschutz.html"))

    def wichtig(s):
        if s in ("index.html", "en/index.html"):
            return "1.0"
        return "0.9" if s.endswith("index.html") else "0.5"
    urls = "".join(f"<url><loc>{url_von(s)}</loc><lastmod>{heute}</lastmod><priority>{wichtig(s)}</priority></url>\n"
                   for s in seiten)
    (WURZEL / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")


if __name__ == "__main__":
    datenschutz_de()  # zuerst: liest die bestehenden Dateien
    startseiten()
    app_seiten()
    hilfe_seiten()
    datenschutz_en()
    datenschutz_techniklupe()
    rechtliches()
    print("fertig")
