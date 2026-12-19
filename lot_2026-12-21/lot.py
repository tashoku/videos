"""Lot du 21 au 27 decembre 2026 (retour aux regles habituelles, heures encore variees) :
texte de voix + carte d'animation pour chaque phrase.
Couleurs de carte : a, b = couleurs d'accent de la video ; w blanc ; g gris ; r rouge ; k vert."""
from lotkit import *

VIDEOS = []
AVIS = "Conseils généraux, pas un avis financier."
SRC_35H = "Service-Public : 35 h par semaine = 151,67 h par mois"
SRC_SAV = "Savitsky et Gilovich, 2003, J. Exp. Soc. Psychology"
SRC_MIT = "Prelec et Simester, MIT, 2001 : enchères sur des billets"
SRC_GOL = "Gollwitzer et Sheeran, 2006 : 94 études"

# ------------------------------------------------------------------ 1. Ton vrai salaire horaire
VIDEOS.append(dict(
    id=1, title="Ton vrai salaire horaire", when="2026-12-21T18:00:00", ca=CY, cb=GD, turn=4, seed=151,
    caption="Ton heure de travail vaut combien en vrai ? ⏱️ Écris ton chiffre en commentaire. #salaire #argent #travail #calcul #budget — Conseils généraux, pas un avis financier.",
    sujet="argent", hook="question-chiffre",
    phrases=[
        ("Ton salaire, ça fait combien de l'heure ?",
         L(("TON SALAIRE", 150, "w"), ("DE L'HEURE", 170, "a"), ("COMBIEN ?", 240, "b"), instant=True, slam=True)),
        ("Mille huit cents euros net, trente-cinq heures.",
         N(1800, fmt="{v} €", top="PAR MOIS, NET", bottom="35 H PAR SEMAINE", ck="a", size=300, foot="Exemple chiffré")),
        ("Cent cinquante-deux heures par mois.",
         N(152, fmt="{v} H", top="PAR MOIS", ck="b", size=330, foot=SRC_35H)),
        ("Presque douze euros de l'heure.",
         N(11.87, fmt="{v} €", dec=2, top="DE L'HEURE", ck="a", size=330, slam=True, foot="1 800 € ÷ 151,67 h")),
        ("Maintenant, ajoute ton trajet.", L(("AJOUTE", 190, "w"), ("TON TRAJET", 180, "r"), slam=True, gl=True)),
        ("Une heure par jour : vingt et une heures de plus.",
         N(21, fmt="+ {v} H", top="1 H DE TRAJET PAR JOUR", bottom="PAR MOIS", ck="r", size=340,
           foot="Exemple : 21 jours travaillés")),
        ("Cent soixante-treize heures en vrai.",
         N(173, v0=152, fmt="{v} H", top="TON VRAI TEMPS", ck="b", size=340, foot="151,67 h + 21 h")),
        ("Ton heure tombe à dix euros quarante.",
         N(10.42, v0=11.87, fmt="{v} €", dec=2, top="TON HEURE TOMBE À", ck="r", size=320, slam=True,
           foot="1 800 € ÷ 172,67 h")),
        ("Presque un euro et demi perdu par heure.",
         L(("PRESQUE 1 €", 170, "a"), ("ET DEMI", 190, "w"), ("PERDU PAR HEURE", 100, "r"), gl=True)),
        ("Ton trajet a un prix.", L(("TON TRAJET", 170, "w"), ("A UN PRIX", 220, "a"), slam=True)),
        ("Calcule ton vrai tarif.", L(("CALCULE", 220, "w"), ("TON VRAI TARIF", 130, "b"))),
        ("Ton heure vaut combien ?",
         L(("TON HEURE", 200, "w"), ("VAUT COMBIEN ?", 140, "a"), foot=AVIS, slam=True)),
    ]))

