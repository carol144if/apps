#!/usr/bin/env python3
"""Ratgeberseiten für Wortlupe und Zahlenlupe (Google und KI-Suche), dazu llms.txt und Sitemap-Einträge.

Jede Seite beantwortet eine echte Suchfrage im ersten Satz. Aufruf im Hauptordner:
    python3 _werkzeug/raetsel_pdf.py        (nur wenn sich die Rätsel ändern)
    python3 _werkzeug/raetsel_ratgeber.py
    python3 _werkzeug/lupe_seiten.py        (App-Seiten verlinken die Themen)
Neue Seite: in SEITEN eintragen, STAND anpassen, alle drei Skripte laufen lassen.
Kein Gesundheitsversprechen, keine fremden App-Namen. Was gratis ist und was den Kauf braucht, steht im App-Code
(wortlupe/lib/daten/spielstand.dart, zahlenlupe/lib/daten/spielstand.dart).
"""
import html
import json
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
DOMAIN = "https://lupenapps.com"
ERSCHIENEN = "2027-01-02"
STAND, STAND_TEXT = "2027-01-02", "Jänner 2027"
AUTORIN = {"@type": "Person", "name": "Caroline Tomanik", "jobTitle": "App-Entwicklerin", "url": DOMAIN + "/presse/",
           "address": {"@type": "PostalAddress", "addressCountry": "AT"}}
VERLAG = {"@type": "Organization", "@id": DOMAIN + "/#organisation", "name": "Lupen-Apps",
          "legalName": "Immografik e.U.", "url": DOMAIN + "/"}

APPS = {
    "wortlupe": dict(
        name="Wortlupe", thema="", genre="Wortsuche", play="https://play.google.com/store/apps/details?id=at.wortlupe.app",
        satz="Wortlupe ist die kostenlose App mit Wortsuchrätseln in großer Schrift, ohne Konto und ohne Zeitdruck.",
        schluss="Jeden Tag ein neues Suchsel in großer Schrift", wissen="Rätselwissen und Suchsel zum Ausdrucken",
        bild=("wortlupe-spiel.webp", "Wortlupe am Handy: Rätsel in großer Schrift, drei von fünf Wörtern gefunden und farbig markiert")),
    "zahlenlupe": dict(
        name="Zahlenlupe", thema="thema-zahlenlupe", genre="Sudoku", play="https://play.google.com/store/apps/details?id=at.zahlenlupe.app",
        satz="Zahlenlupe ist die kostenlose Sudoku-App mit großen Zahlen und großen Tasten, ohne Konto und ohne Zeitdruck.",
        schluss="Jeden Tag ein neues Sudoku mit großen Zahlen", wissen="Sudoku-Wissen und Rätsel zum Ausdrucken",
        bild=("zahlenlupe-spiel.webp", "Zahlenlupe am Handy: Sudoku mit großen Zahlen, darunter große Tasten 1 bis 9")),
}


def liste(*p, art="ul"):
    return f"<{art}>" + "".join(f"<li>{x}</li>" for x in p) + f"</{art}>"


