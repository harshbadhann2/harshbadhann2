/* Four tiles that sit edge to edge under the hero, each one its own link. */
[['links-1', '01', 'LinkedIn'], ['links-2', '02', 'LeetCode'], ['links-3', '03', 'Portfolio'], ['links-4', '04', 'Email']].forEach(([id, num, name], n) => {
  FILM[id] = { size: { wide: [320, 104], tall: [97.5, 78] }, dur: 5, fps: 20, make(w, h, tall) {
    return (x, t) => {
      const main = n === 2, bg = main ? C.signal : C.void, ink = main ? C.void : C.bone, q = between(t, .6+n*.8, 1.7+n*.8), run = inOut(q); x.fillStyle = bg; x.fillRect(0, 0, w, h); if (!main) { x.fillStyle = C.seam; x.fillRect(0, 0, w, 1); x.fillRect(0, h-1, w, 1); if (n) x.fillRect(0, 0, 1, h) }
      const px = tall ? 9 : n ? 28 : 51, y = tall ? 47 : 62, s = tall ? 11.5 : 21, o = { f: main ? 'body' : 'mono', s: main ? s*1.12 : s, w: main ? 500 : 400, t: main ? 0 : tall ? .02 : .1, c: ink }, str = main ? name : name.toUpperCase();
      if (!tall) txt(x, num, px, y-20, { f: 'mono', s: 11, c: main ? 'rgba(8,8,10,.6)' : C.ash }); const lx = tall ? px : px+22, wd = txt(x, str, lx, y, o), hop = sin(PI*q)*(tall ? 2 : 5);
      x.fillStyle = main ? C.void : C.bone; const u = y+(tall ? 6 : 10); if (q > 0 && q < 1) { x.fillStyle = main ? C.void : C.signal; run < .5 ? x.fillRect(lx+wd*run*2, u, wd*(1-run*2), 1.6) : x.fillRect(lx, u, wd*(run-.5)*2, 1.6) } else x.fillRect(lx, u, wd, 1.6);
      if (!tall) arrow(x, w-44+hop, y-16-hop, 16, main ? C.void : C.ash, 1.8);
    };
  } };
});
