---
name: "desenho-animado-viral"
description: "Makes 3D cartoon videos in Brazilian Portuguese: YouTube band documentaries (16:9) and short Instagram Reels/Shorts with only the key hooks, plus edits of recorded talking-head videos with split screen and real news."
---

# Viral cartoon: idea → script → narration → finished MP4

The look: 2D "bean-head" characters (cards drawn on canvas, plum outline) in a colourful 3D world with black ink outlines, painted textures, depth of field and gliding cameras. Output: 30 fps, exactly as long as the narration. Talk to the user in **Brazilian Portuguese**; everything spoken or shown on screen is in Brazilian Portuguese. Sample in the kit: "O cheiro do pão" (23 s, 6 shots).

## Golden rule per platform (the user asked to ALWAYS remember this)
- **YouTube = DOCUMENTARY.** Every YouTube video follows the **7-act documentary structure** below ("YouTube documentary structure"), with facts with date and place, curiosities, album pauses, period photos, closing and "inscreva-se". Format 16:9 (1280x720). **Default length: 8–10 min** (the user's choice); offer 5 min or 15–20 min only as alternatives.
- **Every YouTube documentary also gets its Instagram Reel** (60–90 s, hooks only, cut from the documentary without re-rendering), unless the user says otherwise.
- **Instagram = SHORT, only the key hooks.** Every Instagram Reel is 15–90 s with only the strongest moments:
  - a surprising hook in the first second;
  - 1–3 high-impact curiosities with numbers on screen;
  - one funny or striking visual element;
  - an ending card "SIGA O CURIOSO SOM" with a question for the comments.
  No long context, no line-up year by year, no album by album. Vertical 1080x1920.
- If the platform is not stated, ask. If the user wants both, make the YouTube documentary and cut a short hooks-only Reel from it (`ig.py`).
- Even when short, keep the **documentary look and credibility**: researched facts, the Thalita narrator, proof images and the channel logo.

## Rules
- Stories, characters and shots are always original. Never recreate another creator's video shot by shot; offer an original version of the same idea.
- No real living people as characters, no brand mascots or logos.
- No subtitles unless asked. Text inside the scene (sign, banner) is fine and must read correctly (not mirrored).
- Never edit or retime the user's narration. The picture follows the voice; each visual reaction lands 0–3 frames before the word.
- **Audio levels (sample shorts):** music at 50 % of the voice level (−6 dB, gated RMS). SFX at 50 % or less, peaks limited. Mix with `mix.py`, never by hand. No ducking or compression that changes this ratio. (Band videos use the levels in "Background music" below.)
- Keep the user informed with a task list. Send a frame sheet (preview) before a long render.

## User's rules added Dec 2026 (apply to every video)
- **Always open with one impactful sentence**: the first line of every video (YouTube, Reel, Short) is short, punchy and true: a simple comparison, a paradox or a shocking number. Never a greeting, a date alone or context. LABS example: "Essa parte dos Estados Unidos custou menos que o Neymar, porque isso aqui já foi da Rússia."
- **Always animated storytelling**: the story is told with movement (characters acting, camera moving, elements entering and leaving), never with still images and a slow zoom.
- **Never stop at one generator**: if an image/clip/voice tool fails, is rate-limited or out of credits, try every other route (Canva, Higgsfield, other generators in the browser, the engine's own 3D, free-licence existing images on Wikimedia Commons/NASA/museums) before asking the user. Record each tool's real resolution and commercial-use terms.
- **Proof on screen at every moment** and **render by approved sections**: see the two sections with those names below. Both apply to every YouTube video and every Reel.
- **Voices**: Thalita (`pt-BR-ThalitaMultilingualNeural`) or Antonio (`pt-BR-AntonioNeural`, male), both via edge-tts on the user's PC (the cloud cannot reach the service).

## LABS method: teach a style, then produce in series (from "O Claude Editou Esse Documentário Nível Netflix", LABS)
1. **References, never copies**: about 3 professional channels in the target style, used only to learn the editing (camera moves, how each element enters and leaves, colours, pacing).
2. **Analyse frame by frame**: 30 s ≈ 900 frames; sampling a few misses moves, transitions and colours. Extract all frames (`ffmpeg -i ref.mp4 frames/%05d.jpg`) and analyse in parts: movement, colours, what is said, what is shown.
3. **Save the learned style in this skill**, or it is lost when production starts.
4. **Speed curves, not linear motion**: strong ease-in/ease-out, fast moves that settle, slight overshoot on arrivals (After-Effects velocity graphs). The first test is always slow and empty; fix it this way.
5. **Vary the camera angle**: side views, push-ins, reveals from different directions; never always the same angle.
6. **Mix with motion graphics**: when the topic has places, dates or numbers, interleave animated maps/globes and simple motion graphics (~60% maps, ~40% motion graphics), each linked visually to the next, with little information on screen (see the criar-documentario "motion mode" and its HyperFrames kit).
7. **Assets made once and reused** (characters, props, places), in the channel's style.
8. **Everything synced to the narration, minimal screen**: each element appears only when mentioned and leaves at the right time.
9. **Scene plan table before building** (never just "pode gerar"): columns **tempo | narração | o que aparece na tela (incl. câmera)**, saved as `work/plano_cena.md` and approved.
10. **Camera rhythm**: Shorts/Reels: the camera moves about every 1 second. YouTube: smoother.
11. **Look**: soft blur on the sides with focus in the centre; themes per era (e.g. "old paper" for historical maps).
12. Workflow: idea → script → scene-plan table → approve → assets → voice → build → test → fix → add what was learned to the skill.

## Mandatory handoff for big creations
Every big creation (video over ~60 s, block rendering, several files, or work that may go through /compact or more than one conversation) has a `HANDOFF.md` at the project root (e.g. `~/shorts/<slug>/HANDOFF.md`).
- **Create it right at the start** and **update it after every finished step** (script, voice, timing, plan, preview, each render block, mix, delivery) and always before a /compact.
- **Fixed sections:** Goal (what the user asked, format, duration, voice, their choices) · Status (current step, frames done/total, exact command to continue) · Files involved (paths and role, including on the user's PC) · What changed · What went wrong and why (error → cause → fix) · Agreed limits · Next step (numbered list).
- **Read HANDOFF.md before resuming any work** (start of a conversation, after /compact or an interruption) and check you are not lost: compare with the user's original request and with the real file state (e.g. `ls frames | wc -l`).
- Keep it short and factual: a guide to resume, not a report.

## YouTube documentary structure (cinematic music documentary)
Use this for every YouTube video. The goal: the viewer must not feel they are in a music-history class; they must feel they are **discovering a story that deserves to be told**. That is the Curioso Som differentiator.

### The 7 acts
1. **Impactful opening (0–30 s).** Start with a question, a surprising event or a line that sparks curiosity. E.g. "Uma banda que começou tocando em pequenos bares acabaria se tornando uma das maiores lendas do heavy metal."
2. **Context.** The historical period, the cultural scene and the environment where the story began (e.g. the rock scene of the time).
3. **Origin.** How it all started, who the characters were and what they wanted.
4. **Rise.** Achievements, decisive moments, successes and transformations.
5. **Conflicts and hardships.** Rivalries, internal problems, line-up changes, failures and hard times. This is where the story gains depth: never skip it.
6. **Legacy.** What happened afterwards and how the story influenced other people, artists and generations.
7. **Memorable conclusion.** End with a reflection, a surprising fact or a line that makes the viewer think, then the channel call ("inscreva-se" + a question for the comments).

### Reference timing for a long band documentary (15–20 min)
| Part | Duration |
|---|---|
| Impactful introduction | 0:45 |
| The rock scene of the time | 1:30 |
| Founding of the band | 2:00 |
| First albums and hardships | 2:30 |
| A turning-point arrival (e.g. Bruce Dickinson) | 2:00 |
| Worldwide consecration | 3:00 |
| Backstage and curiosities | 2:30 |
| Changes and difficult moments | 2:00 |
| Legacy and conclusion | 1:30 |
For the default 8–10 min keep every part at about half this length; for shorter versions (3–5 min) keep all 7 acts and scale each one proportionally; never drop act 5 (conflicts) or act 6 (legacy). Ask the user which length they want; mention that a full documentary takes proportionally longer to render (720p ≈ 1 s/frame ≈ 30 min of render per minute of video).

### What keeps the viewer watching (alternate these resources)
- **Narration** drives the story (firm, engaging voice: Thalita).
- **Historical images:** free-licence photos and records of the time (see the photo rules), plus 3D scenes of each event.
- **Soundtrack** creates emotion and atmosphere: instrumental, free licence, never competing with the voice.
- **Curiosities:** little-known facts, as "CURIOSIDADE #N" cards.
- **Testimonies:** short quotes from people involved, when a reliable source has them (quote under 15 words, cite the source, show it as text on screen; never invent or fake a quote).
- **Narrative questions** that build expectation ("Mas o que ninguém esperava era...", "E foi aí que tudo mudou.").
- **Time transitions** that show the evolution: year cards, changing posters, discreet sound effects.
- **Dates and names on screen** at every jump.

### Style rules
- **Chapters that connect**, never a list of curiosities. Each chapter ends with a hook into the next.
- **Do not just say a band released an album in a given year.** Tell what was happening at that moment, why the album mattered and what changed after it.
- Discreet sound effects; instrumental music under the voice.

## Running things on the user's PC (authorised)
The user authorised Claude to **run any file on their PC needed to download or create voice and audio** (narration .bat/.py, free music and free photo downloads). Use computer use (open the project folder in Explorer and double-click the .bat) or a shell on the device when available, instead of asking the user to double-click. Only run files Claude wrote for this purpose, inside `Desktop\Editor de Video com IA`; anything else still needs the user's OK.

## Step 0: Research with /pesquisa-multifontes (always first)
Before any other step, load the **pesquisa-multifontes** skill with the Skill tool and follow it on the video's topic. Skip only when the topic does not depend on facts (pure editing of a recorded video, a fully invented story).
- **Before researching,** look for the `conteudo` folder in the user's folder (`Desktop\Editor de Video com IA\conteudo`). Read `indice.md` and existing research on the topic and reuse what fits, re-checking time-sensitive facts.
- **What research gives the video:** facts with date and link (script and "CURIOSIDADE #N" cards), images with licence and credit (period photos) and content hooks (hook line and title).
- **Where to save:** research in `conteudo/<Topic>/YYYY-MM-DD-pesquisa.md`, final script in `conteudo/<Topic>/roteiros/`, update `indice.md`. Record the research path in the project's `HANDOFF.md`.

## Documentary look (also for short videos)
- Researched, verified facts (Step 0), with date and place spoken in the narration.
- Narrator Thalita, curiosity-documentary tone.
- Every fact proven by an image: 3D scene of the fact with a place/date sign, "CURIOSIDADE" card, counters for numbers and a real free-licence photo with credit (spin-and-grow entrance).
- Curioso Som channel logo at the end.
- Short videos (15–60 s) vertical 1080x1920: render at 720x1280 (~1.3 s/frame) and upscale with Lanczos at the end. Long videos 16:9.
- 15 s hook that worked: a surprising fact with a funny visual. Example: Metallica in Antarctica for 120 people wearing headphones and, according to the band, 300 penguins.
- New set: hide the global asphalt ground (`ground.visible = false`); it z-fights with the new floor and darkens everything. Put the sun in front of the scene (az ~50–60, el ~40–50) so snow is not dark. Do not use `lookAt` on objects whose rotation you change later (they end up upside down): compute the angle with `rotation.set(0, atan2(dx, dz), z)`.

## Background music tied to the band (free licence)
The user wants background music that recalls the band in the video.
- **Never the band's own recording, a cover or a snippet** (Content ID takes it down).
- Instead use **free-licence tracks by other artists in the same style and era** (thrash metal for Metallica, NWOBHM heavy metal for Iron Maiden, grunge for Nirvana...). Sources:
  - Incompetech, Kevin MacLeod (CC BY 4.0, direct MP3 links; catalogue at `/music/royalty-free/pieces.json`, files at `/music/royalty-free/mp3-royaltyfree/<filename>`);
  - Free Music Archive (check each track's licence);
  - ccMixter;
  - Pixabay Music;
  - YouTube Audio Library (the user downloads).
- Check the licence on the track page. Prefer CC BY or CC0; avoid NC/ND for a monetised channel. Credit at the end of the video and in the sources `.md` ("Música: Título – Artista (licença, fonte)").
- Approved picks: Metallica → "Metalmania" (150 bpm). Iron Maiden → "Burn The World Waltz" (with Alexander Nakarada, gallop feel) crossfading into "Neolith" for the 90s+ era.
- **Download:** with a .bat/Python script on the user's PC (the shell cannot download from the web), then `device_stage_files`. In .bat files a `%` must be written `%%` (e.g. `%%20` for spaces), otherwise `%2` is read as an argument and the link breaks.
- **Mix:** music at −12 dB under the voice and −2 dB in musical pauses (−19 dB was too quiet for the user); start on a strong beat, 0.5 s fades, end with the video.
- **Scene ambience** (polar wind, crowd, penguins, plane): synthesised, very low.
- If no free track fits, use the original synthesised track in the era's style, never copying a melody or riff.

## Step 1: Starting point
**Telling the story of a band/artist** → follow "3D band documentary" at the end of this file (YouTube) and/or "Instagram (Reels) version".

**The user sent a recorded video of a person talking** (e.g. Emerson from MyBI) to improve: do not replace the person with a character, do not generate a new voice and no 3D. Follow "Editing a recorded talking-head video" at the end.

If an audio file came, jump to Step 4 (if the script came too, use it for timing). Otherwise ask (AskUserQuestion or text): **"Por onde a gente começa?"**
- **Narration already recorded**: ask for the audio and, if available, the script text. Go to Step 4.
- **Script ready, narration missing**: adjust it with Step 3 if needed and go to voice choice.
- **Needs ideas and script**: go to Step 2.
Also ask for the duration if not given (default 20–30 s; 45–60 s possible, render time grows accordingly).

## Step 2: 10 video ideas
Give exactly 10 numbered ideas in one reply and ask the user to answer with the number (or "mais"). Each idea has:
- **Title** (5–8 words, curiosity, e.g. "O homem processado por cheirar pão").
- **Hook**: the first spoken sentence, a paradox said as fact ("Um homem vendeu a Torre Eiffel. Duas vezes.").
- **The twist** in one line (the ironic ending).
- **Why it animates well**: the 2–3 big visual moments (a collapse, a reveal, a chase).
- **True or legend**: say clearly whether it is documented history, disputed account, folk tale or folklore.

What makes a perfect idea:
- A surprising story with physical cause and effect that can be shown.
- An ordinary character, rising tension and a twist in the last line.
- A setting buildable from simple 3D shapes + cards (villages, bridges, ships, castles, deserts, labs, palaces).
- Vary the 10 across eras and themes (antiquity, middle ages, 1800s, modern, science, animals, inventions, disasters, strange laws, lucky accidents). Include 2–3 Brazilian stories.
- Anything presented as true: verify the key facts with a web search first. Never present a viral legend as fact; if the user wants it anyway, use "diz a lenda".
- No real living people as butt of jokes, nothing graphic, nothing political.

## Step 3: Script (after the choice)
Write only the narration (no scene directions in the spoken text), at **~3 words per second**: 20 s ≈ 60 words, 30 s ≈ 90, 60 s ≈ 180. Formula:
1. **Hook** (sentence 1, no intro): the absurd fact.
2. **Setting** in 1–2 sentences: when, where, who, one concrete detail.
3. **Escalation** in 2–4 beats, each bigger. Someone doubts or mocks. One exaggeration joke.
4. **Mystery or key turn**: "Mas quando..." / "Acontece que..." reveals the mechanism, ideally with an everyday comparison.
5. **Ending**: short, ironic, the last words of the video.
Spoken Brazilian Portuguese, 8–15 word sentences, numbers written out. Never describe what the viewer already sees.

Reply with:
- The script in a copyable block with word count and estimated duration.
- One paragraph with the visual plan (shots to animate).
- **Voice samples before choosing:** run setup (4.0) if needed and generate with `voz.py` the first sentence in the 3 voices (`amostra_pm_alex.wav`, `amostra_pm_santa.wav`, `amostra_pf_dora.wav`) and send them.
- **Voice choice** (AskUserQuestion, after the samples):
  - **Built-in free voice**: pt-BR AI voice generated here by `voz.py`. Voices: `pm_alex` (male narrator), `pm_santa` (male, deep), `pf_dora` (female).
  - **I'll generate it elsewhere**: ElevenLabs, Higgsfield or other. Tips: firm, warm narrator voice, speed ~1.05–1.1, stability ~45–55 %, natural pauses at sentence ends, export without music (mp3 or wav).
  - For band videos the approved voice is **Thalita** (see below).
Keep the final script text: it drives the timing. If the user recorded a changed version, ask for the final text.

## Script quality gate: 10/10 before moving on (mandatory)
Every script (YouTube documentary, Reels/Shorts, cartoon) passes this gate **before** voice samples, narration or any build step. The goal is attention efficiency: keep people watching to the end.

**How to judge**
- Score each of the 12 criteria below from 0 to 10, with a one-line justification that quotes the weakest sentence.
- The script's score is the **lowest** criterion, not the average.
- Below 10: rewrite only the weak parts, then re-score everything. Repeat, up to 5 rounds.
- If a criterion cannot reach 10 without inventing facts, stop. Say which criterion and why, deliver the best version and ask the user.
- **Accuracy always beats retention.** Never pad, exaggerate or invent to raise a score.
- Show the user a scorecard table with the final script: criterion | score before → after | what changed. Only then move to the next step.

**Where the formula comes from (researched Dec 2026)**
- MrBeast production memo: the first minute loses the most viewers, so it gets the most care; minutes 1–3 and 3–6 each have a job, with re-engagement beats around 3 and 6 min.
- Trey Parker & Matt Stone (South Park): between story beats write "but" or "therefore", never "and then".
- Kallaway's hook: context lean → scroll-stop interjection ("mas") → contrarian snapback. The hook window is ~4 s on short form and 1–2 min on long form.
- Retention guides:
  - an open loop or tease every 60–90 s (long form), closing every loop later;
  - pattern interrupts;
  - specific numbers instead of vague words;
  - one single CTA at the end.

**The 12 criteria (what a 10 looks like)**
1. **Hook.** The first sentence makes the topic clear within 1–2 s and carries a contrast or paradox with a concrete noun and number. No greeting, channel name or "neste vídeo". Use the Kallaway formula. Write 3 hook variants and keep the sharpest. A hook fails on any of: delay, confusion, irrelevance, disinterest.
2. **Promise and payoff.** By 0:30 (long) or 0:03 (short) the viewer knows the big question the video will answer. The ending answers it explicitly. Whatever the title and thumbnail promise shows up in the first minute.
3. **First minute.** The densest, most visual minute of the video. It holds hook + stakes + quick context + the first open loop, with no slow background before 1:00. On short form the equivalent window is the first 3 s, and the first frame is already the hook image.
4. **Causality ("mas" / "por isso").** Every beat links to the next with "mas", "então" or "por isso". Zero "e depois". Test it: list the beats and connect them; any "and then" gets rewritten or cut.
5. **Open loops.** A question is opened in the first 30 s, and at least one loop is open at every moment. Long form opens a new loop or tease every 60–90 s. Every loop closes later: list each one with its open and close time. Short form uses one loop, closed on the last line.
6. **Re-hooks.** Long videos need:
   - re-engagement beats around 3 min and 6 min;
   - a teaser of the next chapter before every chapter break ("mas o pior ainda estava por vir").
   A chapter ends on a turn or a question, never on a summary.
7. **Specificity and proof.** Concrete numbers, names, dates and places ("cinco mil cópias", not "muitas"). Every claim has a source and an on-screen image ("tudo validado por imagens"). No empty adjectives ("incrível", "lendário") without a fact behind them.
8. **Stakes and emotion.** It is clear what the protagonist could lose. Tension escalates, there is a real low point (act 5), and the mood alternates between relief and discomfort.
9. **Pace and economy.** Every sentence adds information, tension or emotion, and none could be said shorter.
   - No repetition.
   - Sentences of 8–15 words (under 10 on short form), with rhythm variation.
   - Spoken pt-BR, numbers written out, within the words-per-second target.
10. **Pattern interrupts written into the script.** Mark them in the script with a time:
    - Long form, every 60–90 s: album pause, curiosity card, counter, period photo, a question to the viewer, a tone shift.
    - Short form: a new visual every 3–5 s.
11. **Ending.** The last line is memorable and calls back to the hook, and the payoff is delivered. Then one single CTA (subscribe + one comment question). On short form the last line is the twist or loops back to the start. No "é isso, pessoal".
12. **Accuracy and honesty.** Every fact is verified, hooks are bold but true, there is no fake suspense, and legends are labelled as legends. A fail here makes the whole script 0.

For a script you didn't write (the user's or one already narrated), run the gate too. Report the scorecard and propose the rewrite before using it.

## Step 4: Build the video
From here on, do everything without stopping. Only ask if timing cannot be resolved.

### 4.0 Get the kit and set up the project
The kit ships **inside this skill folder** in `kit/` (engine, tools, sample, three.js r160 and the toon library from github.com/mromidev/claude-animated-shorts, both MIT). Find it with `find / -name SKILL.md -path "*desenho-animado-viral*" 2>/dev/null` and treat `kit/` as read-only.
Run `bash <skill>/kit/tools/setup.sh ~/shorts/<slug>`. It copies engine and tools, builds `web/toon.js` and checks Node, numpy/Pillow, ffmpeg, Playwright and Chromium.
- If Playwright's Chromium does not start, setup installs one from npm (`@sparticuz/chromium`) and writes its path to `.chrome`; `render.mjs` uses it automatically.
- Everything comes from npm and PyPI, allowed by default. If something is blocked, check with the user that "Permitir acesso de rede externo" is on. Never disable TLS or bypass the proxy.
- A finished project (e.g. `~/shorts/iron6`) can be copied as the base for a new one (exclude `frames`, `out`, `qa`, `stills`; recreate the `node_modules/playwright` symlink).

### 4.1 Narration
- **Built-in voice:** save the script to `script.txt` and run `python3 voz.py script.txt voice.wav --voz pm_alex`. First time it installs `kokoro-onnx` (PyPI) and downloads the model (~92 MB) via npm, sha256-checked; then it runs offline. It fixes European-Portuguese pronunciation habits. If the user dislikes a word, change its spelling in the spoken text or add a rule in `br()`.
- **Swap the voice after rendering** (no re-render): `python3 voz.py script.txt voice2.wav --voz pf_dora --fit work/phrases.json`, then only `mix.py` and `finish.sh`.
- **User audio:** copy into the project as is.

### 4.2 Timing
`python3 timing.py voice.wav script.txt --out work`
- With whisper/faster-whisper it uses word marks; otherwise it aligns script sentences (split on punctuation) to speech segments found by silence. Works in Portuguese.
- No script and no speech recognition: ask for the script (Claude cannot hear audio).
- Check `work/phrases.json`: pauses should fall at sentence ends. Total frames = round(duration × 30).

### 4.3 Shot plan (`work/PLAN.md` before code)
One line per shot: frames, words, set, light, camera move, characters/poses/expressions, effects and sound.
- Frame 0 is already the hook image.
- Usually one shot per sentence; merge very short ones with the next.
- Illustrate each sentence literally. Objects carry the jokes.
- Vary size: hook medium-close → big wide → two-shot → close on key object → reaction close → set move on the ending.
- Light for the beats: day for normal, golden for drama or decay, night-blue for explanation. Time/place jump = 6-frame white flash.
- The twist line gets a "sting" (music stops, low hit, push-in with slight roll). The physical payoff of the last shot lands on the last word.

### 4.4 World (`web/main.js`)
Keep the engine sections: toon materials, outline contract, `add`/`tbox`, sky, lights, cards, render targets/post, `applyLight`, `drawActors`, `swapForNd`, `renderFrame`. Replace the sample world (square with bakery) between `// ---------- world ----------` and `// clouds:`, and the story part in `worldState()`.
- Build with primitives + canvas-painted textures (`paint.js`: planks, beams, rotten wood, stone, moss, grass, dirt, plaster, tiles, marble, flags, carved text, `cobbles`, `shopSign`). New painters in the same flat style with dark joints.
- `tbox` for constant texel density, 2-step toon gradient, fog = horizon colour.
- Background: hills (half-buried spheres), mountains (cones + snow), cypresses/pines, houses, painted clouds.
- Moving parts (doors, collapses, falls) are pivot groups driven by 0..1 progress from `worldAt(f)`.
- Text in scene: a plane facing +z with a normal texture reads right; check it is not mirrored.

### 4.5 Cast (`web/roman.js` → `web/toon.js`)
- `romanFront(p, outfit, opts)` draws on a 600x1000 canvas with feet at y=975. The card is 2.25 m tall. Eyes at ~1.47 m.
- Outfits in `OUTFITS` (tunic/cape/armor/helmet/hair/long/legs/studs/cap/beard/moustache/apron/dress/toga/stout/patches). Existing: `pobre`, `padeiro`, `juiz`, `velha`, `civA`–`civD`, `workA`, `workB`, Romans, rock musicians `rk*`, Metallica-style `mt*` (original designs) and parka fans `fn*`.
- Arm poses: hang, spear, point, up, wave (`wv`), hip, belly, temple, lift, reach, cheek, shield, cross, thumb, fret, strum.
- Expressions: the FACE set + snore, stubborn, squint, angry, greedy, bliss. Extend FACE if needed.
- **Held objects:** `holdL`/`holdR` with a `PROP` key (`bread`, `purse`, `case`, `mic`, `stick`; `bite`, `holdDx`, `holdDy`, `holdRot`). Instruments via `inst: 'guitar'|'bass'`. Headphones via `phones: true` (or a colour).
- After editing: `cat web/toonbase.js web/roman.js > web/toon.js`. Render a test of new characters before using them.
- Cards rotate only around the vertical axis, have shadow and contact blob, never get world outlines.
- Card keys use values rounded by `q()` (the canvas only redraws when something visible changes).

### 4.6 Living motion (`web/motion.js`)
- **Cameras:** `camFromKeys(keys, f, {kicks})`. Smooth glides (18–45 f), `easeOut` on reveals and whips, `path` with waypoints for curves. Nothing static for 4+ frames. 3–5° roll in drama, 7-frame shake on impacts.
- **Continuity:** prefer continuous moves (close to wide, focus pull, crossing the set). Hard cut only on place/time jumps, with a flash.
- **Characters never freeze:** `idle(f, seed)` on all, `blinkAt` blinks, head bob on strong words.
- **Actions:** anticipation → overshoot (`back`) → settle (`spring`). Hit = 2-frame squash + dust + shake. Laugh = alternating tilt + hop.
- **Secondary motion:** smoke, smell ribbons, music notes, sparkles, leaves. Something always moves.
- **Lens:** blur in closes and mediums (cinf 8–14), focus on the eyes. Wides sharp.

### 4.7 Visual check (before the full render)
Render frames mid-shot + transitions + key actions: `node render.mjs stills/a "5,40,..."` and `python3 sheet.py stills/a stills/sheet_a.jpg`. Look and fix:
- **Narrow vertical frame:** horizontal half-width = d·tan(hfov/2), hfov = 2·atan(tan(vfov/2)·0.5625). At 4 m with fov 40 that is ±0.8 m: place characters in depth, not side by side.
- **Close-up cutting the head:** at ~1.9 m with fov 34 the head blows out; use ~2.3 m.
- **Held object cut by a straight line:** the `reach` arm nearly hits the card edge (600 px). To hold something near another person use `wave`/`lift` and move them closer.
- **Arm across another's face:** whoever is closer to camera draws on top. Adjust depth (z).
- **Invisible effect:** toon fx draw in a small canvas region (e.g. `fxNote(p, kind, colour)` in the 0–200 px corner). Translate/scale to the card centre first.
- Props closer than ~2 m to camera (blurs), camera through houses or roofs, hero hidden behind someone, mirrored text.
Send the sheet to the user with one line per shot and start the full render.

### 4.8 Sound (`audio.py` → stems → `mix.py`)
Rewrite the cue table for the story; synths stay. `audio.py` only writes stems (`music.wav`, `sfx.wav`).
- Music: a light loop (kick/snare, plucked bass, pad, melody). Stops on the twist line; then a low drone.
- SFX on events (frame/30): whoosh on big moves, thunk on hits, door creak, bite, steam hiss, coins, crowd murmur, laugh, "ting" on reveals, sting on the twist.
- Mix with `python3 mix.py voice.wav music.wav sfx.wav`. Confirm music −6.0 dB vs voice and SFX at or below.
- Lock picture timing before sound. If timing changes, rerun `audio.py` and `mix.py`.

### 4.9 Render + finishing
- Render costs ~1–7 s per frame on CPU (720p ~1 s). Warn the user before.
- **Never end your reply with the render running.** Nobody notifies you when it ends. Render in foreground blocks with `RESUME=1` (e.g. `RESUME=1 timeout 580 node render.mjs frames "0-6259"`, repeated until done; each foreground call dies at ~10 min), then post/mix/finish and deliver, all in the same reply.
- Between blocks send only one progress line ("300 de 997 quadros").
- If the conversation hits a limit or is interrupted, resume with `RESUME=1` from where it stopped. If project files vanished, redo setup and files first.
- Do not run heavy Python at the same time on small machines. Long ffmpeg filter graphs that `trim` one big input many times run out of memory: cut each piece to its own file first, then concat.
- `bash finish.sh "Título"`: −14 LUFS with limiter, H.264 + AAC, checks frozen/black frames, writes `out/qa_sheet.jpg`. Look at it.
- Deliver the MP4 with a few lines per shot. Offer subtitles, tweaks, voice swap (`--fit`) or the next idea.

### Render by approved sections (user rule, Dec 2026)
Every video longer than ~60 s is rendered and approved **section by section**, and joined only at the end.

**Defining sections**
- Sections are the parts of the **approved script**: one per act/chapter, i.e. a group of `segNN.txt` files.
- Write the list in `HANDOFF.md` before rendering. Each row: number, name, segments, start–end frame, status (pending / rendered / sent / approved / redo).

**Keeping context (before every section)**
- Re-read `HANDOFF.md`, the approved script, the shot plan, `PROVAS.md`, the approved character looks and the music plan.
- Look at the last frame of the previous approved section.
- All sections share one global timeline: the frame numbers, the full narration, and `mix.wav`, which is mixed once over the whole video. Each section takes its slice of that mix, so voice, music and on-screen cards continue without a jump at the joins.
- Never change a shared element (character look, font, card style, music track, level) inside a single section. If a change is needed, say which sections it affects and redo them.

**Producing a section**
1. Render its frames in `RESUME=1` blocks.
2. Run post-production on that frame range only. The post script takes `RANGE=a-b` and writes `out/secoes/NN_nome.mp4` with the matching slice of `mix.wav`.
3. Check its frame sheet and proof coverage.
4. Send the section to the user with:
   - what it covers (acts, years);
   - its duration;
   - its proof coverage and longest gap;
   - anything that differs from the approved script.
5. **Wait for approval before starting the next section.** The only exception is when the user explicitly says to continue without stopping; even then, still send each section as it finishes.
6. A requested change means fixing and re-rendering only that section, unless the change touches shared elements.

**Final join**
- When every section is approved, join them in order: concat demuxer with `-c copy` if all sections share the same encoder settings, otherwise one encode of the full frame range.
- Run `finish.sh` QA (loudness, frozen/black frames, frame sheet), then make the Reels from the final file.
- Sort frame files by their **number**, never by name: `f10000.jpg` sorts before `f1001.jpg` and scrambles the video. This happened in the Iron Maiden v3 documentary.

## Engine details (keep if you touch the kit)
- `#include <fog_vertex>` / `<fog_fragment>` on their own lines.
- The final pass writes `linearToOutputTexel(...)` (linear HalfFloat render targets).
- The normal+depth pass swaps materials per mesh: world → normal/depth, cards → alpha-tested mask, clouds/sky hidden. Fog and shadows off in that pass.
- Outlines only on the near side of depth jumps; creases by normal dot product; card neighbours ignored.
- DOF: 48 samples with per-sample CoC test (no foreground bleed).
- The sun comes from az/el per light preset; the shadow camera centres on each shot's action (`shadowAt`).

## Architecture
- `web/index.html` loads `main.js` (ES module) through a local HTTP server.
- `main.js`: renderer, toon materials, world, cards (CanvasTexture 1200x2000 planes, origin at the feet), passes colour → normal/depth → outline+grade (saturation, vignette, flash) → DOF. Exposes `window.renderFrame(f)` and `window.ready`.
- `story.js` exports SHOTS, `shotAt`, `camAt`, `dofAt`, LIGHTS/`lightFor`, `worldAt`, `actorsAt(f, T)`, `fxAt(f, T)`. All pure functions of the frame.
- `render.mjs`: Playwright → `renderFrame(f)` → JPEG in `frames/f0000.jpg`. Viewport and canvas size must match `W, H` in `main.js`.
- `voz.py` free pt-BR narration · `timing.py` alignment · `audio.py` stems · `mix.py` level lock · `finish.sh` loudness/encode/QA · `sheet.py` frame sheets.
- Characters: Pen API from mromidev/claude-animated-shorts (`templates/bridge/toon.ts`, converted to `engine/toonbase.js`), extended by `roman.js`. Licences in `LICENCAS.md`.

## Editing a recorded talking-head video
Approved pattern (Dec 2026, "Software house x IA" by Emerson, MyBI). Keep the person, the speech and the content; editing only adds pace, proof and product.

### What the user does NOT want
- Stickers and emojis (not even 3D).
- White flashes, flashy transitions and SFX (whoosh, ting, stamp).
- Face glued to the screen: always show shoulders and torso.
- Person replaced by a character, new voice or 3D when the request is to edit their video.

### Background music
- Default: **no music**. Only when asked, and **always low**: about −20 dB under the voice, light style without a strong beat.

### Analysis before editing
- Find pauses with `silencedetect` (−32 dB, d=0.22 s) and card changes with frame differences. Build timed frame sheets to read on-screen text.
- Identify the story: threat → proof → dilemma → solution → twist → call to action. What is usually missing is **proof** (data and news) and **showing the product**.
- A YouTube reference video cannot be downloaded: open it in the browser, pause the `<video>`, draw frames to `<canvas>` at several times for a sheet, and measure interval audio with `captureStream` + `AnalyserNode` to know if it has music.

### Pace (reference: VTSD method)
- Cut pauses leaving ~0.05 s breathing room each side, 6 ms audio micro-fades. Frame 0 is the hook.
- Hard cuts every 2–4 s alternating framing (wide ↔ slightly tighter), no transition.
- Slow smooth push-in within each line (+2–3 %) with float `cv2.warpAffine` (ffmpeg `zoompan` jitters).
- Map every event (card, word) from original time to the cut timeline.

### Real news proving the speech
- Search recent real news on the topic and check each in the original article: title as published, outlet and date.
- White rounded card: red pill (#E92455) with the outlet, date in grey, headline in Rubik bold graphite (#282A34). Optional yellow badge (#FFCB00) with a number from the article.
- Each card enters exactly on the sentence it proves, sliding softly, stays ~3 s, no sound.
- Deliver a `.md` with outlet, date, headline, badge and link of each item.

### Split screen (approved format)
- 1080x1920: **top half (1080x960)** = animated MyBI video + news at larger scale; **bottom half** = the person. Thin yellow line between.
- Check mybi.com.br first for real features and numbers (e.g. "IA conectada aos dados dos seus sistemas. Sua marca, em escala.", +1.500 CNPJs, agents alerting on WhatsApp, white label for software houses, consultancies, accountants and BPOs).
- One top scene per spoken sentence: Anton title (white + yellow) sliding in; prompt being typed that becomes a dashboard; dashboard switching brand/colour (white label); checklist ticking with the speech; phone with the agent's WhatsApp chat; keywords entering with the speech; rising counter; closing with MyBI, the site line and a "mybi.com.br • Saiba mais" button.
- Everything moves: coral→red gradient with drifting yellow swirls, floating cards, slow push-in.
- Where the original shows no person (full-screen charts), the animated scene takes the whole screen.
- Bottom: crop showing shoulders and torso. If the video has burned-in cards over the body, crop just above the card (measure the card top per segment, ~45 px margin) and fill the sides with the blurred frame. Open the shot more where there is no card. Scrub the final video for leftover card edges or title bars.
- Example numbers on screens are illustrative: tell the user and offer to replace with real ones. Without a logo file, write "MyBI" as text and ask for the PNG.

### Recording tips for the user
- Record a clean version without burned-in text or cards.
- Frame from the waist up with headroom.
- Send the logo as PNG and, if possible, real client numbers.

### Finishing
- Audio at −14 LUFS (`loudnorm`), H.264 + AAC, `faststart`. Check a 1-frame-per-second sheet before delivering.

## 3D band documentary (YouTube 16:9)
Approved pattern (Dec 2026, "Iron Maiden – A História", channel **Curioso Som**). Same 3D kit, horizontal.

### Limits (say once, no lecture, offer the alternative)
- **Musicians:** original colourful characters (era hair, clothes, instrument), never a caricature or portrait of the real members, even if photos are sent. Names appear as text (line-up posters year by year, stage screen).
- **Real songs, covers, short snippets:** not used (Content ID recognises seconds; covers belong to the publisher). Use free-licence tracks in the style (see "Background music") or the original synthesised track. If the user wants the real track, they add it in their editor at their own risk.
- **Album covers and mascot** (e.g. Eddie): not reproduced. Instead a spinning vinyl/CD with year and title.
- **Photos:** no portraits of the musicians. Period photos that prove the story are welcome (the real pub, festival crowd, show seen from the audience with the band small in the distance, the plane, old engravings), always free-licence (Wikimedia Commons, public domain) with on-screen credit.
  - **Find:** open commons.wikimedia.org in the app browser and run in the console `fetch('/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrsearch=...&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1280')`. It returns licence (`LicenseShortName`), author and a 1280 px `thumburl`. Use the `thumburl` exactly as returned. Look at the photo (screenshot) before using it.
  - **Download:** a Python script on the user's PC (same .bat as the narration) saves them to `fotos\` with its own User-Agent, then `device_stage_files`.
  - **On screen:** white "period photo" frame (top-right in 16:9, centred in vertical), caption (what it is + "Foto: autor · licença · Wikimedia Commons", font shrinking to fit). **Spin-and-grow** entrance: scale 0→1 with slight overshoot (easeOutBack, 0.7 s) and 1.5 turns to a final ±2°. Slow Ken Burns while visible; exit shrinking and spinning. Approved. Lives in the post script (list `PEL`: photo, start, end, angle), no 3D re-render.

### What the user wants ("tudo validado por imagens")
- Every fact needs an image proving it: 3D scene, in-scene text (sign, poster, screen, label), curiosity card or licensed period photo.
- **Intro always recalls the band's beginning** and shows its size: starts on the small early stage (pub) and cuts to the packed stadium; size numbers (records sold, festival crowd); channel logo (Curioso Som) glowing and "[BANDA] – A HISTÓRIA".
- **Curiosities emphasised:** numbered "CURIOSIDADE #N" cards (yellow badge, neon-blue box in the channel style) with short title + support line; animated counters for numbers (e.g. 0 → 5.000 cópias).
- **Each album = musical pause:** narration stops ~3.5 s, music rises (≈ −4 dB) and the card "ANO • Álbum • ♫ Faixa mais ouvida: X" appears over an era scene. Research the most-played track (Spotify/Chartmasters/Last.fm) and use it only if a source confirms.
- Epic closing + call to subscribe and a question for the comments.

### Proof on screen at every moment (user rule, Dec 2026)
The user found the Iron Maiden documentary short on images: "a todo momento tenha imagens para provar que aquilo de fato existiu". A 3D scene is an **illustration, not proof**.

**What counts as proof**
- A free-licence period photo of the place, object, event or crowd.
- A free-licence newspaper or magazine page, poster, ticket or document.
- A map with the real place.
- A data card with the number and "Fonte: …" (charts, sales, shows).
- In-scene text with the exact name, date or number, backed by a source in the sources `.md`.
- Proof must stay within the limits above: no portraits of the musicians, no album covers, no mascot.

**Coverage targets**
- Some proof element is visible for **at least 90 % of the runtime**.
- **Never more than 8 s without proof.**
- Every named person, place, album, event or number gets its proof on screen **at the moment it is said**.

**Proof map (before rendering)**
- Build `work/PROVAS.md` with one row per sentence: sentence | proof element (type, file, source, licence) | start–end frame.
- A row with no proof is a gap. Fill it, in order:
  1. more searches on Wikimedia Commons, Openverse, Flickr CC, Library of Congress, national archives, NASA and other government sites;
  2. then a sourced data card or map;
  3. only then report it as a gap.
- Show the gaps to the user with the section preview. Never invent a source, and never use a photo whose licence you could not read.

**Layout so proof can be constant**
- Photo cards alternate between the top-right and top-left corners.
- Two related photos can stack (the new one spins in over the old).
- Data cards sit bottom-left, with the date/name chip top-left.
- Keep the credit line on every photo.

**QA**
- After each section, compute proof coverage (frames with a proof element ÷ section frames) and the longest gap.
- Report both. A section under 90 % or with a gap over 8 s goes back for more proof before approval.
- Structure: always the 7 acts in "YouTube documentary structure" (opening → context → origin → rise → conflicts → legacy → conclusion). Line-up changes and album pauses live inside acts 3–5; each album is told with its context, why it mattered and what changed after it.

### Script
- Facts checked on Wikipedia (pt and en) and cited; exact numbers (shows, countries, charts). Never pad with unconfirmed facts; warn if it comes out shorter.
- Write in segments (`seg00.txt`…), one per scene block, to fit the musical pauses between them. Label each segment with its act (1–7) in the shot plan, and before writing check that every act is present and that act 5 (conflicts) has real substance.
- Run the **Script quality gate (10/10)** above before generating any narration; show the scorecard.
- Curiosity-narrator tone: "Você sabia...?", "E o nome?", "Curiosidade das grandes:".

### Humanised narration (approved voice: Thalita)
- Microsoft **pt-BR-ThalitaMultilingualNeural** via `edge-tts`, `--rate=+4%`. The cloud server cannot reach the service: generate on the user's PC (Windows).
- **Thalita ALWAYS speaks Portuguese.** She is multilingual: if a sentence starts with an English title ("The Number of the Beast chega ao primeiro lugar no Reino Unido") she may read the whole sentence with an English accent (the user's complaint about "Reino Unido"). Rules:
  - Every sentence starts in Portuguese with the title in the middle: "Em mil novecentos e oitenta e dois, o disco The Number of the Beast chega...", "sai o disco Piece of Mind, com a música The Trooper...".
  - Generate **one sentence per MP3** (`segNN_KK.mp3`) with a Python script (`edge_tts.Communicate(...).save`, up to 15 retries). Here in the cloud, trim edge silence and join sentences with 0.25 s gaps into `aud/segNN.wav` (24 kHz mono).
  - You cannot hear the audio: ask the user to check English words and names.
- Flow: ask for access to `Desktop\Editor de Video com IA` (device_request_folder_access), write `segNN.txt` + a `.bat` there (installs edge-tts with `py -m pip`, generates the MP3s, retries on DNS failures), run it yourself (see "Running things on the user's PC"; fall back to asking the user to double-click it), then `device_stage_files`.
- Other voices to offer: Antonio, Francisca, and the Multilingual ones (Andrew, Ava) praised by the edge-tts community.

### Assembly
- 16:9: change `render.mjs` (viewport), `index.html` (canvas) and `W, H` in `main.js`. **1280x720 renders ~1 s/frame** (1080p ~2 s): warn about time (3 min ≈ 1 h; 5 min ≈ 1h40 at 720p).
- Script-generated shot plan (`tools/build.py`): runs `timing.py` per segment, builds the timeline (segments + 0.35 s + musical pauses) and finds cuts by **sentence keyword** (not sentence index; the aligner splits on commas). Writes `web/timing.js` with shots `{set, cam, a, b, light, p, m}`; `story.js` is generic.
- Reusable sets: brick street (Christmas lights/snow or dusk with double-decker bus and record shop), 70s living room with TV, dungeon with the band's namesake instrument, pub with small stage, facade with revolving door (line-up change gag: one leaves waving, another enters, drummer vanishes in a puff), garage with tape table, record room (vinyl or CD with dynamic label + line-up poster), arena with dynamic text screen, light beams and jumping crowd, runway with plane, Antarctica (snow, sea, glacier, red base huts, transparent dome with stage, 3D penguins).
- Dynamic texts (screen, poster, disc label) per shot via texture cache (`ttex`).
- Cards and counters applied after rendering (PIL + OpenCV → ffmpeg), no 3D re-render. Keep a `TEST=q1,q2` mode in the post script that writes only those frames as JPG to check before encoding.
- **Character faces (approved: "perfeito, adorei"):** in the project's `toonbase.js` the fringe (hat "hair") sits at `cut = crown + 0.30*HH` with a wavy, strand-like edge (`sin` curve, not a straight line). Eyebrows at `ey - 13*u` (in `(brim ? 17 : 13)`), on the skin just above the eyes, never on the hair. Apply right after setup and check in a close-up before rendering.
- Changing a character's look requires re-rendering everything: stop the render immediately, adjust, show a before/after and only then restart from zero.

### Instagram (Reels) version
- Follow the golden rule: **short, only the key hooks**. Reels over 3 min are not recommended to non-followers. Approved: **~60–90 s cut from the YouTube MP4** in vertical 1080x1920 **without re-rendering**, or a native 15–30 s vertical piece.
- **Cut:** whole narration segments (never mid-speech): hook/intro + the strongest curiosities (e.g. name origin, Eddie, burned records, the plane) + the first sentence of the closing (without "se inscreve"). Short white flash and 0.06–0.08 s audio fades at each join. Freeze the last good frame for the ending instead of showing the YouTube end card.
- **Layout:** the video itself blurred and darkened behind; the 16:9 scene at 1080x608 in the centre (y=656). Top: logo + "[BANDA]" + "A HISTÓRIA EM N SEGUNDOS" (N must match the real duration). Bottom: "História completa no YouTube / canal Curioso Som". Last 3 s: red "SIGA O CURIOSO SOM" card + comment question. Script: `ig.py`.
- **Posting:** the Windsor.ai for Social Media connector (account curioso_som, action `create_video_post`, publishes as a Reel) needs a **public MP4 URL**. Without one, post through Chrome with the Claude extension, or ask for a direct download link (Dropbox, Drive). Use the user's caption unchanged, show the finished Reel and only publish after their OK.
- Deliver a ~30 s sample for approval before the full video; render in `RESUME=1` blocks and deliver in parts if it takes more than an hour.
