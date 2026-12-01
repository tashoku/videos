import sys, math
sys.path.insert(0, "/home/claude/nv")
import engine as E
from engine import *

NAME = "v3"
TITLE = "La règle 50/30/20"
BLUE = (60, 140, 255)
PINK = (255, 60, 160)
GREEN = (70, 255, 100)
FR = [0.5, 0.3, 0.2]
COLS = [BLUE, PINK, GREEN]

SC = {"hook": (0.0, 5.4), "a": (5.4, 11.0), "b": (11.0, 16.6), "c": (16.6, 22.2), "rec": (22.2, 30.5)}
SLAMS = [0.35, 2.4, 5.4, 11.0, 16.6, 22.2]
GLITCH = [(0.0, 0.5), (2.4, 2.52), (5.4, 5.52), (11.0, 11.12), (16.6, 16.72), (22.2, 22.32)]

VO = [
    ("Tu ne sais pas où va ton argent ?", 0.15, 2.20),
    ("Utilise la règle cinquante, trente, vingt.", 2.35, 5.30),
    ("Cinquante pour cent : tes besoins.", 5.50, 8.30),
    ("Loyer, courses, transports.", 8.40, 10.90),
    ("Trente pour cent : tes envies.", 11.10, 13.70),
    ("Sorties, abonnements, plaisir.", 13.80, 16.40),
    ("Vingt pour cent : ton futur.", 16.70, 19.10),
    ("Épargne et projets.", 19.20, 21.90),
    ("Sur mille euros : cinq cents, trois cents, deux cents.", 22.30, 26.20),
    ("Simple à retenir.", 26.30, 27.80),
    ("Essaie ce mois-ci.", 27.90, 29.40),
]
CAPTION = ("Tu ne sais pas où va ton argent ? Essaie la règle 50/30/20 💰 "
           "#argent #budget #50302 #financepersonnelle #astuces")


def euro_bubbles(d, t):
    for i in range(6):
        x = 52 if i % 2 == 0 else 1028
        y = (260 + 310 * i + 55 * t) % (H + 200) - 100
        d.ellipse([x - 42, y - 42, x + 42, y + 42], outline=sc(BLUE if i % 2 else PINK, 0.4), width=5)
        d.text((x, y), "€", font=font(POP, 44), fill=sc(WHITE, 0.4), anchor="mm")


def s_hook(d, t):
    euro_bubbles(d, t)
    if t < 2.35:
        k = 1 + 0.18 * (1 - eo3(t / 0.22))
        txt(d, "TU NE SAIS PAS", 540, 680, 110, WHITE, scale=k)
        s, a = pop(t, 0.35, 0.28)
        txt(d, "OÙ VA TON ARGENT ?", 540, 900, 150, PINK, a=a, scale=s * (1 + 0.012 * math.sin(t * 9)), maxw=840)
        w = 780 * eo3((t - 1.0) / 0.5)
        if w > 0:
            d.rectangle([540 - w / 2, 1010, 540 + w / 2, 1024], fill=sc(PINK))
        return
    s, a = pop(t, 2.4, 0.3)
    txt(d, "LA RÈGLE", 540, 470, 90, WHITE, a=a, scale=s)
    s, a = pop(t, 2.55, 0.3)
    parts(d, [("50", BLUE), (" / ", WHITE), ("30", PINK), (" / ", WHITE), ("20", GREEN)], 540, 690, 230, a=a, scale=s, maxw=860)
    donut(d, 540, 1130, 230, 80, FR, COLS, prog=eio((t - 3.0) / 1.6))


SECT = [
    (0, "50 %", "TES BESOINS", [("LOYER", 3.0), ("COURSES", 3.6), ("TRANSPORTS", 4.2)]),
    (1, "30 %", "TES ENVIES", [("SORTIES", 2.8), ("ABONNEMENTS", 3.4), ("PLAISIR", 4.0)]),
    (2, "20 %", "TON FUTUR", [("ÉPARGNE", 2.6), ("PROJETS", 3.3)]),
]