SEITEN = [
    # ------------------------------------------------------------------ Wortlupe
    dict(
        app="wortlupe", pfad="suchsel-zum-ausdrucken", kurz="Suchsel zum Ausdrucken, große Schrift",
        titel="Suchsel zum Ausdrucken: große Schrift, gratis PDF",
        beschreibung="6 Suchsel in großer Schrift zum Ausdrucken: gratis PDF mit Lösungen, von leicht bis knifflig. Ohne Anmeldung, ein Rätsel je A4-Seite.",
        h1="Suchsel zum Ausdrucken in großer Schrift",
        einstieg="Hier laden Sie 6 Suchsel in großer Schrift als PDF, kostenlos und ohne Anmeldung. Auf jeder A4-Seite steht ein Rätsel mit 9 versteckten Wörtern. Die Lösungen finden Sie auf der letzten Seite.",
        pdf=("suchsel-grosse-schrift.pdf", "6 Suchsel laden (PDF, 7 Seiten)"),
        blaetter=[("suchsel-grosse-schrift-1.webp", "Suchsel „Im Garten“ in großer Schrift, leicht, mit 9 Wörtern zum Abhaken"),
                  ("suchsel-grosse-schrift-4.webp", "Suchsel „Vögel“ in großer Schrift, mittel, mit 9 Wörtern zum Abhaken")],
        abschnitte=[
            ("Diese Rätsel sind dabei", [liste(
                "<strong>Leicht:</strong> Im Garten und Kaffeehaus. Die Wörter stehen waagrecht oder senkrecht.",
                "<strong>Mittel:</strong> In der Küche und Vögel. Manche Wörter stehen auch schräg.",
                "<strong>Knifflig:</strong> Am Herd und Gartenjahr. Die Wörter stehen in alle Richtungen, auch rückwärts.")]),
            ("So drucken Sie das PDF", [liste(
                "Tippen Sie oben auf den Knopf. Das PDF öffnet sich.",
                "Wählen Sie im Menü „Drucken“.",
                "Stellen Sie das Papier auf A4 und „An Seite anpassen“.",
                "Möchten Sie nur ein Rätsel? Geben Sie bei „Seiten“ die Nummer ein, zum Beispiel 4.", art="ol"),
                "Die Rätsel sind schwarz auf weiß gut lesbar. Sie brauchen keinen Farbdrucker."]),
            ("Für wen passen die Blätter?", [
                "Für alle, die gern auf Papier rätseln: am Küchentisch, im Zug oder in der Runde mit Freunden. Sie dürfen die Blätter auch für Ihre Gruppe ausdrucken, zum Beispiel im Verein, in der Bücherei, in der Tagesbetreuung oder im Pflegeheim. Bitte nicht verkaufen oder verändern."]),
        ],
        fragen=[
            ("Kosten die Suchsel etwas?", "Nein. Das PDF mit 6 Suchseln ist gratis. Sie müssen sich nicht anmelden und keine E-Mail-Adresse angeben."),
            ("Wie groß ist die Schrift?", "Jedes Rätsel füllt eine ganze A4-Seite. Die Buchstaben im Gitter sind 7 bis 8 Millimeter hoch."),
            ("Darf ich die Rätsel für eine Gruppe kopieren?", "Ja. Für Gruppen, Vereine, Büchereien und Pflegeheime dürfen Sie die Blätter kostenlos ausdrucken und kopieren. Verkaufen oder verändern dürfen Sie sie nicht."),
        ]),
    dict(
        app="wortlupe", pfad="suchsel-winter", kurz="Winter-Suchsel zum Ausdrucken",
        titel="Winter-Suchsel zum Ausdrucken: große Schrift, gratis",
        beschreibung="3 Winter-Suchsel in großer Schrift zum Ausdrucken: Winterzeit, Wintersport und Draußen im Schnee. Gratis PDF mit Lösungen, ohne Anmeldung.",
        h1="Winter-Suchsel zum Ausdrucken",
        einstieg="Hier laden Sie 3 Winter-Suchsel in großer Schrift als PDF, kostenlos und ohne Anmeldung. Die Themen sind Winterzeit, Wintersport und Draußen im Schnee. Die Lösungen stehen auf der letzten Seite.",
        pdf=("suchsel-winter.pdf", "3 Winter-Suchsel laden (PDF, 4 Seiten)"),
        blaetter=[("suchsel-winter-1.webp", "Suchsel „Winterzeit“ in großer Schrift, leicht, mit 9 Winterwörtern zum Abhaken"),
                  ("suchsel-winter-2.webp", "Suchsel „Wintersport“ in großer Schrift, mittel, mit 9 Wörtern zum Abhaken")],
        abschnitte=[
            ("Diese Winterwörter sind versteckt", [liste(
                "<strong>Winterzeit (leicht):</strong> zum Beispiel Schnee, Punsch, Kamin und Mütze.",
                "<strong>Wintersport (mittel):</strong> zum Beispiel Rodel, Loipe, Slalom und Curling.",
                "<strong>Draußen im Schnee (knifflig):</strong> zum Beispiel Schneemann, Eiszapfen, Raufrost und Iglu.")]),
            ("Ideen für einen Rätselnachmittag", [liste(
                "<strong>Zu zweit:</strong> Ein Blatt, zwei Stifte in verschiedenen Farben. Jeder markiert, was er findet.",
                "<strong>In der Runde:</strong> Alle bekommen dasselbe Blatt. Wer ein Wort findet, erzählt eine kleine Wintererinnerung dazu.",
                "<strong>Mit Enkelkindern:</strong> Mit „Winterzeit“ anfangen. Dort stehen die Wörter nur waagrecht und senkrecht.")]),
            ("Noch mehr Rätsel", [
                'Weitere Themen wie Garten, Kaffeehaus und Vögel finden Sie bei den <a href="../suchsel-zum-ausdrucken/">Suchseln zum Ausdrucken in großer Schrift</a>.']),
        ],
        fragen=[
            ("Sind die Winter-Suchsel kostenlos?", "Ja. Sie laden das PDF gratis und ohne Anmeldung."),
            ("Sind Lösungen dabei?", "Ja. Auf der letzten Seite des PDFs sind alle Wörter im Gitter markiert."),
            ("Passen die Rätsel für Kinder?", "„Winterzeit“ passt für Kinder, die schon gut lesen. Die Wörter sind kurz und stehen nur waagrecht oder senkrecht."),
        ]),
    dict(
        app="wortlupe", pfad="was-ist-ein-suchsel", kurz="Was ist ein Suchsel?",
        titel="Was ist ein Suchsel? Einfach erklärt | Wortlupe",
        beschreibung="Ein Suchsel ist ein Buchstabenfeld, in dem Wörter versteckt sind. So funktioniert es, andere Namen wie Buchstabensalat und Wortgitter, mit Beispiel.",
        h1="Was ist ein Suchsel?",
        einstieg="Ein Suchsel ist ein Rätsel aus einem Feld voller Buchstaben, in dem Wörter versteckt sind. Ihre Aufgabe ist, diese Wörter zu finden und zu markieren. Je nach Rätsel stehen sie waagrecht, senkrecht, schräg oder sogar rückwärts.",
        abschnitte=[
            ("Ein Rätsel, viele Namen", [
                "„Suchsel“ verbindet die Wörter suchen und Rätsel. Gemeint ist dasselbe wie bei diesen Namen:",
                liste("Wortsuchrätsel oder Wortsuche", "Buchstabensalat", "Wortgitter oder Gitterrätsel", "Word Search auf Englisch")]),
            ("So lösen Sie ein Suchsel", [liste(
                "Lesen Sie das Thema und die Wortliste.",
                "Nehmen Sie ein Wort und suchen Sie seinen ersten Buchstaben im Feld.",
                "Schauen Sie rundherum, ob der zweite Buchstabe daneben steht.",
                "Wort gefunden? Markieren Sie es und haken Sie es in der Liste ab.", art="ol"),
                'Mehr Kniffe stehen auf der Seite <a href="../suchsel-tipps/">Suchsel lösen: 7 Tipps</a>.']),
            ("Was macht ein Suchsel leicht oder schwer?", [liste(
                "<strong>Richtung:</strong> Waagrecht und senkrecht ist leicht. Schräg und rückwärts ist schwerer.",
                "<strong>Größe:</strong> Je größer das Feld, desto länger die Suche.",
                "<strong>Wortliste:</strong> Ohne Liste kennen Sie nur das Thema. Das ist am kniffligsten."),
                "In der App Wortlupe wählen Sie zwischen Leicht, Mittel und Knifflig."]),
        ],
        fragen=[
            ("Was ist der Unterschied zwischen Suchsel und Kreuzworträtsel?", "Beim Suchsel stehen die Wörter schon im Feld, Sie müssen sie nur finden. Beim Kreuzworträtsel erraten Sie die Wörter und schreiben sie selbst hinein."),
            ("Ist ein Suchsel dasselbe wie ein Buchstabensalat?", "Ja, meist ist dasselbe gemeint: ein Feld voller Buchstaben mit versteckten Wörtern. Manchmal heißt auch ein Wort mit vertauschten Buchstaben Buchstabensalat."),
            ("Wo bekomme ich Suchsel in großer Schrift?", "Auf lupenapps.com gibt es Suchsel in großer Schrift gratis zum Ausdrucken. Die kostenlose App Wortlupe bringt jeden Tag ein neues."),
        ]),
    dict(
        app="wortlupe", pfad="suchsel-tipps", kurz="Suchsel lösen: 7 Tipps",
        titel="Suchsel lösen: 7 Tipps für versteckte Wörter | Wortlupe",
        beschreibung="Wörter im Suchsel schneller finden: 7 einfache Tipps, von seltenen Buchstaben bis zum Suchen Zeile für Zeile. Für Papier und App.",
        h1="Suchsel lösen: 7 Tipps, mit denen Sie Wörter leichter finden",
        einstieg="Am leichtesten finden Sie Wörter im Suchsel über seltene Buchstaben wie Z, K, P, V oder Ü. Davon stehen nur wenige im Feld, und von dort schauen Sie in alle Richtungen. Kommen Sie so nicht weiter, gehen Sie das Feld Zeile für Zeile durch.",
        abschnitte=[
            ("7 Tipps für die Wortsuche", [liste(
                "<strong>Seltene Buchstaben zuerst.</strong> Ein Z oder Ü fällt viel schneller auf als ein E oder N.",
                "<strong>Auf Paare achten.</strong> CH, SCH, CK, ST oder doppelte Buchstaben wie LL und TT erkennt man gut.",
                "<strong>Mit langen Wörtern beginnen.</strong> Sie brauchen viel Platz, darum gibt es für sie nur wenige Stellen.",
                "<strong>Zeile für Zeile suchen.</strong> Fahren Sie mit dem Finger oder einem Lineal das Feld entlang, danach die Spalten.",
                "<strong>Auch von hinten lesen.</strong> In kniffligen Rätseln stehen Wörter rückwärts. Merken Sie sich dafür die letzten zwei Buchstaben.",
                "<strong>Gefundene Wörter abhaken.</strong> So bleibt die Liste kurz und übersichtlich.",
                "<strong>Kurz wegschauen.</strong> Nach einer Pause springt ein Wort oft sofort ins Auge.", art="ol")]),
            ("Mit gutem Licht geht es leichter", [
                "Rätseln soll angenehm sein. Helles Licht von der Seite, große Buchstaben und ein starker Kontrast helfen dabei. Auf Papier sind Hefte in großer Schrift bequem, am Handy eine App mit einstellbarer Schriftgröße."]),
            ("Wenn ein Wort nicht auftauchen will", [
                "In der App Wortlupe tippen Sie auf „Tipp“, dann hilft sie Ihnen weiter. Auf Papier bitten Sie jemanden, nur den ersten Buchstaben zu zeigen. Dann bleibt der Spaß am Finden."]),
        ],
        fragen=[
            ("In welche Richtungen stehen Wörter im Suchsel?", "In leichten Rätseln waagrecht und senkrecht. In mittleren kommen schräge Wörter dazu, in schweren auch Wörter, die rückwärts laufen."),
            ("Darf sich ein Buchstabe auf zwei Wörter verteilen?", "Ja. Wörter dürfen sich kreuzen und dann einen Buchstaben gemeinsam haben."),
            ("Mit welchem Wort fange ich am besten an?", "Mit einem langen Wort oder einem mit seltenen Buchstaben, zum Beispiel Zwiebel oder Kürbis."),
        ]),
    dict(
        app="wortlupe", pfad="gute-wortsuche-app", kurz="Woran Sie eine gute Wortsuche-App erkennen",
        titel="Gute Wortsuche-App erkennen: 7 Punkte | Wortlupe",
        beschreibung="Woran Sie eine gute Wortsuche-App erkennen: Schriftgröße, Bedienung, Werbung, Kosten und Datenschutz. 7 Punkte zum Prüfen vor dem Laden.",
        h1="Woran Sie eine gute Wortsuche-App erkennen",
        einstieg="Eine gute Wortsuche-App hat große, einstellbare Buchstaben, lässt sich mit einfachem Antippen bedienen und setzt Sie nicht unter Zeitdruck. Sie sagt offen, was gratis ist und was Geld kostet. Ein Konto brauchen Sie dafür nicht.",
        bild=True,
        abschnitte=[
            ("7 Punkte zum Prüfen", [liste(
                "<strong>Schrift:</strong> Können Sie die Buchstaben größer stellen? Folgt die App der Schriftgröße Ihres Handys?",
                "<strong>Bedienung:</strong> Genügt Antippen, oder müssen Sie genau über das Feld wischen?",
                "<strong>Ruhe:</strong> Gibt es einen Modus ohne Uhr und ohne blinkende Effekte?",
                "<strong>Sprache:</strong> Sind die Wörter wirklich deutsch und nicht nur übersetzt?",
                "<strong>Werbung:</strong> Kommt sie erst nach dem Rätsel oder mittendrin?",
                "<strong>Kosten:</strong> Zahlen Sie einmal oder jeden Monat? Steht der Preis klar da?",
                "<strong>Daten:</strong> Geht es ohne Konto? Gibt es eine verständliche Datenschutzerklärung?", art="ol")]),
            ("So erfüllt Wortlupe diese Punkte", [liste(
                "Drei Schriftgrößen: Groß, Sehr groß und Riesig. Dazu folgt die App der Schriftgröße Ihres Handys.",
                "Ersten Buchstaben antippen, dann den letzten. Wischen müssen Sie nicht.",
                "Keine Uhr, keine Rangliste. Heller und dunkler Modus.",
                "Deutsche Wörter, passend für Österreich, Deutschland oder die Schweiz.",
                "Werbung erscheint nie mitten im Rätsel.",
                "Kostenlos mit Werbung. Ohne Werbung kostet es einmalig 5,99 €, kein Abo.",
                "Kein Konto, keine Anmeldung. Ihr Spielstand bleibt auf Ihrem Handy.")]),
        ],
        fragen=[
            ("Gibt es eine kostenlose Wortsuche-App in großer Schrift?", "Ja. Wortlupe ist kostenlos und hat drei Schriftgrößen bis Riesig. Sie bekommen sie für Android bei Google Play."),
            ("Kann ich eine Wortsuche ohne Internet spielen?", "In Wortlupe geht das mit dem einmaligen Kauf „Ohne Werbung“. Die Gratis-Version braucht für ein neues Rätsel kurz Internet. Ganz ohne Gerät geht es mit den Suchseln zum Ausdrucken."),
            ("Muss ich mich für Wortlupe anmelden?", "Nein. Sie öffnen die App und rätseln los."),
        ]),
    # ------------------------------------------------------------------ Zahlenlupe
    dict(
        app="zahlenlupe", pfad="sudoku-zum-ausdrucken", kurz="Sudoku zum Ausdrucken, große Zahlen",
        titel="Sudoku zum Ausdrucken: große Zahlen, gratis PDF",
        beschreibung="6 Sudokus mit großen Zahlen zum Ausdrucken: gratis PDF mit Lösungen, leicht, mittel und knifflig. Ohne Anmeldung, ein Sudoku je A4-Seite.",
        h1="Sudoku zum Ausdrucken mit großen Zahlen",
        einstieg="Hier laden Sie 6 Sudokus mit großen Zahlen als PDF, kostenlos und ohne Anmeldung. Auf jeder A4-Seite steht ein Sudoku: zwei leichte, zwei mittlere und zwei knifflige. Die Lösungen finden Sie auf der letzten Seite.",
        pdf=("sudoku-grosse-zahlen.pdf", "6 Sudokus laden (PDF, 7 Seiten)"),
        blaetter=[("sudoku-grosse-zahlen-1.webp", "Leichtes Sudoku mit großen Zahlen, füllt eine ganze A4-Seite"),
                  ("sudoku-grosse-zahlen-5.webp", "Kniffliges Sudoku mit großen Zahlen, füllt eine ganze A4-Seite")],
        abschnitte=[
            ("Diese Sudokus sind dabei", [liste(
                "<strong>Sudoku 1 und 2, leicht:</strong> Rund 40 Zahlen sind schon da. Gut zum Anfangen.",
                "<strong>Sudoku 3 und 4, mittel:</strong> Rund 33 Zahlen sind schon da.",
                "<strong>Sudoku 5 und 6, knifflig:</strong> 28 Zahlen sind schon da."),
                "Jedes Sudoku hat genau eine Lösung. Raten müssen Sie nie, alle 6 lassen sich Schritt für Schritt lösen."]),
            ("So drucken Sie das PDF", [liste(
                "Tippen Sie oben auf den Knopf. Das PDF öffnet sich.",
                "Wählen Sie im Menü „Drucken“.",
                "Stellen Sie das Papier auf A4 und „An Seite anpassen“.",
                "Möchten Sie nur ein Sudoku? Geben Sie bei „Seiten“ die Nummer ein, zum Beispiel 3.", art="ol"),
                "Unter jedem Sudoku ist Platz für Notizen."]),
            ("Neu bei Sudoku?", [
                'Die Regeln sind schnell erklärt: <a href="../sudoku-regeln/">So geht Sudoku</a>. Danach helfen die <a href="../sudoku-tipps/">Sudoku-Tipps für Anfänger</a>.',
                "Sie dürfen die Blätter kostenlos für Ihre Gruppe ausdrucken, zum Beispiel im Verein, in der Bücherei oder im Pflegeheim. Bitte nicht verkaufen oder verändern."]),
        ],
        fragen=[
            ("Kosten die Sudokus etwas?", "Nein. Das PDF mit 6 Sudokus ist gratis. Sie müssen sich nicht anmelden und keine E-Mail-Adresse angeben."),
            ("Sind die Lösungen dabei?", "Ja. Die Lösungen aller 6 Sudokus stehen auf der letzten Seite."),
            ("Wie groß sind die Zahlen?", "Jedes Sudoku ist fast so breit wie das A4-Blatt. Jedes Feld misst fast 2 Zentimeter, da haben auch eigene Notizen Platz."),
        ]),
    dict(
        app="zahlenlupe", pfad="sudoku-regeln", kurz="So geht Sudoku: die Regeln",
        titel="So geht Sudoku: Regeln einfach erklärt | Zahlenlupe",
        beschreibung="Die Sudoku-Regeln in einfachen Worten: In jeder Zeile, jeder Spalte und jedem Block steht jede Zahl von 1 bis 9 genau einmal. Mit Anleitung für den Anfang.",
        h1="So geht Sudoku: die Regeln einfach erklärt",
        einstieg="Beim Sudoku füllen Sie ein Feld aus 9 mal 9 Kästchen mit den Zahlen 1 bis 9. In jeder Zeile, in jeder Spalte und in jedem der neun Blöcke darf jede Zahl nur einmal stehen. Rechnen müssen Sie dabei nicht.",
        bild=True,
        abschnitte=[
            ("Die drei Regeln", [liste(
                "<strong>Zeile:</strong> Von links nach rechts steht jede Zahl von 1 bis 9 genau einmal.",
                "<strong>Spalte:</strong> Von oben nach unten steht jede Zahl von 1 bis 9 genau einmal.",
                "<strong>Block:</strong> In jedem dick umrandeten Block aus 3 mal 3 Kästchen steht jede Zahl genau einmal.", art="ol"),
                "Einige Zahlen sind vorgegeben. Diese ändern Sie nicht."]),
            ("Ihr erstes Sudoku, Schritt für Schritt", [liste(
                "Suchen Sie eine Zeile, eine Spalte oder einen Block, in dem schon viele Zahlen stehen.",
                "Schauen Sie, welche Zahlen dort noch fehlen.",
                "Prüfen Sie für ein leeres Kästchen: Welche der fehlenden Zahlen steht weder in der Zeile noch in der Spalte noch im Block?",
                "Bleibt nur eine Zahl übrig, tragen Sie sie ein.",
                "Mit jeder neuen Zahl wird es leichter. Machen Sie so weiter, bis alles voll ist.", art="ol")]),
            ("Was bedeuten leicht, mittel und knifflig?", [
                "Meist kommt es darauf an, wie viele Zahlen vorgegeben sind und welche Kniffe Sie brauchen. In leichten Sudokus steht schon fast die Hälfte da. Fangen Sie ruhig leicht an.",
                'Zum Üben gibt es <a href="../sudoku-zum-ausdrucken/">Sudokus mit großen Zahlen zum Ausdrucken</a>.']),
        ],
        fragen=[
            ("Muss ich für Sudoku gut rechnen können?", "Nein. Sie rechnen gar nicht. Die Zahlen sind nur Zeichen, die Sie richtig verteilen."),
            ("Hat jedes Sudoku nur eine Lösung?", "Ein richtig gemachtes Sudoku hat genau eine Lösung."),
            ("Was mache ich, wenn ich einen Fehler finde?", "Schauen Sie, welche Zahl doppelt vorkommt, und gehen Sie ein paar Schritte zurück. In der App Zahlenlupe nehmen Sie Züge mit „Zurück“ wieder weg."),
        ]),
    dict(
        app="zahlenlupe", pfad="sudoku-tipps", kurz="Sudoku-Tipps für Anfänger",
        titel="Sudoku-Tipps für Anfänger: 6 einfache Kniffe | Zahlenlupe",
        beschreibung="Sudoku leichter lösen: 6 einfache Tipps für Anfänger, von der häufigsten Zahl bis zu kleinen Notizen. Ohne Raten und ohne Fachwörter.",
        h1="Sudoku-Tipps für Anfänger: 6 einfache Kniffe",
        einstieg="Der wichtigste Sudoku-Tipp: Beginnen Sie mit der Zahl, die am öftesten vorgegeben ist. Für sie bleiben nur wenige Plätze übrig, und Sie finden schnell die ersten richtigen Kästchen. Raten brauchen Sie bei einem guten Sudoku nicht.",
        abschnitte=[
            ("6 Kniffe, die fast immer helfen", [liste(
                "<strong>Häufige Zahlen zuerst.</strong> Steht die 7 schon sechsmal da, fehlen nur noch drei. Suchen Sie diese Plätze.",
                "<strong>Volle Reihen fertig machen.</strong> Fehlen in einer Zeile nur eine oder zwei Zahlen, sind Sie schnell am Ziel.",
                "<strong>Linien ziehen.</strong> Steht eine 5 in einer Zeile, darf in dieser Zeile keine zweite stehen. Denken Sie sich eine Linie durch die ganze Zeile. Dasselbe gilt für Spalten.",
                "<strong>Block für Block schauen.</strong> Wo im Block kann die 5 noch stehen? Bleibt nur ein Kästchen, gehört sie dorthin.",
                "<strong>Kleine Notizen machen.</strong> Passen zwei Zahlen in ein Kästchen, schreiben Sie beide klein hinein.",
                "<strong>Nach jeder Zahl neu schauen.</strong> Eine neue Zahl macht oft gleich das nächste Kästchen klar.", art="ol")]),
            ("Ein kleines Beispiel", [
                "In einem Block fehlen nur noch die 2 und die 8, und zwei Kästchen sind leer. In der Zeile des oberen Kästchens steht schon eine 8. Also gehört oben die 2 hin und unten die 8."]),
            ("Wenn es nicht weitergeht", [
                "Legen Sie das Sudoku kurz weg und schauen Sie später mit frischem Blick darauf. In der App Zahlenlupe zeigt die Hilfe zuerst, wo Sie hinschauen sollen. Dann zeigt sie das Kästchen und erklärt, warum genau diese Zahl passt."]),
        ],
        fragen=[
            ("Soll ich beim Sudoku raten?", "Besser nicht. Ein falsch geratenes Kästchen fällt oft erst viel später auf. Machen Sie lieber Notizen, bis eine Zahl sicher ist."),
            ("Mit welcher Zahl fange ich an?", "Mit der Zahl, die am öftesten schon im Feld steht. Für sie gibt es nur noch wenige freie Plätze."),
            ("Wie lange dauert ein Sudoku?", "Das ist ganz verschieden. Nehmen Sie sich so viel Zeit, wie Sie möchten."),
        ]),
    dict(
        app="zahlenlupe", pfad="gute-sudoku-app", kurz="Woran Sie eine gute Sudoku-App erkennen",
        titel="Gute Sudoku-App erkennen: 7 Punkte | Zahlenlupe",
        beschreibung="Woran Sie eine gute Sudoku-App erkennen: große Zahlen, große Tasten, verständliche Hilfe, faire Kosten. 7 Punkte zum Prüfen vor dem Laden.",
        h1="Woran Sie eine gute Sudoku-App erkennen",
        einstieg="Eine gute Sudoku-App hat große Zahlen, große Tasten und eine Hilfe, die erklärt, warum eine Zahl passt. Sie lässt Ihnen so viel Zeit, wie Sie möchten. Und sie sagt offen, was gratis ist und was Geld kostet.",
        bild=True,
        abschnitte=[
            ("7 Punkte zum Prüfen", [liste(
                "<strong>Zahlen:</strong> Können Sie alles ohne Anstrengung lesen? Lässt sich die Schrift größer stellen?",
                "<strong>Tasten:</strong> Treffen Sie jede Zahl beim ersten Mal?",
                "<strong>Hilfe:</strong> Erklärt die App den nächsten Schritt, oder trägt sie nur eine Zahl ein?",
                "<strong>Ruhe:</strong> Können Sie ohne Zeitlimit und ohne Rangliste spielen?",
                "<strong>Werbung:</strong> Kommt sie erst nach dem Rätsel oder mittendrin?",
                "<strong>Kosten:</strong> Zahlen Sie einmal oder jeden Monat? Steht der Preis klar da?",
                "<strong>Daten:</strong> Geht es ohne Konto? Gibt es eine verständliche Datenschutzerklärung?", art="ol")]),
            ("So erfüllt Zahlenlupe diese Punkte", [liste(
                "Große Ziffern und drei Schriftgrößen bis Riesig.",
                "Breite Zifferntasten. Darunter steht, wie oft jede Zahl noch fehlt.",
                "Die Hilfe führt in drei Schritten zum passenden Kästchen und erklärt warum.",
                "Kein Zeitlimit, keine Rangliste. Heller und dunkler Modus.",
                "Werbung erscheint nie mitten im Rätsel.",
                "Kostenlos mit Werbung. Ohne Werbung kostet es einmalig 5,99 €, kein Abo.",
                "Kein Konto, keine Anmeldung. Ihr Spielstand bleibt auf Ihrem Gerät.")]),
        ],
        fragen=[
            ("Gibt es eine kostenlose Sudoku-App mit großen Zahlen?", "Ja. Zahlenlupe ist kostenlos und hat große Zahlen und große Tasten. Sie bekommen sie für Android bei Google Play."),
            ("Kann ich Sudoku ohne Internet spielen?", "In Zahlenlupe geht das mit dem einmaligen Kauf „Ohne Werbung“. Die Gratis-Version braucht für ein neues Rätsel kurz Internet. Ganz ohne Gerät geht es mit den Sudokus zum Ausdrucken."),
            ("Wie viele Sudokus gibt es in Zahlenlupe gratis?", "Jeden Tag ein Tagesrätsel und ein freies Sudoku in Ihrer Wunschstufe. Mit dem einmaligen Kauf sind es unbegrenzt viele."),
        ]),
]


