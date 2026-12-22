#!/usr/bin/env python3
"""Walda-Ratgeberseiten (walda.lupenapps.com/<thema>/) für Google und KI-Suche.

Jede Seite beantwortet eine echte Suchfrage im ersten Satz, zeigt ein Bild aus der App,
hat Fragen und Antworten (schema.org FAQPage) und die Store-Knöpfe.
Aufruf im Hauptordner:  python3 _werkzeug/walda_ratgeber.py
Schreibt walda/<thema>/index.html und walda/sitemap.xml.
Keine Heilversprechen: Walda ist kein Medizinprodukt.
"""
import html
import json
import pathlib
import datetime

WURZEL = pathlib.Path(__file__).resolve().parent.parent / "walda"
BASIS = "https://walda.lupenapps.com/"
PLAY = "https://play.google.com/store/apps/details?id=at.walda.app"
APPSTORE = "https://apps.apple.com/app/id6844600222"

SVG_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6" fill="currentColor"/></svg>'
SVG_TT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.4 2.6 2.2 4.4 5 4.7"/></svg>'
SVG_YT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.3v5.4l4.6-2.7z"/></svg>'
SVG_PLAY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 3.5v17l14-8.5z"/></svg>'
SVG_IPHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/></svg>'

# Wer schreibt, seit wann, Stand: Google und KI-Suchen werten Autorin und Aktualität aus (sichtbar + schema.org).
ERSCHIENEN = "2026-12-11"
STAND = datetime.date.today()
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
AUTORIN = {"@type": "Person", "name": "Caroline Tomanik", "jobTitle": "App-Entwicklerin",
           "url": BASIS + "presse/", "address": {"@type": "PostalAddress", "addressCountry": "AT"}}
VERLAG = {"@type": "Organization", "@id": "https://lupenapps.com/#organisation", "name": "Lupen-Apps",
          "legalName": "Immografik e.U.", "url": "https://lupenapps.com/"}

# Beide Knöpfe immer da. functions/_middleware.js setzt je nach Handy data-geraet="ios|android"
# am <body>, dann rückt per CSS der passende Knopf nach vorn (Seite hat kein JavaScript).
STORE_KNOEPFE = (
    f'<div class="store-knoepfe"><a class="knopf knopf-ios" href="{APPSTORE}">{SVG_IPHONE}Fürs iPhone vorbestellen</a>'
    f'<a class="knopf knopf-android" href="{PLAY}">{SVG_PLAY}Für Android vorbestellen</a></div>'
)

