// Each observation is [radius multiple, sample size, hits, expected hits, integer cutoff].
// All labels and points below are derived from the same frozen comparison table.
(() => {
  const panel = document.getElementById('first-hit');
  const band = panel.querySelector('#hit-band');
  const buttons = panel.querySelectorAll('#hit-size button');
  const plot = panel.querySelector('#hit-plot');
  const pct = p => (100*p).toFixed(1)+'%';
  const fmt = n => n.toLocaleString('en-US');
  let depth = '10';
  function draw() {
    const rows = firstHitData[depth][band.value];
    const x = v => 50+201*v, y = p => 193-174*p;
    let svg = '';
    for (let n=0; n<=4; n++) {
      const cy = y(n/4);
      svg += '<path stroke="#40536b" stroke-width=".8" d="M50 '+cy+'H457"/>';
      svg += '<text fill="#becce1" x="42" y="'+(cy+5)+'" text-anchor="end">'+(25*n)+'%</text>';
      svg += '<text fill="#becce1" x="'+x(n/2)+'" y="218" text-anchor="middle">'+(n/2)+'×</text>';
    }
    const curve = Array.from({length:101}, (_,i) => {
      const v = i/50;
      return x(v)+','+y(1-Math.pow(2,-v*v));
    });
    svg += '<polyline fill="none" stroke="#b8a4ff" stroke-width="2.4" stroke-dasharray="5 5" points="'+curve.join(' ')+'"/>';
    const tbody = panel.querySelector('tbody');
    tbody.replaceChildren();
    for(const [v,n,hits,model] of rows) {
      svg += '<g transform="translate('+x(v)+','+y(model/n)+')"><path d="M0 -9L9 0L0 9L-9 0Z" stroke="#ffbb82" fill="none" stroke-width="2.6"/></g>';
      svg += '<circle cx="'+x(v)+'" cy="'+y(hits/n)+'" r="5" fill="#62efda" stroke="#091121" stroke-width="1.3"/>';
      const row = tbody.insertRow();
      for(const value of [v+'×',fmt(hits),pct(hits/n),pct(model/n)]) row.insertCell().textContent = value;
    }
    plot.innerHTML = svg;
    const [,n,hits,,radius] = rows[1];
    const range = radius ? 'Radius '+fmt(radius)+' covers' : 'The four median cutoffs together cover';
    const exponents = band.value==='all' ? '' : ' This group has 4^'+band.value+' < h ≤ 4^'+(+band.value+1)+'.';
    panel.querySelector('#hit-explain').textContent = range+' '+fmt(hits)+' of '+fmt(n)+' scales for '+depth+' primes.'+exponents;
  }
  for(const b of buttons) b.addEventListener('click', () => {
    depth = b.dataset.size;
    for(const item of buttons) item.setAttribute('aria-pressed',String(item===b));
    draw();
  });
  band.addEventListener('change',draw);
  draw();
})();
