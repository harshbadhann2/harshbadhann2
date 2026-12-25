/* The jury. One card per applicant in TestSet.csv, in file order. The ending is the honest result. */
FILM.screening = { size: { wide: [1280, 720], tall: [390, 640] }, dur: 11, fps: 20, make(w, h, tall, D, x) {
  const V = D.verdicts, N = V.length, hit = V.map(([a, b]) => a === b), OK = hit.filter(Boolean).length, BASE = V.filter(v => v[0] === 2).length, P = tall ? 20 : 51;
  const cols = tall ? 4 : 7, nrow = Math.ceil(N/cols), top = tall ? 84 : 116, room = h-top-(tall ? 124 : 124), gap = tall ? 9 : 14, ch = min((room-gap*(nrow-1))/nrow, (w-P*2-gap*(cols-1))/cols*1.32), cw = ch/1.32;
  const x0 = (w-(cols*cw+(cols-1)*gap))/2, grid = V.map((_, i) => { const last = floor(i/cols) === nrow-1, miss = last ? cols*nrow-N : 0; return [x0+(i%cols)*(cw+gap)+miss*(cw+gap)/2, top+floor(i/cols)*(ch+gap)] });
  const most = max(OK, BASE), seats = tall ? 6 : max(12, most), lines = Math.ceil(most/seats), g2 = tall ? 7 : 11, c2 = min((w-P*2-g2*(seats-1))/seats, ((room-(tall ? 90 : 96))/2/lines-g2)/1.32), k2 = c2/cw, block = lines*(c2*1.32+g2);
  const y1 = top+(tall ? 36 : 64), y2 = y1+block+(tall ? 50 : 74), seat = (i, y) => [P+(i%seats)*(c2+g2), y+floor(i/seats)*(c2*1.32+g2)], order = []; let c = 0; V.forEach((_, i) => order[i] = hit[i] ? c++ : -1);
  const diff = OK-BASE, end = diff > 0 ? `The AI is ${diff === 1 ? 'one card' : diff+' cards'} better. That is why a person still decides.` : 'The AI is no better. That is why a person still decides.';
  const beats = [[2.35, `${N} applicants. The AI judged them all. So did I.`], [4.3, `Then I turned the cards over. We agreed on ${OK}.`], [6.7, `Saying “Reject” to everyone would have matched ${BASE}.`], [8.9, end]];
  const card = (x, i, px, py, s, rot, turn, a, win) => {
    const W = cw*s, H = ch*s, f = cos(turn*PI), front = f > 0, sx = abs(f); if (a <= 0 || sx < .01) return;
    x.save(); x.globalAlpha = a; x.translate(px+W/2, py+H/2); x.rotate(rot);
    const k = sin(turn*PI)*.09, p = [[-W/2*sx, -H/2*(1+k)], [W/2*sx, -H/2*(1-k)], [W/2*sx, H/2*(1-k)], [-W/2*sx, H/2*(1+k)]];     // the near edge is taller: a real turn, not a squeeze
    x.fillStyle = front ? C.void : win ? C.signal : hit[i] ? C.void : C.ember; x.beginPath(); p.forEach(q => x.lineTo(...q)); x.fill(); x.scale(sx, 1);
    if (front) display(x, String(i+1), -W/2+W*.1, H/2-W*.1, W*.42, C.bone);
    else { x.strokeStyle = hit[i] && !win ? C.bone : C.void; x.lineWidth = W*.5*3.4/24; x.lineCap = 'butt'; x.lineJoin = 'miter'; const e = W*.5/24, m = (a, b) => [(a-12)*e, (b-12)*e]; x.beginPath();
      if (hit[i]) { x.moveTo(...m(3, 12.5)); x.lineTo(...m(9, 18.5)); x.lineTo(...m(21, 5.5)) } else { x.moveTo(...m(5, 5)); x.lineTo(...m(19, 19)); x.moveTo(...m(19, 5)); x.lineTo(...m(5, 19)) } x.stroke() }
    x.restore();
  };
  return (x, t) => {
    x.fillStyle = C.bone; x.fillRect(0, 0, w, h);
    txt(x, 'AI Screening Workflow', P, tall ? 44 : 72, { f: 'syne', s: tall ? 17 : 21, w: 700, c: C.void }); if (!tall) label(x, 'Applied LLMs · Evaluation', w-P, 71, C.boneAsh, 'right');
    const settled = t < 2.35, u = settled ? 99 : t, leave = settled ? between(t, 1.85, 2.3) : 0;
    const tags = settled ? 1-leave : between(u, 7, 7.3), tag2 = settled ? 1-leave : between(u, 7.6, 7.9), ts = { s: tall ? 15 : 19, w: 500, c: C.void };
    if (tags) { x.globalAlpha = tags; txt(x, `The AI matched me: ${OK}`, P, y1-(tall ? 11 : 14), ts); x.globalAlpha = tag2; txt(x, `Always saying Reject: ${BASE}`, P, y2-(tall ? 11 : 14), ts); x.globalAlpha = 1 }
    for (let i = 0; i < BASE; i++) { const q = settled ? 1-between(leave, i*.03, .6+i*.03) : between(u, 7.7+i*.055, 8.05+i*.055); if (q <= 0) continue; const [gx, gy] = seat(i, y2), s = .6+.4*outBack(q); x.globalAlpha = q; x.strokeStyle = C.void; x.lineWidth = 2; x.strokeRect(gx+c2*(1-s)/2+1, gy+c2*1.32*(1-s)/2+1, c2*s-2, c2*1.32*s-2); x.globalAlpha = 1 }
    const win = settled || u > 8.9;
    V.forEach((_, i) => {
      const [gx, gy] = grid[i];
      if (settled) { if (!hit[i]) return; const [rx, ry] = seat(order[i], y1), q = between(leave, order[i]*.03, .55+order[i]*.03); return card(x, i, rx, ry+q*q*h, k2, q*.5*(hash(i)-.5), 1, 1-between(q, .8, 1), win && order[i] === OK-1) }
      const deal = between(u, 2.4+i*.05, 2.95+i*.05); if (!deal) return; const d = outBack(deal), turn = inOut(between(u, 4.3+i*.05, 4.95+i*.05));
      let px = w/2-cw/2+(gx-w/2+cw/2)*d, py = h+60+(gy-h-60)*d-sin(PI*turn)*(tall ? 12 : 24), s = 1, rot = (1-deal)*(hash(i)-.5)*.9, a = between(deal, 0, .2);
      if (hit[i]) { const q = inOut(between(u, 6.7+order[i]*.05, 7.5+order[i]*.05)), [rx, ry] = seat(order[i], y1); px += (rx-px)*q; py += (ry-py)*q-sin(PI*q)*h*.04; s = 1+(k2-1)*q }
      else { const o = hash(i, 2)*.35, q = between(u, 6.45+o, 7.2+o); py += q*q*h*1.1; rot += q*1.2*(hash(i, 4)-.5)*2; a *= 1-between(q, .8, 1) }
      card(x, i, px, py, s, rot, turn, a, win && order[i] === OK-1);
    });
    story(x, beats, t, P, h-(tall ? 34 : 44), w-P*2, C.void, tall ? 21 : 30);
  };
} };
