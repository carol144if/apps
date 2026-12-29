"""Entwurf „Harmonie“: eine Pastellwelt aus dem Morgenhimmel der App Walda."""
import os
O=os.path.dirname(os.path.abspath(__file__))
R='../../'
PF='<svg class="pfeil" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def handy(bild,h,kl,alt='',w=900,laden=' loading="lazy"'):
    return f'<span class="handy {kl}"><img src="{R}{bild}" alt="{alt}" width="{w}" height="{h}"{laden}></span>'
# Name, Art, Symbol, Ziel, Thema, Farbe, Bild
APPS=[
('Walda','Wohlbefinden','walda/symbol.png','https://walda.lupenapps.com/','wohl',handy('entwurf/harmonie/bilder/walda.webp',905,'',w=417)),
('Wortlupe','Wortsuche','wortlupe/symbol.png',R+'wortlupe/','raetsel',handy('bilder/handy/wortlupe-spiel.webp',2116,'')),
('Zahlenlupe','Sudoku','zahlenlupe/symbol.png',R+'zahlenlupe/','raetsel',handy('bilder/handy/zahlenlupe-start.webp',2116,'')),
('Gärtner&shy;mond','Gartenkalender','bilder/weitere/gaertnermond.png',R+'gaertnermond/','garten',handy('gaertnermond/bilder/handy/02_kalender.webp',1414,'',w=600)),
('Word Loupe','Auf Englisch','wordloupe/symbol.png',R+'wordloupe/','raetsel',handy('bilder/wordloupe-hell.webp',1282,'',w=540)),
('Walda merkt','Bald: Merkspiele','walda-merkt/symbol.png',R+'walda-merkt/','raetsel',handy('entwurf/harmonie/bilder/merkt-nachbarn.webp',1458,'',w=670)),
]
karten=''.join(f'<li class="{t}"><a class="karte" href="{z}"><span class="kopfzeile"><img src="{R}{s}" alt="" width="52" height="52"><span><strong>{n}</strong><span>{a}</span></span></span>{b}</a></li>' for n,a,s,z,t,b in APPS)
FILTER=[('alle','Alle'),('raetsel','Rätsel'),('wohl','Wohlfühlen'),('garten','Garten')]
filt=''.join(f'<input type="radio" name="thema" id="f-{i}"{" checked" if i=="alle" else ""}><label for="f-{i}">{t}</label>' for i,t in FILTER)
def huegel(kl):
    return f'<svg class="huegel {kl}" viewBox="0 0 1440 260" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="hg1" d="M0 120C260 20 520 40 780 110s460 60 660-30v180H0z"/><path class="hg2" d="M0 190c300-70 620-60 860-10s420 30 580-20v100H0z"/></svg>'
def seite():
    hell=True
    d='spiel' if hell else 'dunkel'
    nav=f'<li><a href="#apps">Apps</a></li><li><a href="#studio">Studio</a></li><li><a href="{R}presse/">Presse</a></li><li><a href="{R}en/" lang="en" hreflang="en">English</a></li>'
    L=' fetchpriority="high"'
    return f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#CDD5F7">
<title>Entwurf: Harmonie</title>
<link rel="icon" href="{R}favicon.png" type="image/png">
<link rel="stylesheet" href="harmonie.css">
</head><body class="harmonie">
<!--email_off-->
<a class="skip" href="#apps">Zum Inhalt springen</a>
<div class="buehne">
<header class="kopf breite">
<a class="marke" href="./"><img src="{R}favicon.png" alt="" width="40" height="40">Lupen-Apps</a>
<nav class="gross" aria-label="Hauptmenü"><ul>{nav}</ul></nav>
<a class="knopf klein-knopf gross" href="mailto:hallo@lupenapps.com">Kontakt</a>
<details class="klein"><summary>Menü</summary><nav aria-label="Hauptmenü"><ul>{nav}<li><a href="mailto:hallo@lupenapps.com">Kontakt</a></li></ul></nav></details>
</header>
<div class="breite titel"><h1>Ruhige Apps in großer Schrift. <span>Entwickelt in Österreich.</span></h1>
<p class="knoepfe"><a class="knopf" href="#apps">Apps ansehen</a><a class="knopf linie" href="#studio">Das Studio</a></p></div>
<div class="faecher">
{handy('gaertnermond/bilder/handy/01_heute.webp',1414,'h1 aussen','Gärtnermond: Tagesansicht mit Mond und Gartenaufgaben',600,L)}
{handy(f'bilder/handy/wortlupe-{d}.webp',2116,'h2','Wortlupe: Wortsuche in großen Buchstaben',900,L)}
{handy('walda/bilder/walda-handy.webp',1366,'h3','Walda: Wie fühlst du dich gerade?',600,L)}
{handy(f'bilder/handy/zahlenlupe-{d}.webp',2116,'h4','Zahlenlupe: Sudoku mit großen Zahlen',900,L)}
{handy('entwurf/harmonie/bilder/merkt-zuhause.webp',1458,'h5 aussen','Walda merkt: Walda und Rabe Memo am Tisch',670)}
</div>
{huegel("vorne")}
</div>
<main>
<section class="breite apps" id="apps" aria-labelledby="t-apps">
<div class="leiste"><h2 id="t-apps">Unsere Apps</h2>
<fieldset class="filter"><legend>Apps nach Thema zeigen</legend>{filt}</fieldset></div>
<ul class="karten">{karten}</ul>
</section>
<section class="breite studio" id="studio" aria-labelledby="t-studio">
<h2 id="t-studio">Ein kleines Studio mit klaren Regeln</h2>
<dl><div><dt>Große Schrift</dt><dd>Große Buchstaben, große Tasten und klare Kontraste. Jede App folgt der Schriftgröße Ihres Handys.</dd></div>
<div><dt>Ohne Konto</dt><dd>Keine Anmeldung. Was Sie in der App tun, bleibt auf Ihrem Handy.</dd></div>
<div><dt>Ohne Zeitdruck</dt><dd>Nichts blinkt, nichts drängt. Pausen sind erlaubt.</dd></div></dl>
<div class="person"><img src="{R}wordloupe/press/preview/caroline-tomanik.webp" alt="Caroline Tomanik" width="480" height="480" loading="lazy">
<div><p class="gross-text">Viele Apps sind schwer zu lesen und voller Druck. Lupen-Apps geht den anderen Weg.</p>
<p><strong>Caroline Tomanik</strong><br>Gründerin und Entwicklerin</p></div></div>
</section>
</main>
<footer class="fuss">{huegel("unten")}<div class="breite">
<div class="fuss-oben"><h2>Schreiben Sie uns.</h2><p class="knoepfe"><a class="knopf" href="mailto:hallo@lupenapps.com">hallo@lupenapps.com</a><a class="knopf linie" href="{R}presse/">Pressebereich</a></p></div>
<div class="fuss-unten"><p>Lupen-Apps, Immografik e.U., Österreich</p><ul><li><a href="{R}impressum.html">Impressum</a></li><li><a href="{R}datenschutz.html">Datenschutz</a></li><li><a href="{R}barrierefreiheit.html">Barrierefreiheit</a></li></ul></div>
</div></footer>
<!--/email_off-->
</body></html>
'''
open(os.path.join(O,'index.html'),'w').write(seite())
