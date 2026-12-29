"""Zweiter Vorschlag für die Walda-merkt-Seite (Caroline 29.12.2026: „modern und professionell“).

Idee: Die echte App steht im Mittelpunkt. Tannengrün wie das App-Symbol, Handys, Kapitel, die sich beim Rollen übereinanderlegen.
Schreibt walda-merkt/vorschlag-2/index.html (noindex). Texte, Fragen und das kleine Spiel kommen aus walda_merkt_seite.py.
Nach der Wahl: den gewählten Vorschlag nach walda-merkt/index.html, den anderen löschen.
"""
import walda_merkt_seite as w

KAPITEL = [
    ("k1", "kassenband", "Was stand auf der Liste?", "Drei Dinge merken, am Kassenband wiederfinden. So einfach fängt es an.",
     "App-Bildschirm Kassenband: Igel Walda an der Kasse, auf dem Band liegen Paprika, Zitrone und Erdbeere."),
    ("k2", "schafe", "Wer ist gesprungen?", "Ein Schaf mit Schal, eines mit Herz im Fell. Gut hinschauen und später wiedererkennen.",
     "App-Bildschirm Waldas Schafe: Ein Schaf mit Herz im Fell springt über einen weißen Zaun."),
    ("k3", "nachbarn", "Wie hieß der noch gleich?", "Walda stellt Ihnen die Nachbarn vor. Merken Sie sich die Namen?",
     "App-Bildschirm Waldas Nachbarn: Zeno der Bär, Rosa der Frosch, Mira das Schaf und Viktor der Fuchs."),
    ("k4", "reise", "Und morgen geht es weiter.", "Jeden Tag eine neue Liste, dazu eine Reise mit 120 Etappen, die sich an Sie anpasst.",
     "App-Bildschirm Waldas Reise: die Etappen 26 bis 30 auf einem gestrichelten Weg."),
]


def handy(name, alt, lazy=True, klasse=""):
    """Fertig gezeichnetes Gerät mit Statusleiste (Quelle: project-files walda-webseite/quelle/handys/)."""
    b, h = w.masse("handy-" + name)
    return (f'<img class="handy{" " + klasse if klasse else ""}" src="../bilder/handy-{name}.webp" alt="{alt}" width="{b}" height="{h}"'
            f'{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>')


def seite():
    kapitel = "".join(f'<section class="kapitel {k}" aria-labelledby="t-{k}"><div class="innen"><div><h2 id="t-{k}">{t}</h2><p>{s}</p></div>{handy(b, alt)}</div></section>\n'
                      for k, b, t, s, alt in KAPITEL)
    namen = "".join(f'<li><img src="../bilder/spiel-{i}.webp" alt="" width="{w.masse("spiel-" + i)[0]}" height="{w.masse("spiel-" + i)[1]}" loading="lazy">{t}</li>'
                    for i, t in [(i, t) for x in w.REIHE for _, l in w.GRUPPEN for i, t, _ in l if i == x])
    fragen = "\n".join(f"<details><summary>{f}</summary><p>{a}</p></details>" for f, a in w.FRAGEN)
    spiel = w.spiel().replace('src="bilder/', 'src="../bilder/')
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#173D2F">
<title>{w.TITEL}</title>
<meta name="description" content="{w.BESCHREIBUNG}">
<link rel="canonical" href="{w.URL}">
<link rel="icon" href="../symbol.png" type="image/png">
<link rel="preload" href="../../schrift/gabarito-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="seite.css?v=3">
</head>
<body>
<!--email_off-->
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="oben">
<header><a class="marke" href="./"><img src="../symbol.png" alt="" width="44" height="44">Walda merkt</a>
<nav aria-label="Hauptmenü"><a class="breit" href="#spiele">Spiele</a><a class="breit" href="#preis">Preis</a><a class="breit" href="#fragen">Fragen</a><a href="../../">Alle Apps</a></nav></header>
<main id="inhalt">
<section class="start">
<div class="start-text"><h1>Ein Igel.<br>Ein Rabe.<br>17 Merkspiele.</h1>
<p>Ruhig, liebevoll gezeichnet, ohne Werbung und ohne Abo. Ab <strong>23. Februar 2027</strong> gratis bei Google Play.</p>
<a class="knopf" href="#probieren">Gleich ausprobieren</a></div>
<div class="handys">{handy("nachbarn-links", "", False, "links")}{handy("zuhause", "Walda merkt am Handy: Igel Walda und Rabe Memo sitzen zu Hause am Tisch und spielen Karten.", False, "mitte")}{handy("schafe-rechts", "", False, "rechts")}</div>
</section>
</div>

<div class="stapel">
{kapitel}</div>

<section class="probieren" id="probieren" aria-label="Kleines Spiel zum Ausprobieren">
{spiel}
<p class="spiel-ersatz">Ihr Browser kann das kleine Spiel leider nicht zeigen. In der App läuft es ab 23. Februar 2027.</p>
</section>

<section class="alle" id="spiele" aria-labelledby="t-alle"><h2 id="t-alle">Alle 17 Spiele</h2><ul>{namen}</ul></section>

<section class="preis" id="preis" aria-labelledby="t-preis">
<h2 id="t-preis">Gratis spielen.<br>Oder einmal 9,99 €.</h2>
<p>Die Liste des Tages, vier Spiele und die ersten 15 Etappen sind gratis, fünf weitere Spiele jeden Tag einmal. „Walda merkt Pro“ öffnet alles: einmal zahlen, kein Abo. In der Schweiz 8,00 CHF.</p>
</section>

<section class="fragen" id="fragen" aria-labelledby="t-fragen"><h2 id="t-fragen">Häufige Fragen</h2><div>
{fragen}
<p class="kontakt">Noch eine Frage? <a href="mailto:hallo@lupenapps.com?subject=Walda%20merkt">hallo@lupenapps.com</a></p></div></section>
</main>
<footer><p>Walda merkt · Lupen-Apps, gemacht in Österreich</p>
<nav aria-label="Fußzeile"><a href="../../">Alle Apps</a><a href="https://walda.lupenapps.com/">Walda</a><a href="../datenschutz.html">Datenschutz</a><a href="../../impressum.html">Impressum</a><a href="../../barrierefreiheit.html">Barrierefreiheit</a></nav></footer>
<!--/email_off-->
</body>
</html>
"""


if __name__ == "__main__":
    (w.ZIEL / "vorschlag-2" / "index.html").write_text(seite(), encoding="utf-8")
    print("fertig: walda-merkt/vorschlag-2/index.html")
