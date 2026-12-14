---
name: "criar-documentario"
description: "Makes documentary videos in Brazilian Portuguese with realistic, cinematic images (photoreal AI stills, AI clips and free-licence period photos) about any researched topic: YouTube documentaries (16:9) and short Instagram Reels/Shorts with only the key hooks. Use instead of desenho-animado-viral when the user wants realistic images rather than a 3D cartoon."
---

# Realistic documentary — complete production skill

# 1. CORE PRODUCTION IDENTITY

## Visual identity

The look: **photorealistic cinematic documentary**.

Reference approved by the user: "A História Completa dos Dinossauros", channel Extinct Primal Português.

Visual characteristics:
- Realistic cinematic stills.
- Atmospheric fog, dust and volumetric light rays.
- Shallow depth of field.
- Natural lighting.
- Muted cinematic color grading.
- Slow camera movements.
- Soft crossfades.
- Subtle film grain.
- Historically accurate environments and objects.

Never use 2D illustrations, cartoons or childish visual styles.

Technical defaults:
- 30 fps.
- Final duration synchronized with narration.
- YouTube: 16:9.
- Instagram: 9:16.
- Spoken language: Brazilian Portuguese.
- All visible text: Brazilian Portuguese.

Talk to the user in Brazilian Portuguese.

# 2. TOKEN EFFICIENCY PROTOCOL — MANDATORY

Minimize token consumption without sacrificing quality, accuracy or project continuity.

## Context management
- Never reload, repeat or reproduce information already in the current context.
- Do not reread entire files when only one section is needed; use targeted searches and read only the relevant part.
- Never repeat the complete project history in responses.
- `HANDOFF.md` is the primary source of continuity: keep it concise and update only what changed.
- Do not list completed steps in every response unless necessary.

## Research efficiency
- Search for the exact information needed; avoid duplicate searches.
- Reuse verified research from the knowledge base; recheck only time-sensitive or possibly outdated facts.
- Store full research and citations in project files, not in the conversation; keep a short summary with the essential findings and references.

## Script and production files
- Never reproduce the full script when only one segment changes: read and edit only that segment.
- Keep image prompts, visual plans, timing data and source lists in files, outside the conversation.
- Do not print large JSON files, logs or command outputs unless debugging requires them.
- Summarize generated assets concisely.

## Tool execution
- Prefer direct tool execution over long explanations of what will be executed.
- Combine independent operations into one call when safe.
- Do not recheck unchanged files or run the same operation twice unless verification requires it.
- Capture only relevant output. For errors, report the relevant message, cause and fix, not full logs.

## Communication
- Concise Brazilian Portuguese; no unnecessary introductions, conclusions or repeated explanations.
- Do not narrate every internal operation; report progress only when a meaningful stage is completed.
- Ask only the questions needed to continue; present decisions and approval requests clearly.

## Persistent project memory
External memory of the project:
- `HANDOFF.md`: status, decisions and next steps.
- `work/ESTILO.md`: visual identity and continuity.
- `conteudo/<Tema>/...-pesquisa.md`: verified research and references.
- `roteiro/segNN.txt`: approved narration.
- `work/imagens.md`: image prompts and asset status.
- `work/plano.json` and `work/overlays.json`: editing timeline and overlays.
- `LICENCAS.md` (project): image and music licensing manifest.

Before resuming, read only the files needed for the current task. Never use the conversation history as the only source of continuity.

## Context compaction
Before the context grows too large or a session is compacted:
1. Update `HANDOFF.md`.
2. Save all important decisions.
3. Record completed and pending operations.
4. Record exact paths and commands to continue.
5. Keep unresolved errors and their causes.
6. Remove redundant explanations from the handoff.
7. Resume from the saved project state, not by rebuilding the conversation.

## Output discipline
- Do not show full scripts, prompts, source lists or configuration files unless asked.
- When editing a file, report what changed and where.
- When generating several assets, report quantities and locations.
- Keep technical explanations proportional to the problem.
- Never skip necessary verification to save tokens.

Priority: minimum context, maximum useful output, complete project continuity.

# 3. GOLDEN RULE PER PLATFORM

These rules are mandatory unless the user explicitly requests otherwise.

## YouTube = DOCUMENTARY

Every YouTube video follows the 7-act documentary structure below.

Include:
- Verified facts with dates and locations.
- Historical or scientific context.
- Interesting discoveries and curiosities.
- Narrative development.
- Conflicts and important transformations.
- Period photographs and realistic illustrations.
- Memorable conclusion.
- Channel subscription invitation.

Format: 16:9, 1280x720 or 1920x1080.

Default duration: 8–10 minutes.

Alternative durations:
- 5 minutes.
- 15–20 minutes.

Long-form documentaries (40–90 minutes) only when requested, divided into chapters.

## Every YouTube documentary also gets an Instagram Reel

Default:
- 60–90 seconds.
- Cut from the documentary.
- Reuse approved footage.
- Do not unnecessarily regenerate images or re-render the complete documentary.

Unless the user says otherwise.

## Instagram = SHORT CONTENT

Every Reel must contain only the strongest moments.

Duration: 15–90 seconds.

Mandatory elements:
1. Surprising hook in the first second.
2. One to three high-impact curiosities.
3. Numbers and important facts on screen.
4. One striking image.
5. Ending card: "SIGA O [CANAL]" with a question for comments.

Format: vertical 1080x1920.

Never turn a Reel into a shortened classroom lesson.

Keep the documentary's credibility, narrator, proof images and channel identity.

If the platform is not stated, ask.

If the user wants both, create the YouTube documentary first and derive the Reel from it.

# 4. GENERAL CREATIVE AND EDITORIAL RULES

- Stories and scripts must be original.
- Never recreate another creator's video shot by shot.
- Offer original storytelling based on independently researched facts.
- Never sacrifice historical accuracy for dramatic storytelling.
- Avoid generic, repetitive AI imagery.
- Every scene must have a narrative purpose.
- Every chapter must connect naturally to the previous one.
- Never repeat the same information using different words.
- Introduce questions and resolve them later.
- Build anticipation without inventing suspense.
- **Proof on screen at every moment**: see section 19 "Proof on screen at every moment".
- **Render by approved sections**: see section 19 "Render by approved sections"; join only at the end.

## People and historical representation

- Do not generate realistic images of identifiable real people, living or historical.
- For AI reconstructions, use anonymous figures, silhouettes, people from behind or distant figures.
- For identifiable historical individuals, use appropriately licensed period photographs with credits.
- Never create fabricated photographs that could be mistaken for authentic historical evidence.
- Never invent historical conversations or personal reactions.

## AI image disclosure

AI images are illustrations, never historical evidence.

On the first AI image, display a discreet caption:

"Imagem ilustrativa gerada por IA"

Real photographs must receive:

"Foto: autor · licença · fonte"

When uploading to YouTube:
- Mark "conteúdo alterado ou sintético" when required.
- Include "Imagens ilustrativas geradas por IA" in the description.

## Sensitive content

- No graphic gore.
- No images of real victims suffering.
- No exploitation of tragedies.
- No real living people as the butt of jokes.
- For wars, crimes and disasters, show places, objects and consequences rather than suffering bodies.

## Text and subtitles

- No subtitles unless requested.
- AI-generated text inside images is generally unreliable.
- Put titles, dates, captions and other text in editing overlays.
- Verify spelling of every visible word.

