"""Cartes d'animation reutilisables : chaque phrase de la voix = une carte.
Chaque carte est une fonction (d, u, D, c, th) : u = temps depuis le debut de la carte, D = duree de la carte,
c = parametres de la carte, th = theme (couleurs)."""
import math
import numpy as np
import engine as E
from engine import (txt, parts, pop, rrect, ring, chip, phone, axes, eo3, eio, eob, clamp, fr, sc, dim,
                    fitsize, font, ANTON, POP, WHITE, GREY, BLACK)

RED = (255, 72, 92)


def col(th, k):
    return {"a": th["a"], "b": th["b"], "w": WHITE, "g": GREY, "r": RED, "k": (70, 255, 110)}[k]


# ------------------------------------------------------------------ texte
def c_lines(d, u, D, c, th):
    lines = c["lines"]
    n = len(lines)
    inst = c.get("instant", False)
    sizes = [fitsize(ANTON, s, z, 900) for s, z, _ in lines]
    gap = 0.14
    H = sum(sizes) * 1.0 + gap * sum(sizes) / n * (n - 1)
    y = c.get("y", 880) - H / 2
    step = min(0.17, 0.55 * D / max(n, 1))
    for k, (s, z, ck) in enumerate(lines):
        h = sizes[k]
        yc = y + h / 2
        y += h + gap * sum(sizes) / n
        if inst:
            sc_ = 1 + 0.16 * (1 - eo3(u / 0.2))
            a = 1.0
        else:
            sc_, a = pop(u, 0.03 + k * step, 0.30)
        if ck in ("a", "b"):
            sc_ *= 1 + 0.012 * math.sin(u * 8 + k)
        txt(d, s, 540, yc, z, col(th, ck), a=a, scale=sc_, maxw=900)
    if c.get("foot"):
        s_, a_ = pop(u, 0.5, 0.3)
        txt(d, c["foot"], 540, 1400, 30, GREY, a=a_, path=POP, maxw=900)


# ------------------------------------------------------------------ nombre qui monte
def c_num(d, u, D, c, th):
    if c.get("top"):
        s, a = pop(u, 0.03, 0.3)
        txt(d, c["top"], 540, 560, c.get("topsize", 90), WHITE, a=a, scale=s, maxw=900)
    v0, v1 = c.get("v0", 0), c["v1"]
    dur = min(0.9, 0.7 * D)
    p = eo3(u / dur)
    v = v0 + (v1 - v0) * p
    s, a = pop(u, 0.1, 0.3)
    fmt = c.get("fmt", "{v}")
    st = fmt.replace("{v}", fr(v, c.get("dec", 0)))
    k = 1 + 0.02 * math.sin(u * 10) * (1 if p >= 1 else 0)
    txt(d, st, 540, 900, c.get("size", 300), col(th, c.get("ck", "a")), a=a, scale=s * k, maxw=900)
    if c.get("bottom"):
        s, a = pop(u, 0.45, 0.3)
        txt(d, c["bottom"], 540, 1170, c.get("bsize", 90), WHITE, a=a, scale=s, maxw=900)
    if c.get("foot"):
        s, a = pop(u, 0.6, 0.3)
        txt(d, c["foot"], 540, 1400, 30, GREY, a=a, path=POP, maxw=900)


