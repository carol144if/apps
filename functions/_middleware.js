// Walda hat eine eigene Adresse: walda.lupenapps.com zeigt den Ordner /walda/ dieses Projekts.
// Beispiel: walda.lupenapps.com/ -> /walda/, walda.lupenapps.com/datenschutz.html -> /walda/datenschutz.html.
// Gibt es die Datei in /walda/ nicht (z. B. stil.css der Datenschutzseite), kommt die Datei aus dem Hauptordner.
// Alle anderen Adressen (lupenapps.com) laufen unverändert durch.
const WALDA_HOST = 'walda.lupenapps.com';

// Memoloupe genauso: memoloupe.lupenapps.com zeigt den Ordner /memoloupe/. Ohne Skripte, ohne Zählung.
const MEMO_HOST = 'memoloupe.lupenapps.com';
const MEMO_CSP = "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'";

async function memoloupe(request, url, env) {
  const original = url.pathname;
  if (!original.startsWith('/memoloupe/')) url.pathname = '/memoloupe' + original;
  const res = await env.ASSETS.fetch(new Request(url.toString(), request));
  const neu = new Response(res.body, res);
  neu.headers.set('Content-Security-Policy', MEMO_CSP);
  // Weiterleitungen von Cloudflare (/memoloupe/hilfe.html -> /memoloupe/hilfe) ohne den Ordner zeigen.
  const ziel = res.headers.get('Location');
  if (ziel && ziel.startsWith('/memoloupe/')) neu.headers.set('Location', ziel.slice('/memoloupe'.length));
  return neu;
}

export async function onRequest({ request, next, env }) {
  const url = new URL(request.url);
  // www.lupenapps.com zeigte die ganze Seite ein zweites Mal (Duplikate in der Search Console).
  // Dauerhaft auf die Adresse ohne www umleiten, Pfad und Parameter bleiben erhalten.
  if (url.hostname === 'www.lupenapps.com') {
    url.hostname = 'lupenapps.com';
    return Response.redirect(url.toString(), 301);
  }
  if (url.hostname === MEMO_HOST) return memoloupe(request, url, env);
  if (url.hostname !== WALDA_HOST) return next();

  const kurz = storeLink(request, url, env);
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
  return besucheZaehlen(geraetMarkieren(request, res), env);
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

// Besuche zählen mit Cloudflare Web Analytics: ohne Cookies, ohne Profile, nur auf walda.lupenapps.com.
// Der Token steht in der Pages-Umgebungsvariable WALDA_BEACON_TOKEN (Web Analytics › Seite hinzufügen › walda.lupenapps.com).
// Ohne Token bleibt die Seite wie bisher: kein Skript, strenge CSP aus _headers.
const BEACON_SRC = 'https://static.cloudflareinsights.com/beacon.min.js';
const WALDA_CSP = "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src https://static.cloudflareinsights.com; connect-src 'self' https://cloudflareinsights.com; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'";

function besucheZaehlen(res, env) {
  const token = (env.WALDA_BEACON_TOKEN || '').trim();
  const typ = res.headers.get('Content-Type') || '';
  if (!/^[a-f0-9]{32}$/i.test(token) || !typ.includes('text/html')) return res;
  const neu = new Response(res.body, res);
  neu.headers.set('Content-Security-Policy', WALDA_CSP);
  const tag = `<script defer src="${BEACON_SRC}" data-cf-beacon='{"token":"${token}"}'></script>`;
  return new HTMLRewriter()
    .on('body', { element(el) { el.append(tag, { html: true }); } })
    .transform(neu);
}

// Kurzer Store-Link für Bios und Kanal-Links: walda.lupenapps.com/app/<quelle> (z. B. /app/tiktok).
// iPhone/iPad -> App Store, Android -> Google Play, sonst -> Startseite mit beiden Knöpfen.
// Die Quelle geht als Kampagnen-Angabe an die Stores (Google Play: utm_source, App Store: ct).
// So zählen Play Console und App Store Connect, woher Besucher kommen.
// Zusätzlich zählt die Seite jeden Klick ohne Cookies in Workers Analytics Engine (Bindung KLICKS):
// nur Quelle, Gerätetyp (ios/android/andere) und Land, keine IP, keine Kennung. Ohne Bindung wird nichts gezählt.
const IOS_LINK = 'https://apps.apple.com/app/id6844600222';
const PLAY_LINK = 'https://play.google.com/store/apps/details?id=at.walda.app';

function storeLink(request, url, env) {
  const m = url.pathname.match(/^\/app(?:\/([a-z0-9-]{1,20}))?\/?$/i);
  if (!m) return null;
  const quelle = (m[1] || 'direkt').toLowerCase();
  const ua = request.headers.get('User-Agent') || '';
  const geraet = /iPhone|iPad|iPod/.test(ua) ? 'ios' : /Android/.test(ua) ? 'android' : 'andere';
  klickZaehlen(env, quelle, geraet, request.cf && request.cf.country);
  let ziel;
  if (geraet === 'ios') {
    ziel = IOS_LINK + '?ct=' + encodeURIComponent(quelle);
  } else if (geraet === 'android') {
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

function klickZaehlen(env, quelle, geraet, land) {
  if (!env.KLICKS || typeof env.KLICKS.writeDataPoint !== 'function') return;
  try {
    env.KLICKS.writeDataPoint({ indexes: [quelle], blobs: [quelle, geraet, land || ''], doubles: [1] });
  } catch (_) { /* Zählen darf den Link nie kaputt machen */ }
}
