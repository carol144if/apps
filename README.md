# Lupen-Apps: Dach-Webseite

Statische Webseite für Wortlupe, Zahlenlupe, Word Loupe und Code Loupe.
Adresse: **https://lupenapps.com** (Cloudflare Pages), ältere Adresse https://carol144if.github.io/apps/ (GitHub Pages).

## Ändern
Alle Seiten entstehen aus `_werkzeug/bauen.py`. Texte oder Store-Links dort ändern, dann im Hauptordner:

    python3 _werkzeug/bauen.py

Store-Links: in `APPS` bei `play` bzw. `appstore` den Link eintragen (sonst steht dort „bald erhältlich“).
Die deutschen Datenschutzerklärungen (Wortlupe, Zahlenlupe) werden direkt in der HTML-Datei gepflegt;
das Skript ersetzt dort nur den Abschnitt „Diese Webseite“.

## Wichtige Dateien
- `stil.css` Aussehen aller Seiten (Farben oben in `:root`). Schrift Hanken Grotesk liegt selbst gehostet in `schrift/` (wie in den Apps, keine fremden Server).
- `bilder/<app>-hell.webp` und `-dunkel.webp` Bildschirmfotos im Handy-Rahmen (540×1170). Alternativtext in `BILDER` in `_werkzeug/bauen.py`.
- `app-ads.txt` für AdMob (muss unter lupenapps.com/app-ads.txt erreichbar sein, Website in Play Console und App Store eintragen).
- `_headers` Sicherheits-Header für Cloudflare Pages. Für ein späteres Online-Rätsel mit AdSense muss die
  Content-Security-Policy erweitert werden.
- Alle Links sind relativ, damit die Seite unter beiden Adressen funktioniert.

## Cloudflare Pages
Projekt mit diesem Repo verbinden, Branch `main`, Framework „None“, Build-Befehl leer, Ausgabeordner `/`.

## Barrierefreiheit
WCAG 2.2 AA, Textkontraste ≥ 7:1 (hell und dunkel), „Kontrast erhöhen“, sichtbarer Fokus, Sprunglink,
Links ≥ 48 px hoch, keine Animationen, kein seitliches Scrollen bis 400 % Zoom. Vor jeder Änderung mit axe prüfen.

## Google-Suche (SEO)
- Titel, Beschreibung, Einleitung und häufige Fragen je App stehen in `_werkzeug/bauen.py` im Block `SEO`.
  Titel höchstens ~60 Zeichen, Beschreibung ~150 Zeichen, wichtigstes Suchwort vorne.
- Jede Seite bekommt Open-Graph-Angaben (Vorschau beim Teilen) und die App-Seiten strukturierte Daten
  (schema.org `MobileApplication` + `BreadcrumbList`, Startseite `WebSite` + `Organization`).
- `sitemap.xml` wird mit Datum neu erzeugt; die Google-Bestätigungsdatei `google*.html` bleibt liegen, steht aber nicht in der Sitemap.
- Search Console: Property `https://lupenapps.com/`, Sitemap `sitemap.xml` einreichen. Nach jeder größeren Änderung
  dort „URL prüfen“ › „Indexierung beantragen“ für Startseite und App-Seiten.
- Am Store-Start (1.1.2027): Store-Links eintragen, dann landen sie automatisch auch als `sameAs` in den strukturierten Daten.

## Walda-Ratgeberseiten und Gratis-Vorlagen
- `_werkzeug/walda_ratgeber.py` erzeugt `walda/stimmungstagebuch/`, `mutglas/`, `atemuebung/`, `selbstfuersorge-app/`, `vorlagen/` und `walda/sitemap.xml`. Texte dort ändern, dann `python3 _werkzeug/walda_ratgeber.py`.
- Vorlagen (PDF, Handy-Hintergründe) entstehen aus `_werkzeug/walda-vorlagen/*.html` mit `render.js` (Playwright). Dafür die Walda-SVGs aus `walda/bilder/` und die Schriften aus `walda/schrift/` in denselben Ordner kopieren.
- Keine Heilversprechen in den Texten (Walda ist kein Medizinprodukt).

