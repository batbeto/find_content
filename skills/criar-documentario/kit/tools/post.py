#!/usr/bin/env python3
"""Overlays after cine.py (no re-render of the images): place/date cards, CURIOSIDADE #N, counters,
period photos with spin-and-grow, AI caption, channel logo, free text.

    python3 post.py work/overlays.json out/imagem.mp4 out/imagem_final.mp4
    TEST=120,900 python3 post.py work/overlays.json out/imagem.mp4 x      -> only those frames as stills/p00120.jpg ...

overlays.json  (times in seconds of the video)
{"fonte": "/caminho/fonte.ttf",                      # optional; default DejaVu Sans Bold
 "itens": [
  {"tipo": "lugar", "de": 3, "ate": 8, "texto": "Montana, EUA • 66 milhões de anos atrás"},
  {"tipo": "curiosidade", "de": 40, "ate": 47, "n": 1, "titulo": "O maior predador", "linha": "Mordida de seis toneladas"},
  {"tipo": "contador", "de": 60, "ate": 66, "de_valor": 0, "para": 5000, "sufixo": " cópias", "rotulo": "Primeira tiragem"},
  {"tipo": "foto", "de": 80, "ate": 88, "img": "fotos/01.jpg", "legenda": "Escavação em 1902", "credito": "Foto: autor · CC BY 4.0 · Wikimedia Commons", "angulo": 2},
  {"tipo": "ia", "de": 0, "ate": 5},
  {"tipo": "logo", "de": 0, "ate": 4, "img": "logo.png"},
  {"tipo": "texto", "de": 10, "ate": 14, "texto": "1902", "pos": "centro", "tam": 90}
 ]}
"""
import json, math, os, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

O = json.load(open(sys.argv[1])); SRC, OUT = sys.argv[2], sys.argv[3]
cap = cv2.VideoCapture(SRC); FPS = cap.get(cv2.CAP_PROP_FPS) or 30; W = int(cap.get(3)); H = int(cap.get(4)); N = int(cap.get(7))
FONTE = O.get("fonte") or next((p for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"] if os.path.exists(p)), None)
S = H / 720  # scale: designed at 720p
def font(px): return ImageFont.truetype(FONTE, int(px * S)) if FONTE else ImageFont.load_default()
ease = lambda t: t * t * (3 - 2 * t)
def back(t, s=1.7): t -= 1; return t * t * ((s + 1) * t + s) + 1
def alfa(t, de, ate, fade=0.4):  # 0..1 with fades
    return max(0.0, min(1.0, (t - de) / fade, (ate - t) / fade))
def fit_font(d, txt, px, maxw):
    while px > 10 and d.textlength(txt, font=font(px)) > maxw: px -= 1
    return font(px)
def caixa(txt_lines, fonts, pad, fundo, raio):
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    ws = [tmp.textlength(t, font=f) for t, f in zip(txt_lines, fonts)]; hs = [f.size * 1.25 for f in fonts]
    w, h = int(max(ws) + 2 * pad), int(sum(hs) + 2 * pad)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], raio, fill=fundo)
    return im, d, hs

cache = {}
def camada(it):
    k = id(it)
    if k in cache: return cache[k]
    tp = it["tipo"]
    if tp in ("lugar", "ia"):
        txt = it.get("texto", "Imagem ilustrativa gerada por IA"); f = font(22 if tp == "lugar" else 15)
        im, d, _ = caixa([txt], [f], 12 * S, (0, 0, 0, 150), int(8 * S)); d.text((12 * S, 12 * S), txt, font=f, fill=(255, 255, 255, 235))
    elif tp == "curiosidade":
        f1, f2, fb = font(30), font(20), font(18)
        im, d, hs = caixa([it["titulo"], it.get("linha", "")], [f1, f2], 18 * S, (10, 14, 24, 200), int(14 * S))
        im2 = Image.new("RGBA", (im.width, im.height + int(26 * S)), (0, 0, 0, 0)); im2.paste(im, (0, int(26 * S)))
        d = ImageDraw.Draw(im2); badge = "CURIOSIDADE #%d" % it.get("n", 1); bw = d.textlength(badge, font=fb) + 24 * S
        d.rounded_rectangle([18 * S, 6 * S, 18 * S + bw, 6 * S + 34 * S], int(8 * S), fill=(255, 203, 0, 255)); d.text((30 * S, 12 * S), badge, font=fb, fill=(20, 20, 20, 255))
        y = 26 * S + 18 * S + 8 * S; d.text((18 * S, y), it["titulo"], font=f1, fill=(255, 255, 255, 255)); d.text((18 * S, y + hs[0]), it.get("linha", ""), font=f2, fill=(220, 225, 235, 255)); im = im2
    elif tp == "foto":
        ph = Image.open(it["img"]).convert("RGB"); mw = W * (0.36 if W >= H else 0.8); sc = min(mw / ph.width, H * 0.5 / ph.height)
        ph = ph.resize((int(ph.width * sc), int(ph.height * sc)), Image.LANCZOS); b = int(10 * S); cap_h = int(58 * S)
        im = Image.new("RGBA", (ph.width + 2 * b, ph.height + b + cap_h), (250, 248, 242, 255)); im.paste(ph, (b, b)); d = ImageDraw.Draw(im)
        d.text((b, ph.height + b + 6 * S), it.get("legenda", ""), font=fit_font(d, it.get("legenda", ""), 18, ph.width), fill=(30, 30, 30, 255))
        d.text((b, ph.height + b + 30 * S), it.get("credito", ""), font=fit_font(d, it.get("credito", ""), 13, ph.width), fill=(90, 90, 90, 255))
        sh = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", im.size, (0, 0, 0, 120)), (20, 26)); sh = sh.filter(ImageFilter.GaussianBlur(10)); sh.paste(im, (20, 20), im); im = sh
    elif tp == "logo":
        im = Image.open(it["img"]).convert("RGBA"); sc = min(W * 0.35 / im.width, H * 0.25 / im.height); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
        g = im.split()[3].filter(ImageFilter.GaussianBlur(12 * S)); glow = Image.new("RGBA", im.size, (255, 220, 120, 0)); glow.putalpha(g.point(lambda v: v * 0.7)); glow.alpha_composite(im); im = glow
    else: im = None
    cache[k] = im; return im

