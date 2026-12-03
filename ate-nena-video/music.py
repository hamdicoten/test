# Synthesized soundtrack: ukulele + light percussion + glock, with timed SFX. 18 s, 48 kHz stereo.
import numpy as np, wave
SR = 48000; DUR = 18.0; N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(11)

def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t, gain=1.0, pan=0.0):
    i = int(round(t * SR)); n = min(len(sig), N - i)
    if n <= 0 or i < 0: return
    L[i:i+n] += sig[:n] * gain * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i+n] += sig[:n] * gain * np.sqrt((1 + pan) / 2) * 1.414
def tt(d): return np.arange(int(SR * d)) / SR
def lp(x, fc):  # one-pole lowpass
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def bp(x, f, q=2.0):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= np.exp(-((fr - f) / (f / q)) ** 2); return np.fft.irfft(X, len(x))
def hp(x, fc):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (fc / np.maximum(fr, 1)) ** 4); return np.fft.irfft(X, len(x))
def norm(x): m = np.abs(x).max(); return x / m if m > 0 else x

# ---- ukulele (Karplus-Strong) ----
def ks(freq, dur=1.6, bright=0.5):
    n = int(SR * dur); p = int(SR / freq)
    buf = rng.uniform(-1, 1, p); buf = lp(buf, 2500 + 4000 * bright)
    out = np.zeros(n); idx = 0
    for i in range(n):
        out[i] = buf[idx]; nxt = (idx + 1) % p
        buf[idx] = 0.996 * 0.5 * (buf[idx] + buf[nxt]); idx = nxt
    return out * np.minimum(1, np.arange(n) / 40)
cache = {}
def uke(m, dur=1.2, bright=.5):
    k = (m, round(bright, 1))
    if k not in cache: cache[k] = ks(mtof(m), 1.8, bright)
    s = cache[k][:int(SR * (dur + .25))].copy()
    k2 = int(SR * dur)
    if k2 < len(s): s[k2:] *= np.exp(-np.arange(len(s) - k2) / SR / .06)
    return s
# GCEA re-entrant voicings
CH = {'C': [67, 60, 64, 72], 'Am': [69, 60, 64, 69], 'F': [69, 60, 65, 69], 'G': [67, 62, 67, 71], 'Em': [67, 64, 67, 71], 'Dm': [69, 62, 65, 69]}
def strum(name, t, down=True, vel=1.0, dur=.5):
    notes = CH[name] if down else CH[name][::-1]
    for j, m in enumerate(notes):
        add(uke(m, dur, .3 + .4 * vel) * vel * .16, t + j * .011, pan=-.25 + j * .05)

BPM = 120; B = 60 / BPM
prog = ['C', 'Am', 'F', 'G', 'C', 'Am', 'F', 'G', 'C']  # 2 s per bar
# island strum: D . D U . U D U
pat = [(0, 1, 1.0), (1, 1, .7), (1.5, 0, .55), (2.5, 0, .55), (3, 1, .75), (3.5, 0, .5)]
for bar, c in enumerate(prog):
    t0 = bar * 2.0
    if bar == 0:  # gentle intro: arpeggio under the humming
        for j, m in enumerate([60, 64, 67, 72, 67, 64, 60, 64]): add(uke(m, .6, .3) * .13, t0 + j * .25, pan=.1)
        continue
    if bar == 8:  # final ringing chord
        strum('C', t0 + .0, True, .9, 1.8); strum('C', 17.2, True, .5, .8); continue
    for (bt, d, v) in pat: strum(c, t0 + bt * B, d == 1, v, .45)

# ---- percussion ----
def shaker():
    x = hp(rng.standard_normal(int(SR * .07)), 5000); return norm(x) * np.exp(-tt(.07) * 45)
def kick():
    t = tt(.35); f = 55 + 70 * np.exp(-t * 28); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def rim():
    t = tt(.12); x = bp(rng.standard_normal(len(t)), 1800, 3) * 2 + np.sin(2 * np.pi * 900 * t); return norm(x) * np.exp(-t * 40)
