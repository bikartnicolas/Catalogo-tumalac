import { addProduct } from './cart.mjs?v=5';

const money = new Intl.NumberFormat('es-AR', { style: 'currency', currency: 'ARS' });
const decimal = new Intl.NumberFormat('es-AR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const flyerPhotos = {
  'oferta-el-sol-capelletini': '/photos/oferta-el-sol-capelletini.webp',
  'oferta-smudis-naranja-500ml': '/photos/oferta-smudis-naranja-500ml.webp',
  'oferta-fernet': '/photos/oferta-fernet-f3.webp',
  'oferta-medianos-blancos-1': '/photos/oferta-maple-blanco.webp',
  'oferta-medianos-blancos-2': '/photos/oferta-maple-blanco.webp',
  'oferta-medianos-castanos-1': '/photos/oferta-maple-castano.webp',
  'oferta-medianos-castanos-2': '/photos/oferta-maple-castano.webp',
  'oferta-chicos-2': '/photos/oferta-maple-chico.webp',
  'oferta-chicos-3': '/photos/oferta-maple-chico.webp',
  'oferta-sardo-herbal': '/photos/oferta-sardo-herbal.webp'
};
const groups = [
  ['Agua Aguafiel', [
    ['aguafiel-5l-bulto', 'Agua sin gas Aguafiel Frutafiel 5 L', 4800, 'bulto de 2 unidades', ['429303']]
  ]],
  ['Cerveza Golden Saft', [
    ['saft-1l-bulto', 'Cerveza Golden Saft 1 L', 11000, 'bulto de 6 unidades', ['429836']]
  ]],
  ['Gaseosas Frutafiel', [
    ...[['Pomelo', '429300'], ['Cola', '429302'], ['Naranja', '429301']].map(([flavor, code]) =>
      ['frutafiel-3l-bulto-' + code, 'Gaseosa Frutafiel ' + flavor + ' 3 L', 9800, 'bulto de 6 unidades', [code]])
  ]],
  ['Pastas El Sol por próximo vencimiento', [
    ['el-sol-noquis-1kg', 'Ñoquis con papa El Sol 1 kg', 3301.86, 'unidad', ['429945'], 'Por próximo vencimiento. Antes $4.127,33.'],
    ['el-sol-noquis-500g', 'Ñoquis con papa El Sol 500 g', 1845.42, 'unidad', ['429946'], 'Por próximo vencimiento. Antes $2.306,78.'],
    ['el-sol-fideos-huevo', 'Fideos al huevo El Sol 500 g', 2134.91, 'unidad', ['429942'], 'Por próximo vencimiento. Antes $2.583,24.'],
    ['el-sol-capelletini', 'Capelletini de jamón y queso El Sol 500 g', 2228.83, 'unidad', [], 'Por próximo vencimiento. Antes $2.786,04.']
  ]],
  ['Bebidas', [
    ['fernet', 'Fernet F-3 1 L', 1088, 'unidad'],
    ['saft', 'Cerveza Golden Saft 1 L', 2011, 'unidad', ['429836']],
    ...[['Cola','429302'],['Pomelo','429300'],['Lima limón','429299'],['Naranja','429301']].map(([flavor, code]) =>
      ['frutafiel-' + code, 'Frutafiel ' + flavor + ' 3 L', 1860, 'unidad', [code]])
  ]],
  ['Leche Manfrey', [
    ['manfrey-entera-1l', 'Leche Manfrey entera 1 L', 1336, 'sachet', ['30110']],
    ['manfrey-desc-1l', 'Leche Manfrey parcialmente descremada 1 L', 1336, 'sachet', ['429756']]
  ]],
  ['Jugos Las Brisas', [
    ['las-brisas-4-bultos', 'Las Brisas · 1 bulto de cada sabor', 32131.68, 'lote de 4 bultos', ['43010','430101'],
      '5% de descuento · $2.008,23 por unidad (lista $2.113,93). Incluye naranja, limón con jengibre y menta, multifruta y naranja con frutilla. 16 unidades en total.'],
    ['las-brisas-10-bultos', 'Las Brisas · 10 bultos surtidos', 71873.60, 'lote de 10 bultos', ['430100','430114'],
      '15% de descuento · $1.796,84 por unidad (lista $2.113,93). Sabores surtidos, 40 unidades en total.']
  ]],
  ['Dulce de leche Granja de Oro', [
    ['granja-de-oro-400g', 'Dulce de leche Granja de Oro 400 g', 1770, 'unidad', ['428272'],
      'Antes $2.013,44. Consultá por precio comprando por cantidad.']
  ]],
  ['Turrones y garrapiñadas', [
    ['lheritier-turron-miel-250g', 'Turrón de maní con miel Lheritier 250 g', 2821.42, 'unidad', ['429821'],
      '15% de descuento. Antes $3.319,32. Consultá por precio comprando por cantidad.'],
    ['fiestitas-turron-miel-100g', 'Turrón de maní con miel Fiestitas en Familia 100 g', 1043.42, 'unidad', ['429820'],
      '15% de descuento. Antes $1.227,55. Consultá por precio comprando por cantidad.'],
    ['lheritier-garrapinada-almendras-80g', 'Garrapiñada de almendras Lheritier 80 g', 2658.37, 'unidad', ['429812'],
      '15% de descuento. Antes $3.127,49. Consultá por precio comprando por cantidad.'],
    ['familia-garrapinada-mani-80g', 'Garrapiñada de maní Fiestas en Familia 80 g', 708.53, 'unidad', ['429813'],
      '15% de descuento. Antes $833,56. Consultá por precio comprando por cantidad.'],
    ['familia-mani-banado-80g', 'Maní bañado Fiestas en Familia 80 g', 1072.48, 'unidad', ['429815'],
      '15% de descuento. Antes $1.261,74. Consultá por precio comprando por cantidad.']
  ]],
  ['Biba y Smudis', [
    ['biba-almendras-500ml', 'Bebida de almendras Biba sin azúcar 500 ml', 1342.92, 'unidad', ['428749'],
      '15% de descuento. Antes $1.579,90. Consultá por precio comprando por cantidad.'],
    ['smudis-naranja-500ml', 'Jugo 100% de naranja Smudis 500 ml', 1585.53, 'unidad', [],
      '15% de descuento. Antes $1.865,33. Consultá por precio comprando por cantidad.']
  ]],
  ['Obleas rellenas ATB', [
    ['atb-obleas-12-mas-1', 'Obleas rellenas ATB · 12 + 1 gratis', 8793.84, 'lote de 13 obleas', ['429830','429831'],
      'Pagás 12 a $732,82 cada una y recibís 13. Equivale a $676,45 por oblea. Sabores del flyer: limón, frutilla, vainilla y chocolate.']
  ]],
  ['Tomate Cayfar y combos', [
    ['cayfar-10', 'Tomate triturado Cayfar', 116560, 'lote de 10 latas', ['40'], '10 latas de 8 kg a $11.656 cada una'],
    ['cayfar-cerdo', 'Tomate Cayfar + fiambre de cerdo cocido Don Alejandro', 52963, 'combo', ['40','428063']],
    ['cayfar-pollo', 'Tomate Cayfar + fiambre cocido de pollo para emparedados Don Alejandro', 34055, 'combo', ['40','427765']]
  ]],
  ['Pancetas Buenas Sierras', [
    ['panceta-salada', 'Panceta salada Buenas Sierras', 19585, 'kg', ['430116']],
    ['panceta-ahumada', 'Panceta ahumada con cuero Buenas Sierras', 19585, 'kg', ['430115']]
  ]],
  ['Huevos medianos', [
    ['medianos-blancos-1', 'Huevos medianos blancos', 5500, 'maple'],
    ['medianos-blancos-2', 'Huevos medianos blancos', 10000, 'lote de 2 maples'],
    ['medianos-castanos-1', 'Huevos medianos castaños', 6000, 'maple'],
    ['medianos-castanos-2', 'Huevos medianos castaños', 11000, 'lote de 2 maples']
  ]],
  ['Quesos sardos', [
    ['sardo-pintado', 'Sardo Gauchito pintado', 17735, 'kg', ['166']],
    ['sardo-sin-pintar', 'Sardo Gauchito sin pintar', 17735, 'kg', ['167']],
    ['sardo-herbal', 'Sardo Herbal', 13842, 'kg']
  ]],
  ['Huevos chicos', [
    ['chicos-2', 'Huevos chicos · 30 unidades por maple', 9000, 'lote de 2 maples', [], 'Hasta 6 maples por persona', { maples: 2 }],
    ['chicos-3', 'Huevos chicos · 30 unidades por maple', 12000, 'lote de 3 maples', [], 'Hasta 6 maples por persona', { maples: 3 }]
  ]],
  ['Frutafiel Pomelo mayorista', [
    ['pomelo-5mas1', 'Frutafiel Pomelo · 5 bultos + 1 gratis', 55820.16, 'promo', ['429300'], '36 unidades · equivalente anunciado de $1.550,56 por unidad']
  ]]
].map(([title, entries]) => ({
  title,
  entries: entries.map(([id, name, amount, unit, photoCodes = [], detail = '', extra = {}]) => ({
    code: 'oferta-' + id, name, price: decimal.format(amount), unit,
    photoCodes, detail, offer: true, ...extra
  }))
}));

