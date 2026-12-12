"""Lot du 14 au 20 decembre 2026 (exploration : 7 sujets et 7 heures differents) :
texte de voix + carte d'animation pour chaque phrase.
Couleurs de carte : a, b = couleurs d'accent de la video ; w blanc ; g gris ; r rouge ; k vert."""
from lotkit import *

VIDEOS = []
AVIS = "Conseils généraux, pas un avis financier."
SRC_SMIC = "service-public.gouv.fr : SMIC au 1er décembre 2026"
SRC_INSEE = "Insee, 2023 : 1 à 4 ans après la fin des études"

# ------------------------------------------------------------------ 1. Noel en heures de travail
VIDEOS.append(dict(
    id=1, title="Noël en heures de travail", when="2026-12-14T18:00:00", ca=RD, cb=GD, turn=3, seed=141,
    caption="Ton Noël, ça fait combien d'heures de travail ? 🎄 #noel #budget #argent #smic #astuces — Conseils généraux, pas un avis financier.",
    sujet="argent", hook="combien",
    phrases=[
        ("Noël te coûte combien d'heures de travail ?",
         L(("NOËL", 300, "a"), ("COMBIEN D'HEURES", 130, "w"), ("DE TRAVAIL ?", 150, "b"), instant=True, slam=True)),
        ("Budget moyen prévu : cinq cent quatre-vingt-un euros.",
         N(581, fmt="{v} €", top="BUDGET MOYEN", bottom="POUR LES FÊTES", ck="a", size=330,
           foot="Baromètre CSA pour Cofidis, octobre 2026", slam=True)),
        ("Au SMIC, c'est à peine dix euros net de l'heure.",
         N(9.90, fmt="{v} €", dec=2, top="AU SMIC", bottom="NET DE L'HEURE", ck="b", size=300, foot=SRC_SMIC)),
        ("Fais le calcul.", L(("FAIS LE", 130, "w"), ("CALCUL", 240, "a"), gl=True)),
        ("Presque cinquante-neuf heures.",
         N(59, fmt="{v} H", top="PRESQUE", bottom="DE TRAVAIL", ck="a", size=360, slam=True,
           foot="581 € ÷ 9,90 € ≈ 59 h")),
        ("Plus d'une semaine et demie de boulot.",
         dict(kind="chips", items=[("SEMAINE 1 : 35 H", "a"), ("SEMAINE 2 : 24 H", "b")], w=820, h=150, size=60,
              top="DE BOULOT", slam=True)),
        ("Pour quelques jours de fête.",
         L(("POUR QUELQUES", 110, "w"), ("JOURS", 250, "b"), ("DE FÊTE", 140, "w"))),
        ("Alors décide maintenant, pas à la caisse.",
         L(("DÉCIDE", 210, "w"), ("MAINTENANT", 160, "b"), ("PAS À LA CAISSE", 100, "r"), gl=True)),
        ("Fixe ton maximum.", L(("FIXE TON", 140, "w"), ("MAXIMUM", 200, "a"), slam=True)),
        ("Traduis chaque dépense en heures.",
         dict(kind="chips", items=[("CADEAU = … H", "a"), ("REPAS = … H", "b"), ("TRAJET = … H", "a")], w=780, h=125,
              size=56, top="TRADUIS EN HEURES")),
        ("Ça calme tout de suite.", L(("ÇA CALME", 160, "w"), ("TOUT DE SUITE", 120, "b"))),
        ("Noël, pour toi, c'est combien d'heures ?",
         L(("ET TOI ?", 260, "a"), ("COMBIEN D'HEURES", 110, "w"), foot=AVIS, slam=True)),
    ]))

