import sys, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool

W, H, FPS, DUR = 1080, 1920, 30, 30.0
_FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
ANTON = os.path.join(_FD, "Anton-Regular.ttf")
POP = os.path.join(_FD, "Poppins-Bold.ttf")
WHITE = (240, 244, 250)
GREY = (150, 160, 185)
AXIS = (48, 58, 86)
GRIDL = (22, 28, 46)
BLACK = (0, 0, 0)

G_ALPHA = 1.0


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def eo3(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def eio(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def eob(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def lerp(a, b, m):
    m = clamp(m)
    return tuple(a[i] + (b[i] - a[i]) * m for i in range(3))


def sc(c, a=1.0):
    k = clamp(a) * G_ALPHA
    return (int(c[0] * k), int(c[1] * k), int(c[2] * k))


def dim(c, k=0.6):
    return (c[0] * k, c[1] * k, c[2] * k)


def fr(n, dec=0):
    s = f"{n:,.{dec}f}"
    return s.replace(",", " ").replace(".", ",")


_fc = {}


def font(path, size):
    size = max(8, int(round(size)))
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]


def fitsize(path, s, size, maxw):
    w = font(path, size).getlength(s)
    return size * maxw / w if w > maxw else size


def txt(d, s, x, y, size, col, a=1.0, scale=1.0, path=ANTON, maxw=900, anchor="mm"):
    if a <= 0.004 or scale <= 0:
        return
    size = fitsize(path, s, size, maxw) * scale
    d.text((x, y), s, font=font(path, size), fill=sc(col, a), anchor=anchor)


def parts(d, items, cx, y, size, a=1.0, scale=1.0, path=ANTON, maxw=900):
    if a <= 0.004 or scale <= 0:
        return
    full = "".join(s for s, _ in items)
    size = fitsize(path, full, size, maxw) * scale
    f = font(path, size)
    total = sum(f.getlength(s) for s, _ in items)
    x = cx - total / 2
    for s, c in items:
        d.text((x, y), s, font=f, fill=sc(c, a), anchor="lm")
        x += f.getlength(s)


def pop(t, t0, dur=0.32):
    p = (t - t0) / dur
    if p <= 0:
        return 0.0, 0.0
    return 0.55 + 0.45 * eob(p), clamp(p * 5)


def rrect(d, x0, y0, x1, y1, r, fill=None, outline=None, w=3, a=1.0):
    if x1 - x0 < 2 or y1 - y0 < 2:
        return
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    d.rounded_rectangle([x0, y0, x1, y1], radius=r,
                        fill=sc(fill, a) if fill else None,
                        outline=sc(outline, a) if outline else None, width=w)


def ring(d, cx, cy, r, w, frac, col, a=1.0, track=None):
    box = [cx - r, cy - r, cx + r, cy + r]
    if track is not None:
        d.ellipse(box, outline=sc(track, a), width=w)
    frac = clamp(frac)
    if frac >= 0.999:
        d.ellipse(box, outline=sc(col, a), width=w)
    elif frac > 0.002:
        d.arc(box, -90, -90 + 360 * frac, fill=sc(col, a), width=w)


def donut(d, cx, cy, r, w, fracs, cols, hi=None, prog=1.0):
    box = [cx - r, cy - r, cx + r, cy + r]
    a0 = -90.0
    shown = 360.0 * clamp(prog)
    used = 0.0
    for i, f in enumerate(fracs):
        span = 360.0 * f
        a1 = a0 + span
        vis = min(span, max(0.0, shown - used))
        if vis > 0.3:
            c = cols[i] if (hi is None or hi == i) else dim(cols[i], 0.30)
            d.pieslice(box, a0, a0 + vis, fill=sc(c))
        used += span
        a0 = a1
    d.ellipse([cx - r + w, cy - r + w, cx + r - w, cy + r - w], fill=BLACK)
    # fines separations
    a0 = -90.0
    for f in fracs:
        ang = math.radians(a0)
        if 360.0 * clamp(prog) > (a0 + 90) + 1:
            d.line([(cx + (r - w) * math.cos(ang), cy + (r - w) * math.sin(ang)),
                    (cx + r * math.cos(ang), cy + r * math.sin(ang))], fill=BLACK, width=6)
        a0 += 360.0 * f


def axes(d, L, T, R, B):
    for k in range(1, 5):
        y = B - (B - T) * k / 4
        d.line([(L, y), (R, y)], fill=sc(GRIDL), width=2)
    d.line([(L, T), (L, B)], fill=sc(AXIS), width=4)
    d.line([(L, B), (R, B)], fill=sc(AXIS), width=4)


def chip(d, cx, cy, w, h, label, col, a=1.0, size=44, s=1.0):
    if a <= 0.004:
        return
    w *= s
    h *= s
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, h / 2, fill=dim(col, 0.22), outline=col, w=4, a=a)
    txt(d, label, cx, cy + 2, size * s, WHITE, a=a, path=POP, maxw=w - 36)


def phone(d, cx, cy, w, h, col, a=1.0):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 54, fill=(10, 12, 20), outline=col, w=8, a=a)
    rrect(d, cx - w / 2 + 22, cy - h / 2 + 60, cx + w / 2 - 22, cy + h / 2 - 60, 26, fill=dim(col, 0.10), a=a)
    rrect(d, cx - 46, cy - h / 2 + 22, cx + 46, cy - h / 2 + 38, 8, fill=col, a=a * 0.7)


