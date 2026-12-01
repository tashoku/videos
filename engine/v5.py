import sys, math
import numpy as np
sys.path.insert(0, "/home/claude/nv")
import engine as E
from engine import *

NAME = "v5"
TITLE = "Un centime doublé"
GOLD = (255, 176, 36)
GREEN = (70, 255, 100)

SC = {"hook": (0.0, 5.4), "dbl": (5.4, 13.4), "rev": (13.4, 20.4), "les": (20.4, 26.4), "cta": (26.4, 30.5)}
SLAMS = [0.35, 2.05, 5.4, 12.3, 13.4, 20.4, 26.4]
GLITCH = [(0.0, 0.5), (5.4, 5.52), (12.3, 12.45), (13.4, 13.52), (20.4, 20.52), (26.4, 26.52)]

VO = [
    ("Un million d'euros maintenant ?", 0.15, 1.95),
    ("Ou un centime doublé chaque jour, pendant trente jours ?", 2.05, 5.30),
    ("Jour un : un centime.", 5.50, 7.00),
    ("Jour dix : cinq euros.", 7.10, 8.90),
    ("Jour vingt : plus de cinq mille euros.", 9.00, 11.90),
    ("Jour trente ?", 12.10, 13.20),
    ("Plus de cinq millions d'euros.", 13.40, 16.00),
    ("Au début, ça paraît ridicule. Puis ça explose.", 16.40, 20.20),
    ("Ce qui compte, c'est le temps.", 21.00, 23.20),
    ("Ne t'arrête pas avant l'explosion.", 23.40, 26.20),
    ("Commence aujourd'hui.", 26.60, 28.40),
    ("Un centime à la fois.", 28.50, 29.90),
]
CAPTION = ("1 million d'euros ou 1 centime doublé chaque jour pendant 30 jours ? 🤯 "
           "#mindset #argent #intérêtscomposés #motivation #discipline")

TD = [5.4, 5.6, 7.3, 9.3, 12.2]
DD = [1, 1, 10, 20, 30]
FINAL = 0.01 * 2 ** 29
CL, CT, CR, CB = 130, 780, 950, 1320


def dayf(t):
    return float(np.interp(t, TD, DD))


def money(v):
    return f"{fr(v, 2)} €" if v < 100000 else f"{fr(v, 0)} €"


def coins_edge(d, t):
    for i in range(6):
        x = 52 if i % 2 == 0 else 1028
        y = (260 + 310 * i + 55 * t) % (H + 200) - 100
        k = abs(math.cos(t * 4 + i))
        rx = max(5, 40 * k)
        d.ellipse([x - rx, y - 40, x + rx, y + 40], outline=sc(GOLD, 0.45), width=6)


def curve(d, df, a=1.0, T=None, B=None):
    T = CT if T is None else T
    B = CB if B is None else B
    axes(d, CL, T, CR, B)
    txt(d, "TON ARGENT", CL, T - 34, 34, GREY, path=POP, anchor="lm", maxw=500)
    txt(d, "JOUR 1", CL, B + 38, 34, GREY, path=POP, anchor="lm")
    txt(d, "JOUR 30", CR, B + 38, 34, GREY, path=POP, anchor="rm")
    pts = []
    k = 1.0
    while k <= df + 1e-6:
        v = 0.01 * 2 ** (k - 1)
        pts.append((CL + (CR - CL) * (k - 1) / 29, B - (B - T) * v / FINAL))
        k += 0.1
    if len(pts) > 1:
        d.line(pts, fill=sc(GREEN, a), width=14, joint="curve")
    if pts:
        ex, ey = pts[-1]
        d.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], fill=sc(WHITE, a))


