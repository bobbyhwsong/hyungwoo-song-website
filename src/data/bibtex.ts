import type { Publication } from './publications';

// Full proceedings names, as registered with the publisher. Keyed by `v` in publications.ts.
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
  'CHI EA ’26': 'Proceedings of the Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems (CHI EA ’26)',
  'CHI EA ’25': 'Proceedings of the Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA ’25)',
  'CHI EA ’24': 'Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA ’24)',
  'IUI ’26': 'Proceedings of the 31st International Conference on Intelligent User Interfaces (IUI ’26)',
  'IUI ’25 Companion': 'Companion Proceedings of the 30th International Conference on Intelligent User Interfaces (IUI ’25 Companion)',
  'PARTICIPATE-AI Workshop at IUI ’26': 'PARTICIPATE-AI Workshop at IUI ’26',
  'UIST Adjunct ’25': 'Adjunct Proceedings of the 38th Annual ACM Symposium on User Interface Software and Technology (UIST Adjunct ’25)',
  'ITS 2026': 'Agentic Learning Ecosystems and Intelligent Tutoring Systems (ITS 2026)',
  'AIED 2026': 'Artificial Intelligence in Education (AIED 2026)',
  'HCII 2026': 'HCI International 2026 Posters (HCII 2026)',
};

const series: Record<string, string> = {
  'ITS 2026': 'Lecture Notes in Computer Science',
  'AIED 2026': 'Lecture Notes in Computer Science',
  'HCII 2026': 'Communications in Computer and Information Science',
};

