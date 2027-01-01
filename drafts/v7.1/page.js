{
  // Opening picture: the frame is cropped top and bottom, so place the rings on what is left of it.
  const hero = document.getElementById('hero');
  const rings = hero.querySelectorAll('.ring');
  const place = () => {
    const w = hero.clientWidth, h = hero.clientHeight, full = w * 9 / 16;
    for (const r of rings) {
      r.style.left = 100 * r.dataset.x + '%';
      r.style.top = 100 * (0.5 + (r.dataset.y - 0.5) * full / h) + '%';
    }
  };
  const heroSize = new ResizeObserver(place);
  heroSize.observe(hero);
  document.getElementById('show').addEventListener('click', () => {
    document.getElementById('top').classList.add('shown');
  });

  // Gap between the pair on Boxing Day.
  const svg = document.getElementById('gap');
  const mins = (h, m, s = 0) => (h - 15) * 60 + m + s / 60;
  const first = [[mins(15, 40), 13, 9, 17], [mins(15, 43), 9.5, 9, 10], [mins(15, 47, 44), 7.5, 7, 8], [mins(15, 47, 59.6), 4]];
  const climb = [[mins(16, 22), 75], [mins(16, 24, 51), 19], [mins(16, 28, 36), 12], [mins(16, 28, 52), 10, 8, 12], [mins(16, 33, 35), 1.1], [mins(16, 35, 40), 0.7]];
  const waves = [mins(15, 53.6), mins(15, 56.3), mins(16, 10.2), mins(16, 22)];
  const draw = () => {
    const W = svg.clientWidth, H = 400, small = W < 620;
    const L = 44, R = W - 14, T = 24, B = H - 74;
    const x = t => L + (t - 38) / (98 - 38) * (R - L);
    const y = v => B - (Math.log(v) - Math.log(0.6)) / (Math.log(110) - Math.log(0.6)) * (B - T);
    const text = (px, py, s, a = 'start', extra = '') => `<text x="${px}" y="${py}" text-anchor="${a}" ${extra}>${s}</text>`;
    let o = '';
    for (const v of [1, 10, 100]) o += `<line x1="${L}" x2="${R}" y1="${y(v)}" y2="${y(v)}" stroke="var(--rule)"/>` + text(L - 8, y(v) + 5, v, 'end');
    o += text(L, 14, small ? 'Her body lengths apart' : 'Distance apart, in her body lengths');
    const a = x(mins(15, 48.3)), b = x(mins(16, 21));
    o += `<rect x="${a}" y="${T + 4}" width="${b - a}" height="${B - T - 4}" fill="var(--panel)"/>`;
    const mid = (a + b) / 2;
    o += small ? text(mid, y(40), 'no frame', 'middle') + text(mid, y(40) + 18, 'holds both', 'middle')
               : text(mid, y(4), 'no frame holds them both', 'middle');
    const line = (pts, c) => `<polyline fill="none" stroke="${c}" stroke-width="3" points="${pts.map(p => x(p[0]) + ',' + y(p[1])).join(' ')}"/>`
      + pts.map(p => (p[2] ? `<line x1="${x(p[0])}" x2="${x(p[0])}" y1="${y(p[2])}" y2="${y(p[3])}" stroke="${c}" stroke-width="7" opacity=".45"/>` : '')
      + `<circle cx="${x(p[0])}" cy="${y(p[1])}" r="5" fill="${c}"/>`).join('');
    o += line(first, 'var(--her)') + line(climb, 'var(--him)');
    o += text(L + 4, y(27), small ? 'turning' : 'she turns to face him') + (small ? text(L + 4, y(27) + 17, 'to him') : '');
    o += text(a + 6, y(2.8), 'she charges');
    o += text(x(mins(16, 22)) + 10, y(80), small ? 'her back' : 'he climbs, her back to him') + (small ? text(x(mins(16, 22)) + 10, y(80) + 17, 'to him') : '');
    o += (small ? text(x(mins(16, 28, 52)) - 9, y(9), 'palps up', 'end') : text(x(mins(16, 28, 52)) + 9, y(11.5), 'palps up'));
    o += text(x(mins(16, 35, 40)) - 12, y(0.7) + 5, '4:35:40 mounted', 'end');
    for (const w of waves) o += `<line x1="${x(w)}" x2="${x(w)}" y1="${B + 10}" y2="${B + 26}" stroke="var(--her)" stroke-width="4"/>`;
    o += text(x(waves[2]) + 8, B + 23, small ? 'waving' : 'she is filmed waving');
    for (const [h, m, s] of [[15, 40, '3:40'], [16, 0, '4:00'], [16, 20, '4:20'], [16, 35, '4:35 pm']]) o += text(x(mins(h, m)), H - 22, s, 'middle');
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    svg.innerHTML = o;
  };
  const gapSize = new ResizeObserver(draw);
  gapSize.observe(svg);

  // On paper: open the tables, which are folded on screen.
  addEventListener('beforeprint', () => {
    for (const d of document.querySelectorAll('details')) d.open = true;
  });
}