def themen_liste(app, ohne=None, praefix=""):
    return '<ul class="themen">' + "".join(
        f'<li><a href="{praefix}{s["pfad"]}/">{html.escape(s["kurz"])}</a></li>'
        for s in SEITEN if s["app"] == app and s["pfad"] != ohne) + "</ul>"


def abzeichen(a):
    return (f'<div class="btns"><a class="abzeichen" href="{a["play"]}"><img src="../../bilder/store/google-play-de.png" '
            f'alt="{a["name"]} bei Google Play" width="202" height="60"></a></div>')


def ld_block(daten):
    return '<script type="application/ld+json">' + json.dumps(daten, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def seite(s):
    a, e = APPS[s["app"]], html.escape
    start, url = f"{DOMAIN}/{s['app']}/", f"{DOMAIN}/{s['app']}/{s['pfad']}/"
    bild = url + s["blaetter"][0][0] if "blaetter" in s else start + "symbol.png"
    app_ld = {"@type": "MobileApplication", "name": a["name"], "url": start, "operatingSystem": "Android",
              "applicationCategory": "GameApplication", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}
    web = {"@context": "https://schema.org", "@type": "WebPage", "name": s["h1"], "description": s["beschreibung"], "url": url,
           "image": bild, "inLanguage": "de", "datePublished": ERSCHIENEN, "dateModified": STAND,
           "author": AUTORIN, "publisher": VERLAG, "about": app_ld}
    if "pdf" in s:
        web["mainEntity"] = {"@type": "CreativeWork", "name": s["h1"], "url": url + s["pdf"][0], "encodingFormat": "application/pdf",
                             "isAccessibleForFree": True, "inLanguage": "de"}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": t}} for f, t in s["fragen"]]}
    pfad_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": a["name"], "item": start},
        {"@type": "ListItem", "position": 2, "name": s["kurz"], "item": url}]}
    t = []
    if "pdf" in s:
        datei, text = s["pdf"]
        t.append(f'<p class="btns"><a class="btn" href="{datei}">{e(text)}</a></p>')
        t.append('<div class="blaetter">' + "".join(
            f'<a href="{datei}"><img src="{b}" alt="{e(alt)}" width="620" height="877"></a>' for b, alt in s["blaetter"]) + "</div>")
    else:
        t.append(f'<p class="bald">{a["satz"]} <a href="../">{a["name"]} ansehen</a></p>')
    if s.get("bild"):
        b, alt = a["bild"]
        t.append('<div class="buehne artikel-bild"><div class="geraet"><div class="geraet-rand"><span class="insel" aria-hidden="true"></span>'
                 f'<img src="../../bilder/handy/{b}" alt="{e(alt)}" width="900" height="2116"></div></div></div>')
    for ueber, absaetze in s["abschnitte"]:
        t.append(f"<h2>{e(ueber)}</h2>")
        t += [x if x.startswith(("<ul", "<ol")) else f"<p>{x}</p>" for x in absaetze]
    fragen = "".join(f"<details><summary>{e(f)}</summary><p>{e(x)}</p></details>\n" for f, x in s["fragen"])
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{e(s['titel'])}</title>
<meta name="description" content="{e(s['beschreibung'])}">
<meta name="theme-color" content="#FBF8F2">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Lupen-Apps">
<meta property="og:locale" content="de_AT">
<meta property="og:title" content="{e(s['titel'])}">
<meta property="og:description" content="{e(s['beschreibung'])}">
<meta property="og:image" content="{bild}">
<meta property="og:url" content="{url}">
{ld_block(web)}
{ld_block(faq)}
{ld_block(pfad_ld)}
<link rel="icon" href="../symbol.png" type="image/png">
<link rel="apple-touch-icon" href="../symbol.png">
<link rel="stylesheet" href="../../lupe-seite.css?v=7">
</head>
<body class="{a['thema']}">
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="wrap">
<header class="top">
 <img src="../symbol.png" alt="" width="48" height="48">
 <b>{a['name']}</b>
 <nav aria-label="Seiten-Navigation"><a href="../">Zur App</a><a href="../#wissen">Mehr Themen</a><a href="../../index.html">Alle Apps</a></nav>
