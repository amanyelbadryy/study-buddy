/* Turns the content an AI chat wrote into the study page. Runs in the browser; nothing is sent anywhere. */
const RTL = ['ar', 'he', 'fa', 'ur'], DAYS = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'];
const KATEX = 'https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min';
const list = x => Array.isArray(x) ? x : x == null || x === '' ? [] : [x];
const str = x => x == null ? '' : typeof x === 'object' ? '' : String(x).trim();
const strs = x => list(x).map(str).filter(Boolean);
const norm = s => str(s).toLowerCase().replace(/[\u064b-\u065f\u0640*=«»"'`.،,؛;:؟?!()]/g, '').replace(/[أإآ]/g, 'ا').replace(/ى/g, 'ي').replace(/\s+/g, ' ').trim();
const latin = s => String(s).replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/٫/g, '.');
class Problem extends Error {}

/* Chats often add text around the JSON or break it slightly: find it and repair what is safe to repair. */
function readJSON(raw) {
  let t = String(raw).replace(/[\u200b\u200e\u200f\u2066-\u2069\ufeff]/g, '').replace(/\u00a0/g, ' ');
  const a = t.indexOf('{');
  if (a < 0) throw new Problem('nojson');
  t = t.slice(a);
  const b = t.lastIndexOf('}');
  for (const s of [t, t.slice(0, b + 1)]) try { return JSON.parse(s); } catch { }
  /* Walk through it, deciding for each quote whether it closes the text or belongs to it. */
  const quote = c => c === '"' || c === '“' || c === '”';
  let out = '', inside = false, depth = 0, done = false;
  for (let i = 0; i < t.length && !done; i++) {
    const c = t[i];
    if (!inside) {
      if (quote(c)) { inside = true; out += '"'; }
      else {
        if (c === '{' || c === '[') depth++;
        if (c === '}' || c === ']') { depth--; out = out.replace(/,\s*$/, ''); if (!depth) done = true; }
        out += c;
      }
    } else if (c === '\\') {
      const n = t[i + 1];
      if (n === 'u' && /^[0-9a-f]{4}$/i.test(t.slice(i + 2, i + 6)) || n && '"\\/bfnrt'.includes(n)) { out += c + n; i++; }
      else out += '\\\\';
    } else if (quote(c)) {
      const rest = t.slice(i + 1);
      if (/^\s*([}\]:]|$)/.test(rest) || /^\s*,\s*(["“”{\[}\]]|-?\d|true|false|null)/.test(rest)) { inside = false; out += '"'; }
      else out += '\\"';
    } else out += c === '\n' ? '\\n' : c === '\t' ? ' ' : c === '\r' ? '' : c;
  }
  if (!done) throw new Problem('cut');
  try { return JSON.parse(out); } catch { throw new Problem('broken'); }
}

const day = s => { const m = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(latin(str(s))); if (!m) return null; const d = new Date(Date.UTC(+m[1], m[2] - 1, +m[3])); return d.getUTCMonth() === m[2] - 1 ? d.getTime() / 864e5 : null; };
const iso = n => new Date(n * 864e5).toISOString().slice(0, 10);
const today = () => { const d = new Date(); return Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5; };
const even = x => { const f = Math.floor(x), r = x - f; return r < .5 ? f : r > .5 ? f + 1 : f + f % 2; };

/* Same schedule as make_plan in study-buddy/scripts/build.py. */
function makePlan(p, ui, first) {
  const start = day(p.start_date) && day(p.start_date) >= first ? day(p.start_date) : first, exam = day(p.exam_date);
  const cap = parseInt(latin(p.minutes_per_day)) || 0, off = strs(p.days_off).map(d => d.toLowerCase().slice(0, 3));
  const topics = list(p.topics).map(t => ({ title: str(t?.title ?? t), minutes: Math.max(10, parseInt(latin(t?.minutes)) || 30) })).filter(t => t.title);
  if (cap < 15 || !topics.length || exam !== null && exam <= start || p.exam_date && exam === null) return null;
  const days = [];
  for (let n = 0; n < (exam === null ? 366 : exam - start); n++) if (!off.includes(DAYS[new Date((start + n) * 864e5).getUTCDay()])) days.push(start + n);
  if (!days.length) return null;
  const tasks = new Map(days.map(d => [d, []])), used = new Map(days.map(d => [d, 0]));
  const mock = exam !== null && days.length >= 3 ? days.at(-1) : null, usable = days.filter(d => d !== mock);
  const add = (d, kind, text, minutes) => { tasks.get(d).push({ kind, text, minutes }); used.set(d, used.get(d) + minutes); };
  const len = Object.fromEntries(topics.map(t => [t.title, Math.min(cap, Math.max(10, even(t.minutes * .2 / 5) * 5))]));
  const queue = topics.map(t => [t.title, t.minutes]);
  let due = [];
  const order = (x, y) => x[0] - y[0] || (x[1] < y[1] ? -1 : x[1] > y[1] ? 1 : 0) || x[2] - y[2];
  for (const d of usable) {
    const limit = queue.length ? cap / 2 : cap, later = [], done = new Set();
    for (const it of due.sort(order)) {
      if (it[0] > d) later.push(it);
      else if (done.has(it[1])) continue;
      else if (used.get(d) + it[2] <= limit || !queue.length && !used.get(d)) { add(d, 'review', it[1], it[2]); done.add(it[1]); }
      else later.push(it);
    }
    due = later;
    while (queue.length && cap - used.get(d) >= 10) {
      const [title, left] = queue[0];
      let chunk = Math.min(left, cap - used.get(d));
      if (left - chunk > 0 && left - chunk < 10 && chunk > 20) chunk -= 10;
      add(d, 'learn', title, chunk);
      queue[0][1] -= chunk;
      if (queue[0][1] <= 0) { queue.shift(); for (const g of [1, 3, 7]) due.push([d + g, title, len[title]]); }
      else if (chunk < left) break;
    }
    if (exam === null && !queue.length && !due.length) break;
  }
  if (queue.length) return null;
  if (mock !== null) add(mock, 'mock', str(p.mock_text) || ui.mock_all, Math.min(cap, 90));
  return { exam_date: exam === null ? null : iso(exam), days: [...tasks].filter(x => x[1].length).map(([d, ts]) => ({ date: iso(d), tasks: ts })) };
}

/* Content can arrive in a link from anyone, so drawings are rebuilt from a short list of harmless parts. */
const SVG = new Set('svg g path rect circle ellipse line polyline polygon text tspan defs marker title desc'.split(' '));
const ATTR = /^(viewBox|xmlns|x|y|x1|x2|y1|y2|cx|cy|r|rx|ry|d|dx|dy|points|width|height|transform|fill|fill-opacity|stroke|stroke-[a-z]+|opacity|font-[a-z]+|text-anchor|dominant-baseline|direction|id|orient|refX|refY|markerWidth|markerHeight|marker-(start|mid|end))$/;
function cleanSVG(s) {
  const root = new DOMParser().parseFromString(str(s), 'image/svg+xml').documentElement;
  if (root.nodeName !== 'svg' || root.querySelector('parsererror') || !root.getAttribute('viewBox')) return '';
  for (const e of [root, ...root.querySelectorAll('*')]) {
    if (!SVG.has(e.nodeName)) { if (e === root) return ''; e.remove(); continue; }
    for (const a of [...e.attributes]) if (!ATTR.test(a.name) || /url\((?!#)|script|:\/\//i.test(a.value) && a.name !== 'xmlns') e.removeAttribute(a.name);
  }
  return new XMLSerializer().serializeToString(root);
}

/* Keep what is usable, drop what is not, and count what was dropped. */
function tidy(c, UI, first = today()) {
  if (!c || typeof c !== 'object' || Array.isArray(c)) throw new Problem('broken');
  const drop = { cards: 0, quiz: 0, plan: false };
  const title = str(c.title);
  let lang = str(c.lang).toLowerCase().split(/[-_]/)[0];
  if (!UI[lang]) lang = /[\u0600-\u06ff]/.test(title + str(c.big_idea)) ? 'ar' : 'en';
  const ui = UI[lang];
  const sections = list(c.sections).filter(s => s && typeof s === 'object' && str(s.title)).map((s, i) => {
    const o = { id: str(s.id) || 's' + (i + 1), title: str(s.title) };
    for (const k of ['text', 'points', 'steps']) { const v = strs(s[k]); if (v.length) o[k] = v; }
    const terms = list(s.terms).map(t => ({ term: str(t?.term), def: str(t?.def ?? t?.definition) })).filter(t => t.term && t.def);
    if (terms.length) o.terms = terms;
    const rows = list(s.table?.rows).filter(Array.isArray).map(r => r.map(str)), head = list(s.table?.head).map(str);
    if (rows.length && head.length) { const n = Math.max(head.length, ...rows.map(r => r.length)), pad = r => [...r, ...Array(n - r.length).fill('')]; o.table = { head: pad(head), rows: rows.map(pad) }; }
    const svg = s.figure?.svg ? cleanSVG(s.figure.svg) : '';
    if (svg) o.figure = { svg, caption: str(s.figure.caption) };
    for (const k of ['example', 'mistake', 'ref']) if (strs(s[k]).length) o[k] = strs(s[k]).join('\n');
    return o;
  });
  const topic = t => { const n = norm(t), s = sections.find(s => norm(s.id) === n) || sections.find(s => norm(s.title) === n); return s ? s.id : sections.length ? '' : str(t); };
  const ids = (a, p) => { const seen = new Set(); a.forEach((x, i) => { if (!x.id || seen.has(x.id) || x.id in {}) x.id = p + (i + 1) + (seen.has(p + (i + 1)) ? 'x' : ''); seen.add(x.id); }); return a; };
  ids(sections, 's');
  const cards = ids(list(c.cards).map(x => ({ id: str(x?.id), topic: topic(x?.topic), front: str(x?.front), back: str(x?.back) })).filter(x => x.front && x.back || (drop.cards++, false)), 'c');
  const quiz = ids(list(c.quiz).map(x => {
    const q = { id: str(x?.id), topic: topic(x?.topic), type: str(x?.type).toLowerCase(), q: str(x?.q ?? x?.question), why: str(x?.why) }, a = x?.answer;
    if (!q.q) return null;
    if (q.type === 'mcq') {
      q.options = strs(x.options);
      const i = typeof a === 'number' ? a : q.options.findIndex(o => o === str(a)), j = i >= 0 ? i : q.options.findIndex(o => norm(o) === norm(a));
      if (q.options.length < 2 || new Set(q.options).size < q.options.length || !Number.isInteger(j) || !(j in q.options)) return null;
      q.answer = j;
    } else if (q.type === 'tf') {
      const v = norm(a);
      if (['true', 'صح', 'صحيح', 'صحيحه', 'vrai', 'yes', 'نعم'].includes(v)) q.answer = true;
      else if (['false', 'خطا', 'غلط', 'خاطئ', 'خاطئه', 'faux', 'no', 'لا'].includes(v)) q.answer = false;
      else return null;
    } else if (q.type === 'num') {
      const n = typeof a === 'number' ? a : /^\s*[-+]?\d+(\.\d+)?\s*$/.test(latin(a ?? '')) ? +latin(a) : NaN;
      if (!Number.isFinite(n)) return null;
      q.answer = n; q.tolerance = Math.abs(+latin(x.tolerance ?? 0)) || 0; q.unit = str(x.unit);
    } else if (q.type === 'short') {
      q.answer = str(a); q.accept = strs(x.accept);
      if (!q.answer) return null;
    } else return null;
    return q;
  }).filter(q => q || (drop.quiz++, false)), 'q');
  let plan = null;
  if (c.plan && typeof c.plan === 'object') {
    if (Array.isArray(c.plan.days)) {
      const days = c.plan.days.filter(d => day(d?.date) !== null).map(d => ({ date: iso(day(d.date)), tasks: list(d.tasks).map(t => ({ kind: ['learn', 'review', 'mock'].includes(t?.kind) ? t.kind : '', text: str(t?.text), minutes: parseInt(latin(t?.minutes)) || 0 })).filter(t => t.text) })).filter(d => d.tasks.length);
      if (days.length) plan = { exam_date: day(c.plan.exam_date) === null ? null : iso(day(c.plan.exam_date)), days };
    } else plan = makePlan(c.plan, ui, first);
    drop.plan = !plan;
  }
  if (!sections.length && !cards.length && !quiz.length && !plan) throw new Problem('empty');
  const name = title || sections[0]?.title || ui.summary;
  const data = { title: name, lang, level: ['child', 'teen', 'adult'].includes(c.level) ? c.level : 'teen', subject: str(c.subject), source: str(c.source), big_idea: str(c.big_idea), sections, cards, quiz, plan,
    key: str(c.key) || norm(name).replace(/ /g, '-') };
  return { data, drop };
}

const escapeHTML = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
function page(data, UI, template, keep) {
  const full = { ...data, ui: UI[data.lang], locale: { ar: 'ar-EG-u-nu-latn' }[data.lang] || data.lang, ...(keep ? { keep_address: true } : {}) };
  const blob = JSON.stringify(full).replace(/</g, '\\u003c').replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029');
  const plain = data.title.replace(/\*\*|==|`|\$\$/g, '');
  const fill = { LANG: data.lang, DIR: RTL.includes(data.lang) ? 'rtl' : 'ltr', LEVEL: data.level, TITLE: escapeHTML(plain), DESC: escapeHTML(plain), DATA: blob,
    KATEX: blob.includes('$$') ? `<link rel="stylesheet" href="${KATEX}.css">\n<script src="${KATEX}.js"></` + 'script>' : '' };
  return template.replace(/__(LANG|DIR|LEVEL|TITLE|DESC|KATEX|DATA)__/g, (_, k) => fill[k]);
}

const pipe = async (bytes, s) => new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(s)).arrayBuffer());
async function pack(data) {
  const z = await pipe(new TextEncoder().encode(JSON.stringify(data)), new CompressionStream('deflate-raw'));
  let s = ''; for (const b of z) s += String.fromCharCode(b);
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
async function unpack(t) {
  const s = atob(t.replace(/-/g, '+').replace(/_/g, '/'));
  return JSON.parse(new TextDecoder().decode(await pipe(Uint8Array.from(s, c => c.charCodeAt(0)), new DecompressionStream('deflate-raw'))));
}
if (typeof module !== 'undefined') module.exports = { readJSON, tidy, makePlan, page, Problem };
