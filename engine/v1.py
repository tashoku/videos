import sys, math
sys.path.insert(0, "/home/claude/nv")
import engine as E
from engine import *

NAME = "v1"
TITLE = "La règle des 2 minutes"
VIO = (150, 100, 255)
VIOL = (175, 140, 255)
CYAN = (25, 242, 255)
MAG = (255, 46, 136)

SC = {"hook": (0.0, 3.6), "r1": (3.6, 9.4), "r2": (9.4, 15.2), "r3": (15.2, 21.0), "st": (21.0, 26.4), "cta": (26.4, 30.5)}
SLAMS = [0.35, 3.6, 9.4, 15.2, 21.0, 26.4]
GLITCH = [(0.0, 0.5), (3.6, 3.72), (9.4, 9.52), (15.2, 15.32), (21.0, 21.12), (26.4, 26.52)]

VO = [
    ("Tu repousses toujours tout ?", 0.15, 1.85),
    ("Voilà comment arrêter.", 1.95, 3.45),
    ("Règle numéro un. Commence par deux minutes.", 3.70, 6.60),
    ("Seulement deux minutes. Pas plus.", 6.70, 9.30),
    ("Règle numéro deux. Le plus dur, c'est de démarrer.", 9.50, 12.90),
    ("Une fois lancé, ton cerveau suit.", 13.00, 15.10),
    ("Règle numéro trois. Rends-le ridiculement facile.", 15.30, 18.80),
    ("Mets tes baskets. Ouvre ton cahier.", 18.90, 21.00),
    ("Chaque jour, ça devient une habitude.", 21.20, 24.00),
    ("Et les habitudes changent une vie.", 24.10, 26.30),
    ("Commence maintenant.", 26.50, 28.00),
    ("Deux minutes. C'est tout.", 28.10, 29.80),
]
CAPTION = ("Tu repousses toujours tout ? Commence par 2 minutes seulement ⏱️ "
           "#motivation #discipline #habitudes #procrastination #mindset")


def header(d, u, n, title, y=470, size=105):
    s, a = pop(u, 0.0, 0.3)
    txt(d, f"RÈGLE {n}", 540, 330, 50, VIOL, a=a, scale=s, path=POP, maxw=600)
    s, a = pop(u, 0.12, 0.3)
    txt(d, title, 540, y, size, WHITE, a=a, scale=s)


def s_hook(d, t):
    for i in range(6):
        x = 52 if i % 2 == 0 else 1028
        y = (200 + 330 * i + 60 * t) % (H + 200) - 100
        rrect(d, x - 44, y - 34, x + 44, y + 34, 16, outline=VIO, w=5, a=0.4)
        d.ellipse([x - 32, y - 11, x - 10, y + 11], outline=sc(VIOL, 0.4), width=4)
        d.line([(x - 2, y), (x + 30, y)], fill=sc(VIOL, 0.4), width=5)
    k = 1 + 0.18 * (1 - eo3(t / 0.22))
    txt(d, "TU REPOUSSES", 540, 700, 130, WHITE, scale=k, maxw=840)
    s, a = pop(t, 0.35, 0.28)
    txt(d, "TOUJOURS TOUT ?", 540, 930, 190, MAG, a=a, scale=s * (1 + 0.012 * math.sin(t * 9)), maxw=840)
    w = 780 * eo3((t - 1.0) / 0.5)
    if w > 0:
        d.rectangle([540 - w / 2, 1055, 540 + w / 2, 1069], fill=sc(MAG))
    s, a = pop(t, 1.95, 0.3)
    parts(d, [("VOICI COMMENT ", WHITE), ("ARRÊTER.", CYAN)], 540, 1240, 80, a=a, scale=s, maxw=860)


def s_r1(d, t):
    u = t - SC["r1"][0]
    header(d, u, 1, "2 MINUTES SEULEMENT")
    s, a = pop(u, 0.3, 0.35)
    p = eio((u - 0.9) / 3.4)
    col = lerp(VIO, CYAN, p)
    ring(d, 540, 1010, 270, 36, 1 - p if u >= 0.9 else 1.0, col, a=a, track=dim(VIO, 0.25))
    rem = 120 * (1 - p)
    mm, ss = int(rem) // 60, int(math.ceil(rem)) % 60 if rem < 119.99 else 0
    if rem >= 119.99:
        mm, ss = 2, 0
    elif ss == 0 and rem > 0:
        mm, ss = int(math.ceil(rem)) // 60, int(math.ceil(rem)) % 60
    lab = f"{mm:02d}:{ss:02d}" if rem > 0.5 else "00:00"
    txt(d, lab, 540, 1010, 190, WHITE, a=a, scale=s, maxw=420)
    s2, a2 = pop(u, 4.4, 0.3)
    txt(d, "C'EST TOUT.", 540, 1400, 110, CYAN, a=a2, scale=s2)


