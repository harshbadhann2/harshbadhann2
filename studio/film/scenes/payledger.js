/* The lock. The race test of the real repo: 100 payments of 150 paise against one 10,000-paise wallet.
   Second 0 is the settled ending, so the picture is complete before it moves. */
FILM.payledger = { size: { wide: [1280, 720], tall: [390, 640] }, dur: 11.5, fps: 20, make(w, h, tall, D, x) {
  const N = D.requests, OK = min(N, floor(D.topup/D.amount)), P = tall ? 20 : 51, fmt = n => n.toLocaleString('en-US');
  const size = fitSize(x, fmt(D.topup), w-P*2), base = tall ? 132+size*.36 : 70+size*.93, r = tall ? 4.1 : 8, step = r*2.85, mid = tall ? h*.56 : h*.69, gate = tall ? w*.47 : w/2;
  const colsP = tall ? 7 : 11, colsR = tall ? 4 : 6, left = tall ? w-P-(colsP-1)*step-r : gate+w*.105, reach = tall ? 52 : 92;
  const rowsP = Math.ceil(OK/colsP), rowsR = Math.ceil((N-OK)/colsR), refX = gate-(tall ? 24 : 74)-(colsR-1)*step, crowd = [], home = [];
  for (let i = 0; i < N; i++) {
    const a = i*2.39996, d = sqrt(i/N)*reach, k = i < OK ? i : i-OK; crowd[i] = [P+reach+r+cos(a)*d, mid+sin(a)*d];
    home[i] = i < OK ? [left+(k%colsP)*step, mid-(rowsP-1)*step/2+floor(k/colsP)*step] : [refX+(k%colsR)*step, mid-(rowsR-1)*step/2+floor(k/colsR)*step];
  }
  const beats = [[1.9, `${N} payments hit one wallet at the same moment.`], [4, 'A row lock makes them queue. One in, one out.'], [7.25, `After ${OK}, only ${fmt(D.topup-OK*D.amount)} paise is left. The other ${N-OK} are refused.`], [9.8, 'Nothing was spent twice.']];
  return (x, t) => {
    x.fillStyle = C.bone; x.fillRect(0, 0, w, h);
    txt(x, 'PayLedger', P, tall ? 44 : 72, { f: 'syne', s: tall ? 17 : 21, w: 700, c: C.void }); label(x, 'Backend · Payments', w-P, tall ? 43 : 71, C.boneAsh, 'right', tall ? 9.5 : 13);
    const back = between(t, 1.75, 3), turn = t < 1.75 ? 1e3 : between(t, 3.7, 9.7)*(N+6), open = t < 1.75 ? 1 : smooth(between(t, 3, 3.6)), shut = turn > OK+1;
    const jaw = (tall ? 58 : 100)*open, slot = r*(shut ? .2 : 2); x.fillStyle = shut ? C.ember : C.void; x.fillRect(gate-2, mid-slot-jaw, 4, jaw); x.fillRect(gate-2, mid+slot, 4, jaw);
    let paid = 0, no = 0;
    for (let i = 0; i < N; i++) {
      const [cx, cy] = crowd[i], [hx, hy] = home[i], ok = i < OK, go = between(turn, i, i+6), wait = 1-between(turn, i-2, i), G = ok ? gate : gate-r*2.2;
      const jit = wait*(t < 1.75 ? 0 : between(t, 2.6, 3)); let px = cx+sin(t*11+i*1.7)*1.6*jit, py = cy+cos(t*9.6+i)*1.6*jit;
      if (go > 0 && go < .45) { const q = inOut(go/.45); px += (G-px)*q; py += (mid-py)*q }
      else if (go >= .45) { const q = ok ? outExpo((go-.45)/.55) : outBack((go-.45)/.55); px = G+(hx-G)*q; py = mid+(hy-mid)*q-sin(PI*between(go, .45, 1))*(ok ? 0 : h*.07) }
      let served = go >= .45;
      if (t >= 1.75 && t < 3.2) {                                             // everyone goes back to the crowd
        const q = inOut(between(back, hash(i, 7)*.35, .65+hash(i, 7)*.35)); px = hx+(cx-hx)*q; py = hy+(cy-hy)*q-sin(PI*q)*(ok ? 40 : -26)*(tall ? .5 : 1); served = q < .5;
      }
      if (served) ok ? paid++ : no++;
      if (served && !ok) { x.lineWidth = tall ? 1.5 : 2; x.strokeStyle = C.ember; x.beginPath(); x.arc(px, py, r-1, 0, TAU); x.stroke() }
      else { const hot = go > .3 && go < .62 && ok && t > 3.2; x.fillStyle = hot ? C.signal : C.void; disc(x, px, py, r); if (hot) { x.lineWidth = 2; x.strokeStyle = C.void; x.beginPath(); x.arc(px, py, r, 0, TAU); x.stroke() } }
    }
    display(x, fmt(D.topup-paid*D.amount), P-size*.02, base, size, C.void);
    txt(x, 'paise left in the wallet', P, base+(tall ? 36 : 62), { s: tall ? 15 : 21, c: C.boneAsh });
    const seen = t < 1.75 ? 1 : between(t, 4.1, 4.5)*1, big = tall ? 26 : 46;
    if (seen && turn > 1) { x.globalAlpha = seen; const py = mid+(max(rowsP, rowsR)-1)*step/2+(tall ? 42 : 0), px = tall ? left-r : left+(colsP-1)*step+r+26;
      const wd = display(x, String(paid), px, tall ? py : mid+12, big, C.void); txt(x, 'paid', px, tall ? py+19 : mid+38, { s: tall ? 13 : 18, c: C.boneAsh });
      if (no) { const qx = tall ? refX-r : refX-r-26, a = tall ? 'left' : 'right', w2 = display(x, String(no), qx, tall ? py : mid+12, big, C.ember, a); txt(x, 'refused', qx, tall ? py+19 : mid+38, { s: tall ? 13 : 18, c: C.boneAsh, a }) } x.globalAlpha = 1 }
    story(x, beats, t, P, h-(tall ? 34 : 44), w-P*2, C.void, tall ? 21 : 30);
  };
} };
