"""Video du 2 decembre 22 h : 35 heures, combien d'heures la vie donne-t-elle au travail ?
Exemple type : 35 h + 5 h pauses + 5 h trajets + 5 h preparation/contraintes = 50 h par semaine.
168 h - 7 x 8 h de sommeil = 112 h eveillees ; 50 / 112 = 45 %. 46 semaines x 50 h = 2 300 h = 96 jours de 24 h.
40 ans x 2 300 h = 92 000 h = 10,5 ans (8 760 h par an). Accroche : question + reponse choc ; fin : question qui divise (boucle)."""
from lotkit import *

VIDEOS = [dict(
    id=1, title="35 heures : le vrai calcul", when="2026-12-02T22:00:00", ca=CY, cb=MG, turn=5, seed=352,
    caption="Tu travailles 35 heures par semaine… mais combien d'heures de ta vie donnes-tu à ton travail ? 🕒 #travail #35heures #salarié #boulot #calcul — Exemple chiffré, pas une statistique officielle.",
    sujet="travail", hook="question",
    phrases=[
        ("Trente-cinq heures ? Pas vraiment.",
         L(("35 HEURES ?", 230, "a"), ("PAS VRAIMENT", 130, "r"), instant=True, slam=True)),
        ("Ton contrat dit trente-cinq heures.",
         dict(kind="blocks", segs=[(35, "a")], top="TON CONTRAT", bottom="35 H", bck="a")),
        ("Une heure de pause par jour. Plus cinq heures.",
         dict(kind="blocks", segs=[(35, "a"), (5, "b")], top="PAUSE : 1 H / JOUR", bottom="+ 5 H", bck="b", tck="b")),
        ("Une heure de trajet. Plus cinq heures.",
         dict(kind="blocks", segs=[(35, "a"), (5, "b"), (5, "r")], top="TRAJET : 1 H / JOUR", bottom="+ 5 H",
              bck="r", tck="r")),
        ("Une heure de préparation et de contraintes. Plus cinq heures.",
         dict(kind="blocks", segs=[(35, "a"), (5, "b"), (5, "r"), (5, "w")], top="PRÉPARATION + CONTRAINTES",
              bottom="+ 5 H", bck="w", tck="w")),
        ("Total : cinquante heures par semaine.",
         N(50, fmt="{v} H", top="TOTAL", bottom="PAR SEMAINE", ck="r", slam=True,
           foot="35 + 5 + 5 + 5 = 50 h. Exemple type, pas une statistique officielle")),
        ("Sur tes heures éveillées : presque la moitié.",
         dict(kind="ring", f0=0.0, f1=0.45, v0=0, v1=45, fmt="{v} %", sub="DE TON TEMPS ÉVEILLÉ",
              top="SUR TES HEURES ÉVEILLÉES", foot="50 h sur 112 h éveillées (sommeil : 8 h par nuit)")),
        ("Sur une année, quatre-vingt-seize jours entiers.",
         N(96, fmt="{v} JOURS", top="SUR UNE ANNÉE", bottom="JOUR ET NUIT", ck="a", slam=True,
           foot="46 semaines × 50 h = 2 300 h = 96 jours de 24 h")),
        ("Sur quarante ans, plus de dix ans de ta vie.",
         N(10.5, dec=1, fmt="{v} ANS", top="SUR 40 ANS DE CARRIÈRE", bottom="DE TA VIE", ck="r", slam=True,
           foot="92 000 h ÷ 8 760 h par an ≈ 10,5 ans")),
        ("Pauses, trajets, préparation : ça devrait compter dans ton temps de travail ? Oui ou non ?",
         L(("ÇA DEVRAIT COMPTER", 90, "w"), ("DANS TON TEMPS", 90, "w"), ("DE TRAVAIL ?", 120, "a"),
           ("OUI OU NON ?", 170, "b"), gl=True, foot="Exemple type, pas une statistique officielle")),
    ])]
