"""Video d'essai : le defi des 52 semaines (resultat montre, probleme, curiosite, contradiction, chiffre precis, boucle)."""
from lotkit import *

VIDEOS = [dict(
    id=1, title="Le défi des 52 semaines", when="2026-12-03T18:00:00", ca=GR, cb=CY, turn=5, seed=520,
    caption="1 378 € en un an avec 1 € de plus par semaine 💰 Le défi des 52 semaines #argent #épargne #défi #budget #financepersonnelle #astuces — Illustration mathématique, pas un avis financier.",
    sujet="argent", hook="chiffre-choc",
    phrases=[
        ("Mille trois cent soixante-dix-huit euros.",
         L(("1 378 €", 250, "a"), ("EN UN AN", 130, "w"), instant=True, slam=True)),
        ("Tu n'arrives jamais à économiser ?",
         L(("TU N'ARRIVES JAMAIS", 80, "w"), ("À ÉCONOMISER", 100, "a"), ("?", 300, "b"), gl=True)),
        ("Le problème, ce n'est pas ton salaire.",
         L(("CE N'EST PAS", 100, "w"), ("TON SALAIRE", 150, "r"), gl=True)),
        ("On commence trop gros, puis on lâche.",
         L(("ON COMMENCE", 100, "w"), ("TROP GROS", 200, "r"), ("PUIS ON LÂCHE", 100, "g"))),
        ("Alors fais l'inverse. Commence à un euro.",
         L(("FAIS L'INVERSE", 120, "w"), ("1 €", 400, "a"), slam=True)),
        ("Chaque semaine, ajoute un euro de plus.",
         dict(kind="dots", total=52, cols=8, sp=96, s0=52, s1=52, l0=1, l1=52, top="52 SEMAINES", bottom="+ 1 € CHAQUE SEMAINE")),
        ("Regarde la dernière semaine.",
         L(("REGARDE LA", 100, "w"), ("DERNIÈRE", 160, "a"), ("SEMAINE", 160, "a"), gl=True)),
        ("Cinquante-deux euros. Tu le sentiras à peine.",
         N(52, fmt="{v} €", top="SEMAINE 52", bottom="TU LE SENTIRAS À PEINE", ck="a", slam=True)),
        ("Au total ? Mille trois cent soixante-dix-huit euros.",
         N(1378, fmt="{v} €", top="AU TOTAL", ck="k", slam=True,
           foot="Calcul : 1 + 2 + … + 52 = 1 378. Pas un avis financier")),
        ("Pas de motivation. Un système.",
         L(("PAS DE MOTIVATION", 100, "w"), ("UN SYSTÈME", 170, "a"), slam=True)),
        ("Alors, combien auras-tu dans un an ?",
         L(("COMBIEN AURAS-TU", 100, "w"), ("DANS UN AN", 160, "a"), ("?", 300, "b"))),
    ])]
