"""Rend une video du lot avec le morceau de Dax J (« Speedball ») a la place de la musique synthetique.

Usage :
  python3 engine/render_dax.py lot_AAAA-MM-JJ/lot.py N voix.mp3 [extrait.mp3]

- extrait.mp3 (defaut /tmp/dax/extrait.mp3) : le fichier `dax_speedball_extrait.mp3` du Google Drive de l'utilisateur
  (38 s du morceau, de 238 s a 276 s ; le 2e drop commence a 2,056 s de l'extrait). Le morceau complet n'est JAMAIS dans le depot.
- Etape 1 : rend la video normale avec engine/gen.py (musique synthetique) -> lot/N.mp4.
- Etape 2 : si l'extrait existe, remixe la meme video (image identique, voix identique) avec le morceau (engine/remix.py,
  reglage « plus fort » valide par l'utilisateur) et remplace lot/N.mp4.
- Si l'extrait est absent ou si le remix echoue, la video a musique synthetique reste en place (code de sortie 0) et le message
  « SANS DAX » est affiche : le dire dans le resume final.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEBUT_EXTRAIT = 2.056   # seconde de l'extrait ou tombe le premier kick du 2e drop (240,056 s du morceau d'origine)


def duree(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def main():
    lotfile, n, voice = os.path.abspath(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    extrait = sys.argv[4] if len(sys.argv) > 4 else "/tmp/dax/extrait.mp3"
    out_dir = os.environ.get("NV_OUT", "/tmp/nv_out")
    env = dict(os.environ, NV_OUT=out_dir, PYTHONPATH=HERE)
    subprocess.run([sys.executable, os.path.join(HERE, "gen.py"), lotfile, str(n), voice], check=True, env=env)
    dest = os.path.join(os.path.dirname(lotfile), f"{n}.mp4")
    if not (os.path.isfile(extrait) and os.path.getsize(extrait) > 100_000):
        print(f"SANS DAX : extrait introuvable ({extrait}) ; video {n} gardee avec la musique synthetique")
        return
    silent = os.path.join(out_dir, f"lot{n}_video.mp4")
    tmp = os.path.join(out_dir, f"lot{n}_dax.mp4")
    r = subprocess.run([sys.executable, os.path.join(HERE, "remix.py"), lotfile, str(n), voice, silent, extrait,
                        str(DEBUT_EXTRAIT), tmp], env=env)
    if r.returncode != 0 or not os.path.isfile(tmp) or abs(duree(tmp) - duree(dest)) > 0.15:
        print(f"SANS DAX : remix en echec pour la video {n} ; musique synthetique gardee")
        return
    os.replace(tmp, dest)
    print(f"AVEC DAX : {dest}")


if __name__ == "__main__":
    main()
