"""Generateur de videos pilotees par la voix.
Usage (depuis la racine du depot) :
  python3 engine/gen.py lot_AAAA-MM-JJ/lot.py N voix.mp3   -> lot_AAAA-MM-JJ/N.mp4 (video finale, N = 1..7)
  python3 engine/gen.py lot_AAAA-MM-JJ/lot.py N --mock     -> memes calculs avec des durees simulees (sans voix) : video muette
  python3 engine/gen.py lot_AAAA-MM-JJ/lot.py N --sheet fichier.png cards   -> planche d'apercu (une image par carte)
Principe : la voix est decoupee en phrases (reconnaissance), les silences sont resserres, et chaque phrase
declenche sa carte d'animation. La video dure donc exactement le temps de la voix (environ 20 a 25 s)."""
import importlib.util, math, os, shutil, subprocess, sys
import numpy as np
import soundfile as sf
from scipy.signal import butter, lfilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import engine as E
from engine import sc, clamp, eio, eo3, txt, POP, WHITE, GREY
import cards

SR = 44100
OUT = os.environ.get("NV_OUT", "/tmp/nv_out")
GAP = 0.17          # silence conserve entre deux phrases (s)
LEAD = 0.10         # silence avant la premiere phrase
TAIL = 0.9          # temps de maintien apres la derniere phrase


def theme(V):
    return {"a": V["ca"], "b": V["cb"]}


def mock_segments(V):
    segs, t = [], 0.1
    for text, _ in V["phrases"]:
        dur = 0.35 + 0.062 * len(text)
        segs.append((t, t + dur))
        t += dur + 0.45
    return segs


def timeline(V, segs):
    starts, durs = [], []
    t = LEAD
    for i, (s, e) in enumerate(segs):
        starts.append(t)
        durs.append(e - s)
        gap = V["phrases"][i][1].get("gap", GAP)
        t += (e - s) + gap
    total = starts[-1] + durs[-1] + TAIL
    return starts, durs, total


def build_spec(V, starts, total):
    th = theme(V)
    ph = V["phrases"]
    n = len(ph)
    t0s = [0.0] + [max(0.0, starts[i] - 0.07) for i in range(1, n)]
    t1s = t0s[1:] + [total + 1.0]
    scenes, slams, glitch = [], [], []
    for i, (text, c) in enumerate(ph):
        a, b = t0s[i], t1s[i]
        fn_card = cards.KINDS[c["kind"]]

        def fn(d, t, a=a, b=b, c=c, fn_card=fn_card):
            u = t - a
            fn_card(d, u, b - a, c, th)
            # barre de progression en haut
            frac = clamp(t / total)
            d.rounded_rectangle([90, 168, 990, 180], radius=6, fill=sc((34, 42, 66)))
            if frac > 0.004:
                d.rounded_rectangle([90, 168, 90 + 900 * frac, 180], radius=6, fill=sc(th["a"]))

        scenes.append((a, b, fn))
        if c.get("slam"):
            slams.append(a + 0.03)
        if c.get("gl") or i == 0:
            glitch.append((a, a + (0.5 if i == 0 else 0.10)))
    tm = t0s[V["turn"]]
    return {
        "scenes": scenes, "slams": slams, "glitch": glitch, "ca": V["ca"], "cb": V["cb"], "pa": V["ca"], "pb": V["cb"],
        "mix": lambda t: eio((t - tm) / 0.6), "fade": 0.05,
    }, t0s


