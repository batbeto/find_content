#!/usr/bin/env python3
"""Legenda .srt a partir do timing (sem queimar na imagem):
    python3 srt.py out/legenda.srt work/seg00/phrases.json:0 work/seg01/phrases.json:63.4 ...
Cada argumento = phrases.json do timing.py + início do segmento na linha do tempo (s). Linhas longas viram 2 linhas (máx. 42 caracteres)."""
import json, sys, textwrap
def ts(t): h, r = divmod(max(t, 0), 3600); m, s = divmod(r, 60); return "%02d:%02d:%02d,%03d" % (h, m, int(s), round((s % 1) * 1000) % 1000)
out, n = [], 0
for arg in sys.argv[2:]:
    p, _, off = arg.rpartition(":") if arg.rsplit(":", 1)[-1].replace(".", "", 1).isdigit() else (arg, "", "0")
    for ph in json.load(open(p))["phrases"]:
        n += 1; linhas = textwrap.wrap(ph["text"], 42)
        out.append(f"{n}\n{ts(ph['s'] + float(off))} --> {ts(ph['e'] + float(off))}\n" + "\n".join(linhas[:2] if len(linhas) <= 2 else [linhas[0], " ".join(linhas[1:])]) + "\n")
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out)); print(sys.argv[1], n, "legendas")
