import os, re, subprocess, sys
import numpy as np
import soundfile as sf


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("ERREUR", " ".join(cmd[:4]), r.stderr[-400:])
        sys.exit(1)
    return r


def measure(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    t = r.stderr
    summ = t[t.rfind("Summary:"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1))
    tp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ)
    return I, (float(tp.group(1)) if tp else None)


def finalize(mix_path, video_in, out_mp4, target=-14.0, limit=0.8):
    x, sr = sf.read(mix_path, dtype="float32")
    tin, tout = "/tmp/_fin_in.wav", "/tmp/_fin_out.wav"
    sf.write(tin, x, sr, subtype="FLOAT")
    I, _ = measure(tin)
    print(f"  mixage brut : {I:.1f} LUFS, pic {20 * np.log10(np.max(np.abs(x))):.1f} dBFS (avant limiteur)")
    gain_db = target - I
    for it in range(4):
        y = x * (10 ** (gain_db / 20))
        sf.write(tin, y, sr, subtype="FLOAT")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", tin, "-af",
             f"alimiter=limit={limit}:attack=5:release=80:level=0", "-c:a", "pcm_f32le", tout])
        I2, tp2 = measure(tout)
        print(f"  passe {it + 1} : gain {gain_db:+.1f} dB -> {I2:.1f} LUFS, crete {tp2} dBFS")
        if abs(I2 - target) < 0.3:
            break
        gain_db += target - I2
    tmp = out_mp4.replace(".mp4", ".tmp.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", video_in, "-i", tout, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", tmp])
    os.rename(tmp, out_mp4)
    I3, tp3 = measure(out_mp4)
    print(f"  fichier final {out_mp4} : {I3:.1f} LUFS, pic reel {tp3} dBTP")


if __name__ == "__main__":
    finalize(sys.argv[1], sys.argv[2], sys.argv[3])