def cup(d, cx, cy, s, col, t, a=1.0):
    cof = (120, 62, 24)
    d.polygon([(cx - s, cy - 0.8 * s), (cx + s, cy - 0.8 * s), (cx + 0.7 * s, cy + 0.8 * s), (cx - 0.7 * s, cy + 0.8 * s)],
              fill=sc(dim(col, 0.28), a))
    d.line([(cx - s, cy - 0.8 * s), (cx - 0.7 * s, cy + 0.8 * s), (cx + 0.7 * s, cy + 0.8 * s), (cx + s, cy - 0.8 * s)],
           fill=sc(col, a), width=9, joint="curve")
    d.ellipse([cx - s, cy - 0.95 * s, cx + s, cy - 0.65 * s], fill=sc(cof, a), outline=sc(col, a), width=8)
    d.arc([cx + 0.78 * s, cy - 0.55 * s, cx + 1.7 * s, cy + 0.35 * s], -80, 90, fill=sc(col, a), width=13)
    rrect(d, cx - 1.35 * s, cy + 0.86 * s, cx + 1.35 * s, cy + 1.02 * s, 8, fill=col, a=a)
    for k in range(3):
        x0 = cx + (k - 1) * 0.5 * s
        pts = []
        for j in range(0, 26):
            yy = cy - 1.1 * s - j * 0.055 * s
            xx = x0 + 0.09 * s * math.sin(j * 0.55 + t * 3 + k * 1.7)
            pts.append((xx, yy))
        al = a * (0.5 + 0.25 * math.sin(t * 2 + k))
        d.line(pts, fill=sc(WHITE, al * 0.6), width=7, joint="curve")


# ---------------------------------------------------------------- fond
yy, xx = np.mgrid[0:H, 0:W]
yy = yy.astype(np.float32)
xx = xx.astype(np.float32)
_g = (yy / H)[..., None]
_base = np.array([7, 13, 22], np.float32) * (1 - _g) + np.array([3, 5, 9], np.float32) * _g
_vd = np.sqrt(((xx - 540) / 540) ** 2 + ((yy - 960) / 960) ** 2)
VIG = (1 - 0.35 * np.clip(_vd / 1.2, 0, 1) ** 2)[..., None].astype(np.float32)


def _glow(col, k):
    dist = np.sqrt((xx - 540) ** 2 + (yy - 820) ** 2) / 1100
    m = np.clip(1 - dist, 0, 1) ** 2
    return m[..., None] * np.array(col, np.float32) * k


def make_bg(c, k=0.12):
    return ((_base + _glow(c, k)) * VIG).astype(np.float32)


_rng = np.random.default_rng(7)
PN = 70
PX = _rng.uniform(0, W, PN)
PY = _rng.uniform(0, H, PN)
PS = _rng.uniform(25, 90, PN)
PR = _rng.uniform(2, 5.5, PN)
PP = _rng.uniform(0, 6.28, PN)
PC = _rng.integers(0, 2, PN)