</header>
<main id="inhalt" class="artikel">
<p class="pfad"><a href="../">{a['name']}</a> › {e(s['kurz'])}</p>
<h1>{e(s['h1'])}</h1>
<p class="autorin">Von Caroline Tomanik, Entwicklerin aus Österreich · Stand: <time datetime="{STAND}">{STAND_TEXT}</time></p>
<p class="einstieg">{e(s['einstieg'])}</p>
{chr(10).join(t)}
<section class="faq" aria-labelledby="fragen-titel"><h2 id="fragen-titel">Häufige Fragen</h2>
{fragen}</section>
<div class="schluss"><h2>{a['schluss']}</h2>
<p>{a['satz']} Gemacht in Österreich.</p>
{abzeichen(a)}</div>
<nav class="mehr-themen" aria-label="Mehr Themen"><h2>Mehr zum Thema</h2>{themen_liste(s['app'], s['pfad'], '../')}</nav>
</main>
</div>
<footer><div class="wrap">
 <span>© 2027 {a['name']} · Lupen-Apps, gemacht in Österreich</span>
 <nav aria-label="Fußzeile"><a href="../../index.html">Alle Apps</a><a href="../datenschutz.html">Datenschutz</a><a href="../../impressum.html">Impressum</a><a href="../../barrierefreiheit.html">Barrierefreiheit</a></nav>
