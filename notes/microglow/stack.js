// Three optical planes, rendered from the same light source in panel space.
// Units, optical falloff, layer spacing and zone layout are illustrative.
'use strict';
const W = 960,
  H = 600,
  tau = 2 * Math.PI;
const clamp = (n, a = 0, b = 1) => Math.min(Math.max(n, a), b);
const smooth = (a) => a * a * (3 - 2 * a);
function layer(w, h, scale = 1) {
  const el = document.createElement('canvas');
  el.width = w * scale;
  el.height = h * scale;
  const g = el.getContext('2d');
  g.scale(scale, scale);
  return g;
}
function grad(g, x0, y0, x1, y1, colors) {
  const s = g.createLinearGradient(x0, y0, x1, y1);
  colors.forEach(([n, c]) => s.addColorStop(n, c));
  return s;
}
function box(g, x, y, w, h, r, fill, stroke, lw = 1) {
  g.beginPath();
  g.roundRect(x, y, w, h, r);
  if (fill) {
    g.fillStyle = fill;
    g.fill();
  }
  if (stroke) {
    g.strokeStyle = stroke;
    g.lineWidth = lw;
    g.stroke();
  }
}
function line(g, pts, color, width = 1) {
  g.strokeStyle = color;
  g.lineWidth = width;
  g.beginPath();
  for (const [x, y] of pts) g.lineTo(x, y);
  g.stroke();
}
function blob(g, x, y, r, color) {
  const glow = g.createRadialGradient(x, y, 0, x, y, r);
  glow.addColorStop(0, color);
  glow.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = glow;
  g.fillRect(x - r, y - r, r * 2, r * 2);
}
function randoms(seed = 7216) {
  return () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
}
// A synthetic sun for the test pattern. Noise in polar coordinates draws the corona.
function eclipse() {
  const res = 840,
    g = layer(res, res),
    p = g.createImageData(res, res),
    rnd = randoms();
  const lattice = Float32Array.from({ length: 65536 }, rnd);
  const sample = (x, y) => lattice[(x & 255) + ((y & 255) << 8)];
  function noise(x, y) {
    const a = Math.floor(x),
      b = Math.floor(y),
      u = smooth(x - a),
      v = smooth(y - b);
    return (
      (1 - u) * ((1 - v) * sample(a, b) + v * sample(a, b + 1)) +
      u * ((1 - v) * sample(a + 1, b) + v * sample(a + 1, b + 1))
    );
  }
  for (let j = 0; j < res; j++)
    for (let i = 0; i < res; i++) {
      const x = (i - res / 2) / 187,
        y = (j - res / 2) / 187,
        r = Math.hypot(x, y);
      if (r > 2.22) continue;
      const a = Math.atan2(y, x),
        l = 1 + Math.cos(a - 2.46);
      const warp = 0.035 * noise(6 * x, 6 * y) + 0.015 * noise(x * 22, y * 22);
      const n =
        noise(5 * x, 5 * y) * 0.31 +
        noise(x * 14, y * 14) * 0.27 +
        noise(x * 36, y * 36) * 0.23 +
        noise(x * 92, y * 92) * 0.19;
      const u = (x * y + 0.6 * x) / (r || 1),
        v = (x * x - y * y - 0.7 * y) / (r || 1);
      const flare =
        noise(17 * u + warp, 16 * v + warp) * 0.52 +
        noise(55 * u + warp * 4, 54 * v) * 0.25 +
        noise(160 * u, 150 * v) * 0.23;
      const dist = r - 1 - (n - 0.5) * 0.05;
      const alt = Math.max(0, dist);
      const rim = Math.exp(-Math.abs(dist) * 42);
      const corona = Math.exp(-alt * 5.9) * (flare ** 3 * 4 + n * 0.24) * (0.3 + 0.7 * l);
      const solar = Math.hypot(x - 0.11, y + 0.11);
      const cut = clamp((solar - 0.991) * 170);
      const light = dist < 0 ? 1.05 + n * 1.4 + l * 0.4 : corona + rim * 2.4;
      const spark = Math.exp(-Math.hypot(x + 0.747, y - 0.66) * 7) * 2.6;
      const k = 4 * (j * res + i),
        f =
          (light + spark) * cut +
          Math.exp(-Math.abs(solar - 1) * 100) * (0.8 + 0.45 * l) +
          spark * 0.11;
      p.data[k] = Math.min(255, 430 * f);
      p.data[k + 1] = Math.min(249, 166 * f ** 1.22);
      p.data[k + 2] = Math.min(232, 52 * f ** 1.66);
      p.data[k + 3] = 255 * clamp((2.21 - r) * 2);
    }
  g.putImageData(p, 0, 0);
  return g.canvas;
}
const sun = eclipse();
const mat = layer(W, H, 1.6);
const cover = layer(W, H, 1.5);
const base = layer(1100, 760, 1.5);
const stars = layer(1200, 980);
const xyz = (x, y, z, angle) => {
  const si = Math.sin(angle),
    co = Math.cos(angle);
  return [600 + (x - 480) * co + (y - 300) * si, z + 0.505 * ((y - 300) * co - (x - 480) * si)];
};
function project(g, z, angle) {
  const [e, f] = xyz(0, 0, z, angle),
    s = Math.sin(angle),
    c = Math.cos(angle);
  g.transform(c, -s * 0.505, s, c * 0.505, e, f);
}
function plane(g, z, a, paint) {
  g.save();
  project(g, z, a);
  paint(g);
  g.restore();
}
function etch() {
  const rnd = randoms(728);
  const g = base;
  g.translate(70, 60);
  box(g, 0, 0, W, H, 15, '#11161b', '#dfded4', 2);
  box(g, 6, 6, W - 12, H - 12, 11, '#20242a', '#000001', 4);
  box(g, 11, 11, W - 22, H - 22, 9, '#0b1016', '#79756b', 1.6);
  box(
    g,
    16,
    16,
    W - 32,
    H - 32,
    6,
    grad(g, 0, 0, 840, 600, [
      [0, '#4d5458'],
      [0.25, '#191b1e'],
      [0.7, '#12191e'],
      [1, '#302921'],
    ]),
    '#08090b',
    4,
  );
  for (let t = 0; t < 120; t++) {
    const start = 23 + Math.floor(rnd() * 88) * 10,
      y = 18 + rnd() * 548;
    line(
      g,
      [
        [start, y],
        [start + 10, y + 10],
        [start + 10, y + 30],
      ],
      '#cba35464',
      1,
    );
  }
  for (let i = 0; i < 32; i++) {
    const x = 26 + i * 28.9;
    box(g, x, 576, 17, 7, 2, '#967841', '#161005', 0.6);
    if (i % 4 === 1) {
      box(g, x, 18, 18, 6, 1, '#050609', '#7e7160', 0.8);
    }
  }
  for (let x = 0; x < 40; x++)
    for (let y = 0; y < 25; y++) {
      const i = 31.5 + 23 * x,
        j = 31 + 22.3 * y;
      box(g, i - 9, j - 8, 18, 16, 2, '#101117', '#585761', 0.85);
      box(g, i - 5, j - 5, 10, 10, 2, '#3a3022', '#695e4f', 0.8);
      box(g, i - 3, j - 3, 6, 6, 1, '#97703d');
    }
  for (let i = 0; i < 7; i++) {
    const x = 62 + i * 128;
    box(g, x, 590, 85, 14, 2, '#07080b', '#8b887d', 1);
    box(
      g,
      x + 4,
      595,
      77,
      62,
      3,
      grad(g, 0, 592, 0, 655, [
        [0, '#49372d'],
        [0.38, '#f7af4d'],
        [0.73, '#915825'],
        [1, '#d99c4a'],
      ]),
      '#291b0c',
      2,
    );
    for (let k = 0; k < 24; k++)
      line(
        g,
        [
          [x + 7 + 3 * k, 598],
          [x + 7 + 3 * k, 651],
        ],
        '#5b3519',
        1.2,
      );
    box(g, x + 1, 642, 83, 17, 2, '#151b1d', '#99724d', 1.5);
    box(g, x + 10, 629, 64, 9, 2, '#181921');
  }
  for (let i = 0; i < 1400; i++) {
    const x = rnd() * 1200,
      y = rnd() * 980;
    stars.fillStyle = 'rgba(242,184,112,' + rnd() * 0.45 + ')';
    const size = rnd() ** 4 * 1.8 + 0.4;
    stars.fillRect(x, y, size, size);
  }
  const cg = cover;
  box(cg, 1, 1, W - 2, H - 2, 15, '#04080d', '#848a96', 2);
  box(cg, 6, 6, W - 12, H - 12, 11, '#120e10', '#111419', 2);
  box(cg, 12, 12, W - 24, H - 24, 7, '#040407', '#424952', 1.1);
  cg.save();
  cg.clip();
  for (let k = 0; k < 160; k++) {
    cg.fillStyle = 'rgba(229,215,189,' + rnd() * 0.42 + ')';
    cg.fillRect(12 + rnd() * 934, 12 + rnd() * 572, rnd() * 2.5 + 1, 1.8);
  }
  cg.restore();
  const m = mat;
  box(
    m,
    1,
    1,
    W - 2,
    H - 2,
    11,
    grad(m, 0, 0, 785, 630, [
      [0, '#eee7d46e'],
      [0.3, '#ccb28722'],
      [0.8, '#f6dfbd4d'],
      [1, '#ffffef80'],
    ]),
    '#fffae6c9',
    2.5,
  );
  for (let y = 6; y < 596; y += 4)
    line(
      m,
      [
        [6, y],
        [954, y],
      ],
      '#fff0b22c',
      1.1,
    );
}
etch();
function side(g, z, a, depth, tones) {
  for (let h = depth; h >= 1; h--) {
    plane(g, z + h, a, (ctx) => {
      box(ctx, 0, 0, W, H, 15, tones(h, ctx));
    });
  }
}
function metallic(h, g) {
  if (h === 1 || h === 13) return '#080a0b';
  if (h === 2 || h === 12) return '#d4c5ae';
  return grad(g, 0, 0, 960, 360, [
    [0, '#24262b'],
    [0.19, '#7b7a78'],
    [0.23, '#1a1c21'],
    [0.27, '#3e3a36'],
    [0.32, '#c5c2b8'],
    [0.38, '#23252a'],
    [0.81, '#12151b'],
    [0.95, '#71757a'],
    [1, '#e9d9c4'],
  ]);
}
const light = layer(96, 96);
const lg = light.createRadialGradient(48, 48, 0, 48, 48, 47);
for (const [s, c] of [
  [0, '#fffdfa'],
  [0.1, '#ffeb85'],
  [0.17, '#ffb338c8'],
  [0.32, '#ff7b1b99'],
  [0.63, '#ff731533'],
  [1, '#ff690000'],
])
  lg.addColorStop(s, c);
