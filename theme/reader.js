(() => {
  const main = document.querySelector('#content main');
  if (!main || /\/print(?:\.zh)?\.html$/.test(location.pathname)) return;
  const make = (tag, cls, text) => {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text) el.textContent = text;
    return el;
  };
  const zh = document.documentElement.lang.startsWith('zh');
  const language = document.querySelector('.language');
  if (language) {
    const update = () => { language.hash = location.hash; };
    update();
    window.addEventListener('hashchange', update);
  }
  const directory = main.querySelector('.directory');
  if (directory) {
    const filter = directory.querySelector('.filter');
    filter.hidden = false;
    const input = filter.querySelector('input');
    const rows = [...directory.querySelectorAll('tr[data-key]')];
    function apply() {
      const q = input.value.toLowerCase().trim();
      for (const row of rows) {
        row.hidden = !(row.dataset.key + ' ' + row.textContent).toLowerCase().includes(q);
      }
      for (const body of directory.querySelectorAll('tbody')) {
        body.hidden = !body.querySelector('tr[data-key]:not([hidden])');
      }
      filter.querySelector('output').textContent = rows.filter(r => !r.hidden).length + ' / ' + rows.length;
    }
    input.addEventListener('input', apply);
    input.addEventListener('keydown', e => e.stopPropagation());
    directory.querySelector('nav').onclick = () => { input.value = ''; apply(); };
    apply();
  }

  const intro = main.querySelector('h1 + blockquote');
  if (intro?.querySelector('a')) {
    intro.classList.add('crumb');
    main.prepend(intro);
  }
  const sources = main.querySelector('h2#sources');
  if (sources?.nextElementSibling?.matches('ul') && sources.nextElementSibling.children.length > 4) {
    const list = sources.nextElementSibling;
    const section = make('details', 'references');
    section.id = 'sources';
    section.append(make('summary', '', (zh ? '参考资料（' : 'Sources (') + list.children.length + (zh ? '）' : ')')), list);
    sources.replaceWith(section);
    const showSources = () => { if (location.hash === '#sources') section.open = true; };
    showSources();
    window.addEventListener('hashchange', showSources);
  }

  const popup = make('dialog', 'plate-viewer');
  if (typeof popup.showModal !== 'function') return;
  popup.setAttribute('aria-label', (zh ? '查看图示' : 'Figure viewer'));
  const bar = make('div', 'plate-tools');
  const surface = make('div', 'plate-surface');
  const image = make('img');
  const status = make('output');
  surface.tabIndex = 0;
  surface.append(image);
  let scale = 1;
  function zoom(value) {
    scale = Math.max(1, Math.min(5, value));
    image.style.width = scale * 100 + '%';
    status.textContent = Math.round(scale * 100) + '%';
    minus.disabled = scale === 1;
    plus.disabled = scale === 5;
  }
  function control(label, name, handler) {
    const button = make('button', '', label);
    button.type = 'button';
    button.setAttribute('aria-label', name);
    button.onclick = handler;
    bar.append(button);
    return button;
  }
  const minus = control('−', (zh ? '缩小' : 'Zoom out'), () => zoom(scale - 0.5));
  bar.append(status);
  const plus = control('+', (zh ? '放大' : 'Zoom in'), () => zoom(scale + 0.5));
  control((zh ? '适应宽度' : 'Fit width'), (zh ? '适应宽度' : 'Fit width'), () => zoom(1));
  const original = make('a', '', (zh ? '原图' : 'Original'));
  original.target = '_blank';
  original.rel = 'noopener';
  bar.append(original);
  const detail = make('a', '', (zh ? '英文原图' : 'Detailed view'));
  detail.target = '_blank';
  detail.rel = 'noopener';
  bar.append(detail);
  const close = control((zh ? '关闭' : 'Close'), (zh ? '关闭图示' : 'Close figure'), () => popup.close());
  // Keep arrow keys local to this control when mdBook listens for page turns.
  popup.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') event.stopPropagation();
  });
  popup.append(bar, surface);
  popup.onclick = event => { if (event.target === popup) popup.close(); };
  document.body.append(popup);
  for (const img of main.querySelectorAll('p > img:only-child')) {
    if (!img.getAttribute('src') || /^https?:/.test(img.getAttribute('src'))) continue;
    const trigger = make('button', 'plate-trigger');
    trigger.type = 'button';
    trigger.setAttribute('aria-label', (zh ? '放大图示 · ' : 'Enlarge figure — ') + img.alt);
    trigger.setAttribute('aria-haspopup', 'dialog');
    img.replaceWith(trigger);
    if (img.src.endsWith('.png')) {
      const file = img.src.split('/').pop();
      const ref = file.match(/(?:^|-)(fig|table)-?(\d+[a-z]*)/i);
      const source = ref ? (ref[1] === 'fig' ? (zh ? '图 ' : 'Figure ') : (zh ? '表 ' : 'Table ')) + ref[2] : (zh ? '插图' : 'Illustration');
      const title = /^\d+$/.test(img.alt)
        ? [...main.querySelectorAll('h1, h2, h3')].filter(h => h.compareDocumentPosition(img) & 4).pop()?.textContent
        : img.alt;
      trigger.classList.add('paper-figure');
      trigger.append(make('span', 'source-type', (zh ? '论文  /  ' : 'Paper  /  ') + source),
                     make('span', 'plot-title', title || source));
      trigger.setAttribute('aria-label', (zh ? '放大' : 'Enlarge ') + source + ' — ' + title);
    }
    trigger.append(img);
    trigger.onclick = () => {
      image.src = original.href = img.src;
      image.alt = img.alt;
      detail.hidden = !img.dataset.detail;
      if (img.dataset.detail) detail.href = img.dataset.detail;
      else detail.removeAttribute('href');
      zoom(1);
      popup.showModal();
      surface.scrollTo(0, 0);
      close.focus();
    };
  }
})();
