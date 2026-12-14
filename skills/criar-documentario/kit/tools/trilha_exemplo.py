"""Trilha original e SFX sintetizados para o Reel de Chicxulub (15,5 s): music.wav + sfx.wav (48 kHz mono)."""
import numpy as np, wave
from scipy.signal import butter, sosfilt

SR = 48000; DUR = 15.5; N = int(DUR * SR); t = np.arange(N) / SR
rng = np.random.default_rng(66)
def lp(x, f): return sosfilt(butter(4, f, "low", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def fade(x0, x1, a, b):  # rampa linear entre tempos a e b (s)
    return np.clip((t - a) / max(b - a, 1e-3), 0, 1) * (x1 - x0) + x0
def saw(f):
    ph = (f * t) % 1.0; return 2 * ph - 1
def pad(freqs, cut):
    x = sum(saw(f * (1 + d)) for f in freqs for d in (-0.003, 0.0, 0.004))
    return lp(x / (3 * len(freqs)), cut)
def write(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.89
    with wave.open(name, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())

# ---------- música: drone grave (ré menor) -> tensão -> acorde quente no final ----------
drone = pad([36.71, 73.42, 110.0], 420)                        # Ré1, Ré2, Lá2
tens = pad([77.78, 116.54], 600) * fade(0, 1, 3.2, 6) * fade(1, 0, 11.6, 12.4)  # Mib/Sib: dissonância no escuro
calor = pad([146.83, 185.0, 220.0, 293.66], 1400) * fade(0, 1, 12.0, 13.2)       # Ré maior: esperança
puls = np.sin(2 * np.pi * 55 * t) * np.exp(-((t % 1.0) / 0.25)) * fade(0.6, 0.0, 3.0, 4.0)  # pulso grave tipo coração
music = drone * fade(0.0, 1.0, 0, 1.5) * fade(1.0, 0.0, 14.6, 15.5) + 0.7 * tens + 0.9 * calor + 0.35 * puls
music *= fade(1.0, 0.0, 14.8, 15.5)

# ---------- SFX ----------
n = rng.standard_normal(N)
mar = bp(n, 200, 1200) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.18 * t) ** 2) * (t < 3.3) * 0.5                  # ondas
ronco = lp(n, 90) * fade(0, 1, 1.5, 3.1) * (t < 3.3) * 2.2                                                  # bola de fogo se aproximando
imp = lp(n, 140) * np.exp(-np.clip(t - 3.2, 0, None) / 0.9) * (t >= 3.2) * 4.0                              # impacto
vento = bp(n, 300, 2500) * fade(0, 1, 3.3, 4.0) * (t < 7.7) * 0.35                                          # vento com cinzas
estalo = (rng.random(N) < 0.0009) * rng.standard_normal(N) * 2.5 * ((t > 3.4) & (t < 7.6))                 # brasas
estalo = hp(estalo, 1500)
agua = lp(n, 300) * ((t >= 7.6) & (t < 11.9)) * 0.8 + 0.25 * np.sin(2 * np.pi * 48 * t) * ((t >= 7.6) & (t < 11.9))  # zumbido submarino
brisa = bp(n, 400, 3000) * fade(0, 1, 11.9, 12.6) * 0.18
ave = np.zeros(N)
for s0 in (13.3, 13.55):                                                                                    # piado curto
    m = (t >= s0) & (t < s0 + 0.12); tt = t[m] - s0
    ave[m] = np.sin(2 * np.pi * (3200 + 2200 * tt / 0.12) * tt) * np.sin(np.pi * tt / 0.12) * 0.6
sfx = mar + ronco + imp + vento + estalo + agua + brisa + ave
sfx *= fade(1.0, 0.0, 14.8, 15.5)

write("music.wav", music); write("sfx.wav", sfx); print("ok", DUR)
