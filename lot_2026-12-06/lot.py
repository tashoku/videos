"""Lot du 6 au 12 decembre 2026 : texte de voix + carte d'animation pour chaque phrase.
Couleurs de carte : a, b = couleurs d'accent de la video ; w blanc ; g gris ; r rouge ; k vert."""
from lotkit import *

VIDEOS = []

# ------------------------------------------------------------------ 1. Le 1 %
VIDEOS.append(dict(
    id=1, title="Le 1 %", when="2026-12-06T18:00:00", ca=CY, cb=MG, turn=5,
    caption="Et si tu t'améliorais de 1 % par jour ? 📈 #motivation #discipline #mindset #1pourcent #habitudes",
    phrases=[
        ("Et si tu t'améliorais de un pour cent par jour ?",
         L(("1 %", 430, "a"), ("PAR JOUR", 130, "w"), instant=True, slam=True)),
        ("Ça paraît minuscule.", L(("ÇA PARAÎT", 100, "w"), ("MINUSCULE", 190, "g"))),
        ("Mais regarde.", L(("MAIS", 130, "w"), ("REGARDE", 230, "a"), gl=True)),
        ("Un pour cent de mieux, chaque jour, pendant un an.",
         dict(kind="curve", dir="up", label="+1 % PAR JOUR", p0=0.0, p1=0.8)),
        ("Tu deviens plus de trente-sept fois meilleur.",
         dict(kind="curve", dir="up", label="+1 % PAR JOUR", p0=0.8, p1=1.0, num="× {v}", size=200,
              foot="Calcul théorique : 1,01 puissance 365", slam=True)),
        ("Un pour cent de moins, chaque jour ?",
         dict(kind="curve", dir="down", label="−1 % PAR JOUR", p0=0.0, p1=0.8, gl=True)),
        ("Tu tombes presque à zéro.",
         dict(kind="curve", dir="down", label="−1 % PAR JOUR", p0=0.8, p1=1.0, num="× {v}", size=200,
              foot="Calcul théorique : 0,99 puissance 365", slam=True)),
        ("Les petits efforts s'additionnent.", L(("LES PETITS EFFORTS", 90, "w"), ("S'ADDITIONNENT", 120, "a"))),
        ("Les petites erreurs aussi.", L(("LES PETITES ERREURS", 90, "w"), ("AUSSI", 230, "r"), gl=True)),
        ("Ce n'est pas un grand coup qui change ta vie.",
         L(("PAS UN GRAND COUP", 100, "w"), ("QUI CHANGE", 100, "w"), ("TA VIE", 200, "g"))),
        ("C'est la répétition.", L(("C'EST LA", 110, "w"), ("RÉPÉTITION", 190, "a"), slam=True)),
        ("Un pour cent. Aujourd'hui.",
         L(("1 %", 430, "a"), ("AUJOURD'HUI", 130, "w"), slam=True)),
    ]))

# ------------------------------------------------------------------ 2. Les abonnements
VIDEOS.append(dict(
    id=2, title="Les abonnements", when="2026-12-07T18:00:00", ca=VI, cb=RD, turn=3,
    caption="Combien te coûtent vraiment tes abonnements ? 💸 #argent #économies #abonnements #budget #astuces — Conseils généraux, pas un avis financier.",
    phrases=[
        ("Combien te coûtent tes abonnements ?",
         L(("COMBIEN TE COÛTENT", 90, "w"), ("TES", 100, "w"), ("ABONNEMENTS", 170, "a"), ("?", 300, "b"),
           instant=True, slam=True)),
        ("Streaming. Musique. Applis. Salle de sport.",
         dict(kind="chips", items=[("STREAMING", "a"), ("MUSIQUE", "b"), ("APPLIS", "a"), ("SALLE DE SPORT", "b")],
              w=760, h=120, size=52)),
        ("Disons cinq abonnements à dix euros.",
         dict(kind="chips", items=[("10 €", "a")] * 5, cols=3, w=260, h=130, pitch=170, size=64,
              top="5 × 10 €", bottom="")),
        ("Cinquante euros par mois.", N(50, fmt="{v} €", bottom="PAR MOIS", ck="a", slam=True)),
        ("Six cents euros par an.", N(600, fmt="{v} €", bottom="PAR AN", ck="b", slam=True)),
        ("Sur cinq ans ? Trois mille euros.", N(3000, fmt="{v} €", bottom="SUR 5 ANS", ck="r", slam=True,
                                               foot="Calcul simple, hors variation de prix")),
        ("Et tu en utilises combien vraiment ?",
         L(("TU EN UTILISES", 90, "w"), ("COMBIEN", 200, "a"), ("VRAIMENT ?", 150, "w"), gl=True)),
        ("Fais le tri ce soir.", L(("FAIS LE TRI", 150, "w"), ("CE SOIR", 220, "b"))),
        ("Garde ceux que tu utilises.",
         dict(kind="chips", items=[("STREAMING", "k"), ("MUSIQUE", "k")], w=760, h=120, size=52, top="GARDE")),
        ("Supprime le reste.",
         dict(kind="chips", items=[("APPLI OUBLIÉE", "r"), ("2E ABONNEMENT", "r"), ("SALLE DE SPORT", "r")],
              w=760, h=120, size=52, mode="strike_late", top="SUPPRIME", gl=True)),
        ("Ce sont des économies sans effort.",
         L(("ÉCONOMIES", 170, "k"), ("SANS EFFORT", 130, "w"), foot="Conseils généraux, pas un avis financier.",
           slam=True)),
    ]))

