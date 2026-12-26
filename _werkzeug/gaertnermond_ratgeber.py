#!/usr/bin/env python3
"""Gärtnermond-Ratgeberseiten (lupenapps.com/gaertnermond/<thema>/) für Google und KI-Suche.

Jede Seite beantwortet eine echte Suchfrage im ersten Satz, zeigt ein Bild aus der App,
hat Fragen und Antworten (schema.org FAQPage) und einen Hinweis zum Store-Start.
Aufruf im Hauptordner:  python3 _werkzeug/gaertnermond_ratgeber.py
Schreibt gaertnermond/<thema>/index.html. Danach python3 _werkzeug/bauen.py für die Sitemap.

Am Store-Start: PLAY und APPSTORE eintragen, dann erscheinen Store-Knöpfe statt des Hinweises.
Neue Seite: in SEITEN eintragen, auf gaertnermond/index.html (Abschnitt „Gartenwissen“)
und in gaertnermond/llms.txt verlinken.
Der Mondkalender ist überliefertes Gärtnerwissen, keine Wissenschaft: so formulieren.
"""
import datetime
import html
import json
import pathlib

from gaertnermond_monate import MONATE_2027

WURZEL = pathlib.Path(__file__).resolve().parent.parent / "gaertnermond"
BASIS = "https://lupenapps.com/gaertnermond/"
PLAY = ""      # z. B. https://play.google.com/store/apps/details?id=...
APPSTORE = ""  # https://apps.apple.com/app/id6842170813 (erst ab Store-Start)

