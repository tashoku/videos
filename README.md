# Vidéos TikTok (animations néon 30 s + voix ElevenLabs)

- `ROUTINE.md` : la routine hebdomadaire automatique (bilan → scripts → voix → rendu → programmation Metricool).
- `CARDS.md` : comment écrire un lot de 7 vidéos (catalogue des cartes d'animation).
- `engine/` : le moteur (rendu image, musique, alignement de la voix par reconnaissance vocale, mixage −14 LUFS). `engine/setup.sh` prépare une session vide.
  `engine/v1.py` à `v5.py` et `make_final.py` : anciennes vidéos (v1 à v5, déjà publiées).
- `lot_AAAA-MM-JJ/` : un lot hebdomadaire (`lot.py` = scripts et cartes, `plan.md`, `bilan.md`, `1.mp4` à `7.mp4`).
- `stats/history.csv` : historique des statistiques par vidéo (alimente le bilan).
- `motivation.mp4`, `argent.mp4`, `video1.mp4` … `video5.mp4` : les premières vidéos publiées (anciennes URL, ne pas déplacer).

Commande de base : `python3 engine/gen.py lot_AAAA-MM-JJ/lot.py N voix.mp3`.
