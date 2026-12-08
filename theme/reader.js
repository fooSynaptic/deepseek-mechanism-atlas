(() => {
  const main = document.querySelector('#content main');
  if (!main || /\/print\.html$/.test(location.pathname)) return;
  const make = (tag, cls, text) => {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text) el.textContent = text;
    return el;
  };
  // Use mdBook's own targets so keyboard, sidebar and end-of-page navigation agree.
  const labels = new Map([...document.querySelectorAll('.chapter a[href]')].map(a => {
    const label = a.cloneNode(true);
    label.querySelector('strong')?.remove();
    return [a.href, label.textContent.trim()];
  }));
  const nav = make('nav', 'chapter-links');
  nav.setAttribute('aria-label', 'Continue reading');
  for (const [rel, name] of [['prev', 'Previous'], ['next', 'Next']]) {
    const ref = document.querySelector('.nav-wrapper [rel~="' + rel + '"]');
    if (!ref || !labels.get(ref.href)) continue;
    const link = make('a', rel);
    link.href = ref.href;
    link.append(make('small', '', name), make('span', '', labels.get(ref.href)));
    nav.append(link);
  }
  if (nav.children.length) main.append(nav);

  const intro = main.querySelector('h1 + blockquote');
  if (intro?.textContent.includes('Atlas contents')) {
    intro.classList.add('crumb');
    main.prepend(intro);
  }
  const sources = main.querySelector('h2#sources');
  if (sources?.nextElementSibling?.matches('ul') && sources.nextElementSibling.children.length > 4) {
    const list = sources.nextElementSibling;
    const section = make('details', 'references');
    section.id = 'sources';
    section.append(make('summary', '', 'Sources (' + list.children.length + ')'), list);
    sources.replaceWith(section);
    const showSources = () => { if (location.hash === '#sources') section.open = true; };
    showSources();
    window.addEventListener('hashchange', showSources);
  }

  const popup = make('dialog', 'plate-viewer');
  if (typeof popup.showModal !== 'function') return;
  popup.setAttribute('aria-label', 'Figure viewer');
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
  const minus = control('−', 'Zoom out', () => zoom(scale - 0.5));
  bar.append(status);
  const plus = control('+', 'Zoom in', () => zoom(scale + 0.5));
  control('Fit width', 'Fit width', () => zoom(1));
  const original = make('a', '', 'Original');
  original.target = '_blank';
  original.rel = 'noopener';
  bar.append(original);
  const detail = make('a', '', 'Detailed view');
  detail.target = '_blank';
  detail.rel = 'noopener';
  bar.append(detail);
  const close = control('Close', 'Close figure', () => popup.close());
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
    trigger.setAttribute('aria-label', 'Enlarge figure — ' + img.alt);
    trigger.setAttribute('aria-haspopup', 'dialog');
    img.replaceWith(trigger);
    if (img.src.endsWith('.png')) {
      const file = img.src.split('/').pop();
      const ref = file.match(/(?:^|-)(fig|table)-?(\d+[a-z]*)/i);
      const source = ref ? (ref[1] === 'fig' ? 'Figure ' : 'Table ') + ref[2] : 'Illustration';
      const title = /^\d+$/.test(img.alt)
        ? [...main.querySelectorAll('h1, h2, h3')].filter(h => h.compareDocumentPosition(img) & 4).pop()?.textContent
        : img.alt;
      trigger.classList.add('paper-figure');
      trigger.append(make('span', 'source-type', 'Paper  /  ' + source),
                     make('span', 'plot-title', title || source));
      trigger.setAttribute('aria-label', 'Enlarge ' + source + ' — ' + title);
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