def s_hook(d, t):
    coins_edge(d, t)
    k = 1 + 0.18 * (1 - eo3(t / 0.22))
    txt(d, "1 000 000 €", 540, 600, 190, GOLD, scale=k, maxw=880)
    s, a = pop(t, 1.0, 0.3)
    txt(d, "OU", 540, 860, 70, WHITE, a=a, scale=s, path=POP)
    s, a = pop(t, 2.05, 0.28)
    txt(d, "1 CENTIME", 540, 1030, 200, GREEN, a=a, scale=s * (1 + 0.012 * math.sin(t * 9)), maxw=880)
    s, a = pop(t, 2.6, 0.3)
    txt(d, "DOUBLÉ CHAQUE JOUR", 540, 1200, 90, WHITE, a=a, scale=s, maxw=900)
    s, a = pop(t, 3.8, 0.3)
    txt(d, "PENDANT 30 JOURS ?", 540, 1330, 90, WHITE, a=a, scale=s, maxw=900)


def s_dbl(d, t):
    u = t - SC["dbl"][0]
    df = dayf(t)
    day = int(df + 1e-6)
    mystery = t >= 12.3
    s, a = pop(u, 0.0, 0.3)
    txt(d, f"JOUR {30 if mystery else day}", 540, 400, 150, WHITE, a=a, scale=s)
    if mystery:
        pulse = 1 + 0.04 * math.sin(t * 14)
        txt(d, "???", 540, 620, 200, GOLD, scale=pulse)
    else:
        txt(d, money(0.01 * 2 ** (day - 1)), 540, 620, 170, GREEN, maxw=860)
    curve(d, df)
    if 6.4 <= u:
        pass


def s_rev(d, t):
    u = t - SC["rev"][0]
    s, a = pop(u, 0.0, 0.3)
    v = FINAL * eo3(u / 1.2)
    txt(d, f"{fr(v)} €", 540, 450, 190, GREEN, a=a, scale=s, maxw=900)
    s, a = pop(u, 1.4, 0.3)
    txt(d, "1 centime doublé 29 fois.", 540, 610, 50, WHITE, a=a, scale=s, path=POP, maxw=880)
    RT, RB = 720, 1200
    curve(d, 30.0, T=RT, B=RB)
    if u >= 3.0:
        p = eo3((u - 3.0) / 0.5)
        x0 = CL
        x1 = CL + (CR - CL) * 19 / 29
        d.line([(x0, RB + 90), (x0 + (x1 - x0) * p, RB + 90)], fill=sc(GREY), width=6)
        s, a = pop(u, 3.2, 0.3)
        txt(d, "JOURS 1 À 20 : RIDICULE", CL, RB + 136, 36, GREY, a=a, path=POP, anchor="lm", maxw=620)
    if u >= 5.0:
        p = eo3((u - 5.0) / 0.5)
        x0 = CL + (CR - CL) * 20 / 29
        x1 = CR
        d.line([(x0, RB + 90), (x0 + (x1 - x0) * p, RB + 90)], fill=sc(GREEN), width=8)
        s, a = pop(u, 5.2, 0.3)
        txt(d, "JOURS 21 À 30 : ÇA EXPLOSE", CR, RB + 190, 36, GREEN, a=a, path=POP, anchor="rm", maxw=700)


def s_les(d, t):
    u = t - SC["les"][0]
    s, a = pop(u, 0.0, 0.3)
    txt(d, "CE QUI COMPTE,", 540, 400, 100, WHITE, a=a, scale=s)
    s, a = pop(u, 0.5, 0.3)
    txt(d, "C'EST LE TEMPS.", 540, 560, 140, GOLD, a=a, scale=s, maxw=900)
    p = eio((u - 0.6) / 4.8)
    ring(d, 540, 960, 190, 36, p, lerp(GOLD, GREEN, p), track=dim(GOLD, 0.2))
    txt(d, f"JOUR {1 + int(29 * p + 0.001)}", 540, 960, 100, WHITE, maxw=300)
    s, a = pop(u, 3.0, 0.3)
    txt(d, "NE T'ARRÊTE PAS", 540, 1290, 95, WHITE, a=a, scale=s, maxw=900)
    s, a = pop(u, 3.4, 0.3)
    txt(d, "AVANT L'EXPLOSION.", 540, 1430, 120, GREEN, a=a, scale=s, maxw=900)