def make_music(V, total, t0s, path):
    import music as M
    m = M.Mus(seed=V.get("seed", 30 + V["id"]))
    sets = [
        ([65.41, 55.0, 43.65, 49.0], [[261.63, 329.63, 392, 523.25], [220, 261.63, 329.63, 440],
                                      [174.61, 220, 261.63, 349.23], [196, 246.94, 293.66, 392]]),
        ([55.0, 43.65, 65.41, 49.0], [[220, 261.63, 329.63, 440], [174.61, 220, 261.63, 349.23],
                                      [261.63, 329.63, 392, 523.25], [196, 246.94, 293.66, 392]]),
    ]
    roots, chords = sets[V["id"] % 2]
    m.place(m.boom(), 0.0, 0.9)
    m.groove(roots, chords, t0=0.5, t1=min(28.0, total - 0.3), clap_from=2.0, arp_from=1.0)
    hits = [t0s[V["turn"]], t0s[-1]]
    m.impacts([h for h in hits if 1.0 < h < 28.5])
    for i, (text, c) in enumerate(V["phrases"]):
        if c["kind"] == "num" and t0s[i] + 0.9 < 29:
            m.place(m.ching(), t0s[i] + 0.8, 0.6)
    m.master(path)
    x, sr = sf.read(path, dtype="float32")
    x = x[:int(total * sr)]
    nf = int(0.25 * sr)
    x[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return x


def mix_voice(V, x, sr, segs, starts, total, music):
    from make_final import compress
    n = int(total * SR)
    dry = np.zeros(n, np.float32)
    for (s, e), st in zip(segs, starts):
        a = int(max(0, s - 0.04) * sr)
        b = int(min(len(x) / sr, e + 0.07) * sr)
        y = x[a:b].copy()
        y *= 0.20 / (np.sqrt(np.mean(y ** 2)) + 1e-9)
        fd = int(0.012 * sr)
        y[:fd] *= np.linspace(0, 1, fd)
        y[-fd:] *= np.linspace(1, 0, fd)
        i0 = int(round((st - 0.04) * SR))
        k = min(len(y), n - i0)
        if k > 0:
            dry[i0:i0 + k] += y[:k]
    bb, aa = butter(2, 70 / (SR / 2), "high")
    dry = compress(lfilter(bb, aa, dry).astype(np.float32))
    mus = np.zeros((n, 2), np.float32)
    mm = music[:n]
    mus[:len(mm)] = mm
    env = np.convolve(np.abs(dry), np.ones(int(0.03 * SR)) / int(0.03 * SR), mode="same")
    env = np.clip(env / 0.25, 0, 1)
    sm = np.zeros_like(env)
    att, rel = math.exp(-1 / (0.02 * SR)), math.exp(-1 / (0.30 * SR))
    cur = 0.0
    for i in range(n):
        e = env[i]
        cur = e + (cur - e) * (att if e > cur else rel)
        sm[i] = cur
    mix = mus * (1.0 - 0.66 * sm)[:, None] * 0.9 + dry[:, None]
    nf = int(0.15 * SR)
    mix[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return mix.astype(np.float32)


def load_lot(path):
    spec = importlib.util.spec_from_file_location("lot_def", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.VIDEOS


def main():
    lotfile = os.path.abspath(sys.argv[1])
    del sys.argv[1]
    n = int(sys.argv[1])
    V = load_lot(lotfile)[n - 1]
    mode = sys.argv[2]
    os.makedirs(OUT, exist_ok=True)
    if mode in ("--mock", "--sheet"):
        segs = mock_segments(V)
        x = None
    else:
        import align
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mode, "-ar", str(SR), "-ac", "1", "/tmp/_gen_voice.wav"],
                       check=True)
        x, sr = sf.read("/tmp/_gen_voice.wav", dtype="float32")
        segs, cost = align.segment_asr(x, sr, [t for t, _ in V["phrases"]], verbose=False)
        print(f"alignement : cout moyen {cost:.2f} ({len(segs)} phrases)")
    starts, durs, total = timeline(V, segs)
    spec, t0s = build_spec(V, starts, total)
    print(f"video {n} « {V['title']} » : {total:.1f} s, cartes aux temps", [round(t, 1) for t in t0s])
    E.DUR = total
    E.setup(spec)
    if mode == "--sheet":
        if sys.argv[4] == "cards":
            ends = t0s[1:] + [total]
            times = [a + min(1.1, 0.75 * (b - a)) for a, b in zip(t0s, ends)]
        else:
            times = [float(v) for v in sys.argv[4:]]
        E.sheet(sys.argv[3], times)
        return
    silent = f"{OUT}/lot{n}_video.mp4"
    E.render_video(silent)
    if mode == "--mock":
        return
    music = make_music(V, total, t0s, f"{OUT}/lot{n}_music.wav")
    mix = mix_voice(V, x, SR, segs, starts, total, music)
    mixp = f"{OUT}/lot{n}_mix.wav"
    sf.write(mixp, mix, SR, subtype="FLOAT")
    from finalize import finalize
    final = f"{OUT}/lot{n}_final.mp4"
    finalize(mixp, silent, final)
    dest = os.path.join(os.path.dirname(lotfile), f"{n}.mp4")
    shutil.copy(final, dest)
    print("VIDEO", dest)


if __name__ == "__main__":
    main()
