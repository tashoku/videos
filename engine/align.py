"""Alignement phrase <-> voix par reconnaissance (Whisper hors-ligne via sherpa-onnx) :
decoupe la voix en morceaux a chaque silence >= 0.2 s, transcrit chaque morceau,
puis range les morceaux dans les phrases du script (DP monotone sur la similarite de texte)."""
import difflib, re, unicodedata
import numpy as np

MD = "/tmp/asr/sherpa-onnx-whisper-base"
URL = "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.tar.bz2"
_rec = None


def ensure_model():
    """Telecharge le modele Whisper (depuis GitHub) s'il est absent."""
    import os, subprocess
    if os.path.exists(f"{MD}/base-tokens.txt"):
        return
    os.makedirs("/tmp/asr", exist_ok=True)
    subprocess.run(["curl", "-sL", "-o", "/tmp/asr/base.tar.bz2", URL], check=True)
    subprocess.run(["tar", "-xjf", "/tmp/asr/base.tar.bz2", "-C", "/tmp/asr"], check=True)


def _recognizer():
    global _rec
    if _rec is None:
        ensure_model()
        import sherpa_onnx
        _rec = sherpa_onnx.OfflineRecognizer.from_whisper(
            encoder=f"{MD}/base-encoder.int8.onnx", decoder=f"{MD}/base-decoder.int8.onnx",
            tokens=f"{MD}/base-tokens.txt", language="fr", task="transcribe", num_threads=4)
    return _rec


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("%", " pour cent ").replace("€", " euros ")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def transcribe(y, sr):
    r = _recognizer()
    st = r.create_stream()
    st.accept_waveform(sr, y.astype(np.float32))
    r.decode_stream(st)
    return st.result.text


def segment_asr(x, sr, texts, min_gap=0.20, verbose=True):
    """Essaie d'abord le silence minimal habituel (0,20 s) ; si la voix est plus serree (ton intense : phrases collees),
    recommence avec des silences plus courts, sans jamais regenerer la voix."""
    err = None
    for g in (min_gap, 0.14, 0.10, 0.07):
        if g > min_gap:
            continue
        try:
            return _segment_asr(x, sr, texts, g, verbose)
        except RuntimeError as e:
            err = e
            print(f"  alignement impossible avec des silences de {g:.2f} s : on essaie plus court")
    raise err


def _segment_asr(x, sr, texts, min_gap=0.20, verbose=True):
    hop = int(0.01 * sr)
    n = len(x) // hop
    db = 20 * np.log10(np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)]) + 1e-9)
    voiced = db > db.max() - 38
    first = int(np.argmax(voiced))
    last = n - int(np.argmax(voiced[::-1]))
    # morceaux = suites voisees separees par des silences >= min_gap
    chunks, i = [], first
    cs = first
    while i < last:
        if not voiced[i]:
            j = i
            while j < last and not voiced[j]:
                j += 1
            if (j - i) * 0.01 >= min_gap:
                chunks.append((cs, i))
                cs = j
            i = j
        else:
            i += 1
    chunks.append((cs, last))
    tr = []
    for a, b in chunks:
        a2, b2 = max(0, a * hop - int(0.1 * sr)), min(len(x), b * hop + int(0.1 * sr))
        t = transcribe(x[a2:b2], sr)
        tr.append(norm(t))
        if verbose:
            print(f"  morceau {a * .01:5.2f}-{b * .01:5.2f}s : {t.strip()}")
    m, n_p = len(chunks), len(texts)
    P = [norm(t) for t in texts]
    INF = 1e9
    # dp[i][k] = meilleur cout pour ranger les k premiers morceaux dans les i premieres phrases
    dp = np.full((n_p + 1, m + 1), INF)
    bk = {}
    dp[0][0] = 0
    for i in range(1, n_p + 1):
        for k in range(i, m + 1):
            for j in range(i - 1, k):
                if dp[i - 1][j] >= INF:
                    continue
                cand = " ".join(tr[j:k])
                sim = difflib.SequenceMatcher(None, cand, P[i - 1]).ratio()
                c = dp[i - 1][j] + (1 - sim)
                if c < dp[i][k]:
                    dp[i][k] = c
                    bk[(i, k)] = j
    if dp[n_p][m] >= INF:
        raise RuntimeError(f"alignement impossible : {m} morceaux pour {n_p} phrases")
    k, groups = m, []
    for i in range(n_p, 0, -1):
        j = bk[(i, k)]
        groups.append((j, k))
        k = j
    groups.reverse()
    segs, worst = [], 0
    for idx, (j, k) in enumerate(groups):
        s = chunks[j][0] * 0.01
        t = chunks[k - 1][1] * 0.01
        sim = difflib.SequenceMatcher(None, " ".join(tr[j:k]), P[idx]).ratio()
        worst = max(worst, 1 - sim)
        segs.append((float(s), float(t)))
        if verbose:
            print(f"  phrase {idx + 1:2d} <- morceaux {j}..{k - 1}  sim {sim:.2f}  {s:5.2f}-{t:5.2f}s")
    return segs, float(dp[n_p][m] / n_p)
