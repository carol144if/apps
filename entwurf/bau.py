"""Entwurf Startseite nach Themen. Erzeugt index.html (heutige Apps) und spaeter.html (Beispiel mit mehr Apps)."""
import os
O=os.path.dirname(os.path.abspath(__file__))
PF='<svg class="pfeil" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def app(bild,name,was,ziel,neu=''):
    n=f' <em>{neu}</em>' if neu else ''
    return f'<li><a href="{ziel}"><img src="../{bild}" alt="" width="60" height="60"><span><strong>{name}{n}</strong><span>{was}</span></span>{PF}</a></li>'
WALDA=app('walda/symbol.png','Walda','Stimmungs&shy;tagebuch','https://walda.lupenapps.com/')
WORT=app('wortlupe/symbol.png','Wortlupe','Wortsuche','../wortlupe/')
ZAHL=app('zahlenlupe/symbol.png','Zahlenlupe','Sudoku','../zahlenlupe/')
WORD=app('wordloupe/symbol.png','Word Loupe','Auf Englisch','../wordloupe/')
MERK=app('walda-merkt/symbol.png','Walda merkt','Bald: Merkspiele','../walda-merkt/')
GART=app('bilder/weitere/gaertnermond.png','Gärtnermond','Gartenkalender','../gaertnermond/')
CODE=app('codeloupe/symbol.png','Code Loupe','Auf Englisch','../codeloupe/')
EINS=app('walda-1x1/symbol.png','Walda 1x1','Rechnen üben','#')
TECH=app('techniklupe/symbol.png','Techniklupe','Handy erklärt','../techniklupe/')

def buchstaben():
    zeilen=['RKALUPENT','OIGELDSMB','WOGARTENU']
    s=72; t=''
    pillen=[(3,0,5,'koralle'),(1,1,4,'blau'),(2,2,6,'gelb')]
    for x,y,n,f in pillen: t+=f'<rect class="{f}" x="{x*s+5}" y="{y*s+7}" width="{n*s-10}" height="{s-14}" rx="{(s-14)/2}"/>'
    for y,z in enumerate(zeilen):
        for x,b in enumerate(z): t+=f'<text x="{x*s+s/2}" y="{y*s+s/2+14}">{b}</text>'
    return f'<svg class="buchstaben" viewBox="0 0 {9*s} {3*s}" aria-hidden="true" focusable="false">{t}</svg>'
MOND='''<svg class="mond" viewBox="0 0 240 200" aria-hidden="true" focusable="false">
<path class="sichel" d="M128 14a86 86 0 1 0 68 130 70 70 0 1 1-68-130z"/>
<path class="stiel" d="M142 178c0-34 8-58 30-80" fill="none" stroke-width="7" stroke-linecap="round"/>
<path class="blatt1" d="M160 112c-2-40 22-62 66-68 2 42-20 68-66 68z"/>
<path class="blatt2" d="M146 142c-32 4-52-12-58-44 34-4 56 12 58 44z"/></svg>'''

def seite(spaeter):
    raetsel=WORT+ZAHL+WORD+MERK+(CODE+EINS if spaeter else '')
    garten=GART+(TECH if spaeter else '')
    gt='Garten und Alltag' if spaeter else 'Garten'
    nav='<li><a href="#apps">Apps</a></li><li><a href="#ueber-uns">Über uns</a></li><li><a href="../presse/">Presse</a></li><li><a href="../en/" lang="en" hreflang="en">English</a></li>'
    return f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="color-scheme" content="light dark">