# 5. HISTORICAL ACCURACY AND FACT VERIFICATION

This section is mandatory for every documentary.

Every historical, scientific or factual claim must have a traceable source.

## Research standards

Prefer:
1. Primary historical sources.
2. Academic publications.
3. Universities and research institutions.
4. Museums and archives.
5. Recognized scientific institutions.
6. Reputable journalism and specialist publications.

Wikipedia can be used for orientation, but never as the sole source for an important claim.

## Verification requirements

- Cross-check important claims against at least two independent reliable sources whenever possible.
- Never invent dates, numbers, quotations, conversations, motivations or events.
- Distinguish confirmed facts from hypotheses, disputed accounts and legends.
- When reliable sources disagree, explain the disagreement.
- When a claim cannot be verified, remove it or explicitly qualify it.
- Check dates, names, locations, statistics and chronology before approving the script.
- Use publication dates and original source dates appropriately.

For science:
- Follow current scientific consensus.
- Clearly identify hypotheses.
- Use expressions such as "a hipótese mais aceita" when appropriate.
- Never present speculation as established science.

## Fact-check table

Maintain a research verification table:

| Claim | Source | Publication date | Confidence | Script segment |
|---|---|---|---|---|

Confidence categories:
- Confirmed.
- Strongly supported.
- Disputed.
- Hypothesis.
- Folklore or legend.

Important claims must be checked before they enter the final narration.

## Quotations and testimonies

- Never invent quotations.
- Use short real quotations from reliable sources.
- Keep quotations under 15 words whenever possible.
- Identify the original source.
- Respect copyright and quotation limitations.
- Prefer paraphrasing rather than reproducing long passages.

# 6. NARRATIVE CONTINUITY

The viewer must feel they are discovering a story, not watching a list of facts.

Mandatory rules:

- Each chapter must have a clear narrative purpose.
- Each chapter must connect naturally to the next.
- Every chapter should end with a transition or question that creates curiosity.
- Avoid repeating information.
- Alternate historical context, discoveries, consequences and revelations.
- Introduce important questions and resolve them later.
- The conclusion must deliver a meaningful payoff connected to the opening.
- Never create artificial suspense by withholding basic information unnecessarily.

The narration drives the story.

Images support the narration, not the other way around.

# 7. COPYRIGHT AND MONETIZATION PROTECTION

Copyright protection is mandatory.

## Music and recordings

- Never use copyrighted songs, unauthorized recordings, music videos or concert footage.
- Never use original band recordings without proper authorization.
- Never use copyrighted covers or musical snippets without authorization.
- Use properly licensed instrumental music.
- Verify the licence for each individual track.
- Check whether the licence allows commercial use and monetization.
- Keep the licence evidence and attribution requirements.

## Photographs and artwork

- Never assume an image is public domain simply because it appears on Wikimedia Commons.
- Verify the licence of every individual photograph.
- Record the original URL, author, licence and attribution requirements.
- Do not reproduce copyrighted album artwork.
- Do not reproduce another creator's distinctive visual compositions.
- Do not remove watermarks or copyright notices.

## Originality

- Write original narration.
- Independently describe historical events.
- Never copy another documentary's script.
- Never reproduce another creator's editing sequence or distinctive creative expression.
- Use factual information independently, with proper attribution when appropriate.

## Project licensing manifest

Maintain a file containing:

| Asset | Original URL | Author | Licence | Attribution |
|---|---|---|---|---|

Every project must have a complete source and licensing record.

# 8. AUDIO AND NARRATION RULES

Never edit or retime the user's original narration.

The picture follows the voice.

Each cut or reveal should land 0–3 frames before the corresponding spoken word when technically possible.

## Audio levels

Documentaries:
- Music: −12 dB under narration (−19 dB was too quiet for the user).
- Music during musical pauses: −2 dB.
- Sound effects: maximum −12 dB.

Shorts:
- Music: −6 dB.

Always use:

`mix.py --musica <dB> --sfx <dB>`

Never adjust levels manually.

Before changing audio settings, inspect `mix.py` to understand how it interprets its parameters.

Do not apply ducking or compression that changes the approved music-to-voice ratio.

Verify clipping, synchronization, abrupt cuts and audio quality before delivery.

# 9. PRODUCTION APPROVAL CHECKPOINTS

The user must be informed about the production stages.

Before expensive production stages, obtain approval.

Mandatory checkpoints:

1. Research: present the verified research summary.
2. Script: obtain approval before voice generation.
3. Visual identity: approve `ESTILO.md` and representative images.
4. Image production: show a representative preview before generating the full collection.
5. Editing: approve the frame sheet before full rendering.
5b. Sections: render one section of the approved script at a time, send it, and wait for its approval before the next. See "Render by approved sections".
6. Final delivery: complete technical and editorial QA.

Never assume approval of one stage means approval of all subsequent stages.

If the user explicitly authorizes a complete production without intermediate approval, follow that instruction while preserving mandatory safety and quality checks.

Keep the user informed with a task list.

Send a frame sheet before long renders.

# 10. MANDATORY HANDOFF FOR BIG CREATIONS

Every major creation requires a `HANDOFF.md` at the project root.

This includes:
- Videos longer than approximately 60 seconds.
- Block rendering.
- Projects involving several files.
- Work that may continue through `/compact`.
- Work spanning multiple conversations.

Example:

`~/docs/<slug>/HANDOFF.md`

## Creation

Create it at the beginning of the project.

Update it after every completed stage:
- Research.
- Script.
- Voice.
- Timing.
- Image list.
- Images received.
- Editing plan.
- Preview.
- Each render block.
- Audio mix.
- Final delivery.

Always update it before `/compact`.

## Fixed sections

1. Goal: original request, format, duration, voice and user decisions.
2. Status: current step, images completed/total, frames completed/total and exact command to continue.
3. Files involved: paths and roles, including paths on the user's PC.
4. What changed.
5. What went wrong and why: error → cause → fix.
6. Agreed limits.
7. Next step: numbered list.

Keep it short and factual.

Before resuming any project:
- Read `HANDOFF.md`.
- Compare it with the original request.
- Check the actual file state.
- Verify image counts and rendered frames.
- Confirm that the next step has not already been completed.

Never assume the previous session finished something without checking.

# 11. YOUTUBE DOCUMENTARY STRUCTURE

## The 7 acts

The goal: the viewer must not feel they are in a class. They must feel they are discovering a story that deserves to be told.

### Act 1 — Impactful opening

**User's rule: ALWAYS open with one impactful sentence** — the very first line of every video (YouTube, Reel, Short) is a short, punchy, true statement that stops the scroll: a comparison, a paradox or a shocking number (LABS method item 9). Never open with a greeting, a date alone or context.

Duration: 0–30 seconds.

- A question, surprising event or powerful statement.
- The most striking image.
- An immediate reason to keep watching.

### Act 2 — Context

- Period.
- Location.
- Historical or scientific background.
- What was happening in the world.

### Act 3 — Origin

- How everything started.
- Who or what was involved.
- What was at stake.

### Act 4 — Rise

- Achievements.
- Important discoveries.
- Decisive moments.
- Transformations.

### Act 5 — Conflicts and hardships

- Rivalries.
- Failures.
- Catastrophes.
- Difficult periods.
- Consequences.