def particles(d, t, ca, cb, m):
    for i in range(PN):
        y = (PY[i] - PS[i] * t) % H
        x = PX[i] + 12 * math.sin(t * 0.8 + PP[i])
        a = 0.22 + 0.14 * math.sin(t * 2 + PP[i])
        col = sc(lerp(ca, cb, m) if PC[i] else WHITE, a)
        r = PR[i]
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)


def glitch_fx(arr, seed, g=1.0):
    r = np.random.default_rng(seed)
    dx = int(8 * g)
    arr[..., 0] = np.roll(arr[..., 0], dx, axis=1)
    arr[..., 2] = np.roll(arr[..., 2], -dx, axis=1)
    for _ in range(max(1, int(3 * g))):
        y = int(r.integers(300, 1500))
        h = int(r.integers(30, 90))
        sh = int(r.integers(-20, 20) * g)
        arr[y:y + h] = np.roll(arr[y:y + h], sh, axis=1)
    return arr


SPEC = None
BGS = None


def setup(spec):
    global SPEC, BGS
    SPEC = spec
    BGS = (make_bg(spec["ca"], spec.get("ka", 0.12)), make_bg(spec["cb"], spec.get("kb", 0.12)))


def frame(t):
    global G_ALPHA
    S = SPEC
    G_ALPHA = 1.0
    L = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(L)
    m = S["mix"](t)
    particles(d, t, S["pa"], S["pb"], m)
    start_of_scene = None
    for t0, t1, fn in S["scenes"]:
        if t0 <= t < t1:
            G_ALPHA = 1.0 if t1 > DUR else clamp((t1 - t) / S.get("fade", 0.16))
            fn(d, t)
            start_of_scene = t0
            break
    G_ALPHA = 1.0
    arr = np.asarray(L, dtype=np.float32).copy()
    for a, b in S["glitch"]:
        if a <= t < b:
            arr = glitch_fx(arr, int(t * 1000), 0.45 if a == 0.0 else 1.0)
            break
    amp = 0.0
    for te in S["slams"]:
        dt = t - te
        if 0 <= dt < 0.3:
            amp = max(amp, 10 * (1 - dt / 0.3) ** 2)
    if amp > 0.5:
        arr = np.roll(arr, (int(amp * math.cos(t * 211)), int(amp * math.sin(t * 173))), axis=(0, 1))
    flash = 0.0
    for te in S["slams"]:
        dt = t - te
        if 0 <= dt < 0.22:
            flash = max(flash, 0.10 * (1 - dt / 0.22))
    if start_of_scene and start_of_scene > 0:
        dt = t - start_of_scene
        if 0 <= dt < 0.14:
            flash = max(flash, 0.05 * (1 - dt / 0.14))
    small = arr.reshape(H // 4, 4, W // 4, 4, 3).mean(axis=(1, 3))
    sm = Image.fromarray(np.clip(small * 1.15, 0, 255).astype(np.uint8))
    g1 = np.asarray(sm.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR), dtype=np.float32)
    g2 = np.asarray(sm.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BILINEAR), dtype=np.float32)
    bg = BGS[0] * (1 - m) + BGS[1] * m
    out = bg + arr + 0.28 * g1 + 0.38 * g2 + flash * 255.0 * 0.5
    return np.clip(out, 0, 255).astype(np.uint8)


def frame_bytes(i):
    return frame(i / FPS).tobytes()


def sheet(name, times, cols=3):
    imgs = [Image.fromarray(frame(tt)).resize((432, 768), Image.LANCZOS) for tt in times]
    rows = (len(imgs) + cols - 1) // cols
    sh = Image.new("RGB", (432 * cols, 768 * rows))
    for k, im in enumerate(imgs):
        sh.paste(im, ((k % cols) * 432, (k // cols) * 768))
    sh.save(name)


def render_video(final):
    tmp = final.replace(".mp4", ".tmp.mp4")
    N = int(DUR * FPS)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(2) as pool:
        for b in pool.imap(frame_bytes, range(N), chunksize=3):
            p.stdin.write(b)
    p.stdin.close()
    rc = p.wait()
    if rc == 0:
        os.rename(tmp, final)
        print("OK", final)
    else:
        print("ffmpeg a echoue", rc)
        sys.exit(1)


def main(spec):
    setup(spec)
    mode = sys.argv[1]
    if mode == "preview":
        sheet(sys.argv[2], [float(x) for x in sys.argv[3:]])
    elif mode == "render":
        render_video(sys.argv[2])
