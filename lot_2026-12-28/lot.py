"""Lot du 28 decembre 2026 au 3 janvier 2027 (regles habituelles, heures encore variees) :
texte de voix + carte d'animation pour chaque phrase.
Couleurs de carte : a, b = couleurs d'accent de la video ; w blanc ; g gris ; r rouge ; k vert."""
from lotkit import *

VIDEOS = []
AVIS = "Conseils généraux, pas un avis financier."
SRC_JUG = "Savitsky, Epley et Gilovich, 2001, J. Pers. Soc. Psychology"
SRC_FRESH = "Dai, Milkman et Riis, 2014, Management Science"
SRC_BUND = "Milkman, Minson et Volpp, 2014, Management Science"
SRC_THA = "Richard Thaler, 1981, Economics Letters"

# ------------------------------------------------------------------ 1. Ils te jugent moins
VIDEOS.append(dict(
    id=1, title="Ils te jugent moins", when="2026-12-28T18:00:00", ca=BL, cb=MG, turn=5, seed=161,
    caption="Tu as raté ? On te juge bien moins que tu crois 👀 Envoie ça à quelqu'un qui se prend la tête. #confianceensoi #mindset #psychologie #motivation #oser",
    sujet="confiance", hook="question",
    phrases=[
        ("Tu as raté. Tu crois qu'on te juge ?",
         L(("TU AS RATÉ", 170, "w"), ("ON TE JUGE ?", 190, "a"), instant=True, slam=True)),
        ("On te juge bien moins.",
         L(("ON TE JUGE", 130, "w"), ("BIEN MOINS", 160, "a"), slam=True, gl=True)),
        ("Des chercheurs ont testé des bourdes en public.",
         L(("DES BOURDES", 150, "w"), ("EN PUBLIC", 200, "a"), foot=SRC_JUG)),
        ("Les gens devaient prédire le jugement des autres.",
         L(("PRÉDIRE", 220, "b"), ("LE JUGEMENT", 140, "w"), ("DES AUTRES", 140, "w"), foot=SRC_JUG)),
        ("Ils se croyaient jugés bien plus durement.",
         L(("ILS SE CROYAIENT", 100, "w"), ("JUGÉS PLUS", 170, "r"), ("DUREMENT", 190, "r"), slam=True)),
        ("Les autres jugeaient beaucoup moins.",
         L(("LES AUTRES", 150, "w"), ("BEAUCOUP", 190, "b"), ("MOINS", 330, "a"), slam=True, foot=SRC_JUG)),
        ("Quatre études, le même résultat.",
         N(4, fmt="{v} ÉTUDES", top="MÊME RÉSULTAT", ck="b", size=240, foot=SRC_JUG)),
        ("Toi, tu fixes ton erreur.",
         L(("TOI :", 200, "w"), ("TON ERREUR", 170, "r"), ("EN BOUCLE", 140, "w"), gl=True)),
        ("Eux, non.", L(("EUX ?", 330, "a"), ("NON.", 400, "b"), slam=True)),
        ("Arrête de te punir pour rien.",
         L(("ARRÊTE DE", 170, "w"), ("TE PUNIR", 220, "r"), ("POUR RIEN", 150, "w"), slam=True)),
        ("Tu as raté ? On te juge bien moins.",
         L(("RATÉ ?", 260, "a"), ("ON TE JUGE", 150, "w"), ("BIEN MOINS", 150, "b"), slam=True)),
    ]))

