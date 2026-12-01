import sys, math
sys.path.insert(0, "/home/claude/nv")
import engine as E
from engine import *

NAME = "v2"
TITLE = "Le café à 5 euros"
ORANGE = (255, 140, 40)
CREAM = (255, 236, 200)
GREEN = (70, 255, 100)
RED = (255, 72, 92)

SC = {"hook": (0.0, 3.6), "calc": (3.6, 10.4), "ten": (10.4, 17.8), "half": (17.8, 24.0), "cta": (24.0, 30.5)}
SLAMS = [0.35, 3.6, 7.7, 10.4, 15.0, 17.8, 24.0]
GLITCH = [(0.0, 0.5), (3.6, 3.72), (10.4, 10.52), (17.8, 17.92), (24.0, 24.12)]

VO = [
    ("Un café à cinq euros par jour ?", 0.15, 2.30),
    ("Ça paraît rien.", 2.45, 3.50),
    ("Fais le calcul.", 3.70, 4.80),
    ("Cinq euros, trois cent soixante-cinq jours.", 4.90, 7.60),
    ("Mille huit cent vingt-cinq euros par an.", 7.70, 10.30),
    ("Sur dix ans ?", 10.50, 11.60),
    ("Dix-huit mille deux cent cinquante euros.", 11.70, 15.00),
    ("Juste pour des cafés.", 15.20, 17.40),
    ("Pas besoin d'arrêter.", 17.90, 19.40),
    ("Un café sur deux, et tu gardes plus de neuf mille euros.", 19.50, 23.40),
    ("Ce n'est pas le café. C'est l'habitude.", 24.20, 27.20),
    ("Pense à ton futur toi.", 27.40, 29.80),
]
CAPTION = ("Un café à 5 € par jour, ça paraît rien… fais le calcul ☕💸 "
           "#argent #économies #astuces #financepersonnelle #budget")


def s_hook(d, t):
    k = 1 + 0.18 * (1 - eo3(t / 0.22))
    txt(d, "UN CAFÉ À", 540, 360, 110, WHITE, scale=k)
    cup(d, 540, 880 + 6 * math.sin(t * 3), 165, ORANGE, t)
    s, a = pop(t, 0.35, 0.28)
    txt(d, "5 € / JOUR", 540, 1190, 230, ORANGE, a=a, scale=s * (1 + 0.012 * math.sin(t * 9)), maxw=880)
    s, a = pop(t, 2.45, 0.3)
    txt(d, "Ça paraît rien.", 540, 1370, 52, GREY, a=a, scale=s, path=POP, maxw=800)


def s_calc(d, t):
    u = t - SC["calc"][0]
    s, a = pop(u, 0.1, 0.3)
    txt(d, "FAIS LE CALCUL", 540, 360, 110, WHITE, a=a, scale=s)
    s, a = pop(u, 1.3, 0.3)
    txt(d, "5 €", 540, 620, 170, CREAM, a=a, scale=s)
    s, a = pop(u, 2.2, 0.3)
    txt(d, "× 365 JOURS", 540, 790, 120, WHITE, a=a, scale=s)
    w = 700 * eo3((u - 3.9) / 0.4)
    if w > 0:
        d.rectangle([540 - w / 2, 900, 540 + w / 2, 912], fill=sc(ORANGE))
    s, a = pop(u, 4.1, 0.3)
    val = 1825 * eo3((u - 4.1) / 1.0)
    txt(d, f"= {fr(val)} €", 540, 1080, 220, ORANGE, a=a, scale=s, maxw=900)
    s, a = pop(u, 5.1, 0.3)
    txt(d, "PAR AN", 540, 1250, 90, WHITE, a=a, scale=s)


def s_ten(d, t):
    u = t - SC["ten"][0]
    s, a = pop(u, 0.0, 0.3)
    txt(d, "SUR 10 ANS ?", 540, 360, 110, WHITE, a=a, scale=s)
    s, a = pop(u, 1.3, 0.3)
    val = 18250 * eio((u - 1.3) / 3.3)
    txt(d, f"{fr(val)} €", 540, 540, 190, ORANGE, a=a, scale=s, maxw=880)
    B = 1330
    for i in range(10):
        ui = 0.6 + 0.4 * i
        if u < ui:
            continue
        h = 560 * (i + 1) / 10 * eob((u - ui) / 0.35)
        x = 147 + 80 * i
        col = lerp(ORANGE, RED, i / 9)
        rrect(d, x, B - h, x + 66, B, 10, fill=dim(col, 0.34), outline=col, w=5)
        txt(d, str(i + 1), x + 33, B + 38, 30, GREY, path=POP, maxw=60)
    s, a = pop(u, 4.8, 0.3)
    txt(d, "JUSTE POUR DES CAFÉS.", 540, 1480, 56, CREAM, a=a, scale=s, path=POP, maxw=880)


