import type { Publication } from './publications';

// Full proceedings names, as written in the CV. Keyed by `v` in publications.ts.
const proceedings: Record<string, string> = {
  'HCI Korea 2027': 'Proceedings of HCI Korea 2027',
  'ASSETS ’26': 'Proceedings of the 28th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS ’26)',
  'ASSETS ’25': 'Proceedings of the 27th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS ’25)',
  'ASSETS ’24': 'Proceedings of the 26th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS ’24)',
  'SIGIR ’26': 'Proceedings of the 49th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR ’26)',
  'SIGIR ’25': 'Proceedings of the 48th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR ’25)',
  'SIGIR ’24': 'Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR ’24)',
  'CHI ’26': 'Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI ’26)',
  'CHI ’25': 'Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI ’25)',
  'CHI EA ’26': 'Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA ’26)',
  'CHI EA ’25': 'Proceedings of the Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA ’25)',
  'CHI EA ’24': 'Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA ’24)',
  'IUI ’26': 'Proceedings of the 31st International Conference on Intelligent User Interfaces (IUI ’26)',
  'IUI ’25 Companion': 'Companion Proceedings of the 30th International Conference on Intelligent User Interfaces (IUI ’25 Companion)',
  'PARTICIPATE-AI Workshop at IUI ’26': 'PARTICIPATE-AI Workshop at IUI ’26',
  'UIST Adjunct ’25': 'Adjunct Proceedings of the 38th Annual ACM Symposium on User Interface Software and Technology (UIST Adjunct ’25)',
  'ITS 2026': 'Proceedings of the 22nd International Conference on Intelligent Tutoring Systems (ITS 2026)',
  'AIED 2026': 'Proceedings of the 27th International Conference on Artificial Intelligence in Education (AIED 2026)',
  'HCII 2026': 'HCI International 2026 Posters (HCII 2026)',
};

// Full author names, in the order of `a` in publications.ts. Keyed by DOI, or by title when there is no DOI.
// Papers not listed here fall back to the initials in `a`.
const fullNames: Record<string, string> = {
  'Mentioned but Not Described: Divorce in the Persona Narratives of Nemotron-Personas-Korea': 'Hyungwoo Song, Hana Oh, Bongwon Suh',
  'Pick a Narrative, Pick a Conclusion: Narratives Push Synthetic Responses Either Way': 'Hyungwoo Song, Jueon Lee, Bongwon Suh',
  '10.1145/3797867.3828985': 'Hyungwoo Song, Minjeong Shin, Jaehoon Choi, Yeonjoon Kim, Kyochul Jang, Bongwon Suh, Hyunggu Jung',
  '10.1145/3708557.3716366': 'Hyungwoo Song, Minjeong Shin, Yeonjoon Kim, Kyochul Jang, Jaehoon Choi, Hyunggu Jung, Bongwon Suh',
  '10.1145/3663547.3759732': 'Hyungwoo Song, Jaehoon Choi, Minjeong Shin, Bongwon Suh, Hyunggu Jung',
  '10.1145/3706598.3714178': 'Kyusik Kim, Hyungwoo Song, Jeongwoo Ryu, Changhoon Oh, Bongwon Suh',
  '10.1145/3613905.3651102': 'Hyungwoo Song, Kyusik Kim, Kitae Kim, Jeongwoo Ryu, Bongwon Suh',
  '10.1145/3805712.3809984': 'Hyungwoo Song, Kyusik Kim, Hyeonseok Jeon, Minjeong Shin, Bongwon Suh',
  '10.1145/3772363.3798494': 'Jeongwoo Ryu, Hyungwoo Song, Junghwan Kim, Kieun Park, Bongwon Suh',
  '10.1145/3663548.3675629': 'Hyungwoo Song, Minjeong Shin, Hyehyun Chu, Jiin Hong, Jaechan Lee, Jinsu Eun, Hajin Lim',
  '10.1007/978-3-032-30552-7_45': 'Hyungwoo Song, Jeongha Kim, Minju Kim, Hyunggu Jung',
  '10.1007/978-3-032-29760-0_48': 'Hyungwoo Song, Kieun Park, Bongwon Suh',
  '10.1145/3772318.3790752': 'Hyungwoo Song, Jeongha Kim, Minju Kim, Duhyung Kwak, Minjeong Shin, Bongwon Suh, Hyunggu Jung',
  '10.1145/3626772.3657969': 'Kyusik Kim, Hyungwoo Song, Bongwon Suh',
  '10.1145/3706599.3719728': 'Kieun Park, Hyungwoo Song, Seungbae Seo, Junghwan Kim, Bongwon Suh',
};

const tex = (s: string) => s
  .replaceAll('“', '``').replaceAll('”', "''").replaceAll('’', "'").replaceAll('‘', '`')
  .replaceAll('—', '---').replaceAll('–', '--').replace(/[&%$#_]/g, '\\$&');

const skip = new Set(['a', 'an', 'the', 'on', 'in', 'of', 'from', 'to', 'for', 'i', 'my']);

export function bibtex(p: Publication) {
  const doi = p.url.replace(/^https:\/\/doi\.org\//, '');
  const people = (fullNames[doi || p.t] ?? p.a.replaceAll('*', '')).split(',').map((name) => {
    const parts = name.trim().split(' ');
    const last = parts.pop()!;
    return { last, first: parts.join(' ') };
  });
  const booktitle = proceedings[p.v];
  if (!booktitle) throw new Error(`Add "${p.v}" to proceedings in src/data/bibtex.ts`);
  if (people.length !== p.a.split(',').length || people.some((n, i) => !p.a.split(',')[i].replace('*', '').trim().endsWith(n.last))) {
    throw new Error(`Author names in src/data/bibtex.ts do not match: ${p.t}`);
  }
  // 'song2026translating': first author, year, first meaningful word of the title
  const word = p.t.toLowerCase().replace(/[^a-z0-9\s-]/g, '').split(/[\s-]+/).find((w) => w && !skip.has(w));
  const publisher = doi.startsWith('10.1145/') ? 'Association for Computing Machinery' : doi.startsWith('10.1007/') ? 'Springer' : '';
  const fields = [
    ['title', `{${tex(p.t)}}`],
    ['author', people.map((n) => `${n.last}, ${n.first}`).join(' and ')],
    ['booktitle', tex(booktitle)],
    ['year', p.y],
    ['publisher', publisher],
    ['doi', doi],
    ['url', p.url],
  ].filter(([, value]) => value);
  return `@inproceedings{${people[0].last.toLowerCase()}${p.y}${word},\n${fields.map(([k, v]) => `  ${k} = {${v}}`).join(',\n')}\n}`;
}