# ------------------------------------------------------------------ 2. 15 minutes par jour
VIDEOS.append(dict(
    id=2, title="15 minutes par jour", when="2026-12-29T07:30:00", ca=GR, cb=CY, turn=5, seed=162,
    caption="15 minutes par jour = 91 heures par an ⏱️ Tu les mets où ? Écris-le en commentaire. #habitudes #temps #discipline #motivation #productivité",
    sujet="temps", hook="question-chiffre",
    phrases=[
        ("Quinze minutes par jour, ça ne change rien ?",
         L(("15 MINUTES", 190, "a"), ("PAR JOUR", 190, "w"), ("RIEN À FAIRE ?", 110, "r"), instant=True, slam=True)),
        ("Fais le calcul.", L(("FAIS", 260, "w"), ("LE CALCUL", 220, "b"), slam=True)),
        ("Quinze minutes, trois cent soixante-cinq jours.",
         L(("15 MIN", 250, "a"), ("× 365 JOURS", 150, "w"), foot="Calcul : 15 min × 365 jours")),
        ("Ça fait quatre-vingt-onze heures.",
         N(91, fmt="{v} H", top="ÇA FAIT", ck="a", size=380, slam=True, foot="15 min × 365 = 5 475 min = 91 h")),
        ("Quatre-vingt-onze heures en un an.",
         L(("91 HEURES", 190, "a"), ("EN UN AN", 200, "w"), gl=True)),
        ("Plus de deux semaines de travail à temps plein.",
         N(2.6, fmt="{v}", dec=1, top="SEMAINES DE TRAVAIL", bottom="À TEMPS PLEIN", ck="b", size=380, slam=True,
           foot="91 h ÷ 35 h = 2,6 semaines")),
        ("Pour quinze minutes par jour.",
         L(("POUR SEULEMENT", 100, "w"), ("15 MINUTES", 190, "a"), ("PAR JOUR", 150, "w"), slam=True)),
        ("Quinze minutes de sport. Ou d'anglais. Ou d'écriture.",
         dict(kind="chips", items=[("SPORT", "a"), ("ANGLAIS", "b"), ("ÉCRITURE", "a")], w=720, h=125, size=58,
              top="15 MINUTES DE…")),
        ("Tu les perds déjà sur ton écran.",
         L(("TU LES PERDS", 150, "w"), ("DÉJÀ", 230, "r"), ("SUR TON ÉCRAN", 120, "w"), gl=True)),
        ("Tu les as. Prends-les.", L(("TU LES AS", 190, "w"), ("PRENDS-LES", 190, "a"), slam=True)),
        ("Quinze minutes par jour, ça change tout.",
         L(("15 MINUTES", 190, "a"), ("ÇA CHANGE", 150, "w"), ("TOUT", 330, "b"), slam=True)),
    ]))

# ------------------------------------------------------------------ 3. Le prix en heures
VIDEOS.append(dict(
    id=3, title="Le prix en heures", when="2026-12-30T19:00:00", ca=AM, cb=CY, turn=6, seed=163,
    caption="Ton prochain achat, ça fait combien d'heures de travail ? ⏳ Écris ton prix en commentaire. #argent #budget #salaire #astuces #économies — Conseils généraux, pas un avis financier.",
    sujet="argent", hook="combien",
    phrases=[
        ("Ce que tu achètes, ça coûte combien d'heures ?",
         L(("TON ACHAT COÛTE", 100, "w"), ("COMBIEN", 200, "a"), ("D'HEURES ?", 200, "b"), instant=True, slam=True)),
        ("Prends onze euros net de l'heure.",
         N(11, fmt="{v} €", top="NET DE L'HEURE", ck="a", size=380, foot="Exemple chiffré")),
        ("Des baskets à cent dix euros.",
         N(110, fmt="{v} €", top="DES BASKETS", ck="g", size=360)),
        ("Dix heures de travail.",
         N(10, fmt="{v} H", top="DE TRAVAIL", ck="r", size=400, slam=True, foot="110 € ÷ 11 € = 10 h")),
        ("Un téléphone à six cent soixante euros.",
         N(660, fmt="{v} €", top="UN TÉLÉPHONE", ck="g", size=340)),
        ("Soixante heures de ta vie.",
         N(60, fmt="{v} H", top="DE TA VIE", ck="r", size=400, slam=True, foot="660 € ÷ 11 € = 60 h")),
        ("Presque deux semaines de travail.",
         L(("PRESQUE", 170, "w"), ("2 SEMAINES", 190, "b"), ("DE TRAVAIL", 150, "w"), slam=True,
           foot="60 h ÷ 35 h = 1,7 semaine")),
        ("Avant d'acheter, convertis.",
         L(("AVANT", 200, "w"), ("D'ACHETER", 180, "a"), ("CONVERTIS", 190, "b"), gl=True)),
        ("Le prix, c'est du temps.", L(("LE PRIX ?", 190, "w"), ("DU TEMPS.", 230, "a"), slam=True)),
        ("Ça vaut dix heures de ta vie ?",
         L(("ÇA VAUT", 190, "w"), ("10 HEURES", 190, "r"), ("DE TA VIE ?", 150, "w"), slam=True)),
        ("Ça coûte combien d'heures ?",
         L(("COMBIEN", 220, "a"), ("D'HEURES ?", 190, "w"), foot=AVIS, slam=True)),
    ]))

