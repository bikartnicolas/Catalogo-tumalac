let storageKey;
let account;
const whatsapp = 'https://wa.me/5492284716374';
const send = document.querySelector('#cart-send');
const copyOrder = document.querySelector('#cart-copy');
const orderText = document.querySelector('#order-text');
const maximum = 9999;
const money = new Intl.NumberFormat('es-AR', { style: 'currency', currency: 'ARS' });
const dialog = document.querySelector('#cart');
const open = document.querySelector('#open-cart');
const close = document.querySelector('#close-cart');
const count = document.querySelector('#cart-count');
const summary = document.querySelector('#cart-summary');
const items = document.querySelector('#cart-items');
const empty = document.querySelector('#cart-empty');
const totals = document.querySelector('#cart-totals');
const total = document.querySelector('#cart-total');
const pendingWeight = document.querySelector('#pending-weight');
const clear = document.querySelector('#clear-cart');
const feedback = document.querySelector('#cart-feedback');
const template = document.querySelector('#cart-item');
const draftItems = document.querySelector('#cart-draft-items');
const draftEmpty = document.querySelector('#cart-draft-empty');
const draftTotal = document.querySelector('#cart-draft-total');
const draftAmount = document.querySelector('#cart-draft-amount');
const displayQuantity = new Intl.NumberFormat('es-AR', { maximumFractionDigits: 3 });
let products = new Map();
let feedbackTimeout;
let quantities = new Map();

export function setCartAccount(profile) {
  account = profile;
  storageKey = 'tumalac.cart.v1.' + profile.id;
  try {
    const entries = JSON.parse(localStorage.getItem(storageKey) ?? '[]');
    quantities = new Map(entries.filter(entry => Array.isArray(entry) &&
      typeof entry[0] === 'string' && Number.isFinite(entry[1]) &&
      entry[1] > 0 && entry[1] <= maximum));
  } catch {}
  if (dialog.open) renderItems();
  else updateSummary();
}

function save() {
  if (storageKey) {
    try { localStorage.setItem(storageKey, JSON.stringify([...quantities])); } catch {}
  }
}

function announce(message) {
  feedback.textContent = message;
  feedback.classList.add('visible');
  clearTimeout(feedbackTimeout);
  feedbackTimeout = setTimeout(() => feedback.classList.remove('visible'), 2200);
}

function priceInCents(product) {
  return Number(product.price.replace(/[.,]/g, ''));
}

function subtotal(code, quantity) {
  const product = products.get(code);
  return product && !product.byWeight ? Math.round(priceInCents(product) * quantity) : 0;
}

function quantityLimit(code) {
  const maples = products.get(code)?.maples;
  if (!maples) return maximum;
  let otherMaples = 0;
  for (const [other, quantity] of quantities) {
    if (other !== code) otherMaples += (products.get(other)?.maples ?? 0) * quantity;
  }
  return Math.max(0, Math.floor((6 - otherMaples) / maples));
}

function lineAmount(code, quantity) {
  return products.get(code)?.byWeight ? 'Total según peso' : money.format(subtotal(code, quantity) / 100);
}

function setQuantity(code, quantity) {
  if (quantity > 0) quantities.set(code, quantity);
  else quantities.delete(code);
  save();
  updateSummary();
}

function updateSummary() {
  const size = quantities.size;
  const label = size === 1 ? '1 producto' : size + ' productos';
  count.textContent = size;
  count.setAttribute('aria-label', label);
  summary.textContent = size ? label : '';
  total.value = money.format([...quantities].reduce(
    (amount, [code, quantity]) => amount + subtotal(code, quantity), 0
  ) / 100);
  pendingWeight.hidden = ![...quantities.keys()].some(code => products.get(code)?.byWeight);
  for (const input of items.querySelectorAll('.cart-quantity[data-offer-code]')) {
    input.max = quantityLimit(input.dataset.offerCode);
  }
  empty.hidden = size !== 0;
  totals.hidden = size === 0;
  clear.hidden = size === 0;
  send.disabled = !account || ![...quantities.keys()].some(code => products.has(code));
  copyOrder.hidden = true;

  const draft = document.createDocumentFragment();
  for (const [code, quantity] of quantities) {
    const product = products.get(code);
    const item = document.createElement('li');
    const name = document.createElement('strong');
    const detail = document.createElement('span');
    name.textContent = product?.name ?? 'Producto ' + code;
    detail.textContent = product
      ? displayQuantity.format(quantity) + ' ' + product.unit + ' · ' + lineAmount(code, quantity)
      : 'Fuera del catálogo';
    item.append(name, detail);
    if (product) {
      const controls = document.createElement('div');
      controls.className = 'draft-quantity';
      const step = product.unit === 'kg' ? 0.5 : 1;
      for (const change of [-step, step]) {
        const button = document.createElement('button');
        button.type = 'button';
        button.textContent = change < 0 ? '−' : '+';
        button.dataset.change = change < 0 ? 'less' : 'more';
        button.setAttribute('aria-label', (change < 0 ? 'Restar ' : 'Sumar ') +
          displayQuantity.format(step) + ' ' + product.unit + ' de ' + product.name);
        button.disabled = change > 0 && quantity >= quantityLimit(code);
        button.addEventListener('click', () => {
          const index = Array.prototype.indexOf.call(draftItems.children, item);
          const nextQuantity = Math.min(quantityLimit(code), Math.round((quantity + change) * 1000) / 1000);
          setQuantity(code, nextQuantity);
          const nextItem = draftItems.children[index] ?? draftItems.lastElementChild;
          const nextButton = nextItem?.querySelector('[data-change="' + button.dataset.change + '"]:enabled');
          (nextButton ?? nextItem?.querySelector('button:enabled') ?? open).focus({ preventScroll: true });
        });
        controls.append(button);
      }
      item.append(controls);
    }
    draft.append(item);
  }
  draftItems.replaceChildren(draft);
  draftEmpty.hidden = size !== 0;
  draftTotal.hidden = size === 0;
  draftAmount.textContent = total.value;
}