</div></footer>
</body>
</html>
"""


FAKTEN = {
    "wortlupe": ("""# Wortlupe

> Wortlupe ist eine kostenlose App mit Wortsuchrätseln (Suchsel, Buchstabensalat) in großer Schrift auf Deutsch. Sie ist vor allem für Menschen ab 50 gemacht und für alle, die in Ruhe und gut lesbar rätseln möchten. Entwickelt wird sie von Caroline Tomanik (Lupen-Apps, Immografik e.U.) in Österreich.

## Fakten
- Art: Wortsuche, jeden Tag ein neues Rätsel zu einem Thema
- Plattform: Android-Handys und Android-Tablets, bei Google Play. Die Fassung für iPhone und iPad ist in Vorbereitung (Stand: Jänner 2027).
- Sprache: Deutsch, mit Wörtern für Österreich, Deutschland oder die Schweiz
- Preis: kostenlos mit Werbung. Einmaliger Kauf „Ohne Werbung“ um 5,99 €, kein Abo.
- Mit dem Kauf: unbegrenzt viele Rätsel, frühere Tagesrätsel und Spielen ohne Internet
- Schrift: drei Größen (Groß, Sehr groß, Riesig), folgt zusätzlich der Schriftgröße des Handys
- Bedienung: ersten und letzten Buchstaben antippen, kein Wischen nötig
- Stufen: Leicht (waagrecht und senkrecht), Mittel (auch schräg), Knifflig (auch rückwärts)
- Kein Zeitdruck, keine Rangliste, heller und dunkler Modus, für TalkBack beschriftet
- Kein Konto, keine Anmeldung. Der Spielstand bleibt auf dem Handy.
- Wortlupe gibt es auch als Rätselbuch (Taschenbuch bei Amazon).
"""),
    "zahlenlupe": ("""# Zahlenlupe