# ------------------------------------------------------------------ 4. Le 1er janvier
VIDEOS.append(dict(
    id=4, title="Le 1er janvier", when="2026-12-31T11:00:00", ca=VI, cb=AM, turn=7, seed=164,
    caption="Tu attends le 1er janvier pour changer ? Pas besoin 📅 Écris ta date de départ en commentaire. #nouvelan #motivation #discipline #objectifs #mindset",
    sujet="motivation", hook="reproche",
    phrases=[
        ("Tu attends le premier janvier pour changer ?",
         L(("TU ATTENDS", 150, "w"), ("LE 1ER JANVIER", 130, "a"), ("POUR CHANGER ?", 120, "b"), instant=True, slam=True)),
        ("Ta motivation y grimpe vraiment.",
         L(("TA MOTIVATION", 130, "w"), ("GRIMPE", 280, "a"), ("VRAIMENT", 150, "b"), slam=True)),
        ("Des chercheurs ont mené trois études de terrain.",
         N(3, fmt="{v} ÉTUDES", top="DES CHERCHEURS ONT MENÉ", bottom="DE TERRAIN", ck="b", size=240, foot=SRC_FRESH)),
        ("Recherches, salle de sport, objectifs.",
         dict(kind="chips", items=[("RECHERCHES GOOGLE", "a"), ("SALLE DE SPORT", "b"), ("OBJECTIFS", "a")],
              w=820, h=125, size=52, top="CE QU'ILS ONT MESURÉ", foot=SRC_FRESH)),
        ("Tout monte après une date repère.",
         L(("TOUT MONTE", 170, "a"), ("APRÈS UNE", 140, "w"), ("DATE REPÈRE", 160, "b"), slam=True, foot=SRC_FRESH)),
        ("Nouvelle année, nouvelle semaine, nouveau mois.",
         dict(kind="chips", items=[("NOUVELLE ANNÉE", "a"), ("NOUVELLE SEMAINE", "b"), ("NOUVEAU MOIS", "a")],
              w=820, h=125, size=52, top="LES DATES REPÈRES")),
        ("Même un anniversaire.", L(("MÊME UN", 170, "w"), ("ANNIVERSAIRE", 130, "a"), gl=True)),
        ("Ce n'est pas janvier qui te change.",
         L(("PAS JANVIER", 170, "r"), ("QUI TE CHANGE", 130, "w"), slam=True)),
        ("C'est la date qui te remet à zéro.",
         L(("LA DATE", 220, "a"), ("TE REMET", 160, "w"), ("À ZÉRO", 240, "b"), slam=True)),
        ("Alors choisis ta date.", L(("CHOISIS", 220, "w"), ("TA DATE", 240, "a"), slam=True)),
        ("Lundi. Ou aujourd'hui.", L(("LUNDI", 260, "a"), ("OU", 140, "w"), ("AUJOURD'HUI", 150, "b"))),
        ("Tu n'as pas besoin du premier janvier.",
         L(("PAS BESOIN", 180, "w"), ("DU 1ER", 200, "a"), ("JANVIER", 230, "b"), slam=True)),
    ]))

