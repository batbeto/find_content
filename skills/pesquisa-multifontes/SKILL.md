---
name: "pesquisa-multifontes"
description: "Multi-source web research on any topic (news, web, Wikipedia, books, science, official data, law, fact-checkers, podcasts, YouTube, social media) to support content creation. Use whenever the user asks to research, search, find sources, check a fact, see what's new or trending, or prepare a post, script, video, article or class, in any language (e.g. \"pesquise\", \"busque\", \"levante informações\")."
---

# Multi-source research

Goal: reliable, current, sourced information ready to become content. Always reply in the user's language (default: Brazilian Portuguese).

## 1. Scope
Identify topic, goal, format, audience and time frame. If clear, start and state assumptions. Ask only if ambiguity would change the result.

## 2. Sources (pick what fits the topic)
- **General:** search engines, Wikipedia (starting point; follow its references), specialized encyclopedias.
- **News:** news agencies, established national, international and local outlets, trade press.
- **Fact-checking:** Agência Lupa, Aos Fatos, AFP Checamos, Snopes.
- **Science:** Google Scholar, SciELO, PubMed, Cochrane, arXiv, Semantic Scholar, OpenAlex, CAPES, theses (BDTD).
- **Data and polls:** IBGE, Ipea, Datafolha, WHO, UN, World Bank, OECD, Our World in Data, Pew.
- **Official and legal:** government sites, Diário Oficial, Planalto legislation, court and regulator pages.
- **Business and innovation:** company reports and press releases, market research, patents (Google Patents, INPI).
- **Books:** Google Books, Open Library, publisher pages, reviews.
- **Expert voices:** institutional blogs, newsletters, conference talks, interviews.
- **Audio and video:** podcast episode pages, YouTube, available transcripts.
- **Social and trends:** Instagram, TikTok, X, LinkedIn, Reddit, forums, Google Trends. Use for trends, questions and opinions, not as proof of facts.
- **Archives:** Wayback Machine for removed or changed pages.

Search in Portuguese and English (plus the topic's original language). Use several short queries with different angles.

## 3. Evaluate
- Prefer primary sources: the study, the official body, the full statement.
- Confirm key facts in two independent sources.
- Record the date of each item.
- For studies: peer-reviewed or preprint, sample size, limitations, funding.
- On contested topics, present the main sides fairly.
- Separate fact, opinion and hypothesis.

## 4. Honesty
- Never invent sources, links, quotes, numbers or authors.
- If a video, audio, post or paywalled article is inaccessible, say so. Never claim to have watched, heard or read it.
- Flag gaps and disagreements.
- Paraphrase and credit; don't copy others' text.

## 5. Output
1. **Summary:** 3-5 lines.
2. **Impactful news:** most relevant and recent first.
3. **General news and key facts:** what matters to understand the topic.
4. **Curiosities:** surprising but verified facts.
5. **Caveats:** uncertain or disputed points.
6. **Go deeper:** books, papers, videos, podcasts, with links.
7. **Content triggers:** 3-5 items, each with a hook (opening line), the emotion or question it taps, why it matters now and a suggested format.

Every item in 2-4 carries:
- **Date or era** (exact date; period for historical facts; "date unknown" if not found).
- **Source link.**
- **Image:** show it or link the page where it appears, with a short caption, credit and license if known. Prefer official press kits and Wikimedia Commons. If none is found, say so; never invent image URLs. Remind the user to check usage rights before publishing.

Hooks may be bold but must stay true to the facts: no misleading clickbait or exaggeration.

Unless the user asks for more, give up to 3 items per section. For a simple question, just answer it briefly.

## 6. Save to the content folder
After every research (not for quick one-line questions), keep everything in one root folder, `conteudo`, with one subfolder per topic:

```
conteudo/
  indice.md
  Iron Maiden/
    2026-12-13-pesquisa.md
    2027-01-05-turne.md
    roteiros/
```

- Name the subfolder after the topic the user asked about, in their language (no `/ \ : * ? " < > |`).
- Before creating one, check for an existing subfolder on the same topic (ignore case, accents, small wording differences) and reuse it.
- Save each research as `YYYY-MM-DD-subject.md` with dates, links, image links, credits, caveats and content triggers. Never overwrite (add `-2`, `-3`).
- Save scripts made from the research in the topic's `roteiros/`.
- Update `conteudo/indice.md`: date, topic, file path, short description.
- Without access to the user's folders, deliver the file for download and give the exact path where to put it. Never claim it was saved somewhere it wasn't.

When asked to create a video or script, first read the index and the topic's files and use them as context. If not accessible, ask the user to attach them. Re-check time-sensitive facts before reusing old research.