function renderItems() {
  const fragment = document.createDocumentFragment();
  for (const [code, quantity] of quantities) {
    const product = products.get(code);
    const row = template.content.firstElementChild.cloneNode(true);
    const name = product?.name ?? 'Producto ' + code;
    row.querySelector('h3').textContent = name;
    row.querySelector('.cart-item-price').textContent = product
      ? (product.offer ? 'Oferta · ' : 'Cód. ' + code + ' · ') + money.format(priceInCents(product) / 100) + ' x ' + (product.byWeight ? 'kg' : product.unit)
      : 'Ya no figura en el catálogo. Queda fuera del total.';
    const remove = row.querySelector('.remove-item');
    remove.setAttribute('aria-label', 'Quitar: ' + name);
    remove.addEventListener('click', () => {
      const following = row.nextElementSibling ?? row.previousElementSibling;
      row.remove();
      setQuantity(code, 0);
      (following?.querySelector('.remove-item') ?? close).focus();
    });
    const controls = row.querySelector('.cart-item-controls');
    if (product) {
      const input = row.querySelector('.cart-quantity');
      const lineTotal = row.querySelector('.cart-subtotal');
      if (product.unit === 'kg') {
        input.min = '0.001';
        input.step = '0.001';
        input.inputMode = 'decimal';
      }
      input.setAttribute('aria-label', 'Cantidad de ' + name + ' en ' + product.unit);
      input.value = quantity;
      if (product.maples) input.dataset.offerCode = code;
      row.querySelector('.cart-unit').textContent = product.unit;
      lineTotal.textContent = lineAmount(code, quantity);
      input.addEventListener('input', () => {
        if (!input.validity.valid || !Number.isFinite(input.valueAsNumber)) return;
        lineTotal.textContent = lineAmount(code, input.valueAsNumber);
        setQuantity(code, input.valueAsNumber);
      });
      input.addEventListener('change', () => {
        input.value = quantities.get(code);
      });
      input.addEventListener('blur', () => {
        input.value = quantities.get(code);
      });
    } else {
      controls.hidden = true;
    }
    fragment.append(row);
  }
  items.replaceChildren(fragment);
  updateSummary();
}

export function addProduct(product) {
  const oldQuantity = quantities.get(product.code) ?? 0;
  const nextQuantity = Math.min(quantityLimit(product.code), Math.round((oldQuantity + 1) * 1000) / 1000);
  if (nextQuantity <= oldQuantity) {
    const message = product.maples ? 'La oferta de huevos chicos permite hasta 6 maples por persona.' : 'Llegaste al máximo para este producto.';
    announce(message);
    return message;
  }
  setQuantity(product.code, nextQuantity);
  const message = 'Agregaste ' + product.name + ' al carrito.';
  announce(message);
  return message;
}

export function setCartProducts(currentProducts) {
  products = new Map(currentProducts.map(product => [product.code, product]));
  if (dialog.open) renderItems();
  else updateSummary();
}

send.addEventListener('click', () => {
  const lines = [];
  for (const [code, quantity] of quantities) {
    const product = products.get(code);
    if (!product) continue;
    const description = product.offer ? '(oferta)' : '(cód. ' + code + ')';
    const amount = money.format(priceInCents(product) / 100);
    const countLabel = displayQuantity.format(quantity) + ' × ' + product.unit;
    const line = product.byWeight
      ? countLabel + ' · ' + amount + ' por kg · total según peso'
      : countLabel + ' a ' + amount + ' = ' + lineAmount(code, quantity);
    lines.push('• ' + product.name + ' ' + description + '\n' + line +
      (product.detail ? '\n' + product.detail : ''));
  }
  if (!account || !lines.length) return;
  const message = [
    '*Pedido desde el catálogo TUMALAC*',
    'Cliente: ' + account.name + '\nTeléfono: ' + account.phone + '\nCorreo: ' + account.email,
    lines.join('\n\n'),
    '*Total estimado: ' + total.value + '*' + (pendingWeight.hidden ? '' : '\nOfertas pendientes de pesaje excluidas del total.')
  ].join('\n\n');
  const link = whatsapp + '?text=' + encodeURIComponent(message);
  if (link.length > 4000) {
    orderText.value = message;
    copyOrder.hidden = false;
    orderText.focus();
    orderText.select();
    return;
  }
  window.open(link, '_blank', 'noopener,noreferrer');
});

open.addEventListener('click', () => {
  renderItems();
  dialog.showModal();
});
close.addEventListener('click', () => dialog.close());
document.querySelector('#keep-shopping').addEventListener('click', () => dialog.close());
clear.addEventListener('click', () => {
  if (!window.confirm('¿Querés quitar todos los productos del carrito?')) return;
  quantities.clear();
  save();
  renderItems();
  close.focus();
});
updateSummary();