# Reihenfolge = Reihenfolge der Links auf der Startseite und unter jeder Seite.
SEITEN = [
    {
        "pfad": "stimmungstagebuch",
        "kurz": "Stimmungstagebuch ohne Druck",
        "titel": "Stimmungstagebuch-App ohne Druck | Walda",
        "beschreibung": "Ein Stimmungstagebuch für dein Wohlbefinden, das mit einem Tipp erledigt ist: Walda zeigt dir in Farben, was dir guttut. Ohne Konto, ohne Werbung, ohne Serien, die abreißen.",
        "h1": "Ein Stimmungstagebuch, das keinen Druck macht",
        "einstieg": "Ein Stimmungstagebuch hilft dir zu sehen, wie es dir über Wochen geht und was dir guttut. Bei Walda dauert ein Eintrag ein paar Sekunden: ein Tipp auf die Stimmung, auf Wunsch ein, zwei Dinge, die dazu beigetragen haben. Fertig.",
        "bild": ("app-stimmung.webp", "Walda am Handy: Stimmung eintragen mit einem Regler von sehr schwer bis richtig gut, darunter Schlaf, Draußen, Freunde", "gruen"),
        "abschnitte": [
            ("Warum ein Stimmungstagebuch?",
             ["Wir merken uns schwere Tage oft besser als gute. Ein kurzer Eintrag am Tag macht sichtbar, wie es wirklich war. Nach ein paar Wochen siehst du Muster: Vielleicht geht es dir nach einem Spaziergang besser, oder nach wenig Schlaf schlechter.",
              "Wichtig ist nicht, jeden Tag etwas einzutragen. Wichtig ist, dass du gern wiederkommst."]),
            ("So funktioniert es bei Walda",
             ["<strong>Stimmung antippen.</strong> Fünf Stufen, von sehr schwer bis richtig gut. Jede Stimmung darf da sein.",
              "<strong>Was hat beigetragen?</strong> Schlaf, draußen sein, Freunde, Arbeit und mehr. Antippen genügt, schreiben musst du nichts.",
              "<strong>Verlauf in Farben.</strong> Im Kalender siehst du deine Wochen und Monate auf einen Blick.",
              "<strong>Abendfrage.</strong> Wer mag, beantwortet abends eine kurze Frage wie: Was war heute schön?"]),
            ("Ohne Druck heißt bei Walda",
             ["Es gibt keine Serien, die abreißen, keine roten Zahlen und keine Erinnerung, die schimpft. Wenn du ein paar Tage nicht reinschaust, freut sich Walda einfach, wenn du wieder da bist.",
              "Deine Einträge bleiben auf deinem Handy. Du brauchst kein Konto und keine E-Mail-Adresse."]),
        ],
        "fragen": [
            ("Ist das Stimmungstagebuch in Walda kostenlos?", "Ja. Stimmung eintragen, Verlauf, kleine Ziele und die Abendfrage sind kostenlos und ohne Werbung. Walda Plus bietet zusätzlich Einblicke, geführte Pfade und einen PDF-Export."),
            ("Kann ich meine Einträge exportieren?", "Mit Walda Plus kannst du deine Einträge als PDF speichern, zum Beispiel für ein Gespräch in der Therapie."),
            ("Wer sieht meine Einträge?", "Nur du. Walda speichert alles auf deinem Handy, ohne Konto und ohne Cloud."),
        ],
    },
    {
        "pfad": "mutglas",
        "kurz": "Was ist ein Mutglas?",
        "titel": "Mutglas: mutige Momente sammeln | Walda",
        "beschreibung": "Ein Mutglas ist ein Glas, in das du für jeden mutigen Moment eine Murmel legst. So funktioniert es, mit Ideen für mutige Momente und einer Vorlage zum Ausdrucken.",
        "h1": "Was ist ein Mutglas?",
        "einstieg": "Ein Mutglas ist ein Glas, in das du für jeden mutigen Moment eine Murmel, einen Zettel oder einen Knopf legst. Mit der Zeit füllt es sich, und du siehst, wie oft du schon mutig warst, auch an Tagen, die sich nicht so angefühlt haben.",
        "bild": ("neu-mutglas-hoch.webp", "Walda am Handy: abends die Frage Warst du heute mutig, dann Was war heute mutig mit Ideen wie Nein gesagt, und ein Glas mit bunten Murmeln", "lila"),
        "abschnitte": [
            ("Was zählt als mutig?",
             ["Mut ist selten groß. Oft sind es kleine Dinge, die uns Überwindung kosten. Zum Beispiel:",
              "<ul><li>Nein gesagt, obwohl es schwer war</li><li>Um Hilfe gebeten</li><li>Trotzdem rausgegangen</li><li>Eine Nachricht geschickt, die du lange aufgeschoben hast</li><li>Etwas Neues ausprobiert</li><li>Gesagt, was du brauchst</li></ul>"]),
            ("So legst du ein Mutglas an",
             ["Nimm ein leeres Glas und etwas, das du hineinlegen kannst: Murmeln, Bohnen, gefaltete Zettel. Leg es an einen Ort, an dem du es oft siehst. Jeden Abend fragst du dich: War ich heute mutig? Wenn ja, kommt etwas ins Glas.",
              'Lieber auf Papier? Hier gibt es eine <a href="../vorlagen/">Mutglas-Vorlage zum Ausdrucken</a>, in der du Kreise ausmalst.']),
            ("Das Mutglas in Walda",
             ["In Walda fragt dich Walda abends, ob du heute mutig warst. Du legst eine Murmel ins Glas und schreibst, wenn du magst, einen Satz dazu. Nur du siehst ihn. Unter „Ins Glas schauen“ findest du alle deine mutigen Momente wieder."]),
        ],
        "fragen": [
            ("Woher kommt die Idee des Mutglases?", "Gläser zum Sammeln guter Momente sind seit Jahren beliebt, etwa als Glücksglas oder Dankbarkeitsglas. Das Mutglas sammelt nicht schöne, sondern mutige Momente."),
            ("Ist das Mutglas in Walda kostenlos?", "Ja, das Mutglas gehört zu den kostenlosen Funktionen von Walda."),
            ("Ist ein Mutglas auch etwas für Kinder?", "Ein Mutglas aus Papier oder Murmeln eignet sich für jedes Alter. Die App Walda selbst ist für Erwachsene gedacht."),
        ],
    },
    {
        "pfad": "atemuebung",
        "kurz": "Atemübung für zwischendurch",
        "titel": "Atemübung für zwischendurch: ruhig atmen in 3 Minuten | Walda",
        "beschreibung": "Eine einfache Atemübung zum Mitmachen: 4 Sekunden ein, 6 Sekunden aus, 3 Minuten lang. Dazu Atmen 4-7-8 und eine Übung zum Einschlafen. Kostenlos in der App Walda.",
        "h1": "Atemübung für zwischendurch: ruhig atmen in 3 Minuten",
        "einstieg": "Eine einfache Atemübung, die du gleich hier machen kannst: 4 Sekunden durch die Nase einatmen, 6 Sekunden langsam ausatmen. Wiederhol das etwa 18 Mal, das sind ungefähr 3 Minuten. Das längere Ausatmen ist dabei das Wichtigste.",
        "bild": ("store-8.webp", "Walda am Handy: Ruhe für zwischendurch. Kurze Übungen zum Durchatmen", "blau"),
        "abschnitte": [
            ("So geht ruhig atmen",
             ["<ol><li>Setz dich bequem hin oder bleib einfach stehen. Die Schultern dürfen sinken.</li><li>Atme 4 Sekunden durch die Nase ein. Zähl leise mit.</li><li>Atme 6 Sekunden langsam aus, durch den Mund oder die Nase.</li><li>Wiederhole das, bis die 3 Minuten um sind. Wenn du dich verzählst, fang einfach wieder an.</li></ol>",
              "Fühlt sich das zu lang an, nimm 3 Sekunden ein und 5 aus. Es geht nicht um perfekte Zahlen."]),
            ("Weitere Atemübungen in Walda",
             ["<strong>Atmen 4-7-8</strong> (2 Minuten): 4 Sekunden ein, 7 halten, 8 aus.",
              "<strong>Einschlafen mit Walda</strong> (10 Minuten): langsames Atmen mit Walda am Abend.",
              "<strong>5-4-3-2-1</strong> (3 Minuten): im Hier ankommen, mit fünf Dingen, die du siehst, vier, die du spürst, und so weiter.",
              "In Walda zeigt dir ein ruhiger Kreis, wann du ein- und ausatmest. Drei Übungen sind kostenlos, alle weiteren gibt es mit Walda Plus."]),
            ("Wann eine Atemübung passt",
             ["Viele nutzen kurze Atemübungen vor einem schwierigen Gespräch, in der Pause, vor dem Schlafen oder einfach dann, wenn der Tag zu voll ist. Eine Atemübung ersetzt keine ärztliche Hilfe. Wenn dir oft schwindlig wird oder du Atemnot hast, sprich mit deiner Ärztin oder deinem Arzt."]),
        ],
        "fragen": [
            ("Wie lange sollte eine Atemübung dauern?", "Schon 2 bis 3 Minuten reichen für eine kurze Pause. Die Übung Ruhig atmen in Walda dauert 3 Minuten."),
            ("Gibt es die Atemübungen kostenlos?", "Ja. In Walda sind drei Übungen kostenlos und ohne Werbung, darunter Ruhig atmen."),
            ("Brauche ich Kopfhörer?", "Nein. Walda zeigt den Atemtakt mit einem ruhigen Kreis am Bildschirm."),
        ],
    },
    {
        "pfad": "selbstfuersorge-app",
        "kurz": "Selbstfürsorge-App ohne Werbung",
        "titel": "Selbstfürsorge-App für deine mentale Gesundheit, ohne Werbung | Walda",
        "beschreibung": "Walda ist eine Selbstfürsorge-App auf Deutsch aus Österreich, für dein Wohlbefinden und deine mentale Gesundheit: kleine Ziele, Stimmungstagebuch, Atemübungen. Ohne Werbung, ohne Konto, ohne Druck.",
        "h1": "Selbstfürsorge-App für deine mentale Gesundheit",
        "einstieg": "Walda ist eine Selbstfürsorge-App auf Deutsch, entwickelt in Österreich. Sie hilft dir, dir jeden Tag etwas Gutes zu tun, für dein Wohlbefinden und deine mentale Gesundheit: mit kleinen Zielen, einem Stimmungstagebuch und ruhigen Übungen. Walda ist kostenlos, zeigt keine Werbung und braucht kein Konto.",
        "bild": ("app-heute.webp", "Walda am Handy: Startseite mit Guten Morgen, Walda auf einer Wiese und drei kleinen Zielen für heute", "pfirsich"),
        "abschnitte": [
            ("Kleine Schritte statt großer Vorsätze",
             ["Selbstfürsorge muss nicht aufwendig sein. In Walda suchst du dir aus 150 Vorschlägen aus, was dir guttut, oder schreibst eigene Ziele. Ein paar Beispiele:",
              "<ul><li>Ein Glas Wasser trinken</li><li>5 Minuten rausgehen</li><li>Jemandem kurz schreiben</li><li>Eine Pause ohne schlechtes Gewissen</li><li>Drei Dinge aufschreiben, die heute okay waren</li><li>Handy weg um 22:30</li></ul>"]),
            ("Was Walda anders macht",
             ["<strong>Keine Werbung, kein Konto.</strong> Deine Daten bleiben auf deinem Handy.",
              "<strong>Kein Druck.</strong> Keine Serien, die abreißen. Wer ein paar Tage aussetzt, wird freundlich begrüßt.",
              "<strong>Ein Igel, der sich mitfreut.</strong> Für geschaffte Ziele bekommt Walda Sternchen für Mütze, Schal und Höhle.",
              "<strong>Barrierefrei.</strong> Große Schrift, gute Kontraste, Bildschirmleser und ein dunkler Modus für den Abend."]),
            ("Für wen ist Walda?",
             ["Für Erwachsene, die sich im Alltag etwas Gutes tun möchten, an guten und an schweren Tagen. Walda ist kein Medizinprodukt und ersetzt keine ärztliche oder therapeutische Hilfe."]),
        ],
        "fragen": [
            ("Was kostet Walda?", "Walda ist kostenlos. Walda Plus kostet 5,99 € im Monat oder 39,99 € im Jahr, in der Schweiz 5,90 CHF oder 39,00 CHF. Das Jahresabo kannst du 7 Tage kostenlos ausprobieren."),
            ("Ist Walda eine App für mentale Gesundheit?", "Walda unterstützt dein Wohlbefinden und deine Selbstfürsorge im Alltag. Sie ist aber kein Medizinprodukt und ersetzt keine ärztliche oder therapeutische Hilfe. Wenn es dir sehr schlecht geht: in Deutschland 0800 111 0 111, in Österreich 142, in der Schweiz 143, rund um die Uhr."),
            ("Gibt es Walda für Android und iPhone?", "Ja, ab 1. Januar 2027 bei Google Play und im App Store, in Deutschland, Österreich und der Schweiz."),
            ("Wer steckt hinter Walda?", "Walda kommt von Lupen-Apps, einer kleinen App-Schmiede aus Österreich. Entwickelt hat sie Caroline Tomanik."),
        ],
    },
    {
        "pfad": "dankbarkeitstagebuch",
        "kurz": "Dankbarkeitstagebuch: so geht’s",
        "titel": "Dankbarkeitstagebuch: so geht’s, mit Fragen | Walda",
        "beschreibung": "Ein Dankbarkeitstagebuch braucht nur einen Satz am Abend. So fängst du an, mit 20 Fragen für jeden Abend und einer App, die dich freundlich daran erinnert.",
        "h1": "Dankbarkeitstagebuch: so fängst du an",
        "einstieg": "In einem Dankbarkeitstagebuch schreibst du jeden Abend kurz auf, was heute schön war oder wofür du dankbar bist. Ein Satz reicht. Mit der Zeit fällt dir leichter auf, was im Alltag gut läuft, auch an Tagen, die schwer waren.",
        "bild": ("app-abendfrage.webp", "Walda am Handy: abends eine Frage nur für dich, zum Beispiel Was war heute schön, mit einem kurzen Satz als Antwort", "gelb"),
        "abschnitte": [
            ("So fängst du an",
             ["<strong>Klein anfangen.</strong> Ein Satz am Abend ist genug. Drei Dinge sind schön, aber kein Muss.",
              "<strong>Konkret werden.</strong> Statt „meine Familie“ lieber „dass mich meine Schwester heute angerufen hat“. Konkrete Dinge bleiben besser hängen.",
              "<strong>Fester Moment.</strong> Am besten immer zur gleichen Zeit, zum Beispiel nach dem Zähneputzen.",
              "<strong>Lücken sind erlaubt.</strong> Wenn du ein paar Abende auslässt, machst du einfach weiter. Es geht nicht um eine lückenlose Liste."]),
            ("20 Fragen für deine Abende",
             ["Wenn dir nichts einfällt, hilft eine Frage:",
              "<ul><li>Was war heute schön?</li><li>Worüber habe ich heute gelächelt?</li><li>Wer hat mir heute gutgetan?</li><li>Was hat heute besser geklappt als gedacht?</li><li>Welches Essen hat mir heute geschmeckt?</li><li>Was habe ich heute zum ersten Mal gemacht?</li><li>Wofür bin ich meinem Körper heute dankbar?</li><li>Welcher Ort hat mir heute gefallen?</li><li>Was habe ich heute für mich getan?</li><li>Welche kleine Sache hat mir Ruhe gegeben?</li><li>Wem könnte ich morgen danke sagen?</li><li>Was habe ich heute gelernt?</li><li>Was war heute leichter als gestern?</li><li>Welches Geräusch oder welcher Geruch war heute schön?</li><li>Worauf freue ich mich morgen?</li><li>Was hat mich heute überrascht?</li><li>Wann habe ich mich heute sicher gefühlt?</li><li>Welche Nachricht hat mich gefreut?</li><li>Was habe ich heute geschafft, auch wenn es klein war?</li><li>Was möchte ich von heute behalten?</li></ul>"]),
            ("Das Dankbarkeitstagebuch in Walda",
             ["Walda stellt dir jeden Abend eine neue Frage, die beim Nachdenken hilft, zum Beispiel: Was war heute schön? Du schreibst einen Satz oder lässt es bleiben, ganz wie du magst. Deine Antworten bleiben auf deinem Handy, ohne Konto und ohne Cloud.",
              'Lieber auf Papier? Dann passt die <a href="../vorlagen/">Vorlage „30 kleine Schritte“ zum Ausdrucken</a> gut daneben.']),
        ],
        "fragen": [
            ("Wie viele Dinge soll ich am Tag aufschreiben?", "Eins reicht. Wer mag, schreibt drei. Wichtiger als die Menge ist, dass du gern dabeibleibst."),
            ("Morgens oder abends?", "Die meisten schreiben abends, weil man dann auf den Tag zurückschaut. Morgens geht genauso. Hauptsache, es passt in deinen Alltag."),
            ("Ist die Abendfrage in Walda kostenlos?", "Ja. Die Abendfrage, das Stimmungstagebuch und kleine Ziele sind in Walda kostenlos und ohne Werbung."),
        ],
    },
    {
        "pfad": "winterblues",
        "kurz": "Winterblues: kleine Dinge für dunkle Tage",
        "titel": "Winterblues: 10 kleine Dinge für dunkle Tage | Walda",
        "beschreibung": "Wenn die Tage kurz sind, wird vielen schwer ums Herz. 10 kleine Dinge, die an dunklen Tagen guttun, und wann du dir besser Hilfe holst.",
        "h1": "Winterblues: 10 kleine Dinge für dunkle Tage",
        "einstieg": "Im Winter fühlen sich viele Menschen müder, antriebsloser und gedrückter als sonst. Das nennt man oft Winterblues. Kleine Dinge im Alltag können helfen, dass die dunklen Wochen sich etwas leichter anfühlen.",
        "bild": ("app-heute.webp", "Walda am Handy: Startseite mit Guten Morgen, Walda auf einer Wiese und drei kleinen Zielen für heute", "blau"),
        "abschnitte": [
            ("10 kleine Dinge, die guttun können",
             ["<ol><li><strong>Raus ans Tageslicht,</strong> am besten am Vormittag, auch wenn es nur zehn Minuten sind.</li><li><strong>Ein fester Rhythmus:</strong> ungefähr gleiche Zeiten zum Aufstehen und Schlafengehen.</li><li><strong>Bewegung, die Spaß macht:</strong> ein Spaziergang, Tanzen in der Küche, ein paar Dehnübungen.</li><li><strong>Jemandem schreiben,</strong> den du länger nicht gesehen hast.</li><li><strong>Ein warmes Getränk bewusst trinken,</strong> ohne Handy daneben.</li><li><strong>Licht ins Zuhause holen:</strong> Kerzen, Lichterketten, helle Lampen am Morgen.</li><li><strong>Etwas zum Freuen planen,</strong> auch Kleines: ein Treffen, ein Film, ein Ausflug im Frühling.</li><li><strong>Ein Glas Wasser trinken.</strong> Klingt banal, wird im Winter aber oft vergessen.</li><li><strong>Einmal tief durchatmen:</strong> 4 Sekunden ein, 6 Sekunden aus.</li><li><strong>Freundlich mit dir sein.</strong> An dunklen Tagen darf weniger gehen.</li></ol>"]),
            ("Kleine Schritte statt großer Vorsätze",
             ["Gerade wenn die Energie fehlt, helfen große Pläne wenig. Besser ist ein einziger kleiner Schritt am Tag, der sich gut anfühlt. In Walda suchst du dir aus 150 Vorschlägen aus, was heute passt, oder schreibst eigene Ziele. Und wenn du einen Tag aussetzt, passiert nichts Schlimmes."]),
            ("Wann du dir Hilfe holen solltest",
             ["Wenn die Niedergeschlagenheit über Wochen anhält, du dich kaum noch freuen kannst oder der Alltag schwer zu schaffen ist, sprich mit deiner Hausärztin oder deinem Hausarzt. Das kann mehr sein als ein Winterblues, und dafür gibt es gute Hilfe.",
              'Wenn es dir gerade sehr schlecht geht, findest du auf der <a href="../#hilfe">Startseite Nummern</a>, unter denen du rund um die Uhr jemanden erreichst. Walda ist kein Medizinprodukt und ersetzt keine ärztliche oder therapeutische Hilfe.']),
        ],
        "fragen": [
            ("Was ist der Unterschied zwischen Winterblues und Winterdepression?", "Winterblues ist ein leichtes, vorübergehendes Stimmungstief in der dunklen Jahreszeit. Eine Winterdepression ist eine Erkrankung, die ärztlich behandelt werden sollte. Wenn du unsicher bist, frag deine Hausärztin oder deinen Hausarzt."),
            ("Hilft Walda gegen Winterblues?", "Walda ist eine App für Wohlbefinden und Selbstfürsorge und kann dich im Alltag mit kleinen Schritten, Stimmungstagebuch und Atemübungen begleiten. Sie ersetzt keine ärztliche oder therapeutische Hilfe."),
            ("Was kostet Walda?", "Walda ist kostenlos nutzbar, ohne Abo-Zwang und ohne Werbung. Walda Plus mit zusätzlichen Inhalten ist freiwillig."),
        ],
    },
    {
        "pfad": "selbstfuersorge-ideen",
        "kurz": "Selbstfürsorge im Alltag: 30 Ideen",
        "titel": "Selbstfürsorge im Alltag: 30 kleine Ideen | Walda",
        "beschreibung": "Selbstfürsorge muss nicht teuer oder aufwendig sein. 30 kleine Ideen für jeden Tag, sortiert nach Zeit: 1 Minute, 5 Minuten, 15 Minuten.",
        "h1": "Selbstfürsorge im Alltag: 30 kleine Ideen",
        "einstieg": "Selbstfürsorge heißt, dass du dich um dich selbst kümmerst, so wie du dich um einen guten Freund kümmern würdest. Dafür brauchst du kein Wellness-Wochenende. Oft reichen kleine Dinge, die in einen vollen Tag passen.",
        "bild": ("app-pause.webp", "Walda am Handy: Pausen sind erlaubt, Walda freut sich, dass du wieder da bist", "pfirsich"),
        "abschnitte": [
            ("In 1 Minute",
             ["<ul><li>Ein Glas Wasser trinken</li><li>Dreimal langsam ausatmen</li><li>Schultern hochziehen und fallen lassen</li><li>Aus dem Fenster schauen</li><li>Ein Lied hören, das du magst</li><li>Dir selbst etwas Nettes sagen</li><li>Kurz die Augen schließen</li><li>Hände waschen und eincremen</li><li>Fenster öffnen und frische Luft reinlassen</li><li>Aufschreiben, wie es dir gerade geht</li></ul>"]),
            ("In 5 Minuten",
             ["<ul><li>Jemandem eine liebe Nachricht schreiben</li><li>Einen Tee kochen und nur ihn trinken</li><li>Eine kleine Ecke aufräumen</li><li>Kurz vor die Tür gehen</li><li>Eine Atemübung machen</li><li>Drei Dinge notieren, die heute gut waren</li><li>Dich strecken und dehnen</li><li>Ein Foto anschauen, das dich freut</li><li>Das Handy für fünf Minuten weglegen</li><li>Etwas Obst essen</li></ul>"]),
            ("In 15 Minuten",
             ["<ul><li>Spazieren gehen</li><li>Ein paar Seiten lesen</li><li>Duschen mit Lieblingsduft</li><li>Jemanden anrufen</li><li>Etwas zeichnen oder malen</li><li>Ein warmes Fußbad</li><li>Den nächsten Tag kurz planen</li><li>Eine Pflanze versorgen</li><li>Tanzen, allein im Wohnzimmer</li><li>Früher ins Bett gehen</li></ul>"]),
            ("Selbstfürsorge mit Walda",
             ["Walda hat 150 solcher kleinen Ziele zum Aussuchen, dazu ein Stimmungstagebuch und jeden Abend eine Frage nur für dich. Du suchst dir aus, was heute passt. Für jedes geschaffte Ziel freut sich Walda mit dir. Und wenn du einen Tag aussetzt, ist das in Ordnung."]),
        ],
        "fragen": [
            ("Ist Selbstfürsorge egoistisch?", "Nein. Wer gut für sich sorgt, hat meist auch mehr Kraft für andere. Selbstfürsorge heißt nicht, andere zu vernachlässigen."),
            ("Wie oft sollte ich mir Zeit für mich nehmen?", "Am besten jeden Tag ein bisschen. Schon eine Minute zählt. Es geht nicht um Perfektion, sondern um kleine, regelmäßige Momente."),
            ("Gibt es die Ideen auch als Liste zum Ausdrucken?", 'Ja, auf der Seite mit den Gratis-Vorlagen gibt es „30 kleine Schritte für dich“ als PDF zum Ausdrucken.'),
        ],
    },
    {
        "pfad": "gute-selbstfuersorge-app",
        "kurz": "Woran du eine gute Selbstfürsorge-App erkennst",
        "titel": "Selbstfürsorge-App finden: 7 Dinge, auf die du achten solltest | Walda",
        "beschreibung": "Abo-Zwang, Konto, Datenschutz, Druck durch Serien: Woran du eine gute App für Selbstfürsorge und Stimmungstagebuch erkennst, mit einer Checkliste.",
        "h1": "Woran du eine gute Selbstfürsorge-App erkennst",
        "einstieg": "Es gibt viele Apps für Selbstfürsorge, Stimmungstagebuch und mentale Gesundheit. Sie unterscheiden sich stark: beim Preis, beim Datenschutz und darin, wie viel Druck sie machen. Diese sieben Punkte helfen dir bei der Wahl.",
        "bild": ("app-verlauf.webp", "Walda am Handy: der Verlauf mit den Stimmungen eines Monats in Farben", "gruen"),
        "abschnitte": [
            ("7 Dinge, auf die du achten solltest",
             ["<ol><li><strong>Kannst du sie ohne Abo nutzen?</strong> Manche Apps lassen dich erst nach einem Abschluss hinein. Gut ist, wenn das Wichtigste für jeden Tag gratis bleibt.</li><li><strong>Wie läuft die Probezeit?</strong> Achte darauf, ob nach der Gratiszeit automatisch ein Abo startet und wie leicht du kündigen kannst.</li><li><strong>Brauchst du ein Konto?</strong> Je weniger du angeben musst, desto besser für deine Privatsphäre.</li><li><strong>Wo liegen deine Einträge?</strong> Auf deinem Handy oder auf fremden Servern? Lies kurz die Datenschutzerklärung.</li><li><strong>Gibt es Werbung?</strong> Werbung in einer App für dein Wohlbefinden lenkt ab und sammelt oft Daten.</li><li><strong>Macht sie Druck?</strong> Serien, die abreißen, und rote Zahlen können Schuldgefühle machen. Eine gute App freut sich, wenn du wiederkommst.</li><li><strong>Verspricht sie Heilung?</strong> Seriöse Selbstfürsorge-Apps sagen klar, dass sie keine Therapie ersetzen, und zeigen dir, wo du Hilfe bekommst.</li></ol>"]),
            ("Wie Walda diese Punkte erfüllt",
             ["<ul><li>Kostenlos nutzbar, ohne Abo-Zwang. Walda Plus ist freiwillig.</li><li>Die 7 Gratistage gibt es nur, wenn du das Jahresabo selbst auswählst. Kündigst du in dieser Zeit, zahlst du nichts.</li><li>Kein Konto, keine E-Mail-Adresse.</li><li>Alle Einträge bleiben auf deinem Handy, keine Cloud.</li><li>Keine Werbung.</li><li>Keine Serien, keine Strafen. Walda freut sich, wenn du wieder da bist.</li><li>Kein Medizinprodukt, mit Hilfe-Nummern für Deutschland, Österreich und die Schweiz.</li></ul>"]),
            ("Und noch etwas",
             ["Walda ist von Anfang an auf Deutsch geschrieben und kommt von einer Entwicklerin aus Österreich. Sie ist einfach zu bedienen und barrierearm gestaltet."]),
        ],
        "fragen": [
            ("Gibt es eine Selbstfürsorge-App auf Deutsch ohne Abo?", "Ja, zum Beispiel Walda. Stimmungstagebuch, kleine Ziele, Abendfragen und Atemübungen sind kostenlos und ohne Werbung, ohne Abo-Zwang."),
            ("Ist eine Selbstfürsorge-App eine Therapie?", "Nein. Eine Selbstfürsorge-App kann dich im Alltag begleiten, ersetzt aber keine ärztliche oder therapeutische Hilfe."),
            ("Welche Selbstfürsorge-App speichert keine Daten im Internet?", "Walda speichert alle Einträge nur auf deinem Handy. Du brauchst kein Konto, und es gibt keine Cloud."),
        ],
    },
    {
        "pfad": "wie-gehts",
        "kurz": "Wie geht es dir? Kurzer Check",
        "titel": "Wie geht es dir? Kurzer Stimmungs-Check mit 3 kleinen Schritten | Walda",
        "beschreibung": "Drei kurze Fragen, drei kleine Schritte für heute: Der kostenlose Stimmungs-Check von Walda. Ohne Anmeldung, deine Antworten bleiben in deinem Browser. Kein Test, keine Diagnose.",
        "h1": "Wie geht es dir heute?",
        "einstieg": "Drei kurze Fragen, dann bekommst du drei kleine Schritte für heute. Es gibt keine falschen Antworten, und deine Antworten bleiben in deinem Browser: Diese Seite speichert nichts und schickt nichts weg.",
        "erschienen": "2026-12-22",
        "check": True,
        "abschnitte": [
            ("Warum kleine Schritte?",
             ["An schweren Tagen wirken große Vorsätze oft wie ein Berg. Ein kleiner Schritt ist machbar: ein Glas Wasser, zehn Minuten draußen, eine kurze Nachricht. Wer einen kleinen Schritt geschafft hat, traut sich oft auch den nächsten zu.",
              "Die Vorschläge hier sind Ideen, keine Aufgaben. Nimm, was passt, und lass den Rest weg."]),
            ("Jeden Tag ein kurzer Check, in der App",
             ["In der App Walda trägst du deine Stimmung mit einem Tipp ein und suchst dir kleine Ziele aus über 150 Vorschlägen aus. Nach ein paar Wochen siehst du in Farben, was dir guttut. Ohne Konto, ohne Werbung, ohne Serien, die abreißen."]),
        ],
        "fragen": [
            ("Ist das ein Test?", "Nein. Der Check ist kein Test und keine Diagnose. Er gibt dir nur ein paar Ideen, was dir heute guttun könnte."),
            ("Werden meine Antworten gespeichert?", "Nein. Die Seite hat kein Formular, das etwas abschickt, und setzt keine Cookies. Deine Auswahl bleibt in deinem Browser und ist weg, sobald du die Seite schließt."),
            ("Was mache ich, wenn es mir sehr schlecht geht?", "Dann sprich bitte mit jemandem. Rund um die Uhr und kostenlos erreichst du in Deutschland die Telefonseelsorge unter 0800 111 0 111, in Österreich die Telefonseelsorge unter 142 und in der Schweiz Die Dargebotene Hand unter 143. Walda ist kein Medizinprodukt und ersetzt keine ärztliche oder therapeutische Hilfe."),
            ("Kann ich den Check öfter machen?", "Ja, so oft du willst. Mit „Neu wählen“ fängst du von vorn an."),
        ],
    },
    {
        "pfad": "vorlagen",
        "kurz": "Gratis-Vorlagen zum Ausdrucken",
        "titel": "Selbstfürsorge-Vorlagen gratis zum Ausdrucken | Walda",
        "beschreibung": "Kostenlose Vorlagen zum Ausdrucken: Stimmungskalender Jänner 2027, Jänner-Bingo, Wellness-Woche, Mutglas, 30 kleine Schritte, Winter-Checkliste und Handy-Hintergründe mit Walda.",
        "h1": "Gratis-Vorlagen zum Ausdrucken",
        "einstieg": "Hier findest du kostenlose Vorlagen mit Walda zum Ausdrucken und für dein Handy. Alle sind für den privaten Gebrauch frei, ohne Anmeldung und ohne E-Mail-Adresse.",
        "bild": None,
        "vorlagen": True,
        "abschnitte": [],
        "fragen": [
            ("Darf ich die Vorlagen weitergeben?", "Ja, für den privaten Gebrauch gern, zum Beispiel an Freundinnen oder in der Familie. Bitte verkauf sie nicht weiter."),
            ("Brauche ich die App dafür?", "Nein. Die Vorlagen funktionieren ohne App. In Walda gibt es Mutglas und kleine Ziele auch zum Antippen."),
        ],
    },
]