sh = shaker(); kk = kick(); rm = rim()
for bar in range(1, 8):
    t0 = bar * 2.0
    for k in range(8): add(sh, t0 + k * .25 + (0.012 if k % 2 else 0), .07 if k % 2 else .1, pan=.35)
    add(kk, t0, .35); add(kk, t0 + 1.0, .28); add(kk, t0 + 1.75, .15)
    add(rm, t0 + .5, .12, -.2); add(rm, t0 + 1.5, .12, -.2)

# ---- glockenspiel / bells ----
def glock(m, d=1.2, g=1.0):
    t = tt(d); f = mtof(m)
    s = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8) + .15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 18)
    return s * np.exp(-t * 3.2) * np.minimum(1, t / .002) * g
mel = [(2.0, 76), (2.5, 79), (3.0, 81), (3.75, 79), (4.0, 76), (4.5, 74), (5.0, 72), (6.0, 76), (6.5, 77), (7.0, 76), (7.5, 74),
       (10.0, 76), (10.5, 79), (11.0, 81), (11.75, 79), (12.0, 84), (12.5, 83), (13.0, 81),
       (14.0, 79), (14.5, 81), (15.0, 84), (16.0, 79), (16.5, 76), (17.0, 72)]
for t0, m in mel: add(glock(m, 1.0), t0, .055, .3)

# ---- humming (soft vocal-ish "mm" synth, no words) ----
def hum(m, d):
    t = tt(d); f = mtof(m) * (1 + .006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / .2))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + .45 * np.sin(2 * ph) + .2 * np.sin(3 * ph) + .08 * np.sin(4 * ph)
    s = lp(s, 900)
    return s * np.minimum(1, t / .06) * np.minimum(1, (d - t) / .08)
for t0, m, d in [(.15, 64, .35), (.5, 67, .35), (.85, 69, .3), (1.15, 67, .45), (1.65, 72, .55)]:
    add(hum(m, d), t0, .16, -.1)

# ---- SFX ----
def click(f=3000, d=.03):
    t = tt(d); return norm(bp(rng.standard_normal(len(t)), f, 2)) * np.exp(-t * 160)
def bell(f, d=1.5):
    t = tt(d); return (np.sin(2*np.pi*f*t) + .5*np.sin(2*np.pi*f*2.4*t)*np.exp(-t*4) + .25*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*7)) * np.exp(-t*3) * np.minimum(1, t/.001)
def noise_env(d, f, q, a=.05, r=.1):
    t = tt(d); x = norm(bp(rng.standard_normal(len(t)), f, q)); return x * np.minimum(1, t / a) * np.minimum(1, (d - t) / r)
