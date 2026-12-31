#!/usr/bin/env python3
"""Neuerungen der App Gärtnermond auf lupenapps.com/gaertnermond/ einbauen, je App-Version ein Schritt.

  python3 _werkzeug/gaertnermond_neuerungen.py store     Welche Version steht im App Store und bei Google Play?
  python3 _werkzeug/gaertnermond_neuerungen.py 1.1       Texte und Bilder zu Version 1.1 einbauen
  Danach: python3 _werkzeug/bauen.py (Sitemap), am Handy und PC prüfen, dann online stellen.

Regel (Caroline, 31.12.2026): Jede Version kommt erst auf die Seite, wenn genau dieses Update im Store ist.
Geändert werden gaertnermond/index.html und llms.txt. Passt eine Textstelle nicht mehr, bricht das Skript ab
und schreibt nichts. Schon eingebaute Versionen erkennt es am Kommentar „Stand: App-Version“.
"""
import datetime
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

SEITE = pathlib.Path(__file__).resolve().parent.parent / "gaertnermond"
APPLE = "https://itunes.apple.com/lookup?id=6842170813&country=at"
GOOGLE = "https://play.google.com/store/apps/details?id=at.gaertnermond.app&hl=de&gl=AT"


def handy(bild, alt):
    return ('<div class="buehne"><div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span>'
            f'<img src="bilder/handy/{bild}.webp" alt="{alt}" width="600" height="1414" loading="lazy"></div></div></div>')


def tablet(bild, alt):
    return ('<div class="buehne"><div class="tablet">'
            f'<img src="bilder/{bild}.webp" alt="{alt}" width="1194" height="834" loading="lazy"></div></div>')


def abschnitt(marke, titel, text, bild):
    return (f'<section class="f">\n <div><span class="pill">{marke}</span><h2>{titel}</h2>\n'
            f' <p>{text}</p></div>\n {bild}\n</section>\n')