ERSCHIENEN = "2026-12-15"
STAND = datetime.date.today()
MONATE = ["Jänner", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
AUTORIN = {"@type": "Person", "name": "Caroline Tomanik", "jobTitle": "App-Entwicklerin",
           "url": "https://lupenapps.com/", "address": {"@type": "PostalAddress", "addressCountry": "AT"}}
VERLAG = {"@type": "Organization", "@id": "https://lupenapps.com/#organisation", "name": "Lupen-Apps",
          "legalName": "Immografik e.U.", "url": "https://lupenapps.com/"}
APP = {"@type": "MobileApplication", "name": "Gärtnermond – Mondkalender", "url": BASIS,
       "operatingSystem": "Android, iOS", "applicationCategory": "LifestyleApplication",
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}


def store_teil(schluss=False):
    if PLAY and APPSTORE:
        return (f'<div class="btns"><a class="btn" href="{APPSTORE}">Im App Store laden</a>'
                f'<a class="btn hell" href="{PLAY}">Bei Google Play laden</a></div>')
    if schluss:
        return ('<p>Gärtnermond erscheint im Jänner 2027 kostenlos bei Google Play und im App Store, '
                'für Deutschland, Österreich und die Schweiz.</p><p><a class="btn" href="../">Mehr über Gärtnermond</a></p>')
    return ('<p class="bald">Gärtnermond erscheint im Jänner 2027, kostenlos für Android und iPhone. '
            '<a href="../">Mehr über die App</a></p>')


# Monatsseiten „Mondkalender <Monat> 2027“: Tage aus der App (lib/garten/mond.dart, mondTag), nicht von Hand
# rechnen. Neue Monate: _werkzeug/gaertnermond_mondtage.dart laufen lassen (Aufruf steht dort) und hier eintragen.
# Immer in der Zeitzone Europe/Vienna rechnen, nie in UTC: sonst rutschen Mondphasen kurz nach Mitternacht
# auf den Vortag (Vollmond 21. Februar 2027 um 0:24 Uhr) und einzelne Tagestypen stimmen nicht mit der App überein.
TYPEN = {"W": ("wurzel", "Wurzel"), "B": ("blatt", "Blatt"), "L": ("bluete", "Blüte"), "F": ("frucht", "Frucht")}
MONDDATEN = {
    # Monat: (Tagestypen ab dem 1., Neumond-Tag oder -Tage, Vollmond-Tag)
    (2027, 1): ("BBBFFWWWLLBBBFFWWLLBBFFWWWLLBBF", 7, 22),
    (2027, 2): ("FFWWLLLBBFFWWWLLBBFFWWLLBBFF", 6, 21),
    (2027, 3): ("FWWWLLBBFFFWWLLBBFFWWLLLBBFFWWW", 8, 22),
    (2027, 4): ("LLBBBFFWWLLBBFFFWWLLBBFFFWWLLL", 7, 21),
    (2027, 5): ("BBFFWWWLLBBFFWWLLBBBFFWWWLLBBBF", 6, 20),
    (2027, 6): ("FWWLLBBFFWWLLLBBFFWWWLLBBBFFWW", 4, 19),
    (2027, 7): ("LLBBFFWWWLLBBFFFWWLLLBBFFFWWLLB", 4, 18),
    (2027, 8): ("BFFWWLLBBFFFWWLLLBBFFFWWLLBBFFW", (2, 31), 17),
    (2027, 9): ("WLLBBBFFWWWLLBBBFFWWLLLBBFFWWL", 30, 16),
    (2027, 10): ("LBBFFWWWLLBBBFFWWWLLBBFFWWLLBBF", 29, 15),
    (2027, 11): ("FFWWLLLBBFFFWWLLBBFFWWLLLBBFFW", 28, 14),
    (2027, 12): ("WWLLBBBFFWWLLBBFFWWWLLBBFFWWWLL", 27, 13),
}
WOCHENTAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def neumonde(jahr, monat):
    neu = MONDDATEN[(jahr, monat)][1]
    return neu if isinstance(neu, tuple) else (neu,)


def mond_tage(jahr, monat):
    """({zunehmende Tage}, {abnehmende Tage}), ohne die Tage von Neumond und Vollmond selbst."""
    typen, _, voll = MONDDATEN[(jahr, monat)]
    wechsel = {t: "zu" for t in neumonde(jahr, monat)} | {voll: "ab"}
    stand = "ab" if wechsel[min(wechsel)] == "zu" else "zu"
    tage = {"zu": [], "ab": []}
    for t in range(1, len(typen) + 1):
        if t in wechsel:
            stand = wechsel[t]
        else:
            tage[stand].append(t)
    return tage["zu"], tage["ab"]


def tage_von(jahr, monat, kuerzel):
    typen = MONDDATEN[(jahr, monat)][0]
    return [i + 1 for i, k in enumerate(typen) if k == kuerzel]


def tage_text(tage, monat_name=None):
    """[1,2,3,11,12,13,20] -> '1.–3., 11.–13. und 20.' (Reihen ab drei Tagen zusammengefasst)."""
    teile, i = [], 0
    while i < len(tage):
        j = i
        while j + 1 < len(tage) and tage[j + 1] == tage[j] + 1:
            j += 1
        if j - i >= 2:
            teile.append(f"{tage[i]}.–{tage[j]}.")
        else:
            teile.extend(f"{t}." for t in tage[i:j + 1])
        i = j + 1
    txt = teile[0] if len(teile) == 1 else ", ".join(teile[:-1]) + " und " + teile[-1]
    return f"{txt} {monat_name}" if monat_name else txt


def wochentag(jahr, monat, tag):
    return WOCHENTAGE[datetime.date(jahr, monat, tag).weekday()]


def kalender(jahr, monat):
    typen, neu, voll = MONDDATEN[(jahr, monat)]
    name = MONATE[monat - 1]
    zellen = ["<td></td>"] * datetime.date(jahr, monat, 1).weekday()
    for i, k in enumerate(typen):
        tag = i + 1
        klasse, wort = TYPEN[k]
        mond = ""
        if tag in neumonde(jahr, monat):
            mond = '<span class="mond neu" aria-hidden="true"></span><span class="nur-vorlesen">, Neumond</span>'
        elif tag == voll:
            mond = '<span class="mond voll" aria-hidden="true"></span><span class="nur-vorlesen">, Vollmond</span>'
        zellen.append(f'<td class="t-{klasse}"><b>{tag}</b><span class="typ">{wort}</span>{mond}</td>')
    while len(zellen) % 7:
        zellen.append("<td></td>")
    zeilen = "".join("<tr>" + "".join(zellen[i:i + 7]) + "</tr>" for i in range(0, len(zellen), 7))
    kopf = "".join(f'<th scope="col"><abbr title="{w}">{w[:2]}</abbr></th>' for w in WOCHENTAGE)
    legende = (('<ul class="legende"><li><span class="mond neu"></span>Neumond</li><li><span class="mond voll"></span>Vollmond</li></ul>'))
    return (f'<table class="monat"><caption>Mondkalender {name} {jahr}: Tagestyp für jeden Tag</caption>'
            f'<thead><tr>{kopf}</tr></thead><tbody>{zeilen}</tbody></table>\n{legende}\n')


SEITEN = [
    {
        "pfad": "mondkalender-wurzeltag-blatttag",
        "kurz": "Wurzel-, Blatt-, Blüten- und Fruchttage",
        "titel": "Wurzeltag, Blatttag, Fruchttag einfach erklärt | Gärtnermond",
        "beschreibung": "Was bedeuten Wurzeltag, Blatttag, Blütentag und Fruchttag im Mondkalender? Welches Gemüse passt zu welchem Tag, und wie oft kommen sie? Einfach erklärt.",
        "h1": "Wurzeltag, Blatttag, Blütentag, Fruchttag: was bedeutet das?",
        "einstieg": "Im Mondkalender für den Garten hat jeder Tag einen Typ: Wurzeltag, Blatttag, Blütentag oder Fruchttag. Er hängt davon ab, in welchem Tierkreiszeichen der Mond gerade steht. Nach altem Gärtnerwissen sät und pflanzt man an diesen Tagen das, was man später ernten will: Karotten an Wurzeltagen, Salat an Blatttagen, Blumen an Blütentagen, Tomaten an Fruchttagen.",
        "bild": ("02_kalender.webp", "Mondkalender in der App Gärtnermond mit Wochenübersicht: je höher der Balken, desto heller der Mond, darunter der Tagestyp"),
        "abschnitte": [
            ("Welcher Tag passt zu welchen Pflanzen?", [
                '<ul><li><strong>Wurzeltag</strong> (Mond in Stier, Jungfrau, Steinbock): Karotten, Radieschen, Zwiebeln, Kartoffeln, Rote Rüben.</li>'
                '<li><strong>Blatttag</strong> (Mond in Krebs, Skorpion, Fische): Salat, Spinat, Kräuter, Kohl, Mangold. Auch gut zum Gießen.</li>'
                '<li><strong>Blütentag</strong> (Mond in Zwillinge, Waage, Wassermann): Blumen und Blumenzwiebeln, Brokkoli, Blumenkohl.</li>'
                '<li><strong>Fruchttag</strong> (Mond in Widder, Löwe, Schütze): Tomaten, Bohnen, Erbsen, Zucchini, Gurken, Beeren und Obstbäume.</li></ul>',
            ]),
            ("Wie oft kommt jeder Tag?", [
                "Der Mond wandert in etwa 27 Tagen einmal durch alle zwölf Tierkreiszeichen und bleibt jeweils zwei bis drei Tage in einem Zeichen. Darum kommt jeder Tagestyp ungefähr alle neun Tage wieder, meist zwei oder drei Tage am Stück.",
                "Wer einen passenden Tag verpasst, muss also nicht lange warten. Und wenn das Wetter nicht mitspielt, geht das Wetter vor.",
            ]),
            ("Zunehmender und abnehmender Mond", [
                "Neben dem Tagestyp achten viele auf die Mondphase. Nach der Überlieferung wächst bei <strong>zunehmendem Mond</strong> alles Oberirdische besonders gut. Der <strong>abnehmende Mond</strong> gilt als gute Zeit für Wurzelgemüse, Rückschnitt und Unkrautjäten. Der <strong>Vollmond</strong> gilt als guter Erntetag für Kräuter, der <strong>Neumond</strong> als Ruhetag zum Planen.",
            ]),
            ("Warum zeigen Mondkalender manchmal verschiedene Tage?", [
                "Nicht alle Kalender rechnen gleich. Manche richten sich nach den Sternbildern am Himmel, andere nach den zwölf gleich großen Tierkreiszeichen. Deshalb kann ein Tag im einen Kalender noch ein Blatttag sein und im anderen schon ein Blütentag. Gärtnermond rechnet mit den Tierkreiszeichen, wie viele verbreitete Mondkalender im deutschsprachigen Raum.",
                "Wichtig ist: Der Mondkalender ist überliefertes Gärtnerwissen und keine wissenschaftliche Regel. Viele arbeiten gern danach, weil er Ordnung ins Gartenjahr bringt.",
            ]),
            ("So zeigt es Gärtnermond", [
                "Gärtnermond zeigt jeden Morgen auf der Startseite, welcher Tag heute ist und wofür er sich eignet. Im Mondkalender sehen Sie die ganze Woche auf einen Blick. Wenn Sie Ihre Pflanzen in „Mein Garten“ eintragen, schlägt die App passende Aufgaben für genau diese Pflanzen vor.",
            ]),
        ],
        "fragen": [
            ("Was ist ein Wurzeltag?", "An einem Wurzeltag steht der Mond in Stier, Jungfrau oder Steinbock. Nach dem Mondkalender ist er gut zum Säen und Pflanzen von Wurzelgemüse wie Karotten, Radieschen, Zwiebeln und Kartoffeln."),
            ("Welche Tage sind gut für Tomaten?", "Tomaten gehören zu den Fruchtpflanzen. Nach dem Mondkalender sät und pflanzt man sie an Fruchttagen, wenn der Mond in Widder, Löwe oder Schütze steht. Ins Freie dürfen Tomaten aber erst nach den Eisheiligen Mitte Mai."),
            ("Muss ich mich genau an den Mondkalender halten?", "Nein. Der Mondkalender ist eine Überlieferung und keine feste Regel. Wetter, Boden und Jahreszeit sind wichtiger. Wer einen passenden Tag verpasst, findet meist in einer Woche den nächsten."),
        ],
    },
    {
        "pfad": "eisheilige",
        "kurz": "Eisheilige 2027: wann auspflanzen?",
        "titel": "Eisheilige 2027: Wann darf ich auspflanzen? | Gärtnermond",
        "beschreibung": "Die Eisheiligen sind 2027 vom 11. bis 15. Mai. Was danach ins Freie darf, was früher raus kann und wie Sie Pflanzen vor Spätfrost schützen.",
        "h1": "Eisheilige 2027: Wann darf ich auspflanzen?",
        "einstieg": "Die Eisheiligen sind 2027 von Dienstag, 11. Mai, bis Samstag, 15. Mai. Nach alter Gärtnerregel kommen frostempfindliche Pflanzen wie Tomaten, Zucchini, Gurken, Basilikum und Balkonblumen erst danach ins Freie, also ab Sonntag, 16. Mai 2027. Bis dahin kann es in klaren Nächten noch Frost geben.",
        "bild": ("05_frost.webp", "Frostwarnung in der App Gärtnermond: Heute Nacht Frost bis minus 3 Grad, Jungpflanzen mit Vlies abdecken"),
        "abschnitte": [
            ("Die Eisheiligen 2027 im Überblick", [
                '<ul><li><strong>Dienstag, 11. Mai:</strong> Mamertus</li>'
                '<li><strong>Mittwoch, 12. Mai:</strong> Pankratius</li>'
                '<li><strong>Donnerstag, 13. Mai:</strong> Servatius</li>'
                '<li><strong>Freitag, 14. Mai:</strong> Bonifatius</li>'
                '<li><strong>Samstag, 15. Mai:</strong> Sophie, die „Kalte Sophie“</li></ul>',
                "In Norddeutschland zählt man meist Mamertus bis Servatius, in Süddeutschland, Österreich und der Schweiz Pankratius bis zur Kalten Sophie.",
            ]),
            ("Was erst nach den Eisheiligen raus darf", [
                "<ul><li>Tomaten (Paradeiser), Paprika und Chili</li><li>Gurken, Zucchini und Kürbis</li><li>Bohnen (Fisolen), die man jetzt auch direkt säen kann</li><li>Basilikum</li><li>Geranien, Fuchsien und andere Balkonblumen</li><li>Kübelpflanzen aus dem Winterquartier</li></ul>",
            ]),
            ("Was schon früher ins Beet kann", [
                "Salat, Radieschen, Spinat, Erbsen, Zwiebeln und Kohlrabi vertragen etwas Kälte und können schon im April ins Freie. In kalten Nächten hilft ein Vlies.",
            ]),
            ("Stimmt die Regel noch?", [
                "Die Eisheiligen gehen auf eine Wetterbeobachtung zurück: Mitte Mai strömt oft noch einmal kalte Luft aus dem Norden ein. Weil der Kalender 1582 umgestellt wurde, lagen die alten Termine nach heutigem Kalender eigentlich um den 20. Mai. Verlassen Sie sich deshalb nicht nur auf das Datum, sondern schauen Sie auf die Wettervorhersage für Ihren Ort.",
            ]),
            ("So schützen Sie Pflanzen vor Spätfrost", [
                "<ul><li><strong>Abhärten:</strong> Jungpflanzen ein bis zwei Wochen vorher tagsüber nach draußen stellen und abends wieder hereinholen.</li><li><strong>Abdecken:</strong> In Frostnächten Gartenvlies über Beet und Töpfe legen.</li><li><strong>Töpfe an die Hauswand:</strong> Dort ist es nachts ein paar Grad wärmer.</li><li><strong>Abends gießen vermeiden</strong>, wenn Frost angesagt ist.</li></ul>",
                "Gärtnermond warnt Sie, wenn in der Nacht an Ihrem Ort Frost droht. Dafür geben Sie nur Ihre Postleitzahl ein. Die Wetterdaten kommen vom norwegischen Wetterdienst MET Norway.",
            ]),
        ],
        "fragen": [
            ("Wann sind die Eisheiligen 2027?", "Die Eisheiligen sind 2027 vom 11. bis 15. Mai: Mamertus am Dienstag, Pankratius am Mittwoch, Servatius am Donnerstag, Bonifatius am Freitag und die Kalte Sophie am Samstag."),
            ("Wann darf ich Tomaten 2027 auspflanzen?", "Nach der alten Regel ab dem 16. Mai 2027, nach der Kalten Sophie. Schauen Sie trotzdem auf die Vorhersage: Wenn noch Nachtfrost angesagt ist, warten Sie ein paar Tage oder decken Sie die Pflanzen ab."),
            ("Was bedeutet Kalte Sophie?", "Die Kalte Sophie ist der 15. Mai, der letzte Tag der Eisheiligen. Die Bauernregel sagt: „Die kalte Sophie macht alles hie.“ Danach gilt die Gefahr von Nachtfrost als vorbei."),
        ],
    },
    {
        "pfad": "gemuese-balkon",
        "kurz": "Gemüse für den Balkon",
        "titel": "Gemüse für den Balkon: 10 einfache Sorten | Gärtnermond",
        "beschreibung": "Welches Gemüse wächst gut auf dem Balkon? 10 einfache Sorten für Topf und Kasten, mit Tipps zu Topfgröße, Erde, Sonne und Gießen. Auch für Anfänger.",
        "h1": "Gemüse für den Balkon: 10 einfache Sorten für Anfänger",
        "einstieg": "Auf dem Balkon wachsen vor allem Pflücksalat, Radieschen, Kräuter, Balkontomaten, Chili, Erdbeeren, Mangold und Buschbohnen gut. Sie brauchen wenig Platz, kommen mit Töpfen und Kästen zurecht und bringen schnell etwas zum Ernten. Wichtig sind ein Topf mit Abzugsloch, gute Erde und regelmäßiges Gießen.",
        "bild": ("03_garten.webp", "Liste Mein Garten in der App Gärtnermond mit Basilikum, Erdbeere, Karotte, Pflücksalat, Tomate und Zucchini"),
        "abschnitte": [
            ("10 Gemüse und Kräuter, die auf dem Balkon gut gelingen", [
                "<ol><li><strong>Pflücksalat:</strong> wächst schnell, Sie ernten immer nur die äußeren Blätter. Verträgt auch Halbschatten.</li>"
                "<li><strong>Radieschen:</strong> nach vier bis sechs Wochen erntereif, ideal für den Balkonkasten.</li>"
                "<li><strong>Schnittlauch und Petersilie:</strong> genügsam, kommen jedes Jahr wieder oder lassen sich leicht nachsäen.</li>"
                "<li><strong>Basilikum:</strong> mag es warm und sonnig, erst nach den Eisheiligen nach draußen.</li>"
                "<li><strong>Balkon- und Cocktailtomaten:</strong> kleine Sorten passen in einen Topf ab etwa 10 Litern. Brauchen viel Sonne und Wasser.</li>"
                "<li><strong>Chili und Paprika:</strong> wärmeliebend, ideal für Südbalkone.</li>"
                "<li><strong>Erdbeeren:</strong> im Kasten oder in der Hängeampel, hängende Sorten sparen Platz.</li>"
                "<li><strong>Mangold:</strong> robust und bunt, liefert vom Frühsommer bis in den Herbst.</li>"
                "<li><strong>Buschbohnen:</strong> brauchen keine Rankhilfe und tragen reichlich.</li>"
                "<li><strong>Kapuzinerkresse:</strong> Blüten und Blätter sind essbar und würzig, und sie zieht Insekten an.</li></ol>",
            ]),
            ("Welcher Balkon für welches Gemüse?", [
                "<ul><li><strong>Südbalkon, viel Sonne:</strong> Tomaten, Chili, Paprika, Basilikum, Erdbeeren.</li><li><strong>Ost- oder Westbalkon:</strong> fast alles, besonders Salat, Mangold, Bohnen, Radieschen.</li><li><strong>Nordbalkon, eher schattig:</strong> Pflücksalat, Petersilie, Schnittlauch, Minze, Spinat.</li></ul>",
            ]),
            ("Tipps für Topf, Erde und Gießen", [
                "<ul><li>Jeder Topf braucht ein <strong>Abzugsloch</strong>, sonst faulen die Wurzeln.</li><li>Nehmen Sie <strong>Gemüse- oder Kübelpflanzenerde</strong>, keine Gartenerde.</li><li>Größere Töpfe trocknen langsamer aus. Für Tomaten und Zucchini lieber zu groß als zu klein.</li><li>An heißen Tagen <strong>morgens oder abends gießen</strong>, nicht in der Mittagssonne. Töpfe in der Sonne brauchen im Sommer oft täglich Wasser.</li><li>Ab dem Frühsommer alle ein bis zwei Wochen etwas <strong>Flüssigdünger</strong> für Gemüse.</li></ul>",
            ]),
            ("So hilft Gärtnermond auf dem Balkon", [
                "In Gärtnermond wählen Sie Balkon, Terrasse oder Garten und tragen Ihre Pflanzen in eine einfache Liste ein. Die App sagt Ihnen, wann Sie säen, auspflanzen, düngen oder ernten können. An heißen Tagen erinnert sie ans Gießen der Töpfe, und vor Frostnächten warnt sie rechtzeitig.",
            ]),
        ],
        "fragen": [
            ("Welches Gemüse ist für Anfänger auf dem Balkon am einfachsten?", "Pflücksalat, Radieschen, Schnittlauch und Buschbohnen gelingen fast immer. Sie wachsen schnell und brauchen wenig Pflege."),
            ("Wie groß muss ein Topf für Tomaten sein?", "Für kleine Balkontomaten reichen etwa 10 Liter, für normale Tomatenpflanzen besser 20 Liter und mehr. In größeren Töpfen trocknet die Erde weniger schnell aus."),
            ("Wann kann ich auf dem Balkon mit dem Gemüse anfangen?", "Salat, Radieschen und Spinat können ab März oder April in den Kasten. Wärmeliebende Pflanzen wie Tomaten, Chili und Basilikum kommen erst nach den Eisheiligen Mitte Mai nach draußen."),
        ],
    },
    {
        "pfad": "bauernregeln",
        "kurz": "Bauernregeln und Lostage im Gartenjahr",
        "titel": "Bauernregeln für den Garten: Lostage im Jahr | Gärtnermond",
        "beschreibung": "Die wichtigsten Bauernregeln und Lostage fürs Gartenjahr, von Lichtmess über die Eisheiligen und Siebenschläfer bis Martini, mit Spruch und kurzer Erklärung.",
        "h1": "Bauernregeln und Lostage: was sie für Ihren Garten bedeuten",
        "einstieg": "Lostage sind feste Tage im Jahr, an denen man früher das Wetter beobachtet und Gartenarbeiten geplant hat. Die bekanntesten für den Garten sind Mariä Lichtmess, die Eisheiligen, die Schafskälte, Johanni, der Siebenschläfer, Michaeli und Martini. Zu jedem gibt es eine Bauernregel, die sich leicht merken lässt.",
        "bild": ("06_bauernregel.webp", "Lostag Pankratius in der App Gärtnermond mit Bauernregel und Erklärung"),
        "abschnitte": [
            ("Die wichtigsten Lostage im Gartenjahr", [
                "<ul>"
                "<li><strong>2. Februar, Mariä Lichtmess:</strong> „Ist’s an Lichtmess hell und rein, wird ein langer Winter sein.“ Die Tage werden spürbar länger. Zeit, Saatgut zu sichten und Paprika und Chili vorzuziehen.</li>"
                "<li><strong>11. bis 15. Mai, Eisheilige:</strong> „Pankraz, Servaz, Bonifaz machen erst dem Sommer Platz.“ Bis dahin kann es nachts noch frieren. Frostempfindliche Pflanzen bleiben geschützt.</li>"
                "<li><strong>15. Mai, Kalte Sophie:</strong> „Die kalte Sophie macht alles hie.“ Danach dürfen Tomaten, Zucchini, Basilikum und Balkonblumen nach draußen.</li>"
                "<li><strong>Mitte Juni, Schafskälte:</strong> Oft ein kühler Rückfall. Junge Pflanzen vor kaltem Wind schützen, Kübel nicht zu nass halten.</li>"
                "<li><strong>24. Juni, Johanni:</strong> „Vor Johanni bitt’ um Regen, nachher kommt er ungelegen.“ Ende der Spargel- und Rhabarberernte. Hecken können jetzt geschnitten werden.</li>"
                "<li><strong>27. Juni, Siebenschläfer:</strong> „Das Wetter am Siebenschläfertag sieben Wochen bleiben mag.“ Das Wetter um diese Zeit gibt oft die Richtung für den Hochsommer vor.</li>"
                "<li><strong>29. September, Michaeli:</strong> „Wenn Michael viel Eicheln bringt, dann viel Schnee im Winter klingt.“ Zeit für Blumenzwiebeln: Tulpen, Narzissen und Krokusse setzen.</li>"
                "<li><strong>11. November, Martini:</strong> „Wenn um Martini Nebel sind, wird der Winter meist gelind.“ Empfindliche Kübelpflanzen sollten jetzt im Winterquartier sein.</li>"
                "</ul>",
            ]),
            ("Stimmen Bauernregeln?", [
                "Manche Regeln haben einen wahren Kern. Die Eisheiligen und die Schafskälte beschreiben Kälterückfälle, die in Mitteleuropa im Mai und Juni tatsächlich oft vorkommen. Beim Siebenschläfer sagen Wetterkundige: Die Wetterlage, die sich Ende Juni und Anfang Juli einstellt, hält sich häufig einige Wochen.",
                "Andere Regeln sind eher Spruch als Vorhersage. Als Merkhilfe fürs Gartenjahr sind sie trotzdem praktisch: Sie erinnern daran, wann es Zeit für welche Arbeit ist.",
            ]),
            ("Bauernregeln in Gärtnermond", [
                "Gärtnermond zeigt an jedem Lostag den passenden Spruch mit einer kurzen Erklärung, was er für Garten, Terrasse und Balkon bedeutet. So verpassen Sie weder die Eisheiligen noch die Zeit für die Blumenzwiebeln.",
            ]),
        ],
        "fragen": [
            ("Was ist ein Lostag?", "Ein Lostag ist ein fester Tag im Jahr, an dem man früher das Wetter beobachtet hat, um daraus auf die kommenden Wochen zu schließen. Zu vielen Lostagen gibt es eine Bauernregel."),
            ("Was sagt die Siebenschläfer-Regel?", "„Das Wetter am Siebenschläfertag sieben Wochen bleiben mag.“ Gemeint ist: Das Wetter um den 27. Juni gibt oft die Richtung für den Hochsommer vor. Wetterkundige schauen dafür eher auf die Tage bis Anfang Juli."),
            ("Wann ist die Schafskälte?", "Die Schafskälte ist ein Kälterückfall, der oft um den 11. bis 20. Juni kommt. Junge Pflanzen sollten dann vor kaltem Wind geschützt werden."),
        ],
    },
    {
        "pfad": "guter-mondkalender",
        "kurz": "Woran Sie einen guten Mondkalender erkennen",
        "titel": "Guter Mondkalender für den Garten: 7 Punkte | Gärtnermond",
        "beschreibung": "Woran Sie einen guten Mondkalender und eine gute Garten-App erkennen: 7 Punkte zum Prüfen, von Lesbarkeit über Datenschutz bis zu fairen Kosten.",
        "h1": "Woran Sie einen guten Mondkalender für den Garten erkennen",
        "einstieg": "Ein guter Mondkalender für den Garten zeigt auf einen Blick, welcher Tag heute ist und was Sie an diesem Tag tun können. Er passt zu Ihrem Ort und Ihren Pflanzen, ist gut lesbar und ehrlich darüber, dass er überliefertes Wissen wiedergibt. Bei einer App kommen Datenschutz und faire Kosten dazu.",
        "bild": ("01_heute.webp", "Startseite der App Gärtnermond: Mittwoch, 12. Mai, Mond zu 41 Prozent beleuchtet, Fruchttag, Wetter und die Aufgaben für heute"),
        "abschnitte": [
            ("7 Punkte, auf die Sie achten können", [
                "<ol>"
                "<li><strong>Ein Blick genügt.</strong> Mondphase und Tagestyp (Wurzel, Blatt, Blüte, Frucht) stehen sofort da, ohne Suchen.</li>"
                "<li><strong>Er sagt, was zu tun ist.</strong> Nicht nur „Fruchttag“, sondern zum Beispiel: „Heute Tomaten setzen.“ Am besten passend zu Ihren eigenen Pflanzen.</li>"
                "<li><strong>Er kennt Ihren Ort.</strong> Frost und Hitze sind in Kärnten anders als an der Nordsee. Eine Frostwarnung für Ihre Gegend ist mehr wert als jede Regel.</li>"
                "<li><strong>Er ist ehrlich.</strong> Der Mondkalender ist Überlieferung, keine Wissenschaft. Ein guter Kalender sagt das offen.</li>"
                "<li><strong>Er ist gut lesbar.</strong> Große Schrift, starke Kontraste, auf Wunsch Vorlesen. Draußen im Garten zählt das doppelt.</li>"
                "<li><strong>Ihre Daten bleiben bei Ihnen.</strong> Für einen Gartenkalender braucht es kein Konto und keine E-Mail-Adresse.</li>"
                "<li><strong>Faire Kosten.</strong> Kostenlos nutzbar, und wer mehr will, zahlt einmal statt jeden Monat.</li>"
                "</ol>",
            ]),
            ("So erfüllt Gärtnermond diese Punkte", [
                "<ul>"
                "<li>Die Startseite zeigt jeden Morgen Mondphase, Tagestyp, Wetter und bis zu drei Aufgaben für heute.</li>"
                "<li>In „Mein Garten“ tragen Sie aus fast 100 Gemüsen, Kräutern, Blumen und Obstsorten Ihre eigenen Pflanzen ein.</li>"
                "<li>Mit Ihrer Postleitzahl warnt die App vor Frost in der Nacht und erinnert an heißen Tagen ans Gießen der Töpfe.</li>"
                "<li>Alle Mondtexte sind als altes Gärtnerwissen gekennzeichnet.</li>"
                "<li>Große Schrift bis riesig, ruhige dunkle Ansicht, Vorlesen, VoiceOver und TalkBack.</li>"
                "<li>Kein Konto, keine eigenen Server: Pflanzen und Postleitzahl bleiben auf Ihrem Handy.</li>"
                "<li>Kostenlos mit Werbung. Gärtnermond Pro kostet einmalig 7,99 €, ohne Abo.</li>"
                "<li>Pflanzennamen passend zum Land: in Österreich Paradeiser und Fisolen, in der Schweiz ohne ß.</li>"
                "</ul>",
            ]),
        ],
        "fragen": [
            ("Gibt es einen kostenlosen Mondkalender für den Garten?", "Ja. Gärtnermond ist kostenlos und zeigt dafür Werbung. Wer keine Werbung möchte, kauft einmalig Gärtnermond Pro für 7,99 €. Ein Abo gibt es nicht."),
            ("Funktioniert der Mondkalender auch ohne Internet?", "Mondphase und Tagestyp berechnet Gärtnermond direkt auf dem Handy. Nur für Wetter und Frostwarnung braucht die App eine Internetverbindung."),
            ("Ist ein Mondkalender wissenschaftlich belegt?", "Nein. Der Mondkalender gibt überliefertes Gärtnerwissen wieder. Viele Gärtnerinnen und Gärtner arbeiten trotzdem gern danach, weil er hilft, das Gartenjahr zu planen."),
        ],
    },
]


J, F = (2027, 1), (2027, 2)
SEITEN += [
    {
        "pfad": "mondkalender-jaenner-2027",
        "kurz": "Mondkalender Jänner 2027",
        "monat": J, "naechster": ("mondkalender-februar-2027", "Februar 2027"),
        "titel": "Mondkalender Jänner 2027: Aussaattage im Garten | Gärtnermond",
        "beschreibung": "Mondkalender für den Garten im Jänner 2027: Neumond am 7., Vollmond am 22. Jänner, alle Wurzel-, Blatt-, Blüten- und Fruchttage auf einen Blick, mit Tipps für Fensterbank und Garten.",
        "h1": "Mondkalender Jänner 2027: Aussaattage nach dem Mond",
        "einstieg": f"Im Jänner 2027 ist Neumond am Donnerstag, 7. Jänner, und Vollmond am Freitag, 22. Jänner. "
                    f"Blatttage für Kresse und Kräuter auf der Fensterbank sind der {tage_text(tage_von(*J, 'B'), 'Jänner')}. "
                    f"Fruchttage sind der {tage_text(tage_von(*J, 'F'), 'Jänner')}.",
        "bild": ("02_kalender.webp", "Mondkalender in der App Gärtnermond mit Wochenübersicht und Tagestyp"),
        "abschnitte": [
            ("Die besten Tage im Jänner", [
                f'<ul><li><strong>Blatttage</strong> ({tage_text(tage_von(*J, "B"))}): Kresse auf feuchter Erde oder Watte säen, nach einer Woche ernten. Feldsalat ernten, er verträgt auch Frost. Zimmer- und Kübelpflanzen gießen.</li>'
                f'<li><strong>Fruchttage</strong> ({tage_text(tage_von(*J, "F"))}): Obstbäume an frostfreien Tagen auf Schädlinge und Frostrisse ansehen.</li>'
                f'<li><strong>Wurzeltage</strong> ({tage_text(tage_von(*J, "W"))}): Draußen ist wenig zu tun. Gute Tage, um Saatgut zu sichten und das Gartenjahr zu planen.</li>'
                f'<li><strong>Blütentage</strong> ({tage_text(tage_von(*J, "L"))}): Blumen im Topf pflegen und Blumensamen für das Frühjahr aussuchen.</li></ul>',
                "Paprika, Chili und Auberginen werden ab Februar vorgezogen. Im Jänner fehlt ihnen meist noch das Licht.",
            ]),
            ("Neumond und Vollmond im Jänner 2027", [
                "Neumond ist am <strong>Donnerstag, 7. Jänner</strong>, Vollmond am <strong>Freitag, 22. Jänner</strong>. "
                "Vom 8. bis 21. Jänner nimmt der Mond zu, vom 1. bis 6. und vom 23. bis 31. Jänner nimmt er ab.",
                "Nach der Überlieferung wächst bei zunehmendem Mond alles Oberirdische besonders gut. Der abnehmende Mond gilt als gute Zeit für Rückschnitt und Unkrautjäten.",
            ]),
            ("Was im Jänner im Garten dran ist", [
                "<strong>Im Garten:</strong> Obstbäume an frostfreien Tagen auf Schädlinge und Frostrisse ansehen. Feldsalat, Grünkohl und Wintergemüse wie Lauch nach Bedarf ernten. Grünkohl schmeckt nach dem ersten Frost milder.",
                "<strong>Auf Balkon und Terrasse:</strong> Kübelpflanzen im Winterquartier nur wenig gießen, damit die Wurzeln nicht faulen.",
            ]),
            ("So rechnet Gärtnermond", [
                "Der Tagestyp hängt davon ab, in welchem Tierkreiszeichen der Mond steht. Gärtnermond rechnet mit den zwölf Tierkreiszeichen, wie viele Mondkalender im deutschsprachigen Raum. Der Mondkalender ist überliefertes Gärtnerwissen und keine wissenschaftliche Regel. Wenn das Wetter nicht passt, geht das Wetter vor.",
                'Mehr dazu: <a href="../mondkalender-wurzeltag-blatttag/">Wurzeltag, Blatttag, Blütentag und Fruchttag einfach erklärt</a>.',
            ]),
        ],
        "fragen": [
            ("Wann ist Vollmond im Jänner 2027?", "Vollmond ist am Freitag, 22. Jänner 2027. Neumond ist am Donnerstag, 7. Jänner 2027."),
            ("Was kann man im Jänner nach dem Mond säen?", f"Draußen ist im Jänner fast nichts zu säen. Auf der Fensterbank können Sie Kresse säen, am besten an Blatttagen: {tage_text(tage_von(*J, 'B'), 'Jänner')}. Paprika und Chili folgen ab Februar."),
            ("Welche Fruchttage gibt es im Jänner 2027?", f"Fruchttage sind der {tage_text(tage_von(*J, 'F'), 'Jänner 2027')}. An diesen Tagen steht der Mond in Widder, Löwe oder Schütze."),
        ],
    },
    {
        "pfad": "mondkalender-februar-2027",
        "kurz": "Mondkalender Februar 2027",
        "monat": F, "voriger": ("mondkalender-jaenner-2027", "Jänner 2027"),
        "titel": "Mondkalender Februar 2027: Aussaattage im Garten | Gärtnermond",
        "beschreibung": "Mondkalender für den Garten im Februar 2027: Neumond am 6., Vollmond am 21. Februar, gute Tage zum Vorziehen von Paprika und Chili und für den Obstbaumschnitt.",
        "h1": "Mondkalender Februar 2027: Aussaattage nach dem Mond",
        "einstieg": f"Im Februar 2027 ist Neumond am Samstag, 6. Februar, und Vollmond am Sonntag, 21. Februar. "
                    f"Fruchttage zum Vorziehen von Paprika, Chili und Auberginen auf der warmen Fensterbank sind der {tage_text(tage_von(*F, 'F'), 'Februar')}. "
                    f"Obstbäume schneidet man nach der Überlieferung bei abnehmendem Mond, also vom 1. bis 5. und vom 22. bis 28. Februar.",
        "bild": ("02_kalender.webp", "Mondkalender in der App Gärtnermond mit Wochenübersicht und Tagestyp"),
        "abschnitte": [
            ("Die besten Tage im Februar", [
                f'<ul><li><strong>Fruchttage</strong> ({tage_text(tage_von(*F, "F"))}): Paprika, Chili und Auberginen auf dem warmen Fensterbrett vorziehen. Paprika keimen langsam, darum früh anfangen. An frostfreien Fruchttagen Apfel- und Birnbaum auslichten.</li>'
                f'<li><strong>Wurzeltage</strong> ({tage_text(tage_von(*F, "W"))}): Sellerie vorziehen. Er ist ein Lichtkeimer, die Samen nur andrücken.</li>'
                f'<li><strong>Blatttage</strong> ({tage_text(tage_von(*F, "B"))}): Kresse säen, Feldsalat und Grünkohl ernten.</li>'
                f'<li><strong>Blütentage</strong> ({tage_text(tage_von(*F, "L"))}): Clematis je nach Sorte zurückschneiden, Blumen fürs Frühjahr planen.</li></ul>',
            ]),
            ("Neumond und Vollmond im Februar 2027", [
                "Neumond ist am <strong>Samstag, 6. Februar</strong>, Vollmond am <strong>Sonntag, 21. Februar</strong>. "
                "Vom 7. bis 20. Februar nimmt der Mond zu, vom 1. bis 5. und vom 22. bis 28. Februar nimmt er ab.",
                "Für den Rückschnitt gilt der abnehmende Mond als gute Zeit: Obstbäume an frostfreien Tagen auslichten, Weinreben zurückschneiden, bevor der Saft steigt, und bei Herbsthimbeeren alle Ruten bodennah abschneiden.",
            ]),
            ("Lichtmess am 2. Februar", [
                '<p class="zitat">„Ist’s an Lichtmess hell und rein, wird ein langer Winter sein.“</p>',
                "Mariä Lichtmess war früher ein wichtiger Lostag. Die Tage werden spürbar länger. Zeit, Saatgut zu sichten und Paprika und Chili vorzuziehen.",
                'Mehr Bauernregeln: <a href="../bauernregeln/">Bauernregeln und Lostage im Gartenjahr</a>.',
            ]),
            ("Was im Februar im Garten dran ist", [
                "<strong>Im Garten:</strong> Saatgut sichten und einen Plan machen, was dieses Jahr wo wachsen soll. Obstbäume und Weinreben an frostfreien Tagen schneiden.",
                "<strong>Auf Balkon und Terrasse:</strong> Paprika und Chili auf dem hellen Fensterbrett vorziehen.",
            ]),
            ("So rechnet Gärtnermond", [
                "Der Tagestyp hängt davon ab, in welchem Tierkreiszeichen der Mond steht. Gärtnermond rechnet mit den zwölf Tierkreiszeichen, wie viele Mondkalender im deutschsprachigen Raum. Der Mondkalender ist überliefertes Gärtnerwissen und keine wissenschaftliche Regel. Wenn das Wetter nicht passt, geht das Wetter vor.",
                'Mehr dazu: <a href="../mondkalender-wurzeltag-blatttag/">Wurzeltag, Blatttag, Blütentag und Fruchttag einfach erklärt</a>.',
            ]),
        ],
        "fragen": [
            ("Wann ist Vollmond im Februar 2027?", "Vollmond ist am Sonntag, 21. Februar 2027. Neumond ist am Samstag, 6. Februar 2027."),
            ("Wann soll ich 2027 Paprika und Chili vorziehen?", f"Paprika und Chili zieht man ab Februar auf dem warmen, hellen Fensterbrett vor. Nach dem Mondkalender passen die Fruchttage: {tage_text(tage_von(*F, 'F'), 'Februar 2027')}."),
            ("Wann schneide ich im Februar 2027 die Obstbäume nach dem Mond?", "Bei abnehmendem Mond, also vom 1. bis 5. und vom 22. bis 28. Februar 2027, und nur an frostfreien Tagen. Besonders gut passen dabei die Fruchttage 1., 2., 27. und 28. Februar."),
        ],
    },
]


class Platzhalter(dict):
    """Setzt {F}, {Lab}, {F>15}, {ab} … in den Texten aus gaertnermond_monate.py ein."""

    def __init__(self, jahr, monat):
        super().__init__()
        self.jm = (jahr, monat)
        self.zu, self.ab = mond_tage(jahr, monat)

    def __missing__(self, k):
        if k in ("zu", "ab"):
            tage = getattr(self, k)
        else:
            tage = tage_von(*self.jm, k[0])
            if k[1:] in ("zu", "ab"):
                tage = [t for t in tage if t in getattr(self, k[1:])]
            elif k[1:2] == ">":
                tage = [t for t in tage if t > int(k[2:])]
        assert tage, (self.jm, k)
        return tage_text(tage, MONATE[self.jm[1] - 1])


def monat_pfad(monat):
    return f"mondkalender-{MONATE[monat - 1].lower().replace('ä', 'ae')}-2027"


def von_bis(tage):
    """[1..6, 23..31] -> 'vom 1. bis 6. und vom 23. bis 31.'"""
    reihen = []
    for t in tage:
        if reihen and t == reihen[-1][1] + 1:
            reihen[-1][1] = t
        else:
            reihen.append([t, t])
    return " und ".join(f"am {a}." if a == b else f"vom {a}. bis {b}." for a, b in reihen)


def monatsseite(monat):
    d, jm, name = MONATE_2027[monat], (2027, monat), MONATE[monat - 1]
    werte = Platzhalter(*jm)
    def f(t):
        return t.format_map(werte)
    voll = MONDDATEN[jm][2]
    neu_kurz = " und ".join(f"{t}." for t in neumonde(*jm))
    neu_lang = " und am ".join(f"{wochentag(*jm, t)}, {t}. {name}" for t in neumonde(*jm))
    voll_lang = f"{wochentag(*jm, voll)}, {voll}. {name}"
    zu, ab = mond_tage(*jm)
    listen = "".join(f"<li><strong>{art}</strong> ({tage_text(tage_von(*jm, k))}): {f(d[k])}</li>"
                     for k, art in (("F", "Fruchttage"), ("W", "Wurzeltage"), ("B", "Blatttage"), ("L", "Blütentage")))
    s = {
        "pfad": monat_pfad(monat), "kurz": f"Mondkalender {name} 2027", "monat": jm, "erschienen": "2026-12-26",
        "voriger": (monat_pfad(monat - 1), f"{MONATE[monat - 2]} 2027"),
        "titel": f"Mondkalender {name} 2027 für den Garten | Gärtnermond",
        "beschreibung": f"Mondkalender {name} 2027: Neumond am {neu_kurz}, Vollmond am {voll}. {name}. Dazu {d['beschreibung']}",
        "h1": f"Mondkalender {name} 2027: Garten nach dem Mond",
        "einstieg": f"Im {name} 2027 ist Neumond am {neu_lang}. Vollmond ist am {voll_lang}. {f(d['kern'])}",
        "bild": ("02_kalender.webp", ""),
        "abschnitte": [
            (f"Die besten Tage im {name}", [f"<ul>{listen}</ul>"]),
            (f"Neumond und Vollmond im {name} 2027", [
                f"Neumond ist am <strong>{neu_lang.replace(' und am ', '</strong> und am <strong>')}</strong>, Vollmond am <strong>{voll_lang}</strong>. "
                f"Zunehmender Mond ist {von_bis(zu)} {name}, abnehmender Mond {von_bis(ab)} {name}.",
                "Nach der Überlieferung wächst bei zunehmendem Mond alles Oberirdische besonders gut. Der abnehmende Mond gilt als gute Zeit für Wurzelgemüse, Rückschnitt und Unkrautjäten.",
                'Alle Termine: <a href="../mondkalender-2027/">Vollmond und Neumond 2027 auf einen Blick</a>.',
            ]),
            *[(u, [f(a) for a in absaetze]) for u, absaetze in d["extra"]],
            (f"Was im {name} im Garten dran ist", [
                f"<strong>Im Garten:</strong> {d['garten']}", f"<strong>Auf Balkon und Terrasse:</strong> {d['balkon']}"]),
            SO_RECHNET,
        ],
        "fragen": [
            (f"Wann ist Vollmond im {name} 2027?", f"Vollmond ist am {voll_lang} 2027. Neumond ist am {neu_lang} 2027."),
            *[(q, f(a)) for q, a in d["fragen"]],
        ],
    }
    if monat < 12:
        s["naechster"] = (monat_pfad(monat + 1), f"{MONATE[monat]} 2027")
    return s


SO_RECHNET = SEITEN[-1]["abschnitte"][-1]
SEITEN[-1]["naechster"] = (monat_pfad(3), "März 2027")
SEITEN += [monatsseite(m) for m in MONATE_2027]


def jahrestabelle():
    zeilen = "".join(
        f'<tr><th scope="row"><a href="../{monat_pfad(m)}/">{MONATE[m - 1]}</a></th>'
        f'<td>{"<br>".join(f"{wochentag(2027, m, t)[:2]}, {t}." for t in neumonde(2027, m))}</td>'
        f'<td>{wochentag(2027, m, MONDDATEN[(2027, m)][2])[:2]}, {MONDDATEN[(2027, m)][2]}.</td></tr>' for m in range(1, 13))
    return ('<table class="jahr"><caption>Neumond und Vollmond 2027. Ein Tipp auf den Monat öffnet alle Tage.</caption>'
            '<thead><tr><th scope="col">Monat</th><th scope="col">Neumond</th><th scope="col">Vollmond</th></tr></thead>'
            f'<tbody>{zeilen}</tbody></table>\n')


SEITEN.append({
    "pfad": "mondkalender-2027", "kurz": "Mondkalender 2027: alle Monate", "erschienen": "2026-12-26",
    "tabelle": True,
    "titel": "Mondkalender 2027: Vollmond und Neumond | Gärtnermond",
    "beschreibung": "Alle Vollmonde und Neumonde 2027 mit Wochentag auf einen Blick, dazu für jeden Monat die Wurzel-, Blatt-, Blüten- und Fruchttage für den Garten.",
    "h1": "Mondkalender 2027: alle Vollmonde und Neumonde",
    "einstieg": "2027 gibt es zwölf Vollmonde und dreizehn Neumonde. Der erste Vollmond des Jahres ist am Freitag, 22. Jänner, der letzte am Montag, 13. Dezember. Für jeden Monat finden Sie hier auch alle Wurzel-, Blatt-, Blüten- und Fruchttage.",
    "bild": ("02_kalender.webp", ""),
    "abschnitte": [
        ("So nutzen Sie den Mondkalender im Garten", [
            "Nach altem Gärtnerwissen sät und pflanzt man bei <strong>zunehmendem Mond</strong>, was über der Erde wächst. Der <strong>abnehmende Mond</strong> gilt als gute Zeit für Wurzelgemüse, Rückschnitt und Unkrautjäten. Dazu hat jeder Tag einen Typ: Karotten an Wurzeltagen, Salat an Blatttagen, Blumen an Blütentagen, Tomaten an Fruchttagen.",
            'Mehr dazu: <a href="../mondkalender-wurzeltag-blatttag/">Wurzeltag, Blatttag, Blütentag und Fruchttag einfach erklärt</a>.',
        ]),
        ("Für welche Länder gelten die Termine?", [
            "Alle Termine gelten für Deutschland, Österreich und die Schweiz. Im Februar, April und September ist der Vollmond kurz nach Mitternacht. Darum nennen manche Kalender den Tag davor.",
        ]),
        SO_RECHNET,
    ],
    "fragen": [
        ("Wann ist Vollmond 2027?", "Die Vollmonde 2027 sind am " + ", ".join(f"{MONDDATEN[(2027, m)][2]}. {MONATE[m - 1]}" for m in range(1, 12)) + " und 13. Dezember."),
        ("Wann ist Neumond 2027?", "Die Neumonde 2027 sind am " + ", ".join(f"{t}. {MONATE[m - 1]}" for m in range(1, 12) for t in neumonde(2027, m)) + " und 27. Dezember."),
        ("Warum gibt es im August 2027 zwei Neumonde?", "Ein Mondumlauf von Neumond zu Neumond dauert rund 29,5 Tage. Weil der August 31 Tage hat, passen 2027 zwei Neumonde hinein, am 2. und am 31. August."),
    ],
})


def e(t):
    return html.escape(t, quote=True)


def kopf(s):
    url = BASIS + s["pfad"] + "/"
    ld = [
        {"@context": "https://schema.org", "@type": "WebPage", "name": s["titel"], "headline": s["h1"],
         "description": s["beschreibung"], "url": url, "inLanguage": "de",
         "datePublished": s.get("erschienen", ERSCHIENEN), "dateModified": STAND.isoformat(),
         "author": AUTORIN, "publisher": VERLAG, "about": APP,
         "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Gärtnermond", "item": BASIS},
             {"@type": "ListItem", "position": 2, "name": s["kurz"], "item": url}]}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in s["fragen"]]},
    ]
    ld_txt = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(s["titel"])}</title>
