#!/usr/bin/env python3
"""Folha de quadros:  python3 sheet.py stills folha.jpg [colunas]   (qualquer proporção: 16:9 ou vertical)"""
import sys, glob
from PIL import Image
d, out = sys.argv[1], sys.argv[2]; C = int(sys.argv[3]) if len(sys.argv) > 3 else 4
fs = sorted(glob.glob(d + "/f*.jpg")); ims = [Image.open(f) for f in fs]
w, h = ims[0].size; tw = 480 if w >= h else 270; th = round(h * tw / w)
sh = Image.new("RGB", (tw * min(C, len(ims)), th * ((len(ims) + C - 1) // C)))
for i, im in enumerate(ims): sh.paste(im.resize((tw, th)), ((i % C) * tw, (i // C) * th))
sh.save(out, quality=88); print(out, len(ims))
