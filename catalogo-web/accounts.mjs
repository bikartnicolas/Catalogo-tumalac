const sessionSeconds = 30 * 86400;
const cookieName = '__Host-tumalac';
const encoder = new TextEncoder();
const encodeHex = bytes => Array.from(new Uint8Array(bytes), byte => byte.toString(16).padStart(2, '0')).join('');
const decodeHex = value => Uint8Array.from(value.match(/../g), byte => parseInt(byte, 16));
const randomHex = size => encodeHex(crypto.getRandomValues(new Uint8Array(size)));
const digest = async value => encodeHex(await crypto.subtle.digest('SHA-256', encoder.encode(value)));

async function passwordHash(password, salt) {
  const key = await crypto.subtle.importKey('raw', encoder.encode(password), 'PBKDF2', false, ['deriveBits']);
  return encodeHex(await crypto.subtle.deriveBits({
    name: 'PBKDF2', hash: 'SHA-256', iterations: 100000, salt: decodeHex(salt)
  }, key, 256));
}

function sessionToken(request) {
  return request.headers.get('Cookie')?.match(/(?:^|;\s*)__Host-tumalac=([\da-f]{64})(?:;|$)/)?.[1];
}

function redirect(location, cookie) {
  const headers = new Headers({ Location: location, 'Cache-Control': 'no-store' });
  if (cookie) headers.set('Set-Cookie', cookie);
  return new Response(null, { status: 303, headers });
}

function sessionCookie(token, maxAge) {
  return cookieName + '=' + token + '; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=' + maxAge;
}

async function customer(request, db) {
  const token = sessionToken(request);
  if (!token) return null;
  return db.prepare(
    'SELECT c.id, c.email, c.name, c.phone FROM sessions s JOIN customers c ON c.id = s.customer_id WHERE s.token_hash = ? AND s.expires_at > ?'
  ).bind(await digest(token), Date.now()).first();
}

async function allowAttempt(db, source) {
  const now = Date.now();
  const row = await db.prepare(
    'INSERT INTO auth_attempts (key, attempts, expires_at) VALUES (?, 1, ?) ON CONFLICT(key) DO UPDATE SET attempts = CASE WHEN expires_at <= ? THEN 1 ELSE attempts + 1 END, expires_at = CASE WHEN expires_at <= ? THEN excluded.expires_at ELSE expires_at END RETURNING attempts'
  ).bind(await digest(source), now + 15 * 60000, now, now).first();
  return row.attempts <= 15;
}

async function accountPost(request, url, db) {
  if (request.method !== 'POST') return new Response(null, { status: 405 });
  if (request.headers.get('Origin') !== url.origin) return new Response(null, { status: 403 });
  if (url.pathname === '/auth/sign-out') {
    const token = sessionToken(request);
    if (token) await db.prepare('DELETE FROM sessions WHERE token_hash = ?').bind(await digest(token)).run();
    return redirect('/', sessionCookie('', 0));
  }

  const register = url.pathname === '/auth/register';
  const formPath = register ? '/?modo=registro&error=' : '/?error=';
  if (!request.headers.get('Content-Type')?.startsWith('application/x-www-form-urlencoded')) {
    return new Response(null, { status: 415 });
  }
  if (Number(request.headers.get('Content-Length')) > 4096) return new Response(null, { status: 413 });
  const reader = request.body?.getReader();
  const chunks = [];
  const decoder = new TextDecoder();
  let length = 0;
  if (!reader) return redirect(formPath + 'datos');
  for (;;) {
    const { value, done } = await reader.read();
    if (done) break;
    length += value.byteLength;
    if (length > 4096) {
      await reader.cancel();
      return new Response(null, { status: 413 });
    }
    chunks.push(decoder.decode(value, { stream: true }));
  }
  const form = new URLSearchParams(chunks.join('') + decoder.decode());
  const email = (form.get('email') ?? '').trim().toLowerCase();
  const password = form.get('password') ?? '';
  const name = (form.get('name') ?? '').trim();
  const phone = (form.get('phone') ?? '').trim();
  const address = (form.get('address') ?? '').trim();
  const validAddress = address.length > 0 && address.length <= 200 && !/[\x00-\x1f\x7f]/.test(address);
  const validPhone = /^[+\d ().-]{8,24}$/.test(phone) && phone.replace(/\D/g, '').length >= 8;
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 254 ||
      password.length < 10 || password.length > 128 ||
      (register && (name.length < 2 || name.length > 80 || /[\x00-\x1f\x7f]/.test(name) || !validPhone || !validAddress))) {
    return redirect(formPath + 'datos');
  }

  const ip = request.headers.get('CF-Connecting-IP') ?? 'unknown';
  if (!await allowAttempt(db, 'ip:' + ip) || !await allowAttempt(db, 'email:' + email)) {
    return redirect(formPath + 'intentos');
  }
  let id;
  if (register) {
    id = crypto.randomUUID();
    const salt = randomHex(16);
    const result = await db.prepare(
      'INSERT INTO customers (id, email, name, phone, address, salt, password_hash) VALUES (?, ?, ?, ?, ?, ?, ?) ON CONFLICT(email) DO NOTHING'
    ).bind(id, email, name, phone, address, salt, await passwordHash(password, salt)).run();
    if (!result.meta.changes) return redirect(formPath + 'cuenta');
  } else {
    const account = await db.prepare('SELECT id, salt, password_hash FROM customers WHERE email = ?').bind(email).first();
    const computed = await passwordHash(password, account?.salt ?? '00000000000000000000000000000000');
    if (!account || !crypto.subtle.timingSafeEqual(decodeHex(computed), decodeHex(account.password_hash))) {
      return redirect(formPath + 'cuenta');
    }
    id = account.id;
  }

  const token = randomHex(32);
  const oldToken = sessionToken(request);
  const statements = [
    db.prepare('INSERT INTO sessions (token_hash, customer_id, expires_at) VALUES (?, ?, ?)').bind(await digest(token), id, Date.now() + sessionSeconds * 1000),
    db.prepare('DELETE FROM auth_attempts WHERE expires_at <= ?').bind(Date.now()),
    db.prepare('DELETE FROM sessions WHERE expires_at <= ?').bind(Date.now())
  ];
  if (oldToken) statements.push(db.prepare('DELETE FROM sessions WHERE token_hash = ?').bind(await digest(oldToken)));
  await db.batch(statements);
  return redirect('/', sessionCookie(token, sessionSeconds));
}