# Vorlagen auf der Seite /vorlagen/ (Dateien liegen in walda/vorlagen/).
VORLAGEN = [
    ("walda-mutglas-vorlage.pdf", "mutglas-vorschau.webp", "Mutglas zum Ausmalen",
     "Ein großes Glas mit 36 Murmeln. Für jeden mutigen Moment malst du eine aus. A4, PDF.",
     "Vorschau der Mutglas-Vorlage: ein großes Glas mit leeren Kreisen und Walda daneben"),
    ("walda-30-kleine-schritte.pdf", "schritte-vorschau.webp", "30 kleine Schritte für dich",
     "Ein Kalender mit 30 kleinen Zielen zum Abhaken, ohne festes Datum. A4, PDF.",
     "Vorschau des Kalenders 30 kleine Schritte für dich mit 30 Kästchen"),
    ("walda-winter-checkliste.pdf", "winter-vorschau.webp", "Winter-Checkliste: gut durch dunkle Tage",
     "Kleine Dinge für kurze Tage, zum Aufhängen am Kühlschrank. A4, PDF.",
     "Vorschau der Winter-Checkliste mit Walda in Mütze"),
    ("walda-stimmungskalender-jaenner-2027.pdf", "stimmung-jaenner-vorschau.webp", "Stimmungskalender Jänner 2027",
     "Mein Jänner in Farben: Jeden Abend den Tag in der passenden Farbe ausmalen. A4, PDF.",
     "Vorschau des Stimmungskalenders Jänner 2027 mit 31 Kreisen zum Ausmalen"),
    ("walda-wellness-woche.pdf", "wellness-vorschau.webp", "Wellness-Woche zuhause",
     "Sieben kleine Rituale von Montag bis Sonntag zum Abhaken. A4, PDF.",
     "Vorschau der Wellness-Woche mit sieben Ritualen von Montag bis Sonntag"),
    ("walda-jaenner-bingo.pdf", "bingo-vorschau.webp", "Jänner-Bingo der kleinen Dinge",
     "Neun kleine Dinge zum Abstreichen, auch schön für die ganze Familie. A4, PDF.",
     "Vorschau des Jänner-Bingos mit neun Feldern"),
]
HINTERGRUENDE = [
    ("walda-hintergrund-pastell.png", "hintergrund-pastell-vorschau.webp", "Pastell", "Handy-Hintergrund Pastell: Walda auf zartem Grün mit dem Satz Pausen sind okay"),
    ("walda-hintergrund-winter.png", "hintergrund-winter-vorschau.webp", "Winter", "Handy-Hintergrund Winter: Walda mit Mütze auf dunklem Blau mit dem Satz Kleine Schritte zählen"),
    ("walda-hintergrund-fjord.png", "hintergrund-fjord-vorschau.webp", "Fjord", "Handy-Hintergrund Fjord: Walda auf Blaugrau mit dem Satz Du darfst langsam sein"),
    ("walda-hintergrund-langsam.png", "hintergrund-langsam-vorschau.webp", "Langsam", "Handy-Hintergrund dunkelblau: Walda mit dem Satz Langsam ist auch ein Tempo"),
    ("walda-hintergrund-eine-sache.png", "hintergrund-eine-sache-vorschau.webp", "Eine Sache", "Handy-Hintergrund hell: Walda mit Mütze und dem Satz Eine Sache reicht"),
]


