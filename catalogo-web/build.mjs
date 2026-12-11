import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { readFile, readdir, mkdir, writeFile } from 'node:fs/promises';
if (!existsSync('dist/logo.png')) {
  execFileSync('tar', ['-xzf', 'medios.tar.gz', '-C', 'dist'], { stdio: 'inherit' });
}
const files = {
  '/': ['index.html', 'text/html; charset=utf-8'],
  '/account.html': ['account.html', 'text/html; charset=utf-8'],
  '/style.css': ['style.css', 'text/css; charset=utf-8'],
  '/app.mjs': ['app.mjs', 'text/javascript; charset=utf-8'],
  '/offers.mjs': ['offers.mjs', 'text/javascript; charset=utf-8'],
  '/cart.mjs': ['cart.mjs', 'text/javascript; charset=utf-8'],
  '/categories.mjs': ['categories.mjs', 'text/javascript; charset=utf-8'],
  '/parse.mjs': ['parse.mjs', 'text/javascript; charset=utf-8'],
  '/fonts/dm-sans.woff2': ['fonts/dm-sans.woff2', 'font/woff2', true],
  '/fonts/space-grotesk.woff2': ['fonts/space-grotesk.woff2', 'font/woff2', true],
  '/fonts/dm-sans-OFL.txt': ['fonts/dm-sans-OFL.txt', 'text/plain; charset=utf-8'],
  '/fonts/space-grotesk-OFL.txt': ['fonts/space-grotesk-OFL.txt', 'text/plain; charset=utf-8'],
  '/logo.png': ['logo.png', 'image/png', true],
  '/photos.json': ['photos.json', 'application/json; charset=utf-8'],
  '/catalog.json': ['catalog.json', 'application/json; charset=utf-8']
};
for (const filename of await readdir('dist/photos')) {
  if (filename.endsWith('.webp')) files['/photos/' + filename] = ['photos/' + filename, 'image/webp', true];
}
const assets = {};
for (const [route, [filename, type, binary]] of Object.entries(files)) {
  assets[route] = [type, await readFile('dist/' + filename, binary ? 'base64' : 'utf8'), !!binary];
}
await mkdir('dist/server', { recursive: true });
const worker = await readFile('worker.mjs', 'utf8');
const accounts = await readFile('accounts.mjs', 'utf8');
await writeFile('dist/server/index.js', worker.replace("import { assets } from './assets.mjs';",
  'const assets = ' + JSON.stringify(assets) + ';')
  .replace("import { customer, accountPost, redirect } from './accounts.mjs';", () => accounts));
