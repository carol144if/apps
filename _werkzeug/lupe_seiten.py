"""Wortlupe- und Zahlenlupe-Seiten im Gärtnermond-Stil (echtes 3D-Handy, Marker-Überschriften, Band, Pro-Box, Fragen).

Caroline 17.12.2026: „Die Seite von Gärtnermond finde ich sehr schön, mach eine Vorschau für Wortlupe und Zahlenlupe.“
VORSCHAU = False schreibt nach <app>/neu/index.html (noindex, nicht in der Sitemap).
Nach Carolines Ja: VORSCHAU = False, dann ersetzt das Skript <app>/index.html; in bauen.py den Pfad in EIGENE_PFADE eintragen.
Aufruf: python3 _werkzeug/lupe_seiten.py
"""
import html
import json
from pathlib import Path

from raetsel_ratgeber import APPS as RATGEBER, AUTORIN, themen_liste

WURZEL = Path(__file__).resolve().parent.parent
DOMAIN = "https://lupenapps.com"
VORSCHAU = False
STAND = "17.12.2026"


def handy(src, alt, b=900, h=2116, lazy=True):
    lade = ' loading="lazy"' if lazy else ""
    return (f'<div class="buehne"><div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span>'
            f'<img src="{src}" alt="{html.escape(alt)}" width="{b}" height="{h}"{lade}></div></div></div>')


def tablet(src, alt, b, h):
    return (f'<div class="buehne"><div class="tablet"><img src="{src}" alt="{html.escape(alt)}" width="{b}" height="{h}" loading="lazy"></div></div>')


