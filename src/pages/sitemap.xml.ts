import type { APIRoute } from 'astro';
import { publications } from '../data/publications';

// Pages to offer to search engines. Wedding pages and /thoughts/ (not in the menu) are left out on purpose.
// Add a page here when it goes in the menu. Paper pages come from `page` in publications.ts.
const paired = ['/', '/research/', '/publications/', '/about/', '/cv/'];

export const GET: APIRoute = ({ site }) => {
  const abs = (path: string) => new URL(path, site).href;
  const both = paired.flatMap((path) => {
    const en = abs(path);
    const ko = abs(`/ko${path}`);
    const links = [['en', en], ['ko', ko], ['x-default', en]]
      .map(([lang, href]) => `<xhtml:link rel="alternate" hreflang="${lang}" href="${href}"/>`).join('');
    return [en, ko].map((loc) => `<url><loc>${loc}</loc>${links}</url>`);
  });
  const papers = publications.flatMap((p) => (p.page ? [`<url><loc>${abs(p.page)}</loc></url>`] : []));
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${[...both, ...papers].join('\n')}
</urlset>
`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
