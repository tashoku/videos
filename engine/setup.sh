#!/bin/bash
# Prepare une session vide : dependances Python, ffmpeg, modele de reconnaissance vocale. A lancer une fois par session.
set -e
cd "$(dirname "$0")/.."
python3 - <<'PY'
import importlib.util, subprocess, sys
need = {"numpy": "numpy", "scipy": "scipy", "soundfile": "soundfile", "PIL": "pillow", "sherpa_onnx": "sherpa-onnx"}
miss = [p for m, p in need.items() if importlib.util.find_spec(m) is None]
if miss:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", *miss], check=True)
print("python ok")
PY
which ffmpeg >/dev/null || { echo "ffmpeg manquant"; exit 1; }
python3 -c "import sys; sys.path.insert(0,'engine'); import align; align.ensure_model(); print('modele ok')"