# ------------------------------------------------------------------ 3. Lundi
VIDEOS.append(dict(
    id=3, title="Lundi", when="2026-12-08T18:00:00", ca=AM, cb=GR, turn=8,
    caption="Tu commences toujours lundi ? Fais le calcul 📅 #motivation #procrastination #discipline #mindset #habitudes",
    phrases=[
        ("Tu commences toujours lundi ?",
         L(("TU COMMENCES", 100, "w"), ("TOUJOURS", 120, "w"), ("LUNDI ?", 290, "a"), instant=True, slam=True)),
        ("Fais le calcul.", L(("FAIS LE", 120, "w"), ("CALCUL", 220, "a"), gl=True)),
        ("Il y a cinquante-deux lundis par an.",
         dict(kind="dots", total=52, cols=8, sp=96, s0=0, s1=52, l0=52, l1=52, top="52 LUNDIS", bottom="PAR AN")),
        ("Cinquante-deux occasions de commencer.",
         dict(kind="dots", total=52, cols=8, sp=96, s0=52, s1=52, l0=52, l1=52, pulse=True, top="52 OCCASIONS",
              bottom="DE COMMENCER", bck="b", slam=True)),
        ("Et combien tu en as vraiment utilisées ?",
         dict(kind="dots", total=52, cols=8, sp=96, s0=52, s1=52, l0=52, l1=3, top="COMBIEN", bottom="UTILISÉES ?",
              bck="r", gl=True)),
        ("Le problème, ce n'est pas le lundi.",
         L(("LE PROBLÈME,", 100, "w"), ("CE N'EST PAS", 100, "w"), ("LE LUNDI", 220, "r"))),
        ("C'est l'idée qu'il faut un moment parfait.",
         L(("L'IDÉE QU'IL FAUT", 90, "w"), ("UN MOMENT", 130, "w"), ("PARFAIT", 250, "a"))),
        ("Il n'existe pas.", L(("IL N'EXISTE", 150, "r"), ("PAS", 330, "r"), slam=True, gl=True)),
        ("Le bon moment, c'est ce soir, même fatigué.",
         L(("LE BON MOMENT,", 100, "w"), ("C'EST CE SOIR", 170, "b"), ("MÊME FATIGUÉ", 100, "w"))),
        ("Fais une toute petite action.", L(("UNE TOUTE PETITE", 100, "w"), ("ACTION", 260, "b"))),
        ("Aujourd'hui.", L(("AUJOURD'HUI", 190, "b"), slam=True, gl=True)),
        ("Pas lundi.", L(("PAS", 190, "r"), ("LUNDI", 320, "r"), slam=True)),
    ]))

