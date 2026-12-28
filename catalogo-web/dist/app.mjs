import { categoryFor, compareCategories, departmentFor } from './categories.mjs?v=4';
import { offerProducts, showOfferCatalog } from './offers.mjs?v=12';
import { readPdf } from './parse.mjs';
import { addProduct, setCartProducts, setCartAccount } from './cart.mjs?v=5';

const contactDialog = document.querySelector('#contact-dialog');
document.querySelector('#open-contact').addEventListener('click', () => contactDialog.showModal());

const query = document.querySelector('#query');
const order = document.querySelector('#price-order');
const showFavorites = document.querySelector('#show-favorites');
const clearFilters = document.querySelector('#clear-filters');
const filters = document.querySelector('#catalog-filters');
const backToFilters = document.querySelector('#back-to-filters');
const category = document.querySelector('#category');
const count = document.querySelector('#count');
const updated = document.querySelector('#updated');
const grid = document.querySelector('#products');
const more = document.querySelector('#more');
const template = document.querySelector('#card');
const normalize = value => value.normalize('NFD').replace(/\p{Diacritic}/gu, '').toLowerCase();
const pageSize = 60;
const excludedCodes = new Set(["430102","424952"]);
let limit = pageSize;
let catalog;
let lasBrisasUnit;
let supplementalProducts = [];
const newManfrey = {
  code: '40101', brand: 'MANFREY', name: 'DULCE DE LECHE MANFREY 200 G',
  price: '1.323,13', unit: 'unidad'
};
let photos = {};
let refreshing = false;
let favoritesKey;
let favorites = new Set();
let favoritesOnly = false;

function readFavorites(account) {
  favoritesKey = 'tumalac.favorites.v1.' + account.id;
  try {
    const codes = JSON.parse(localStorage.getItem(favoritesKey) ?? '[]');
    if (Array.isArray(codes)) favorites = new Set(codes.filter(code => typeof code === 'string'));
  } catch {}
}

function paintFavorite(button, code) {
  const saved = favorites.has(code);
  button.setAttribute('aria-pressed', String(saved));
  button.firstElementChild.textContent = saved ? '♥' : '♡';
}

function toggleFavorite(button, code) {
  if (!favorites.delete(code)) favorites.add(code);
  try { localStorage.setItem(favoritesKey, JSON.stringify([...favorites])); } catch {}
  if (favoritesOnly) {
    render();
    (grid.querySelector('.favorite-product') ?? showFavorites).focus({ preventScroll: true });
  } else {
    paintFavorite(button, code);
  }
}

