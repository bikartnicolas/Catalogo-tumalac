const normalize = value => value.normalize('NFD').replace(/\p{Diacritic}/gu, '').toUpperCase();
const rules = [
  ['Yogures', /\bYOGU(?:R|RT|RES)\b/],
  ['Quesos', /^(?:VANGUARD\s+)?(?:QUESOS?|MOZZARELLA|Q\.?\s*RALLADO|Q\.?\s*UNTABLE)\b/],
  ['Leches y bebidas vegetales', /^(?:LECHE|CHOCOLATADA|BIBA)\b/],
  ['Mantecas y cremas', /^(?:MANTECA|CREMA|CREMAC)\b/],
  ['Dulces y mermeladas', /^(?:DULCE\s+DE?\s*LECHE|DULCE\s+LECHE|DULCES? MONOPORCION|MERMEL|MERM\b|MIEL\b|BATATA\b|MEMBRILLO\b|CAJON\s+(?:BATATA|MEMBRILLO)|PASTA DE MANI)/],
  ['Fiambres y embutidos', /^(?:FIAMBRE|JAMON|MORTADELA|SALAME|SALAMIN|PANCETA|SALCHICH|BONDIOLA|LEBERWURST|PECHUGA|PECHERA|MORCILLA|CHORIZO|F\. COC|LOMO\s)/],
  ['Pastas y tapas', /^(?:FIDEOS?|RAVIOLES|NOQUIS|SPAGHETTI|TALLARIN|TIRABUZONES?|RIGATTI|MOSTACHOLES?|CINTA ARGENTINA|MASA PARA LASAGNAS|TAPAS|PASCUALINA|CASERITOS|PASTA SECA)\b/],
  ['Aceites, vinagres y aderezos', /^(?:ACEITE|VINAGRE|ACETO|MAYONESA|MOSTAZA|OLIVA|OLIVE)\b/],
  ['Condimentos, especias y sal', /^(?:SAL|CALDO|PIMIENTA|CONDIMENTO|AJO|LAUREL|CANELA|AJI|CHIMICHURRI|PIMENTON|ANIS|COND\.?|ADOBO|COMINO|OREGANO|PROVENZAL|ALBAHACA|CEBOLLA|PEREJIL|ROMERO|AZAFRAN|ESPECIES|CURCUMA|CURRY)\b/],
  ['Tomates y salsas', /^(?:TOMATES?|PURE DE TOMATE|SALSA)\b/],
  ['Aceitunas y encurtidos', /^(?:ACEITUNAS?|PICKLES?|PEPINILLOS?|CEBOLLITAS?|AJIES)\b/],
  ['Arroz, legumbres y granos', /^(?:ARROZ|LENTEJAS?|ARVEJAS?|GARBANZOS?|POROTOS|MAIZ|JARDINERA|CHOCLO)\b/],
  ['Harinas y repostería', /^(?:HARINA|PREM|BICARBONATO|ESENCIA|CACAO|NESQUIK|BIZCOCHUELO|POLVO PARA HORNEAR)\b/],
  ['Frutas, verduras y conservas', /^(?:COCTEL|DURAZNOS?|PERAS?|ANANAS?|PALMITOS?|CHAMPIGNONES?|MORRON(?:ES)?|FRUTILLAS|ESPARRAGOS|CEREZAS?|ATUN|LOMITO DE ATUN|ACAPULCO|FILET)\b/],
  ['Frutos secos y semillas', /^(?:MIX|CHIA|SEMILLAS?|COCO|NUEZ|NUECES|ALMENDRAS?|PISTACHOS?|CASTANA|MANI|AVELLANAS|BAYAS|ARANDANOS?|PASA)\b/],
  ['Azúcar y endulzantes', /^(?:AZUCAR|ENDULZANTE|EDULCORANTE|INDEPENDENCIA AZUCAR)\b/],
  ['Yerba, café e infusiones', /^(?:YERBA|TE|CAFE|CAPPUCHINO|CEBADA|MALTA|MATE|FILTRO PAPEL)\b/],
  ['Galletitas, tostadas y panificados', /^(?:GALLETAS?|GALLET|GALLETITAS|CINTITAS?|PEPAS|SURTIPEPAS|RELLENAS?|TOSTADAS?|TOST|FRUTIGRAN|FRUTIGRAM|BUDIN|COOKIES|BIZC|BIZCOCHOS?|VAINILLAS?|POLVORONES|SEMOLADAS|PAN|LARGUITAS)\b/],
  ['Cereales y avena', /^(?:AVENA|GRANOLA|COPOS|SALVADO DE AVENA)\b/],
  ['Snacks', /^(?:SNACK|PAPAS|CHIPS|PALITOS|ARITOS|BALONCITOS|BOCADITOS?|TRIANGULO|SKARCHITOS)\b/],
  ['Golosinas y alfajores', /^(?:ALFAJORES?|ALFAJOR|ALF|OBLEAS?|TURRON|CARAMELOS?|CAR\.|GOMITAS|GARRAPINADA|GARRAPINA|CHUP|CHUPETIN|CHUPETON|BABY DOLL|PICO DULCE|PELADILLAS|CUBANITOS|BROWNIE|MERENGUES|CHOCOLINO)\b/],
  ['Postres y gelatinas', /^(?:POSTRE|FLAN|GELATINA|MOUSSE)\b/],
  ['Jugos, gaseosas y aguas', /\b(?:JUGOS?|GASEOSAS?|ISOTONICA|AGUA MINERAL)\b/],
  ['Cervezas y vinos', /\b(?:CERVEZA|VINO|MALBEC|MALBEL|CABERNET|CAB SAUV|FERNET)\b/]
];