# Vor welchem Abschnitt eingefügt wird, erkennt das Skript an der Marke (class="pill") dieses Abschnitts.
VERSIONEN = {
    "1.1": dict(
        abschnitte=[
            ("BAUERNREGELN", abschnitt(
                "WETTER GENAUER · PRO", 'Das Wetter, <span class="hl">übersetzt</span> für den Garten',
                "Wann es regnet, wie stark der Wind wird und wie kalt die Nacht: Gärtnermond sagt gleich dazu, "
                "was das für Töpfe und Beete heißt. Mit Aussicht auf die nächsten 7 Tage.",
                handy("08_wetter", "Wetter genauer: Töpfe und Kästen heute gießen, kein Frost heute Nacht, hohe Töpfe ab 15 Uhr sichern, dazu der Temperaturverlauf"))),
            (None, abschnitt(
                "AUCH AM TABLET", 'Mehr Platz, <span class="hl">alles</span> im Blick',
                "Am Tablet stehen Mond, Wetter und Aufgaben nebeneinander. Im Kalender sehen Sie den ganzen Monat.",
                tablet("11_tablet", "Startseite am Tablet: links Mond und Wetter, rechts die Aufgaben für heute"))),
        ],
        ersetzen=[
            ("index.html", "eine ruhige dunkle Ansicht für den Abend und eine Vorlesefunktion.",
             "und eine ruhige dunkle Ansicht für den Abend. Auf Knopfdruck liest Gärtnermond vor: den Tag, den Kalender, Ihre Pflanzen und die Wetterwarnung."),
            ("index.html", "<li>14-Tage-Vorschau</li>", "<li>Wetter genauer: Regen, Wind und 7 Tage</li><li>14-Tage-Vorschau</li>"),
            ("index.html", "Die Extras lassen sich auch kostenlos mit einem kurzen Video freischalten.",
             "Vorschau, Nachbarn-Check und Monatsplan lassen sich auch kostenlos mit einem kurzen Video freischalten."),
            ("llms.txt", "(Wetterdaten: MET Norway)", "(Wetterdaten: MET Norway), Ansicht für Tablets, am iPhone Siri-Kurzbefehle und Widget für den Sperrbildschirm"),
            ("llms.txt", "dunkle Ansicht, Vorlesen,", "dunkle Ansicht, Vorlesen (Tag, Kalender, Pflanzen, Wetterwarnung),"),
            ("llms.txt", "keine Werbung, 14-Tage-Vorschau,", "keine Werbung, „Wetter genauer“ (Regen, Wind, Temperaturverlauf, 7 Tage), 14-Tage-Vorschau,"),
            ("llms.txt", "Die Extras lassen sich auch kostenlos mit einem kurzen Video freischalten.",
             "Vorschau, Nachbarn-Check und Monatsplan lassen sich auch kostenlos mit einem kurzen Video freischalten."),
        ],
        fragen=[("Kann ich Siri nach dem Mond fragen?",
                 "Ja, am iPhone. Fragen Sie zum Beispiel: „Wann ist Vollmond im Gärtnermond?“ Siri antwortet, ohne dass Sie die App "
                 "öffnen. Dazu gibt es ein Widget für den Sperrbildschirm mit dem Mond von heute, der Tagesart und dem nächsten Vollmond.")],
    ),
    "1.2": dict(
        abschnitte=[
            ("FROSTWARNUNG", abschnitt(
                "GIESSPLAN", 'Auch die <span class="hl">Orchidee</span> hat ihren Tag',
                "Der Gießplan zeigt, welche Zimmerpflanze heute Wasser braucht. Wählen Sie aus 22 Pflanzen oder tragen Sie eigene ein. "
                "Auf Wunsch erinnert Sie das Handy. Kostenlos, auch ohne Garten.",
                handy("09_giessplan", "Gießplan: Heute gießen, Einblatt im Bad und Orchidee in der Küche, mit den Knöpfen Gegossen und Noch feucht"))),
        ],
        ersetzen=[
            ("llms.txt", "bis zu drei Aufgaben pro Tag,", "bis zu drei Aufgaben pro Tag, Gießplan für Zimmerpflanzen (22 Pflanzen und eigene, kostenlos),"),
        ],
        fragen=[("Hilft Gärtnermond auch bei Zimmerpflanzen?",
                 "Ja. Der Gießplan kennt 22 Zimmerpflanzen und schlägt vor, wie oft sie im Sommer und im Winter Wasser brauchen. "
                 "Sie können die Abstände ändern und eigene Pflanzen eintragen. Der Gießplan ist kostenlos.")],
    ),
    "1.3": dict(
        abschnitte=[
            ("FÜR ALLE GUT LESBAR", abschnitt(
                "JAHRESKREIS", 'Das ganze <span class="hl">Gartenjahr</span> auf einen Blick',
                "Sonnenwenden, Frühlings- und Herbstbeginn und 19 Lostage, jeder mit Spruch und Gartentipp. "
                "Auf Wunsch erinnert Sie Gärtnermond am Abend davor. Kostenlos.",
                handy("10_jahreskreis", "Jahreskreis: noch 40 Tage bis zur Sommersonnenwende, darunter Eisheilige, Medardus, Schafskälte und Johanni mit Datum"))),
        ],
        ersetzen=[
            ("llms.txt", "Bauernregeln und Lostage mit Erklärung,",
             "Bauernregeln und Lostage mit Erklärung, Jahreskreis mit vier Sonnentagen und 19 Lostagen samt Erinnerung am Vortag (kostenlos),"),
        ],
        fragen=[("Erinnert mich die App an die Eisheiligen?",
                 "Ja, wenn Sie möchten. Im Jahreskreis schalten Sie die Erinnerung für jeden Tag einzeln ein. Sie kommt am Abend davor, "
                 "um 17, 18 oder 19 Uhr. Am Anfang sind alle Erinnerungen ausgeschaltet.")],
    ),
}


def einmal(text, alt, neu, wo):
    if text.count(alt) != 1:
        raise SystemExit(f"Abbruch, nichts geändert: Stelle {text.count(alt)}-mal gefunden statt einmal in {wo}:\n  {alt[:90]}")
    return text.replace(alt, neu)


