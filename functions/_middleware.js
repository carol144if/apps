// Walda hat eine eigene Adresse: walda.lupenapps.com zeigt den Ordner /walda/ dieses Projekts.
// Beispiel: walda.lupenapps.com/ -> /walda/, walda.lupenapps.com/datenschutz.html -> /walda/datenschutz.html.
// Gibt es die Datei in /walda/ nicht (z. B. stil.css der Datenschutzseite), kommt die Datei aus dem Hauptordner.
// Alle anderen Adressen (lupenapps.com) laufen unverändert durch.
const WALDA_HOST = 'walda.lupenapps.com';

export async function onRequest({ request, next, env }) {
  const url = new URL(request.url);
  if (url.hostname !== WALDA_HOST) return next();

  const original = url.pathname;
  if (!original.startsWith('/walda/')) url.pathname = '/walda' + original;
  let res = await env.ASSETS.fetch(new Request(url.toString(), request));

  if (res.status === 404 && url.pathname !== original) {
    const fallback = await env.ASSETS.fetch(new Request(new URL(original, url).toString(), request));
    if (fallback.status !== 404) res = fallback;
  }

  // Weiterleitungen von Cloudflare (z. B. /walda/index.html -> /walda/) ohne den Ordner /walda zeigen.
  const ziel = res.headers.get('Location');
  if (ziel && ziel.startsWith('/walda/')) {
    const neu = new Response(res.body, res);
    neu.headers.set('Location', ziel.slice('/walda'.length));
    return neu;
  }
  return geraetMarkieren(request, res);
}

// Store-Knöpfe: Auf iPhone/iPad rückt „Fürs iPhone vorbestellen“ nach vorn, auf Android „Für Android“.
// Die Seite hat kein JavaScript (CSP), deshalb setzt das hier <body data-geraet="ios|android">.
function geraetMarkieren(request, res) {
  const typ = res.headers.get('Content-Type') || '';
  if (!typ.includes('text/html')) return res;
  const ua = request.headers.get('User-Agent') || '';
  const geraet = /iPhone|iPad|iPod/.test(ua) ? 'ios' : /Android/.test(ua) ? 'android' : '';
  const neu = new Response(res.body, res);
  neu.headers.append('Vary', 'User-Agent');
  if (!geraet) return neu;
  return new HTMLRewriter()
    .on('body', { element(el) { el.setAttribute('data-geraet', geraet); } })
    .transform(neu);
}
