// Substring search keeps Chinese text searchable without splitting it on spaces.
(() => {
  const input = document.getElementById('searchbar');
  const button = document.getElementById('search-toggle');
  const box = document.getElementById('search-wrapper');
  const result = document.getElementById('searchresults-outer');
  const list = document.getElementById('searchresults');
  const title = document.getElementById('searchresults-header');
  const data = new URL('search-zh.json', document.currentScript.src);
  let pages;
  window.search = { hasFocus: () => box.contains(document.activeElement) };
  function show(open) {
    box.classList.toggle('hidden', !open);
    button.setAttribute('aria-expanded', String(open));
    if (open) input.focus();
    else button.focus();
  }
  button.onclick = () => show(box.classList.contains('hidden'));
  input.form.onsubmit = event => { event.preventDefault(); list.querySelector('a')?.click(); };
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !box.classList.contains('hidden')) show(false);
    if (event.ctrlKey || event.metaKey || event.altKey || /INPUT|TEXTAREA/.test(event.target.tagName)) return;
    if (event.key === 's' || event.key === '/') { event.preventDefault(); show(true); }
  });
  input.oninput = async () => {
    const q = input.value.trim().toLowerCase();
    result.classList.toggle('hidden', !q);
    if (!q) return;
    try {
      pages ||= fetch(data).then(response => response.json());
      const records = await pages;
      if (input.value.trim().toLowerCase() !== q) return;
      const hits = records.filter(([name, , text]) => (name + ' ' + text).toLowerCase().includes(q))
        .sort((a,b) => Number(b[0].toLowerCase().includes(q)) - Number(a[0].toLowerCase().includes(q)));
      title.textContent = '找到 ' + hits.length + ' 篇';
      list.replaceChildren();
      for (const [name, href, text] of hits) {
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = href;
        a.textContent = name;
        const start = Math.max(0, text.toLowerCase().indexOf(q) - 22);
        const snippet = document.createElement('div');
        snippet.textContent = (start ? '…' : '') + text.slice(start, start + 85) + '…';
        li.append(a, snippet);
        list.append(li);
      }
    } catch { pages = null; title.textContent = '搜索索引暂时不可用，请稍后重试。'; }
  };
})();
