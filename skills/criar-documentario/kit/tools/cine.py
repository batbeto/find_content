#!/usr/bin/env python3
"""Cinematic renderer for realistic documentaries: images (or AI clips) -> camera moves, parallax, atmosphere, grade -> MP4.

    python3 cine.py plano.json saida.mp4 [--stills 30,240,900]   (--stills only writes those frames as JPG in stills/)

plano.json
{
  "w": 1280, "h": 720, "fps": 30,
  "look": {"grain": 0.035, "vignette": 0.35, "grade": "neutro", "bars": false, "halation": 0.15},
  "shots": [
    {"img": "imgs/01.jpg", "a": 0, "b": 150,                       # frames [a, b)
     "move": "push", "zoom": [1.04, 1.14], "focus": [0.5, 0.45],   # push|pull|pan_l|pan_r|tilt_u|tilt_d|drift|still
     "fg": "imgs/01_fg.png",                                       # optional cut-out of the subject (alpha) -> 2-layer parallax
     "clip": "clips/01.mp4",                                       # optional: AI video clip instead of a still (played at its own speed)
     "fx": ["fog", "dust", "grain"],                               # fog|dust|embers|rain|snow|flicker|god (light rays)|shake
     "grade": "frio",                                              # neutro|quente|frio|noite|ambar|sepia|pb
     "in": "cross", "tdur": 18}                                    # entrance: cross|black|flash|cut, length in frames
  ]
}
Everything is a pure function of the frame number. Stills are drawn once per shot at the needed size; per frame only
float warpAffine + precomputed layers (OpenCV, uint8). Encodes H.264 veryfast CRF 18 through an ffmpeg pipe.
"""
import json, math, os, subprocess, sys
import cv2, numpy as np

