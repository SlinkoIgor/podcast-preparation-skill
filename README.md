# Podcast Interview Script Generator

A Claude Code skill that generates comprehensive, well-researched interview question sets for podcast episodes. This skill helps podcast hosts prepare technical interviews by analyzing community discussions, recent trends, and guest backgrounds to produce structured Russian-language interview scripts with 30+ themed questions.

## What It Does

Given a topic (e.g., "Rust", "Kubernetes", "AI Safety"), optional guest information, and direction, this skill:

- **Researches community discussions** from YouTube and Reddit to identify trending questions and debates
- **Analyzes recent announcements** and industry developments (last 12 months)
- **Searches past episodes** for relevant references
- **Generates 30-40 themed questions** organized in logical sections
- **Creates episode plans** with narrative arcs
- **Compiles TLDRs** for hosts highlighting key talking points
- **Produces bilingual output** (Russian and English) following the podcast's format and style

## Installation

### 1. Install the Skill

Copy this skill directory to your Claude Code skills folder:

```bash
cp -r podcast-interview-script ~/.claude/skills/
```

Or clone from repository:

```bash
cd ~/.claude/skills/
git clone <repository-url> podcast-interview-script
```

### 2. Install Python Dependencies

Create a virtual environment to isolate dependencies:

```bash
cd ~/.claude/skills/podcast-interview-script

# Create virtual environment
python3 -m venv venv

# Activate and install dependencies
source venv/bin/activate
pip install -r requirements.txt
deactivate
```

Required dependencies:
- `youtube-comment-downloader` - For downloading YouTube comments
- `requests` - For Reddit API scraping

The scripts are configured to use the virtual environment automatically via their shebang lines.

## Usage

### Invoke the Skill

In Claude Code, simply mention:

```
Generate podcast interview script for [topic]
```

Or explicitly:

```
/podcast-interview-script
```

### Example Workflow

```
User: Generate podcast interview script for Rust programming language
```

The skill will guide you through:
1. Gathering basic information (topic, direction, guest details)
2. Researching YouTube discussions
3. Researching Reddit discussions
4. Analyzing collected data
5. Researching recent announcements
6. Searching past episodes
7. Generating questions and final output

### Optional: Guest Research

For personalized questions, provide guest information:
- Guest name
- GitHub profile
- Social media links
- Notable projects or expertise areas

## Project Structure

```
podcast-interview-script/
├── skill.md                        # Main skill definition
├── README.md                       # This file
├── requirements.txt                # Python dependencies
├── scripts/
│   ├── download_youtube_comments.py  # Download YouTube comments
│   ├── scrape_reddit.py             # Scrape Reddit discussions
│   ├── analyze_data.py              # Analyze collected data
│   └── search_past_episodes.py      # Search past episodes
├── references/
│   ├── question_examples.md         # Question writing examples
│   ├── plan_examples.md             # Episode plan examples
│   └── past_episode_examples.md     # Past episode reference guide
└── assets/
    └── output_template.md           # Output format template
```

## Scripts Usage

### Download YouTube Comments

```bash
python3 scripts/download_youtube_comments.py "Rust" video_urls.txt youtube_comments.json
```

### Scrape Reddit Posts

```bash
python3 scripts/scrape_reddit.py "Rust" subreddits.txt reddit_posts.json --months=12
```

### Analyze Data

```bash
python3 scripts/analyze_data.py youtube_comments.json reddit_posts.json analysis_results.json
```

### Search Past Episodes

```bash
python3 scripts/search_past_episodes.py "Rust" past_episodes.json --keywords="rust,ownership,borrow"
```

## Output Format

The skill generates a Russian-language markdown document with:

1. **Title** - Episode topic
2. **Про тему (TLDR)** - 2-3 paragraphs on why topic is important
3. **План эпизода** - High-level outline (5-8 themes)
4. **Question Sections** - 3-5 themed sections with 5-10 questions each
5. **Информация о госте** - Guest bio (if applicable)

Each question includes:
- Clear title
- Detailed question text with context
- Source citations (proposals, RFCs, articles)
- Optional past episode references
- "Why it's [X]" explanation
- Optional guest personalization notes

See [assets/output_template.md](assets/output_template.md) for detailed format.

## Best Practices

### Question Writing
- Stay fair, not provocative
- Include specifics when they matter (dates, versions, proposals)
- Show trade-offs and competing perspectives
- Mix depths: technical deep-dives with newcomer-friendly questions
- Challenge assumptions with contrarian perspectives
- Focus on last 24 months for recency

### Common Pitfalls to Avoid
- Too academic language
- Over-narrow questions for niche experts only
- Missing context for listeners
- Over-personalizing around guest
- Softball questions without interesting reveals
- Outdated references to old resolved issues

## Topics Covered

This skill works best for technical interviews on:
- Programming languages (Rust, C++, Kotlin, Swift, etc.)
- Frameworks and libraries
- AI and machine learning topics
- DevOps and infrastructure (Kubernetes, Docker, etc.)
- Software engineering practices
- IT industry trends and debates

**Not suitable for**: General Q&A generation, non-technical interviews, other podcast formats.

## Contributing

To improve this skill:
1. Update examples in `references/` directory
2. Enhance analysis scripts in `scripts/` directory
3. Refine question templates in `skill.md`

## Resources

- [Question Examples](references/question_examples.md) - Writing formulas and examples
- [Plan Examples](references/plan_examples.md) - Interview structure examples
- [Past Episode Examples](references/past_episode_examples.md) - Reference integration guide
- [Output Template](assets/output_template.md) - Expected output format

## License

This skill is provided as-is for use with Claude Code.

## Support

For issues or questions about this skill, refer to the skill documentation or Claude Code help.
