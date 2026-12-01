# Catalogue des cartes d'animation

Un fichier de lot (`lot_AAAA-MM-JJ/lot.py`) définit `VIDEOS`, une liste de 7 vidéos. Chaque vidéo :

```python
from lotkit import *            # couleurs CY MG VI RD AM GR BL GD + raccourcis L() et N()

VIDEOS = [dict(
    id=1, title="Le 1 %", when="2026-12-13T18:00:00",   # heure de publication (Europe/Paris)
    ca=CY, cb=MG,               # deux couleurs néon : a = accent principal, b = accent secondaire
    turn=5,                     # index de la phrase où la couleur de fond bascule de a vers b
    caption="… #hashtags",      # légende TikTok (voir ROUTINE.md pour les règles)
    sujet="motivation", hook="et-si",      # pour le bilan : sujet et type d'accroche
    seed=131,                   # facultatif : graine de la musique (changer chaque semaine)
    phrases=[ ("texte lu par la voix", carte), ... ],
)]
```

**Les textes des phrases sont ceux lus par la voix, mot pour mot** (la voix est découpée en phrases par reconnaissance vocale
puis alignée sur ces textes). Écrire les nombres en toutes lettres dans le texte lu (« cinquante euros », « un pour cent »),
et en chiffres sur la carte. 11 à 12 phrases courtes, 55 à 70 mots, soit 20 à 25 s de voix. Une carte par phrase, donc un
changement visuel toutes les 2 à 3 s. La phrase 1 est l'accroche : carte `L(..., instant=True, slam=True)`, visible dès la première image.

Options communes à toutes les cartes : `slam=True` (coup de basse + secousse au début de la carte), `gl=True` (petit glitch),
`gap=0.3` (pause conservée après la phrase, 0,17 s par défaut), `foot="…"` (petite mention grise en bas, utile pour les sources et avertissements).
Couleurs de texte : `"a"`, `"b"` (accents), `"w"` blanc, `"g"` gris, `"r"` rouge, `"k"` vert.

| kind | rôle | paramètres principaux |
|---|---|---|
| `lines` | 1 à 4 lignes de texte qui apparaissent l'une après l'autre | `L(("TEXTE", taille, "couleur"), …, instant=False, y=880, foot=…)` — tailles utiles : 90 à 130 pour le texte courant, 190 à 430 pour un mot-choc |
| `num` | nombre qui monte | `N(valeur, v0=0, fmt="{v} €", top="…", bottom="…", ck="a", size=300, dec=0, foot=…)` |
| `chips` | pastilles empilées (liste) | `items=[("TEXTE","couleur"),…], w=760, h=110, size=46, cols=1, pitch=…, top="…", bottom="…", mode="strike_late"` (barre les pastilles rouges) |
| `dots` | grille de points qui s'allument | `total, cols, sp` (espacement), `s0/s1` (points affichés au début/à la fin), `l0/l1` (points allumés), `mark=index`, `pulse=True`, `top`, `bottom`, `bck` |
| `blocks` | 168 blocs (heures d'une semaine) en 12 colonnes | `segs=[(nombre, "couleur"),…]` (le dernier segment grandit ; "x" = gris foncé), `full=False` (apparition progressive), `pulse`, `top`, `bottom`, `bck`, `tck` |
| `curve` | courbe 1,01^t (dir="up") ou 0,99^t (dir="down") sur 365 jours | `label`, `p0`, `p1` (portion tracée), `num="× {v}"`, `size`, `foot` |
| `ring` | anneau de progression | `f0, f1` (fraction), `v0, v1, fmt="{v}"` (nombre au centre), `sub`, `top`, `bottom`, `foot` |
| `phone` | téléphone avec un symbole | `top`, `text="?"` |
| `split` | barre « paie » coupée en épargne / dépenses | `f` (part d'épargne), `top`, `bottom` |
| `growth` | 10 barres d'épargne qui montent (6 000 € avec 50 €/mois) | `top`, `foot` |

Exemples complets : `lot_2026-12-06/lot.py`. Un nouveau type de carte s'ajoute dans `engine/cards.py` (une fonction
`c_xxx(d, u, D, c, th)` + une entrée dans `KINDS`) : u = temps écoulé dans la carte, D = durée de la carte, c = paramètres, th = couleurs.

Aperçu sans voix : `python3 engine/gen.py lot_X/lot.py N --sheet apercu.png cards` (une image par carte, à regarder avant de rendre :
texte qui déborde, chevauchements). `--mock` rend une vidéo muette de test.