function render() {
  const terms = normalize(query.value).replace(/\bcod(?:igo)?[.\s:-]*(?=\d)/g, '').trim().split(/\s+/);
  const matching = catalog.products.filter(product =>
    (!favoritesOnly || favorites.has(product.code)) &&
    (!category.value || product.category === category.value) &&
    terms.every(term => normalize(product.name + ' ' + product.code + ' ' + product.brand + ' ' + product.category).includes(term))
  );
  const fragment = document.createDocumentFragment();
  const groups = new Map();
  for (const product of matching) {
    if (!groups.has(product.category)) groups.set(product.category, []);
    groups.get(product.category).push(product);
  }
  let remaining = limit;
  const priceInCents = product => Number(product.price.replace(/[.,]/g, ''));
  const direction = order.value === 'desc' ? -1 : 1;
  let departmentSection;
  for (const [name, products] of [...groups].sort(([a], [b]) => compareCategories(a, b))) {
    if (order.value) products.sort((a, b) =>
      Number(!a.price) - Number(!b.price) ||
      (a.price && b.price ? direction * (priceInCents(a) - priceInCents(b)) : 0));
    if (remaining <= 0) break;
    const department = departmentFor(name);
    if (departmentSection?.dataset.department !== department) {
      departmentSection = document.createElement('section');
      departmentSection.className = 'catalog-department';
      departmentSection.dataset.department = department;
      const heading = document.createElement('h2');
      heading.textContent = department;
      departmentSection.append(heading);
      fragment.append(departmentSection);
    }
    const section = document.createElement('section');
    section.className = 'brand-section';
    const title = document.createElement('h3');
    title.textContent = name;
    const cards = document.createElement('div');
    cards.className = 'grid';
    for (const product of products.slice(0, remaining)) {
      const card = template.content.cloneNode(true);
      const photo = photos[product.brand + '|' + product.code];
      if (photo) {
        const frame = card.querySelector('.product-photo');
        const image = frame.querySelector('img');
        image.src = photo;
        image.addEventListener('error', () => { frame.hidden = true; }, { once: true });
        frame.hidden = false;
      }
      card.querySelector('.product-brand').textContent = product.brand;
      card.querySelector('.code').textContent = 'Cód. ' + product.code;
      card.querySelector('h4').textContent = product.name;
      card.querySelector('strong').textContent = product.price ? '$ ' + product.price : 'Precio a confirmar';
      card.querySelector('.price span').textContent = product.price ? (product.unit === 'presentación a confirmar' ? product.unit : 'x ' + product.unit) : '';
      const favorite = card.querySelector('.favorite-product');
      favorite.setAttribute('aria-label', 'Favorito: ' + product.name);
      paintFavorite(favorite, product.code);
      favorite.addEventListener('click', () => toggleFavorite(favorite, product.code));
      const addButton = card.querySelector('.add-product');
      addButton.hidden = !product.price;
      addButton.setAttribute('aria-label', 'Agregar al carrito: ' + product.name);
      addButton.addEventListener('click', () => addProduct(product));
      cards.append(card);
      remaining--;
    }
    section.append(title, cards);
    departmentSection.append(section);
  }
  grid.replaceChildren(fragment);
  count.textContent = matching.length === 0
    ? (favoritesOnly && favorites.size === 0 ? 'Todavía no guardaste favoritos. Tocá el corazón de un producto para agregarlo.' : 'No encontramos productos con esos filtros.')
    : matching.length.toLocaleString('es-AR') + (matching.length === 1 ? ' producto' : ' productos');
  more.hidden = matching.length <= limit;
  clearFilters.hidden = !(query.value || category.value || order.value || favoritesOnly);
  showFavorites.setAttribute('aria-pressed', String(favoritesOnly));
}

function useCatalog(next) {
  const sourceJuice = next.products.find(product => product.brand === 'LAS BRISAS' && product.code === '430102');
  const products = next.products.filter(product => !excludedCodes.has(product.code));
  if (lasBrisasUnit && !products.some(product => product.code === lasBrisasUnit.code)) {
    const otherJuice = products.findLastIndex(product => product.brand === lasBrisasUnit.brand);
    products.splice(otherJuice < 0 ? products.length : otherJuice + 1, 0, {
      ...lasBrisasUnit,
      price: sourceJuice?.price ?? lasBrisasUnit.price
    });
  }
  const listedCodes = new Set(products.map(product => product.code));
  products.push(...supplementalProducts.filter(product => !listedCodes.has(product.code)));
  const manfreyIndex = products.findIndex(product => product.code === newManfrey.code);
  if (manfreyIndex < 0) {
    const lastManfrey = products.findLastIndex(product => product.brand === newManfrey.brand &&
      categoryFor(product) === 'Dulces y mermeladas');
    products.splice(lastManfrey < 0 ? products.length : lastManfrey + 1, 0, newManfrey);
  } else if (!products[manfreyIndex].price) {
    products[manfreyIndex] = newManfrey;
  }
  catalog = {
    ...next,
    products: products.map(product => ({ ...product, category: categoryFor(product) }))
  };
  setCartProducts([...catalog.products.filter(product => product.price), ...offerProducts]);
  const selection = category.value;
  const groups = [...new Set(catalog.products.map(product => product.category))];
  groups.sort(compareCategories);
  const options = new Map();
  for (const name of groups) {
    const department = departmentFor(name);
    if (!options.has(department)) {
      const group = document.createElement('optgroup');
      group.label = department;
      options.set(department, group);
    }
    options.get(department).append(new Option(name, name));
  }
  category.replaceChildren(new Option('Todas', ''), ...options.values());
  if (groups.includes(selection)) category.value = selection;
  const [, date, hour, minute] = next.filename.match(/(\d{4}-\d{2}-\d{2})_(\d{2})(\d{2})/);
  const timestamp = new Date(date + 'T' + hour + ':' + minute + ':00-03:00');
  const formatted = new Intl.DateTimeFormat('es-AR', {
    dateStyle: 'medium', timeStyle: next.dateOnly ? undefined : 'short', timeZone: 'America/Argentina/Buenos_Aires'
  }).format(timestamp);
  updated.textContent = 'Último catálogo · ' + formatted + (next.dateOnly ? '' : ' h');
  render();
}