# ------------------------------------------------------------------ pastilles
def c_chips(d, u, D, c, th):
    items = c["items"]
    n = len(items)
    cols = c.get("cols", 1)
    w, h = c.get("w", 760), c.get("h", 110)
    pitch = c.get("pitch", h + 36)
    rows = (n + cols - 1) // cols
    y0 = c.get("y", 880) - (rows - 1) * pitch / 2
    step = min(0.28, 0.6 * D / n)
    if c.get("top"):
        s, a = pop(u, 0.02, 0.3)
        txt(d, c["top"], 540, y0 - pitch * 0.5 - 150, 100, WHITE, a=a, scale=s, maxw=900)
    for i, (lab, ck) in enumerate(items):
        r, q = divmod(i, cols)
        in_row = min(cols, n - r * cols)
        cx = 540 + (q - (in_row - 1) / 2) * (w + 30)
        cy = y0 + r * pitch
        s, a = pop(u, 0.05 + i * step, 0.28)
        mode = c.get("mode", "")
        cc = col(th, ck)
        if mode == "strike_late" and ck == "r":
            f = clamp((u - D * 0.45) / 0.3)
            cc = (cc[0], cc[1], cc[2])
            a *= 1 - 0.6 * f
        chip(d, cx, cy, w, h, lab, cc, a=a, size=c.get("size", 46), s=s)
        if mode == "strike_late" and ck == "r":
            f = eo3((u - D * 0.45) / 0.3)
            if f > 0:
                d.line([(cx - w / 2 * f, cy), (cx + w / 2 * f, cy)], fill=sc(RED), width=9)
    if c.get("bottom"):
        s, a = pop(u, 0.05 + n * step, 0.3)
        txt(d, c["bottom"], 540, y0 + (rows - 1) * pitch + h + 90, c.get("bsize", 100), col(th, c.get("bck", "a")),
            a=a, scale=s, maxw=900)
    if c.get("foot"):
        txt(d, c["foot"], 540, 1400, 30, GREY, a=clamp((u - 0.5) / 0.3), path=POP, maxw=900)


# ------------------------------------------------------------------ points (52 lundis, 66 jours)
def c_dots(d, u, D, c, th):
    total, cols = c["total"], c["cols"]
    rows = (total + cols - 1) // cols
    sp = c.get("sp", 76)
    r0 = sp * 0.36
    gx = 540 - (cols - 1) * sp / 2
    gy = c.get("y", 880) - (rows - 1) * sp / 2
    p = eo3(u / max(0.4, 0.8 * D))
    show = c["s0"] + (c["s1"] - c["s0"]) * p
    lit = c["l0"] + (c["l1"] - c["l0"]) * eio(u / max(0.4, 0.9 * D))
    for i in range(total):
        if i + 0.5 > show:
            continue
        cx = gx + (i % cols) * sp
        cy = gy + (i // cols) * sp
        on = i < lit
        pulse = 1 + 0.10 * math.sin(u * 7 + i * 0.4) if on and c.get("pulse") else 1
        cc = th["a"] if on else (70, 78, 104)
        if c.get("mark") is not None and i == c["mark"] and on:
            cc = th["b"]
        age = u - (i / max(total, 1)) * 0.8 * D
        boost = 0.5 * max(0.0, 1 - age * 6) if (age >= 0 and c["s0"] < c["s1"]) else 0.0
        r = r0 * pulse * (1 + boost) if on else r0
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=sc(cc))
    if c.get("top"):
        s, a = pop(u, 0.05, 0.3)
        txt(d, c["top"], 540, gy - sp * 0.9 - 70, c.get("topsize", 120), WHITE, a=a, scale=s, maxw=900)
    if c.get("bottom"):
        s, a = pop(u, 0.35, 0.3)
        txt(d, c["bottom"], 540, gy + (rows - 1) * sp + sp * 0.9 + 80, c.get("bsize", 130), col(th, c.get("bck", "a")),
            a=a, scale=s, maxw=900)
    if c.get("foot"):
        txt(d, c["foot"], 540, 1400, 30, GREY, a=clamp((u - 0.5) / 0.3), path=POP, maxw=900)