# ------------------------------------------------------------------ 2. Les 23 minutes
VIDEOS.append(dict(
    id=2, title="Les 23 minutes", when="2026-12-15T12:00:00", ca=CY, cb=VI, turn=3, seed=142,
    caption="Une coupure te coûte plus que tu crois ⏳ Envoie ça à celui qui t'écrit tout le temps. #productivité #concentration #travail #discipline #temps",
    sujet="productivite", hook="question",
    phrases=[
        ("Un message arrive : tu perds combien de temps ?",
         L(("UN MESSAGE", 160, "a"), ("TU PERDS", 150, "w"), ("COMBIEN ?", 230, "b"), instant=True, slam=True)),
        ("Dix secondes, tu crois.", N(10, fmt="{v} S", top="TU CROIS", ck="g", size=380)),
        ("Tu te trompes.", L(("TU TE", 160, "w"), ("TROMPES", 230, "r"), slam=True, gl=True)),
        ("En moyenne, une tâche interrompue attend vingt-trois minutes.",
         dict(kind="ring", f0=0.0, f1=0.383, v0=0, v1=23, fmt="{v}", sub="MINUTES", top="EN MOYENNE", slam=True,
              foot="Gloria Mark, université de Californie (Gallup, 2006)")),
        ("Vingt-trois minutes avant que tu la reprennes.",
         N(23, v0=23, fmt="{v} MIN", top="AVANT DE", bottom="LA REPRENDRE", ck="a", size=260)),
        ("Entre-temps, tu fais autre chose.",
         dict(kind="chips", items=[("NOTIF", "r"), ("MAIL", "r"), ("VIDÉO", "r")], w=700, h=130, size=60,
              top="ENTRE-TEMPS")),
        ("Tu ne manques pas de temps.", L(("TU NE MANQUES PAS", 100, "w"), ("DE TEMPS", 210, "a"))),
        ("Tu te fais couper.", L(("TU TE FAIS", 140, "w"), ("COUPER", 280, "r"), slam=True, gl=True)),
        ("Alors coupe le bruit.", L(("COUPE", 250, "a"), ("LE BRUIT", 180, "w"))),
        ("Téléphone dans une autre pièce.", dict(kind="phone", top="DANS UNE AUTRE PIÈCE", text="×")),
        ("Une heure, une seule tâche.",
         L(("1 HEURE", 250, "b"), ("1 TÂCHE", 250, "a"), slam=True)),
        ("Le prochain message peut attendre.",
         L(("LE PROCHAIN", 130, "w"), ("MESSAGE", 210, "a"), ("PEUT ATTENDRE", 120, "w"), slam=True)),
    ]))

# ------------------------------------------------------------------ 3. Personne ne te regarde
VIDEOS.append(dict(
    id=3, title="Personne ne te regarde", when="2026-12-16T07:30:00", ca=AM, cb=CY, turn=5, seed=143,
    caption="Tu crois que tout le monde te regarde ? 👀 Envoie ça à quelqu'un qui n'ose pas. #confianceensoi #mindset #motivation #psychologie #oser",
    sujet="confiance", hook="question",
    phrases=[
        ("Tu as peur qu'on te juge ?",
         L(("PEUR", 330, "a"), ("QU'ON TE JUGE ?", 150, "w"), instant=True, slam=True)),
        ("Écoute ça.", L(("ÉCOUTE", 220, "w"), ("ÇA", 300, "b"), gl=True)),
        ("Des étudiants entrent dans une salle avec un tee-shirt gênant.",
         L(("UNE SALLE", 140, "w"), ("UN T-SHIRT", 150, "w"), ("GÊNANT", 240, "a"))),
        ("Après, on leur demande combien de gens l'ont remarqué.",
         dict(kind="phone", top="QUI L'A REMARQUÉ ?", text="?")),
        ("Ils répondent : presque une personne sur deux.",
         dict(kind="dots", total=100, cols=10, sp=66, y=830, s0=100, s1=100, l0=0, l1=46, top="ILS PENSENT", bottom="46 %",
              bck="a", slam=True, foot="Étude de Gilovich et al., université Cornell")),
        ("La vérité ? Moins d'une sur quatre.",
         dict(kind="dots", total=100, cols=10, sp=66, y=830, s0=100, s1=100, l0=46, l1=23, top="LA VÉRITÉ", bottom="23 %",
              bck="b", slam=True, gl=True, foot="Étude de Gilovich et al., université Cornell")),
        ("Deux fois moins.", L(("2 FOIS", 300, "b"), ("MOINS", 260, "w"), slam=True)),
        ("Les gens pensent surtout à eux.", L(("LES GENS PENSENT", 100, "w"), ("SURTOUT", 150, "w"), ("À EUX", 270, "a"))),
        ("Comme toi.", L(("COMME", 200, "w"), ("TOI", 380, "b"), gl=True)),
        ("Alors ose.", L(("ALORS", 160, "w"), ("OSE", 420, "a"), slam=True)),
        ("Parle, poste, essaie.",
         dict(kind="chips", items=[("PARLE", "a"), ("POSTE", "b"), ("ESSAIE", "a")], w=640, h=140, size=72)),
        ("Personne ne te regarde autant que tu crois.",
         L(("PERSONNE", 200, "a"), ("NE TE REGARDE", 140, "w"), ("AUTANT", 190, "b"), slam=True)),
    ]))

