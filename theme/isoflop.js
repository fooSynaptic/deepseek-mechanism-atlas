// The same static chart is readable on GitHub, in print and without JavaScript.
(() => {
  const zh = document.documentElement.lang.startsWith("zh");
  const img = document.querySelector('main img[src$="/isoflop.svg"]');
  const trigger = img?.closest('.plate-trigger');
  if (!trigger) return;
  const folder = new URL('../isoflop/', document.currentScript.src);
  const original = img.src;
  const originalAlt = img.alt;
  const budgets = ['3 × 10¹⁸', '1 × 10¹⁹', '3 × 10¹⁹'];
  const point = document.createElement('span');
  point.className = 'iso-point';
  point.hidden = true;
  trigger.append(point);

  function mount(groups) {
    const controls = document.createElement('div');
    controls.className = 'iso-controls';
    controls.setAttribute('role', 'group');
    controls.setAttribute('aria-label', (zh ? '训练计算预算（FLOPs）' : 'Training budget in FLOPs'));
    const detail = document.createElement('div');
    detail.className = 'iso-detail';
    const slider = document.createElement('input');
    slider.type = 'range';
    slider.min = 0;
    slider.setAttribute('aria-label', (zh ? '按计算量从低到高选择实验' : 'Training run by increasing model cost'));
    const readout = document.createElement('output');
    const hint = document.createElement('span');
    hint.textContent = (zh ? '选择一档预算，拖动滑块查看各次实验。' : 'Choose a budget to inspect individual runs.');
    detail.append(slider, readout, hint);
    const buttons = [];
    let runs = [];

    function inspect() {
      const run = runs[Number(slider.value)];
      const cost = run.M / 1e9;
      const loss = run.best_val_bpb;
      const x = 69 + 458 * Math.log(cost / .145) / Math.log(56 / .145);
      const y = 376 - (loss - .6) / 1.9 * 188;
      point.style.left = (x / 880 * 100) + '%';
      point.style.top = (y / 488 * 100) + '%';
      const corpus = run.unique_train_tokens;
      if (zh) {
        const yi = n => Number((n / 1e8).toFixed(2)) + ' 亿';
        readout.textContent = [
          run.arch_id, '每字节 ' + loss.toFixed(3) + ' 比特', '每词元 ' + yi(run.M) + ' 次浮点运算',
          '训练 ' + yi(run.D_tokens) + ' 词元', '语料 ' + yi(corpus) + ' 词元'
        ].join('  ·  ');
      } else {
        readout.textContent = run.arch_id + '  ·  ' + loss.toFixed(3) + ' BPB  ·  ' +
          cost.toFixed(3) + 'B FLOPs/token  ·  ' + (run.D_tokens / 1e9).toFixed(2) +
          'B tokens  ·  ' + Number((corpus / 1e9).toFixed(1)) + 'B corpus';
      }
      slider.setAttribute('aria-valuetext', readout.textContent);
    }
    function select(index) {
      const all = index < 0;
      buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index + 1)));
      img.src = all ? original : new URL('budget-' + index + '.svg', zh ? original : folder).href;
      img.alt = all ? originalAlt : (zh ? '验证损失，训练量为 ' : 'Held-out loss at ') + budgets[index] + (zh ? ' 次浮点运算' : ' training FLOPs');
      trigger.setAttribute('aria-label', (zh ? '放大图示 · ' : 'Enlarge figure — ') + img.alt);
      hint.hidden = !all;
      point.hidden = slider.hidden = readout.hidden = all;
      if (all) return;
      runs = groups[index];
      slider.max = runs.length - 1;
      slider.value = runs.findIndex(r => r.best_val_bpb === Math.min(...runs.map(a => a.best_val_bpb)));
      inspect();
    }
    [(zh ? '全部预算' : 'All budgets'), ...budgets].forEach((name, i) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = name;
      button.onclick = () => select(i - 1);
      controls.append(button);
      buttons.push(button);
    });
    // Keep arrow keys local to this control when mdBook listens for page turns.
    slider.addEventListener('keydown', event => {
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') event.stopPropagation();
    });
    slider.oninput = inspect;
    trigger.parentElement.before(controls);
    trigger.parentElement.after(detail);
    select(-1);
  }
  fetch(new URL('runs.json', folder)).then(r => r.json()).then(mount)
    .catch(() => { /* Keep the static chart when the data file is unavailable. */ });
})();