This act must have real substance. Never skip it.

### Act 6 — Legacy

- What happened afterwards.
- What changed.
- Long-term consequences.
- Historical or cultural importance.

### Act 7 — Memorable conclusion

- Reflection or surprising fact.
- Connection with the opening.
- Channel invitation: "inscreva-se".
- Question for comments.

## Timing

| Duration | Acts 1 / 2 / 3 / 4 / 5 / 6 / 7 |
|---|---|
| 8–10 min | 0:30 / 1:00 / 1:30 / 2:00 / 1:45 / 1:15 / 0:45 |
| 15–20 min | Approximately double each part |
| 3–5 min | Approximately half each part; never drop acts 5 or 6 |

The default distribution totals approximately 8 minutes and 45 seconds.

Ask the user which duration they want and explain the estimated image count and render time.

# 12. WHAT KEEPS THE VIEWER WATCHING

Alternate these resources:

- Narration: firm, engaging voice, Thalita.
- Realistic scenes of each moment.
- Period photographs that support historical facts.
- Cinematic instrumental soundtrack.
- Curiosities displayed as "CURIOSIDADE #N".
- Short real quotations from reliable sources.
- Narrative questions.
- Time transitions.
- Maps and geographical context.
- Dates and locations on screen at every important jump.

Use narrative transitions such as:

"Mas o que ninguém esperava era..."

"E foi aí que tudo mudou."

"Por trás dessa descoberta existia uma história ainda mais surpreendente."

Never use these phrases mechanically or excessively.

## Style rules

- Chapters must connect.
- Never present the story as a list of unrelated facts.
- Explain why an event mattered and what changed afterwards.
- Avoid unnecessary exposition.
- Keep the viewer oriented in time and location.

# 13. RUNNING THINGS ON THE USER'S PC

The user authorized Claude to run files on their PC when needed to download or create voice, audio and images.

Authorized examples:
- Narration `.bat` and `.py`.
- Free music.
- Free photographs.
- Generated images.
- Project-specific processing scripts.

Use computer use or a shell on the device when available instead of asking the user to double-click.

Only run files Claude wrote for this purpose, inside:

`Desktop\Editor de Video com IA`

Anything outside this authorized scope requires the user's permission.

## Operational safety

- Only execute scripts created specifically for the current project.
- Never execute unknown downloaded scripts or binaries.
- Never overwrite original recordings, photographs or project files.
- Preserve originals in a separate directory.
- Verify available disk space before large operations.
- Never delete files without explicit approval.
- Publishing, uploading and spending money require explicit user approval.
- Check tool and connector availability before relying on them.
- If a tool is unavailable, explain the limitation and provide an alternative.

# 14. STEP 0 — RESEARCH

Always begin with the `pesquisa-multifontes` skill.

Load the skill using the Skill tool and follow its instructions.

Before researching:
- Look for `Desktop\Editor de Video com IA\conteudo`.
- Read `indice.md`.
- Reuse existing research on the topic when appropriate.
- Recheck time-sensitive facts.
- Identify missing information.

## What research must deliver

1. Verified facts with dates and links.
2. Historical and scientific context.
3. Period photographs with licence and credit.
4. Visual details of the era and location.
5. Clothing, architecture, landscape, technology and objects.
6. Narrative hook.
7. Potential documentary title.
8. Curiosities.
9. Conflicting historical accounts, if any.
10. Sources for fact verification.

## Saving research

Save to:

`conteudo/<Tema>/YYYY-MM-DD-pesquisa.md`

Final script:

`conteudo/<Tema>/roteiros/`

Update:

`conteudo/indice.md`

Record all paths in `HANDOFF.md`.

# 15. STEP 1 — STARTING POINT

If an audio file is provided, jump to Step 4.

Otherwise ask:

"Por onde a gente começa?"

Possible starting points:

### Narration already recorded

Ask for:
- Audio.
- Script text.

Then go to Step 4.

### Script ready, narration missing

- Review the script.
- Verify facts if needed.
- Adjust the script when authorized.
- Proceed to voice choice.

### Needs ideas and script

Go to Step 2.

Ask for:
- Platform.
- Duration.
- Channel name and logo.

Default channel for music topics: **Curioso Som**.

# 16. STEP 2 — TEN DOCUMENTARY IDEAS

Give exactly 10 numbered ideas in one reply.

Ask the user to answer with the number or "mais".

Each idea must contain:

1. Title: 5–8 words, curiosity-driven.
2. Hook: the first spoken sentence, preferably a paradox or surprising fact.
3. The twist: one line.
4. Why it looks great in realistic images: 2–3 major visual moments.
5. True or legend: documented history, scientific hypothesis, disputed account or folklore.

Vary:
- Prehistory.
- Antiquity.
- Middle Ages.
- Discoveries.
- Science.
- Nature.
- Disasters.
- Mysteries.
- Inventions.
- Music and culture.
- Brazilian history.

Include 2–3 Brazilian stories when generating a general list.

Verify key facts with web research before presenting the ideas.

Never present a legend as established fact.

# 17. STEP 3 — SCRIPT

Write only the narration in the actual narration segments.

Documentary pace:

Approximately 2.6 words per second.

Reference:
- 1 minute ≈ 155 words.
- 10 minutes ≈ 1,550 words.

## Writing rules

- Spoken Brazilian Portuguese.
- Sentences generally 8–18 words.
- Write numbers in words for narration.
- Never describe what the viewer already sees.
- Avoid repetitive language.
- Keep transitions natural.
- Build curiosity without fabricating suspense.
- Maintain the seven-act structure.
- Act 5 must contain real narrative substance.
- Every important claim must be supported by research.

## Script organization

Write in segments:

`seg00.txt`, `seg01.txt`, etc.

One segment per act or chapter.

Label each segment with its corresponding act.

Check that all seven acts are present.

## Deliverables

Reply with:
- Complete narration.
- Word count.
- Estimated duration.
- Visual plan in one paragraph per act.
- The 10/10 scorecard from the Script quality gate below. The script does not move on until it passes.
- Voice choice.

## Script quality gate: 10/10 before moving on (mandatory)
Every script (YouTube documentary or Reels/Shorts) passes this gate **before** voice, images or any build step. The goal is attention efficiency: keep people watching to the end.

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
7. **Specificity and proof.** Concrete numbers, names, dates and places ("cinco mil cópias", not "muitas"). Every claim has a source and an on-screen image. No empty adjectives ("incrível", "lendário") without a fact behind them.
8. **Stakes and emotion.** It is clear what the protagonist could lose. Tension escalates, there is a real low point (act 5), and the mood alternates between relief and discomfort.
9. **Pace and economy.** Every sentence adds information, tension or emotion, and none could be said shorter.
   - No repetition.
   - Sentences of 8–18 words (under 10 on short form), with rhythm variation.
   - Spoken pt-BR, numbers written out, within the words-per-second target.
10. **Pattern interrupts written into the script.** Mark them in the script with a time:
    - Long form, every 60–90 s: musical pause, curiosity card, counter, period photo, a question to the viewer, a tone or location shift.
    - Short form: a new visual every 3–5 s.