def s_cta(d, t):
    u = t - SC["cta"][0]
    s, a = pop(u, 0.2, 0.3)
    txt(d, "COMMENCE", 540, 720, 130, WHITE, a=a, scale=s)
    s, a = pop(u, 0.7, 0.3)
    txt(d, "AUJOURD'HUI.", 540, 960, 190, GREEN, a=a, scale=s, maxw=900)
    s, a = pop(u, 2.1, 0.3)
    txt(d, "Un centime à la fois.", 540, 1190, 56, WHITE, a=a, scale=s, path=POP, maxw=880)
    s, a = pop(u, 2.4, 0.3)
    txt(d, "Illustration mathématique, pas un placement.", 540, 1380, 32, GREY, a=a, scale=s, path=POP, maxw=900)


SPEC = {
    "scenes": [(SC["hook"][0], SC["hook"][1], s_hook), (SC["dbl"][0], SC["dbl"][1], s_dbl),
               (SC["rev"][0], SC["rev"][1], s_rev), (SC["les"][0], SC["les"][1], s_les),
               (SC["cta"][0], SC["cta"][1], s_cta)],
    "slams": SLAMS, "glitch": GLITCH, "ca": GOLD, "cb": GREEN,
    "mix": lambda t: eio((t - 5.4) / 0.6), "pa": GOLD, "pb": GREEN,
}


def music():
    import music as M
    m = M.Mus(seed=25)
    roots = [55.0, 49.0, 43.65, 41.2]
    chords = [[220, 261.63, 329.63, 440], [196, 246.94, 293.66, 392],
              [174.61, 220, 261.63, 349.23], [164.81, 207.65, 246.94, 329.63]]
    m.place(m.boom(), 0.0, 0.9)
    m.place(m.boom(1.2), 0.35, 0.6)
    m.groove(roots, chords)
    m.impacts([5.4, 13.4, 20.4, 26.4])
    m.place(m.boom(1.0), 2.05, 0.7)
    m.place(m.ching(), 2.05, 0.7)
    last = 1
    tcur = 5.6
    while tcur < 12.2:
        dd = int(dayf(tcur) + 1e-6)
        if dd != last:
            last = dd
            m.place(m.blip(300 * 1.05 ** dd, 0.11), tcur, 0.3 + 0.012 * dd)
        tcur += 0.01
    m.place(m.riser(1.2), 11.1, 0.7)
    m.place(m.boom(1.6), 12.3, 0.9)
    m.place(m.ching(), 13.4, 1.0)
    m.place(m.ching(), 13.55, 0.7, pan=0.4)
    for j, f in enumerate([523.25, 659.25, 783.99, 1046.5, 1318.5]):
        m.place(m.pluck(f), 13.9 + 0.12 * j, 0.45)
    m.place(m.sweep_down(0.8, 500, 90), 16.4, 0.4)
    m.place(m.riser(0.9), 17.5, 0.5)
    m.place(m.boom(1.4), 18.4, 0.7)
    tk = 21.0
    while tk < 25.4:
        m.place(m.tick(), tk, 0.45)
        tk += 0.25
    m.place(m.pad([220, 261.63, 329.63, 110], 3.6), 26.4, 0.8)
    m.place(m.ching(), 26.9, 0.9)
    for j, f in enumerate([659.25, 783.99, 880, 1046.5]):
        m.place(m.pluck(f), 28.5 + 0.2 * j, 0.45)
    m.master("/home/claude/nv/out/v5_music.wav")


if __name__ == "__main__":
    if sys.argv[1] == "music":
        music()
    else:
        E.main(SPEC)