# Stimmungs-Check (wie-gehts): ohne JavaScript, nur Auswahlknöpfe und CSS (:has). Nichts wird abgeschickt.
CHECK = [
    ("energie", "Wie viel Energie hast du gerade?", [
        ("wenig", "Wenig", "Trink ein Glas Wasser und setz dich zwei Minuten ans Fenster. Mehr muss heute nicht sein."),
        ("mittel", "Geht so", "Such dir eine Sache aus, die du vor dir herschiebst, und mach nur die ersten fünf Minuten."),
        ("viel", "Viel", "Nutz den Schwung für etwas, das dir Freude macht, nicht nur für die To-do-Liste."),
    ]),
    ("kopf", "Wie fühlt sich dein Kopf an?", [
        ("voll", "Voll, viele Gedanken", "Schreib drei Gedanken auf einen Zettel. Was auf dem Papier steht, musst du nicht mehr festhalten."),
        ("ruhig", "Ruhig", "Merk dir einen Moment von heute, der gut war. Am Abend kannst du ihn aufschreiben."),
        ("schwer", "Schwer, alles grau", "Atme drei Minuten ruhig: 4 Sekunden ein, 6 Sekunden aus. Und sei heute besonders freundlich zu dir. Wenn es sehr schwer ist: Weiter unten stehen Nummern, bei denen sofort jemand zuhört."),
    ]),
    ("brauche", "Was würde dir heute guttun?", [
        ("ruhe", "Ruhe", "Plan dir 15 Minuten ohne Handy ein, nur für dich."),
        ("kontakt", "Ein bisschen Kontakt", "Schreib einem Menschen eine kurze Nachricht. Ein „Ich denk an dich“ reicht."),
        ("bewegung", "Bewegung", "Geh zehn Minuten raus, egal bei welchem Wetter. Langsam zählt auch."),
    ]),
]