<meta name="description" content="{e(s["beschreibung"])}">
<meta name="theme-color" content="#FBF8F2">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Gärtnermond">
<meta property="og:locale" content="de_AT">
<meta property="og:title" content="{e(s["h1"])}">
<meta property="og:description" content="{e(s["beschreibung"])}">
<meta property="og:image" content="{BASIS}bilder/vorschau.png">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
{ld_txt}<link rel="icon" href="../../favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../../favicon.png">
<link rel="stylesheet" href="../gaertnermond.css?v=10">
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="wrap">
<header class="top">
 <a class="marke" href="../"><img src="../symbol.png" alt="">Gärtnermond</a>
 <nav aria-label="Seiten-Navigation"><a class="immer" href="../">Zur App</a><a href="../#gartenwissen">Gartenwissen</a><a href="../presse/">Presse</a><a class="immer" href="../../index.html">Alle Apps</a></nav>
</header>
"""


def fuss(hoch="../"):
    return f"""<footer><div class="wrap">
 <span>© 2026 Gärtnermond · Lupen-Apps, gemacht in Österreich · Wetterdaten: MET Norway</span>
 <nav aria-label="Fußzeile"><a href="{hoch}../index.html">Alle Apps</a><a href="{hoch}presse/">Presse</a><a href="{hoch}datenschutz.html">Datenschutz</a><a href="{hoch}../impressum.html">Impressum</a><a href="{hoch}../barrierefreiheit.html">Barrierefreiheit</a></nav>
