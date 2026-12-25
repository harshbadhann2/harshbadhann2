/* Shared by every panel. A scene is a pure function of time: draw(x, t) paints the frame at second t.
   film.py steps the clock, so nothing here depends on how fast the machine is. */
const C = { void: '#08080A', carbon: '#101014', graphite: '#1A1A20', seam: '#26262E', ash: '#8A8A94', bone: '#EDEAE4', signal: '#D4FF3F', ember: '#FF4D1F', boneAsh: '#5C5C66', boneLine: '#CFCBC2' };
const FILM = {};                                     // name -> { size, dur, fps, make(w, h, tall, data) -> draw }
const TAU = Math.PI*2, { sin, cos, abs, min, max, floor, round, sqrt, PI } = Math;
const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, lerp = (a, b, k) => a+(b-a)*k;
const between = (v, a, b) => clamp((v-a)/(b-a)), smooth = k => k*k*(3-2*k), inOut = k => k < .5 ? 4*k*k*k : 1-(-2*k+2)**3/2;
const outExpo = k => k >= 1 ? 1 : 1-2**(-10*k), outBack = (k, s = 1.4) => 1+(s+1)*(k-1)**3+s*(k-1)**2;
const hash = (i, s = 0) => { let x = (Math.imul(i+1, 374761393)+Math.imul(s+1, 668265263))|0; x = Math.imul(x^(x>>>13), 1274126177); return ((x^(x>>>16))>>>0)/4294967296 };
const rgba = (h, a) => `rgba(${parseInt(h.slice(1, 3), 16)},${parseInt(h.slice(3, 5), 16)},${parseInt(h.slice(5, 7), 16)},${a})`;

const FACE = { syne: 'Syne', body: 'Grotesk', mono: 'Mono' };
function face(x, f, size, weight, track = 0) { x.font = `${weight} ${size}px ${FACE[f]}`; x.letterSpacing = `${size*track}px` }
/** o: f face, s size, w weight, t tracking in em, c colour, a align */
function txt(x, str, px, py, o = {}) {
  const { f = 'body', s = 16, w = 400, t = 0, c = C.bone, a = 'left' } = o; face(x, f, s, w, t); x.fillStyle = c; x.textAlign = 'left'; x.textBaseline = 'alphabetic';
  const wd = x.measureText(str).width-s*t; x.fillText(str, a === 'right' ? px-wd : a === 'center' ? px-wd/2 : px, py); return wd;
}
const wide = (x, str, o) => { face(x, o.f || 'body', o.s, o.w || 400, o.t || 0); return x.measureText(str).width-o.s*(o.t || 0) };
const display = (x, str, px, py, s, c, a) => txt(x, str, px, py, { f: 'syne', s, w: 800, t: -.045, c, a });
const label = (x, str, px, py, c = C.ash, a = 'left', s = 13) => txt(x, str.toUpperCase(), px, py, { f: 'mono', s, t: .18, c, a });
/** largest size at which str is no wider than room */
const fitSize = (x, str, room, f = 'syne', w = 800, t = -.045) => 100*room/wide(x, str, { f, s: 100, w, t });
function wrap(x, str, room, o) { const L = []; let l = ''; for (const w of str.split(' ')) { const n = l ? l+' '+w : w; if (l && wide(x, n, o) > room) { L.push(l); l = w } else l = n } L.push(l); return L }
function rows(x, L, px, py, lh, o) { L.forEach((l, i) => txt(x, l, px, py+i*lh, o)) }

/** The line of story under each scene. beats: [[start second, text], ...]; the last one is also on screen at second 0. */
function story(x, beats, t, px, base, room, ink, s) {
  const o = { f: 'body', s, w: 500, t: -.01 }; let i = beats.length-1; beats.forEach((b, k) => { if (t >= b[0]) i = k });
  const from = beats[i][0], k = t < beats[0][0] ? 1 : outExpo(between(t, from, from+.7)); if (t < beats[0][0]) i = beats.length-1;
  const next = beats[i+1]?.[0] ?? 1e9, out = t < beats[0][0] ? between(t, beats[0][0]-.22, beats[0][0]) : between(t, next-.22, next), L = wrap(x, beats[i][1], room, o), lh = s*1.22;
  x.save(); x.globalAlpha = k*(1-out); rows(x, L, px, base-(L.length-1)*lh+(1-k)*s*.6-out*s*.4, lh, { ...o, c: ink }); x.restore();
}
/** Faint column rules, as behind every section of the site */
function columns(x, w, h, c, n = 6) { x.fillStyle = c; for (let i = 0; i < n; i++) x.fillRect(round(w*i/n), 0, 1, h) }
const disc = (x, px, py, r) => { x.beginPath(); x.arc(px, py, max(0, r), 0, TAU); x.fill() };
function arrow(x, px, py, s, c, lw) { x.strokeStyle = c; x.lineWidth = lw; x.lineCap = 'butt'; x.lineJoin = 'miter'; x.beginPath(); const p = (a, b) => [px+a/24*s, py+b/24*s];
  x.moveTo(...p(3, 21)); x.lineTo(...p(21, 3)); x.moveTo(...p(7, 3)); x.lineTo(...p(21, 3)); x.lineTo(...p(21, 17)); x.stroke() }

/** Blip's recorded performances: one image per frame, feet at the bottom centre mark */
const BLIP = {};
async function loadBlip(name) {
  const meta = await fetch(`blip/${name}.json`).then(r => r.ok ? r.json() : null).catch(() => null); if (!meta) return;
  const img = new Image(); img.src = `blip/${name}.webp`; await img.decode(); BLIP[name] = { ...meta, img };
}
function blip(x, name, i, px, py, size) {
  const b = BLIP[name]; if (!b) return; i = ((i % b.n)+b.n) % b.n; const k = size/b.size, sx = (i % b.cols)*b.w, sy = floor(i/b.cols)*b.h;
  x.drawImage(b.img, sx, sy, b.w, b.h, px-b.fx*k, py-b.fy*k, b.w*k, b.h*k);
}

/* ---------- called by film.py ---------- */
let shot;
async function open_(name, form, data, k) {
  const s = FILM[name], [w, h] = s.size[form], c = document.getElementById('c'); c.width = round(w*k); c.height = round(h*k);
  await Promise.all(['700 20px Syne', '800 20px Syne', '400 20px Grotesk', '500 20px Grotesk', '400 20px Mono', '500 20px Mono', '700 20px Mono'].map(f => document.fonts.load(f)));
  for (const b of s.blip || []) await loadBlip(b);
  const x = c.getContext('2d', { alpha: false }), draw = s.make(w, h, form === 'tall', data, x, k), n = round(s.dur*s.fps);
  shot = i => { x.setTransform(k, 0, 0, k, 0, 0); x.globalAlpha = 1; draw(x, i/n*s.dur, i); return c.toDataURL('image/png') };
  return { n, fps: s.fps };
}