export const offerProducts = groups.flatMap(group => group.entries);

export function showOfferCatalog(catalog, photos) {
  const panel = document.querySelector('#offers');
  const current = document.querySelector('#offer-current');
  const all = document.querySelector('#all-offers');
  const previous = document.querySelector('#offer-prev');
  const next = document.querySelector('#offer-next');
  const catalogByCode = new Map(catalog.map(product => [product.code, product]));
  const playback = document.querySelector('#offer-autoplay');
  const liveGroup = document.querySelector('.offer-group');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const hover = matchMedia('(hover: hover)');
  let active = 0;
  let paused = motion.matches;
  let timer;

  function card(product, withPhoto) {
    const node = document.querySelector('#offer-card').content.firstElementChild.cloneNode(true);
    node.querySelector('h4').textContent = product.name;
    node.querySelector('.offer-price').textContent = money.format(Number(product.price.replaceAll('.', '').replace(',', '.')));
    node.querySelector('.offer-unit').textContent = 'por ' + (product.byWeight ? 'kg' : product.unit);
    const detail = node.querySelector('.offer-detail');
    detail.textContent = product.detail;
    detail.hidden = !product.detail;
    const media = node.querySelector('.offer-media');
    if (withPhoto) {
      for (const code of product.photoCodes) {
        const entry = catalogByCode.get(code);
        const source = entry && photos[entry.brand + '|' + code];
        if (!source) continue;
        const image = new Image();
        image.src = source;
        image.alt = '';
        image.loading = 'lazy';
        media.append(image);
      }
    }
    const flyerPhoto = flyerPhotos[product.code];
    if (withPhoto && flyerPhoto) {
      const image = new Image();
      image.src = flyerPhoto;
      image.alt = 'Imagen ilustrativa de ' + product.name;
      media.classList.add('offer-flyer-photo');
      media.append(image);
    }
    media.hidden = !media.childElementCount;
    const button = node.querySelector('button');
    button.setAttribute('aria-label', 'Agregar oferta: ' + product.name + ', ' + product.unit);
    button.addEventListener('click', () => {
      const message = addProduct(product);
      if (node.closest('dialog')) document.querySelector('#offers-feedback').textContent = message;
    });
    return node;
  }

  function renderSlide() {
    const { title, entries } = groups[active];
    document.querySelector('#offer-group').textContent = title;
    document.querySelector('#offer-position').textContent = (active + 1) + ' de ' + groups.length;
    const select = document.querySelector('#offer-variant');
    select.replaceChildren(...entries.map((product, index) =>
      new Option(product.name + ' · ' + product.unit, String(index))));
    select.parentElement.hidden = entries.length === 1;
    select.onchange = () => current.replaceChildren(card(entries[Number(select.value)], true));
    current.replaceChildren(card(entries[0], true));
  }

  function move(direction, automatic = false) {
    liveGroup.setAttribute('aria-live', automatic ? 'off' : 'polite');
    active = (active + direction + groups.length) % groups.length;
    renderSlide();
    scheduleAdvance();
  }

  function scheduleAdvance() {
    clearTimeout(timer);
    const focus = document.activeElement;
    if (paused || document.hidden || document.querySelector('dialog[open]') ||
        (hover.matches && panel.matches(':hover')) ||
        (focus !== playback && panel.contains(focus))) return;
    timer = setTimeout(() => {
      if (!document.querySelector('dialog[open]')) move(1, true);
    }, 5000);
  }

  function updatePlayback() {
    playback.textContent = paused ? 'Reanudar carrusel' : 'Pausar carrusel';
    scheduleAdvance();
  }

  playback.addEventListener('click', () => {
    paused = !paused;
    updatePlayback();
  });
  motion.addEventListener('change', () => {
    paused = motion.matches;
    updatePlayback();
  });
  panel.addEventListener('pointerenter', scheduleAdvance);
  panel.addEventListener('pointerleave', scheduleAdvance);
  panel.addEventListener('focusin', scheduleAdvance);
  panel.addEventListener('focusout', () => setTimeout(scheduleAdvance, 0));
  document.addEventListener('visibilitychange', scheduleAdvance);
  document.querySelectorAll('dialog').forEach(dialog => {
    dialog.addEventListener('close', scheduleAdvance);
  });
  previous.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  document.querySelector('#show-all-offers').addEventListener('click', () => {
    if (!all.childElementCount) {
      for (const { title, entries } of groups) {
        const section = document.createElement('section');
        const heading = document.createElement('h3');
        heading.textContent = title;
        const list = document.createElement('div');
        list.className = 'offer-list';
        list.append(...entries.map(product => card(product, true)));
        section.append(heading, list);
        all.append(section);
      }
    }
    document.querySelector('#offers-dialog').showModal();
  });
  renderSlide();
  panel.hidden = false;
  updatePlayback();
}