<title>Entwurf: Startseite nach Themen</title>
<link rel="icon" href="../favicon.png" type="image/png">
<link rel="stylesheet" href="entwurf.css">
</head><body>
<!--email_off-->
<a class="skip" href="#apps">Zum Inhalt springen</a>
<header class="kopf breite">
<a class="marke" href="./"><img src="../favicon.png" alt="" width="44" height="44">Lupen-Apps</a>
<nav class="gross" aria-label="Hauptmenü"><ul>{nav}</ul></nav>
<details class="klein"><summary>Menü</summary><nav aria-label="Hauptmenü"><ul>{nav}</ul></nav></details>
</header>
<main>
<div class="breite titel"><h1>Ruhige Apps in großer Schrift</h1><p>Worauf haben Sie heute Lust?</p></div>
<div class="breite themen" id="apps">
<section class="thema wohl" aria-labelledby="t1"><div class="bild"><img src="../walda/bilder/walda-ruhig.svg" alt="" width="400" height="400"></div>
<h2 id="t1">Wohlfühlen</h2><ul class="apps">{WALDA}</ul></section>
<section class="thema raetsel" aria-labelledby="t2"><div class="bild">{buchstaben()}</div>
<h2 id="t2">Rätseln und merken</h2><ul class="apps">{raetsel}</ul></section>
<section class="thema garten" aria-labelledby="t3"><div class="bild">{MOND}</div>
<h2 id="t3">{gt}</h2><ul class="apps">{garten}</ul></section>
</div>
<section class="breite neu" aria-labelledby="t-neu">
<img src="../walda-merkt/bilder/szene.webp" alt="Igel Walda und Rabe Memo sitzen am Tisch und spielen Karten" width="1206" height="1356" loading="lazy">
<div><p class="marker">Bald neu</p><h2 id="t-neu">Walda merkt</h2>
<p>Walda ist ein vergesslicher Igel. Helfen Sie beim Merken, mit 17 ruhigen Spielen. Ab 23. Februar 2027 gratis bei Google Play.</p>
<p><a class="knopf" href="../walda-merkt/">Gleich ausprobieren</a></p></div>
</section>
<section class="gilt" aria-labelledby="t-gilt"><div class="breite"><h2 id="t-gilt">Das gilt für jede App</h2>
<dl><div><dt>Große Schrift</dt><dd>Große Buchstaben, große Tasten und klare Kontraste.</dd></div>
<div><dt>Ohne Konto</dt><dd>Keine Anmeldung. Ihre Daten bleiben am Handy.</dd></div>
<div><dt>Ohne Zeitdruck</dt><dd>Nichts blinkt. Pausen sind erlaubt.</dd></div>
<div><dt>Gratis starten</dt><dd>Alle Apps sind kostenlos nutzbar.</dd></div></dl></div></section>
<section class="breite ueber" id="ueber-uns" aria-labelledby="t-ueber">
<img src="../wordloupe/press/preview/caroline-tomanik.webp" alt="Caroline Tomanik, Entwicklerin von Lupen-Apps" width="480" height="480" loading="lazy">
<div><h2 id="t-ueber">Gemacht von Caroline Tomanik in Österreich</h2>
<p>Am Anfang stand eine einfache Beobachtung: Viele Apps sind schwer zu lesen und voller Druck. Lupen-Apps geht den anderen Weg, mit großer Schrift, ruhiger Gestaltung und nichts, was hetzt.</p></div></section>
<nav class="breite wege" aria-label="Weitere Wege"><ul>
<li><a href="../wortlupe/"><strong>Aus dem Rätselbuch?</strong><span>Weiter zur Wortlupe</span>{PF}</a></li>
<li><a href="mailto:hallo@lupenapps.com"><strong>Fragen oder Ideen?</strong><span>hallo@lupenapps.com</span>{PF}</a></li>
<li><a href="../presse/"><strong>Presse und Blogs</strong><span>Texte, Fotos und alle Fakten</span>{PF}</a></li></ul></nav>
</main>
<footer class="breite"><p>Lupen-Apps, Immografik e.U., Österreich</p><ul><li><a href="../impressum.html">Impressum</a></li><li><a href="../datenschutz.html">Datenschutz</a></li><li><a href="../barrierefreiheit.html">Barrierefreiheit</a></li></ul></footer>
<!--/email_off-->
</body></html>
'''
for n,s in (('index.html',False),('spaeter.html',True)): open(os.path.join(O,n),'w').write(seite(s))