def sect(d, t, key):
    idx, pct, lab, chips = SECT[key]
    u = t - [SC["a"], SC["b"], SC["c"]][key][0]
    col = COLS[idx]
    s, a = pop(u, 0.0, 0.3)
    txt(d, pct, 540, 500, 320, col, a=a, scale=s)
    s, a = pop(u, 0.25, 0.3)
    txt(d, lab, 540, 720, 110, WHITE, a=a, scale=s)
    donut(d, 540, 1080, 230, 80, FR, COLS, hi=idx)
    n = len(chips)
    xs = [195, 500, 805] if n == 3 else [350, 650]
    for (name, ut), x in zip(chips, xs):
        s, a = pop(u, ut, 0.28)
        chip(d, x, 1390, 280, 90, name, col, a=a, size=40, s=s)


def s_a(d, t):
    sect(d, t, 0)


def s_b(d, t):
    sect(d, t, 1)


def s_c(d, t):
    sect(d, t, 2)


ROWS = [(500, "BESOINS", BLUE, 0.4), (300, "ENVIES", PINK, 1.7), (200, "FUTUR", GREEN, 3.0)]


def s_rec(d, t):
    u = t - SC["rec"][0]
    s, a = pop(u, 0.0, 0.3)
    txt(d, "SUR 1 000 €", 540, 370, 110, WHITE, a=a, scale=s)
    for i, (amt, lab, col, u0) in enumerate(ROWS):
        if u < u0:
            continue
        cy = 620 + 230 * i
        g = eob((u - u0) / 0.5)
        val = amt * eio((u - u0) / 0.8)
        txt(d, f"{fr(val)} € · {lab}", 110, cy - 62, 52, col, a=clamp(g * 3), path=POP, anchor="lm", maxw=820)
        L = 110
        ln = 720 * amt / 500 * g
        rrect(d, L, cy - 18, L + ln, cy + 52, 18, fill=dim(col, 0.4), outline=col, w=5)
    s, a = pop(u, 4.1, 0.3)
    txt(d, "SIMPLE À RETENIR.", 540, 1290, 84, WHITE, a=a, scale=s)
    s, a = pop(u, 5.7, 0.3)
    txt(d, "ESSAIE CE MOIS-CI.", 540, 1440, 120, GREEN, a=a, scale=s, maxw=900)
    s, a = pop(u, 5.9, 0.3)
    txt(d, "Repère général, pas un avis financier.", 540, 1555, 32, GREY, a=a, scale=s, path=POP, maxw=900)


SPEC = {
    "scenes": [(SC["hook"][0], SC["hook"][1], s_hook), (SC["a"][0], SC["a"][1], s_a), (SC["b"][0], SC["b"][1], s_b),
               (SC["c"][0], SC["c"][1], s_c), (SC["rec"][0], SC["rec"][1], s_rec)],
    "slams": SLAMS, "glitch": GLITCH, "ca": BLUE, "cb": GREEN,
    "mix": lambda t: eio((t - 22.2) / 0.6), "pa": BLUE, "pb": PINK,
}


def music():
    import music as M
    m = M.Mus(seed=23)
    roots = [82.41, 65.41, 49.0, 73.42]
    chords = [[329.63, 392, 493.88, 659.25], [261.63, 329.63, 392, 523.25],
              [196, 246.94, 293.66, 392], [293.66, 369.99, 440, 587.33]]
    m.place(m.boom(), 0.0, 0.9)
    m.place(m.boom(1.2), 0.35, 0.6)
    m.groove(roots, chords)
    m.impacts([2.4, 5.4, 11.0, 16.6, 22.2])
    m.place(m.riser(1.6), 3.0, 0.5)
    m.place(m.ching(), 4.7, 0.7)
    for ts, f in ((8.4, 587.33), (9.0, 659.25), (9.6, 783.99), (13.8, 587.33), (14.4, 659.25), (15.0, 783.99),
                  (19.2, 659.25), (19.9, 880)):
        m.place(m.pluck(f), ts, 0.55)
    for ts in (22.6, 23.9, 25.2):
        m.place(m.pluck(783.99), ts, 0.55)
        m.place(m.blip(1174.66, 0.14), ts + 0.2, 0.4)
    m.place(m.ching(), 26.3, 0.9)
    m.place(m.pad([329.63, 392, 493.88, 164.81], 3.6), 26.4, 0.8)
    m.place(m.ching(), 27.9, 0.9)
    for j, f in enumerate([659.25, 783.99, 987.77, 1318.5]):
        m.place(m.pluck(f), 28.2 + 0.2 * j, 0.45)
    m.master("/home/claude/nv/out/v3_music.wav")


if __name__ == "__main__":
    if sys.argv[1] == "music":
        music()
    else:
        E.main(SPEC)