# ------------------------------------------------------------------ blocs des 168 heures
def c_blocks(d, u, D, c, th):
    total, cols = 168, 12
    sp = 60
    gx = 540 - (cols - 1) * sp / 2
    gy = 480
    prog = eo3(u / max(0.4, 0.75 * D))
    segs = c["segs"]  # liste de (n_blocs, couleur) cumulatifs, le dernier croit
    shown = total if c.get("full", True) else int(total * prog)
    for i in range(total):
        if i + 1 > shown:
            continue
        cx = gx + (i % cols) * sp
        cy = gy + (i // cols) * sp
        cc = (60, 70, 98)
        acc = 0
        for j, (nb, ck) in enumerate(segs):
            end = acc + nb
            if j == len(segs) - 1:
                end = acc + nb * prog
            if acc <= i < end:
                cc = (78, 88, 120) if ck == "x" else col(th, ck)
            acc += nb
        pulse = 1 + 0.07 * math.sin(u * 8 + i * 0.3) if cc not in ((60, 70, 98), (78, 88, 120)) and c.get("pulse") else 1
        hh = sp * 0.40 * pulse
        d.rounded_rectangle([cx - hh, cy - hh, cx + hh, cy + hh], radius=8, fill=sc(cc))
    if c.get("top"):
        s, a = pop(u, 0.03, 0.3)
        txt(d, c["top"], 540, 330, c.get("topsize", 110), col(th, c.get("tck", "w")), a=a, scale=s, maxw=900)
    if c.get("bottom"):
        s, a = pop(u, 0.3, 0.3)
        txt(d, c["bottom"], 540, 1400, c.get("bsize", 100), col(th, c.get("bck", "a")), a=a, scale=s, maxw=900)


# ------------------------------------------------------------------ courbes 1,01^t et 0,99^t
def c_curve(d, u, D, c, th):
    L, T, R, B = 140, 430, 960, 1130
    axes(d, L, T, R, B)
    up = c["dir"] == "up"
    f0, f1 = c.get("p0", 0.0), c.get("p1", 1.0)
    p = f0 + (f1 - f0) * eio(u / max(0.5, 0.9 * D))
    n = 120
    pts = []
    for i in range(int(n * p) + 1):
        x = i / n
        day = x * 365
        if up:
            y = 1.01 ** day
            yy = B - (B - T) * (y - 1) / 37.0
        else:
            y = 0.99 ** day
            yy = T + (B - T) * (1 - y)
        pts.append((L + (R - L) * x, yy))
    cc = th["a"] if up else RED
    if len(pts) > 1:
        d.line(pts, fill=sc(cc), width=12, joint="curve")
        x, y = pts[-1]
        d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=sc(WHITE))
    txt(d, "JOUR 0", L + 40, B + 50, 36, GREY, path=POP, maxw=300)
    txt(d, "JOUR 365", R - 70, B + 50, 36, GREY, path=POP, maxw=300)
    v = 1.01 ** (365 * p) if up else 0.99 ** (365 * p)
    label = c["label"]
    s, a = pop(u, 0.02, 0.3)
    txt(d, label, 540, 330, 78, col(th, "w"), a=a, scale=s, maxw=900)
    if c.get("num"):
        s, a = pop(u, 0.2, 0.3)
        txt(d, c["num"].replace("{v}", fr(v, 1 if up else 2)), 540, 1285, c.get("size", 190), cc, a=a, scale=s, maxw=900)
    if c.get("foot"):
        txt(d, c["foot"], 540, 1420, 30, GREY, a=clamp((u - 0.3) / 0.3), path=POP, maxw=900)


# ------------------------------------------------------------------ anneau (24 h, 66 jours)
def c_ring(d, u, D, c, th):
    cx, cy, r = 540, 860, 330
    p = eio(u / max(0.5, 0.85 * D))
    frac = c["f0"] + (c["f1"] - c["f0"]) * p
    ring(d, cx, cy, r, 38, frac, th["a"], track=(40, 48, 72))
    v = c["v0"] + (c["v1"] - c["v0"]) * eo3(u / max(0.4, 0.7 * D))
    s, a = pop(u, 0.05, 0.3)
    txt(d, c["fmt"].replace("{v}", fr(v)), cx, cy - 10, c.get("size", 270), WHITE, a=a, scale=s, maxw=520)
    if c.get("sub"):
        txt(d, c["sub"], cx, cy + 190, 56, th["b"], a=a, scale=s, path=POP, maxw=520)
    if c.get("top"):
        s, a = pop(u, 0.0, 0.3)
        txt(d, c["top"], 540, 340, 100, WHITE, a=a, scale=s, maxw=900)
    if c.get("bottom"):
        s, a = pop(u, 0.4, 0.3)
        txt(d, c["bottom"], 540, 1330, c.get("bsize", 100), col(th, c.get("bck", "a")), a=a, scale=s, maxw=900)
    if c.get("foot"):
        txt(d, c["foot"], 540, 1440, 28, GREY, a=clamp((u - 0.5) / 0.3), path=POP, maxw=900)


