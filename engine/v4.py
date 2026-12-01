import sys, math
sys.path.insert(0, "/home/claude/nv")
import engine as E
from engine import *

NAME = "v4"
TITLE = "Tes écrans : 2 mois par an"
RED = (255, 72, 92)
CYAN = (25, 242, 255)

SC = {"hook": (0.0, 3.6), "calc": (3.6, 10.2), "days": (10.2, 16.8), "could": (16.8, 23.4), "cta": (23.4, 30.5)}
SLAMS = [0.35, 3.6, 7.1, 10.2, 12.3, 16.8, 23.4]
GLITCH = [(0.0, 0.5), (3.6, 3.72), (10.2, 10.32), (16.8, 16.92), (23.4, 23.52)]

VO = [
    ("Quatre heures par jour sur ton téléphone ?", 0.15, 2.60),
    ("Regarde ce que ça donne.", 2.75, 4.00),
    ("Quatre heures, fois trois cent soixante-cinq jours.", 4.10, 7.00),
    ("Mille quatre cent soixante heures par an.", 7.10, 10.00),
    ("Soit soixante jours.", 10.30, 12.20),
    ("Deux mois entiers de ta vie. Chaque année.", 12.30, 15.80),
    ("Avec ce temps, tu pourrais apprendre une langue.", 16.90, 19.70),
    ("Lancer un projet. Te remettre en forme.", 19.80, 22.80),
    ("Pas besoin de tout couper.", 23.60, 25.20),
    ("Une heure par jour, ce sont quinze jours gagnés.", 25.30, 28.00),
    ("Ton temps, c'est ta vie.", 28.10, 29.80),
]
CAPTION = ("4 heures par jour sur ton téléphone = 2 mois par an 📱⏳ "
           "#mindset #productivité #temps #discipline #motivation")


def s_hook(d, t):
    k = 1 + 0.18 * (1 - eo3(t / 0.22))
    txt(d, "4 HEURES", 540, 400, 170, WHITE, scale=k)
    s, a = pop(t, 0.35, 0.28)
    txt(d, "PAR JOUR", 540, 570, 130, RED, a=a, scale=s * (1 + 0.012 * math.sin(t * 9)))
    cy = 1030
    phone(d, 540, cy, 330, 600, RED)
    top, bot = cy - 300 + 90, cy + 300 - 90
    off = (t * 220) % 150
    for j in range(-1, 6):
        y = top + 20 + j * 150 + off
        al = clamp(min(y - top, bot - y) / 90)
        if al > 0.02:
            rrect(d, 430, y - 50, 650, y + 50, 16, fill=dim(RED if j % 2 else CYAN, 0.35), outline=RED if j % 2 else CYAN, w=3, a=al)
    for i in range(4):
        ui = 0.5 + 0.35 * i
        s, a = pop(t, ui, 0.25)
        if a <= 0:
            continue
        x = 190 if i % 2 == 0 else 890
        y = 800 + 120 * i - 30 * (t - ui)
        rrect(d, x - 105 * s, y - 34 * s, x + 105 * s, y + 34 * s, 18 * s, fill=dim(CYAN if i % 2 else RED, 0.3), outline=CYAN if i % 2 else RED, w=4, a=a)
        d.ellipse([x - 78, y - 12, x - 54, y + 12], fill=sc(WHITE, a * 0.8))
    s, a = pop(t, 2.75, 0.3)
    txt(d, "Regarde ce que ça donne.", 540, 1430, 54, GREY, a=a, scale=s, path=POP, maxw=880)


def s_calc(d, t):
    u = t - SC["calc"][0]
    s, a = pop(u, 0.5, 0.3)
    txt(d, "4 H", 540, 420, 170, WHITE, a=a, scale=s)
    s, a = pop(u, 1.5, 0.3)
    txt(d, "× 365 JOURS", 540, 610, 120, WHITE, a=a, scale=s)
    w = 700 * eo3((u - 3.0) / 0.4)
    if w > 0:
        d.rectangle([540 - w / 2, 720, 540 + w / 2, 732], fill=sc(RED))
    s, a = pop(u, 3.5, 0.3)
    val = 1460 * eio((u - 3.5) / 1.9)
    txt(d, f"= {fr(val)} H", 540, 910, 220, RED, a=a, scale=s, maxw=900)
    s, a = pop(u, 4.8, 0.3)
    txt(d, "PAR AN", 540, 1090, 90, WHITE, a=a, scale=s)
    s, a = pop(u, 0.3, 0.3)
    ring(d, 540, 1330, 110, 30, 1 / 6, RED, a=a, track=dim(RED, 0.22))
    txt(d, "24 H", 540, 1330, 44, GREY, a=a, path=POP, maxw=140)


