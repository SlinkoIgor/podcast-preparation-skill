---
name: podcast-interview-script
description: >
  Generate comprehensive interview question sets for podcast episodes.
  Use when user requests podcast interview preparation or script generation.
  Accepts either a minimal prompt (topic + guest) or a rich brief with URLs,
  guest suggestions, host notes, and a proposed episode structure.
  Researches community discussions (YouTube, Reddit), analyzes recent trends, and produces
  a structured Russian-language document with 30+ themed questions. Covers technical
  interviews on programming languages, frameworks, AI, or IT topics. NOT for:
  general Q&A generation, non-technical interviews, or other podcast formats.
---

# Interview Script Generator

Generate well-researched interview questions for podcast episodes. Accepts two input modes:

- **Minimal**: just a topic and optional guest name — the skill figures out the rest
- **Rich brief**: a free-form block of text with URLs, guest suggestions, host commentary, and a proposed episode structure

## Step 1: Parse the Input

Extract and record:

- **Topic** — main subject of the episode
- **Guest** — name, title, employer (if provided)
- **Provided URLs** — any links the user included (guest's blog, Twitter, Google Scholar, company blog, product pages, talk descriptions, etc.)
- **Guest suggestions** — topics or angles the guest wants to cover (look for bullet lists or quoted blocks from the guest)
- **Host notes** — host's own commentary, what excites them, what they want to expand on, their takes
- **Proposed episode structure** — if the user outlined a rough plan or running order, record it as a draft to validate and refine later

If any critical piece is missing and ambiguous, ask once. If the minimal input is clear enough, proceed without asking.

### Signals to look for in a rich brief

| Signal | What it means |
|--------|---------------|
| Guest's own bullet list of topics | High-priority angles — must appear as questions |
| Host commentary starting with "я бы...", "мне интересно...", "это топ" | Host wants this expanded — give it more depth and more questions |
| Links to blog, Twitter, Google Scholar, talks | Use in Step 2 as primary sources for guest research |
| Proposed episode structure / "мой итог" block | Use as the skeleton for the episode plan in Step 10 |
| Upcoming release mentioned | Write questions as if it's already out |

## Step 2: Research Provided URLs

**Do this before YouTube/Reddit.** For every URL the user provided:

1. Fetch and read the content (blog posts, papers, product pages, talk descriptions, Twitter/Telegram profiles)
2. Extract: key facts, project metrics, technical claims, notable quotes, upcoming announcements
3. Note any links within those pages worth following (e.g., a paper linked from a blog post)

This is the highest-quality source — the guest and host already curated it.

## Steps 3 & 4: Research YouTube and Reddit (run in parallel)

Start both simultaneously. Proceed to Step 5 only when both are complete.

**YouTube (Step 3):**
1. Search for top 5-10 videos from last 12 months on the topic (conference talks, deep-dives, debates, releases). Prioritize talks by or about the guest if available.
2. Save URLs to `video_urls.txt` (one per line)
3. Run: `python3 scripts/download_youtube_comments.py "<topic>" video_urls.txt youtube_comments.json`
4. Identify: common questions, controversial opinions, technical concerns, feature requests

**Reddit (Step 4):**
1. Identify 3-7 relevant subreddits
2. Save names to `subreddits.txt` (one per line, without `r/`)
3. Run: `python3 scripts/scrape_reddit.py "<topic>" subreddits.txt reddit_posts.json --months=12`
4. Identify: trending debates, pain points, community priorities

## Step 5: Analyze Collected Data

Run: `python3 scripts/analyze_data.py youtube_comments.json reddit_posts.json analysis_results.json`

Cross-reference findings with the provided URLs from Step 2. Flag topics that appear in both community data and the guest's own suggestions — those are the highest-value questions.

## Step 6: Research Recent Announcements

Search for content from last 12 months: product releases, conference talks, research papers, adoption news, controversies. If the user mentioned upcoming releases (treat as already out), include them here with a note.

## Step 7: Research Guest Background

**Start with provided links** (from Step 2) rather than searching from scratch.

1. Read guest's blog, Twitter, Google Scholar, GitHub, past talks — all already fetched in Step 2
2. Identify expertise areas, specific projects, domains with deep knowledge
3. Look for non-obvious details: career path, pivots, contrarian takes, personal projects

**If the guest has an unusual background** (e.g., career switch, non-traditional path into tech) and the host has flagged interest in it — this deserves a dedicated section, not just a personalization note.

**Important**: Don't tailor questions too narrowly. Use background for 2-3 personalized angles; keep most questions broadly applicable.

## Step 8: Generate Question Categories

**If the user provided a proposed episode structure** — use it as the starting skeleton. Validate it against the research, adjust section names and order to improve narrative flow, but preserve the host's intent.

**If no structure was provided** — create 3-5 logical groupings from scratch.

For each section: 5-10 questions, balancing technical depth, controversial/polarizing angles, industry trends, and newcomer-friendly questions.

## Step 9: Write Questions in Target Format

For each question:

1. **Clear title** in Russian (e.g., "Влияние OCaml на другие языки")
2. **Detailed question text**: context where needed, specific facts/dates/events, controversial angles
3. **Sources**: URLs in markdown — `[Link text](URL)`. Prioritize links from Step 2 (provided by user) over generic web searches.
4. **"Why it's [X]" explanation**: one line (e.g., "Why it's polarising", "Why it's important")
5. **Personalization notes** (3-5 questions): `*[Light [Guest Name] tie-in]*`

**Guest suggestions → questions**: Every topic the guest flagged must have at least one question. Host commentary marked as "это топ" or "мне очень интересно" → give the topic 2-3 questions and more depth.

## Step 10: Create Episode Plan

**If the user provided a proposed structure**: refine it — adjust section titles to be more evocative, reorder if the narrative arc is weak, add time estimates. Show what changed and why.

**If not provided**: write a 5-8 topic outline with 1-2 key questions each, showing narrative arc.

## Step 11: Compile Guest Bio

Write 1-2 paragraphs on background, list 3-5 notable projects, include 2-3 interesting details (especially non-obvious ones like career pivots), note unique perspectives.

## Step 12: Compile TLDR for Hosts

2-3 paragraphs: why topic is important now, real-world usage, recent developments, what the community is most focused on. Include a note on any upcoming releases mentioned in the brief.

## Step 13: Generate Final Output

Produce two markdown files with identical structure and content, differing only in language:

- `interview_ru.md` — all text in Russian (except URLs and technical terms)
- `interview_en.md` — all text in English (except URLs and technical terms)

Both files follow the same structure: Title → TLDR → Episode Plan → Question sections → Guest Bio

**Output requirements**: formal but engaging tone, 30-40 questions total, cite sources with working links.

See [assets/output_template.md](assets/output_template.md) for detailed format

## Tips for Great Questions

1. **Stay fair, not provocative**: Frame controversial angles without being inflammatory
2. **Include specifics when they matter**: Dates, versions, proposals add concreteness – but avoid unnecessary details
3. **Show trade-offs**: Reveal competing values or approaches
4. **Mix depths**: Combine technical deep-dives with big-picture or newcomer questions
5. **Challenge assumptions**: Include contrarian perspectives
6. **Connect topics**: Link to related technologies, trends, debates
7. **Use recent data**: Prioritize last 24 months
8. **Add context**: Explain why something is controversial
9. **Build narrative**: Reference earlier answers for flow

## Common Pitfalls to Avoid

- **Too academic**: Keep language accessible
- **Too narrow**: Questions should work beyond niche experts
- **Missing context**: Don't assume listener knows background
- **Over-personalizing**: Guest background enhances, doesn't dominate
- **Softball questions**: Every question reveals something interesting
- **Outdated references**: Focus on current debates, not old resolved issues

## Additional Resources

For detailed examples, question writing formulas, and best practices:
- **[references/question_examples.md](references/question_examples.md)** - Comprehensive examples of well-crafted questions, writing formulas, and personalization guidelines
- **[references/plan_examples.md](references/plan_examples.md)** - Comprehensive examples of well-crafted interview structure and narrative
- **[assets/output_template.md](assets/output_template.md)** - Template showing expected structure and format of the output (used for both language versions)
