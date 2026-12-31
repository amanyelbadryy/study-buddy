/* page.js: builds the study page from the content in <script id="lesson">. */
(() => {
  const e = document.getElementById('lesson'), stop = m => { const p = document.createElement('p'); p.dir = 'auto'; p.textContent = m; document.body.prepend(p); };
  if (!e) return;
  window.studyPage = true;
  const build = () => { try {
    const html = page(tidy(readJSON(e.textContent), UI).data, UI, TEMPLATE, true);
    document.open(); document.write(html); document.close();
  } catch (x) { stop(MESSAGES[x.message] || MESSAGES.broken); } };
  /* Wait until the short page has finished loading, so that it is replaced rather than added to. */
  document.readyState === 'loading' ? addEventListener('DOMContentLoaded', build) : build();
})();