def einbauen(version):
    v = VERSIONEN[version]
    dateien = {n: (SEITE / n).read_text(encoding="utf-8") for n in ("index.html", "llms.txt")}
    html = dateien["index.html"]
    da = re.search(r"<!-- Stand: App-Version ([\d.]+) -->", html)
    stand = da.group(1) if da else "1.0"
    if stand >= version:
        raise SystemExit(f"Version {version} ist schon eingebaut (Stand {stand}).")
    fehlt = [n for n in VERSIONEN if stand < n < version]
    if fehlt:
        raise SystemExit(f"Abbruch: zuerst {', '.join(fehlt)} einbauen.")

    for vor, block in v["abschnitte"]:
        if vor is None:   # nach dem letzten Abschnitt, vor Pro
            html = einmal(html, '\n<section class="pro" id="pro">', block + '\n<section class="pro" id="pro">', "index.html")
            continue
        stelle = re.compile(r'<section class="f(?: um)?"[^>]*>\n <div><span class="pill">' + re.escape(vor) + "</span>")
        if len(stelle.findall(html)) != 1:
            raise SystemExit(f"Abbruch, nichts geändert: Abschnitt „{vor}“ nicht eindeutig gefunden.")
        html = stelle.sub(lambda m: block + m.group(0), html)
    # Bilder wieder abwechselnd rechts und links
    zahl = iter(range(99))
    html = re.sub(r'<section class="f(?: um)?"', lambda m: '<section class="f um"' if next(zahl) % 2 else '<section class="f"', html)

    # Fragen: sichtbar am Ende der Liste und in den Daten für Google (FAQPage)
    faq = re.search(r'<script type="application/ld\+json">(\{[^\n]*"@type": "FAQPage"[^\n]*\})</script>', html)
    if not faq:
        raise SystemExit("Abbruch, nichts geändert: FAQPage nicht gefunden.")
    daten = json.loads(faq.group(1))
    neu = ""
    for frage, antwort in v["fragen"]:
        daten["mainEntity"].append({"@type": "Question", "name": frage, "acceptedAnswer": {"@type": "Answer", "text": antwort}})
        neu += f" <details><summary>{frage}</summary><p>{antwort}</p></details>\n"
    html = html.replace(faq.group(1), json.dumps(daten, ensure_ascii=False))
    anfang = html.index('<section class="faq" id="fragen">')
    ende = html.index("</section>", anfang)
    html = html[:ende] + neu + html[ende:]

    if version == "1.1":   # neue Gestaltung fürs Tablet: Nummer erhöhen, sonst kommt altes CSS aus dem Zwischenspeicher
        html = re.sub(r"gaertnermond\.css\?v=(\d+)", lambda m: f"gaertnermond.css?v={int(m.group(1)) + 1}", html)
    html = re.sub(r'"dateModified": "[\d-]+"', f'"dateModified": "{datetime.date.today()}"', html, count=1)
    marke = f"<!-- Stand: App-Version {version} -->"
    html = html.replace(da.group(0), marke) if da else einmal(html, "<body>\n", f"<body>\n{marke}\n", "index.html")
    dateien["index.html"] = html
    for datei, alt, text in v["ersetzen"]:
        dateien[datei] = einmal(dateien[datei], alt, text, datei)
    for name, inhalt in dateien.items():
        (SEITE / name).write_text(inhalt, encoding="utf-8")
    print(f"Version {version} eingebaut. Jetzt bauen.py laufen lassen und die Seite ansehen.")


def holen(adresse):
    bitte = urllib.request.Request(adresse, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(bitte, timeout=30) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as f:
        if f.code == 404:
            return None
        raise


def store():
    apple = json.loads(holen(APPLE))["results"]
    print("App Store:  ", apple[0]["version"] if apple else "noch nicht im Store")
    google = holen(GOOGLE)
    nummer = re.search(r'\[\[\["(\d+(?:\.\d+)+)"\]\]', google or "")
    print("Google Play:", "noch nicht im Store" if google is None else nummer.group(1) if nummer else "im Store, Nummer nicht lesbar")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("store", *VERSIONEN):
        raise SystemExit(__doc__)
    store() if sys.argv[1] == "store" else einbauen(sys.argv[1])
