---
name: "video-historia-mybi"
description: "Makes a vertical MyBI video (Reels/Shorts) in story format with real news, a date opener, cascading headlines and MyBI solutions, following the approved pattern."
---

# MyBI story video (pattern approved by Ario)

Approved reference: `/mnt/project-files/Videos/MyBI_varejo_em_crise_9x16_thalita.mp4` (49 s). Full guide and reusable scripts: `/mnt/project-files/modelos/video-mybi-historia/` (GUIA.md + scripts/). Read GUIA.md before starting and reuse the scripts.

Talk to the user in Brazilian Portuguese; all narration and on-screen text are in Brazilian Portuguese.

## Fixed rules
- **Mandatory opener:** start with date + real fact (e.g. "Agosto de dois mil e vinte e seis." followed by the main headline). On screen: Anton title at the top (white + yellow) and a centre card already in the first frame; the 1st headline enters at ~2 s with the yellow badge of the key number.
- **Real, recent news**, checked in the original article. Each card shows outlet and date; titles as published; never distort or attribute causes the article does not state. Deliver a .md with source links and cite the sources in small print at the end.
- **Cascading headlines:** all together and fast (0.2 s apart), then a big counting number.
- **Solution = the whole MyBI**, not a single product: integrations (ERP, CRM, PDV, e-commerce, finance, SaaS), real-time reports and dashboards, AI agents, WhatsApp and MyCheck. Close with the MyBI logo + a punchline tied to the hook.
- **Brand look:** Anton font for titles; coral→red gradient with yellow swirls; red #E92455, yellow #FFCB00, graphite #282A34; white rounded cards; same style as the MyCheck commercial (`/mnt/project-files/Videos/MyCheck_comercial_9x16.mp4`).

## Story structure (~45–50 s, ~16 short sentences)
1. Hook: date + main headline + badge with number.
2. Visual impact of the fact (e.g. stores closing).
3. Second real case.
4. Cascading headlines + total number.
5. Turn: "crise raramente chega de surpresa" + signs (alert pills over a falling chart).
6. Pain: "o problema é enxergar tarde demais" (chart blurs).
7. Reveal: flash + MyBI logo.
8–11. Solutions, one scene per sentence: integrations → reports/dashboards → AI agents → WhatsApp (yellow background) → MyCheck.
12. Closing with logo, final line and tool pills.

## Dynamism
- One scene per sentence; titles slide up with a fade at the start of the sentence; cuts with a 0.1 s white flash.
- Nothing static: drifting swirls, floating cards, counters, typing, growing bars.
- Yellow badges stamp in with a low hit. Tense music until the reveal, a riser, then upbeat; music at −6 dB under the voice; final at −14 LUFS.

## Voice (approved)
- Microsoft **pt-BR-ThalitaMultilingualNeural** via `edge-tts`, `--rate=+8% --pitch=+2Hz`, one MP3 per sentence (00.mp3…).
- The cloud server cannot reach the service: generate on the user's PC through Remote Control (folder `Desktop\Editor de Video com IA\mybi_voz`), then bring the files back with folder access.
- Spellings: years written out (digits sound Spanish); "MyBI" → "Mai Bi Ai"; "dashboards" → "déshi bórdis"; "WhatsApp", "ERP" and "MyCheck" as they are.
- You cannot hear the audio: ask the user to check pronunciations and offer spelling alternatives.

## Pipeline
`assemble.py` (joins MP3s, records times) → `render.py` (1080x1920 frames, 30 fps, PIL) → `sound.py`/`synthlib.py` (music and SFX) → `mix.py` → `finish.sh`. `build.sh` runs everything. Anton/Rubik fonts come from npm (@fontsource). Send a frame sheet to check before delivering and save the MP4 to `/mnt/project-files/Videos/`.