const specialized = [
  ['Alimento y accesorios para mascotas', /UPPER CROCK|MASTER CROCK|SIMPLI CROCK/],
  ['Bazar y utensilios', /^LA PORTENA$/],
  ['Accesorios de limpieza', /^SAMANTHA$/],
  ['Limpieza y lavado', /^(?:BORA|GIGANTE|JARDIN|MULTIMAX|X-5)$/],
  ['Papel y descartables', /^(?:ELEGANTE|FELPITA|SULLEG)$/],
  ['Higiene personal', /^(?:HADIBELL|VERITAS|VO5)$/]
];

const fallback = [
  ['Condimentos, especias y sal', /ALICANTE|CENTURION|CELUSAL|GENSER|COLOSAL/],
  ['Aceites, vinagres y aderezos', /ALCAZAR|LA TOSCANA|LIVIAN|NATURA/],
  ['Aceitunas y encurtidos', /OLIVARES DEL CESAR/],
  ['Frutas, verduras y conservas', /CUMANA|ALCO|CANALE|INALPA|DONA PUPA|GENTLEMAN/],
  ['Fiambres y embutidos', /DON ALEJANDRO|PROBO|CAMPO AUSTRAL|FRIGORIFICO|BUENAS SIERRAS/],
  ['Galletitas, tostadas y panificados', /TEREPIN|MAFALDA|NEOSOL|GRANIX|TOSTEX/],
  ['Snacks', /DON MARCOS|DULXELITOS/],
  ['Golosinas y alfajores', /ATB|DELUXE|LHERITIER/],
  ['Dulces y mermeladas', /ORIETA|PUELO|ENTRENUTS/],
  ['Yerba, café e infusiones', /LA VIRGINIA|EL POCILLO|MANANITA|ENCUENTRO/],
  ['Cervezas y vinos', /SELADA/],
  ['Jugos, gaseosas y aguas', /FRUTAFIEL|LAS BRISAS|TUTTI/]
];

function match(ruleset, value) {
  return ruleset.find(([, pattern]) => pattern.test(value))?.[0];
}

export function categoryFor(product) {
  const brand = normalize(product.brand);
  const name = normalize(product.name).trim();
  if (brand === 'LA PORTENA') {
    if (/^CEPILLO (?:DENTAL|DE UNA)|^ESPONJA EXFOLIANTE/.test(name)) return 'Higiene personal';
    if (/^(?:BALDE|BROCHES|BARREHOJA|FRANELA|GUANTE|PULVERIZAD|CABO|CESTO P\/ROPA|ESCOB|MOPA|REJILLA|CEPILLO LAVA|CEPILLO HIDRO|SOPAP|ESPONJA|LIMPIAVIDRIOS|SECADOR|BOLSA (?:DE )?RESIDUO|RECIPIENTE RESIDUO|FUENTON|BATEA)/.test(name)) {
      return 'Accesorios de limpieza';
    }
  }
  if (brand === 'GRIMALDI' && !/^BIZCOCHOS?\b/.test(name)) return 'Pastas y tapas';
  return match(specialized, brand) ??
    match(rules, name) ??
    match(fallback, brand) ??
    'Otros productos';
}

const departments = [
  ['Alimentos y bebidas', [
    'Quesos', 'Yogures', 'Leches y bebidas vegetales', 'Mantecas y cremas',
    'Fiambres y embutidos', 'Pastas y tapas', 'Tomates y salsas',
    'Aceites, vinagres y aderezos', 'Condimentos, especias y sal',
    'Aceitunas y encurtidos', 'Frutas, verduras y conservas',
    'Arroz, legumbres y granos', 'Harinas y repostería', 'Cereales y avena',
    'Frutos secos y semillas', 'Dulces y mermeladas', 'Azúcar y endulzantes',
    'Galletitas, tostadas y panificados', 'Snacks', 'Golosinas y alfajores',
    'Postres y gelatinas', 'Yerba, café e infusiones',
    'Jugos, gaseosas y aguas', 'Cervezas y vinos'
  ]],
  ['Limpieza e higiene', [
    'Limpieza y lavado', 'Accesorios de limpieza', 'Papel y descartables', 'Higiene personal'
  ]],
  ['Hogar y bazar', ['Bazar y utensilios']],
  ['Mascotas', ['Alimento y accesorios para mascotas']]
];
const orderedCategories = departments.flatMap(([, categories]) => categories);

export function departmentFor(category) {
  return departments.find(([, categories]) => categories.includes(category))?.[0] ?? 'Otros productos';
}

export function compareCategories(a, b) {
  const rank = label => orderedCategories.indexOf(label) + 1 || orderedCategories.length + 1;
  return rank(a) - rank(b) || a.localeCompare(b, 'es-AR');
}
