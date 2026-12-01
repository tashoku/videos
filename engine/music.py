import math
import numpy as np
import soundfile as sf
from scipy.signal import lfilter, butter

SR = 44100
DUR = 30.0
N = int(DUR * SR)


class Mus:
    def __init__(self, seed=11):
        self.rng = np.random.default_rng(seed)
        self.L = np.zeros(N, np.float32)
        self.R = np.zeros(N, np.float32)

    # ---- outils
    def tt(self, d):
        return np.arange(int(d * SR), dtype=np.float64) / SR

    def lp(self, x, fc):
        b, a = butter(2, fc / (SR / 2))
        return lfilter(b, a, x)

    def hp(self, x, fc):
        b, a = butter(2, fc / (SR / 2), "high")
        return lfilter(b, a, x)

    def place(self, sig, t0, g=1.0, pan=0.0):
        i = int(round(t0 * SR))
        if i < 0 or i >= N:
            return
        n = min(len(sig), N - i)
        gl = g * math.cos((pan + 1) * math.pi / 4) * 1.41
        gr = g * math.sin((pan + 1) * math.pi / 4) * 1.41
        self.L[i:i + n] += (sig[:n] * gl).astype(np.float32)
        self.R[i:i + n] += (sig[:n] * gr).astype(np.float32)

    # ---- instruments (déjà adoucis)
    def kick(self):
        t = self.tt(0.32)
        f = 48 + 120 * np.exp(-t * 30)
        ph = 2 * np.pi * np.cumsum(f) / SR
        return np.sin(ph) * np.exp(-t * 8) * (1 - np.exp(-t * 800)) * 0.75

    def hat(self, d=0.07):
        t = self.tt(d)
        return self.lp(self.hp(self.rng.standard_normal(len(t)), 7000) * np.exp(-t * 60) * 0.5, 9000) * 0.5

    def clap(self):
        t = self.tt(0.18)
        n = self.rng.standard_normal(len(t))
        return self.lp(self.hp(self.lp(n, 6500), 900) * np.exp(-t * 26), 5000) * 0.55

    def boom(self, d=1.8):
        t = self.tt(d)
        f = 36 + 70 * np.exp(-t * 9)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(ph) * np.exp(-t * 2.0)
        n = self.lp(self.rng.standard_normal(len(t)), 2500) * np.exp(-t * 10) * 0.8
        return self.lp(s + n, 1500) * 0.6

    def blip(self, f=880, d=0.12):
        t = self.tt(d)
        return self.lp(np.sin(2 * np.pi * f * t) * np.exp(-t * 30), 4000) * 0.8

    def pluck(self, f, d=0.5):
        t = self.tt(d)
        s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 10)
        return self.lp(s * np.exp(-t * 6.5) * (1 - np.exp(-t * 900)) * 0.7, 4500) * 0.7

    def ching(self):
        t = self.tt(1.1)
        s = (np.sin(2 * np.pi * 1318.5 * t) * np.exp(-t * 4.5)
             + 0.7 * np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 5.5)
             + 0.4 * np.sin(2 * np.pi * 2637 * t) * np.exp(-t * 8))
        return self.lp(s * (1 - np.exp(-t * 900)) * 0.7, 6000) * 0.6

    def tick(self):
        t = self.tt(0.03)
        return self.lp(self.hp(self.rng.standard_normal(len(t)), 3000) * np.exp(-t * 300), 6000) * 0.5

    def sweep_down(self, d, f0, f1):
        t = self.tt(d)
        f = f0 * (f1 / f0) ** (t / d)
        ph = 2 * np.pi * np.cumsum(f) / SR
        return self.lp(np.sin(ph) * (1 - t / d) ** 1.5, 3000) * 0.8

    def riser(self, d):
        t = self.tt(d)
        x = t / d
        f = 180 * (2600 / 180) ** x
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(ph) * x ** 2 * 0.6
        n = self.hp(self.rng.standard_normal(len(t)), 1500) * x ** 3 * 0.5
        return self.lp(s + n, 6000) * 0.55

    def pad(self, freqs, d):
        t = self.tt(d)
        s = sum(np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * f * 1.004 * t) for f in freqs) / (2 * len(freqs))
        env = np.minimum(t / 0.6, 1) * np.clip((d - t) / 0.8, 0, 1)
        return self.lp(s, 2200) * env * 0.9

    def bass(self, f, d=0.45):
        t = self.tt(d)
        return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5) * (1 - np.exp(-t * 600)) * 0.85

    # ---- groove commun
    def groove(self, roots, chords, t0=1.0, t1=28.0, clap_from=3.6, arp_from=1.75, arp_gain=0.22,
               hat8=True, bass_gain=0.45, kick_gain=0.8):
        arp = [0, 1, 2, 3, 2, 3, 1, 2]
        k = int(round(t0 / 0.5))
        while k * 0.5 < t1:
            t = k * 0.5
            bar = int(t / 2.0) % 4
            self.place(self.kick(), t, kick_gain)
            self.place(self.hat(), t + 0.25, 0.35)
            self.place(self.bass(roots[bar]), t, bass_gain)
            if t >= clap_from:
                if k % 2 == 1:
                    self.place(self.clap(), t, 0.5)
                if hat8:
                    self.place(self.hat(0.05), t + 0.125, 0.2)
                    self.place(self.hat(0.05), t + 0.375, 0.2)
            k += 1
        t = arp_from
        while t < t1:
            bar = int(t / 2.0) % 4
            idx = arp[int(round((t % 2.0) / 0.25)) % 8]
            self.place(self.pluck(chords[bar][idx]), t, arp_gain, pan=0.3 if idx % 2 else -0.3)
            t += 0.25

    def impacts(self, times, rise=0.8):
        for ts in times:
            self.place(self.riser(rise), ts - rise, 0.6)
            self.place(self.boom(1.4), ts, 0.85)

    def master(self, out):
        x = np.stack([self.L, self.R], 1)
        b, a = butter(2, 14000 / (SR / 2))
        x = np.stack([lfilter(b, a, x[:, 0]), lfilter(b, a, x[:, 1])], 1)
        fade = np.ones(N, np.float32)
        nf = int(0.12 * SR)
        fade[-nf:] = np.linspace(1, 0, nf)
        x = x * fade[:, None]
        x = x / np.sqrt(np.mean(x ** 2)) * 0.17
        sf.write(out, x.astype(np.float32), SR, subtype="FLOAT")
        mono = x.mean(1)
        print("RMS dB/s :", " ".join(f"{20 * math.log10(max(np.sqrt(np.mean(mono[s * SR:(s + 1) * SR] ** 2)), 1e-6)):.0f}" for s in range(30)))
        print("pic", round(float(np.max(np.abs(x))), 2), "->", out)
