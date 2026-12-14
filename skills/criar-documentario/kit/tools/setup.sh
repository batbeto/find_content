#!/usr/bin/env bash
# Cria um projeto de documentário:  bash <skill>/kit/tools/setup.sh ~/docs/<slug>
set -e
KIT="$(cd "$(dirname "$0")/.." && pwd)"; P="${1:?informe a pasta do projeto}"
mkdir -p "$P/imgs" "$P/clips" "$P/fotos" "$P/aud" "$P/work" "$P/stills" "$P/out"
cp "$KIT"/tools/*.py "$KIT"/tools/finish.sh "$KIT"/vendor/vozes_ptbr.npz "$P/"
chmod -R u+w "$P"; cd "$P"
python3 -c "import numpy, PIL, cv2" 2>/dev/null || pip install -q --break-system-packages numpy pillow opencv-python-headless 2>/dev/null || pip install -q numpy pillow opencv-python-headless
command -v ffmpeg >/dev/null || echo "AVISO: ffmpeg não encontrado (necessário para timing, mix e o MP4 final)."
echo "pronto: $P  (imagens em imgs/, clipes de IA em clips/, fotos de época em fotos/)"
