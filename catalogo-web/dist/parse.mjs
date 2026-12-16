export function parseCatalog(pages) {
  const products = [];
  for (const page of pages) {
    const lines = page.map(line => line.trim()).filter(Boolean);
    const heading = lines.findIndex(line => /\s\d+ productos?$/.test(line));
    const brand = lines[heading]?.replace(/\s\d+ productos?$/, "");
    if (!brand) continue;
    let name = [];
    let code;
    for (const line of lines.slice(heading + 1)) {
      if (line.includes("admtumalac@gmail.com")) break;
      const price = line.match(/^\$\s*([\d.]+,\d{2})\s*x\s+(.+)$/);
      if (price && code && name.length) {
        products.push({ brand, name: name.join(" "), code, price: price[1], unit: price[2] });
        name = [];
        code = undefined;
      } else if (/^\S+\s*CÓD\./.test(line)) {
        const [, productCode, detail] = line.match(/^(\S+?)\s*CÓD\.(.*)$/);
        code = productCode;
        if (detail.trim()) name.push(detail.trim());
      } else if (/^CÓD\./.test(line)) {
        const inline = line.match(/^CÓD\.\s*(\S+)/);
        code = inline?.[1] ?? name.pop();
      } else {
        name.push(line);
      }
    }
  }
  return products;
}

export async function readPdf(pdfjs, bytes) {
  const document = await pdfjs.getDocument({ data: bytes, isEvalSupported: false }).promise;
  try {
    const pages = [];
    for (let index = 2; index <= document.numPages; index++) {
      const page = await document.getPage(index);
      const { items } = await page.getTextContent();
      let line = "";
      const lines = [];
      for (const item of items) {
        if (typeof item.str !== "string") continue;
        line += item.str;
        if (item.hasEOL) {
          lines.push(line);
          line = "";
        }
      }
      if (line) lines.push(line);
      pages.push(lines);
      page.cleanup();
    }
    return parseCatalog(pages);
  } finally {
    await document.destroy();
  }
}