def check_html():
    teile = ['<form class="check" aria-labelledby="check-titel">\n<h2 id="check-titel">Dein kurzer Check</h2>\n']
    for nr, (name, frage, antworten) in enumerate(CHECK, 1):
        teile.append(f'<fieldset><legend><span class="nr">{nr}</span>{e(frage)}</legend><div class="wahl">')
        for wert, text, _ in antworten:
            teile.append(f'<input type="radio" name="{name}" id="{name}-{wert}" value="{wert}"><label for="{name}-{wert}">{e(text)}</label>')
        teile.append('</div></fieldset>\n')
    teile.append('<div class="check-ergebnis" aria-live="polite"><h3>Deine 3 kleinen Schritte für heute</h3><ol>')
    for nr, (name, _, antworten) in enumerate(CHECK, 1):
        teile.append(f'<li><span class="offen">Wähle oben bei Frage {nr} eine Antwort.</span>')
        for wert, _, schritt in antworten:
            teile.append(f'<span class="schritt" data-fuer="{name}-{wert}">{e(schritt)}</span>')
        teile.append('</li>')
    teile.append('</ol><p class="leise">Das sind Ideen, keine Aufgaben. Wenn nur einer davon heute klappt, ist das genug.</p>'
                 '<button type="reset" class="knopf-zart">Neu wählen</button></div>\n</form>\n')
    return "".join(teile)