# ------------------------------------------------------------------ 4. SMIC : 24 € de plus (debat)
VIDEOS.append(dict(
    id=4, title="SMIC : 24 € de plus", when="2026-12-17T21:30:00", ca=GR, cb=MG, turn=4, seed=144,
    caption="SMIC : +24 € net par mois. Assez ou pas ? Ton camp en commentaire 👇 #smic #salaire #travail #debat #pouvoirdachat",
    sujet="salaire-clivant", hook="chiffre-choc",
    phrases=[
        ("Vingt-quatre euros de plus par mois. Content ?",
         L(("+24 €", 390, "a"), ("PAR MOIS", 160, "w"), ("CONTENT ?", 180, "b"), instant=True, slam=True)),
        ("C'est la hausse du SMIC depuis le premier décembre.",
         L(("LA HAUSSE", 130, "w"), ("DU SMIC", 230, "a"), ("DEPUIS LE 1ER DÉC.", 90, "g"), foot=SRC_SMIC)),
        ("Il passe à mille cinq cent deux euros net.",
         N(1502, v0=1478, fmt="{v} €", top="LE SMIC PASSE À", bottom="NET PAR MOIS", ck="a", size=280, slam=True,
           foot=SRC_SMIC)),
        ("Moins d'un euro par jour.",
         N(0.80, fmt="{v} €", dec=2, top="SOIT", bottom="PAR JOUR", ck="r", size=330, slam=True, gl=True)),
        ("Faut-il l'augmenter beaucoup plus ?",
         L(("L'AUGMENTER", 160, "w"), ("BEAUCOUP PLUS ?", 130, "a"))),
        ("Les uns disent oui.", L(("CAMP 1", 130, "g"), ("OUI", 420, "k"), slam=True)),
        ("On ne vit pas avec ça.", L(("« ON NE VIT PAS", 120, "w"), ("AVEC ÇA »", 190, "k"))),
        ("Les autres disent non.", L(("CAMP 2", 130, "g"), ("NON", 420, "r"), slam=True)),
        ("Trop cher : des petites boîtes embaucheraient moins.",
         L(("« TROP CHER :", 120, "w"), ("MOINS", 220, "r"), ("D'EMBAUCHES »", 130, "w"))),
        ("Toi, tu es dans quel camp ?", L(("TOI,", 200, "w"), ("QUEL CAMP ?", 180, "a"), gl=True)),
        ("Donne ton meilleur argument.",
         dict(kind="chips", items=[("OUI, PARCE QUE…", "k"), ("NON, PARCE QUE…", "r")], w=820, h=150, size=62,
              top="EN COMMENTAIRE")),
        ("Vingt-quatre euros, c'est assez ?",
         L(("24 €", 430, "a"), ("C'EST ASSEZ ?", 160, "w"), slam=True)),
    ]))