def s_r2(d, t):
    u = t - SC["r2"][0]
    s, a = pop(u, 0.0, 0.3)
    txt(d, "RÈGLE 2", 540, 330, 50, VIOL, a=a, scale=s, path=POP, maxw=600)
    s, a = pop(u, 0.12, 0.3)
    txt(d, "LE PLUS DUR :", 540, 450, 100, WHITE, a=a, scale=s)
    s, a = pop(u, 0.4, 0.3)
    txt(d, "DÉMARRER.", 540, 600, 160, MAG, a=a, scale=s)
    L, T, R, B = 130, 800, 950, 1290
    axes(d, L, T, R, B)
    txt(d, "EFFORT RESSENTI", L, T - 34, 34, GREY, path=POP, anchor="lm", maxw=500)
    txt(d, "DÉBUT", L, B + 40, 34, GREY, path=POP, anchor="lm")
    txt(d, "2 MIN", R, B + 40, 34, GREY, path=POP, anchor="rm")
    p = eio((u - 1.0) / 2.4)
    pts = []
    n = 70
    for i in range(n + 1):
        x = i / n
        if x > p:
            break
        y = 0.08 + 0.92 * math.exp(-4.2 * x)
        pts.append((x, (L + 20 + (R - L - 40) * x, B - 20 - (B - T - 40) * y)))
    for i in range(1, len(pts)):
        d.line([pts[i - 1][1], pts[i][1]], fill=sc(lerp(MAG, CYAN, pts[i][0] * 1.1)), width=14)
    if pts:
        ex, ey = pts[-1][1]
        d.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], fill=sc(WHITE))
    s, a = pop(u, 1.4, 0.3)
    txt(d, "LE PIRE MOMENT", L + 330, T + 40, 36, MAG, a=a, scale=s, path=POP, maxw=420)
    s, a = pop(u, 3.6, 0.3)
    txt(d, "Une fois lancé, ça suit.", 540, 1430, 56, WHITE, a=a, scale=s, path=POP, maxw=880)


ROWS = [("Courir 1 h", "Mettre mes baskets"), ("Écrire un livre", "Écrire une phrase"), ("Tout ranger", "Ranger 1 objet")]
ROW_T = [0.6, 1.9, 3.2]


def s_r3(d, t):
    u = t - SC["r3"][0]
    header(d, u, 3, "RENDS-LE RIDICULE")
    for i, (old, new) in enumerate(ROWS):
        u0 = ROW_T[i]
        s, a = pop(u, u0, 0.3)
        if a <= 0:
            continue
        cy = 800 + 245 * i
        rrect(d, 110, cy - 100, 970, cy + 100, 30, fill=dim(VIO, 0.16), outline=VIO, w=5, a=a)
        fo = fitsize(POP, old, 52, 740)
        txt(d, old, 160, cy - 42, 52, GREY, a=a, path=POP, anchor="lm", maxw=740)
        sp = eio((u - u0 - 0.45) / 0.3)
        if sp > 0:
            wd = font(POP, fo).getlength(old)
            d.line([(160, cy - 42), (160 + wd * sp, cy - 42)], fill=sc(MAG), width=7)
        s2, a2 = pop(u, u0 + 0.8, 0.3)
        txt(d, "→ " + new, 160, cy + 34, 68, CYAN, a=a2, scale=s2, anchor="lm", maxw=780)


