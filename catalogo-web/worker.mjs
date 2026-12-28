import { assets } from './assets.mjs';
import { customer, accountPost, redirect } from './accounts.mjs';

const folder = 'https://drive.google.com/embeddedfolderview?id=1owy2kXiaGUpZb9uiR30mIPZ4l1HICyiS';
const entryPattern = /<a href="https:\/\/drive\.google\.com\/file\/d\/([\w-]+)\/[^"]*"[^>]*>(?:(?!<\/a>)[\s\S])*?<div class="flip-entry-title">(Catalogo_TUMALAC_\d{4}-\d{2}-\d{2}_\d{4}\.pdf)<\/div>/g;
let cached;
let expiresAt = 0;

export function listCatalogs(html) {
  return [...html.matchAll(entryPattern)]
    .map(([, id, filename]) => ({ filename, id }))
    .sort((a, b) => b.filename.localeCompare(a.filename));
}

async function list() {
  if (cached && Date.now() < expiresAt) return cached;
  const upstream = await fetch(folder, {
    headers: { 'Accept': 'text/html', 'User-Agent': 'Mozilla/5.0' },
    signal: AbortSignal.timeout(10000)
  });
  if (!upstream.ok) throw new Error('drive-' + upstream.status);
  const html = await upstream.text();
  const entries = listCatalogs(html);
  if (!entries.length) {
    const { filename, sourceFilename, dateOnly } = JSON.parse(assets['/catalog.json'][1]);
    if (dateOnly && html.includes('class="flip-entry-title">' + sourceFilename + '</div>')) {
      entries.push({ filename });
    }
  }
  if (!entries.length) throw new Error('empty-list');
  cached = entries;
  expiresAt = Date.now() + 180000;
  return entries;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (['/auth/sign-in', '/auth/register', '/auth/sign-out'].includes(url.pathname)) {
      try {
        return await accountPost(request, url, env.DB);
      } catch {
        return redirect('/?error=servicio');
      }
    }
    if (!['GET', 'HEAD'].includes(request.method)) return new Response(null, { status: 405 });
    const protectedRoute = ['/', '/api/account', '/api/latest', '/api/pdf', '/catalog.json', '/photos.json'].includes(url.pathname);
    let account;
    if (protectedRoute && sessionToken(request)) {
      try { account = await customer(request, env.DB); }
      catch { return new Response('Acceso temporalmente indisponible', { status: 503, headers: { 'Cache-Control': 'no-store' } }); }
    }
    if (protectedRoute && url.pathname !== '/' && !account) {
      return Response.json({ error: 'Iniciá sesión para ingresar al catálogo' }, {
        status: 401, headers: { 'Cache-Control': 'no-store' }
      });
    }
    if (url.pathname === '/api/account') {
      return Response.json(account, { headers: { 'Cache-Control': 'no-store' } });
    }
    const assetPath = url.pathname === '/' && !account ? '/account.html' : url.pathname;
    if (Object.hasOwn(assets, assetPath)) {
      const [type, body, binary] = assets[assetPath];
      return new Response(request.method === 'HEAD' ? null : binary ? Uint8Array.from(atob(body), c => c.charCodeAt(0)) : body, {
        headers: {
          'Content-Type': type,
          'Cache-Control': protectedRoute ? 'private, no-store' : 'public, max-age=300'
        }
      });
    }
    if (!['/api/latest', '/api/pdf'].includes(url.pathname)) return new Response(null, { status: 404 });
    try {
      const entries = await list();
      if (url.pathname === '/api/latest') {
        return Response.json({ filename: entries[0].filename }, {
          headers: { 'Cache-Control': 'private, no-store' }
        });
      }
      const entry = entries.find(item => item.filename === url.searchParams.get('file'));
      if (!entry?.id) return new Response(null, { status: 404 });
      const target = new URL('https://drive.usercontent.google.com/download');
      target.search = new URLSearchParams({ id: entry.id, export: 'download', confirm: 't' });
      const upstream = await fetch(target, { signal: AbortSignal.timeout(25000) });
      if (!upstream.ok || !/application\/(pdf|octet-stream)/i.test(upstream.headers.get('Content-Type') ?? '')) {
        throw new Error('Catalog download unavailable');
      }
      return new Response(upstream.body, {
        headers: { 'Content-Type': 'application/pdf', 'Cache-Control': 'private, no-store' }
      });
    } catch (error) {
      const cause = /^(drive-\d{3}|empty-list)$/.test(error.message) ? error.message : error.name;
      return Response.json({ error: 'Catálogo de Drive temporalmente inaccesible' }, {
        status: 502, headers: { 'X-Catalog-Status': cause }
      });
    }
  }
};