APPS = {
    "wortlupe": dict(
        name="Wortlupe", thema="", genre="Wortsuche",
        play="https://play.google.com/store/apps/details?id=at.wortlupe.app",  # iPhone: noch nicht im App Store (2.1.2027)
        titel="Wortlupe: Wortsuche in großer Schrift – gratis App",
        beschreibung="Wortsuchrätsel in großer Schrift: jeden Tag ein neues Suchsel (Buchstabensalat) für Android. "
                     "Gratis, ohne Konto, gut lesbar für Seniorinnen und Senioren.",
        pill="WORTSUCHE · GROSSE SCHRIFT · JEDEN TAG NEU",
        h1='Jeden Tag ein Wortsuchrätsel in <span class="hl">großer</span> Schrift.',
        lead="Wortlupe ist ein ruhiges Wortsuchrätsel für Android-Handys und Tablets. Im Buchstabenfeld verstecken sich Wörter zu einem Thema. "
             "Ersten Buchstaben antippen, dann den letzten, gefunden.",
        held=("../bilder/handy/wortlupe-spiel.webp", "Wortlupe am Handy: Rätsel Pferde in großer Schrift, drei von fünf Wörtern gefunden und farbig markiert"),
        kauf=("../bilder/wortlupe-kauf-hell.webp", "Kauf-Bildschirm: Wortlupe ohne Werbung, einmal 5,99 €, auch ohne Internet spielbar"),
        punkte=[("Aa", "Drei Schriftgrößen bis Riesig"), ("☀", "Jeden Tag ein neues Rätsel"),
                ("✓", "Kein Zeitdruck, kein Konto"), ("☾", "Heller und dunkler Modus")],
        abschnitte=[
            dict(pill="TAGESRÄTSEL", h2='Jeden Morgen ein <span class="hl">neues</span> Rätsel',
                 text="Jeden Tag wartet ein Wortsuchrätsel zu einem Thema, zum Beispiel „Apfel und Birne“. "
                      "Alle bekommen dasselbe Rätsel, so können Sie mit Familie und Freunden darüber reden.",
                 liste=["Leicht, Mittel oder Knifflig", "Wörter für Deutschland, Österreich und die Schweiz", "Starten Sie Ihre Serie"],
                 bild=handy("../bilder/handy/wortlupe-start.webp", "Startseite: Wie schwer soll es sein? Leicht, Mittel oder Knifflig, darunter das Tagesrätsel Pferde")),
            dict(pill="ANTIPPEN STATT WISCHEN", h2='Ersten Buchstaben, letzten Buchstaben, <span class="hl">gefunden</span>',
                 text="Kein Ziehen quer über das Feld. Sie tippen den ersten und den letzten Buchstaben an. "
                      "Wörter liegen waagrecht, senkrecht und diagonal. Gefundene Wörter bleiben farbig markiert.",
                 liste=["Große, klare Buchstaben", "Tipp zeigen, wenn Sie nicht weiterkommen",
                        "Dunkler Modus, sanft für die Augen am Abend"],
                 bild=handy("../bilder/handy/wortlupe-dunkel.webp", "Rätsel Pferde im dunklen Modus, gefundene Wörter farbig markiert")),
            dict(pill="TABLET", h2='Noch größer auf dem <span class="hl">Tablet</span>',
                 text="Wortlupe läuft auch auf Android-Tablets, hochkant und quer. "
                      "Im Querformat ordnet sich die App neu an, damit alles groß und gut erreichbar bleibt.",
                 liste=[], bild=tablet("../bilder/tablet-wortlupe.webp", "Wortlupe auf dem Tablet im Querformat", 1024, 768),
                 zitat="Sie kommen aus dem Rätselbuch „Wortlupe“? Schön, dass Sie da sind. In der App wartet jeden Tag ein neues Rätsel in derselben großen Schrift."),
        ],
        pro=["Keine Werbung mehr, auch kein Video nach dem Rätsel", "Unbegrenzt rätseln, auch frühere Tagesrätsel",
             "Ganz ohne Internet spielbar: zu Hause, im Zug, im Urlaub", "Gilt auch auf einem neuen Handy mit demselben Google- oder Apple-Konto"],
        fragen=[
            ("Was ist Wortlupe?", "Wortlupe ist eine kostenlose App mit Wortsuchrätseln in großer Schrift, auf Deutsch und für Android. Jeden Tag gibt es ein neues Rätsel zu einem Thema. Sie brauchen kein Konto und haben keinen Zeitdruck."),
            ("Ist Wortlupe kostenlos?", "Ja. Wortlupe ist gratis und wird durch Werbung finanziert. Mit einem einmaligen Kauf um 5,99 € spielen Sie ohne Werbung und ganz ohne Internet. Es ist kein Abo."),
            ("Brauche ich ein Konto?", "Nein. Es gibt keine Anmeldung. Sie öffnen die App und spielen."),
            ("Wie groß ist die Schrift?", "Sie wählen zwischen Groß, Sehr groß und Riesig. Zusätzlich folgt die App der Schriftgröße Ihres Handys."),
            ("Gibt es Wortlupe für das iPhone?", "Noch nicht. Wortlupe gibt es für Android bei Google Play. Die Fassung für iPhone und iPad ist in Vorbereitung."),
            ("Kann ich Wortlupe auf dem Tablet spielen?", "Ja. Wortlupe läuft auf Android-Tablets, hochkant und quer."),
            ("Was ist an Wortlupe anders als an anderen Rätsel-Apps?", "Die Buchstaben sind von Anfang an groß und lassen sich bis Riesig stellen. Sie tippen nur den ersten und den letzten Buchstaben an, statt zu wischen. Es gibt keine Uhr, und Werbung erscheint nie mitten im Rätsel."),
            ("Wer steckt hinter Wortlupe?", "Wortlupe kommt von Caroline Tomanik, Entwicklerin aus Österreich. Unter dem Namen Lupen-Apps macht sie ruhige Apps in großer Schrift."),
            ("Kann ich Wortlupe ohne Internet spielen?", "Mit dem Kauf „Ohne Werbung“ spielen Sie ganz ohne Internet. In der Gratis-Version braucht ein neues Rätsel kurz eine Internetverbindung."),
            ("Gibt es Wortlupe auch als Buch?", "Ja, das Rätselbuch „Wortlupe“ mit Wortsuchrätseln in großer Schrift gibt es als Taschenbuch bei Amazon."),
        ],
    ),
    "zahlenlupe": dict(
        name="Zahlenlupe", thema="thema-zahlenlupe", genre="Sudoku",
        play="https://play.google.com/store/apps/details?id=at.zahlenlupe.app",  # iPhone: noch nicht im App Store (2.1.2027)
        titel="Zahlenlupe: Sudoku mit großen Zahlen – gratis App",
        beschreibung="Sudoku mit großen Zahlen und Tasten: jeden Tag ein neues Sudoku für Android, leicht bis knifflig. "
                     "Gratis, ohne Konto, gut lesbar für Seniorinnen und Senioren.",
        pill="SUDOKU · GROSSE ZAHLEN · JEDEN TAG NEU",
        h1='Sudoku mit <span class="hl">großen</span> Zahlen und großen Tasten.',
        lead="Zahlenlupe ist ein ruhiges Sudoku für Android-Handys und Tablets. Jeden Tag gibt es ein neues Tagesrätsel, "
             "von leicht bis knifflig. Feld antippen, Zahl antippen, fertig.",
        held=("../bilder/handy/zahlenlupe-spiel.webp", "Zahlenlupe am Handy: Sudoku mit großen Zahlen, darunter große Tasten 1 bis 9"),
        kauf=("../bilder/zahlenlupe-kauf-hell.webp", "Kauf-Bildschirm: Zahlenlupe ohne Werbung, einmal 5,99 €, auch ohne Internet spielbar"),
        punkte=[("12", "Große Ziffern, große Tasten"), ("☀", "Jeden Tag ein neues Sudoku"),
                ("?", "Tipps, die erklären, warum"), ("☾", "Heller und dunkler Modus")],
        abschnitte=[
            dict(pill="TAGESRÄTSEL", h2='Jeden Tag ein neues <span class="hl">Sudoku</span>',
                 text="Morgens wartet das Sudoku des Tages. Sie sehen auf einen Blick, wie viele Felder noch offen sind, "
                      "und spielen später einfach weiter.",
                 liste=["Leicht, Mittel oder Knifflig", "Freies Spiel: jeden Tag ein weiteres Sudoku in Ihrer Wunschstufe, mit Kauf unbegrenzt"],
                 bild=handy("../bilder/handy/zahlenlupe-start.webp", "Startseite: Sudoku des Tages, noch 35 von 49 Feldern offen, darunter Frühere Tagesrätsel und der Sudoku-Adventkalender")),
            dict(pill="GROSSE TASTEN", h2='Feld antippen, Zahl <span class="hl">antippen</span>',
                 text="Die Ziffern sind groß und klar, die Tasten breit genug für jeden Finger. "
                      "Unter jeder Zahl steht, wie oft sie noch fehlt.",
                 liste=["Notizen wie auf Papier", "Hilfe zeigt, welches Feld passt und warum",
                        "Dunkler Modus, sanft für die Augen am Abend", "Auch auf dem Tablet, hochkant und quer"],
                 bild=handy("../bilder/handy/zahlenlupe-dunkel.webp", "Sudoku im dunklen Modus mit großen Zahlen und den Tasten Zurück, Löschen, Notiz und Hilfe")),
            dict(pill="IHR FORTSCHRITT", h2='Nur für Sie, ohne <span class="hl">Rangliste</span>',
                 text="Sie sehen, wie viele Tage in Folge Sie gerätselt haben, und im Kalender jedes gelöste Tagesrätsel. "
                      "Ohne Vergleich mit anderen, ohne Druck.",
                 liste=["Tage in Folge und längste Serie", "Gelöste Rätsel je Schwierigkeit"],
                 bild=handy("../bilder/handy/zahlenlupe-fortschritt.webp", "Fortschritt: 4 Tage in Folge, Kalender Dezember 2026 mit zwei gelösten Tagesrätseln, gelöste Rätsel je Stufe")),
        ],
        pro=["Keine Werbung mehr, auch kein Video nach dem Rätsel", "Ganz ohne Internet spielbar: zu Hause, im Zug, im Urlaub",
             "Unbegrenzt Sudokus spielen, auch frühere Tagesrätsel, ein ganzes Jahr zurück", "Lösungshilfe sofort, ganz ohne Video"],
        fragen=[
            ("Was ist Zahlenlupe?", "Zahlenlupe ist eine kostenlose Sudoku-App mit großen Zahlen und großen Tasten, auf Deutsch und für Android. Jeden Tag gibt es ein neues Sudoku, leicht, mittel oder knifflig. Sie brauchen kein Konto und haben keinen Zeitdruck."),
            ("Ist Zahlenlupe kostenlos?", "Ja. Zahlenlupe ist gratis und wird durch Werbung finanziert. Mit einem einmaligen Kauf um 5,99 € spielen Sie ohne Werbung und ganz ohne Internet. Es ist kein Abo."),
            ("Brauche ich ein Konto?", "Nein. Es gibt keine Anmeldung. Sie öffnen die App und spielen."),
            ("Welche Schwierigkeiten gibt es?", "Leicht, Mittel und Knifflig. Das Tagesrätsel spielen Sie in der Schwierigkeit Ihrer Wahl."),
            ("Hilft mir die App, wenn ich nicht weiterkomme?", "Ja. Ein Tipp zeigt Schritt für Schritt, welches Feld als Nächstes passt und warum."),
            ("Gibt es Zahlenlupe für das iPhone?", "Noch nicht. Zahlenlupe gibt es für Android bei Google Play. Die Fassung für iPhone und iPad ist in Vorbereitung."),
            ("Kann ich Zahlenlupe auf dem Tablet spielen?", "Ja. Zahlenlupe läuft auf Android-Tablets, hochkant und quer."),
            ("Was ist an Zahlenlupe anders als an anderen Rätsel-Apps?", "Zahlen und Tasten sind von Anfang an groß. Die Hilfe trägt nicht einfach eine Zahl ein, sondern erklärt, warum sie passt. Es gibt kein Zeitlimit und keine Rangliste, und Werbung erscheint nie mitten im Rätsel."),
            ("Wer steckt hinter Zahlenlupe?", "Zahlenlupe kommt von Caroline Tomanik, Entwicklerin aus Österreich. Unter dem Namen Lupen-Apps macht sie ruhige Apps in großer Schrift."),
            ("Kann ich Zahlenlupe ohne Internet spielen?", "Mit dem Kauf „Ohne Werbung“ spielen Sie ganz ohne Internet. In der Gratis-Version braucht ein neues Rätsel kurz eine Internetverbindung."),
        ],
    ),
}