P = json.load(open(sys.argv[1])); OUT = sys.argv[2]
STILLS = None
if "--stills" in sys.argv: STILLS = [int(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
W, H, FPS = P.get("w", 1280), P.get("h", 720), P.get("fps", 30)
LOOK = {**dict(grain=0.025, vignette=0.35, grade="neutro", bars=False, halation=0.15), **P.get("look", {})}
SH = P["shots"]; N = max(s["b"] for s in SH)
rng = np.random.default_rng(7)
ease = lambda t: t * t * (3 - 2 * t)

# ---------- grades (per-channel LUTs, BGR) ----------
def curve(gamma=1.0, lift=0.0, gain=1.0):
    x = np.arange(256) / 255.0
    return np.clip((lift + (gain - lift) * x ** gamma) * 255, 0, 255).astype(np.uint8)
GRADES = {
    "neutro": (curve(1.0, 0.02, 0.98), curve(1.0, 0.02, 0.98), curve(1.0, 0.02, 0.98)),
    "quente": (curve(1.08, 0.0, 0.90), curve(1.0, 0.02, 0.98), curve(0.94, 0.04, 1.0)),
    "frio":   (curve(0.94, 0.05, 1.0), curve(1.0, 0.03, 0.97), curve(1.08, 0.02, 0.90)),
    "noite":  (curve(0.95, 0.06, 0.85), curve(1.15, 0.03, 0.75), curve(1.25, 0.02, 0.65)),
    "ambar":  (curve(1.15, 0.0, 0.80), curve(1.02, 0.03, 0.95), curve(0.92, 0.06, 1.0)),
    "sepia":  None, "pb": None,
}
def grade(img, g):
    if g in ("sepia", "pb"):
        y = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        if g == "pb": return cv2.cvtColor(cv2.LUT(y, curve(1.05, 0.03, 0.96)), cv2.COLOR_GRAY2BGR)
        return cv2.merge([cv2.LUT(y, curve(1.1, 0.06, 0.78)), cv2.LUT(y, curve(1.0, 0.05, 0.90)), cv2.LUT(y, curve(0.95, 0.07, 0.98))])
    b, gg, r = cv2.split(img); L = GRADES.get(g, GRADES["neutro"])
    return cv2.merge([cv2.LUT(b, L[0]), cv2.LUT(gg, L[1]), cv2.LUT(r, L[2])])

# ---------- precomputed layers ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
VIG = (1 - LOOK["vignette"] * np.clip(d - 0.35, 0, 1) ** 1.6)[..., None].astype(np.float32)
GRAIN = [(rng.standard_normal((H // 2, W // 2)) * 255 * LOOK["grain"]).astype(np.float32) for _ in range(6)]
GRAIN = [cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] for g in GRAIN]
def nuvem(seed, s=4):  # soft fog texture, made at quarter size
    r = np.random.default_rng(seed); acc = np.zeros((H // s, 2 * W // s), np.float32)
    for k, a in [(8, 1), (16, .5), (32, .25)]:
        n = r.random((max(2, H // s // k), max(2, 2 * W // s // k))).astype(np.float32)
        acc += a * cv2.resize(n, (2 * W // s, H // s), interpolation=cv2.INTER_CUBIC)
    acc = cv2.GaussianBlur(acc, (0, 0), 6); acc = (acc - acc.min()) / (np.ptp(acc) + 1e-6)
    return cv2.resize(acc, (2 * W, H), interpolation=cv2.INTER_LINEAR)
FOG = nuvem(3)
RAYS = None
PART = {k: rng.random((n, 4)).astype(np.float32) for k, n in [("dust", 70), ("embers", 45), ("snow", 160), ("rain", 220)]}

# ---------- sources ----------
cache = {}
def carregar(s):
    k = s.get("clip") or s["img"]
    if k in cache: return cache[k]
    if s.get("clip"):
        cap = cv2.VideoCapture(s["clip"]); fr = []
        while True:
            ok, im = cap.read()
            if not ok: break
            fr.append(cover(im, 1.0))
        cache[k] = ("clip", fr); return cache[k]
    im = cv2.imread(s["img"], cv2.IMREAD_COLOR)
    if im is None: raise SystemExit("imagem não encontrada: " + s["img"])
    zmax = max(s.get("zoom", [1.04, 1.14])) * 1.08
    base = cover(im, zmax)                                  # drawn once at the size the move needs
    fg = None
    if s.get("fg") and os.path.exists(s["fg"]):
        f = cv2.imread(s["fg"], cv2.IMREAD_UNCHANGED)
        if f is not None and f.shape[2] == 4:
            f = cover(f, zmax); a = f[..., 3]
            hole = cv2.dilate((a > 20).astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
            small = cv2.resize(base, None, fx=0.25, fy=0.25); hs = cv2.resize(hole, (small.shape[1], small.shape[0]))
            fill = cv2.resize(cv2.inpaint(small, hs, 5, cv2.INPAINT_TELEA), (base.shape[1], base.shape[0]))
            m = (cv2.GaussianBlur(hole, (0, 0), 3) / 255.0)[..., None]
            base = (base * (1 - m) + fill * m).astype(np.uint8)   # background without the subject
            fg = f
    cache[k] = ("img", base, fg); return cache[k]
def cover(im, z):
    h, w = im.shape[:2]; sc = max(W * z / w, H * z / h)
    return cv2.resize(im, (int(math.ceil(w * sc)), int(math.ceil(h * sc))), interpolation=cv2.INTER_LANCZOS4 if sc > 1 else cv2.INTER_AREA)

def camera(s, t):
    z0, z1 = s.get("zoom", [1.04, 1.14]); mv = s.get("move", "push"); e = ease(t)
    fx, fy = s.get("focus", [0.5, 0.5]); dx = dy = 0.0
    if mv == "pull": z0, z1 = z1, z0
    if mv in ("pan_l", "pan_r"): z0 = z1 = max(z0, z1); dx = (e - 0.5) * (z0 - 1) * W * (1 if mv == "pan_r" else -1) * 0.9
    if mv in ("tilt_u", "tilt_d"): z0 = z1 = max(z0, z1); dy = (e - 0.5) * (z0 - 1) * H * (1 if mv == "tilt_d" else -1) * 0.9
    if mv == "drift": dx = math.sin(t * math.pi) * 0.012 * W; dy = math.cos(t * math.pi) * 0.008 * H
    if mv == "still": z1 = z0
    z = z0 + (z1 - z0) * e
    return z, fx, fy, dx, dy

def warp(src, z, fx, fy, dx, dy, par=1.0):
    h, w = src.shape[:2]; base = max(W / w, H / h)
    s = base * (1 + (z - 1) * par)
    cx, cy = fx * w, fy * h
    tx = W / 2 - cx * s + dx * par; ty = H / 2 - cy * s + dy * par
    tx = min(0, max(W - w * s, tx)); ty = min(0, max(H - h * s, ty))   # never show the edge
    M = np.float32([[s, 0, tx], [0, s, ty]])
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def particulas(img, kind, f):
    p = PART[kind]; o = img
    for x, y, v, r in p:
        if kind == "rain":
            X = (x * W + f * 3) % W; Y = (y * H + f * (18 + 10 * v)) % H
            cv2.line(o, (int(X), int(Y)), (int(X - 4), int(Y - 22)), (200, 205, 210), 1, cv2.LINE_AA); continue
        if kind == "snow":
            X = (x * W + math.sin(f / 40 + r * 9) * 20) % W; Y = (y * H + f * (0.8 + 1.5 * v)) % H; rad = 1 + 2 * r; col = (245, 245, 245)
        elif kind == "embers":
            X = (x * W + math.sin(f / 25 + r * 9) * 15) % W; Y = (y * H - f * (1.2 + 2 * v)) % H; rad = 1 + 1.5 * r; col = (40, 140, 255)
        else:
            X = (x * W + f * (0.3 + 0.4 * v)) % W; Y = (y * H + math.sin(f / 60 + r * 9) * 10 + f * 0.1) % H; rad = 1 + 1.2 * r; col = (190, 210, 225)
        cv2.circle(o, (int(X), int(Y)), max(1, int(round(rad))), col, -1, cv2.LINE_AA)
    return o

def frame_shot(s, f):
    a, b = s["a"], s["b"]; t = 0 if b - a <= 1 else (f - a) / (b - a - 1)
    src = carregar(s)
    z, fx, fy, dx, dy = camera(s, t)
    if "shake" in s.get("fx", []): dx += math.sin(f * 1.7) * 3; dy += math.cos(f * 2.3) * 2
    if src[0] == "clip":
        fr = src[1]; im = fr[min(len(fr) - 1, f - a)] if fr else np.zeros((H, W, 3), np.uint8)
        out = warp(im, z, fx, fy, dx, dy)
    else:
        out = warp(src[1], z, fx, fy, dx, dy, 1.0)
        if src[2] is not None:                                   # subject moves ~1.7x more than the background
            fg = warp(src[2], z, fx, fy, dx, dy, 1.7); al = (fg[..., 3:4].astype(np.float32) / 255)
            out = (out * (1 - al) + fg[..., :3] * al).astype(np.uint8)
    fx_ = s.get("fx", [])
    if "fog" in fx_:
        off = int(f * 0.8) % W; fog = FOG[:, off:off + W][..., None]
        out = np.clip(out.astype(np.float32) + (fog * 70 - 15), 0, 255).astype(np.uint8)
    if "god" in fx_:
        global RAYS
        if RAYS is None:
            ang = np.arctan2(yy + H * 0.3, xx - W * 0.7); r = (np.sin(ang * 40) * 0.5 + 0.5) ** 6
            RAYS = cv2.GaussianBlur((r * np.clip(1 - (yy / H), 0, 1)).astype(np.float32), (0, 0), 8)[..., None]
        out = np.clip(out.astype(np.float32) + RAYS * (22 + 6 * math.sin(f / 20)), 0, 255).astype(np.uint8)
    for k in ("dust", "embers", "snow", "rain"):
        if k in fx_: out = particulas(out, k, f)
    if "flicker" in fx_: out = cv2.convertScaleAbs(out, alpha=1 + 0.06 * math.sin(f * 0.9) * math.sin(f * 0.37), beta=0)
    return grade(out, s.get("grade", LOOK["grade"]))

def render(f):
    i = next(k for k, s in enumerate(SH) if s["a"] <= f < s["b"]); s = SH[i]
    img = frame_shot(s, f).astype(np.float32)
    tr, td = s.get("in", "cross" if i else "black"), s.get("tdur", 18); k = f - s["a"]
    if k < td and tr != "cut":
        e = ease(k / td)
        if tr == "cross" and i: img = img * e + frame_shot(SH[i - 1], min(f, SH[i - 1]["b"] - 1)).astype(np.float32) * (1 - e)
        elif tr == "black": img *= e
        elif tr == "flash": img = img * e + 255 * (1 - e)
    if LOOK["halation"]:
        hi = cv2.GaussianBlur(np.clip(img - 200, 0, 255), (0, 0), 12); img += hi * LOOK["halation"] * np.float32([0.4, 0.6, 1.0])
    img = img * VIG + GRAIN[f % 6]
    if LOOK["bars"]: bh = int(H * 0.06); img[:bh] = 0; img[-bh:] = 0
    return np.clip(img, 0, 255).astype(np.uint8)

if STILLS:
    os.makedirs("stills", exist_ok=True)
    for f in STILLS: cv2.imwrite("stills/f%05d.jpg" % f, render(f), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print("stills:", len(STILLS)); sys.exit()
tmp = OUT + ".tmp.mp4"
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
for f in range(N):
    ff.stdin.write(render(f).tobytes())
    if f % 300 == 0: print(f"{f} de {N} quadros", flush=True)
ff.stdin.close(); ff.wait()
if ff.returncode == 0: os.replace(tmp, OUT); print(OUT, N, "quadros")
else: raise SystemExit("ffmpeg falhou")