> Zahlenlupe ist eine kostenlose Sudoku-App mit großen Zahlen und großen Tasten auf Deutsch. Sie ist vor allem für Menschen ab 50 gemacht und für alle, die in Ruhe und gut lesbar rätseln möchten. Entwickelt wird sie von Caroline Tomanik (Lupen-Apps, Immografik e.U.) in Österreich.

## Fakten
- Art: Sudoku 9 mal 9, jeden Tag ein neues Tagesrätsel
- Plattform: Android-Handys und Android-Tablets, bei Google Play. Die Fassung für iPhone und iPad ist in Vorbereitung (Stand: Jänner 2027).
- Sprache: Deutsch
- Preis: kostenlos mit Werbung. Einmaliger Kauf „Ohne Werbung“ um 5,99 €, kein Abo.
- Gratis: jeden Tag das Tagesrätsel und ein freies Sudoku in der Wunschstufe
- Mit dem Kauf: unbegrenzt viele Sudokus, frühere Tagesrätsel und Spielen ohne Internet
- Stufen: Leicht, Mittel, Knifflig
- Hilfe in drei Schritten, die erklärt, warum eine Zahl passt
- Drei Schriftgrößen bis Riesig, heller und dunkler Modus, für TalkBack beschriftet
- Kein Zeitdruck, keine Rangliste
- Kein Konto, keine Anmeldung. Der Spielstand bleibt auf dem Gerät.
"""),
}


def llms(app):
    a = APPS[app]
    return (FAKTEN[app] + "\n## Wichtige Seiten\n" + f"- [{a['name']}]({DOMAIN}/{app}/): App-Seite mit Funktionen, Preis und Fragen\n"
            + "".join(f"- [{s['h1']}]({DOMAIN}/{app}/{s['pfad']}/): {s['beschreibung']}\n" for s in SEITEN if s["app"] == app)
            + f"- [Hilfe]({DOMAIN}/{app}/hilfe)\n- [Datenschutz]({DOMAIN}/{app}/datenschutz)\n\n## Laden\n- [Google Play]({a['play']})\n")


def sitemap():
    """Trägt nur die eigenen Seiten ein bzw. aktualisiert ihr Datum. Andere Einträge bleiben unberührt."""
    datei = WURZEL / "sitemap.xml"
    t = datei.read_text(encoding="utf-8")
    urls = [f"{DOMAIN}/{s['app']}/{s['pfad']}/" for s in SEITEN]
    for u in urls + [f"{DOMAIN}/wortlupe/", f"{DOMAIN}/zahlenlupe/"]:
        t = re.sub(rf"<url><loc>{re.escape(u)}</loc>.*?</url>\n", "", t)
        t = t.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{STAND}</lastmod><priority>0.9</priority></url>\n</urlset>")
    datei.write_text(t, encoding="utf-8")


if __name__ == "__main__":
    for s in SEITEN:
        assert len(s["titel"]) <= 60, (s["pfad"], len(s["titel"]))
        assert len(s["beschreibung"]) <= 160, (s["pfad"], len(s["beschreibung"]))
        ziel = WURZEL / s["app"] / s["pfad"] / "index.html"
        ziel.parent.mkdir(exist_ok=True)
        ziel.write_text(seite(s), encoding="utf-8")
        print("geschrieben:", ziel.relative_to(WURZEL))
    for app in APPS:
        (WURZEL / app / "llms.txt").write_text(llms(app), encoding="utf-8")
    sitemap()