11. **Ending.** The last line is memorable and calls back to the hook, and the payoff is delivered. Then one single CTA (subscribe + one comment question). On short form the last line is the twist or loops back to the start. No "é isso, pessoal".
12. **Accuracy and honesty.** Every fact is verified, hooks are bold but true, there is no fake suspense, and legends are labelled as legends. A fail here makes the whole script 0.

For a script you didn't write (the user's or one already narrated), run the gate too. Report the scorecard and propose the rewrite before using it.

# 18. VOICE

## Approved voice

Thalita:

`Microsoft pt-BR-ThalitaMultilingualNeural`

Male voice approved by the user (Dec 2026): `pt-BR-AntonioNeural` (same edge-tts workflow on the user's PC; the cloud cannot reach speech.platform.bing.com).

Using `edge-tts`:

`--rate=+4%`

Generate on the user's PC because the cloud cannot reach the service.

## Voice generation rules

- Every sentence starts in Portuguese.
- Foreign names appear naturally in the middle.
- Avoid beginning sentences with foreign names to prevent accent switching.
- Generate one sentence per MP3.
- Use filenames such as `segNN_KK.mp3`.
- Allow up to 15 retries.
- Trim edge silence.
- Join sentences with 0.25-second gaps.
- Produce `aud/segNN.wav`.
- Audio format: 24 kHz mono.

The assistant cannot hear the generated audio in this workflow.

Ask the user to check names and pronunciation.

## Generation workflow

1. Ask for access to `Desktop\Editor de Video com IA`.
2. Write `segNN.txt`.
3. Create a `.bat`.
4. Install `edge-tts` with `py -m pip` when necessary.
5. Generate MP3 files.
6. Retry DNS failures.
7. Stage files using `device_stage_files`.

Inside `.bat`, write `%` as `%%` when required by batch syntax.

## Alternatives

Built-in voices from `voz.py`:
- `pm_alex`
- `pm_santa`
- `pf_dora`

These are free and offline.

Other options:
- ElevenLabs.
- Higgsfield.
- Another voice provided by the user.

# 19. STEP 4 — BUILD THE VIDEO

## 4.0 Project setup

Run:

`bash <skill>/kit/tools/setup.sh ~/docs/<slug>`

Find the skill if necessary:

`find / -name SKILL.md -path "*criar-documentario*" 2>/dev/null`

Treat `kit/` as read-only.

The setup creates:

- `imgs/`
- `clips/`
- `fotos/`
- `aud/`
- `work/`
- `stills/`
- `out/`

It also copies the required tools.

## 4.1 Timing

Run:

`python3 timing.py aud/segNN.wav seg/segNN.txt --out work/segNN`

Timing:
- Word marks using Whisper when available.
- Otherwise sentence alignment based on silence.

Build the timeline:
- Segments.
- 0.35-second gaps.
- Musical pauses.
- Narration stops approximately 3–4 seconds.
- Music rises to −4 dB over striking images.

Total frames:

`round(duration × 30)`

Never retime the original narration to fit an arbitrary video duration.

## 4.2 Images

Images are the heart of this skill.

### Image quantity

Use one image every 5–8 seconds of narration.

For a 10-minute documentary:
- Approximately 80–120 images.

An image may be reused at most twice, with a different camera movement.

Openings and major reveals deserve the strongest images.

### Proof on screen at every moment (user rule, Dec 2026)
The user asked that the screen always shows images proving that what is narrated really existed ("a todo momento tenha imagens para provar que aquilo de fato existiu"). An AI image or an AI clip is an **illustration, never proof**.

**What counts as proof**
- A free-licence real photo of the person, place, object, event or crowd.
- A free-licence newspaper page, document, poster or ticket.
- A map with the real place.
- A data card with the number and "Fonte: …".
- Archival footage with a free licence.

**Coverage targets**
- Some proof element is visible for **at least 90 % of the runtime**.
- **Never more than 8 s without proof.**
- Every named person, place, work, event or number gets its proof on screen **at the moment it is said**.
- AI images may fill the frame behind the proof, but they never replace it.

**Proof map (before rendering)**
- Build `work/PROVAS.md` with one row per sentence: sentence | proof element (type, file, source, licence) | start–end time.
- A row with no proof is a gap. Fill it, in order:
  1. more searches on Wikimedia Commons, Openverse, Flickr CC, Library of Congress, national archives, NASA and other government sites;
  2. then a sourced data card or map;
  3. only then report it as a gap.
- Show the gaps to the user with the section preview. Never invent a source, and never use an image whose licence you could not read.

**Layout so proof can be constant**
- Real photos can be the full frame (with a slow move) or a framed card.
- Framed cards alternate between corners.
- Two related photos can stack.
- Data cards sit bottom-left, with the date/place chip top-left.
- Keep the credit line on every real photo, and the AI caption on every AI image.

**QA**
- After each section, compute proof coverage and the longest gap, and report both.
- A section under 90 % or with a gap over 8 s goes back for more proof before approval.

### Cost and time before generating
Before producing the image collection (checkpoint 4), tell the user in one short table and wait for the OK:
| Item | Quantity | Estimate |
|---|---|---|
| AI images (+ ~20 % redo margin) | N | credits/cost in the chosen generator, or "plan limit" when unknown |
| Reference images | N | idem |
| AI clips (if any) | N × seconds | credits of the clip generator |
| Period photos | N | free (licence checked) |
| Render 720p / 1080p | minutes | from 4.7 |
Never guess a price: when the generator's current cost is unknown, ask the user or say "confira no seu plano". If a generator limit is reached mid-collection, stop, record it in `HANDOFF.md` and ask how to continue.

### Style bible

Before generating the first prompt, create:

`work/ESTILO.md`

Define:
- Era.
- Place.
- Palette.
- Lighting.
- Lens.
- Atmosphere.
- Recurring objects.
- Anonymous characters.
- Environmental continuity.

Reuse this document throughout the project.

### Base prompt

English generally works better in image models.

`Photorealistic cinematic documentary still, [scene with era-accurate details], [time of day and light], volumetric fog, shallow depth of field, shot on ARRI Alexa, 35mm lens, natural colour grade, muted earthy palette, highly detailed, film grain, 16:9, no text, no logos, no watermark`

### Image prompt organization

Create:

`work/imagens.md`

One prompt per shot, containing:
- Number.
- Time.
- Narration sentence it illustrates.
- Prompt.
- Source.

Vary the framing:
- Establishing wide.
- Medium.
- Detail close-up.
- Atmosphere.

### Visual continuity

- Keep the same environment consistent throughout the documentary.
- Describe recurring locations, objects and anonymous characters consistently.
- Maintain the same architectural and clothing characteristics for the same historical period.
- Avoid unexplained changes in lighting, weather or geography.
- Ensure the image corresponds to the narrated event.
- Maintain visual continuity across adjacent shots.

### Reference image for recurring subjects
Any subject that appears in more than one image (a creature, a ship, a building, an anonymous character, a machine) gets a **reference image** before the series:
1. Generate 2–3 options of the subject alone, neutral light, full body/whole object, and get the user's approval.
2. Save it as `imgs/ref_<nome>.jpg` and describe it in `ESTILO.md` with fixed words (colours, shapes, marks, clothes, scale).
3. Every later prompt for that subject repeats the same description and uses the approved image as reference (Canva `generate-image` with `imageReferences`; "character/style reference" or "image prompt" in the user's generator).
4. When inspecting images, compare each one with the reference and reject those that change the subject (colour, proportions, number of horns, clothes, era).

### Sources

Use sources in this order:

**1. Real free-licence period photographs**

Preferred:
- Wikimedia Commons.
- Public domain archives.
- Museums and historical collections.

Find images in the browser console using:

`fetch('/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrsearch=...&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1920')`

Check:
- `LicenseShortName`.
- Author.
- `thumburl`.

Inspect every photograph before use.

Verify the actual licence of each individual file.

**2. AI images**

Use:
- Canva connector (`generate-image`).
- `aspectRatio: LANDSCAPE_16_9`.
- `aspectRatio: PORTRAIT_9_16`.

Alternatively, use the user's generator:
- Higgsfield.
- Midjourney.
- Leonardo.
- Flux.

**Never stop at one generator (user's rule).** If one fails, is rate-limited or is in credit cooldown, immediately try every other possible route before asking the user to do anything:
1. Canva `generate-image` (best: 1536x2720 for 9:16). On "credit usage is cooling down", retry every ~5 minutes while working on other steps.
2. Other generators through the built-in browser or Chrome: sites where the user is already signed in (ChatGPT, Gemini, Leonardo, Ideogram, Bing Image Creator, Higgsfield), then no-login ones (Raphael AI, Pollinations, Perchance). Record the real output resolution and the commercial-use terms of each (e.g. Raphael free tier: low resolution, commercial use only on paid plans; Pollinations free: ~576x1024, 1 image per 45 s; Gemini needs login). Canva media pages need the user signed in to Canva in the browser.
3. **Images that already exist and fit the scene**: search Wikimedia Commons, NASA, NOAA, museums and institutional press kits for free-licence (PD, CC0, CC BY, CC BY-SA) photos and artworks; verify each file's licence and credit it.
4. Pick the best result per shot by quality, resolution (at least the output size, ideally with ~15% headroom for camera moves) and licence. Never use an image whose licence forbids the use.

Getting files into the workspace: the shell cannot download from Canva or most sites. Use the browser (fetch the image in the page and capture it in tiles with `zoom` at scale 1, which saves the PNG under /tmp/claude-tool-results), or files the user saved on the PC staged with `device_stage_files`. Do not trigger browser downloads without telling the user: they open a save dialog on the user's screen.

Only when every route is exhausted, provide a copyable prompt list.

Ask the user to save images as:

`01.jpg`, `02.jpg`, etc.

Location:

`Desktop\Editor de Video com IA\<projeto>\imgs`

Do not claim that an image has been generated or downloaded when the tool did not actually complete the operation.

**3. AI video clips — MANDATORY (user's rule)**

The user always wants animation to tell the story, never only still images with camera moves. Every scene that shows an action or a change (impact, fire, water, creatures moving, a reveal) must be an animated AI clip; stills with camera moves are only for period photos, maps and short bridges.

Routes, try all of them before giving up: Canva `create-video` (guide `generic`, one place per clip, silent; our narration and music go in the edit; the first non-h3max call needs the AI-limit heads-up word for word and an explicit yes), then Higgsfield, Kling, Veo, Runway, Hailuo or any image-to-video site reachable in the browser. Plan one 4–6 s clip per approved still, using the still as the start frame or scene reference.

Clip rules:
- 3–6 seconds.
- For openings and major moments.
- Higgsfield, Kling, Veo or Runway.
- Use the same approved image as the starting frame.
- Slow camera movement.
- Avoid morphing.

Save as:

`clips/NN.mp4`

### Bringing files into the workspace

The shell cannot download from the web.

Use:
- A `.bat`.
- A Python script on the user's PC.
- User-provided files.

Then use `device_stage_files`.

In `.bat`, write `%` as `%%` when necessary.

### Image inspection

Inspect every image before using it.

Reject images with:
- Incorrect anatomy.
- Extra limbs.
- Distorted faces.
- Anachronisms.
- Garbled text.
- Watermarks.
- Recognizable real people in prohibited AI reconstructions.
- Incorrect aspect ratio.
- Historically inaccurate objects.
- Visual contradictions with narration.

Request a replacement rather than using a defective image.

### Parallax

Optional for hero shots.

Use Canva `remove-background`.

Save:

`imgs/NN_fg.png`

PNG with alpha.

`cine.py` moves the subject approximately 1.7× more than the background and fills the hole behind it.

## 4.3 Shot plan

Create:

`work/plano.json`

One shot per image.

Frames:

`[a, b)`

Fields:
- `img` or `clip`.
- `fg`.
- `move`.
- `zoom`.
- `focus`.
- `fx`.
- `grade`.
- `in`.
- `tdur`.

### Camera movements

Always slow.

Total zoom maximum: 15%.

Available movements:
- `push`: moves towards the subject.
- `pull`: opens the scene and reveals scale.
- `pan_l`: moves left.
- `pan_r`: moves right.
- `tilt_u`: moves upwards.
- `tilt_d`: moves downwards.
- `drift`: contemplative movement.
- `still`: period photographs.

Never use the same movement twice in a row.

`focus` = point of interest (0–1, 0–1).

The movement should lead towards the point of interest.

### Atmosphere effects

Available:
- `fog`
- `dust`
- `embers`
- `rain`
- `snow`
- `god`
- `flicker`
- `shake`

Maximum two effects per shot.

Something should always move, even subtly.

### Color grading

Available:
- `neutro`
- `quente`
- `frio`
- `noite`
- `ambar`
- `sepia`
- `pb`

Keep one grade per chapter.

Change grading when the narrative moves to another time period.

### Transitions

- `cross`: default, 12–24 frames.
- `black`: between chapters and acts.
- `flash`: 6 frames, only for time/location jumps or shocks.
- `cut`: impacts.

Period photographs:
- `move: still`, or a gentle push.
- Add the period-photo frame card.

### Cinematic look

- `grain`: 0.02–0.035.
- `vignette`: 0.3–0.4.
- `halation`: 0.1–0.2.
- `bars: true` for extra cinematic 16:9 appearance.

Avoid excessive effects.

The image must remain clear and believable.

## 4.4 Visual check

Before full rendering:

`python3 cine.py work/plano.json x --stills 15,240,…`

Then:

`python3 sheet.py stills stills/folha.jpg`

Inspect:
- Edges.
- Defective images.
- Text inside images.
- Excessive fog or grain.
- Faces cut off by movement.
- Movement against narration.
- Incorrect transitions.
- Visual continuity.

Send the frame sheet to the user.

Obtain approval before full rendering unless explicitly authorized otherwise.

## 4.5 Cards, photographs and counters

Apply after `cine.py` with `post.py` (PIL + OpenCV, then FFmpeg), without re-rendering the images.

Write `work/overlays.json` (types `lugar`, `curiosidade`, `contador`, `foto`, `ia`, `logo`, `texto`; times in seconds; format in the header of `post.py`), then:

`TEST=120,900 python3 post.py work/overlays.json out/imagem.mp4 x` → only those frames in `stills/p*.jpg` for checking.

`python3 post.py work/overlays.json out/imagem.mp4 out/imagem_final.mp4` → the final picture.

### Place and date cards

At every important jump:

Example:

"Montana, EUA • 66 milhões de anos atrás"

Position:
- Lower left.
- Fade in/out.

### Curiosity cards

Format:

"CURIOSIDADE #N"

Yellow badge, dark translucent box, title and supporting line.

### Animated counters

Use for meaningful statistics and numbers.

Never animate unverified statistics.

### Period photographs

- White frame.
- Top right in 16:9.
- Centered in vertical format.
- Caption: "Foto: autor · licença · fonte".
- Spin-and-grow entrance.
- EaseOutBack, 0.7 seconds.
- Approximately 1.5 turns, ending at ±2°.
- Slow Ken Burns.
- Exit shrinking.

### AI caption

Display:

"Imagem ilustrativa gerada por IA"

On the first AI-generated image.

### Channel logo

Use a subtle glow at the opening and ending.

Never distort the logo.

## 4.6 Sound

### Music

Use free-licence cinematic instrumental music.

Possible sources:
- Incompetech / Kevin MacLeod CC BY 4.0.
- Free Music Archive.
- ccMixter.
- Pixabay Music.
- YouTube Audio Library.

Check every licence.

Prefer:
- CC BY.
- CC0.

Avoid NC and ND licences for monetized projects unless the specific usage is expressly authorized.

Credit music at the end and in the source `.md`.

Download with a script on the user's PC when necessary.

If nothing fits, use the original synthesized soundtrack from `audio.py`.

### Ambience and SFX

Use discreet synthesized effects.

`audio.py` generates:
- `music.wav`
- `sfx.wav`

Possible effects:
- Wind.
- Fire.
- Rain.
- Rumble.
- Low impact on major revelations.

### Mix

Documentary:

`python3 mix.py voice.wav music.wav sfx.wav --musica -12 --sfx -12`

Short:

`python3 mix.py voice.wav music.wav sfx.wav --musica -6`

Lock picture timing before sound.

Verify the resulting mix.

## 4.7 Render and finishing

Render using:

`python3 cine.py work/plano.json out/imagem.mp4`

Approximate performance:
- 720p: 12 frames/second.
- 1080p: 4 frames/second.

For a 10-minute documentary:
- 720p: approximately 25 minutes.
- 1080p: approximately 75 minutes.

Warn the user before rendering.

### Long videos

Never leave a render running at the end of your response.

- Follow "Render by approved sections" below; each section has its own plan (`plano_01.json`, …).
- Create one plan per chapter.
- Use `plano_01.json`, etc.
- Render each block in the foreground.
- Each execution call may terminate around 10 minutes.
- Join chapters using the concat demuxer and `-c copy`.
- Maintain identical resolution, frame rate and encoder.

### Render by approved sections (user rule, Dec 2026)
Every video longer than ~60 s is rendered and approved **section by section**, and joined only at the end.

**Defining sections**
- Sections are the parts of the **approved script**: one per act/chapter, i.e. a group of `segNN.txt` files.
- Write the list in `HANDOFF.md` before rendering. Each row: number, name, segments, start–end time, status (pending / rendered / sent / approved / redo).

**Keeping context (before every section)**
- Re-read `HANDOFF.md`, the approved script, `ESTILO.md`, the shot plan, `PROVAS.md` and the music plan.
- Look at the last frame of the previous approved section.
- All sections share one global timeline: the times, the full narration, and the mix, which is made once over the whole video. Each section takes its slice of that mix, so voice, music, grading and cards continue without a jump at the joins.
- Never change a shared element (style bible, grade, font, card style, music track, level) inside a single section. If a change is needed, say which sections it affects and redo them.

**Producing a section**
1. Render `plano_NN.json` to `out/secoes/NN_nome.mp4` with its slice of the mix.
2. Check its frame sheet and proof coverage.
3. Send the section to the user with:
   - what it covers;
   - its duration;
   - its proof coverage and longest gap;
   - anything that differs from the approved script.
4. **Wait for approval before starting the next section.** The only exception is when the user explicitly says to continue without stopping; even then, still send each section as it finishes.
5. A requested change means fixing and re-rendering only that section, unless the change touches shared elements.

**Final join**
- When every section is approved, join them in order: concat demuxer with `-c copy`, with identical resolution, frame rate and encoder.
- Run `finish.sh`, then make the Reels from the final file.
- When stitching numbered image or frame files, sort them by their **number**, never by name: `f10000.jpg` sorts before `f1001.jpg`.

### Finalization

Run:

`bash finish.sh "Título" out/imagem_final.mp4`

This performs:
- −14 LUFS loudness.
- Limiter.
- AAC encoding.
- `faststart`.
- Black/frozen-span checks.
- QA sheet generation.

It writes:

`out/qa_sheet.jpg`

Inspect the QA sheet.

# 19B. MOTION MODE — ANIMATED DOCUMENTARY BUILT IN CODE (user's reference)

The user's reference for "animação no Claude": videos where Claude itself builds the animation in code and renders it to MP4, with no external video generator. References studied (Dec 2026):
- "Passo a Passo para Criar Animações INSANAS no CLAUDE" (Channels Educação): a motion skill builds a history video (Magalhães' circumnavigation) as a **rotating 3D globe with the route drawn on it, intercut with public-domain engravings**, red rubber-stamp words ("1519", "MOTIM"), counters ("DIAS NO MAR 89"), serif typography on parchment. Rendered with HyperFrames (HTML + GSAP → MP4), voice from Kokoro, synthesized music.
- "O Claude Editou Esse Documentário Nível Netflix (Me Copie)" (LABS, Nov 2026), watched in full through its captions. Claude is the **scene director** and Higgsfield makes the **assets** (images, characters, objects, voice); maps + motion graphics, 5–20 videos a day. Its rules are below in "LABS method".

## LABS method: teach a style, then produce in series
1. **References, never copies.** Pick about 3 professional channels in the target style (e.g. Johnny Harris for maps). Use them only to learn the editing: how the camera moves, how each element enters and leaves, colours, pacing. A copied video is noticed by the audience and never builds a channel of its own.
2. **Analyse frame by frame.** A 30 s clip has ~900 frames; sampling a few misses camera moves, transitions and colours. Extract all frames (`ffmpeg -i ref.mp4 frames/%05d.jpg`, or a dense contact sheet per second) and analyse the sequence in parts: "analise quadro a quadro e extraia o movimento, as cores, o que está sendo dito e o que está sendo mostrado". It costs more tokens and is worth it.
3. **Save the learned style in this skill** (style notes, timings, colours, element behaviour), or it is forgotten when production starts.
4. **Real-map tools in the skill**: real geographic data, 3D relief, camera moves, zoom and real animated routes (here: d3-geo + world-atlas/Natural Earth in HyperFrames; MapLibre/deck.gl or Blender for 3D relief when available).
5. **Speed curves, not linear motion.** The first test is always slow, empty and boring with a near-static camera. Fix it with After-Effects-style velocity graphs: strong ease-in/ease-out (`power3/expo` in GSAP), fast moves that settle, slight overshoot on arrivals; nothing moves at constant speed except slow background drift.
6. **Vary the camera angle**: never always top-down. Side camera (tilted map/globe), push-ins, reveals of territories from different directions.
7. **~60% maps, ~40% motion graphics.** Motion graphics explain visually what is narrated (objects, people, diagrams, counters), linked to each other visually, simple, with little information ("intercale com os motions, um interligando o outro de forma visual, fácil, sem muita informação").
8. **Assets via Higgsfield MCP** (connector in Claude) or other generators: generate each asset once in the scene's style and reuse it forever (asset library per channel). Real people: only licensed photos (section 4).
9. **Hook: a short, simple comparison instead of a date.** Example: "Essa parte dos Estados Unidos custou menos que o Neymar, porque isso aqui já foi da Rússia." Short, easy, sparks curiosity.
10. **Everything synced to the narration.** When the narration names a place, the map shows it; when it names a person or object, its image appears; it leaves at the right moment. **Minimal screen**: each element appears only when mentioned.
11. **Scene plan table before generating** (never just "pode gerar"): columns **tempo | narração | o que aparece na tela (incl. movimento de câmera)**. Save it as `work/plano_cena.md` and get it approved.
12. **Camera rhythm**: Shorts/Reels: the camera moves about **every 1 second**. YouTube: smoother, can hold more.
13. **Look details**: blur/defocus on the sides with focus in the centre (like the references); map themes per era, e.g. **"old paper"** for historical periods.
14. Same pipeline for long videos (16:9) and Shorts (9:16). Works on Claude Pro and above.
15. Workflow: idea → script → scene-plan table → approve → assets → voice (own voice recommended, or ElevenLabs/Higgsfield, or Thalita/Antonio) → build → test → fix → add what was learned to the skill.

## When to use
- Whenever the story is about **places, routes, dates, numbers, processes or scale** (history, geography, science, disasters, wars, explorations). Maps, globes, timelines, counters and diagrams animated in code are the main storytelling.
- Combine with images/clips (AI or public-domain) when there are any; motion mode alone is also a complete video.
- It is free, unlimited and runs entirely in the workspace. It satisfies the "always animated" rule.

## Intake: ask before building (one grouped message; the user's answer or defaults)
1. **Format**: 9:16, 16:9, 1:1, 4:5, or more than one. A globe works in 9:16 and 16:9 and both come from the same timeline, reframed.
2. **Duration**: estimate from the script (~150 words ≈ 60–70 s). Ask whether shorter is wanted.
3. **Voice**: user's own audio, Kokoro offline (`pm_alex`, `pm_santa` male, `pf_dora` female) or Thalita on the PC. If generating, make a short voice sample first for approval.
4. **Platform**: Shorts/Reels/TikTok or horizontal YouTube. Default: Reels/TikTok/Shorts.
5. **Engravings / period images**: does the user have them? Otherwise search public-domain collections (Wikimedia Commons, museums, old atlases). Never invent or generate "engravings" that pass as historical.
6. **Visual reference**: a video or frame the user likes; otherwise offer:
   - **A. Mapa antigo / gravura sépia**: parchment, iron-gall ink, cinnabar-red route, armillary-style globe.
   - **B. Editorial documentário**: dark background, clean 3D globe, serif type, thin glowing route, duotone engravings.
   - **C. Cartografia moderna**: data-viz look, latitude/longitude grid, animated route with numbered markers.
7. **Music**: user's file or a synthesized original score (default: epic drone and strings ~70 BPM, ducked under the voice).
8. **Effort**: xhigh by default, or max.
9. **Banned looks**: besides the default list (centered gradient title, everything fading in, glow everywhere, bouncy easing), anything else to avoid?

State the facts that change the result before building (e.g. a figure the sources give differently, a claim that needs a qualifier). Never change the user's text silently.

## Visual grammar (what makes it look like the references)
- **Globe / map as the stage**: orthographic globe (d3-geo + world-atlas topojson) that rotates and **flies to** each place; graticule; land in ink outline; the route or event drawn progressively; impact/explosion as expanding rings; spreading areas (clouds, empires, armies) as growing geo-circles or polygons.
- **Camera over the map**: slow rotation and zoom toward the point the narration names, landing on the word; never a static map for more than ~2 s.
- **Stamps**: one or two words per beat in a rotated red bordered box ("1519", "MOTIM", "66 MILHÕES DE ANOS ATRÁS"), popping in with a short overshoot.
- **Counters** for every number the narration says (days at sea, % extinct), counting while the number is spoken.
- **Engravings/photos** intercut full frame or framed, with slow push, and a credit line.
- **Diagrams** for processes (e.g. plankton collapse in a water column, a grid of 100 dots turning red for 75%).
- **Paper texture, vignette, serif type** (Crimson Text / Lora, loaded with @font-face), one accent colour.
- Present maps with today's coastlines only with a note ("mapa com os continentes de hoje, só para referência") when the era's geography differed.

## Pipeline (HyperFrames, tested Dec 2026)
1. `npm i hyperframes gsap d3-geo d3-array topojson-client world-atlas` in the project; `npx hyperframes telemetry disable`; `npx hyperframes init film --non-interactive --skip-skills --resolution portrait|landscape`.
2. Start from `kit/motion/index.html` (globe + stamps + counters + paper template). Copy libraries into `film/lib/` and fonts into `film/fonts/`. **No CDN**: the render has no internet.
3. Narration first (voz.py / Thalita), then `timing.py` for sentence times; every cut, stamp and counter lands 0–3 frames before its word.
4. Music and SFX: synthesize an original score (see the Chicxulub `trilha.py` pattern: drone, tension, resolve chord, impact, wind, water, bird) and mix with `mix.py`; put the mix in the composition as `<audio src="audio.wav" data-start="0" data-duration="N">`.
5. `npx hyperframes check` until 0 errors, then `npx hyperframes snapshot --at ...` and look at the frames; then `npx hyperframes render -o out.mp4`.

## HyperFrames rules learned the hard way
- One paused root timeline on `window.__timelines["main"]`; every timed element has `data-start` + `data-duration` and `class="clip"`.
- Deterministic only: no `Math.random()` (use a seeded LCG), no `Date.now()`, no fetch.
- **Canvas drawing per frame**: drive it with a clock tween whose `modifiers` call `draw(t)` (`tl.to(clock,{t:D,duration:D,ease:"none",modifiers:{t:v=>{draw(+v);return v}}},0)`); onUpdate may be suppressed on seek.
- Counters the same way: tween a number with a `modifiers` function that writes the text.
- Fonts must have `@font-face` with local files, or the check fails.
- **Vertical safe band** (TikTok + Reels + Shorts): all reading text between **288 and 1248 px down** and **120 to 888 px across** (narrower, 780 px, below 840 px). Only texture and decoration outside it. `--safe-zone reels` checks one platform only.
- Type floor 28 px; a closing line stays ≥ 2 s on screen (0.5 s + 0.3 s per word) and ends ≥ 2 s before the film ends.
- An opaque end card must hide (fade out) the text under it, or the check flags `text_occluded`.

## Other routes the user wants available
- **Higgsfield connected to Claude** for realistic images and image-to-video clips to intercut with the motion scenes, when a connector or API is available.
- **Blender** via `blender-mcp` (github.com/ahujasid/blender-mcp, also called mcp-for-blender): 3D scenes (planets, impacts, terrain, creatures) built and rendered by Claude. It runs on the user's PC: Blender + the addon + the MCP server (`uvx blender-mcp`) in the Claude Desktop config. Without it, render simple 3D in code (canvas/three.js) inside HyperFrames.

# 20. FINAL QUALITY ASSURANCE

No video can be delivered without completing technical and editorial QA.

## Technical verification

Check:
- Correct resolution.
- Correct aspect ratio.
- Exactly 30 fps.
- Audio synchronization.
- No black frames.
- No frozen frames.
- No missing images.
- No broken transitions.
- No abrupt audio cuts.
- No clipping.
- Correct music and SFX levels.
- Correct final duration.
- Valid MP4 encoding.
- Video opens and plays correctly.

## Editorial verification

Check:
- All seven acts are present.
- Narration matches the approved script.
- Dates and names are correct.
- Locations are correct.
- No unsupported historical claims.
- No invented quotations.
- No repetitive scenes.
- No incorrect captions.
- No missing credits.
- No misleading AI-generated images.
- Opening and conclusion connect meaningfully.

## Delivery requirements

Deliver:
1. Final MP4.
2. A few lines describing each chapter.
3. Sources `.md`.
4. Complete licensing and attribution information.
5. YouTube AI-content upload note.
6. QA confirmation.
7. `out/publicacao.md` (titles, description with chapters, tags), `out/thumb_1..3.jpg` and `out/legenda.srt`.

Never claim that QA was completed without actually inspecting the results.

# 21. PUBLISHING PACKAGE (YOUTUBE)

Delivered with every documentary, in `out/publicacao.md`, ready to copy. Never publish without the user's OK.

## Title
- 3 options, up to 70 characters, the strongest word at the start, curiosity without clickbait that the video does not deliver.
- Mark the recommended one.

## Description
1. Two lines that hook (the video's promise), with the main keyword.
2. **Chapters with timestamps** from the real timeline: the first one at `0:00`, at least 3 chapters, each at least 10 s long, short names in Portuguese (e.g. `0:00 Introdução`, `1:12 O mundo antes de tudo`).
3. Sources (main references from the fact-check table).
4. Credits: music (title, artist, licence, source) and period photos (author, licence, source).
5. "Imagens ilustrativas geradas por IA." + call to subscribe.
- Tags: 10–15 terms (topic, era, places, "documentário"), and 3 hashtags.
- Remind the user to mark "conteúdo alterado ou sintético" when required.

## Thumbnail
- 3 options, 1280x720 JPG under 2 MB, saved as `out/thumb_1.jpg`…
- Base: the strongest approved image (or a version made for the thumbnail with the same style bible), one clear subject, strong contrast, readable on a phone.
- Text overlay: 2–4 words in Brazilian Portuguese, large, high contrast, made in editing (never AI text in the image); no red arrows or circles pointing at nothing, no promise the video does not keep.
- Same rules as the video: no realistic face of a real person, no logos, no album covers.
- Show the 3 options side by side and let the user choose.

## Subtitles (.srt)
- Generate `out/legenda.srt` from the timing: `python3 srt.py out/legenda.srt work/seg00/phrases.json:0 work/seg01/phrases.json:<início do seg01 em s> …`
- It is a separate file uploaded to YouTube (never burned into the picture); max. 2 lines of 42 characters.
- Check names and numbers in the file against the approved script before delivery.

# 22. INSTAGRAM REELS VERSION

## Cutting

Use complete narration segments.

Never cut in the middle of speech.

Select:
- Hook.
- Strongest curiosities.
- First sentence of the closing.

Do not include the YouTube subscription invitation in the Reel narration.

Use:
- Short crossfades.
- 0.06–0.08-second audio fades at each join.

## Layout

When using 16:9 images:

- Main scene: 1080x608.
- Position: center.
- Background: same video, blurred and darkened.

Top:
- Logo.
- Title.
- "A HISTÓRIA EM N SEGUNDOS".

N must be the actual duration.

Bottom:

"História completa no YouTube / canal [CANAL]"

Final 3 seconds:

"SIGA O [CANAL]" + question.

When images are generated in 9:16, render a vertical plan instead:

`w: 1080, h: 1920`

## Posting

The Windsor.ai connector (`create_video_post`) requires a public MP4 URL.

Otherwise use:
- Chrome with the Claude extension.
- A direct link provided by the user.

Use the user's caption unchanged.

Never publish without explicit approval.

# 23. CONTENT REPURPOSING

Every completed documentary should generate reusable content from already approved material.

Default deliverables:

1. Full YouTube documentary.
2. Instagram Reel.
3. YouTube Short.
4. Three alternative opening hooks.
5. Three short curiosity clips.
6. One community post with a question.
7. One short documentary description.
8. Complete sources and credits list.

Reuse existing approved footage whenever possible.

Do not generate duplicate images or unnecessarily re-render approved scenes.

The Reel and Short may share the same vertical edit when their duration and platform requirements permit.

Always ask before publishing.

# 24. TOPIC-SPECIFIC LIMITS

Explain restrictions once, without lecturing, and offer an alternative.

## Bands and artists

- No realistic AI images of identifiable musicians.
- Use anonymous figures of the era.
- Band and artist names can appear as text.
- No copyrighted songs, covers or unauthorized snippets.
- Use properly licensed music with a suitable style.
- No album covers or mascots.
- Represent albums using a vinyl or CD with year and title, without copying the original artwork.
- Historical photographs require appropriate licensing and attribution.

## Wars, crimes and disasters

- Show places, objects and consequences.
- Avoid suffering bodies.
- Never create images that could pass as authentic news photographs.
- Never fabricate evidence.

## Science and prehistory

- Represent creatures and places according to current scientific understanding.
- Identify reconstructions.
- Explicitly distinguish scientific hypotheses from established knowledge.

# 25. TOOLS — KIT/TOOLS

Available tools:

- `setup.sh`: project setup.
- `voz.py`: free Brazilian Portuguese voice.
- `timing.py`: narration alignment.
- `cine.py`: cinematic renderer.
- `post.py`: cards, counters, period photos, AI caption and logo over the rendered video (`TEST=` mode).
- `audio.py`: music and SFX generation.
- `mix.py`: audio level control.
- `sheet.py`: frame sheets.
- `finish.sh`: loudness, encoding and QA.
- `kit/motion/`: HyperFrames template for motion mode (globe, stamps, counters, paper), with local libraries and fonts.
- `trilha_exemplo.py`: example of an original synthesized score and SFX for a short.
- `srt.py`: subtitle file (.srt) from the timing, for upload (not burned in).

`cine.py` supports:
- Camera movements.
- Parallax.
- Fog.
- Dust.
- Embers.
- Rain.
- Snow.
- Light rays.
- Flicker.
- Shake.
- Color grading.
- Transitions.
- Film grain.
- Vignette.
- Halation.
- Letterbox.

Use `--stills` for previews.

Licences:

`LICENCAS.md`

Treat the original `kit/` as read-only.

# 26. FINAL OPERATING PRINCIPLES

These principles apply to every project.

1. Accuracy before drama.
2. Original storytelling before imitation.
3. Narrative continuity before disconnected facts.
4. Visual credibility before decorative effects.
5. Proper licensing before publication.
6. User approval before expensive or irreversible stages.
7. Preserve original files.
8. Maintain project continuity through `HANDOFF.md`.
9. Verify tools before depending on them.
10. Never claim an operation was completed when it was not.
11. Never deliver an unverified video.
12. Always preserve the approved narration and timing.
13. Reuse approved assets whenever possible.
14. Keep the production process organized and reproducible.

**The final objective is not simply to generate a video. It is to produce an original, historically reliable, visually compelling and technically finished documentary that is ready for publication.**