# ------------------------------------------------------------------ 5. Les etudes, ca sert encore ? (debat)
VIDEOS.append(dict(
    id=5, title="Les études, ça sert encore ?", when="2026-12-18T15:00:00", ca=BL, cb=GD, turn=3, seed=145,
    caption="Les études servent-elles encore ? 🎓 Études ou terrain : choisis ton camp 👇 #etudes #diplome #travail #debat #etudiant",
    sujet="etudes-clivant", hook="dilemme",
    phrases=[
        ("Les études, ça sert encore à quelque chose ?",
         L(("LES ÉTUDES", 180, "a"), ("ÇA SERT", 200, "w"), ("ENCORE ?", 230, "b"), instant=True, slam=True)),
        ("Certains disent non : apprends sur le terrain.",
         L(("« NON,", 180, "r"), ("APPRENDS SUR", 120, "w"), ("LE TERRAIN »", 150, "w"))),
        ("Regarde le chômage après l'école.",
         L(("REGARDE", 180, "w"), ("LE CHÔMAGE", 160, "a"), ("APRÈS L'ÉCOLE", 110, "w"), gl=True)),
        ("Sans diplôme : quarante-deux pour cent.",
         dict(kind="dots", total=100, cols=10, sp=66, y=830, s0=100, s1=100, l0=0, l1=42, top="SANS DIPLÔME", bottom="42 %",
              bck="a", slam=True, foot=SRC_INSEE)),
        ("Avec un bac : dix-huit pour cent.",
         dict(kind="dots", total=100, cols=10, sp=66, y=830, s0=100, s1=100, l0=42, l1=18, top="AVEC UN BAC", bottom="18 %",
              bck="a", foot=SRC_INSEE)),
        ("Avec un bac plus cinq : sept pour cent.",
         dict(kind="dots", total=100, cols=10, sp=66, y=830, s0=100, s1=100, l0=18, l1=7, top="BAC + 5", bottom="7 %",
              bck="b", slam=True, foot=SRC_INSEE)),
        ("Six fois moins.", L(("6 FOIS", 320, "b"), ("MOINS", 260, "w"), slam=True, gl=True)),
        ("Mais un diplôme ne garantit rien.",
         L(("UN DIPLÔME", 150, "w"), ("NE GARANTIT", 140, "w"), ("RIEN", 340, "r"))),
        ("Et certains réussissent sans.", L(("CERTAINS", 160, "w"), ("RÉUSSISSENT", 150, "w"), ("SANS", 320, "a"))),
        ("Alors, études ou terrain ?",
         dict(kind="chips", items=[("ÉTUDES", "a"), ("TERRAIN", "b")], w=760, h=170, size=90, pitch=240,
              top="TON CAMP ?")),
        ("Défends ton camp en commentaire.", L(("DÉFENDS-LE", 180, "a"), ("EN COMMENTAIRE", 120, "w"), gl=True)),
        ("Les études, ça sert encore ?",
         L(("ÇA SERT", 220, "w"), ("ENCORE ?", 250, "a"), slam=True)),
    ]))

# ------------------------------------------------------------------ 6. Trop tard pour te lancer ?
VIDEOS.append(dict(
    id=6, title="Trop tard pour te lancer ?", when="2026-12-19T16:30:00", ca=VI, cb=GR, turn=5, seed=146,
    caption="Trop tard pour te lancer ? L'âge moyen va te surprendre 🚀 #entrepreneur #ambition #motivation #business #mindset",
    sujet="ambition", hook="reproche",
    phrases=[
        ("Tu penses qu'il est trop tard pour te lancer ?",
         L(("TROP TARD", 210, "a"), ("POUR TE", 150, "w"), ("LANCER ?", 230, "b"), instant=True, slam=True)),
        ("Tu imagines le génie de vingt ans.",
         N(20, fmt="{v} ANS", top="LE GÉNIE", ck="g", size=300)),
        ("Des chercheurs ont étudié les entreprises qui explosent.",
         dict(kind="chips", items=[("CROISSANCE", "a"), ("TRÈS RAPIDE", "b")], w=720, h=140, size=66,
              top="LES ENTREPRISES", foot="Azoulay, Jones, Kim et Miranda (2020), États-Unis")),
        ("Les meilleures : une sur mille.", L(("LE TOP", 170, "w"), ("1 SUR 1000", 210, "a"), slam=True)),
        ("L'âge moyen de leurs fondateurs ?",
         L(("L'ÂGE MOYEN", 160, "w"), ("DES FONDATEURS", 120, "w"), ("?", 420, "b"), gl=True)),
        ("Quarante-cinq ans.",
         N(45, v0=20, fmt="{v} ANS", bottom="EN MOYENNE", ck="b", size=320, slam=True,
           foot="Azoulay, Jones, Kim et Miranda (2020), États-Unis")),
        ("Pas vingt.", L(("PAS", 240, "w"), ("VINGT", 330, "r"), slam=True, gl=True)),
        ("Tu n'es pas en retard.", L(("TU N'ES PAS", 150, "w"), ("EN RETARD", 200, "b"))),
        ("Tu es en train d'apprendre.", L(("TU ES EN TRAIN", 120, "w"), ("D'APPRENDRE", 170, "a"))),
        ("Mais l'âge ne fera rien tout seul.",
         L(("L'ÂGE NE FERA", 130, "w"), ("RIEN", 340, "r"), ("TOUT SEUL", 150, "w"))),
        ("Commence petit, ce mois-ci.", L(("COMMENCE", 180, "w"), ("PETIT", 300, "a"), ("CE MOIS-CI", 130, "w"), slam=True)),
        ("Il n'est pas trop tard. Sauf si tu attends.",
         L(("PAS TROP TARD.", 150, "b"), ("SAUF SI", 150, "w"), ("TU ATTENDS", 180, "r"), slam=True)),
    ]))