# ------------------------------------------------------------------ 4. Les 168 heures
VIDEOS.append(dict(
    id=4, title="Les 168 heures", when="2026-12-09T20:30:00", ca=BL, cb=GR, turn=4,
    caption="Tu n'as jamais le temps ? Regarde ça ⏳ #temps #productivité #mindset #motivation #discipline",
    phrases=[
        ("Tu n'as jamais le temps ?",
         L(("TU N'AS", 130, "w"), ("JAMAIS", 210, "w"), ("LE TEMPS ?", 210, "a"), instant=True, slam=True)),
        ("Une semaine, c'est cent soixante-huit heures.",
         dict(kind="blocks", segs=[(168, "x")], full=False, top="168 HEURES", bottom="PAR SEMAINE", bck="w")),
        ("Dors huit heures par nuit : cinquante-six heures.",
         dict(kind="blocks", segs=[(56, "a")], top="SOMMEIL", bottom="56 H", bck="a")),
        ("Travaille quarante heures.",
         dict(kind="blocks", segs=[(56, "a"), (40, "r")], top="TRAVAIL", bottom="40 H", bck="r", tck="r")),
        ("Il te reste soixante-douze heures.",
         dict(kind="blocks", segs=[(96, "x"), (72, "b")], pulse=True, top="IL RESTE", bottom="72 H", bck="b",
              slam=True)),
        ("Soixante-douze heures libres, chaque semaine.",
         N(72, fmt="{v} H", top="HEURES LIBRES", bottom="CHAQUE SEMAINE", ck="b", slam=True)),
        ("Et ton téléphone en prend combien ?", dict(kind="phone", top="ET TON TÉLÉPHONE ?", text="?", gl=True)),
        ("Ce n'est pas un manque de temps.", L(("PAS UN MANQUE", 110, "w"), ("DE TEMPS", 220, "r"))),
        ("C'est un choix de priorités.", L(("UN CHOIX", 160, "w"), ("DE PRIORITÉS", 170, "a"), slam=True)),
        ("Prends une heure de ces soixante-douze.",
         dict(kind="blocks", segs=[(96, "x"), (71, "b"), (1, "a")], pulse=True, top="PRENDS 1 H", bottom="SUR 72", bck="a",
              gl=True)),
        ("Pour toi. Pour ton projet.", L(("POUR TOI.", 180, "w"), ("POUR TON", 120, "w"), ("PROJET.", 200, "b"))),
        ("Une heure par jour change tout.", L(("1 H / JOUR", 270, "b"), ("CHANGE TOUT", 130, "w"), slam=True)),
    ]))

# ------------------------------------------------------------------ 5. Paye-toi en premier
VIDEOS.append(dict(
    id=5, title="Paye-toi en premier", when="2026-12-10T18:00:00", ca=GD, cb=GR, turn=3,
    caption="Tu économises ce qu'il reste ? Fais l'inverse 💰 #argent #épargne #budget #financepersonnelle #astuces — Illustration mathématique, pas un avis financier.",
    phrases=[
        ("Tu économises ce qu'il reste en fin de mois ?",
         L(("TU ÉCONOMISES", 110, "w"), ("CE QU'IL RESTE", 120, "a"), ("EN FIN DE MOIS ?", 110, "w"),
           instant=True, slam=True)),
        ("Souvent, il ne reste rien.",
         N(0, v0=140, fmt="{v} €", top="IL RESTE", ck="r", size=330, slam=True, gl=True)),
        ("Fais l'inverse.", L(("FAIS", 140, "w"), ("L'INVERSE", 250, "a"), gl=True)),
        ("Paye-toi en premier.", L(("PAYE-TOI", 220, "b"), ("EN PREMIER", 160, "w"), slam=True)),
        ("Le jour de ta paie, mets de côté une somme fixe.", dict(kind="split", f=0.18, top="LE JOUR DE TA PAIE")),
        ("Même cinquante euros.", N(50, fmt="{v} €", top="MÊME", ck="b", size=330)),
        ("Cinquante euros par mois, ça fait six cents euros par an.",
         L(("50 € × 12 MOIS", 130, "w"), ("= 600 €", 230, "b"), ("PAR AN", 120, "w"))),
        ("Six mille euros en dix ans, sans y penser.",
         dict(kind="growth", top="50 € PAR MOIS", foot="Calcul simple, hors intérêts", slam=True)),
        ("Tu ne vois plus cet argent, donc tu ne le dépenses pas.",
         L(("TU NE LE VOIS PLUS,", 90, "w"), ("DONC TU NE LE", 90, "w"), ("DÉPENSES PAS", 160, "a"))),
        ("Automatise-le.", L(("AUTOMATISE-LE", 190, "b"), slam=True, gl=True)),
        ("Une fois. Et c'est fini.",
         L(("UNE FOIS.", 200, "w"), ("ET C'EST FINI.", 130, "b"), foot="Illustration mathématique, pas un avis financier.",
           slam=True)),
    ]))