def check_css():
    """Zeigt zu jeder gewählten Antwort ihren Schritt. Steht zwischen den Markierungen in walda.css."""
    regeln = []
    for nr, (name, _, antworten) in enumerate(CHECK, 1):
        ids = [f"#{name}-{w}:checked" for w, _, _ in antworten]
        regeln.append(",".join(f'.check:has({i}) [data-fuer="{i[1:-8]}"]' for i in ids) + "{display:block}")
        regeln.append(",".join(f".check:has({i}) li:nth-child({nr}) .offen" for i in ids) + "{display:none}")
    return "\n".join(regeln)


HILFE = """<div class="hilfe hilfe-ratgeber"><div>
<h2>Wenn es dir gerade sehr schlecht geht</h2>
<p>Walda begleitet dich im Alltag, ist aber kein Medizinprodukt und ersetzt keine ärztliche oder therapeutische Hilfe. Hier hört dir sofort jemand zu, kostenlos und rund um die Uhr:</p>
<ul>
<li>Deutschland: Telefonseelsorge <a href="tel:08001110111">0800 111 0 111</a></li>
<li>Österreich: Telefonseelsorge <a href="tel:142">142</a></li>
<li>Schweiz: Die Dargebotene Hand <a href="tel:143">143</a></li>
</ul>
</div></div>
"""