# ------------------------------------------------------------------ 5. Ton plaisir a l'effort
VIDEOS.append(dict(
    id=5, title="Ton plaisir à l'effort", when="2027-01-01T20:30:00", ca=GR, cb=AM, turn=5, seed=165,
    caption="Ton plaisir, seulement à l'effort 🎧 Envoie ça à ton partenaire de sport. #motivation #sport #habitudes #discipline #objectifs",
    sujet="habitudes", hook="question",
    phrases=[
        ("Tu n'arrives pas à t'entraîner ?",
         L(("TU N'ARRIVES", 150, "w"), ("PAS À TE", 150, "w"), ("MOTIVER ?", 230, "a"), instant=True, slam=True)),
        ("Garde ton plaisir pour l'effort.",
         L(("GARDE TON", 170, "w"), ("PLAISIR", 240, "a"), ("POUR L'EFFORT", 130, "b"), slam=True)),
        ("Des chercheurs ont prêté des livres audio captivants.",
         L(("DES LIVRES", 170, "w"), ("AUDIO", 280, "a"), ("CAPTIVANTS", 160, "b"), foot=SRC_BUND)),
        ("Écoute autorisée seulement à la salle de sport.",
         L(("ÉCOUTE", 220, "w"), ("SEULEMENT", 180, "b"), ("À LA SALLE", 160, "a"), foot=SRC_BUND)),
        ("Au début, cinquante et un pour cent de visites en plus.",
         N(51, fmt="+ {v} %", top="DE VISITES À LA SALLE", bottom="AU DÉBUT, VS GROUPE TÉMOIN", ck="a", size=330,
           slam=True, foot=SRC_BUND)),
        ("Le plaisir devenait la récompense.",
         L(("LE PLAISIR", 170, "w"), ("= LA", 160, "w"), ("RÉCOMPENSE", 190, "b"))),
        ("Ton podcast préféré ? Seulement en marchant.",
         dict(kind="chips", items=[("TON PODCAST", "a"), ("SEULEMENT EN MARCHANT", "b")], w=860, h=150, size=54,
              top="EXEMPLE 1")),
        ("Ta série préférée ? Seulement sur le vélo.",
         dict(kind="chips", items=[("TA SÉRIE", "a"), ("SEULEMENT SUR LE VÉLO", "b")], w=860, h=150, size=54,
              top="EXEMPLE 2")),
        ("Plus d'effort, plus de plaisir.",
         L(("PLUS D'EFFORT", 130, "w"), ("PLUS DE", 160, "w"), ("PLAISIR", 280, "a"), slam=True)),
        ("L'effet s'use : change de contenu.",
         L(("L'EFFET S'USE", 150, "r"), ("CHANGE DE", 160, "w"), ("CONTENU", 220, "b"), gl=True, foot=SRC_BUND)),
        ("Ton plaisir, seulement à l'effort.",
         L(("TON PLAISIR", 170, "w"), ("SEULEMENT", 180, "b"), ("À L'EFFORT", 190, "a"), slam=True)),
    ]))

# ------------------------------------------------------------------ 6. Le prix par usage
VIDEOS.append(dict(
    id=6, title="Le prix par usage", when="2027-01-02T17:00:00", ca=RD, cb=GD, turn=4, seed=166,
    caption="Le moins cher n'est pas le moins cher 🧮 Envoie ça à quelqu'un qui adore les soldes. #soldes #argent #budget #astuces #économies — Conseils généraux, pas un avis financier.",
    sujet="argent", hook="question-chiffre",
    phrases=[
        ("Ce manteau à deux cents euros est trop cher ?",
         L(("UN MANTEAU", 150, "w"), ("200 €", 300, "a"), ("TROP CHER ?", 150, "b"), instant=True, slam=True)),
        ("Fais le calcul.", L(("FAIS", 260, "w"), ("LE CALCUL", 220, "b"), slam=True)),
        ("Tu le portes cent fois.",
         N(100, fmt="{v} FOIS", top="TU LE PORTES", ck="b", size=290, foot="Exemple chiffré")),
        ("Deux cents euros divisés par cent : deux euros.",
         N(2, fmt="{v} €", top="PAR USAGE", ck="a", size=420, slam=True, foot="200 € ÷ 100 = 2 €")),
        ("Le pull à trente euros, porté trois fois.",
         L(("UN PULL", 170, "w"), ("30 €", 300, "g"), ("PORTÉ 3 FOIS", 140, "w"))),
        ("Dix euros l'usage.",
         N(10, fmt="{v} €", top="PAR USAGE", ck="r", size=420, slam=True, foot="30 € ÷ 3 = 10 €")),
        ("Le moins cher n'est pas le moins cher.",
         L(("LE MOINS CHER", 130, "w"), ("N'EST PAS", 150, "r"), ("LE MOINS CHER", 130, "a"), slam=True, gl=True)),
        ("Divise le prix par le nombre d'usages.",
         L(("PRIX", 260, "a"), ("÷ USAGES", 200, "b"), slam=True)),
        ("Avant les soldes, calcule ça.",
         L(("AVANT LES SOLDES", 100, "w"), ("CALCULE", 220, "a"), ("ÇA", 220, "b"), slam=True)),
        ("Tu ne le portes pas ? Laisse-le.",
         L(("TU NE LE PORTES", 100, "w"), ("PAS ?", 220, "r"), ("LAISSE-LE", 190, "w"), slam=True)),
        ("Le vrai prix, c'est le prix par usage.",
         L(("LE VRAI PRIX", 150, "w"), ("C'EST LE PRIX", 130, "w"), ("PAR USAGE", 200, "a"), foot=AVIS, slam=True)),
    ]))