# ------------------------------------------------------------------ 7. Les resolutions
VIDEOS.append(dict(
    id=7, title="Les résolutions", when="2026-12-20T10:00:00", ca=MG, cb=GD, turn=5, seed=147,
    caption="Les résolutions, inutiles ? Pas du tout 🎯 Écris la tienne en commentaire. #resolutions #motivation #discipline #objectifs #mindset",
    sujet="motivation", hook="question",
    phrases=[
        ("Les bonnes résolutions, ça ne sert à rien ?",
         L(("RÉSOLUTIONS", 170, "a"), ("ÇA SERT", 190, "w"), ("À RIEN ?", 230, "b"), instant=True, slam=True)),
        ("C'est faux.", L(("FAUX", 430, "r"), slam=True, gl=True)),
        ("Une étude a comparé deux groupes.",
         dict(kind="chips", items=[("GROUPE 1", "a"), ("GROUPE 2", "b")], w=720, h=160, size=80, pitch=230,
              top="UNE ÉTUDE", foot="Norcross et al., 2002, suivi de 6 mois")),
        ("Ceux qui prennent une résolution.",
         L(("GROUPE 1", 130, "g"), ("ILS PRENNENT", 130, "w"), ("UNE RÉSOLUTION", 120, "a"))),
        ("Et ceux qui comptent s'y mettre plus tard.",
         L(("GROUPE 2", 130, "g"), ("« JE M'Y METTRAI", 110, "w"), ("PLUS TARD »", 190, "r"))),
        ("Les premiers réussissent dix fois plus souvent.",
         N(10, fmt="× {v}", top="LE GROUPE 1 RÉUSSIT", bottom="PLUS SOUVENT", ck="b", size=360, slam=True,
           foot="Norcross et al., 2002 (APA Monitor, 2004)")),
        ("Dix fois.", L(("10", 520, "a"), ("FOIS", 260, "w"), slam=True, gl=True)),
        ("Décider change tout.", L(("DÉCIDER", 240, "b"), ("CHANGE TOUT", 140, "w"))),
        ("Alors n'attends pas le premier janvier.",
         L(("N'ATTENDS PAS", 140, "w"), ("LE 1ER", 220, "r"), ("JANVIER", 200, "r"))),
        ("Choisis une seule chose.", L(("UNE SEULE", 180, "w"), ("CHOSE", 290, "a"), slam=True)),
        ("Écris-la aujourd'hui.", L(("ÉCRIS-LA", 210, "w"), ("AUJOURD'HUI", 170, "b"))),
        ("Une résolution, ça sert. Si tu la prends.",
         L(("ÇA SERT.", 240, "a"), ("SI TU LA", 140, "w"), ("PRENDS", 270, "b"), slam=True)),
    ]))