def e(t):
    return html.escape(t, quote=True)


def kopf(s):
    ld = [
        {"@context": "https://schema.org", "@type": "WebPage", "name": s["titel"], "description": s["beschreibung"],
         "url": BASIS + s["pfad"] + "/", "inLanguage": "de",
         "datePublished": s.get("erschienen", ERSCHIENEN), "dateModified": STAND.isoformat(),
         "author": AUTORIN, "publisher": VERLAG,
         "about": {"@type": "MobileApplication", "name": "Walda", "url": BASIS, "operatingSystem": "Android, iOS",
                   "applicationCategory": "HealthApplication", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}},
         "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Walda", "item": BASIS},
             {"@type": "ListItem", "position": 2, "name": s["kurz"], "item": BASIS + s["pfad"] + "/"}]}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in s["fragen"]]},
    ]
    ld_txt = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#FBFAF8">
<meta name="apple-itunes-app" content="app-id=6844600222">
<title>{e(s["titel"])}</title>
<meta name="description" content="{e(s["beschreibung"])}">
<link rel="canonical" href="{BASIS}{s["pfad"]}/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Walda">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{e(s["h1"])}">
<meta property="og:description" content="{e(s["beschreibung"])}">
<meta property="og:url" content="{BASIS}{s["pfad"]}/">
<meta property="og:image" content="{BASIS}bilder/teilen.png">
<meta name="twitter:card" content="summary_large_image">
{ld_txt}<link rel="icon" href="../bilder/symbol-192.png?v=2" type="image/png">
<link rel="apple-touch-icon" href="../bilder/apple-touch-icon.png?v=2">
<link rel="preload" href="../schrift/nunito-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../walda.css?v=11">
</head><body>
<!--email_off-->
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="kopf"><div class="huelle">
<a class="marke" href="../"><img src="../bilder/symbol-192.png?v=2" alt="" width="44" height="44">Walda</a>
<nav aria-label="Hauptmenü"><ul><li><a href="../">Zur Startseite</a></li><li><a href="../vorlagen/">Gratis-Vorlagen</a></li><li><a class="sozial-kopf" href="https://www.instagram.com/walda.app/" aria-label="Walda auf Instagram">{SVG_IG}</a></li><li><a class="sozial-kopf" href="https://www.tiktok.com/@walda.app" aria-label="Walda auf TikTok">{SVG_TT}</a></li><li><a class="sozial-kopf" href="https://www.youtube.com/@walda_app" aria-label="Walda auf YouTube">{SVG_YT}</a></li></ul></nav>
</div></header>
"""


def fuss():
    return """<footer class="fuss"><div class="huelle">