def s_st(d, t):
    u = t - SC["st"][0]
    if u < 3.0:
        s, a = pop(u, 0.0, 0.3)
        txt(d, "CHAQUE JOUR,", 540, 400, 110, WHITE, a=a, scale=s)
        s, a = pop(u, 0.5, 0.3)
        txt(d, "UN PETIT PAS.", 540, 560, 140, CYAN, a=a, scale=s)
    else:
        s, a = pop(u, 3.0, 0.3)
        txt(d, "LES HABITUDES", 540, 400, 110, WHITE, a=a, scale=s)
        s, a = pop(u, 3.4, 0.3)
        txt(d, "CHANGENT UNE VIE.", 540, 560, 120, CYAN, a=a, scale=s)
    base = 1420
    sw = 98
    x0 = 150
    tops = []
    for i in range(8):
        ui = 0.5 + 0.38 * i
        top = base - 85 - 78 * i
        tops.append(top)
        pr = eob((u - ui) / 0.3)
        if u < ui:
            continue
        col = lerp(VIO, CYAN, i / 7)
        h = (base - top) * clamp(pr)
        rrect(d, x0 + i * sw, base - h, x0 + i * sw + sw - 10, base, 14, fill=dim(col, 0.34), outline=col, w=5)
    # balle
    f = (u - 0.6) / 0.38
    if f >= 0:
        i = min(7, int(f))
        fi = f - i if f < 7 else 1.0
        if i >= 7:
            i, fi = 7, 1.0
        i2 = min(7, i + 1)
        bx = x0 + (i + (i2 - i) * fi) * sw + (sw - 10) / 2
        by = tops[i] + (tops[i2] - tops[i]) * fi - 38 - 60 * math.sin(math.pi * fi) * (1 if i2 != i else 0)
        d.ellipse([bx - 30, by - 30, bx + 30, by + 30], fill=sc(WHITE))


def s_cta(d, t):
    u = t - SC["cta"][0]
    s, a = pop(u, 0.0, 0.3)
    txt(d, "COMMENCE", 540, 720, 130, WHITE, a=a, scale=s)
    s, a = pop(u, 0.5, 0.3)
    txt(d, "MAINTENANT.", 540, 960, 200, CYAN, a=a, scale=s, maxw=900)
    s, a = pop(u, 1.7, 0.3)
    txt(d, "Deux minutes. C'est tout.", 540, 1190, 56, WHITE, a=a, scale=s, path=POP, maxw=880)


SPEC = {
    "scenes": [(SC["hook"][0], SC["hook"][1], s_hook), (SC["r1"][0], SC["r1"][1], s_r1),
               (SC["r2"][0], SC["r2"][1], s_r2), (SC["r3"][0], SC["r3"][1], s_r3),
               (SC["st"][0], SC["st"][1], s_st), (SC["cta"][0], SC["cta"][1], s_cta)],
    "slams": SLAMS, "glitch": GLITCH, "ca": VIO, "cb": CYAN,
    "mix": lambda t: eio((t - 21.0) / 0.6), "pa": VIO, "pb": CYAN,
}


def music():
    import music as M
    m = M.Mus(seed=21)
    roots = [73.42, 58.27, 87.31, 65.41]
    chords = [[293.66, 349.23, 440, 587.33], [233.08, 293.66, 349.23, 466.16],
              [349.23, 440, 523.25, 698.46], [261.63, 329.63, 392, 523.25]]
    m.place(m.boom(), 0.0, 0.9)
    m.place(m.boom(1.2), 0.35, 0.6)
    m.groove(roots, chords)
    m.impacts([3.6, 9.4, 15.2, 21.0, 26.4])
    tk = 3.6 + 0.9
    while tk < 3.6 + 4.3:
        m.place(m.tick(), tk, 0.5)
        tk += 0.25
    m.place(m.ching(), 8.0, 0.9)
    m.place(m.sweep_down(2.4, 900, 200), 10.4, 0.5)
    for ts in (15.8, 17.1, 18.4):
        m.place(m.pluck(1046.5), ts, 0.5)
        m.place(m.blip(1568, 0.15), ts + 0.7, 0.4)
    for i, f in enumerate([392, 440, 523.25, 587.33, 659.25, 783.99, 880, 1046.5]):
        m.place(m.pluck(f), 21.5 + 0.38 * i, 0.5)
    m.place(m.ching(), 24.8, 0.8)
    m.place(m.pad([293.66, 349.23, 440, 146.83], 3.6), 26.4, 0.8)
    m.place(m.ching(), 26.9, 0.9)
    for j, f in enumerate([587.33, 698.46, 880, 1174.66]):
        m.place(m.pluck(f), 28.1 + 0.2 * j, 0.45)
    m.master("/home/claude/nv/out/v1_music.wav")


if __name__ == "__main__":
    if sys.argv[1] == "music":
        music()
    else:
        E.main(SPEC)