# ------------------------------------------------------------------ 2. Ta peur ne se voit pas
VIDEOS.append(dict(
    id=2, title="Ta peur ne se voit pas", when="2026-12-22T07:30:00", ca=MG, cb=CY, turn=2, seed=152,
    caption="Ton stress se voit moins que tu crois 👀 Envoie ça à quelqu'un qui hésite. #confianceensoi #mindset #psychologie #oser #motivation",
    sujet="confiance", hook="question",
    phrases=[
        ("Tu stresses, et tu crois que ça se voit ?",
         L(("TU STRESSES", 150, "w"), ("ÇA SE VOIT ?", 190, "a"), instant=True, slam=True)),
        ("Ça se voit beaucoup moins.", L(("BEAUCOUP", 160, "w"), ("MOINS", 400, "b"), slam=True, gl=True)),
        ("Des chercheurs ont fait parler des gens en public.",
         L(("PARLER", 230, "a"), ("EN PUBLIC", 160, "w"), foot=SRC_SAV)),
        ("Ils ont mesuré leur stress.",
         L(("LEUR STRESS", 170, "w"), ("NOTÉ", 300, "a"))),
        ("Le public aussi.",
         L(("LE PUBLIC", 180, "w"), ("AUSSI", 300, "b"), slam=True)),
        ("Les orateurs pensaient en montrer beaucoup plus.",
         L(("ILS PENSAIENT", 120, "w"), ("EN MONTRER", 150, "w"), ("PLUS", 330, "r"), slam=True, foot=SRC_SAV)),
        ("Ton cœur s'emballe.",
         L(("TON CŒUR", 180, "w"), ("S'EMBALLE", 210, "a"), gl=True)),
        ("Les autres voient bien moins.",
         L(("LES AUTRES", 150, "w"), ("VOIENT", 160, "w"), ("MOINS", 330, "b"), slam=True)),
        ("On appelle ça l'illusion de transparence.",
         L(("L'ILLUSION", 160, "a"), ("DE", 120, "w"), ("TRANSPARENCE", 130, "b"), foot=SRC_SAV)),
        ("Alors parle quand même.", L(("PARLE", 330, "a"), ("QUAND MÊME", 150, "w"), slam=True)),
        ("Ose avant d'être prêt.", L(("OSE", 420, "b"), ("AVANT D'ÊTRE PRÊT", 100, "w"))),
        ("Ta peur se voit moins que tu crois.",
         L(("TA PEUR", 210, "a"), ("SE VOIT MOINS", 150, "w"), ("QUE TU CROIS", 130, "b"), slam=True)),
    ]))

# ------------------------------------------------------------------ 3. Le piege du moins 50 %
VIDEOS.append(dict(
    id=3, title="Le piège du moins 50 %", when="2026-12-23T20:00:00", ca=RD, cb=AM, turn=4, seed=153,
    caption="-50 %, tu as économisé combien ? Zéro 🛍️ #argent #soldes #budget #astuces #économies — Conseils généraux, pas un avis financier.",
    sujet="argent", hook="affirmation",
    phrases=[
        ("Moins cinquante pour cent : tu n'économises rien.",
         L(("-50 %", 400, "a"), ("TU N'ÉCONOMISES", 100, "w"), ("RIEN", 200, "r"), instant=True, slam=True)),
        ("Un manteau à cent euros.", N(100, fmt="{v} €", top="UN MANTEAU", ck="g", size=360)),
        ("Il passe à cinquante euros.", N(50, v0=100, fmt="{v} €", top="À -50 %", ck="a", size=380, slam=True)),
        ("Tu te dis : j'ai économisé cinquante euros.",
         L(("« J'AI ÉCONOMISÉ", 110, "w"), ("50 € »", 280, "b"))),
        ("Faux.", L(("FAUX", 480, "r"), slam=True, gl=True)),
        ("Ton compte a perdu cinquante euros.",
         N(-50, fmt="{v} €", top="TON COMPTE", ck="r", size=360, slam=True)),
        ("Tu ne gagnes rien : tu dépenses.", L(("TU NE GAGNES RIEN", 100, "w"), ("TU DÉPENSES", 190, "r"), slam=True)),
        ("Le seul gain, c'est de ne pas acheter.",
         L(("LE SEUL GAIN :", 130, "w"), ("NE PAS", 240, "b"), ("ACHETER", 220, "a"))),
        ("Avant de payer : tu en avais besoin hier ?",
         L(("EN AVAIS-TU", 150, "w"), ("BESOIN", 220, "a"), ("HIER ?", 260, "b"), gl=True)),
        ("Non ? Passe ton chemin.", L(("NON ?", 330, "r"), ("PASSE TON CHEMIN", 100, "w"), slam=True)),
        ("Moins cinquante pour cent, c'est cinquante euros dépensés.",
         L(("-50 %", 300, "a"), ("C'EST 50 € DÉPENSÉS", 90, "w"), foot=AVIS)),
    ]))