def seite(ordner, a):
    tiefe = "../../" if VORSCHAU else "../"
    app = "../" if VORSCHAU else ""  # Weg zum App-Ordner (symbol.png, hilfe.html)
    url = f"{DOMAIN}/{ordner}/"

    def pfad(p):  # Bildpfade sind relativ zum App-Ordner geschrieben
        return p.replace("../", tiefe, 1) if p.startswith("../") else p

    daten = [
        {"@context": "https://schema.org", "@type": "MobileApplication", "name": a["name"], "url": url,
         "description": a["beschreibung"], "image": f"{url}symbol.png", "operatingSystem": "Android",
         "applicationCategory": "GameApplication", "genre": a["genre"], "inLanguage": "de",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
         "author": AUTORIN,
         "publisher": {"@id": "https://lupenapps.com/#organisation"}, "sameAs": [a["play"]]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": t}} for f, t in a["fragen"]]},
    ]
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in daten)
    robots = '<meta name="robots" content="noindex">\n' if VORSCHAU else ""

    teile = []
    for i, s in enumerate(a["abschnitte"]):
        lis = "".join(f"<li>{x}</li>" for x in s["liste"])
        ul = f"<ul>{lis}</ul>" if lis else ""
        zitat = f'<div class="zitat">{s["zitat"]}</div>' if s.get("zitat") else ""
        bild = s["bild"].replace('src="../', f'src="{tiefe}')
        teile.append(f"""<section class="f{' um' if i % 2 else ''}">
 <div><span class="pill">{s['pill']}</span><h2>{s['h2']}</h2>
 <p>{s['text']}</p>{ul}{zitat}</div>
 {bild}
</section>""")
    punkte = "".join(f'<li><span aria-hidden="true">{z}</span>{t}</li>' for z, t in a["punkte"])
    pro = "".join(f"<li>{x}</li>" for x in a["pro"])
    fragen = "".join(f"<details><summary>{f}</summary><p>{t}</p></details>\n" for f, t in a["fragen"])
    held_src, held_alt = a["held"]
    andere = "zahlenlupe" if ordner == "wortlupe" else "wortlupe"
    andere_name = "Zahlenlupe" if ordner == "wortlupe" else "Wortlupe"

    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{a['titel']}</title>