add(click(2500), .95, .25); add(click(3500), 1.1, .3)                     # key turn
for k, (f, tm) in enumerate([(2349, 1.42), (2793, 1.5), (2349, 1.6), (3136, 1.7)]): add(bell(f, 1.2), tm, .06, .3)  # door bell
g = noise_env(.75, 1400, 1.2, .04, .08) * (1 + .5 * np.sin(2 * np.pi * 38 * tt(.75))); add(g, 2.75, .14, -.3)  # grinder
t = tt(.85); add(noise_env(.85, 5200, 1.0, .05, .12) * .6 + .4 * np.sin(2*np.pi*95*t) * np.minimum(1, t/.05) * np.minimum(1, (.85-t)/.1), 3.9, .14, -.2)  # espresso hiss+pump
add(bell(2600, .5) * np.exp(-tt(.5) * 6), 4.85, .05, -.2)                 # cup clink
add(noise_env(.7, 6500, .8, .05, .15), 5.0, .12)                           # steam wand
add(noise_env(.7, 900, 1.5, .1, .2), 5.9, .06)                             # milk pour
add(glock(96, .8) + glock(91, .8) * .6, 6.75, .06, .2)                     # heart appears
add(lp(rng.standard_normal(int(SR*.12)), 400) * np.exp(-tt(.12)*30) * 8, 7.35, .15)  # oven door open thunk
add(noise_env(.5, 3000, 2, .05, .2) * .5, 7.7, .07, .2)                    # tray slide
add(lp(rng.standard_normal(int(SR*.12)), 300) * np.exp(-tt(.12)*30) * 9, 8.33, .2)   # door close
# aroma whoosh + shimmer
w = rng.standard_normal(int(SR * .9)); fsw = np.linspace(400, 2400, len(w)); X = bp(w, 1200, .6); add(norm(X) * np.sin(np.linspace(0, np.pi, len(w))), 8.35, .08, .3)
for k in range(6): add(glock(88 + k * 2, .6), 8.45 + k * .08, .03, .4)
for tm in (9.28, 9.39, 9.5): add(lp(rng.standard_normal(int(SR*.06)), 600) * np.exp(-tt(.06)*60) * 6, tm, .12)  # pats
add(lp(norm(rng.standard_normal(int(SR * .5))), 1500) * np.exp(-tt(.5) * 7) * 5, 9.53, .22)  # flour poof
t = tt(.35); add(np.sin(2*np.pi*np.cumsum(300 + 500*np.sin(t*40)*np.exp(-t*6))/SR) * np.exp(-t*6), 9.62, .08)  # boing
for k, m in enumerate([79, 83, 86, 83, 88, 86]): add(glock(m, .4), 10.02 + k * .07, .05, -.2)  # giggle trill
add(bell(2093, 2.0), 10.6, .12, .3); add(bell(2093 * 1.5, 1.5), 10.6, .03, .3)  # oven ding
# scooter: approach, idle, rev away
def engine(d, f0, f1, a0, a1):
    t = tt(d); f = np.linspace(f0, f1, len(t)); ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sign(np.sin(ph)) * .4 + np.sin(ph) + .4 * np.sin(2*ph) + .3 * np.sin(3*ph + 1)
    s *= 1 + .3 * np.sin(2*np.pi*f*.5/SR*np.arange(len(t)) * SR / 1)  # chug
    s = lp(s, 1200) * np.linspace(a0, a1, len(t))
    return s
add(engine(.85, 85, 55, .0, 1) , 10.6, .11, .5)
idle = engine(1.0, 48, 48, 1, .8); add(idle * (1 + .4 * np.sin(2*np.pi*9*tt(1.0))), 11.45, .07, .5)
add(engine(.7, 60, 150, 1, .05), 12.45, .14, .6)
add(noise_env(.35, 4000, 1.5, .02, .1), 11.62, .06, .4)                    # paper bag rustle
add(glock(84, .5) + glock(91, .5), 12.05, .05, .4)                        # thumbs-up pop
# magic: rising chime glissando + sparkles
for k, m in enumerate([72, 76, 79, 84, 88, 91, 96, 100]): add(glock(m, 1.2), 13.05 + k * .07, .05, (-.3 + k * .08))
for i in range(12): add(glock(72 + [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19][i], .5) * (1 + 0 * i), 13.75 + i * .115 + .42, .05, .3)  # tower pops
for i in range(12): add(lp(rng.standard_normal(int(SR*.04)), 900) * np.exp(-tt(.04)*80) * 5, 13.75 + i * .115 + .42, .05, .3)
for k, m in enumerate([81, 84, 88, 84, 91, 88]): add(glock(m, .4), 15.08 + k * .07, .045, -.1)  # giggle
add(lp(rng.standard_normal(int(SR*.25)), 2500) * np.exp(-tt(.25)*10) * 1.5, 16.6, .05)     # tiny sip
for k in range(10): add(glock(96 - (k % 3) * 3, .7), 16.35 + k * .1, .022, -.4 + k * .08)  # sign glow shimmer
add(bell(2600, .5) * np.exp(-tt(.5) * 6), 17.5, .04)                       # cup set down

# ---- mix: soft reverb, fades, normalize ----
def reverb(x):
    y = x.copy()
    for d, g in [(.031, .35), (.047, .3), (.071, .25), (.113, .2), (.167, .15), (.233, .1)]:
        k = int(d * SR); y[k:] += x[:-k] * g
    return y
L = reverb(L); R = reverb(R[::1])
fade = np.ones(N); fo = int(.6 * SR); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5; fade[:int(.02*SR)] = np.linspace(0, 1, int(.02*SR))
L *= fade; R *= fade
m = max(np.abs(L).max(), np.abs(R).max()); L = L / m * .89; R = R / m * .89
out = (np.stack([L, R], 1) * 32767).astype(np.int16)
with wave.open('music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print('ok')