<p>Walda ist eine App von <a href="https://lupenapps.com/">Lupen-Apps</a> aus Österreich.<br>Fragen? <a href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a></p>
<ul>
<li><a href="https://www.instagram.com/walda.app/">Instagram</a></li>
<li><a href="https://www.tiktok.com/@walda.app">TikTok</a></li><li><a href="https://www.youtube.com/@walda_app">YouTube</a></li><li><a href="https://www.pinterest.com/walda_app/">Pinterest</a></li>
<li><a href="../presse/">Presse</a></li>
<li><a href="https://lupenapps.com/walda/datenschutz.html">Datenschutz</a></li>
<li><a href="https://lupenapps.com/impressum.html">Impressum</a></li>
<li><a href="https://lupenapps.com/barrierefreiheit.html">Barrierefreiheit</a></li>
</ul>
</div></footer>
<!--/email_off-->
</body></html>
"""


def themen_liste(ohne=None, praefix="../"):
    eintraege = "".join(
        f'<li><a href="{praefix}{s["pfad"]}/">{e(s["kurz"])}</a></li>' for s in SEITEN if s["pfad"] != ohne)
    return f'<ul class="themen">{eintraege}</ul>'


def absatz(t):
    return t if t.startswith(("<ul", "<ol")) else f"<p>{t}</p>"


def vorlagen_html():
    karten = "".join(
        f'<li><a href="{datei}?v=2" download><img src="{bild}?v=2" alt="{e(alt)}" width="420" height="594" loading="lazy">'
        f'<strong>{e(name)}</strong></a><span class="leise">{e(text)}</span></li>'
        for datei, bild, name, text, alt in VORLAGEN)
    hg = "".join(
        f'<li><a href="{datei}?v=2" download><img src="{bild}?v=2" alt="{e(alt)}" width="300" height="650" loading="lazy">'
        f'<strong>{e(name)}</strong></a></li>' for datei, bild, name, alt in HINTERGRUENDE)
    return (f'<h2>Zum Ausdrucken</h2><ul class="vorlagen">{karten}</ul>'
            f'<h2>Handy-Hintergründe</h2><p class="leise">Für den Sperrbildschirm, passend für iPhone und Android. '
            f'Neue Vorlagen findest du auch auf <a href="https://www.pinterest.com/walda_app/">Pinterest</a>. Antippen, Bild lange gedrückt halten und sichern, dann in den Einstellungen als Hintergrund wählen.</p>'
            f'<ul class="vorlagen hintergruende">{hg}</ul>')


def seite(s):
    teile = [kopf(s), '<main id="inhalt">\n<div class="huelle ratgeber">\n<article>\n']
    teile.append(f'<p class="pfad"><a href="../">Walda</a> › {e(s["kurz"])}</p>\n')
    teile.append(f'<h1>{e(s["h1"])}</h1>\n')
    teile.append(f'<p class="leise autorin">Von <a href="../presse/">Caroline Tomanik</a>, Entwicklerin aus Österreich · '
                 f'Stand: <time datetime="{STAND.isoformat()}">{MONATE[STAND.month - 1]} {STAND.year}</time></p>\n')
    teile.append(f'<p class="einstieg">{e(s["einstieg"])}</p>\n')
    if not s.get("check"):
        teile.append(f'<div class="vorbestellen-kurz"><p><strong>Jetzt vorbestellen.</strong> Walda kommt am 1. Januar 2027, kostenlos und ohne Werbung.</p>{STORE_KNOEPFE}</div>\n')
    if s.get("bild"):
        datei, alt, farbe = s["bild"]
        teile.append(f'<div class="buehne {farbe} ratgeber-bild"><img src="../bilder/{datei}" alt="{e(alt)}" width="480" height="860" loading="eager"></div>\n')
    if s.get("vorlagen"):
        teile.append(vorlagen_html())
    if s.get("check"):
        teile.append(check_html())
        teile.append(HILFE)
    for ueber, absaetze in s["abschnitte"]:
        teile.append(f'<h2>{e(ueber)}</h2>\n' + "\n".join(absatz(a) for a in absaetze) + "\n")
    teile.append('<h2>Häufige Fragen</h2>\n<div class="fragen">\n')
    for f, a in s["fragen"]:
        teile.append(f'<details><summary>{e(f)}</summary><p>{e(a)}</p></details>\n')
    teile.append('</div>\n')
    teile.append(f'<div class="ratgeber-schluss gruen-zart"><h2>Jetzt vorbestellen</h2><p>Kostenlos, ohne Werbung, ohne Konto. Am 1. Januar 2027 ist Walda auf deinem Handy.</p>{STORE_KNOEPFE}</div>\n')
    teile.append(f'<nav class="mehr-themen" aria-label="Mehr zu Walda"><h2>Mehr zu Walda</h2>{themen_liste(s["pfad"])}</nav>\n')
    teile.append('</article>\n</div>\n</main>\n')
    teile.append(fuss())
    return "".join(teile)


def sitemap():
    heute = datetime.date.today().isoformat()
    urls = [BASIS, BASIS + "presse/"] + [BASIS + s["pfad"] + "/" for s in SEITEN]
    zeilen = "".join(f"<url><loc>{u}</loc><lastmod>{heute}</lastmod></url>\n" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + zeilen + "</urlset>\n")


if __name__ == "__main__":
    for s in SEITEN:
        ordner = WURZEL / s["pfad"]
        ordner.mkdir(exist_ok=True)
        (ordner / "index.html").write_text(seite(s), encoding="utf-8")
        print("geschrieben:", ordner / "index.html")
    (WURZEL / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    css = WURZEL / "walda.css"
    alt = css.read_text(encoding="utf-8")
    anf, ende = "/* check-regeln: von walda_ratgeber.py erzeugt */", "/* check-regeln ende */"
    block = anf + "\n" + check_css() + "\n" + ende
    if anf in alt:
        alt = alt[:alt.index(anf)] + block + alt[alt.index(ende) + len(ende):]
    else:
        alt = alt.rstrip("\n") + "\n" + block + "\n"
    css.write_text(alt, encoding="utf-8")
    print("Startseiten-Liste:", themen_liste(praefix=""))