# ------------------------------------------------------------------ 4. Carte ou especes
VIDEOS.append(dict(
    id=4, title="Carte ou espèces", when="2026-12-24T10:00:00", ca=VI, cb=GR, turn=4, seed=154,
    caption="Carte ou espèces : tu dépenses plus avec laquelle ? 💳 #argent #budget #psychologie #noel #astuces — Conseils généraux, pas un avis financier.",
    sujet="argent", hook="question-chiffre",
    phrases=[
        ("Ta carte te fait dépenser deux fois plus ?",
         L(("TA CARTE", 190, "a"), ("DEUX FOIS", 200, "w"), ("PLUS ?", 330, "b"), instant=True, slam=True)),
        ("Au MIT, des places de basket sont mises aux enchères.",
         L(("DES PLACES", 150, "w"), ("DE BASKET", 150, "w"), ("AUX ENCHÈRES", 130, "a"), foot=SRC_MIT)),
        ("Une moitié paie en espèces.",
         dict(kind="chips", items=[("ESPÈCES", "a")], w=760, h=170, size=90, top="MOITIÉ DES ÉTUDIANTS", foot=SRC_MIT)),
        ("L'autre moitié, par carte.",
         dict(kind="chips", items=[("ESPÈCES", "g"), ("CARTE", "b")], w=760, h=170, size=90, pitch=230,
              top="L'AUTRE MOITIÉ", foot=SRC_MIT)),
        ("La carte enchérit à peu près le double.",
         N(2, fmt="× {v}", top="LA CARTE ENCHÉRIT", ck="b", size=420, slam=True, foot=SRC_MIT)),
        ("Le double, pour le même billet.", L(("LE DOUBLE", 230, "a"), ("MÊME BILLET", 140, "w"), slam=True, gl=True)),
        ("Par carte, tu dépenses sans le sentir.", L(("TU DÉPENSES", 170, "w"), ("SANS LE", 150, "w"), ("SENTIR", 300, "r"), gl=True)),
        ("Dernière course de Noël : prends des espèces.",
         L(("PRENDS", 180, "w"), ("DES ESPÈCES", 190, "a"), ("POUR NOËL", 130, "b"), slam=True)),
        ("Fixe la somme. Retire-la.",
         dict(kind="chips", items=[("FIXE LA SOMME", "a"), ("RETIRE-LA", "b")], w=800, h=140,
              size=60, top="LA MÉTHODE")),
        ("Quand l'enveloppe est vide, tu t'arrêtes.", L(("ENVELOPPE VIDE", 140, "w"), ("TU", 150, "w"), ("T'ARRÊTES", 230, "r"), slam=True)),
        ("Alors, carte ou espèces ?",
         L(("CARTE", 250, "b"), ("OU ESPÈCES ?", 190, "a"), foot=AVIS, slam=True)),
    ]))