def colar(frame, im, x, y, a=1.0, ang=0.0, esc=1.0):
    if im is None or a <= 0 or esc <= 0.01: return
    if esc != 1.0: im = im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))), Image.BICUBIC)
    if ang: im = im.rotate(ang, Image.BICUBIC, expand=True)
    arr = np.asarray(im).astype(np.float32); x, y = int(x - arr.shape[1] / 2), int(y - arr.shape[0] / 2)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + arr.shape[1]), min(H, y + arr.shape[0])
    if x1 <= x0 or y1 <= y0: return
    a_ = arr[y0 - y:y1 - y, x0 - x:x1 - x]; al = a_[..., 3:4] / 255 * a
    roi = frame[y0:y1, x0:x1].astype(np.float32); frame[y0:y1, x0:x1] = (roi * (1 - al) + a_[..., 2::-1] * al).astype(np.uint8)

def texto_vivo(frame, it, t):
    if it["tipo"] == "contador":
        k = ease(min(1, (t - it["de"]) / max(0.1, it.get("dur", 2.0)))); v = it.get("de_valor", 0) + (it["para"] - it.get("de_valor", 0)) * k
        txt = f"{int(round(v)):,}".replace(",", ".") + it.get("sufixo", ""); f1, f2 = font(64), font(22)
        im, d, hs = caixa([txt, it.get("rotulo", "")], [f1, f2], 18 * S, (10, 14, 24, 190), int(14 * S))
        d.text((18 * S, 18 * S), txt, font=f1, fill=(255, 203, 0, 255)); d.text((18 * S, 18 * S + hs[0]), it.get("rotulo", ""), font=f2, fill=(235, 235, 235, 255)); return im
    if it["tipo"] == "texto":
        f = font(it.get("tam", 60)); tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w = int(tmp.textlength(it["texto"], font=f)) + 20
        im = Image.new("RGBA", (w, int(f.size * 1.4)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((10, 0), it["texto"], font=f, fill=(255, 255, 255, 255), stroke_width=max(1, int(2 * S)), stroke_fill=(0, 0, 0, 160)); return im

def desenhar(frame, f):
    t = f / FPS
    for it in O["itens"]:
        if not (it["de"] <= t < it["ate"]): continue
        tp, a = it["tipo"], alfa(t, it["de"], it["ate"]); m = 28 * S
        if tp in ("contador", "texto"):
            im = texto_vivo(frame, it, t); pos = it.get("pos", "centro")
            x = W / 2 if pos == "centro" else m + im.width / 2; y = H / 2 if pos == "centro" else H * 0.72
            colar(frame, im, x, y, a, esc=0.96 + 0.04 * ease(min(1, (t - it["de"]) / 0.4))); continue
        im = camada(it)
        if tp == "lugar": colar(frame, im, m + im.width / 2 - (1 - a) * 30 * S, H - m - im.height / 2 - (H * 0.06 if W >= H else H * 0.12), a)
        elif tp == "ia": colar(frame, im, W - m - im.width / 2, H - m - im.height / 2, a * 0.9)
        elif tp == "curiosidade": colar(frame, im, m + im.width / 2, H * 0.30 if W >= H else H * 0.22, a, esc=0.9 + 0.1 * back(min(1, (t - it["de"]) / 0.5)))
        elif tp == "logo": colar(frame, im, W / 2, H / 2, a, esc=0.92 + 0.08 * ease(min(1, (t - it["de"]) / 1.0)))
        elif tp == "foto":
            ent = min(1, (t - it["de"]) / 0.7); sai = min(1, max(0, (it["ate"] - t) / 0.6)); ang = it.get("angulo", 2)
            esc = back(ent) * (0.5 + 0.5 * sai) * (1 + 0.04 * (t - it["de"]) / max(1, it["ate"] - it["de"]))  # Ken Burns
            rot = ang + (1 - ent) * 540 * (1 if ang >= 0 else -1) + (1 - sai) * 180
            x, y = (W - m - im.width / 2, m + im.height / 2 + H * 0.04) if W >= H else (W / 2, H * 0.42)
            colar(frame, im, x, y, min(1, ent * 3) * min(1, sai * 2), ang=rot, esc=max(0.02, esc))

if os.environ.get("TEST"):
    os.makedirs("stills", exist_ok=True)
    for t in [int(x) for x in os.environ["TEST"].split(",")]:
        cap.set(cv2.CAP_PROP_POS_FRAMES, t); ok, fr = cap.read()
        if ok: desenhar(fr, t); cv2.imwrite("stills/p%05d.jpg" % t, fr, [cv2.IMWRITE_JPEG_QUALITY, 92])
    print("TEST ok"); sys.exit()
tmp = OUT + ".tmp.mp4"
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
f = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    desenhar(fr, f); ff.stdin.write(fr.tobytes()); f += 1
    if f % 600 == 0: print(f"{f} de {N} quadros", flush=True)
ff.stdin.close(); ff.wait()
if ff.returncode == 0: os.replace(tmp, OUT); print(OUT, f, "quadros")
else: raise SystemExit("ffmpeg falhou")
