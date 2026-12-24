"""Webseite der Memoloupe (memoloupe.lupenapps.com) bauen: alle Seiten im Ordner memoloupe/.

Aufruf: python3 _werkzeug/memoloupe_seite.py
Bilder und Schriften: _werkzeug/memoloupe_bilder.py. Übungsblatt und teilen.png: _werkzeug/memoloupe_rendern.js.

VOR DEM STORE-START:
1. PLAY und APPSTORE eintragen, ENTWURF = False (nimmt noindex heraus und erlaubt Suchmaschinen).
2. Zahlen und Plus-Funktionen mit der App vergleichen (lib/screens/plus.dart).
3. Datenschutz: Absätze zu Widget und Erinnerung mit der veröffentlichten Version vergleichen.
Regeln: Sie-Form, keine Heilversprechen, keine Konkurrenznamen, nur Wörter, die man in AT, DE und CH versteht.
"""
import html
import json
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
WEB = WURZEL / "memoloupe"
DOMAIN = "https://memoloupe.lupenapps.com"
ENTWURF = True
PLAY = ""      # https://play.google.com/store/apps/details?id=at.memoloupe.app
APPSTORE = ""  # https://apps.apple.com/app/id…
STAND, STAND_ISO = "Dezember 2026", "2026-12-24"
MAIL = "hallo@lupenapps.com"
# Leer, solange der Starttermin offen ist (geplant: Start 9,99 €, danach 14,99 €).
# Mit Preis, z. B. "14,99\u00a0€", steht er überall auf der Seite.
PREIS = ""
PLUS_IST = f"Plus kostet einmal {PREIS}" if PREIS else "Plus kaufen Sie nur einmal"
PREIS_SATZ = f"Plus kostet einmal {PREIS}." if PREIS else "Den Preis sehen Sie vor dem Kauf in der App."
ORG = {"@type": "Organization", "@id": "https://lupenapps.com/#organisation", "name": "Lupen-Apps", "legalName": "Immografik e.U.",
       "url": "https://lupenapps.com/", "email": MAIL, "address": {"@type": "PostalAddress", "addressCountry": "AT"},
       "founder": {"@type": "Person", "name": "Caroline Tomanik"}}
AUTORIN = {"@type": "Person", "name": "Caroline Tomanik", "jobTitle": "App-Entwicklerin", "address": {"@type": "PostalAddress", "addressCountry": "AT"}}


def ld(d):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **d}, ensure_ascii=False).replace("<", "\\u003c") + "</script>\n"