def s_days(d, t):
    u = t - SC["days"][0]
    s, a = pop(u, 0.0, 0.3)
    txt(d, "SOIT", 540, 350, 60, GREY, a=a, scale=s, path=POP)
    s, a = pop(u, 0.1, 0.3)
    v = int(60 * eio((u - 0.2) / 1.8) + 0.001)
    txt(d, f"{v} JOURS", 540, 520, 230, RED, a=a, scale=s, maxw=860)
    for k in range(60):
        r, c = divmod(k, 10)
        x = 147 + c * 80
        y = 700 + r * 80
        uk = 0.2 + k * 0.03
        if u >= uk:
            rrect(d, x, y, x + 66, y + 66, 12, fill=dim(RED, 0.45), outline=RED, w=3)
        else:
            rrect(d, x, y, x + 66, y + 66, 12, outline=AXIS, w=2)
    s, a = pop(u, 2.1, 0.3)
    txt(d, "DEUX MOIS ENTIERS", 540, 1290, 100, WHITE, a=a, scale=s)
    s, a = pop(u, 3.6, 0.3)
    txt(d, "CHAQUE ANNÉE.", 540, 1430, 120, RED, a=a, scale=s)


CARDS = [("APPRENDRE UNE LANGUE", 0.3), ("LANCER UN PROJET", 3.0), ("TE REMETTRE EN FORME", 4.2)]


def s_could(d, t):
    u = t - SC["could"][0]
    s, a = pop(u, 0.0, 0.3)
    txt(d, "AVEC CE TEMPS,", 540, 360, 100, WHITE, a=a, scale=s)
    s, a = pop(u, 0.15, 0.3)
    txt(d, "TU POURRAIS :", 540, 500, 110, CYAN, a=a, scale=s)
    for i, (lab, u0) in enumerate(CARDS):
        s, a = pop(u, u0, 0.3)
        if a <= 0:
            continue
        cy = 790 + 240 * i
        rrect(d, 110, cy - 90, 970, cy + 90, 32, fill=dim(CYAN, 0.14), outline=CYAN, w=5, a=a)
        d.ellipse([150, cy - 40, 230, cy + 40], fill=sc(dim(CYAN, 0.5), a), outline=sc(CYAN, a), width=4)
        txt(d, str(i + 1), 190, cy + 2, 56, WHITE, a=a)
        txt(d, lab, 270, cy + 2, 70, WHITE, a=a, anchor="lm", maxw=660)


def s_cta(d, t):
    u = t - SC["cta"][0]
    s, a = pop(u, 0.2, 0.3)
    txt(d, "PAS BESOIN DE TOUT COUPER.", 540, 440, 90, WHITE, a=a, scale=s, maxw=900)
    s, a = pop(u, 1.9, 0.3)
    txt(d, "1 H / JOUR", 540, 780, 230, CYAN, a=a, scale=s, maxw=900)
    s, a = pop(u, 3.0, 0.3)
    txt(d, "= 15 JOURS GAGNÉS", 540, 1000, 100, WHITE, a=a, scale=s, maxw=900)
    s, a = pop(u, 4.7, 0.3)
    txt(d, "TON TEMPS,", 540, 1250, 120, WHITE, a=a, scale=s)
    s, a = pop(u, 5.1, 0.3)
    txt(d, "C'EST TA VIE.", 540, 1410, 170, CYAN, a=a, scale=s, maxw=900)


SPEC = {
    "scenes": [(SC["hook"][0], SC["hook"][1], s_hook), (SC["calc"][0], SC["calc"][1], s_calc),
               (SC["days"][0], SC["days"][1], s_days), (SC["could"][0], SC["could"][1], s_could),
               (SC["cta"][0], SC["cta"][1], s_cta)],
    "slams": SLAMS, "glitch": GLITCH, "ca": RED, "cb": CYAN,
    "mix": lambda t: eio((t - 16.8) / 0.6), "pa": RED, "pb": CYAN,
}


def music():
    import music as M
    m = M.Mus(seed=24)
    roots = [49.0, 38.89 * 2, 58.27, 43.65]
    chords = [[196, 233.08, 293.66, 392], [155.56, 196, 233.08, 311.13],
              [233.08, 293.66, 349.23, 466.16], [174.61, 220, 261.63, 349.23]]
    m.place(m.boom(), 0.0, 0.9)
    m.place(m.boom(1.2), 0.35, 0.6)
    m.groove(roots, chords)
    m.impacts([3.6, 10.2, 16.8, 23.4])
    for i in range(4):
        m.place(m.blip(660 + 110 * i, 0.12), 0.5 + 0.35 * i, 0.35)
    m.place(m.riser(1.0), 6.1, 0.5)
    m.place(m.boom(1.2), 7.1, 0.7)
    m.place(m.ching(), 7.1, 0.5)
    for k in range(0, 60, 3):
        m.place(m.blip(400 + 14 * k, 0.1), 10.4 + 0.03 * k, 0.35)
    m.place(m.sweep_down(0.9, 600, 70), 12.3, 0.7)
    m.place(m.boom(1.4), 12.3, 0.7)
    for ts in (17.1, 19.8, 21.0):
        m.place(m.ching(), ts, 0.8)
    m.place(m.pad([196, 233.08, 293.66, 98], 3.6), 23.4, 0.8)
    m.place(m.ching(), 25.3, 0.9)
    m.place(m.ching(), 28.2, 0.9)
    for j, f in enumerate([523.25, 587.33, 698.46, 880]):
        m.place(m.pluck(f), 28.4 + 0.2 * j, 0.45)
    m.master("/home/claude/nv/out/v4_music.wav")


if __name__ == "__main__":
    if sys.argv[1] == "music":
        music()
    else:
        E.main(SPEC)
