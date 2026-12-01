"""Usage : python3 make_final.py v1 voix.mp3 [sortie.mp4]
Decoupe la voix ElevenLabs en phrases, les cale sur la timeline de la video, mixe avec la musique
(sans distorsion), regle le niveau a -14 LUFS et ecrit la video finale."""
import importlib, itertools, math, subprocess, sys
import numpy as np
import soundfile as sf
from scipy.signal import butter, lfilter

sys.path.insert(0, "/home/claude")
sys.path.insert(0, "/home/claude/nv")
from finalize import finalize

SR = 44100
N = int(30.0 * SR)


def compress(x, thr=0.30, ratio=2.5, att=0.005, rel=0.12):
    env = np.abs(x)
    out = np.zeros_like(env)
    ca = math.exp(-1 / (att * SR))
    cr = math.exp(-1 / (rel * SR))
    cur = 0.0
    for i in range(len(env)):
        e = env[i]
        cur = e + (cur - e) * (ca if e > cur else cr)
        out[i] = cur
    gain = np.where(out > thr, (thr / np.maximum(out, 1e-9)) ** (1 - 1 / ratio), 1.0)
    return (x * gain).astype(np.float32)


def tempo(y, f):
    sf.write("/tmp/_m_in.wav", y, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/_m_in.wav",
                    "-filter:a", f"atempo={f:.4f}", "/tmp/_m_out.wav"], check=True)
    z, _ = sf.read("/tmp/_m_out.wav", dtype="float32")
    return z


def segment(x, sr, CH):
    NEED = len(CH) - 1
    hop = int(0.01 * sr)
    n = len(x) // hop
    db = 20 * np.log10(np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)]) + 1e-9)
    voiced = db > db.max() - 38
    first = int(np.argmax(voiced))
    last = n - int(np.argmax(voiced[::-1]))
    gaps = []
    i = first
    while i < last:
        if not voiced[i]:
            j = i
            while j < last and not voiced[j]:
                j += 1
            if (j - i) >= 8:
                gaps.append((i * 0.01, j * 0.01, float(db[i:j].min())))
            i = j
        else:
            i += 1
    print(f"parole de {first * 0.01:.2f}s a {last * 0.01:.2f}s, {len(gaps)} silences")
    if len(gaps) < NEED:
        sys.exit(f"ERREUR : {len(gaps)} silences trouves, {NEED} necessaires. Mets une ligne vide entre chaque phrase dans ElevenLabs.")
    cands = gaps
    if len(cands) > 18:
        cands = sorted(gaps, key=lambda g: -(g[1] - g[0]))[:18]
        cands.sort()
    sp0, sp1 = first * 0.01, last * 0.01
    best = None
    A = np.vstack([CH, np.ones(len(CH))]).T
    for comb in itertools.combinations(range(len(cands)), NEED):
        sel = [cands[k] for k in comb]
        b = [sp0] + [(g[0] + g[1]) / 2 for g in sel] + [sp1]
        dd = np.diff(b)
        coef, _, _, _ = np.linalg.lstsq(A, dd, rcond=None)
        err = float(np.sum((A @ coef - dd) ** 2)) - 0.02 * sum(g[1] - g[0] for g in sel) - 0.15 * sum(1 for g in sel if g[2] < -75)
        if best is None or err < best[0]:
            best = (err, b)
    b = best[1]
    segs = []
    for i in range(len(CH)):
        sl = voiced[int(b[i] * 100):int(b[i + 1] * 100)]
        s = b[i] + np.argmax(sl) * 0.01
        t = b[i + 1] - np.argmax(sl[::-1]) * 0.01
        segs.append((float(s), float(t)))
    return segs


def main(name, src, out=None):
    mod = importlib.import_module(name)
    VO = mod.VO
    out = out or f"/home/claude/nv/out/{name}_final.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ar", str(SR), "-ac", "1", "/tmp/_voice_raw.wav"], check=True)
    x, sr = sf.read("/tmp/_voice_raw.wav", dtype="float32")
    print(f"voix : {len(x) / sr:.1f} s")
    try:
        import align
        segs, cost = align.segment_asr(x, sr, [t for t, _, _ in VO], verbose=False)
        print(f"alignement par reconnaissance : cout moyen {cost:.2f}")
    except Exception as e:
        print("alignement par reconnaissance indisponible (", e, ") -> silences seuls")
        segs = segment(x, sr, [len(t) for t, _, _ in VO])
    dry = np.zeros(N, np.float32)
    for i, ((s, t), (txt_, t0, tmax)) in enumerate(zip(segs, VO)):
        a = int(max(0, s - 0.04) * SR)
        b = int(min(len(x) / SR, t + 0.07) * SR)
        y = x[a:b].copy()
        dur = t - s
        room = tmax - t0
        f = 1.0
        if dur > room:
            f = min(1.25, dur / room * 1.01)
            y = tempo(y, f)
        y *= 0.20 / (np.sqrt(np.mean(y ** 2)) + 1e-9)
        fd = int(0.012 * SR)
        y[:fd] *= np.linspace(0, 1, fd)
        y[-fd:] *= np.linspace(1, 0, fd)
        st = int(round((t0 - 0.03) * SR))
        n = min(len(y), N - st)
        dry[st:st + n] += y[:n]
        flag = "  <-- trop long, accelere" if f > 1.0 else ""
        print(f"phrase {i + 1:2d}: {t0:5.2f}s -> {t0 + dur / f:5.2f}s (limite {tmax:.2f}s) x{f:.2f}{flag}")
    bb, aa = butter(2, 70 / (SR / 2), "high")
    dry = compress(lfilter(bb, aa, dry).astype(np.float32))
    mus, msr = sf.read(f"/home/claude/nv/out/{name}_music.wav", dtype="float32")
    env = np.convolve(np.abs(dry), np.ones(int(0.03 * SR)) / int(0.03 * SR), mode="same")
    env = np.clip(env / 0.25, 0, 1)
    sm = np.zeros_like(env)
    att, rel = math.exp(-1 / (0.02 * SR)), math.exp(-1 / (0.30 * SR))
    cur = 0.0
    for i in range(N):
        e = env[i]
        cur = e + (cur - e) * (att if e > cur else rel)
        sm[i] = cur
    mix = mus * (1.0 - 0.66 * sm)[:, None] * 0.9 + dry[:, None]
    nf = int(0.12 * SR)
    mix[-nf:] *= np.linspace(1, 0, nf)[:, None]
    mixp = f"/home/claude/nv/out/{name}_mix.wav"
    sf.write(mixp, mix.astype(np.float32), SR, subtype="FLOAT")
    finalize(mixp, f"/home/claude/nv/out/{name}_video.mp4", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