# ------------------------------------------------------------------ 5. Si... alors...
VIDEOS.append(dict(
    id=5, title="Si… alors…", when="2026-12-25T21:30:00", ca=GR, cb=BL, turn=2, seed=155,
    caption="Ta motivation ne suffira pas. Fais un plan « si… alors » 🎯 Écris le tien en commentaire. #habitudes #discipline #motivation #objectifs #mindset",
    sujet="habitudes", hook="affirmation",
    phrases=[
        ("Ta motivation ne suffira pas.",
         L(("TA MOTIVATION", 140, "w"), ("NE SUFFIRA", 190, "a"), ("PAS", 330, "r"), instant=True, slam=True)),
        ("Tu dis : je ferai du sport.", L(("« JE FERAI", 150, "w"), ("DU SPORT »", 190, "b"))),
        ("C'est un souhait, pas un plan.", L(("UN SOUHAIT", 190, "r"), ("PAS UN PLAN", 170, "a"), slam=True, gl=True)),
        ("Des chercheurs ont analysé quatre-vingt-quatorze études.",
         N(94, fmt="{v} ÉTUDES", top="DES CHERCHEURS ONT ANALYSÉ", ck="b", size=240, foot=SRC_GOL)),
        ("Ils ont testé un plan simple.", L(("UN PLAN", 200, "w"), ("TOUT SIMPLE", 200, "a"), foot=SRC_GOL)),
        ("Si ceci arrive, alors je fais cela.",
         dict(kind="chips", items=[("SI… LA SITUATION", "a"), ("ALORS… L'ACTION", "b")], w=820, h=150, size=60,
              top="LE PLAN", slam=True)),
        ("Ils atteignent leur objectif bien plus souvent.",
         L(("NETTEMENT", 160, "w"), ("PLUS SOUVENT", 150, "a"), ("LEUR OBJECTIF", 120, "b"), slam=True, foot=SRC_GOL)),
        ("Si je rentre, alors je mets mes baskets.",
         dict(kind="chips", items=[("SI JE RENTRE", "a"), ("ALORS BASKETS", "b")], w=820, h=150, size=62,
              top="EXEMPLE")),
        ("Tu ne réfléchis plus. Tu exécutes.", L(("TU NE RÉFLÉCHIS", 110, "w"), ("PLUS", 230, "r"), ("TU EXÉCUTES", 150, "a"), slam=True)),
        ("Écris ton plan « si, alors » maintenant.", L(("ÉCRIS TON", 160, "w"), ("SI… ALORS", 240, "a"), ("MAINTENANT", 130, "w"), slam=True)),
        ("Ta motivation ne suffira pas. Ton plan, si.",
         L(("LA MOTIVATION", 130, "g"), ("NON.", 220, "r"), ("TON PLAN ?", 220, "a"), ("OUI.", 220, "b"), slam=True)),
    ]))

# ------------------------------------------------------------------ 6. Les 48 heures
VIDEOS.append(dict(
    id=6, title="Les 48 heures", when="2026-12-26T13:30:00", ca=BL, cb=MG, turn=6, seed=156,
    caption="Ton week-end, c'est 48 heures. Tu en fais quoi ? ⏳ #weekend #temps #discipline #motivation #productivité",
    sujet="temps", hook="reproche",
    phrases=[
        ("Tu dis que le week-end passe trop vite ?",
         L(("LE WEEK-END", 140, "w"), ("PASSE", 170, "w"), ("TROP VITE ?", 210, "a"), instant=True, slam=True)),
        ("Regarde-le en vrai.", L(("REGARDE-LE", 190, "w"), ("EN VRAI", 220, "b"), gl=True)),
        ("Un week-end, c'est quarante-huit heures.",
         dict(kind="dots", total=48, cols=8, sp=84, y=830, s0=48, s1=48, l0=48, l1=48, top="UN WEEK-END", bottom="48 HEURES",
              bck="a", slam=True)),
        ("Tu en dors seize.",
         dict(kind="dots", total=48, cols=8, sp=84, y=830, s0=48, s1=48, l0=48, l1=32, top="SOMMEIL", bottom="- 16 H",
              bck="r", foot="Exemple : 8 h de sommeil par nuit")),
        ("Il t'en reste trente-deux.",
         dict(kind="dots", total=48, cols=8, sp=84, y=830, s0=48, s1=48, l0=32, l1=32, top="IL T'EN RESTE", bottom="32 H",
              bck="b", slam=True)),
        ("Enlève huit heures de vie courante.",
         dict(kind="dots", total=48, cols=8, sp=84, y=830, s0=48, s1=48, l0=32, l1=24, top="REPAS, DOUCHE, TRAJETS", bottom="- 8 H",
              bck="r", foot="Exemple chiffré")),
        ("Il t'en reste vingt-quatre.",
         N(24, v0=32, fmt="{v} H", top="IL T'EN RESTE", ck="a", size=380, slam=True)),
        ("Un jour entier, rien qu'à toi.", L(("UN JOUR", 230, "w"), ("ENTIER", 240, "a"), ("À TOI", 200, "b"), slam=True)),
        ("Et tu en donnes combien à ton écran ?", L(("COMBIEN", 170, "w"), ("À TON ÉCRAN ?", 130, "r"), gl=True)),
        ("Choisis ce que tu fais avant ce soir.",
         L(("CHOISIS", 220, "w"), ("AVANT CE SOIR", 150, "a"), slam=True)),
        ("Pas dans une semaine. Aujourd'hui.", L(("PAS DANS", 150, "w"), ("UNE SEMAINE", 150, "r"), ("AUJOURD'HUI", 170, "b"))),
        ("Il ne file pas. Tu le laisses filer.",
         L(("TU LE LAISSES", 130, "w"), ("FILER", 330, "r"), slam=True)),
    ]))