</div></footer>
</body>
</html>
"""


def themen_liste(ohne=None, praefix="../"):
    eintraege = "".join(
        f'<li><a href="{praefix}{s["pfad"]}/">{e(s["kurz"])}</a></li>' for s in SEITEN if s["pfad"] != ohne and "monat" not in s)
    return f'<ul class="themen">{eintraege}</ul>'


def absatz(t):
    return t if t.startswith(("<ul", "<ol")) else f"<p>{t}</p>"


def seite(s):
    t = [kopf(s), '<main id="inhalt" class="artikel">\n']
    t.append(f'<p class="pfad"><a href="../">Gärtnermond</a> › {e(s["kurz"])}</p>\n')
    t.append(f'<h1>{e(s["h1"])}</h1>\n')
    t.append(f'<p class="autorin">Von Caroline Tomanik, Entwicklerin aus Österreich · '
             f'Stand: <time datetime="{STAND.isoformat()}">{MONATE[STAND.month - 1]} {STAND.year}</time></p>\n')
    t.append(f'<p class="einstieg">{e(s["einstieg"])}</p>\n')
    t.append(store_teil() + "\n")
    if "monat" in s:
        jahr, monat = s["monat"]
        t.append(f'<h2>Der {MONATE[monat - 1]} {jahr} auf einen Blick</h2>\n' + kalender(jahr, monat))
    if "tabelle" in s:
        t.append("<h2>Alle Termine 2027</h2>\n" + jahrestabelle())
    datei, alt = s["bild"]
    if "monat" not in s and "tabelle" not in s:
        t.append(f'<div class="buehne artikel-bild"><div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span><img src="../bilder/handy/{datei}" alt="{e(alt)}" width="600" height="1414"></div></div></div>\n')
    for ueber, absaetze in s["abschnitte"]:
        t.append(f'<h2>{e(ueber)}</h2>\n' + "\n".join(absatz(a) for a in absaetze) + "\n")
    t.append('<section class="faq" aria-labelledby="fragen-titel"><h2 id="fragen-titel">Häufige Fragen</h2>\n')
    for f, a in s["fragen"]:
        t.append(f'<details><summary>{e(f)}</summary><p>{e(a)}</p></details>\n')
    t.append('</section>\n')
    if "monat" in s:
        links = []
        if "voriger" in s:
            links.append(f'<a href="../{s["voriger"][0]}/">‹ {e(s["voriger"][1])}</a>')
        if "naechster" in s:
            links.append(f'<a class="rechts" href="../{s["naechster"][0]}/">{e(s["naechster"][1])} ›</a>')
        t.append(f'<nav class="monate" aria-label="Andere Monate">{"".join(links)}</nav>\n')
    t.append(f'<div class="schluss"><h2>Gärtnermond: jeden Tag wissen, was im Garten dran ist</h2>'
             f'<p>Mondkalender, Bauernregeln, Frostwarnung und Ihre Pflanzen in einer App. Große Schrift, ohne Anmeldung.</p>{store_teil(True)}</div>\n')
    t.append(f'<nav class="mehr-themen" aria-label="Mehr Gartenwissen"><h2>Mehr Gartenwissen</h2>{themen_liste(s["pfad"])}</nav>\n')
    t.append('</main>\n</div>\n')
    t.append(fuss())
    return "".join(t)


PRESSE_FAKTEN = [
    ("App", "Gärtnermond – Mondkalender"),
    ("Worum es geht", "Garten- und Mondkalender: jeden Tag wissen, was in Garten, Balkon und Terrasse zu tun ist"),
    ("Entwicklerin", "Caroline Tomanik, Lupen-Apps, Österreich"),
    ("Für", "iPhone, iPad und Android"),
    ("Start", "Jänner 2027 in Deutschland, Österreich, der Schweiz und Luxemburg"),
    ("Sprache", "Deutsch (Pflanzennamen passend zum Land, z. B. Paradeiser in Österreich)"),
    ("Preis", "Kostenlos mit Werbung. Gärtnermond Pro kostet einmalig 7,99 €, kein Abo."),
    ("Funktionen", "Mondphase und Wurzel-, Blatt-, Blüten- und Fruchttage, fast 100 Pflanzen mit Aufgaben fürs ganze Jahr, Bauernregeln und Lostage, Frostwarnung und Gießhinweis nach Postleitzahl"),
    ("Datenschutz", "Kein Konto, keine eigenen Server. Pflanzen und Postleitzahl bleiben auf dem Handy."),
    ("Barrierefreiheit", "Große Schrift bis sehr groß, starke Kontraste, dunkle Ansicht, Vorlesen, VoiceOver und TalkBack"),
]
PRESSE_IPHONE = ["Startseite mit Mondphase, Tagestyp, Wetter und Aufgaben für heute", "Mondkalender mit Wochenübersicht",
                 "Mein Garten: die eigenen Pflanzen als einfache Liste", "Frostwarnung für den eigenen Ort",
                 "Bauernregel am Lostag mit Erklärung", "Startseite in sehr großer Schrift", "Dunkle Ansicht für den Abend",
                 "Einstieg: Ort und Garten wählen"]


def presse():
    url = BASIS + "presse/"
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Presse: Gärtnermond – Mondkalender", "url": url,
          "inLanguage": "de", "dateModified": STAND.isoformat(), "author": AUTORIN, "publisher": VERLAG, "about": APP}
    fakten = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in PRESSE_FAKTEN)
    def galerie(art, anzahl, w, h):
        return "".join(
            f'<li><a href="bilder/gaertnermond-{art}-{i}.jpg" download><img src="vorschau/{art}-{i}.webp" '
            f'alt="{e(PRESSE_IPHONE[i - 1])} ({"iPhone" if art == "iphone" else "iPad"})" width="{w}" height="{h}" loading="lazy"></a></li>'
            for i in range(1, anzahl + 1))
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Presse: Gärtnermond – Mondkalender | Lupen-Apps</title>
<meta name="description" content="Pressebereich der App Gärtnermond: Fakten, Texte, App-Symbol, Bilder für iPhone und iPad und ein Foto der Entwicklerin Caroline Tomanik, frei verwendbar.">
<meta name="theme-color" content="#FBF8F2">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Gärtnermond">
<meta property="og:locale" content="de_AT">
<meta property="og:title" content="Presse: Gärtnermond – Mondkalender">
<meta property="og:description" content="Fakten, Texte und Bilder zu Gärtnermond, frei verwendbar für Berichte.">
<meta property="og:image" content="{BASIS}bilder/vorschau.png">
<meta property="og:url" content="{url}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" href="../../favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../../favicon.png">
<link rel="stylesheet" href="../gaertnermond.css?v=10">
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="wrap">
<header class="top">
 <a class="marke" href="../"><img src="../symbol.png" alt="">Gärtnermond</a>
 <nav aria-label="Seiten-Navigation"><a class="immer" href="../">Zur App</a><a href="../#gartenwissen">Gartenwissen</a><a href="#english">English</a><a class="immer" href="../../index.html">Alle Apps</a></nav>
</header>
<main id="inhalt" class="artikel presse">
<p class="pfad"><a href="../">Gärtnermond</a> › Presse</p>
<h1>Presse</h1>
<p class="einstieg">Hier finden Sie alles über Gärtnermond auf einen Blick. Texte, Fotos und Bilder dürfen Sie für Berichte über Gärtnermond frei verwenden.</p>
<p><a class="btn" href="gaertnermond-presse.zip" download>Alles herunterladen (ZIP, 3 MB)</a></p>

<h2>Fakten</h2>
<dl class="fakten">{fakten}</dl>

<h2>Über Gärtnermond</h2>
<p>Gärtnermond sagt jeden Morgen, was im Garten, auf dem Balkon oder der Terrasse zu tun ist: säen, setzen, gießen oder ernten. Die App verbindet den Mondkalender nach altem Gärtnerwissen mit den eigenen Pflanzen und dem Wetter am eigenen Ort. Dazu kommen die bekannten Bauernregeln, von Lichtmess über die Eisheiligen bis Martini, jeweils kurz erklärt.</p>
<p>Gärtnermond ist ehrlich: Der Mondkalender ist überliefertes Wissen und keine wissenschaftliche Empfehlung, und so steht es auch in der App.</p>

<h2>Die Entwicklerin</h2>
<div class="entwicklerin">
<figure><a href="caroline-tomanik.jpg" download><img src="vorschau/caroline-tomanik.webp" alt="Porträt von Caroline Tomanik, schwarz-weiß" width="480" height="480" loading="lazy"></a><figcaption>Foto zum Herunterladen anklicken</figcaption></figure>
<div><p>Gärtnermond kommt von Caroline Tomanik, Entwicklerin aus Österreich. Unter dem Namen Lupen-Apps entwickelt sie ruhige, gut lesbare Apps, vor allem für Menschen ab 50, zum Beispiel die Wortlupe, die Zahlenlupe und Walda.</p>
<p>Das prägt auch Gärtnermond: große Schrift, einfache Bedienung, keine Anmeldung und keine Daten auf fremden Servern.</p></div>
</div>

<h2>App-Symbol</h2>
<p><a class="symbol-link" href="gaertnermond-icon-1024.png" download><img src="vorschau/gaertnermond-icon.webp" alt="App-Symbol von Gärtnermond: Mondsichel mit Keimling" width="120" height="120" loading="lazy"><span>PNG, 1024 × 1024 Pixel</span></a></p>

<h2>Bilder iPhone</h2>
<p>Zum Herunterladen anklicken. JPG, 1320 × 2868 Pixel.</p>
<ul class="galerie">{galerie("iphone", 8, 295, 640)}</ul>

<h2>Bilder iPad</h2>
<p>Zum Herunterladen anklicken. JPG, 2064 × 2752 Pixel.</p>
<ul class="galerie">{galerie("ipad", 8, 360, 480)}</ul>

<section id="english" lang="en" aria-labelledby="press-en">
<h2 id="press-en">Press kit in English</h2>
<h3>About Gärtnermond</h3>
<p>Gärtnermond (“Gardener’s Moon”) is a garden and moon calendar app in German. Every morning it shows what to do in the garden, on the balcony or the terrace: sow, plant, water or harvest. It combines the traditional lunar gardening calendar with the user’s own plants and the local weather, plus well-known German weather lore, each briefly explained. It is honest about it: the moon calendar is tradition, not science.</p>
<p>Gärtnermond is coming in January 2027 for iPhone, iPad and Android in Germany, Austria, Switzerland and Luxembourg. Free with ads; Gärtnermond Pro is a one-time purchase of €7.99, no subscription. No account, all data stays on the device.</p>
<h3>The developer</h3>
<p>Gärtnermond is made by Caroline Tomanik, an independent app developer from Austria. Her Loupe Apps (Lupen-Apps) are calm, easy-to-read apps, mainly for people aged 50 and over: big text, simple handling, no sign-in.</p>
<p>All texts, photos and images on this page may be used freely for coverage of Gärtnermond.</p>
</section>

<h2>Kontakt</h2>
<p>Caroline Tomanik<br><!--email_off--><a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a><!--/email_off--></p>
</main>
</div>
{fuss()}"""


if __name__ == "__main__":
    (WURZEL / "presse" / "index.html").write_text(presse(), encoding="utf-8")
    for s in SEITEN:
        assert len(s["titel"]) <= 62, (s["pfad"], len(s["titel"]))
        ordner = WURZEL / s["pfad"]
        ordner.mkdir(exist_ok=True)
        (ordner / "index.html").write_text(seite(s), encoding="utf-8")
        print("geschrieben:", ordner / "index.html", len(s["titel"]), len(s["beschreibung"]))
    print("Liste für die Startseite:", themen_liste(praefix=""))
