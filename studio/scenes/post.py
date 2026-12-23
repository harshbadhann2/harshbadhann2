"""Composite RGBA frames onto GitHub's dark and light page colours and pack them as looping WebP."""
import cv2, numpy as np, sys, glob, os
from PIL import Image
BG = {'dark': (13, 17, 23), 'light': (255, 255, 255)}
def clean(im):
    """smooth the few-sample alpha edge on premultiplied colour"""
    f = im.astype(np.float32); a = f[..., 3:]/255; pm = np.dstack([f[..., :3]*a, f[..., 3]])
    bl = cv2.GaussianBlur(pm, (0, 0), .75); e = ((im[..., 3] > 3) & (im[..., 3] < 252)).astype(np.uint8)
    e = cv2.GaussianBlur(cv2.dilate(e, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)[..., None]
    return pm*(1-e)+bl*e
def comp(path, th):
    pm = clean(cv2.imread(path, cv2.IMREAD_UNCHANGED)); h, w = pm.shape[:2]; a = pm[..., 3:]/255; bg = np.full((h, w, 3), BG[th][::-1], np.float32)
    s = cv2.resize(pm[..., 3], (w//4, h//4), interpolation=cv2.INTER_AREA)
    if th == 'light':
        s = cv2.warpAffine(cv2.GaussianBlur(s, (0, 0), 5), np.float32([[1, 0, 1.5], [0, 1, 5]]), (w//4, h//4))
        fade = np.ones_like(s); fade[:int(h*.075)] = np.linspace(0, 1, int(h*.075))[:, None]; fade[-8:] = np.linspace(1, 0, 8)[:, None]; fade[:, :6] *= np.linspace(0, 1, 6); fade[:, -6:] *= np.linspace(1, 0, 6)
        bg *= 1-cv2.resize(s*fade, (w, h))[..., None]/255*np.array([.16, .22, .24], np.float32)
    out = pm[..., :3]+bg*(1-a)
    if th == 'dark':                                                        # a little bloom from the lit blocks
        q = cv2.resize(pm[..., :3], (w//4, h//4), interpolation=cv2.INTER_AREA); m = np.clip((q.max(2, keepdims=True)-150)/105, 0, 1)
        out = out+cv2.resize(cv2.GaussianBlur(q*m, (0, 0), 7), (w, h))*.10*(1-a*.6)
    return np.clip(out+.5, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    src, name, fps, q, dst = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; F = sorted(glob.glob(f'{src}/*.png')); os.makedirs(dst, exist_ok=True)
    for th in BG:
        I = [Image.fromarray(comp(f, th)[..., ::-1]) for f in F]
        n = 4 if name == 'deck' else 1; w, h = I[0].size                     # the link deck is cut into four clickable tiles
        for k in range(n):
            J = [i.crop((k*w//n, 0, (k+1)*w//n, h)) for i in I] if n > 1 else I; fn = f'{dst}/{name}{"-%d" % (k+1) if n > 1 else ""}-{th}.webp'
            J[0].save(fn, save_all=True, append_images=J[1:], duration=round(1000/fps), loop=0, quality=q, method=4)
            print(os.path.basename(fn), len(J), 'frames', round(os.path.getsize(fn)/1e6, 2), 'MB', flush=True)