# ------------------------------------------------------------------ 7. Ton bilan 2026
VIDEOS.append(dict(
    id=7, title="Ton bilan 2026", when="2026-12-27T09:00:00", ca=AM, cb=VI, turn=2, seed=157,
    caption="Ta victoire de 2026 ? Écris-la en commentaire 🏆 #bilan2026 #motivation #discipline #objectifs #mindset",
    sujet="motivation", hook="chiffre-choc",
    phrases=[
        ("Quatre jours avant deux mille vingt-sept.",
         L(("IL TE RESTE", 140, "w"), ("4 JOURS", 330, "a"), ("EN 2026", 160, "b"), instant=True, slam=True)),
        ("Fais ton bilan maintenant.", L(("FAIS TON", 160, "w"), ("BILAN", 330, "a"), ("MAINTENANT", 130, "b"), slam=True)),
        ("Pas dans ta tête. Sur du papier.", L(("PAS DANS TA TÊTE", 100, "g"), ("SUR DU", 160, "w"), ("PAPIER", 300, "a"), gl=True)),
        ("Première question : ta plus grande victoire ?",
         L(("QUESTION 1", 120, "g"), ("TA PLUS GRANDE", 120, "w"), ("VICTOIRE ?", 230, "a"), slam=True)),
        ("Même petite. Surtout petite.", L(("MÊME PETITE", 160, "w"), ("SURTOUT", 150, "b"), ("PETITE", 280, "a"))),
        ("Deuxième : où as-tu perdu du temps ?",
         L(("QUESTION 2", 120, "g"), ("OÙ AS-TU", 140, "w"), ("PERDU", 230, "r"), ("DU TEMPS ?", 150, "w"))),
        ("Troisième : qu'est-ce que tu arrêtes ?",
         L(("QUESTION 3", 120, "g"), ("CE QUE TU", 140, "w"), ("ARRÊTES", 230, "b"), ("EN 2027 ?", 160, "w"), slam=True)),
        ("Trois réponses. Cinq minutes.",
         dict(kind="chips", items=[("RÉPONSE 1", "a"), ("RÉPONSE 2", "b"), ("RÉPONSE 3", "a")], w=720, h=125, size=58,
              top="CINQ MINUTES")),
        ("Pas besoin d'attendre minuit.", L(("PAS BESOIN", 150, "w"), ("D'ATTENDRE", 160, "w"), ("MINUIT", 270, "r"))),
        ("Écris ta victoire en commentaire.",
         L(("TA VICTOIRE", 170, "a"), ("DE 2026", 220, "w"), ("EN COMMENTAIRE", 100, "b"), slam=True)),
        ("Un mot, une phrase, peu importe.", L(("UN MOT", 240, "a"), ("UNE PHRASE", 160, "b"), ("PEU IMPORTE", 120, "w"))),
        ("Il te reste quatre jours. Fais-les compter.",
         L(("4 JOURS", 300, "a"), ("FAIS-LES", 170, "w"), ("COMPTER", 230, "b"), slam=True)),
    ]))