# ------------------------------------------------------------------ telephone
def c_phone(d, u, D, c, th):
    s, a = pop(u, 0.02, 0.35)
    phone(d, 540, 800, 420 * s, 760 * s, th["b"], a=a)
    s2, a2 = pop(u, 0.3, 0.3)
    txt(d, c.get("text", "?"), 540, 800, 300, WHITE, a=a2, scale=s2)
    s3, a3 = pop(u, 0.2, 0.3)
    txt(d, c["top"], 540, 340, 90, WHITE, a=a3, scale=s3, maxw=900)


# ------------------------------------------------------------------ paie coupee en deux
def c_split(d, u, D, c, th):
    x0, x1, y, h = 110, 970, 860, 150
    f = c["f"]
    s, a = pop(u, 0.02, 0.3)
    txt(d, c.get("top", "TA PAIE"), 540, 560, 110, WHITE, a=a, scale=s, maxw=900)
    q = eo3(u / 0.5)
    xs = x0 + (x1 - x0) * f
    rrect(d, x0, y - h / 2, x1, y + h / 2, 30, fill=(60, 70, 98), a=1.0)
    rrect(d, x0, y - h / 2, x0 + (xs - x0) * q, y + h / 2, 30, fill=th["b"], a=1.0)
    if q > 0.95:
        s2, a2 = pop(u, 0.55, 0.3)
        txt(d, "ÉPARGNE", (x0 + xs) / 2, y + 140, 70, th["b"], a=a2, scale=s2, maxw=300)
        s3, a3 = pop(u, 0.9, 0.3)
        txt(d, "DÉPENSES", (xs + x1) / 2, y + 140, 70, GREY, a=a3, scale=s3, maxw=500)
    s4, a4 = pop(u, 0.2, 0.3)
    txt(d, c.get("bottom", "EN PREMIER"), 540, 1190, 120, th["a"], a=a4, scale=s4, maxw=900)
    if c.get("foot"):
        txt(d, c["foot"], 540, 1400, 30, GREY, a=clamp((u - 0.5) / 0.3), path=POP, maxw=900)


# ------------------------------------------------------------------ barres d'epargne sur 10 ans
def c_growth(d, u, D, c, th):
    L, B = 130, 1180
    n = 10
    bw = 62
    gap = (960 - L - n * bw) / (n - 1)
    for k in range(n):
        t0 = 0.05 + k * min(0.22, 0.6 * D / n)
        p = eo3((u - t0) / 0.35)
        hh = 640 * (k + 1) / n * p
        x = L + k * (bw + gap)
        if hh > 1:
            rrect(d, x, B - hh, x + bw, B, 14, fill=th["b"] if k == n - 1 else dim(th["b"], 0.55))
    d.line([(L - 10, B + 6), (970, B + 6)], fill=sc((48, 58, 86)), width=5)
    txt(d, "AN 1", L + bw / 2, B + 56, 34, GREY, path=POP, maxw=140)
    txt(d, "AN 10", L + 9 * (bw + gap) + bw / 2, B + 56, 34, GREY, path=POP, maxw=140)
    v = 6000 * eo3(u / max(0.6, 0.8 * D))
    s, a = pop(u, 0.05, 0.3)
    txt(d, f"{fr(v)} €", 540, 400, 230, th["b"], a=a, scale=s, maxw=900)
    txt(d, c.get("top", "50 € PAR MOIS"), 540, 560, 70, WHITE, a=a, scale=s, path=POP, maxw=900)
    if c.get("foot"):
        txt(d, c["foot"], 540, 1400, 30, GREY, a=clamp((u - 0.5) / 0.3), path=POP, maxw=900)


KINDS = {"lines": c_lines, "num": c_num, "chips": c_chips, "dots": c_dots, "blocks": c_blocks, "curve": c_curve,
         "ring": c_ring, "phone": c_phone, "split": c_split, "growth": c_growth}
