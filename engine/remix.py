"""Remixe une video DEJA rendue avec un morceau du commerce a la place de la musique synthetique.
Usage :
  python3 engine/remix.py lot.py N voix.mp3 video_muette.mp4 morceau.wav DEBUT_S sortie.mp4 
- lot.py / N : le lot et le numero de la video (pour retrouver le texte des phrases)
- voix.mp3 : la voix ElevenLabs d'origine (meme timeline que la video : aucune image n'est re-rendue)
- video_muette.mp4 : la video sans son (ou toute video finale : seule l'image est reprise)
- morceau.wav : le morceau complet (44,1 kHz) ; DEBUT_S : seconde du morceau ou commence le passage
La musique du morceau passe sous la voix avec la meme baisse automatique (sidechain) que la musique synthetique."""
import os, subprocess, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen  # noqa: E402
import align  # noqa: E402
from finalize import finalize, run  # noqa: E402

SR = gen.SR
LUFS = -11.8   # reglage « plus fort » valide par l'utilisateur le 11/12/2026 (voix a ~ -15,5 dB, musique bien presente)


def passage(track, start, total, gain, path):
    """Decoupe le passage (leger creux dans les mediums pour garder la voix lisible), fondu court au debut, fondu a la fin."""
    af = os.environ.get("REMIX_EQ", "equalizer=f=2200:t=q:w=0.6:g=-4.5,equalizer=f=450:t=q:w=1:g=-2")
    pre = 0.010
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start - pre:.4f}", "-t", f"{total + pre + 0.05:.3f}",
         "-i", track, "-af", af, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_f32le", path])
    x, sr = sf.read(path, dtype="float32")
    x = x[int(pre * sr):]                     # le premier kick tombe pile sur la premiere image
    x = x[:int(total * sr)] * gain
    fi = int(0.004 * sr)
    x[:fi] *= np.linspace(0, 1, fi)[:, None]
    nf = int(0.7 * sr)
    x[-nf:] *= (np.linspace(1, 0, nf) ** 1.5)[:, None]
    return x


def duck_env(dry):
    """Enveloppe de la voix (0 a 1), meme reglage que gen.mix_voice : attaque 20 ms, relachement 300 ms."""
    import math
    from scipy.signal import lfilter
    n = len(dry)
    env = np.convolve(np.abs(dry), np.ones(int(0.03 * SR)) / int(0.03 * SR), mode="same")
    env = np.clip(env / 0.25, 0, 1)
    sm = np.zeros_like(env)
    att, rel = math.exp(-1 / (0.02 * SR)), math.exp(-1 / (0.30 * SR))
    cur = 0.0
    for i in range(n):
        e = env[i]
        cur = e + (cur - e) * (att if e > cur else rel)
        sm[i] = cur
    return sm


def bands(x, f1=110, f2=5000):
    """Trois bandes qui se recomposent exactement : graves (kick, basse), mediums (la ou parle la voix), aigus (hi-hats)."""
    from scipy.signal import butter, sosfiltfilt
    lo = sosfiltfilt(butter(4, f1 / (SR / 2), "low", output="sos"), x, axis=0).astype(np.float32)
    hi = sosfiltfilt(butter(2, f2 / (SR / 2), "high", output="sos"), x, axis=0).astype(np.float32)
    return lo, (x - lo - hi).astype(np.float32), hi


def mix_bands(dry, music, sm, g=(0.86, 0.29, 0.24), d=(0.20, 0.93, 0.60)):
    """Graves presque pas baisses sous la voix (le kick reste bien la), mediums fortement baisses (la voix passe),
    aigus un peu baisses (les hi-hats donnent de l'air sans masquer les voyelles)."""
    n = len(dry)
    m = np.zeros((n, 2), np.float32)
    k = min(n, len(music)); m[:k] = music[:k]
    lo, mid, hi = bands(m)
    out = sum(b * (gi * (1 - di * sm))[:, None] for b, gi, di in zip((lo, mid, hi), g, d))
    mix = out + dry[:, None]
    nf = int(0.15 * SR)
    mix[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return mix.astype(np.float32), out


def main():
    lotfile, n, voice, silent, track, start, out = (os.path.abspath(sys.argv[1]), int(sys.argv[2]), sys.argv[3],
                                                    sys.argv[4], sys.argv[5], float(sys.argv[6]), sys.argv[7])
    V = gen.load_lot(lotfile)[n - 1]
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-ar", str(SR), "-ac", "1", "/tmp/_gen_voice.wav"])
    x, sr = sf.read("/tmp/_gen_voice.wav", dtype="float32")
    segs, cost = align.segment_asr(x, sr, [t for t, _ in V["phrases"]], verbose=False)
    print(f"alignement : cout moyen {cost:.2f} ({len(segs)} phrases)")
    starts, durs, total = gen.timeline(V, segs)
    print(f"video {n} « {V['title']} » : {total:.2f} s")
    music = passage(track, start, total, 1.0, "/tmp/_remix_music.wav")
    dry = gen.mix_voice(V, x, sr, segs, starts, total, np.zeros_like(music))[:, 0]
    g = tuple(float(v) for v in os.environ.get("REMIX_G", "").split(",")) if os.environ.get("REMIX_G") else None
    mix, _ = mix_bands(dry, music, duck_env(dry), *([g] if g else []))
    mixp = "/tmp/_remix_mix.wav"
    sf.write(mixp, mix, SR, subtype="FLOAT")
    finalize(mixp, silent, out, target=float(os.environ.get("REMIX_LUFS", LUFS)))
    print("VIDEO", out)


if __name__ == "__main__":
    main()
