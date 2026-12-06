"""Muzică liniștitoare compusă în cod (fără drepturi de autor), 75 s, 44.1 kHz stereo."""
import numpy as np, wave

SR = 44100; DUR = 75
t = np.arange(int(SR * DUR)) / SR
out = np.zeros((len(t), 2))

def note(f):
    return 440 * 2 ** ((f - 69) / 12)

# progresie lentă: Fmaj7 – Am7 – Dm7 – Cmaj7 (4 s pe acord)
chords = [[53, 57, 60, 64], [57, 60, 64, 67], [50, 57, 60, 65], [48, 55, 59, 64]]
seg = 4.0
for i in range(int(DUR / seg) + 1):
    ch = chords[i % 4]; s0 = int(i * seg * SR); n = int((seg + 1.5) * SR)
    tt = np.arange(n) / SR
    env = np.minimum(1, tt / 1.2) * np.exp(-np.maximum(0, tt - seg) * 2.5)
    pad = sum(np.sin(2 * np.pi * note(m) * tt) + 0.3 * np.sin(2 * np.pi * note(m) * 2.003 * tt) for m in ch)
    pad *= env * 0.035
    e = min(len(t), s0 + n); out[s0:e, 0] += pad[:e - s0]; out[s0:e, 1] += pad[:e - s0] * 0.95
    # arpegiu discret, ca de pian
    for k, m in enumerate(ch + [ch[1] + 12]):
        st = s0 + int(k * 0.8 * SR)
        if st >= len(t): break
        nn = int(2.5 * SR); ta = np.arange(nn) / SR
        pl = np.sin(2 * np.pi * note(m + 12) * ta) * np.exp(-ta * 2.2) * 0.05
        pl += np.sin(2 * np.pi * note(m + 24) * ta) * np.exp(-ta * 4) * 0.012
        e = min(len(t), st + nn); pan = 0.35 + 0.3 * (k % 2)
        out[st:e, 0] += pl[:e - st] * (1 - pan); out[st:e, 1] += pl[:e - st] * pan

fade = np.minimum(1, np.minimum(t / 2, (DUR - t) / 3))
out *= fade[:, None]
out /= np.abs(out).max() * 1.12
pcm = (out * 32767).astype(np.int16)
with wave.open("/home/claude/ecrane0712/muzica.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
