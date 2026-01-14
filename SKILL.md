---
name: podlodka-interview-script
description: >
  Generate comprehensive interview question sets for Podlodka Podcast episodes.
  Use when user mentions "Podlodka Podcast", "подкаст Подлодка", or requests podcast
  interview preparation/script generation. Given a topic, guest information, and optional
  direction, researches community discussions (YouTube, Reddit), analyzes recent trends,
  and produces a structured Russian-language document with 30+ themed questions. Covers
  technical interviews on programming languages, frameworks, AI, or IT topics. NOT for:
  general Q&A generation, non-technical interviews, or other podcast formats.
---

# Podlodka Interview Script Generator

Generate well-researched interview questions for Podlodka Podcast episodes helping to unpack complex topics from the basics to advanced nitty-gritty details, and by raising topics from community discussions, trending topics, and recent developments.

## Workflow

Follow these steps sequentially to generate a comprehensive interview script:

### Step 1: Gather Basic Information

Collect from the user:
- **Topic**: The main subject for the episode (e.g., "C++", "Rust", "Kubernetes", "AI Safety")
- **Direction** (optional): Specific angles or themes to explore within the topic
- **Guest name and info** (optional): Guest's name, background, expertise, social media profiles

### Step 2: Research YouTube Discussions

1. **Search for videos**: Find top 5-10 YouTube videos from last 12 months (conference talks, technical deep-dives, debates, podcasts, releases)
2. **Create video URLs file**: Save URLs to text file (one per line)
3. **Download comments**: Run `python3 scripts/download_youtube_comments.py "<topic>" video_urls.txt youtube_comments.json`
4. **Review top comments**: Identify common questions, controversial opinions, technical concerns, feature requests

**Note**: Install `youtube-comment-downloader` if needed: `pip3 install youtube-comment-downloader`

### Step 3: Research Reddit Discussions

1. **Identify relevant subreddits**: List 3-7 relevant subreddits (e.g., r/rust, r/cpp, r/kubernetes, r/MachineLearning)
2. **Create subreddits file**: Save names to text file (one per line, without "r/")
3. **Scrape Reddit posts**: Run `python3 scripts/scrape_reddit.py "<topic>" subreddits.txt reddit_posts.json --months=12`
4. **Review top posts**: Identify trending debates, pain points, community priorities, controversial features

**Note**: Uses Reddit's public JSON API, no authentication required.

### Step 4: Analyze Collected Data

1. **Run analysis script**: `python3 scripts/analyze_data.py youtube_comments.json reddit_posts.json analysis_results.json`
2. **Review results**: Script extracts top keywords, most asked questions, controversial topics, activity trends
3. **Identify patterns**: Recurring questions across platforms, high engagement topics, recent discussion spikes, gaps in understanding

### Step 5: Research Recent Announcements

1. **Search for announcements**: Find content from last 12 months (product releases, conference talks, research papers, adoption news, controversies)
2. **Focus on major topics**: Industry trends, major releases, competing approaches, community backlash
3. **Collect sources**: Save URLs and key facts for citation

### Step 6: Search Past Podlodka Episodes

Search for references to today's topic in past Podlodka episodes (up to 3 relevant episodes):

1. **Identify keywords**: Topic name and related terms (e.g., for "Rust": rust, ownership, borrow checker)
2. **Search transcripts**: Run `python3 scripts/search_past_episodes.py "<topic>" past_episodes.json --keywords="keyword1,keyword2"`
3. **Review top matches**: Identify episodes where topic was:
   - Meaningfully discussed (e.g., discussing LISP when talking about Emacs)
   - Mentioned as competing technology (e.g., Swift when discussing Kotlin)
   - Referenced in context that adds value

**Note**: Include these in TLDR for hosts and reference in relevant questions

### Step 7: Research Guest Background (Optional)

1. **Search for guest's work**: GitHub, blog posts, conference talks, social media (Twitter, LinkedIn), past interviews
2. **Identify expertise areas**: Note specific projects, technologies, domains with deep knowledge
3. **Find unique angles**: Look for perspectives or experiences for interesting discussion

**Important**: Don't tailor questions too narrowly. Use background to suggest 2-3 personalized angles, but keep most questions broadly applicable.

### Step 8: Generate Question Categories

1. **Section themes**: Create 3-5 logical groupings (e.g., "The Safety Wars", "Technical Deep-Dive", "Industry Impact", "The Great Debate", "Future Outlook")
2. **Distribute questions**: 5-10 per section, 15-30 total
3. **Balance types**: Technical depth, controversial/polarizing, industry trends, comparisons, newcomer-friendly

### Step 9: Write Questions in Target Format

For each question:

1. **Clear title**: Make topic clear (e.g., "Влияние OCaml на другие языки", "Как устроена работа над языком")
2. **Detailed question text**: Include context (only if necessary), specific facts/dates/events, why it matters, controversial angles
3. **Sources**: List URLs (proposals, RFCs, Reddit, GitHub, articles) in markdown: `[Link text](URL)`
4. **Past episode references** (when relevant): For 2-3 questions where it adds value, mention relevant past episodes (e.g., "We discussed this briefly in episode X about Y")
5. **"Why it's [X]" explanation**: One line (e.g., "Why it's polarising", "Why it's important", "Why it's practical")
6. **Personalization notes** (for 3-5 questions): Add `*[Light [Guest Name] tie-in]*` with connection to guest's background (keep subtle)

### Step 10: Create Episode Plan

Write high-level outline: 5-8 main topics with 1-2 key questions each, showing narrative arc (keep to 1-2 pages)

### Step 11: Compile Guest Bio (If Available)

If guest researched: Write 1-2 paragraphs on background, list 3-5 notable projects, include 2-3 interesting details, note unique perspectives

### Step 12: Compile TLDR for Hosts

Write 2-3 paragraphs covering: what makes topic important/interesting, real-world usage, recent developments, community top-of-mind topics

**Include past episode references**: Mention up to 3 relevant past episodes where today's topic was discussed or referenced (e.g., "We touched on this in episode X about Y")

### Step 13: Generate Final Output

Create single markdown file in Russian with structure: Title → Про тему (TLDR) → План эпизода (5-8 themes) → Question sections → Информация о госте (if available)

**Output requirements**: All text in Russian (except URLs and technical terms), formal but engaging tone, 30-40 questions total, cite sources with working links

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
- **[references/question_examples.md](references/question_examples.md)** - Comprehensive examples of well-crafted questions, writing formulas, personalization guidelines, and Russian translation tips
- **[references/plan_examples.md](references/plan_examples.md)** - Comprehensive examples of well-crafted interview structure and narrative
- **[references/past_episode_examples.md](references/past_episode_examples.md)** - Guidelines for referencing past Podlodka episodes, search strategies, and integration examples
- **[assets/output_template.md](assets/output_template.md)** - Template showing expected structure and format of final Russian-language output