<meta name="description" content="{a['beschreibung']}">
{robots}<meta name="theme-color" content="#FBF8F2">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lupen-Apps">
<meta property="og:locale" content="de_AT">
<meta property="og:title" content="{a['titel']}">
<meta property="og:description" content="{a['beschreibung']}">
<meta property="og:image" content="{url}symbol.png">
<meta property="og:url" content="{url}">
{ld}
<link rel="icon" href="{app}symbol.png" type="image/png">
<link rel="apple-touch-icon" href="{app}symbol.png">
<link rel="stylesheet" href="{tiefe}lupe-seite.css?v=7">
</head>
<body class="{a['thema']}">
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="wrap">
<header class="top">
 <img src="{app}symbol.png" alt="" width="48" height="48">
 <b>{a['name']}</b>
 <nav aria-label="Seiten-Navigation"><a href="#funktionen">Funktionen</a><a href="#ohne-werbung">Ohne Werbung</a><a href="#wissen">Zum Ausdrucken</a><a href="#fragen">Fragen</a><a href="{tiefe}index.html">Alle Apps</a></nav>
</header>
<main id="inhalt">
<section class="hero">
 <div>
  <span class="pill">{a['pill']}</span>
  <h1>{a['h1']}</h1>
  <p class="lead">{a['lead']}</p>
  <div class="btns" id="laden">
   <a class="abzeichen" href="{a['play']}"><img src="{tiefe}bilder/store/google-play-de.png" alt="Jetzt bei Google Play" width="202" height="60"></a>
  </div>
  <p class="bald">iPhone und iPad: bald im App Store</p>
  <p class="klein">Kostenlos · ohne Konto · ohne Zeitdruck · gemacht in Österreich</p>
 </div>
 {handy(pfad(held_src), held_alt, lazy=False)}