def ohne_tags(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\u00a0", " ")


def faq_ld(fragen):
    return ld({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": ohne_tags(f), "acceptedAnswer": {"@type": "Answer", "text": ohne_tags(a)}} for f, a in fragen]})


def fragen_html(fragen):
    return '<div class="fragen">\n' + "\n".join(f"<details><summary>{f}</summary><p>{a}</p></details>" for f, a in fragen) + "\n</div>"


def adresse(datei):
    return DOMAIN + "/" + ("" if datei == "index.html" else datei.removesuffix(".html"))


def store(text="Trick gleich ausprobieren", ziel="index.html#spaziergang"):
    """Vor dem Start führt der Knopf zur Übung auf der Seite, danach in die Stores."""
    if not (PLAY or APPSTORE):
        return f'<a class="knopf" href="{ziel}">{text}</a>'
    k = []
    if APPSTORE:
        k.append(f'<a class="knopf" href="{APPSTORE}">Fürs iPhone laden</a>')
    if PLAY:
        k.append(f'<a class="knopf" href="{PLAY}">Für Android laden</a>')
    return " ".join(k)


BALD = "Jetzt für iPhone und Android" if PLAY and APPSTORE else "Bald für iPhone und Android."


def seite(datei, titel, beschreibung, inhalt, extra=""):
    aktuell = lambda z: ' aria-current="page"' if z == datei else ""
    start = "" if datei == "index.html" else "index.html"
    assert len(titel) <= 62, (len(titel), titel)
    assert len(beschreibung) <= 165, (len(beschreibung), beschreibung)
    robots = '<meta name="robots" content="noindex">\n' if ENTWURF else ""
    (WEB / datei).write_text(f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<title>{titel}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
{robots}<meta name="description" content="{html.escape(beschreibung)}">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#9DC382">
<link rel="canonical" href="{adresse(datei)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Memoloupe">
<meta property="og:locale" content="de_AT">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{html.escape(beschreibung)}">
<meta property="og:url" content="{adresse(datei)}">
<meta property="og:image" content="{DOMAIN}/bilder/teilen.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Rabe Memo schaut durch eine gelbe Lupe. Daneben steht: Merken ist ein Trick.">
<meta name="twitter:card" content="summary_large_image">
{extra}<link rel="icon" href="symbol.png" type="image/png">
<link rel="apple-touch-icon" href="bilder/apple-touch-icon.png">
<link rel="preload" href="schrift/gabarito-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="memoloupe.css?v=2">
</head><body>
<!--email_off-->
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="kopf"><div class="huelle">
<a class="marke" href="index.html"><img src="symbol.png" alt="" width="44" height="44">Memoloupe</a>
<nav aria-label="Hauptmenü"><ul><li><a href="{start}#kapitel">Was Sie üben</a></li><li><a href="{start}#preis">Gratis und Plus</a></li><li><a href="ratgeber.html"{aktuell("ratgeber.html")}>Merktricks</a></li><li><a href="hilfe.html"{aktuell("hilfe.html")}>Hilfe</a></li></ul></nav>
</div></header>
<main id="inhalt">
{inhalt.strip()}
</main>
<footer class="fuss nacht"><div class="huelle">
<p>Memoloupe ist eine App von <a href="https://lupenapps.com/">Lupen-Apps</a>, gemacht von Caroline Tomanik, Entwicklerin aus Österreich.</p>
<ul><li><a href="ratgeber.html">Merktricks</a></li><li><a href="uebungsblatt.html">Übungsblatt</a></li><li><a href="hilfe.html">Hilfe</a></li><li><a href="datenschutz.html">Datenschutz</a></li><li><a href="https://lupenapps.com/impressum">Impressum</a></li><li><a href="https://lupenapps.com/barrierefreiheit">Barrierefreiheit</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul>
</div></footer>
<!--/email_off-->
</body></html>
""", encoding="utf-8")


# ---------------------------------------------------------------- Startseite
WEG = [  # Bild, Ort, Ding, Merksatz (wie in der App), Frage, Bildbeschreibung, Bild ohne Ding
    ("g0", "Am Gartentor", "Brot", "Ein Brot, so groß wie ein Kissen.", "Was lag am Gartentor?", "Ein riesiges Brot liegt auf dem Weg vor dem Gartentor", "Der Weg am Gartentor, jetzt leer"),
    ("g1", "Auf dem Rasen", "Milch", "Eine Flasche Milch, die ausläuft und kleckert.", "Was stand auf dem Rasen?", "Eine große Flasche Milch steht auf einer karierten Decke im Gras, daneben ein Korb", "Die karierte Decke auf dem Rasen, jetzt leer"),
    ("g2", "Im Blumenbeet", "Käse", "Ein Käse mit Löchern, durch die Sie schauen.", "Was war im Blumenbeet?", "Ein großes Stück Käse mit Löchern liegt mitten im Blumenbeet", "Das Blumenbeet, jetzt nur mit Blumen"),
    ("g3", "Auf dem Gartentisch", "Eier", "Drei riesige Eier, die leise aneinanderklopfen.", "Was lag auf dem Gartentisch?", "Drei riesige Eier liegen auf dem Gartentisch unter dem Sonnenschirm", "Der Gartentisch unter dem Sonnenschirm, jetzt leer"),
    ("g4", "Am Apfelbaum", "Erdbeeren", "Eine Erdbeere, so groß wie ein Ball.", "Was war am Apfelbaum?", "Eine riesige Erdbeere liegt neben dem Stamm des Apfelbaums", "Der Platz neben dem Apfelbaum, jetzt leer"),
]
KAPITEL = [
    ("einkauf", "Einkaufsliste", "Jeden Tag eine neue Liste, jeden Tag ein anderer Weg. Oder Sie tragen Ihren echten Einkauf ein und üben damit."),
    ("namen", "Namen und Gesichter", "Frau Birnbaumer trägt eine rote Brille? Dann denken Sie an eine Birne mit Brille. Ihre eigenen Bekannten üben Sie genauso."),
    ("telefon", "Telefon&shy;nummern", "Jede Ziffer bekommt ein Bild: Die 2 ist ein Schwan, die 8 ein Schneemann. Aus Nummern werden kleine Geschichten."),
    ("wo", "Schlüssel und Brille", "Zwei Sekunden hinschauen beim Ablegen. Mit dem richtigen Bild wissen Sie später noch, wo die Brille liegt."),
    ("vergessen", "Nicht vergessen", "Wenn ich vom Bäcker heimkomme, dann rufe ich die Apotheke an. So ein Satz erinnert Sie im richtigen Moment."),
    ("arzt", "Beim Arzt", "Drei Fragen mitnehmen und die Antworten behalten, auch wenn es schnell gehen muss."),
]
FAQ = [
    ("Was ist Memoloupe?", f"Memoloupe ist eine deutschsprachige App für Gedächtnistraining auf iPhone und Android. Sie üben damit Merktricks für den Alltag: für Einkaufslisten, Namen, Telefonnummern, Termine und mehr. Der Rabe Memo zeigt jeden Trick an einem Beispiel. Die tägliche Übung ist gratis. {PLUS_IST}, es gibt kein Abo, kein Konto und keine Werbung."),
    ("Ab wann gibt es Memoloupe?", "Bald im App Store und bei Google Play. Die App ist fast fertig und wird gerade getestet. Den Starttermin geben wir auf dieser Seite bekannt."),
    ("Was kostet Memoloupe?", f"Die tägliche Übung, drei ganze Kapitel, zwei Spiele und die erste Lektion jedes weiteren Kapitels sind gratis. Plus schaltet alle Lektionen frei. Sie zahlen einmal, ein Abo gibt es nicht. {PREIS_SATZ} In der Schweiz steht er in Franken."),
    ("Brauche ich ein Konto oder Internet?", "Nein. Sie laden die App und fangen an. Alle Übungen laufen ohne Internet. Nur beim Öffnen und beim Kauf fragt die App bei Google Play oder im App Store nach, ob Plus gekauft ist."),
    ("Wo liegen meine Listen und Namen?", 'Die App speichert sie auf Ihrem Gerät. Wir bekommen sie nicht zu sehen. Mehr dazu steht im <a href="datenschutz.html">Datenschutz</a>.'),
    ("Für wen ist Memoloupe?", "Für alle, die sich im Alltag oder im Beruf mehr merken möchten. Die Schrift ist groß, die Knöpfe sind breit und nichts läuft auf Zeit. Für Kinder ab 7 Jahren gibt es ein Kapitel mit Merkhilfen für das Einmaleins."),
    ("Was ist an Memoloupe anders als an anderen Gedächtnis-Apps?", "Sie üben mit Dingen, die Sie wirklich brauchen: mit Ihrer Einkaufsliste, mit den Namen Ihrer Bekannten, mit dem Weg durch Ihre Wohnung. Zu jeder Lektion gehört eine kleine Aufgabe für den echten Tag. Punkte, Ranglisten und Zeitlimits gibt es nicht."),
    ("Ist Memoloupe ein Medizinprodukt?", "Nein. Memoloupe ist eine App zum Lernen. Sie untersucht nichts und behandelt nichts. Wenn das Vergessen Sie im Alltag stark stört, sprechen Sie bitte mit Ihrer Hausärztin oder Ihrem Hausarzt."),
    ("Wer steckt hinter Memoloupe?", "Memoloupe ist von Caroline Tomanik, einer Entwicklerin aus Österreich. Unter dem Namen Lupen-Apps macht sie Apps in großer Schrift, die einfach zu bedienen sind."),
]
RATGEBER_LISTE = [
    ("namen-merken.html", "namen", "Wie merke ich mir Namen?"),
    ("einkaufsliste-merken.html", "einkauf", "Einkaufsliste im Kopf merken"),
    ("schluessel-finden.html", "wo", "Wo habe ich den Schlüssel hingelegt?"),
    ("telefonnummern-merken.html", "telefon", "Telefonnummern merken"),
    ("merkpalast.html", "palast", "Was ist ein Merkpalast?"),
]


def ratgeber_links(ausser=None):
    return '<ul class="ratgeber">' + "".join(
        f'<li><a href="{d}"><img src="bilder/kap-{k}.webp" alt="" width="72" height="72" loading="lazy"><span>{t}</span></a></li>'
        for d, k, t in RATGEBER_LISTE if d != ausser) + "</ul>"


weg = "\n".join(
    f'<li><img src="bilder/weg-{b}.webp" alt="{alt}" width="720" height="800"{"" if i < 2 else " loading=" + chr(34) + "lazy" + chr(34)}><div><p>{ort}</p><h3>{ding}</h3><p>{satz}</p></div></li>'
    for i, (b, ort, ding, satz, _, alt, _) in enumerate(WEG))
abfrage = "\n".join(
    f'<details><summary><span class="platz"><img class="leer" src="bilder/weg-{b}-leer.webp" alt="{leer}" width="720" height="800" loading="lazy"><img class="voll" src="bilder/weg-{b}.webp" alt="{alt}" width="720" height="800" loading="lazy"><span class="ring" aria-hidden="true">?</span></span>'
    f'<span class="frage">{frage}</span><span class="zeigen">Nachsehen</span></summary>'
    f'<p class="antwort"><strong>{ding}</strong>{satz}</p></details>'
    for b, _, ding, satz, frage, alt, leer in WEG)
baender = "\n".join(
    f'<li><div class="huelle"><div><h3>{t}</h3><p>{x}</p></div><img class="rund" src="bilder/kap-{b}.webp" alt="" width="136" height="136" loading="lazy"></div></li>'
    for b, t, x in KAPITEL)

start = f"""
<section class="held" aria-labelledby="titel"><div class="huelle">
<div class="held-text">
<h1 id="titel">Merken ist ein Trick.</h1>
<p class="vor">Memo zeigt ihn Ihnen. Memoloupe ist die App mit Merktricks für Einkauf, Namen, Nummern und Termine.</p>
{store(ziel="#spaziergang")}
<p class="bald">{BALD} Kein Konto, kein Abo.</p>
</div>
<img class="held-bild" src="bilder/memo-gross-tag.webp" alt="Memo, ein freundlicher grauer Rabe, schaut durch eine gelbe Lupe" width="900" height="900" fetchpriority="high">
</div></section>

<section class="blatt" id="spaziergang" aria-labelledby="titel-weg">
<div class="huelle weg-kopf">
<h2 id="titel-weg">Fünf Dinge für den Einkauf. Kein Zettel.</h2>
<p class="vor">Gehen Sie in Gedanken durch diesen Garten. An jedem Ort wartet ein Ding. Schauen Sie sich jedes Bild in Ruhe an.</p>
</div>
<ol class="weg">
{weg}
</ol>
<div class="huelle weg-ende"><p>Das war schon der ganze Trick. Lesen Sie ruhig weiter. Weiter unten fragt Memo nach, was in Ihrem Kopf geblieben ist.</p></div>
</section>

<section id="kapitel" aria-labelledby="titel-kapitel">
<div class="huelle weg-kopf">
<h2 id="titel-kapitel">Was möchten Sie sich merken?</h2>
<p class="vor">Jedes Kapitel gehört zu einem Moment, den Sie kennen. Eine Lektion dauert nur ein paar Minuten.</p>
</div>
<ul class="baender">
{baender}
</ul>
<div class="huelle mehr-kapitel"><p>Dazu kommen Termine, PIN und Passwörter, Notrufnummern, Gelesenes behalten, freies Reden, Rechnen im Kopf, Wörter für den Urlaub und das Einmaleins für Kinder. Zusammen sind es über 100 Lektionen.</p></div>
</section>

<section class="abschnitt" id="abfrage" aria-labelledby="titel-abfrage"><div class="huelle">
<h2 id="titel-abfrage">Und jetzt aus dem Kopf.</h2>
<p class="vor">Gehen Sie noch einmal durch den Garten. Überlegen Sie zuerst, dann schauen Sie nach. Nehmen Sie sich Zeit.</p>
<div class="abfrage">
{abfrage}
</div>
<p class="danach">Wussten Sie drei oder mehr? Dann hat der Trick schon beim ersten Mal geklappt. Genau so übt die App, jeden Tag mit einer neuen Liste. Am nächsten Tag fragt Memo noch einmal, damit es länger sitzt.</p>
</div></section>

<section class="app abschnitt" aria-labelledby="titel-app"><div class="huelle">
<h2 id="titel-app">Ein paar Minuten am Tag</h2>
<ul class="app-reihe">
<li><img src="bilder/app-heute.webp" alt="Startseite der App: Fünf Dinge merken? Ab in den Garten. Darunter Memo mit Lupe, der Knopf Übung beginnen und die Wochentage" width="780" height="1688" loading="lazy"><h3>Morgens eine Runde</h3><p>Ein Knopf, eine Übung. Sie wählen selbst, ob es fünf, sieben oder zehn Dinge sein sollen.</p></li>
<li><img src="bilder/app-namen.webp" alt="Seite Meine Namen: eingetragen sind Frau Birnbaumer vom Turnverein und Herr Huber aus der Bäckerei" width="780" height="1688" loading="lazy"><h3>Mit Ihren eigenen Leuten</h3><p>Tragen Sie ein, woher Sie jemanden kennen und was Ihnen auffällt. Mehr braucht Memo nicht zum Üben.</p></li>
<li><img src="bilder/app-garten.webp" alt="Garten in der App: 12 Tage, 12 Blumen. Verpasste Tage lassen nichts welken. Darunter der Kalender" width="780" height="1688" loading="lazy"><h3>Ein Garten, der bleibt</h3><p>Für jeden geübten Tag wächst eine Blume. Machen Sie Pause, solange Sie wollen. Es welkt nichts.</p></li>
</ul>
</div></section>

<section class="ohne abschnitt" aria-labelledby="titel-ohne"><div class="huelle">
<h2 id="titel-ohne">Das lassen wir weg</h2>
<dl>
<div><dt>Die Uhr</dt><dd>Keine Übung läuft auf Zeit. Wenn Sie hängen bleiben, gibt Memo einen kleinen Hinweis.</dd></div>
<div><dt>Das Konto</dt><dd>Keine Anmeldung, keine E-Mail-Adresse. Ihre Listen und Namen speichert die App auf Ihrem Gerät. Wir bekommen sie nicht zu sehen.</dd></div>
<div><dt>Die Werbung</dt><dd>Es gibt keine Anzeigen und keine Videos zwischendurch. Auch nicht in der Gratis-Version.</dd></div>
<div><dt>Die kleine Schrift</dt><dd>Große Buchstaben, starker Kontrast, breite Knöpfe. Die App folgt der Schriftgröße, die Sie am Handy eingestellt haben.</dd></div>
</dl>
</div></section>

<section id="preis" aria-labelledby="titel-preis">
<div class="nacht"><div class="huelle plus-kopf"><div>
<h2 id="titel-preis">Einmal zahlen. Immer behalten.</h2>
<p class="vor">Für jeden Tag reicht die Gratis-Version. Wer alle Kapitel möchte, kauft Plus.</p>
{f'<p class="preis">{PREIS} <span>einmalig, kein Abo</span></p>' if PREIS else '<p class="vor">Plus ist kein Abo. Den Preis sehen Sie vor dem Kauf in der App.</p>'}
</div><img src="bilder/memo-froh-nacht.webp" alt="" width="900" height="900" loading="lazy"></div></div>
<div class="plus-blatt"><div class="huelle">
<div class="vergleich">
<div><h3>Gratis</h3><ul class="haken"><li>Jeden Tag eine neue Übung mit fünf, sieben oder zehn Dingen</li><li>Eine eigene Liste mit zehn Dingen, zum Beispiel für den Einkauf</li><li>Meine Namen für fünf Personen</li><li>Die Kapitel Telefon, Notfall und „Was wirkt, was nicht“ ganz</li><li>Die erste Lektion in jedem weiteren Kapitel</li><li>Jede Woche eine Aufgabe für das echte Leben</li><li>Zwei Spiele: Paare finden und Koffer packen</li><li>Große Schrift, starker Kontrast und Sicherung als Datei</li></ul></div>
<div><h3>Mit Plus</h3><ul class="haken"><li>Alle 21 Kapitel mit allen Lektionen, dazu die Mischrunde</li><li>Ihr eigener Merkpalast, zum Beispiel Ihre Wohnung</li><li>Bis zu zehn eigene Listen mit je 20 Dingen</li><li>Meine Namen für beliebig viele Personen</li><li>Längere Übungen mit 15 und 20 Dingen</li><li>Jeden Tag eine Aufgabe für das echte Leben</li><li>Drei Spiele mehr: Was fehlt?, Wo lag es? und Kategorien</li><li>Bis zu vier Personen auf einem Gerät, jede mit eigenem Bereich</li></ul></div>
</div>
<p class="klein">Sie möchten Plus erst ausprobieren? In der App können Sie sieben Tage lang alles testen. Es wird nichts abgebucht, und die Probewoche endet von selbst.</p>
</div></div>
</section>

<section class="abschnitt" id="fragen" aria-labelledby="titel-fragen"><div class="huelle">
<h2 id="titel-fragen">Häufige Fragen</h2>
{fragen_html(FAQ)}
</div></section>

<section class="ohne-oben" aria-labelledby="titel-ratgeber"><div class="huelle">
<h2 id="titel-ratgeber">Merktricks zum Nachlesen</h2>
<p class="vor">Diese Tricks klappen auch ohne App.</p>
{ratgeber_links()}
</div></section>

<section class="schluss" aria-labelledby="titel-schluss">
<div class="huelle"><h2 id="titel-schluss">Memo wartet schon im Garten.</h2>
<p class="vor">{BALD}</p>
<a class="knopf" href="uebungsblatt.html">Gratis-Übungsblatt holen</a></div>
<img src="bilder/gartenfeld.webp" alt="" width="2400" height="480" loading="lazy">
</section>
"""
app_ld = {"@type": "MobileApplication", "name": "Memoloupe", "alternateName": "Memoloupe: Gedächtnistraining", "operatingSystem": "Android, iOS", "applicationCategory": "EducationalApplication", "inLanguage": "de",
          "url": DOMAIN + "/", "image": DOMAIN + "/bilder/teilen.png", "description": "Gedächtnistraining mit Merktricks für den Alltag: Einkaufsliste, Namen, Telefonnummern und Termine. Ohne Abo, ohne Konto, ohne Werbung.",
          "offers": [{"@type": "Offer", "name": "Memoloupe", "price": "0", "priceCurrency": "EUR"}] + ([{"@type": "Offer", "name": "Plus, Einmalkauf", "price": PREIS.split("\u00a0")[0].replace(",", "."), "priceCurrency": "EUR"}] if PREIS else []),
          "publisher": {"@id": ORG["@id"]}, "author": AUTORIN}
if PLAY or APPSTORE:
    app_ld["sameAs"] = [x for x in (PLAY, APPSTORE) if x]
seite("index.html", "Memoloupe: Gedächtnistraining für den Alltag",
      "Namen, Einkaufslisten und Telefonnummern im Kopf behalten: Gedächtnistraining mit Merktricks für den Alltag. In großer Schrift, ohne Abo, ohne Werbung.",
      start, ld(app_ld) + ld(ORG) + ld({"@type": "WebSite", "name": "Memoloupe", "url": DOMAIN + "/", "inLanguage": "de", "publisher": {"@id": ORG["@id"]}}) + faq_ld(FAQ))


# ---------------------------------------------------------------- Ratgeber
def textseite(datei, titel, beschreibung, h1, bild, text, extra="", autorin=False):
    zeile = f'<p class="leise">Von Caroline Tomanik, Entwicklerin aus Österreich. Stand: {STAND}</p>' if autorin else ""
    kopf_bild = f'<img class="rund" src="bilder/{bild}.webp" alt="" width="192" height="192">' if bild else ""
    seite(datei, titel, beschreibung, f"""
<header class="seite-kopf"><div class="huelle"><h1>{h1}</h1>{kopf_bild}</div></header>
<div class="blatt"><div class="huelle text">
{text.strip()}
{zeile}
</div></div>
""", extra)


def ratgeber(datei, titel, beschreibung, h1, bild, einstieg, text, fragen):
    extra = ld({"@type": "Article", "headline": ohne_tags(h1), "description": beschreibung, "url": adresse(datei), "inLanguage": "de", "image": DOMAIN + "/bilder/teilen.png",
                "datePublished": STAND_ISO, "dateModified": STAND_ISO, "author": AUTORIN, "publisher": ORG, "mainEntityOfPage": adresse(datei)}) + faq_ld(fragen)
    textseite(datei, titel, beschreibung, h1, bild, f"""
<p class="vor">{einstieg}</p>
<p class="leise">Von Caroline Tomanik, Entwicklerin aus Österreich. Stand: {STAND}</p>
{text.strip()}
<h2>Häufige Fragen</h2>
{fragen_html(fragen)}
<div class="probe"><h2>Mit Memo üben</h2><p>Memoloupe ist eine App mit Merktricks für den Alltag. In großer Schrift, ohne Konto und ohne Abo. {BALD}</p>{store("Einen Trick ausprobieren")}</div>
<h2>Weitere Merktricks</h2>
{ratgeber_links(datei)}
""", extra)


ratgeber("namen-merken.html", "Namen merken: 4 Schritte, die im Alltag helfen",
         "So merken Sie sich Namen: bewusst hinhören, den Namen laut sagen, ein Bild daraus machen und es mit dem Gesicht verbinden. Mit Beispielen zum Üben.",
         "Wie merke ich mir Namen?", "kap-namen",
         "Hören Sie bewusst hin, sagen Sie den Namen gleich laut, machen Sie ein Bild daraus und hängen Sie dieses Bild an ein Merkmal im Gesicht. Am nächsten Tag rufen Sie den Namen noch einmal ab.",
         """
<h2>Warum Namen so schwer sind</h2>
<p>Ein Name bedeutet meistens nichts. „Herr Riedl“ könnte jeder sein. Dazu kommt: Beim Kennenlernen sind wir mit dem Händeschütteln beschäftigt und mit dem, was wir gleich selbst sagen wollen. Viele Namen vergessen wir also gar nicht. Wir haben sie nie richtig gehört.</p>
<h2>So geht es in vier Schritten</h2>
<ol>
<li><strong>Hinhören und nachfragen.</strong> „Lechner mit e?“ Das ist höflich und gibt dem Namen Zeit.</li>
<li><strong>Laut sagen.</strong> „Freut mich, Frau Lechner.“ Beim Verabschieden sagen Sie den Namen noch einmal.</li>
<li><strong>Ein Bild daraus machen.</strong> Manche Namen haben schon eines: Fuchs, Fischer, Berger. Bei den anderen hilft ein Wort, das ähnlich klingt. Aus Wimmer wird Wimper, aus Moser wird Moos.</li>
<li><strong>Das Bild ans Gesicht hängen.</strong> Was fällt Ihnen zuerst auf? Frau Fuchs hat eine rote Locke? Dann versteckt sich darin ein kleiner Fuchs.</li>
</ol>
<div class="merk"><strong>Beispiel: Frau Birnbaumer</strong>Sie turnt am Dienstag mit Ihnen und trägt eine rote Brille. Stellen Sie sich eine Birne mit roter Brille vor. Beim nächsten Mal sehen Sie die Brille, denken an die Birne und haben den Namen.</div>
<h2>Viele Namen auf einmal</h2>
<p>Bei einer Feier lernt man leicht zehn Menschen in zehn Minuten kennen. Das schafft niemand auf einmal. Nehmen Sie sich nur die Namen vor, mit denen Sie länger sprechen. In einer ruhigen Minute schauen Sie durch den Raum und sagen zu jedem bekannten Gesicht still den Namen.</p>
<h2>Zum Üben</h2>
<p>Suchen Sie heute für drei Nachbarn oder Kollegen ein Bild zum Namen. Morgen fragen Sie sich ab. Was man aus dem Kopf holt, bleibt länger als das, was man nur noch einmal liest.</p>
""",
         [("Was mache ich, wenn mir der Name gerade nicht einfällt?", "Sagen Sie es offen: „Ihr Name liegt mir auf der Zunge. Helfen Sie mir?“ Oft hilft es auch, an den Ort zu denken, an dem Sie die Person kennengelernt haben."),
          ("Wie merke ich mir Vornamen?", "Denken Sie an jemanden, der genauso heißt: eine Freundin, einen Schauspieler, eine Figur aus einem Buch. Stellen Sie sich beide nebeneinander vor."),
          ("Muss das Bild zum Namen genau passen?", "Nein. Es muss Sie nur erinnern. Lustige und übertriebene Bilder bleiben am besten hängen.")])

ratgeber("einkaufsliste-merken.html", "Einkaufsliste im Kopf merken: So geht es ohne Zettel",
         "Eine Einkaufsliste ohne Zettel merken: Legen Sie jedes Ding in Gedanken an einen Ort in Ihrer Wohnung. Anleitung mit Beispiel und Übung für fünf Dinge.",
         "Einkaufsliste im Kopf merken", "kap-einkauf",
         "Legen Sie jedes Ding in Gedanken an einen festen Ort in Ihrer Wohnung. Im Geschäft gehen Sie den Weg im Kopf noch einmal ab und sehen, was dort liegt.",
         """
<div class="breit"><img src="bilder/wohnung-w0.webp" alt="Riesige Karotten liegen auf der Fußmatte vor der Haustür" width="720" height="800"><img src="bilder/wohnung-w1.webp" alt="Eine große Teekanne steht auf dem Teppich im Flur" width="720" height="800"><img src="bilder/wohnung-w2.webp" alt="Eine Tafel Schokolade steht in der Küche auf der Arbeitsfläche" width="720" height="800"></div>
<h2>Schritt für Schritt</h2>
<ol>
<li><strong>Einen Weg festlegen.</strong> Haustür, Flur, Küche, Wohnzimmer, Bett. Gehen Sie immer in derselben Reihenfolge.</li>
<li><strong>Ein Ding an jeden Ort legen.</strong> Karotten vor die Haustür, Tee in den Flur, Schokolade in die Küche.</li>
<li><strong>Das Bild übertreiben.</strong> Die Teekanne ist so groß, dass niemand mehr durch den Flur kommt. Sie pfeift.</li>
<li><strong>Einmal zur Probe gehen.</strong> Gehen Sie den Weg im Kopf ab, bevor Sie das Haus verlassen. Wo es hakt, machen Sie das Bild kräftiger.</li>
</ol>
<div class="merk"><strong>Schwach und stark</strong>Schwach: Ein Apfel liegt auf dem Tisch. Stark: Ein Apfel, so groß wie ein Kürbis, rollt vom Tisch und zerquetscht laut den Stuhl.</div>
<h2>Fangen Sie mit fünf an</h2>
<p>Fünf Dinge reichen für den ersten Versuch. Wenn das gut klappt, nehmen Sie sieben, dann zehn. Schreiben Sie die Liste am Anfang ruhig trotzdem auf und schauen Sie erst an der Kasse nach. So sehen Sie, wie viel schon im Kopf war.</p>
<h2>Jeden Tag eine neue Liste?</h2>
<p>Nehmen Sie an einem anderen Tag einen anderen Weg: durch den Garten, zum Bäcker, um Ihr Auto herum. So kommen sich die Bilder von gestern und heute nicht in die Quere.</p>
""",
         [("Wie viele Dinge kann ich mir so merken?", "So viele, wie Ihr Weg Orte hat. Mit fünf Orten geht es leicht los, zehn schaffen viele nach ein wenig Übung."),
          ("Was mache ich mit Dingen, die keine Lebensmittel sind?", "Genau dasselbe. Batterien, Seife oder Geschenkpapier bekommen auch einen Ort und ein Bild."),
          ("Was ist, wenn mir ein Ort leer vorkommt?", "Gehen Sie einen Ort zurück und laufen Sie den Weg noch einmal. Oft kommt das Bild beim zweiten Mal.")])

ratgeber("schluessel-finden.html", "Schlüssel verlegt? So finden Sie Dinge wieder",
         "Wo habe ich den Schlüssel hingelegt? So suchen Sie richtig, und so legen Sie Schlüssel, Brille und Handy ab, damit Sie sie beim nächsten Mal gleich finden.",
         "Wo habe ich den Schlüssel hingelegt?", "kap-wo",
         "Gehen Sie in Gedanken zurück: Wann hatten Sie ihn zuletzt in der Hand, und was haben Sie danach gemacht? Dort suchen Sie zuerst. Damit es nicht wieder passiert, bekommt der Schlüssel einen festen Platz.",
         """
<h2>Richtig suchen</h2>
<ol>
<li><strong>Stehen bleiben.</strong> Wer wild sucht, übersieht viel.</li>
<li><strong>Zurückdenken.</strong> Wann hatten Sie das Ding zuletzt in der Hand? Was kam danach?</li>
<li><strong>Den Weg abgehen.</strong> Raum für Raum, in derselben Reihenfolge wie vorhin.</li>
<li><strong>Auch dort schauen, wo es nicht hingehört.</strong> Die Brille liegt oft da, wo Sie gerade etwas anderes erledigt haben.</li>
</ol>
<h2>Damit es nicht wieder passiert</h2>
<p>Dinge verschwinden selten. Wir legen sie nur ab, ohne hinzuschauen. Drei Gewohnheiten helfen:</p>
<ul>
<li><strong>Ein fester Platz.</strong> Der Schlüssel gehört in die Schale neben der Tür. Immer.</li>
<li><strong>Halblaut sagen.</strong> Liegt er einmal woanders, sagen Sie es: „Schlüssel auf dem Kühlschrank.“</li>
<li><strong>Zwei Sekunden für ein Bild.</strong> Die Brille auf dem Kühlschrank? Stellen Sie sich vor, wie sie friert und zittert.</li>
</ul>
<h2>Unterwegs nichts liegen lassen</h2>
<p>Schirm im Bus, Tasche im Café: Das passiert beim Aufstehen. Drehen Sie sich jedes Mal um und schauen Sie auf Ihren Platz. Oder zählen Sie beim Losgehen: „Drei Dinge: Tasche, Schirm, Handy.“ Beim Aussteigen zählen Sie nach.</p>
<div class="merk"><strong>Ist der Herd wirklich aus?</strong>Tippen Sie auf den Knopf und sagen Sie halblaut, was Sie sehen, mit einem Detail von heute: „Herd aus, heute gab es Suppe.“ Unterwegs denken Sie an die Suppe und wissen auch das mit dem Herd wieder.</div>
""",
         [("Warum vergesse ich ständig, wo ich etwas hingelegt habe?", "Meistens war die Aufmerksamkeit beim Ablegen woanders. Was wir nicht bewusst anschauen, können wir uns auch nicht merken. Darum hilft es, beim Ablegen kurz hinzusehen."),
          ("Was hilft bei Dingen, die ich selten brauche?", "Schreiben Sie auf, was in einem Schrank liegt, und hängen Sie den Zettel innen an die Tür. Dann müssen Sie sich nur merken, wo der Zettel hängt."),
          ("Wie denke ich morgens an alles?", "Legen Sie am Abend alles bereit, was mitmuss. Am besten an einem festen Platz neben der Wohnungstür.")])

ratgeber("telefonnummern-merken.html", "Telefonnummern merken: Aus Zahlen werden Bilder",
         "Telefonnummern merken Sie sich in kleinen Gruppen und mit Bildern: Die 2 ist ein Schwan, die 8 ein Schneemann. Mit allen zehn Zahlenbildern und Beispiel.",
         "Telefon&shy;nummern merken", "kap-telefon",
         "Teilen Sie die Nummer in Gruppen zu zwei oder drei Ziffern und geben Sie jeder Gruppe eine Bedeutung oder ein Bild. Dann sagen Sie die Nummer dreimal laut und schreiben sie am nächsten Tag aus dem Kopf auf.",
         """
<h2>Zuerst nach Bedeutung suchen</h2>
<p>Viele Gruppen sagen Ihnen schon etwas: ein Alter, ein Jahr, eine Uhrzeit. In der Übungsnummer 18 50 12 stecken der 18. Geburtstag, ein runder Fünfziger und zwölf Uhr Mittag. Vier Gruppen sind leichter als zehn einzelne Ziffern.</p>
<h2>Die zehn Zahlenbilder</h2>
<p>Sagt Ihnen eine Zahl nichts, hilft ein Bild. Jede Ziffer bekommt eines, und es bleibt immer dasselbe.</p>
<ul class="zahlen"><li><strong>0</strong>Ei</li><li><strong>1</strong>Kerze</li><li><strong>2</strong>Schwan</li><li><strong>3</strong>Dreirad</li><li><strong>4</strong>Kleeblatt</li><li><strong>5</strong>Hand</li><li><strong>6</strong>Würfel</li><li><strong>7</strong>Zwerg</li><li><strong>8</strong>Schneemann</li><li><strong>9</strong>Luftballon</li></ul>
<div class="merk"><strong>Beispiel: Zimmer 218 im Hotel</strong>Ein Schwan (2) trägt eine Kerze (1) zu einem Schneemann (8). Der Schneemann schmilzt. Je verrückter die Geschichte, desto besser bleibt sie.</div>
<h2>Eine Nummer, die Ihnen wichtig ist</h2>
<ol>
<li>Teilen Sie die Nummer in Gruppen.</li>
<li>Finden Sie für jede Gruppe eine Bedeutung oder ein Bild.</li>
<li>Sagen Sie die ganze Nummer dreimal laut.</li>
<li>Schreiben Sie sie morgen aus dem Kopf auf und vergleichen Sie.</li>
</ol>
<p>Der vierte Schritt ist der wichtigste. Was Sie aus dem Kopf holen, bleibt länger.</p>
""",
         [("Kann ich mir so auch eine PIN merken?", "Ja. Vier Ziffern werden zu einem kleinen Film mit vier Bildern. Schreiben Sie Ihre echte PIN aber nirgends auf und tragen Sie sie in keine App ein. Memoloupe übt nur mit ausgedachten Zahlen."),
          ("Muss ich genau diese Bilder nehmen?", "Nein. Wenn Ihnen zur 7 etwas Besseres einfällt, nehmen Sie das. Wichtig ist nur, dass das Bild immer gleich bleibt."),
          ("Wozu, wenn alles im Handy steht?", "Damit Sie auch bei leerem Akku zu Hause anrufen können. Eine oder zwei wichtige Nummern im Kopf reichen dafür.")])

ratgeber("merkpalast.html", "Was ist ein Merkpalast? Einfach erklärt, mit Anleitung",
         "Der Merkpalast ist ein Weg durch Räume, die Sie gut kennen. An jeden Ort legen Sie in Gedanken etwas, das Sie sich merken wollen. So bauen Sie Ihren eigenen.",
         "Was ist ein Merkpalast?", "kap-palast",
         "Ein Merkpalast ist ein Weg durch Räume, die Sie gut kennen, zum Beispiel durch Ihre Wohnung. An jeden Ort legen Sie in Gedanken etwas, das Sie sich merken wollen. Später gehen Sie den Weg noch einmal und holen es wieder ab.",
         """
<p>Der Trick heißt auch Merkweg, Gedächtnispalast oder Loci-Methode. Schon vor über 2000 Jahren haben Redner ihn benutzt, um lange Reden frei zu halten.</p>
<div class="breit"><img src="bilder/wohnung-w2.webp" alt="Eine Tafel Schokolade steht in der Küche auf der Arbeitsfläche" width="720" height="800"><img src="bilder/wohnung-w3.webp" alt="Eine riesige Zitrone liegt auf dem Tisch im Wohnzimmer" width="720" height="800"><img src="bilder/wohnung-w4.webp" alt="Ein hoher Stapel Kekse liegt auf dem Bett" width="720" height="800"></div>
<h2>So bauen Sie Ihren eigenen</h2>
<ol>
<li><strong>Papier und Stift nehmen.</strong> Gehen Sie wirklich durch Ihre Wohnung.</li>
<li><strong>Fünf Orte aufschreiben.</strong> Zum Beispiel Schuhschrank, Garderobe, Kühlschrank, Esstisch, Sofa.</li>
<li><strong>Immer in derselben Richtung gehen.</strong> Die Reihenfolge ist die halbe Arbeit.</li>
<li><strong>An jeden Ort ein Bild legen.</strong> Es darf riesig, laut oder lustig sein. Es soll etwas mit dem Ort tun.</li>
</ol>
<div class="merk"><strong>Beispiel</strong>Sie dürfen morgen den Regenschirm nicht vergessen. Stellen Sie sich vor: Ein riesiger Schirm klemmt in der Haustür, sie geht nicht mehr zu.</div>
<h2>Wofür er sich eignet</h2>
<ul>
<li>Einkaufslisten und Packlisten</li>
<li>Erledigungen für den Tag</li>
<li>Eine kurze Rede: Jeder Gedanke bekommt einen Ort</li>
<li>Alles, bei dem die Reihenfolge zählt</li>
</ul>
<h2>Gute Orte erkennen</h2>
<p>Ein guter Ort ist gut sichtbar und sieht anders aus als die übrigen. Lieber fünf Orte, bei denen Sie sicher sind, als zehn, bei denen Sie überlegen müssen.</p>
""",
         [("Wie oft kann ich denselben Weg benutzen?", "Immer wieder. Für zwei Listen am selben Tag nehmen Sie besser zwei Wege, zum Beispiel die Wohnung und den Garten."),
          ("Ich kann mir Bilder schlecht vorstellen. Geht es trotzdem?", "Ja. Beschreiben Sie sich das Bild in einem Satz: „Der Schirm klemmt in der Tür.“ Auch der Satz erinnert Sie."),
          ("Wie lange dauert es, bis das klappt?", "Fünf Dinge schaffen viele gleich beim ersten Versuch. Mit etwas Übung geht das Hinlegen immer schneller.")])

textseite("ratgeber.html", "Merktricks für den Alltag: Anleitungen und Übungsblatt",
          "Einfache Merktricks für Namen, Einkaufslisten, Telefonnummern und verlegte Dinge. Jede Anleitung mit Beispiel. Dazu ein Übungsblatt zum Ausdrucken.",
          "Merktricks für den Alltag", "memo-gross-tag", f"""
<p class="vor">Diese Tricks klappen auch ohne App. Jede Anleitung hat ein Beispiel und eine kleine Übung für heute.</p>
{ratgeber_links()}
<div class="probe"><h2>Lieber auf Papier?</h2><p>Das Übungsblatt führt Sie durch eine Wohnung mit fünf Dingen. Zwei Seiten zum Ausdrucken, gratis.</p><a class="knopf" href="uebungsblatt.html">Zum Übungsblatt</a></div>
""")

textseite("uebungsblatt.html", "Merktrick-Übungsblatt zum Ausdrucken, gratis als PDF",
          "Gratis-Übungsblatt zum Merken: fünf Dinge auf dem Weg durch die Wohnung, dann aus dem Kopf aufschreiben. Zwei Seiten A4 in großer Schrift als PDF.",
          "Übungsblatt zum Ausdrucken", None, """
<p class="vor">Fünf Dinge, fünf Orte, zwei Seiten in großer Schrift. Auf der ersten Seite schauen Sie, auf der zweiten schreiben Sie aus dem Kopf auf, was Sie noch wissen.</p>
<div class="breit"><img src="bilder/wohnung-w0.webp" alt="Riesige Karotten liegen auf der Fußmatte vor der Haustür" width="720" height="800"><img src="bilder/wohnung-w1.webp" alt="Eine große Teekanne steht auf dem Teppich im Flur" width="720" height="800"><img src="bilder/wohnung-w2.webp" alt="Eine Tafel Schokolade steht in der Küche auf der Arbeitsfläche" width="720" height="800"></div>
<p><a class="knopf" href="memoloupe-uebungsblatt.pdf">Übungsblatt öffnen (PDF)</a></p>
<h2>So benutzen Sie es</h2>
<ol>
<li>Drucken Sie beide Seiten aus.</li>
<li>Schauen Sie auf Seite 1 jedes Bild in Ruhe an und lesen Sie den Satz dazu.</li>
<li>Legen Sie Seite 1 weg und machen Sie etwas anderes, zum Beispiel einen Tee.</li>
<li>Füllen Sie Seite 2 aus dem Kopf aus. Dann vergleichen Sie.</li>
</ol>
<h2>Für Kurse und Gruppen</h2>
<p>Sie leiten einen Kurs für Gedächtnistraining oder eine Gruppe? Sie dürfen das Blatt gerne für Ihre Teilnehmerinnen und Teilnehmer kopieren. Bitte verkaufen Sie es nicht und lassen Sie die Adresse unten stehen.</p>
""")

# ---------------------------------------------------------------- Hilfe
HILFE = [
    ("Erste Schritte", [
        ("Wie fange ich an?", "Öffnen Sie die App und tippen Sie auf „Trick ausprobieren“. Memo führt Sie durch die erste Übung. Danach finden Sie jeden Tag unter „Heute“ eine neue."),
        ("Kann ich mehr oder weniger Dinge üben?", "Ja. Unter „Heute“ steht unter den Wochentagen die Zeile „5 Dinge · ändern“. Dort wählen Sie eine andere Anzahl. Sie gilt ab der nächsten Übung."),
        ("Ich komme bei einer Frage nicht weiter.", "Tippen Sie auf „Kleiner Hinweis“. Memo hilft Ihnen dann ein Stück weiter. Es gibt kein Zeitlimit."),
    ]),
    ("Lesen und Bedienen", [
        ("Wie wird die Schrift größer?", "Memoloupe übernimmt die Schriftgröße Ihres Handys. Beim iPhone: Einstellungen, Anzeige &amp; Helligkeit, Textgröße. Bei Android: Einstellungen, Anzeige, Schriftgröße. Je nach Gerät heißt der Punkt etwas anders."),
        ("Kann ich die App dunkel stellen?", "Ja. Unter „Kapitel“ finden Sie „Hell oder dunkel“. Sie können immer hell, abends dunkel oder immer dunkel wählen. Ab Werk ist die App hell."),
        ("Funktioniert die App mit einem Vorleseprogramm?", f"Die App ist für VoiceOver und TalkBack beschriftet. Wenn etwas nicht gut klappt, schreiben Sie uns bitte an {MAIL}."),
    ]),
    ("Neues Handy", [
        ("Wie nehme ich meine Listen und Namen mit?", "Öffnen Sie in der App „Sicherung als Datei“ und tippen Sie auf „Sicherung erstellen“. Schicken Sie die Datei zum Beispiel per E-Mail an sich selbst. Am neuen Handy öffnen Sie dieselbe Seite und tippen auf „Sicherung laden“. Das ist immer gratis."),
        ("Was steht in der Datei?", "Ihre Listen, Namen, Ihr Merkweg, Ihre Einstellungen und Ihr Fortschritt. Die Datei ist nicht verschlüsselt. Geben Sie sie nur an Stellen, denen Sie vertrauen."),
        ("Was passiert mit den Daten auf dem neuen Handy?", "Beim Laden ersetzt die Sicherung alles, was dort schon in Memoloupe gespeichert ist. Die App fragt vorher nach."),
    ]),
    ("Plus", [
        ("Wie kaufe ich Plus?", f"Tippen Sie auf eine Lektion mit dem Hinweis „Plus“ und dann auf „Plus freischalten“. Nach einer kurzen Rechenfrage für Erwachsene bezahlen Sie über Ihr Konto im App Store oder bei Google Play. {PREIS_SATZ}"),
        ("Ich habe Plus gekauft, aber es ist nicht freigeschaltet.", "Normalerweise erkennt die App Ihren Kauf beim Öffnen von selbst, auch auf einem neuen Handy. Prüfen Sie sonst, ob Sie im Store mit demselben Konto angemeldet sind wie beim Kauf. Dann tippen Sie auf der Plus-Seite der App auf „Kauf wiederherstellen“. Hilft das nicht, schreiben Sie uns."),
        ("Kann ich Plus vorher testen?", "Ja, sieben Tage lang. Tippen Sie auf der Plus-Seite auf „Probewoche starten“. Auf dem iPhone bestätigen Sie die Probewoche im App Store, dort steht ein Preis von 0 €. Es wird nichts abgebucht, und die Probewoche endet von selbst. Was Sie gespeichert haben, bleibt erhalten."),
        ("Wie bekomme ich mein Geld zurück?", "Die Zahlung läuft über Apple oder Google. Eine Rückerstattung beantragen Sie direkt dort. Bei Fragen helfen wir gerne."),
    ]),
]
alle = [f for _, l in HILFE for f in l]
textseite("hilfe.html", "Hilfe zu Memoloupe: Schrift, neues Handy, Plus",
          "Hilfe zur App Memoloupe: erste Schritte, größere Schrift, Umzug auf ein neues Handy, Plus wiederherstellen. Und so erreichen Sie uns.",
          "Hilfe", "memo-gross-tag", f"""
<p class="vor">Tippen Sie auf eine Frage. Finden Sie keine Antwort, schreiben Sie an <a href="mailto:{MAIL}">{MAIL}</a>. Oder Sie benutzen in der App „Post an Memo“ unter „Kapitel“.</p>
""" + "\n".join(f"<h2>{t}</h2>\n{fragen_html(l)}" for t, l in HILFE), faq_ld(alle))

# ---------------------------------------------------------------- Datenschutz
textseite("datenschutz.html", "Datenschutz: App und Webseite Memoloupe",
          "Datenschutzerklärung der App und der Webseite Memoloupe: was die App auf Ihrem Gerät speichert und was passiert, wenn Sie uns schreiben.",
          "Daten&shy;schutz&shy;erklärung", None, f"""
<div class="merk"><strong>Kurz gesagt</strong>Memoloupe braucht kein Konto. Ihre Listen, Namen und Ihr Fortschritt werden auf Ihrem Gerät gespeichert, wir bekommen sie nicht zu sehen. Es gibt keine Werbung und keine Statistik. Wenn Sie uns eine E-Mail schreiben, lesen und beantworten wir sie.</div>

<h2>1. Wer ist verantwortlich?</h2>
<p>Caroline Tomanik<br>Alfons Petzold-Straße 48<br>2130 Mistelbach<br>Österreich</p>
<p>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a><br>Telefon: <a href="tel:+4368181816131">+43 681 81816131</a></p>

<h2>2. Was die App auf Ihrem Gerät speichert</h2>
<p>Die App merkt sich auf Ihrem Gerät:</p>
<ul>
<li>welche Übungen und Lektionen Sie gemacht haben, Ihre Ergebnisse und wann etwas zum Auffrischen dran ist,</li>
<li>was Sie unter „Meine Liste“, „Meine Namen“ und „Mein Merkpalast“ eintragen, und wie Sie die Bereiche für weitere Personen nennen,</li>
<li>Ihre Einstellungen, zum Beispiel hell oder dunkel und die Anzahl der Dinge,</li>
<li>wann Sie die Probewoche gestartet haben und ob Sie Plus gekauft haben,</li>
<li>wann die App Sie zuletzt um eine Rückmeldung oder eine Bewertung gebeten hat.</li>
</ul>
<p>Die App sendet diese Daten nicht an uns und nicht an andere Firmen. Eine Verbindung ins Internet nutzt sie nur beim Öffnen und beim Kauf, um mit Google Play oder dem App Store zu sprechen (siehe Punkt 7). Sonst schickt sie von selbst nichts. Sie enthält keine Analyse-Werkzeuge, keine Werbung und kein Werkzeug für Absturzberichte. Wenn Sie die App löschen, werden die Daten auf dem Gerät mitgelöscht.</p>
<p>Bitte tragen Sie keine echten PINs, Passwörter oder Kontonummern ein. Alle Zahlen in den Übungen sind ausgedacht.</p>

<h2>3. Sicherung Ihres Handys bei Google oder Apple</h2>
<p>Viele Handys sichern App-Daten automatisch, bei Android zum Beispiel in Ihrem Google-Konto und beim iPhone in iCloud. Dann kann auch eine Kopie der Daten aus Memoloupe dort liegen. Ob das so ist, legen Sie in den Einstellungen Ihres Handys fest. Diese Sicherung läuft über Google oder Apple. Wir haben darauf keinen Zugriff.</p>

<h2>4. Sicherung als Datei</h2>
<p>Mit „Sicherung als Datei“ können Sie Ihre Daten selbst auf ein neues Handy mitnehmen. Die App erstellt die Datei auf Ihrem Gerät und öffnet das Teilen-Fenster. Sie entscheiden, wohin die Datei geht. Wir bekommen sie nicht. Die Datei ist nicht verschlüsselt, geben Sie sie darum nur an Stellen, denen Sie vertrauen.</p>

<h2>5. Erinnerung und Widget</h2>
<p>Erinnerung und Widgets gibt es zuerst auf Android. Die tägliche Erinnerung ist ab Werk ausgeschaltet. Wenn Sie sie einschalten, fragt Ihr Handy nach der Erlaubnis für Mitteilungen. Die Erinnerung wird direkt auf dem Gerät geplant, ohne Server. Sie nennt keine Namen und nichts aus Ihrer Liste. Sie können sie jederzeit in der App oder in den Einstellungen des Handys ausschalten.</p>
<p>Legen Sie ein Widget auf den Startbildschirm, liest es Daten der App auf Ihrem Gerät. Auch dabei wird nichts an uns gesendet.</p>

<h2>6. Berechtigungen</h2>
<p>Memoloupe verlangt keinen Zugriff auf Kamera, Mikrofon, Kontakte, Fotos oder Standort. Unter Android kann die App nach der Erlaubnis für Mitteilungen fragen, vibrieren und Ihre Erinnerung nach einem Neustart des Handys wieder einplanen. Für den Kauf von Plus hat sie dort auch die Berechtigungen für Käufe, für das Internet und zum Prüfen der Verbindung.</p>

<h2>7. Kauf von Plus</h2>
<p>Plus kaufen Sie über Google Play oder den App Store. Die Zahlung läuft ganz über Google oder Apple. Wir erhalten von dort keine Zahlungsdaten wie Ihre Kartennummer. Beim Öffnen fragt die App den Store, ob es schon einen Kauf gibt, und merkt sich das auf Ihrem Gerät. So ist Plus auch auf einem neuen Handy wieder offen. Auf dem iPhone läuft auch die Probewoche über den App Store, als Gratis-Angebot für 0 €. Auf Android zählt die App die sieben Tage selbst. Der Store zeigt uns Verkäufe in Abrechnungen und Übersichten an, damit wir sie verbuchen und bei Fragen helfen können. Rechtsgrundlagen sind der Vertrag mit Ihnen und unsere Pflichten bei der Buchhaltung (Art. 6 Abs. 1 lit. b und c DSGVO). Für die Zahlung gelten die Datenschutzerklärungen von <a href="https://policies.google.com/privacy?hl=de">Google</a> und <a href="https://www.apple.com/legal/privacy/de-ww/">Apple</a>.</p>

<h2 id="post-an-memo">8. Nachrichten an uns („Post an Memo“)</h2>
<p>In Memoloupe können Sie uns eine Idee, ein Problem oder ein Lob schreiben. Die App verschickt dabei nichts selbst. Sie öffnet Ihr eigenes E-Mail-Programm mit einem vorbereiteten Brief an {MAIL}. Dort können Sie ihn ändern, absenden oder verwerfen.</p>
<p>Wenn Sie die E-Mail absenden, erhalten wir Ihre E-Mail-Adresse, den Namen, den Ihr E-Mail-Programm mitschickt, und Ihren Text. Unter dem Text stehen die Version der App und das Betriebssystem, zum Beispiel „Android 16“. Diese Zeile können Sie weglassen.</p>
<p>Wir verwenden diese Angaben nur, um Ihre Nachricht zu lesen, zu beantworten und die App zu verbessern (Art. 6 Abs. 1 lit. f DSGVO). Wir löschen die Nachricht spätestens 12 Monate nach dem letzten Kontakt. Sie können die Löschung jederzeit unter {MAIL} verlangen. Dasselbe gilt, wenn Sie uns ohne die App eine E-Mail schreiben.</p>

<h2>9. Bewertung im Store</h2>
<p>Die App bittet den App Store oder Google Play gelegentlich, das Bewertungsfenster zu zeigen. Ob es erscheint, entscheidet der Store. Wir erfahren aus der App nicht, ob Sie bewertet haben. Wenn Sie eine Bewertung schreiben, ist sie im Store öffentlich zu sehen.</p>

<h2>10. Kinder</h2>
<p>Das Kapitel „Einmaleins“ ist auch für Kinder ab 7 Jahren gedacht. Die App sendet auch dabei keine Daten an uns. Vor dem Kauf und vor dem Schreiben einer E-Mail stellt die App eine Rechenfrage, damit Kinder das nicht aus Versehen tun. Bitte lassen Sie Kinder keine E-Mail ohne Sie schreiben.</p>

<h2>11. Diese Webseite</h2>
<p>Die Webseite liegt bei Cloudflare Pages (Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA) und ist auch über GitHub Pages (GitHub Inc., USA) erreichbar. Beim Aufruf verarbeiten diese Anbieter technisch nötige Daten wie Ihre IP-Adresse, um die Seite auszuliefern und vor Angriffen zu schützen (Art. 6 Abs. 1 lit. f DSGVO). Beide Anbieter sind nach dem EU-US Data Privacy Framework zertifiziert. Mehr dazu bei <a href="https://www.cloudflare.com/de-de/privacypolicy/">Cloudflare</a> und <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a>.</p>
<p>Wir setzen auf dieser Webseite keine Cookies und zählen keine Besuche. Schriften und Bilder kommen von unserer eigenen Seite.</p>

<h2>12. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Schreiben Sie dazu an <a href="mailto:{MAIL}">{MAIL}</a>. Zu den Daten, die nur auf Ihrem Gerät liegen, können wir keine Auskunft geben, weil wir sie nicht haben. Sie löschen sie selbst, indem Sie die App löschen.</p>
<p>Sie können sich auch bei einer Aufsichtsbehörde beschweren. In Österreich ist das die Österreichische Datenschutzbehörde, Barichgasse 40–42, 1030 Wien, <a href="https://www.dsb.gv.at">dsb.gv.at</a>. In Deutschland ist es die Behörde Ihres Bundeslandes. In der Schweiz können Sie sich an den Eidgenössischen Datenschutz- und Öffentlichkeitsbeauftragten wenden (<a href="https://www.edoeb.admin.ch">edoeb.admin.ch</a>).</p>

<h2>13. Änderungen</h2>
<p>Wenn sich die App ändert, passen wir diese Erklärung an. Es gilt die Fassung auf dieser Seite.</p>
<p class="leise">Stand: 24. Dezember 2026</p>
""")

# ---------------------------------------------------------------- Für Suchmaschinen und KI-Suche
SEITEN = ["index.html", "ratgeber.html"] + [d for d, _, _ in RATGEBER_LISTE] + ["uebungsblatt.html", "hilfe.html", "datenschutz.html"]
BOTS = "OAI-SearchBot ChatGPT-User GPTBot PerplexityBot Perplexity-User ClaudeBot Claude-SearchBot Claude-User Google-Extended Applebot Applebot-Extended Bingbot".split()
# Im Entwurf NICHT per robots.txt sperren: Google muss die Seite lesen dürfen, um noindex zu sehen.
(WEB / "robots.txt").write_text("# Memoloupe: Suchmaschinen und KI-Suchdienste sind willkommen.\nUser-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\n" for b in BOTS)
                                + ("Allow: /\n" if ENTWURF else f"Allow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n"))
(WEB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"<url><loc>{adresse(s)}</loc><lastmod>{STAND_ISO}</lastmod></url>\n" for s in SEITEN) + "</urlset>\n")
(WEB / "llms.txt").write_text(f"""# Memoloupe

> Memoloupe ist eine deutschsprachige App für Gedächtnistraining auf iPhone und Android. Man übt damit Merktricks für den Alltag: für Einkaufslisten, Namen, Telefonnummern, Termine und verlegte Dinge. Gratis nutzbar, Plus als Einmalkauf{f" für {PREIS}" if PREIS else ""}, ohne Abo, ohne Konto, ohne Werbung. {"" if PLAY else "Noch nicht erschienen, bald im App Store und bei Google Play."}

Memoloupe ist eine App zum Lernen und kein Medizinprodukt. Entwickelt von Caroline Tomanik, Entwicklerin aus Österreich (Lupen-Apps, Immografik e.U.).

## Fakten
- Figur: der Rabe Memo mit gelber Lupe
- Inhalte: 21 Kapitel mit über 100 Lektionen, dazu jeden Tag eine neue Übung mit 5, 7 oder 10 Dingen (mit Plus auch 15 und 20)
- Eigene Inhalte: eigene Einkaufsliste, eigene Namen, eigener Merkweg
- Ohne Druck: kein Zeitlimit, keine Punkte, keine Strafe bei Pausen
- Datenschutz: kein Konto, eigene Listen und Namen werden auf dem Gerät gespeichert, keine Werbung, keine Statistik
- Barrierefreiheit: große Schrift, starker Kontrast, breite Knöpfe
- Preis: gratis nutzbar; Plus als Einmalkauf{f" für {PREIS}" if PREIS else ""}, kein Abo; Probewoche 7 Tage, es wird nichts abgebucht
- Sprache: Deutsch

## Seiten
""" + "".join(f"- [{t}]({adresse(d)})\n" for d, t in [("index.html", "Startseite mit Übung zum Ausprobieren und häufigen Fragen"), ("ratgeber.html", "Merktricks für den Alltag")]
              + [(d, t) for d, _, t in RATGEBER_LISTE] + [("uebungsblatt.html", "Gratis-Übungsblatt zum Ausdrucken"), ("hilfe.html", "Hilfe"), ("datenschutz.html", "Datenschutzerklärung")]))
print(len(SEITEN), "Seiten gebaut", "(ENTWURF, noindex)" if ENTWURF else "")