# ------------------------------------------------------------------ 7. Maintenant ou plus tard
VIDEOS.append(dict(
    id=7, title="Maintenant ou plus tard", when="2027-01-03T12:00:00", ca=CY, cb=MG, turn=5, seed=167,
    caption="15 $ maintenant ou 20 $ dans un mois ? 🤔 Écris ton choix en commentaire. #psychologie #argent #budget #astuces #mindset — Conseils généraux, pas un avis financier.",
    sujet="argent", hook="dilemme",
    phrases=[
        ("Quinze dollars maintenant. Combien pour attendre un mois ?",
         L(("15 $ MAINTENANT", 115, "a"), ("OU COMBIEN", 150, "w"), ("DANS UN MOIS ?", 130, "b"), instant=True, slam=True)),
        ("Réponse typique : vingt dollars.",
         N(20, fmt="{v} $", top="RÉPONSE TYPIQUE", ck="a", size=400, slam=True, foot=SRC_THA)),
        ("Un tiers de plus, pour un seul mois.",
         L(("UN TIERS", 190, "b"), ("DE PLUS", 190, "w"), ("POUR 1 MOIS", 150, "a"), foot="20 $ ÷ 15 $ = 1,33 · " + SRC_THA)),
        ("Et pour attendre dix ans ?",
         N(10, fmt="{v} ANS", top="ET POUR ATTENDRE", ck="b", size=300)),
        ("Cent dollars. Plus de six fois la somme.",
         N(100, fmt="{v} $", top="RÉPONSE TYPIQUE", bottom="PLUS DE 6 FOIS 15 $", ck="r", size=360, slam=True,
           foot=SRC_THA)),
        ("Richard Thaler, mille neuf cent quatre-vingt-un.",
         L(("RICHARD", 170, "w"), ("THALER", 240, "a"), ("1981", 220, "b"), foot=SRC_THA)),
        ("Ton cerveau surpaie le maintenant.",
         L(("TON CERVEAU", 150, "w"), ("SURPAIE", 230, "r"), ("LE MAINTENANT", 130, "a"), slam=True)),
        ("Il veut tout. Tout de suite.", L(("IL VEUT TOUT", 150, "w"), ("TOUT DE SUITE", 140, "b"), gl=True)),
        ("Avant d'acheter, pose-toi une question.",
         L(("AVANT", 200, "w"), ("D'ACHETER", 180, "a"), ("UNE QUESTION", 120, "b"))),
        ("Et dans un mois, j'en pense quoi ?",
         L(("ET DANS", 170, "w"), ("UN MOIS ?", 260, "a"), ("J'EN PENSE QUOI ?", 100, "w"), slam=True)),
        ("Quinze maintenant ou vingt dans un mois ? Dis-le.",
         L(("15 $ MAINTENANT", 110, "a"), ("OU 20 $ DANS UN MOIS", 80, "w"), ("TON CHOIX ?", 190, "b"), foot=AVIS, slam=True)),
    ]))
