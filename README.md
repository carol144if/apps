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
- `app-ads.txt` für AdMob (muss unter lupenapps.com/app-ads.txt erreichbar sein, Website in Play Console und App Store eintragen).
- `_headers` Sicherheits-Header für Cloudflare Pages. Für ein späteres Online-Rätsel mit AdSense muss die
  Content-Security-Policy erweitert werden.
- Alle Links sind relativ, damit die Seite unter beiden Adressen funktioniert.

## Cloudflare Pages
Projekt mit diesem Repo verbinden, Branch `main`, Framework „None“, Build-Befehl leer, Ausgabeordner `/`.

## Barrierefreiheit
WCAG 2.2 AA, Textkontraste ≥ 7:1 (hell und dunkel), „Kontrast erhöhen“, sichtbarer Fokus, Sprunglink,
Links ≥ 48 px hoch, keine Animationen, kein seitliches Scrollen bis 400 % Zoom. Vor jeder Änderung mit axe prüfen.