def s_half(d, t):
    u = t - SC["half"][0]
    s, a = pop(u, 0.1, 0.3)
    txt(d, "PAS BESOIN D'ARRÊTER", 540, 360, 100, WHITE, a=a, scale=s, maxw=900)
    B, HM = 1280, 620
    pl = eob((u - 0.6) / 0.5)
    if pl > 0:
        h = HM * pl
        rrect(d, 230, B - h, 430, B, 16, fill=dim(RED, 0.34), outline=RED, w=6)
        txt(d, "18 250 €", 330, B - h - 50, 66, RED, a=clamp(pl), maxw=300)
        txt(d, "1 café / jour", 330, B + 50, 40, GREY, a=clamp(pl), path=POP, maxw=300)
    pr = eob((u - 1.7) / 0.5)
    if pr > 0:
        h = HM / 2 * pr
        rrect(d, 650, B - h, 850, B, 16, fill=dim(GREEN, 0.34), outline=GREEN, w=6)
        val = 9125 * eio((u - 1.9) / 1.4)
        txt(d, f"{fr(val)} €", 750, B - h - 50, 66, GREEN, a=clamp(pr), maxw=300)
        txt(d, "1 café / 2 jours", 750, B + 50, 40, GREY, a=clamp(pr), path=POP, maxw=300)
    s, a = pop(u, 3.8, 0.3)
    chip(d, 540, 1440, 720, 96, "TU GARDES 9 125 €", GREEN, a=a, size=52, s=s)


def s_cta(d, t):
    u = t - SC["cta"][0]
    s, a = pop(u, 0.2, 0.3)
    txt(d, "CE N'EST PAS LE CAFÉ.", 540, 600, 100, WHITE, a=a, scale=s, maxw=900)
    s, a = pop(u, 1.5, 0.3)
    txt(d, "C'EST L'HABITUDE.", 540, 800, 150, ORANGE, a=a, scale=s, maxw=900)
    s, a = pop(u, 3.4, 0.3)
    txt(d, "PENSE À TON FUTUR TOI.", 540, 1060, 84, WHITE, a=a, scale=s, maxw=900)
    s, a = pop(u, 4.0, 0.3)
    txt(d, "Calcul simple, hors intérêts. Pas un avis financier.", 540, 1330, 32, GREY, a=a, scale=s, path=POP, maxw=900)


SPEC = {
    "scenes": [(SC["hook"][0], SC["hook"][1], s_hook), (SC["calc"][0], SC["calc"][1], s_calc),
               (SC["ten"][0], SC["ten"][1], s_ten), (SC["half"][0], SC["half"][1], s_half),
               (SC["cta"][0], SC["cta"][1], s_cta)],
    "slams": SLAMS, "glitch": GLITCH, "ca": ORANGE, "cb": GREEN,
    "mix": lambda t: eio((t - 17.8) / 0.6), "pa": ORANGE, "pb": GREEN,
}


def music():
    import music as M
    m = M.Mus(seed=22)
    roots = [65.41, 55.0, 43.65, 49.0]
    chords = [[261.63, 329.63, 392, 523.25], [220, 261.63, 329.63, 440],
              [174.61, 220, 261.63, 349.23], [196, 246.94, 293.66, 392]]
    m.place(m.boom(), 0.0, 0.9)
    m.place(m.boom(1.2), 0.35, 0.6)
    m.groove(roots, chords)
    m.impacts([3.6, 10.4, 17.8, 24.0])
    m.place(m.ching(), 4.9, 0.6)
    m.place(m.riser(1.0), 6.7, 0.5)
    m.place(m.ching(), 7.7, 1.0)
    m.place(m.boom(1.0), 7.7, 0.6)
    notes = [392, 440, 493.88, 523.25, 587.33, 659.25, 698.46, 783.99, 880, 987.77]
    for i, f in enumerate(notes):
        m.place(m.pluck(f), 11.0 + 0.4 * i, 0.5)
    m.place(m.ching(), 15.0, 1.0)
    m.place(m.boom(1.2), 15.0, 0.6)
    m.place(m.sweep_down(0.8, 500, 80), 18.4, 0.5)
    m.place(m.ching(), 19.5, 0.8)
    m.place(m.ching(), 21.6, 0.9)
    m.place(m.pad([261.63, 329.63, 392, 130.81], 3.6), 24.0, 0.8)
    m.place(m.ching(), 25.5, 0.9)
    for j, f in enumerate([523.25, 659.25, 783.99, 1046.5]):
        m.place(m.pluck(f), 28.2 + 0.2 * j, 0.45)
    m.place(m.ching(), 28.9, 0.7)
    m.master("/home/claude/nv/out/v2_music.wav")


if __name__ == "__main__":
    if sys.argv[1] == "music":
        music()
    else:
        E.main(SPEC)