async function json(url) {
  const response = await fetch(url);
  if (response.status === 401) location.replace('/');
  if (!response.ok) throw new Error('No se pudo cargar el catálogo');
  return response.json();
}

async function refresh() {
  if (refreshing) return;
  refreshing = true;
  try {
    const latest = await json('/api/latest');
    if (latest.filename <= catalog.filename) {
      updated.textContent = updated.textContent.replace(/ · Verificación pendiente$/, '');
      return;
    }
    const pdfjs = await import('https://cdn.jsdelivr.net/npm/pdfjs-dist@5.4.624/build/pdf.mjs');
    pdfjs.GlobalWorkerOptions.workerSrc = 'https://cdn.jsdelivr.net/npm/pdfjs-dist@5.4.624/build/pdf.worker.mjs';
    const response = await fetch('/api/pdf?file=' + encodeURIComponent(latest.filename));
    if (!response.ok) throw new Error('No se pudo descargar el PDF');
    const products = await readPdf(pdfjs, new Uint8Array(await response.arrayBuffer()));
    if (products.length < 1) throw new Error('El PDF no contiene productos reconocibles');
    const next = { filename: latest.filename, products };
    useCatalog(next);
    try { localStorage.setItem('tumalac.catalog.v1', JSON.stringify(catalog)); } catch {}
  } catch {
    updated.textContent = updated.textContent.replace(/ · Verificación pendiente$/, '') + ' · Verificación pendiente';
  } finally {
    refreshing = false;
  }
}

function applyFilters() {
  limit = pageSize;
  if (catalog) render();
}

query.addEventListener('input', applyFilters);
category.addEventListener('change', applyFilters);
order.addEventListener('change', applyFilters);
showFavorites.addEventListener('click', () => {
  favoritesOnly = !favoritesOnly;
  applyFilters();
});
clearFilters.addEventListener('click', () => {
  query.value = '';
  category.value = '';
  order.value = '';
  favoritesOnly = false;
  applyFilters();
  query.focus();
});

new IntersectionObserver(([entry]) => {
  backToFilters.hidden = entry.boundingClientRect.bottom >= 0;
}).observe(filters);
backToFilters.addEventListener('click', event => {
  event.preventDefault();
  filters.scrollIntoView({ block: 'start' });
  query.focus({ preventScroll: true });
});
more.addEventListener('click', () => { limit += pageSize; render(); });

try {
  const [initial, images, account] = await Promise.all([
    json('/catalog.json?v=9'), json('/photos.json?v=10').catch(() => ({})), json('/api/account')
  ]);
  lasBrisasUnit = initial.products.find(product => product.code === '43010');
  const supplementalCodes = new Set(initial.supplementalCodes);
  supplementalProducts = initial.products.filter(product => supplementalCodes.has(product.code));
  readFavorites(account);
  setCartAccount(account);
  photos = images;
  let saved;
  try { saved = JSON.parse(localStorage.getItem('tumalac.catalog.v1')); } catch {}
  useCatalog(saved?.filename > initial.filename && saved?.products?.length ? saved : initial);
  showOfferCatalog(catalog.products, photos);
  void refresh();
  setInterval(refresh, 300000);
} catch {
  updated.textContent = 'No pudimos cargar el catálogo. Volvé a intentar recargando la página.';
}
