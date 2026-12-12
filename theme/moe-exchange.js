// Keep the selected expert, return address and gate weight together throughout the exchange.
(() => {
  const zh = document.documentElement.lang.startsWith('zh');
  const t = (en, cn) => zh ? cn : en;
  const letters = ['A', 'B', 'C', 'D'];
  const ink = ['#126b68', '#76508b', '#235d9d', '#a04825'];
  const expertIds = [[2, 1], [1, 3], [0, 2], [2, 0]];
  const weights = [[.75, .25], [.65, .35], [.60, .40], [.80, .20]];
  const steps = [
    t('Start with the home tokens', '词元从各自的原设备出发'),
    t('The router picks the experts', '路由器选出专家'),
    t('Dispatch the hidden vectors', '第一次交换：发送隐藏向量'),
    t('Each expert processes its batch', '专家在本地计算'),
    t('Return each expert output', '第二次交换：送回专家输出'),
    t('Combine in the original token slot', '在词元的原位置加权合并')
  ];
  const gatherSteps = [steps[0], t('Copy each input to every rank', '每张卡都收到所有词元'), t('Inspect the four replicas', '查看各卡上的完整副本')];

  function el(tag, cls, parent, text) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined) node.textContent = text;
    parent.append(node);
    return node;
  }
  function svg(tag, parent, attrs = {}, text) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
    if (text !== undefined) node.textContent = text;
    parent.append(node);
    return node;
  }
  function button(parent, caption, fn) {
    const btn = el('button', '', parent, caption);
    btn.type = 'button';
    btn.addEventListener('click', fn);
    return btn;
  }
  function mount(root) {
    let mode = 'top2', frame = 0, focus = 0;
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    let playing = !reduced.matches, visible = false, animation = 0, timer = 0;
    const controls = el('div', 'mx-settings', root);
    const modes = el('div', 'mx-modes', controls);
    modes.setAttribute('role','group');
    modes.setAttribute('aria-label', t('Communication pattern', '通信方式'));
    const modeButtons = new Map();
    for (const [id, title] of [['top1','Top-1'], ['top2','Top-2'], ['gather','AllGather']]) {
      modeButtons.set(id, button(modes, title, () => { mode = id; frame = 0; draw(); schedule(); }));
    }
    const label = el('label', '', controls, t('Trace token', '跟踪词元'));
    const select = el('select', '', label);
    letters.forEach((name,i) => { el('option', '', select, name).value = i; });
    select.onchange = () => { focus = Number(select.value); draw(); schedule(); };

    const heading = el('div', 'mx-stage', root);
    const counter = el('small', '', heading);
    const title = el('strong', '', heading);
    const diagram = svg('svg', root, { role:'img' });
    const readout = el('div','mx-readout',root);
    const footer = el('div','mx-footer',root);
    const bar = el('div','mx-bar',footer);
    const toggle = button(bar, '', () => {
      playing = !playing;
      if (!playing) cancelAnimationFrame(animation);
      else draw(true);
      updateControls(); schedule();
    });
    toggle.className = 'mx-toggle';
    const prev = button(bar, '←', () => go(frame-1));
    const next = button(bar, '→', () => go(frame+1));
    prev.setAttribute('aria-label',t('Previous frame','上一帧'));
    next.setAttribute('aria-label',t('Next frame','下一帧'));
    const scrub = el('input','mx-scrub',footer);
    scrub.type = 'range';
    scrub.min = 0;
    scrub.setAttribute('aria-label', t('Animation frame','动画帧'));
    scrub.oninput = () => go(Number(scrub.value));
    const layout = el('details','mx-layout',root);
    el('summary','',layout,t('Inspect the sharding axis','查看来源行和目的列'));
    const matrix = el('div','',layout);
    layout.addEventListener('toggle', () => { if (layout.open) draw(); });
    root.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') e.stopPropagation();
    });
    function sequence() { return mode === 'gather' ? gatherSteps : steps; }
    function updateControls() {
      const names = sequence();
      for (const [id, b] of modeButtons) b.setAttribute('aria-pressed', String(id === mode));
      toggle.textContent = playing ? t('Pause','暂停') : t('Play','播放');
      prev.disabled = frame === 0;
      next.disabled = frame === names.length-1;
      counter.textContent = (frame+1)+' / '+names.length;
      title.textContent = names[frame];
      scrub.max = names.length-1;
      scrub.value = frame;
      scrub.setAttribute('aria-valuetext', counter.textContent+' · '+title.textContent);
      readout.setAttribute('aria-live',playing ? 'off' : 'polite');
    }
    function go(index) {
      playing = false;
      frame = Math.max(0,Math.min(index,sequence().length-1));
      draw(); schedule();
    }
    function schedule() {
      clearTimeout(timer);
      if (playing && visible && !document.hidden) timer = setTimeout(() => {
        frame = (frame+1) % sequence().length;
        draw(true); schedule();
      }, frame === sequence().length-1 ? 3800 : 2550);
    }
    function assignments() {
      return letters.flatMap((_, home) => {
        const dest = mode === 'gather' ? [0,1,2,3] : expertIds[home].slice(0,mode === 'top1' ? 1 : 2);
        return dest.map((expert, j) => ({home, expert, branch:j, weight: mode === 'top2' ? weights[home][j] : 1}));
      });
    }
    function describe(routes) {
      const a = letters[focus], home = 'R'+focus;
      const selected = routes.filter(r => r.home === focus);
      const dest = selected.map(r => 'E'+r.expert).join(' + ');
      const local = selected.filter(r => r.home === r.expert).length;
      const counts = letters.map((_,i) => routes.filter(r => r.expert === i).length);
      if (frame === 0) return t('Each rank starts with one hidden vector. Follow '+a+' on '+home+'.',
        '每张卡各有一个词元的隐藏向量。高亮的是 '+home+' 上的 '+a+'。');
      if (mode === 'gather') return frame === 1
        ? t(a+' stays on '+home+' and is copied to three peers. The four inputs make 12 remote deliveries.',a+' 在 '+home+' 保留一份，另外三张卡各收一份。四个输入一共跨卡交付 12 份。')
        : t('Every rank now holds A, B, C and D. Each has a complete copy of the token batch.','四张卡上都有 A、B、C、D，每张卡都持有完整的词元批次。');
      if (frame === 1) return t('The router on '+home+' selects '+dest+' for '+a+'. The gate weights are ',
        home+' 上的路由器为 '+a+' 选中 '+dest+'，门控权重为 ')+selected.map(r=>r.weight).join(' / ')+t('.','。');
      if (frame === 2) return t(a+' goes to '+dest+'. Of its '+selected.length+' assignments, '+local+' stay on '+home+'. Dotted paths stay local.',
        a+' 发往 '+dest+'。它的 '+selected.length+' 份指派中有 '+local+' 份留在 '+home+'。虚线表示本地交付。');
      if (frame === 3) return t('E0 to E3 receive '+counts.join(', ')+' rows. Each expert applies its own MLP to the rows it receives.',
        'E0 到 E3 分别收到 '+counts.join('、')+' 行。每个专家用本地的前馈网络处理自己的那批输入。');
      if (frame === 4) return t('The '+a+' outputs travel from '+dest+' back to '+home+'. Each carries its original token slot.',
        dest+' 给 '+a+' 算出的结果都返回 '+home+'，按原词元位置归位。');
      const formula = selected.map(r => (mode === 'top2' ? r.weight+' × ' : '')+'E'+r.expert+'('+a+')').join(' + ');
      return home+'  ·  y'+a+' = '+formula+t('. Each home rank now has one output per input token.','。每个原设备上的一个输入词元都对应一个输出。');
    }
    function draw(animate = false) {
      cancelAnimationFrame(animation);
      updateControls();
      diagram.replaceChildren();
      const W = Math.max(280,Math.round(root.clientWidth));
      const column = (W-16)/4;
      const center = i => 8+column*(i+.5);
      const gather = mode === 'gather', routes = assignments();
      layout.hidden = gather;
      if (layout.open && !gather) showLayout(routes);
      const chosen = routes.filter(r => r.home === focus);
      const bottomFilled = gather ? frame > 0 : frame === 2 || frame === 3;
      const outbound = gather ? frame === 1 : frame === 2;
      const returning = !gather && frame === 4;
      const showPaths = gather ? frame === 1 : frame === 1 || frame === 2 || returning;
      diagram.setAttribute('viewBox','0 0 '+W+' 271');
      diagram.setAttribute('aria-label',sequence()[frame]+'. '+describe(routes));
      readout.textContent = describe(routes);
      const txt = (x,y,text,attrs={}) => svg('text',diagram,{x,y,'text-anchor':'middle',...attrs},text);
      txt(16,21,t('Home ranks · token slots','原设备 · 词元位置'),{class:'mx-band','text-anchor':'start'});
      for (let i=0;i<4;i++) {
        for (const [y,h] of [[31,66],[196,66]]) {
          svg('rect',diagram,{x:center(i)-column/2+3,y,width:column-6,height:h,rx:8,class:'mx-card'});
        }
        txt(center(i),50,'R'+i,{'font-size':13});
        txt(center(i),252,gather?'R'+i:'R'+i+' · E'+i,{'font-size':13});
      }
      const start = r => {
        const spread = mode === 'top2' && frame > 0 && frame < 5 ? (r.branch-.5)*24 : 0;
        return [center(r.home)+spread,76];
      };
      const end = r => {
        const batch = routes.filter(x => x.expert === r.expert);
        const slot = batch.indexOf(r);
        const gap = Math.min(27,(column-20)/batch.length);
        return [center(r.expert)+(slot-(batch.length-1)/2)*gap,219];
      };
      const lines = new Map();
      if (showPaths) {
        for (const r of [...routes].sort((a,b)=>Number(a.home===focus)-Number(b.home===focus))) {
          const [x1,y1] = start(r),[x2,y2] = end(r);
          const path = svg('path',diagram,{d:'M '+x1+' '+y1+' C '+x1+' 139 '+x2+' 160 '+x2+' '+y2,
            fill:'none',stroke:ink[r.home],'stroke-width':r.home===focus?2.8:1.15,
            opacity:r.home===focus?.83:.18,'stroke-dasharray':r.home===r.expert?'3 4':'none'});
          lines.set(r,path);
          if (r.home===focus) {
            const l=path.getTotalLength(),d=returning?-1:1;
            const p=path.getPointAtLength(l*.49),q=path.getPointAtLength(l*.49+d*2);
            const rot=Math.atan2(q.y-p.y,q.x-p.x)*180/Math.PI;
            svg('path',diagram,{d:'M -5 -3.5 L 2 0 L -5 3.5',fill:'none',stroke:ink[r.home],'stroke-width':2.3,
              transform:'translate('+p.x+' '+p.y+') rotate('+rot+')'});
          }
        }
      }
      const band = txt(16,187,gather ? t('Token replicas','词元副本') : t('Expert batches','专家批次'),{class:'mx-band','text-anchor':'start'});
      band.setAttribute('paint-order','stroke');
      band.setAttribute('stroke','var(--mx-bg)');
      band.setAttribute('stroke-width','5');
      function chip(x,y,idx,output=false) {
        const g=svg('g',diagram,{transform:'translate('+x+' '+y+')',opacity:idx===focus?1:.75});
        const size=Math.min(23,column/(gather?4:3)-3);
        svg('rect',g,{x:-size/2,y:-11,width:size,height:22,rx:output?3:8,fill:ink[idx]});
        svg('text',g,{y:4.5,'text-anchor':'middle',class:'mx-chip-text'},letters[idx]+(output?'′':''));
        return g;
      }
      const particles=[];
      if (frame===0 || (!gather && (frame===1 || frame===5))) {
        for (let i=0;i<4;i++) chip(center(i),76,i,!gather && frame===5);
      } else {
        for (const r of routes) {
          const [x,y] = bottomFilled ? end(r) : start(r);
          const g=chip(x,y,r.home,!gather && frame>=3);
          if (animate && playing && !reduced.matches && (outbound || returning)) {
            const path=lines.get(r);
            particles.push({g,path,length:path.getTotalLength()});
          }
        }
      }
      if (frame===1 && !gather) {
        for (const r of chosen) {
          const [x,y]=end(r);
          svg('circle',diagram,{cx:x,cy:y,r:7,fill:'none',stroke:ink[focus],'stroke-width':2});
        }
      }
      if (particles.length) {
        const begin=performance.now();
        const tick=now=>{
          const u=Math.min(1,Math.max(0,(now-begin)/1400)),smooth=u*u*(3-2*u);
          for (const {g,path,length} of particles) {
            const p=path.getPointAtLength(length*(returning?1-smooth:smooth));
            g.setAttribute('transform','translate('+p.x+' '+p.y+')');
          }
          if (u<1) animation=requestAnimationFrame(tick);
        };
        tick(begin);
      }
    }
    function showLayout(routes) {
      matrix.replaceChildren();
      if (frame === 0) {
        el('p','',matrix,t('Each rank owns one input row. Step forward to form the destination buckets.',
          '此时每张卡只有自己的输入。前进一帧，路由器会把词元分进目的设备对应的格子。'));
        return;
      }
      const byExpert = frame === 2 || frame === 3;
      const table = el('table','',matrix);
      const head = el('tr','',el('thead','',table));
      el('th','',head,t('Source ↓ / Dest →','来源 ↓ / 目的 →'));
      letters.forEach((_,i)=>{el('th','',head,'E'+i).scope='col';});
      const body = el('tbody','',table);
      const counts = [];
      for (let s=0; s<letters.length; s++) {
        const row = el('tr','',body);
        el('th','',row,'R'+s).scope='row';
        for (let d=0; d<letters.length; d++) {
          const matches = routes.filter(r=>r.home===s && r.expert===d);
          const owned = byExpert ? d===focus : s===focus;
          const content = matches.length ? letters[s]+(frame>=3?'′':'') : '—';
          el('td',owned?'mx-owned':'',row,content);
          if (owned) counts.push(matches.length);
        }
      }
      const rank = 'R'+focus;
      const note = byExpert
        ? t(rank+' holds this destination column. Rows from each source',rank+' 持有高亮的目的列，按来源设备数行')
        : t(rank+' owns this source row. Assignments by expert',rank+' 负责高亮的来源行，按专家数指派');
      el('p','',matrix,note+'  ['+counts.join(', ')+']'+
        (frame===5 ? t('. The returned slots feed a local weighted sum.','。这些回传位置用于本地加权求和。') : ''));
    }
    let previousWidth = 0;
    new ResizeObserver(() => {
      if (previousWidth !== root.clientWidth) {previousWidth=root.clientWidth;draw();}
    }).observe(root);
    new IntersectionObserver(([entry]) => {
      visible=entry.isIntersecting;
      if (!visible) cancelAnimationFrame(animation);
      else draw();
      schedule();
    }).observe(root);
    document.addEventListener('visibilitychange',() => {if (document.hidden) cancelAnimationFrame(animation); else draw(); schedule();});
    reduced.addEventListener('change',() => {if (reduced.matches) {playing=false;draw();schedule();}});
    draw();
  }
  if (!/\/print(?:\.zh)?\.html$/.test(location.pathname)) {
    document.querySelectorAll('.moe-exchange').forEach(mount);
  }
})();
