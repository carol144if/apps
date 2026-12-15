// Walda hat eine eigene Adresse: walda.lupenapps.com zeigt den Ordner /walda/ dieses Projekts.
// Beispiel: walda.lupenapps.com/ -> /walda/, walda.lupenapps.com/datenschutz.html -> /walda/datenschutz.html.
// Gibt es die Datei in /walda/ nicht (z. B. stil.css der Datenschutzseite), kommt die Datei aus dem Hauptordner.
// Alle anderen Adressen (lupenapps.com) laufen unverändert durch.
const WALDA_HOST = 'walda.lupenapps.com';

export async function onRequest({ request, next, env }) {
  const url = new URL(request.url);
  if (url.hostname !== WALDA_HOST) return next();

  const kurz = storeLink(request, url);
  if (kurz) return kurz;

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

// Kurzer Store-Link für Bios und Kanal-Links: walda.lupenapps.com/app/<quelle> (z. B. /app/tiktok).
// iPhone/iPad -> App Store, Android -> Google Play, sonst -> Startseite mit beiden Knöpfen.
// Die Quelle geht als Kampagnen-Angabe an die Stores (Google Play: utm_source, App Store: ct).
// So zählen Play Console und App Store Connect, woher Besucher kommen. Die Webseite selbst zählt nichts.
const IOS_LINK = 'https://apps.apple.com/app/id6844600222';
const PLAY_LINK = 'https://play.google.com/store/apps/details?id=at.walda.app';

function storeLink(request, url) {
  const m = url.pathname.match(/^\/app(?:\/([a-z0-9-]{1,20}))?\/?$/i);
  if (!m) return null;
  const quelle = (m[1] || 'direkt').toLowerCase();
  const ua = request.headers.get('User-Agent') || '';
  let ziel;
  if (/iPhone|iPad|iPod/.test(ua)) {
    ziel = IOS_LINK + '?ct=' + encodeURIComponent(quelle);
  } else if (/Android/.test(ua)) {
    const ref = 'utm_source=' + quelle + '&utm_medium=social&utm_campaign=walda-link';
    ziel = PLAY_LINK + '&referrer=' + encodeURIComponent(ref);
  } else {
    ziel = '/';
  }
  return new Response(null, {
    status: 302,
    headers: { Location: ziel, 'Cache-Control': 'no-store', Vary: 'User-Agent' },
  });
}