</section>
</main>
</div>

<div class="band"><ul class="wrap punkte">{punkte}</ul></div>

<div class="wrap" id="funktionen">
{chr(10).join(teile)}

<section class="pro" id="ohne-werbung">
 <div><span class="pill">OHNE WERBUNG</span><h2>Einmal kaufen, <span class="sonne">kein Abo</span></h2>
 <p>{a['name']} ist gratis und wird durch Werbung finanziert. Wer möchte, kauft einmal und spielt dann so:</p>
 <ul>{pro}</ul>
 <p class="preis">5,99 €</p><p>einmalig, in der App. Bezahlt wird sicher über Google Play oder den App Store.</p></div>
 {handy(pfad(a['kauf'][0]), a['kauf'][1], 540, 1288)}
</section>

<section class="wissen" id="wissen" aria-labelledby="wissen-titel">
 <h2 id="wissen-titel">{RATGEBER[ordner]["wissen"]}</h2>
 {themen_liste(ordner)}
</section>

<section class="faq" id="fragen" aria-labelledby="fragen-titel">
 <h2 id="fragen-titel">Häufige Fragen</h2>
 {fragen}
 <p class="mehr"><a href="{app}hilfe.html">Hilfe und alle Fragen</a><!--email_off--><a href="mailto:hallo@lupenapps.com?subject={a['name']}">E-Mail an uns</a><!--/email_off--><a href="{tiefe}{andere}/">Auch von uns: {andere_name}</a></p>
</section>
</div>

<footer><div class="wrap">
 <span>© 2027 {a['name']} · Lupen-Apps, gemacht in Österreich</span>
 <nav aria-label="Fußzeile"><a href="{tiefe}index.html">Alle Apps</a><a href="{app}datenschutz.html">Datenschutz</a><a href="{tiefe}impressum.html">Impressum</a><a href="{tiefe}barrierefreiheit.html">Barrierefreiheit</a></nav>
</div></footer>
</body>
</html>
"""


if __name__ == "__main__":
    for ordner, a in APPS.items():
        ziel = WURZEL / ordner / ("neu/index.html" if VORSCHAU else "index.html")
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(seite(ordner, a), encoding="utf-8")
        print("fertig:", ziel.relative_to(WURZEL))
