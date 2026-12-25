/* Every dot is one held-out review, stacked at the score the shipped model gave it. Orange is a real mistake. */
FILM.reviews = { size: { wide: [1280, 720], tall: [390, 640] }, dur: 11.5, fps: 14, make(w, h, tall, D, x, k) {
  const N = D.tested, P = tall ? 20 : 51, S = D.score, person = [...D.person].map(Number), miss = S.map((s, i) => (s > 0) !== (person[i] === 1)), R = tall ? 700 : 860, room = w-P*2;
  const cell = tall ? 4/k : 4, nc = floor(room/cell/2)*2, base = h-(tall ? 182 : 150), bins = Array.from({ length: nc }, () => []);
  S.forEach((s, i) => { let b = floor((clamp(s, -R, R-1)/R+1)/2*nc); bins[b].push(i) });
  const seat = new Float32Array(N*2); bins.forEach((B, c) => { B.sort((a, b) => miss[b]-miss[a] || a-b); B.forEach((i, r) => { seat[i*2] = w/2+(c-nc/2+.5)*cell; seat[i*2+1] = base-(r+.5)*cell }) });
  const pct = (D.accuracy*100).toFixed(2)+'%', size = tall ? 58 : 116, f = n => n.toLocaleString('en-US');
  const beats = [[2.5, `${f(N)} Amazon reviews. Half by people, half by a machine. They look the same.`], [5.6, 'So I trained a model to pull them apart.'], [8.4, `It had never seen these. It got ${pct} right. The orange dots are its mistakes.`]];
  return (x, t) => {
    x.fillStyle = C.void; x.fillRect(0, 0, w, h);
    const sort = t < 2.5 ? 1 : t < 5.8 ? 1-between(t, 2.6, 3.8) : between(t, 5.8, 7.3), tint = t < 2.2 ? 1 : t < 5.8 ? 0 : between(t, 6.9, 7.3), test = t < 2.2 ? 1 : t < 5 ? 0 : between(t, 8.4, 8.8);
    const rot = .62, cr = cos(rot), sr = sin(rot), cy = tall ? h*.45 : h*.5, B = Array.from({ length: 9 }, () => []), ALPHA = [.16, .45, .95];
    for (let i = 0; i < N; i++) {
      const o = hash(i, 3), q = smooth(clamp(sort*1.6-o*.6)), sx = seat[i*2], sy = seat[i*2+1]; let px = sx, py = sy, z = 1, d = cell*.72, a = 1;
      if (q < 1) {
        let X = hash(i)*2-1, Y = hash(i, 1)*2-1, Z = hash(i, 2)*2-1; const X1 = X*cr-Z*sr, Z1 = X*sr+Z*cr, dep = 1/(1.7+Z1*.75), gx = w/2+X1*(tall ? w*.62 : w*.62)*dep*1.15, gy = cy+Y*h*(tall ? .5 : .56)*dep;
        px = gx+(sx-gx)*q-(sy-gy)*sin(PI*q)*.16*(person[i] ? 1 : -1); py = gy+(sy-gy)*q+(sx-gx)*sin(PI*q)*.16*(person[i] ? 1 : -1); d = lerp((tall ? 1.3 : 2.1)*dep*1.5, d, q); a = lerp(clamp(dep*.85, .2, 1), 1, q);
      }
      d = max(1, round((q < 1 ? d : cell*.8)*k))/k; px = round((px-d/2)*k)/k+d/2; py = round((py-d/2)*k)/k+d/2;            // whole pixels: sharp, and small to store
      if (q < 1 && (py > h-(tall ? 112 : 92) || py < (tall ? 60 : 92))) a = min(a, lerp(.16, 1, q)); const L = miss[i] ? 2 : person[i] ? 0 : 1; B[L*3+(a > .62 ? 2 : a > .3 ? 1 : 0)].push(px-d/2, py-d/2, d);
    }
    const mix = (a, b, k) => { const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i+2), 16)), A = p(a), Q = p(b); return '#'+A.map((v, i) => round(lerp(v, Q[i], k)).toString(16).padStart(2, '0')).join('') };
    const lime = mix(C.bone, C.signal, tint), dim = .42;
    [[0, C.bone], [1, lime]].forEach(([L, col]) => [0, 1, 2].forEach(n => { x.globalAlpha = ALPHA[n]*(1-test*.12); x.fillStyle = col; const A = B[L*3+n]; for (let j = 0; j < A.length; j += 3) x.fillRect(A[j], A[j+1], A[j+2], A[j+2]) }));
    [0, 1, 2].forEach(n => { x.globalAlpha = lerp(ALPHA[n], 1, test); const A = B[6+n]; for (let j = 0; j < A.length; j += 3) { x.fillStyle = mix(A[j] < w/2 ? C.bone : lime, C.ember, test); const e = test > .5 ? 1/k*(cell*k > 4.5 ? 1 : .5) : 0; x.fillRect(A[j]-e, A[j+1]-e, A[j+2]+2*e, A[j+2]+2*e) } }); x.globalAlpha = 1;
    const show = t < 2.5 ? 1-between(t, 2.3, 2.6) : between(t, 7.1, 7.6);
    if (show) { x.globalAlpha = show; x.strokeStyle = C.signal; x.lineWidth = 1.5; x.setLineDash([6, 6]); x.beginPath(); x.moveTo(w/2, base+6); x.lineTo(w/2, base-(tall ? 250 : 330)); x.stroke(); x.setLineDash([]);
      const s = { s: tall ? 14 : 19, w: 500 }; txt(x, tall ? 'By a machine' : 'Written by a machine', P, base+(tall ? 26 : 32), { ...s, c: C.signal }); txt(x, tall ? 'By people' : 'Written by people', w-P, base+(tall ? 26 : 32), { ...s, c: C.bone, a: 'right' }); x.globalAlpha = 1 }
    txt(x, 'Fake Review Detection', P, tall ? 44 : 72, { f: 'syne', s: tall ? 17 : 21, w: 700 }); if (!tall) label(x, 'Machine Learning · NLP', w-P, 71, C.ash, 'right');
    const num = t < 2.5 ? 1-between(t, 2.2, 2.5) : between(t, 8.4, 9); if (num) { x.globalAlpha = num; const y = tall ? 112 : 186, wd = display(x, pct, P-3, y+(1-outExpo(num))*20, size, C.bone);
      txt(x, `${f(D.missed)} missed`, tall ? P : w-P, tall ? y+28 : y-34, { s: tall ? 15 : 21, w: 500, c: C.ember, a: tall ? 'left' : 'right' }); txt(x, `of ${f(N)}`, tall ? P+88 : w-P, tall ? y+28 : y-6, { s: tall ? 15 : 21, c: C.ash, a: tall ? 'left' : 'right' }); x.globalAlpha = 1 }
    story(x, beats, t, P, h-(tall ? 34 : 44), w-P*2, C.bone, tall ? 21 : 27);
  };
} };
