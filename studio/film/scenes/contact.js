/* The last floor: the invitation, with Blip on top of it. */
FILM.contact = { size: { wide: [1280, 650], tall: [390, 500] }, dur: 9.92, fps: 20, blip: ['contact'], make(w, h, tall, D, x) {
  const P = tall ? 20 : 51, T = this.dur, word = 'LET’S TALK', s = tall ? fitSize(x, word, w-P*2-40) : 114, y = tall ? 322 : 456, X = tall ? P-1 : P+36, wd = wide(x, word, { f: 'syne', s, w: 800, t: -.045 }), hs = tall ? fitSize(x, 'HAVE SOMETHING', w-P*2) : 45, HL = tall ? ['HAVE SOMETHING', 'WORTH', 'BUILDING?'] : ['HAVE SOMETHING', 'WORTH BUILDING?'];
  return (x, t, i) => {
    x.fillStyle = C.void; x.fillRect(0, 0, w, h); columns(x, w, h, 'rgba(38,38,46,.42)', tall ? 3 : 6);
    label(x, 'Contact', P, tall ? 44 : 78, C.ash, 'left', tall ? 10 : 13); HL.forEach((l, k) => display(x, l, tall ? P : 252, (tall ? 88 : 92)+k*hs*.99, hs, C.bone));
    const hot = smooth(between(t, 3.6, 4))*(1-smooth(between(t, 7.4, 7.8))), mix = (a, b) => round(lerp(a, b, hot)), col = `rgb(${mix(237, 212)},${mix(234, 255)},${mix(228, 63)})`;
    display(x, word, X, y, s, col); const a = s*.52, gx = X+wd+(tall ? 12 : 34)+hot*(tall ? 4 : 14), gy = y-s*.62-hot*(tall ? 2 : 6); arrow(x, gx, gy, a, col, a*.1);
    blip(x, 'contact', i, tall ? w-112 : 1006, y-s*.7+1, tall ? 104 : 200);
    txt(x, D.email, tall ? P : X+4, y+(tall ? 34 : 56), { f: 'mono', s: tall ? 15 : 24, c: hot > .5 ? C.bone : C.ash }); const by = h-(tall ? 86 : 84); x.fillStyle = C.seam; x.fillRect(P, by, w-P*2, 1); const m = { f: 'mono', s: tall ? 11.5 : 16 };
    label(x, 'Availability', P, by+(tall ? 26 : 32), C.ash, 'left', tall ? 9.5 : 13); txt(x, D.status, P, by+(tall ? 46 : 58), m); if (tall) txt(x, D.relocate, P, by+64, { ...m, c: C.ash, s: 10.5 }); else { label(x, 'Based', w/2, by+32); txt(x, D.relocate, w/2, by+58, m); label(x, 'Local time', w-P, by+32, C.ash, 'right'); txt(x, 'IST · UTC+5:30', w-P, by+58, { ...m, a: 'right' }) }
  };
} };
