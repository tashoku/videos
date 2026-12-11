# Moteur des vidéos TikTok LeRatDesBois

Pipeline : animation (engine.py, vN.py) -> musique (music.py) -> voix alignée par reconnaissance (align.py) -> mixage et niveau -14 LUFS (make_final.py, finalize.py) -> dépôt GitHub -> Metricool.

Reprise dans une nouvelle session :
1. `git clone https://github.com/tashoku/videos` puis copier `engine/*.py` dans /home/claude/nv (finalize.py dans /home/claude).
2. Modèle de reconnaissance (align.py) : télécharger https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.tar.bz2 dans /tmp/asr et décompresser ; `pip install sherpa-onnx soundfile scipy --break-system-packages`.
3. Mixer : `python3 make_final.py vN voix.mp3` (sortie out/vN_final.mp4), puis pousser dans ce dépôt et programmer via Metricool (blogId 8448287, TikTok). « Contenu généré par IA » toujours coché (isAigc true, confirmé le 11/12/2026). Musique de Dax J : `engine/render_dax.py` (voir ROUTINE.md).

Voix : ElevenLabs, voix Roger (id CwhRBWXzGAHq8TQ4Fs17), modèle eleven_v4, un script par vidéo, une ligne vide entre chaque phrase.
Le téléchargement des mp3 générés exige que le domaine elevenlabsusercontent.com soit autorisé dans l'environnement.