// Full author names and pages as registered with the publisher (api.crossref.org/works/<doi>).
// Authors follow the order of `a` in publications.ts. Keyed by DOI, or by title when there is no DOI.
// Papers not listed here fall back to the initials in `a`.
const registered: Record<string, { authors: string; pages?: string }> = {
  'Mentioned but Not Described: Divorce in the Persona Narratives of Nemotron-Personas-Korea': { authors: 'Hyungwoo Song, Hana Oh, Bongwon Suh' },
  'Pick a Narrative, Pick a Conclusion: Narratives Push Synthetic Responses Either Way': { authors: 'Hyungwoo Song, Jueon Lee, Bongwon Suh' },
  '10.1145/3797867.3828985': { authors: 'Hyungwoo Song, Minjeong Shin, Jaehoon Choi, Yeonjoon Kim, Kyochul Jang, Bongwon Suh, Hyunggu Jung', pages: '1--20' },
  '10.1007/978-3-032-31660-8_1': { authors: 'Junghwan Kim, Kieun Park, Hyungwoo Song, Bongwon Suh', pages: '3--17' },
  '10.1007/978-3-032-30552-7_45': { authors: 'Hyungwoo Song, Jeongha Kim, Minju Kim, Hyunggu Jung', pages: '471--481' },
  '10.1145/3805712.3809984': { authors: 'Hyungwoo Song, Kyusik Kim, Hyeonseok Jeon, Minjeong Shin, Bongwon Suh', pages: '4133--4138' },
  '10.1007/978-3-032-29760-0_48': { authors: 'Hyungwoo Song, Kieun Park, Bongwon Suh', pages: '443--458' },
  '10.1145/3772318.3790752': { authors: 'Hyungwoo Song, Jeongha Kim, Minju Kim, Duhyung Kwak, Minjeong Shin, Bongwon Suh, Hyunggu Jung', pages: '1--22' },
  '10.1145/3772318.3791249': { authors: 'Dokyung Lee, Jaeseong Ju, Hyungwoo Song, Hyunwoo Park', pages: '1--21' },
  '10.1145/3706598.3714178': { authors: 'Kyusik Kim, Hyungwoo Song, Jeongwoo Ryu, Changhoon Oh, Bongwon Suh', pages: '1--31' },
  '10.1145/3706598.3713641': { authors: 'Jeongwoo Ryu, Kyusik Kim, Dongseok Heo, Hyungwoo Song, Changhoon Oh, Bongwon Suh', pages: '1--22' },
  '10.1145/3726302.3730175': { authors: 'Kyusik Kim, Jeongwoo Ryu, Dongseok Heo, Hyungwoo Song, Changhoon Oh, Bongwon Suh', pages: '2837--2842' },
  '10.1145/3663548.3675629': { authors: 'Hyungwoo Song, Minjeong Shin, Hyehyun Chu, Jiin Hong, Jaechan Lee, Jinsu Eun, Hajin Lim', pages: '1--18' },
  '10.1145/3626772.3657969': { authors: 'Kyusik Kim, Hyungwoo Song, Bongwon Suh', pages: '2624--2628' },
  '10.1145/3772363.3798494': { authors: 'Jeongwoo Ryu, Hyungwoo Song, Junghwan Kim, Kieun Park, Bongwon Suh', pages: '1--6' },
  '10.1145/3772363.3798788': { authors: 'Seunghyun Bae, Hyungwoo Song, Hyeon Jeon, Taesup Kim, Bongwon Suh', pages: '1--5' },
  '10.1145/3772363.3798470': { authors: 'Junghwan Kim, Kieun Park, Jeongwoo Ryu, Hyungwoo Song, Bongwon Suh', pages: '1--7' },
  '10.1145/3772363.3798512': { authors: 'Minchae Kim, Hyungwoo Song, Jung Lee, Bongwon Suh', pages: '1--8' },
  '10.1145/3772363.3798873': { authors: 'Jung Lee, Jaehoon Choi, Hyungwoo Song, Minjeong Shin, Bongwon Suh', pages: '1--7' },
  '10.1145/3742413.3789092': { authors: 'Eunhye Kim, Sadat Shams Chowdhury, Hyungwoo Song, Bongwon Suh', pages: '174--196' },
  '10.1145/3742413.3789057': { authors: 'Yeonjoon Kim, Kyochul Jang, Hyungwoo Song, Minjeong Shin, Bongwon Suh', pages: '1053--1084' },
  '10.1145/3663547.3759732': { authors: 'Hyungwoo Song, Jaehoon Choi, Minjeong Shin, Bongwon Suh, Hyunggu Jung', pages: '1--5' },
  '10.1145/3746058.3758379': { authors: 'Yeonkyeong Ra, Yewon Lee, Hyungwoo Song, Hyunggu Jung', pages: '1--3' },
  '10.1145/3746058.3758378': { authors: 'Yeonjoon Kim, Kyochul Jang, Hyungwoo Song, Minjeong Shin, Bongwon Suh', pages: '1--3' },
  '10.1145/3706599.3719728': { authors: 'Kieun Park, Hyungwoo Song, Seungbae Seo, Junghwan Kim, Bongwon Suh', pages: '1--13' },
  '10.1145/3706599.3719797': { authors: 'Minjeong Shin, Jaehoon Choi, Hyungwoo Song, Junghwan Kim, Bongwon Suh', pages: '1--9' },
  '10.1145/3708557.3716366': { authors: 'Hyungwoo Song, Minjeong Shin, Yeonjoon Kim, Kyochul Jang, Jaehoon Choi, Hyunggu Jung, Bongwon Suh', pages: '124--128' },
  '10.1145/3613905.3651102': { authors: 'Hyungwoo Song, Kyusik Kim, Kitae Kim, Jeongwoo Ryu, Bongwon Suh', pages: '1--7' },
};

const tex = (s: string) => s
  .replaceAll('“', '``').replaceAll('”', "''").replaceAll('’', "'").replaceAll('‘', '`')
  .replaceAll('—', '---').replaceAll('–', '--').replace(/[&%$#_]/g, '\\$&');

const skip = new Set(['a', 'an', 'the', 'on', 'in', 'of', 'from', 'to', 'for', 'i', 'my']);

export function bibtex(p: Publication) {
  const doi = p.url.replace(/^https:\/\/doi\.org\//, '');
  const entry = registered[doi || p.t];
  const people = (entry?.authors ?? p.a.replaceAll('*', '')).split(',').map((name) => {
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
    ['series', series[p.v] ?? ''],
    ['pages', entry?.pages ?? ''],
    ['year', p.y],
    ['publisher', publisher],
    ['doi', doi],
    ['url', p.url],
  ].filter(([, value]) => value);
  return `@inproceedings{${people[0].last.toLowerCase()}${p.y}${word},\n${fields.map(([k, v]) => `  ${k} = {${v}}`).join(',\n')}\n}`;
}