# ------------------------------------------------------------------ 6. Les 66 jours
VIDEOS.append(dict(
    id=6, title="Les 66 jours", when="2026-12-11T18:00:00", ca=MG, cb=CY, turn=3,
    caption="Combien de temps pour créer une habitude ? Pas 21 jours 🧠 #habitudes #discipline #mindset #motivation #psychologie",
    phrases=[
        ("Combien de temps faut-il pour créer une habitude ?",
         L(("COMBIEN DE TEMPS", 100, "w"), ("POUR CRÉER", 100, "w"), ("UNE HABITUDE ?", 130, "a"), instant=True,
           slam=True)),
        ("On te dit vingt et un jours.", N(21, fmt="{v}", top="ON TE DIT", bottom="JOURS", ck="g", size=380)),
        ("C'est un mythe.", L(("C'EST UN", 130, "w"), ("MYTHE", 290, "r"), slam=True, gl=True)),
        ("Selon une étude, c'est plutôt soixante-six jours en moyenne.",
         dict(kind="ring", f0=0.0, f1=0.66, v0=0, v1=66, fmt="{v}", sub="JOURS", top="EN MOYENNE",
              foot="Étude UCL (Lally et al., 2009) : varie selon les personnes", slam=True)),
        ("Plus de deux mois.", L(("PLUS DE", 110, "w"), ("2 MOIS", 290, "b"))),
        ("Donc si tu abandonnes au bout de deux semaines, c'est normal.",
         dict(kind="dots", total=66, cols=11, sp=86, s0=66, s1=66, l0=0, l1=14, top="14 JOURS", bottom="C'EST NORMAL",
              bck="b")),
        ("Ce n'est pas un échec.", L(("CE N'EST PAS", 120, "w"), ("UN ÉCHEC", 220, "r"), gl=True)),
        ("C'est le milieu du chemin.", L(("C'EST LE MILIEU", 100, "w"), ("DU CHEMIN", 200, "a"))),
        ("Tiens bon soixante-six jours.",
         dict(kind="dots", total=66, cols=11, sp=86, s0=66, s1=66, l0=14, l1=66, top="TIENS BON", bottom="66 JOURS",
              bck="b", mark=65, slam=True)),
        ("Après, ça devient automatique.", L(("APRÈS,", 130, "w"), ("C'EST AUTOMATIQUE", 120, "b"))),
        ("Ne lâche pas trop tôt.", L(("NE LÂCHE PAS", 140, "w"), ("TROP TÔT", 230, "a"), slam=True)),
    ]))

# ------------------------------------------------------------------ 7. La règle des 24 h
VIDEOS.append(dict(
    id=7, title="La règle des 24 h", when="2026-12-12T20:30:00", ca=RD, cb=GR, turn=3,
    caption="Avant d'acheter sur un coup de tête : attends 24 h ⏱️ #argent #économies #budget #astuces #financepersonnelle — Conseils généraux, pas un avis financier.",
    phrases=[
        ("Tu veux acheter un truc sur un coup de tête ?",
         L(("TU VEUX ACHETER", 100, "w"), ("SUR UN", 100, "w"), ("COUP DE TÊTE ?", 170, "a"), instant=True, slam=True)),
        ("Attends vingt-quatre heures.",
         dict(kind="ring", f0=0.0, f1=0.5, v0=0, v1=12, fmt="{v} H", top="ATTENDS", gl=True)),
        ("Seulement vingt-quatre heures.",
         dict(kind="ring", f0=0.5, f1=1.0, v0=12, v1=24, fmt="{v} H", top="SEULEMENT", slam=True)),
        ("Le lendemain, l'envie a souvent disparu.",
         L(("LE LENDEMAIN,", 100, "w"), ("L'ENVIE A", 110, "w"), ("DISPARU", 230, "b"))),
        ("Et ton argent est toujours là.", L(("TON ARGENT", 140, "w"), ("EST TOUJOURS LÀ", 120, "b"))),
        ("Si tu y penses encore, achète-le.",
         L(("TU Y PENSES", 110, "w"), ("ENCORE ?", 190, "w"), ("ACHÈTE-LE", 170, "a"))),
        ("Au moins, ce sera un vrai choix.", L(("UN VRAI", 130, "w"), ("CHOIX", 280, "b"), slam=True)),
        ("Pas une impulsion.", L(("PAS UNE", 130, "w"), ("IMPULSION", 190, "r"), gl=True)),
        ("Cette simple règle peut t'éviter bien des regrets.",
         L(("CETTE RÈGLE", 110, "w"), ("ÉVITE DES", 110, "w"), ("REGRETS", 230, "b"))),
        ("Teste-la cette semaine.", L(("TESTE-LA", 200, "w"), ("CETTE SEMAINE", 120, "a"))),
        ("Vingt-quatre heures.",
         L(("24 H", 450, "a"), ("D'ATTENTE", 140, "w"), foot="Conseils généraux, pas un avis financier.", slam=True)),
    ]))


# sujet / type d'accroche (pour le bilan hebdomadaire)
_META = {1: ("motivation", "et-si"), 2: ("argent", "combien"), 3: ("motivation", "reproche"),
         4: ("motivation", "reproche"), 5: ("argent", "reproche"), 6: ("motivation", "combien"),
         7: ("argent", "reproche")}
for _v in VIDEOS:
    _v["sujet"], _v["hook"] = _META[_v["id"]]
