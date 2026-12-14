#!/usr/bin/env bash
# Junta o vídeo do cine.py com a mix, normaliza o som e faz o QA.   bash finish.sh "Título" [video.mp4]
set -e; T="${1:-documentario}"; V="${2:-out/imagem.mp4}"; F="out/${T// /-}.mp4"
ffmpeg -v error -y -i mix_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=7" -ar 48000 -ac 2 mix.wav
ffmpeg -v error -y -i "$V" -i mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$F"
ffprobe -v error -show_entries format=duration -show_entries stream=width,height,r_frame_rate -of compact "$F"
echo "--- QA (vazio = sem trechos pretos/congelados)"; ffmpeg -i "$F" -vf "freezedetect=n=0.0005:d=2,blackdetect=d=0.5" -an -f null - 2>&1 | grep -E "freeze_start|black_start" || true
ffmpeg -i "$F" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
ffmpeg -v error -y -i "$F" -vf "fps=1/10,scale=240:-1,tile=8x6" -frames:v 1 out/qa_sheet.jpg; echo "$F"