## KI-Suche (AEO) für Walda
- `walda/robots.txt` erlaubt Suchmaschinen und KI-Suchdienste ausdrücklich (OAI-SearchBot, PerplexityBot, ClaudeBot, Google-Extended, Applebot …). Achtung: Cloudflare kann vor unsere robots.txt eigene Sperren für KI-Bots setzen (Dashboard › AI Crawl Control bzw. „Block AI bots“ / „Managed robots.txt“). Dort muss das AUS sein, sonst wirkt diese Datei nicht.
- `walda/llms.txt`: kurze Fakten und wichtigste Seiten für KI-Dienste. Bei Preis-, Länder- oder Funktionsänderungen mitpflegen.
- Ratgeberseiten zeigen Autorin + Stand (sichtbar und als schema.org). Die Startseite hat `Organization` + `WebSite` und eine Frage „Was ist Walda?“ ganz oben.
- Die Walda-Seiten stehen nur in `walda/sitemap.xml` (walda.lupenapps.com), nicht in der Haupt-Sitemap.

## Word Loupe: eigene Startseite
- `wordloupe/index.html` und `wordloupe/llms.txt` entstehen aus `_werkzeug/wordloupe_seite.py` (blau, Aufbau wie Walda, Vorschauvideo `wordloupe/vorschau.mp4`, Bilder in `wordloupe/bilder/`). `bauen.py` lässt diese eine Datei aus (`EIGENE_SEITE`), Hilfe und Datenschutz baut es weiter.
- Am Store-Start in `wordloupe_seite.py` `PLAY` und `APPSTORE` auf `True` setzen und neu bauen.
- Deutsche Startseite `index.html` (Flieder, schräge Wand aus App-Bildern) entsteht ebenfalls aus `_werkzeug/en_seite.py`, Aussehen in `startseite.css`, Bilder in `bilder/start/`. Neue App: eine Zeile in `START_APPS`.
- Englische Startseite `en/index.html` und Word-Loupe-Pressebereich `wordloupe/press/` entstehen aus `_werkzeug/en_seite.py` (alle Apps, Englisch zuerst; Caroline 17.12.2026). `bauen.py` lässt `en/index.html` aus (`EIGENE_PFADE`). Nach `en_seite.py` noch einmal `bauen.py` laufen lassen (Sitemap).

## Walda merkt (Ankündigung, Start 23. Februar 2027)
- `walda-merkt/index.html` und `walda-merkt/llms.txt` entstehen aus `_werkzeug/walda_merkt_seite.py`, Aussehen in `walda-merkt/walda-merkt.css`. Das kleine Spiel läuft ohne JavaScript (Kästchen + `:has()`).
- Hinweisband und Reihe auf der Startseite: `BALD_DE` in `_werkzeug/en_seite.py`.
- Vorregistrierung bei Google Play: Link in `PLAY` eintragen. Am Start: `GESTARTET = True`, `noindex` in den Datenschutzseiten entfernen, `BALD_DE` nach `APPS_DE`/`STORE` umziehen.

## Wortlupe und Zahlenlupe: Ratgeberseiten und Rätsel zum Ausdrucken
- `_werkzeug/raetsel_ratgeber.py` erzeugt die Themenseiten unter `wortlupe/` und `zahlenlupe/`, beide `llms.txt` und die Sitemap-Einträge dafür. Texte dort ändern, `STAND` anpassen.
- `_werkzeug/raetsel_pdf.py` erzeugt die PDFs und Vorschaubilder (braucht reportlab, Pillow, pdftoppm). Es prüft, dass jedes Wort genau einmal im Gitter steht und jedes Sudoku genau eine Lösung hat.
- Danach `_werkzeug/lupe_seiten.py` laufen lassen, die App-Seiten verlinken die Themen.
- `_werkzeug/raetsel_pins.py` erzeugt die Pinterest-Pins für beide Apps und `raetsel_pin-plan.json` (Titel, Texte, Termine für Metricool). Die Rätsel sind dieselben wie in den PDFs.
- Sobald die iPhone-Fassung im App Store ist: in `lupe_seiten.py` (Texte, `operatingSystem`, Frage „Gibt es … für das iPhone?“) und in `raetsel_ratgeber.py` (`FAKTEN`, `operatingSystem`) anpassen.