light.fillStyle = lg;
light.fillRect(0, 0, 96, 96);
function falloff(x, y, state) {
  const X = Math.abs(x - state.u),
    Y = Math.abs(y - state.v);
  if (state.pattern === 1) return Math.max(X, Y) - 78;
  if (state.pattern === 2) return Math.max(X - 28, Y - 210);
  return Math.abs(Math.hypot(x - state.u - 14, y - state.v + 14) - 128) - 15;
}
function board(g, state) {
  g.drawImage(base.canvas, -70, -60, 1100, 760);
  const { u, v } = state;
  g.save();
  g.globalCompositeOperation = 'lighter';
  if (state.local) blob(g, u, v, 380, '#e34c006a');
  for (let i = 0; i < 40; i++)
    for (let j = 0; j < 25; j++) {
      const x = 31.5 + 23 * i,
        y = 31 + 22.3 * j;
      const energy = state.local ? Math.exp(-Math.max(0, falloff(x, y, state)) / 39) : 0.64;
      if (energy < 0.025) continue;
      g.globalAlpha = clamp(energy * 0.8);
      g.drawImage(light.canvas, x - 47, y - 47, 94, 94);
      g.globalAlpha = clamp(energy * 1.4);
      box(g, x - 4.5, y - 4.5, 9, 9, 1.6, '#fffad3');
    }
  g.restore();
}
function diffuser(g, state) {
  g.drawImage(mat.canvas, 0, 0, W, H);
  g.save();
  box(g, 1, 1, W - 2, H - 2, 11);
  g.clip();
  g.fillStyle = 'rgba(74,68,60,0.64)';
  g.fillRect(0, 0, W, H);
  g.restore();
  g.save();
  box(g, 6, 6, W - 12, H - 12, 10);
  g.clip();
  g.globalCompositeOperation = 'lighter';
  if (!state.local) {
    box(g, 0, 0, W, H, 0, '#ffc269b2');
  } else {
    const { u, v } = state;
    blob(g, u, v, 380, '#ffaa375c');
    for (let i = 0; i < 40; i++)
      for (let j = 0; j < 25; j++) {
        const x = 31.5 + i * 23,
          y = 31 + j * 22.3;
        const d = falloff(x, y, state);
        if (d > 120) continue;
        g.globalAlpha = 0.117 * Math.exp(-Math.max(0, d) / 41);
        g.drawImage(light.canvas, x - 84, y - 84, 168, 168);
      }
  }
  g.restore();
}
function display(g, state) {
  const { u, v, local } = state;
  g.drawImage(cover.canvas, 0, 0, W, H);
  g.save();
  box(g, 12, 12, W - 24, H - 24, 8);
  g.clip();
  if (!local) {
    box(g, 0, 0, W, H, 0, '#564963');
  }
  if (!state.pattern) {
    g.globalCompositeOperation = 'lighter';
    g.drawImage(sun, u - 306, v - 306, 612, 612);
    blob(g, u - 101, v + 94, 92, '#fe72109c');
    const flare = grad(g, u - 359, 0, u + 159, 0, [
      [0, '#ff782300'],
      [0.48, '#ff78231a'],
      [0.5, '#ffd49088'],
      [0.7, '#ff782311'],
      [1, '#ff782300'],
    ]);
    line(
      g,
      [
        [u - 359, v + 94],
        [u + 159, v + 94],
      ],
      flare,
      1.7,
    );
  } else {
    g.globalCompositeOperation = 'lighter';
    const w = state.pattern === 1 ? 158 : 57,
      h = state.pattern === 1 ? 158 : 420;
    g.shadowBlur = 32;
    g.shadowColor = '#fffde388';
    box(g, u - w / 2, v - h / 2, w, h, 0, '#fffdf4');
    g.shadowBlur = 0;
  }
  g.globalCompositeOperation = 'source-over';
  const reflect = grad(g, 0, 0, 940, 460, [
    [0, '#bad1e535'],
    [0.23, '#b6d6ff08'],
    [0.25, '#e3efff10'],
    [0.36, '#b6d3ff03'],
    [0.63, '#00000000'],
    [0.86, '#c7dcff12'],
    [1, '#caf2ff04'],
  ]);
  box(g, 0, 0, W, H, 0, reflect);
  g.restore();
}
function draw(g, s) {
  const A = s.angle,
    k = s.open;
  const top = 483 - 211 * k,
    mid = 491 + 5 * k,
    bottom = 499 + 205 * k;
  g.clearRect(0, 0, 1200, 980);
  g.save();
  g.translate(600, 490);
  g.scale(0.95, 0.95);
  g.translate(-600, -490);
  g.drawImage(stars.canvas, 0, 0);
  blob(g, 580, 550, 600, '#64250977');
  const axis = [
    [0, 0],
    [0, H],
    [W, H],
    [W, 0],
  ];
  if (k > 0.24) {
    g.setLineDash([4, 8]);
    for (const [x, y] of axis) line(g, [xyz(x, y, top, A), xyz(x, y, bottom, A)], '#efc49788', 1.4);
    g.setLineDash([]);
  }
  side(g, bottom, A, 14, metallic);
  plane(g, bottom, A, (c) => board(c, s));
  for (const dy of [2, 4, 6])
    plane(g, mid + dy, A, (c) => box(c, 0, 0, W, H, 11, null, '#c3b297', 1.4));
  plane(g, mid, A, (c) => diffuser(c, s));
  side(g, top, A, 8, metallic);
  plane(g, top, A, (c) => display(c, s));
  g.restore();
}
