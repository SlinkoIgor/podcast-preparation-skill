# Question Examples and Best Practices

This reference provides examples of well-crafted questions and guidance on creating compelling interview content.

## Example Question Structure

From the C++ interview example:

### Good Question Example 1: Controversy-Focused

**Title:** "Safe C++ Proposal Was Abandoned"

**Question:** In September 2025, the committee [abandoned "Safe C++" (formerly Profiles)](https://www.reddit.com/r/cpp/comments/1fegld7/safe_cpp_proposal_withdrawn/). They were supposed to ship in C++26 (March 2026 finalization). What happened?

**Sources:** Safe C++ withdrawal September 2025, [Profiles P3081R2](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2025/p3081r2.pdf)

**Why it's important:** Was this the right decision or a massive failure?

**What makes this good:**
- Clear title that explains what happened
- Specific dates and events (September 2025, C++26)
- Links to actual sources (Reddit discussion, proposal document)

### Good Question Example 2: Technical + Trend

**Title:** "llama.cpp as C++ Entry in AI"

**Question:** [llama.cpp](https://github.com/ggerganov/llama.cpp) became THE way to run LLMs locally in 2024-2025. Pure C/C++, no dependencies, runs on phones, laptops, servers. Python dominates AI training, but C++ dominates AI inference. Does it make C++ relevant in the AI field?

**Sources:** llama.cpp adoption, local LLM inference 2024-2025

**Why it's important:** The "old" language is powering the "new" AI revolution.

**What makes this good:**
- Connects topic to broader industry trend (AI)
- Provides concrete example (llama.cpp)
- Contrasts with Python dominance
- Opens discussion about C++'s future relevance

### Good Question Example 3: Personal Perspective

**Title:** "If You Started Today - Would You Choose C++?"

**Question:** Thought experiment: you're starting a new systems project today, greenfield, no legacy constraints. Would you choose C++, Rust, Zig, Go, or something else? And why?

**Why it's important:** What would an expert choose without constraints?

**What makes this good:**
- Forces honest evaluation
- Removes common excuses ("legacy code")
- Compares to specific alternatives
- Gets at real-world decision making
- Personal and revealing

## Question Categories and Themes

### 1. Controversy and Debate
Focus on divisive topics or competing approaches.

**Example questions:**
- Feature removals or withdrawals
- Community backlash
- Competing standards or approaches
- Government/regulatory pressure
- Radically different approach to something

### 2. Technical Deep-Dive
Explore complex technical topics with implications.

**Example questions:**
- New language features and their trade-offs
- Performance implications
- Architectural decisions
- Compatibility concerns
- Edge cases and gotchas

### 3. Industry and Adoption
Discuss trends, job markets, and real-world usage.

**Example questions:**
- Adoption rates and trends
- Job market and salaries
- Industry migration patterns
- Success stories and failures
- Future predictions

### 4. Existential Questions
Big-picture questions about future and relevance.

**Example questions:**
- Should beginners learn this?
- Will this exist in 10 years?
- What would you choose for a new project?
- Where is this actually needed vs nice-to-have?

## Personalization Guidelines

**When to personalize (2-3 questions per interview):**
- Guest created/maintains a relevant project
- Guest participated in the decision being discussed
- Guest has unique perspective from their work
- Guest made public statements on the topic

**How to personalize:**
- Add `*[Light [Name] tie-in]*` prefix
- Reference their work briefly
- Ask how their experience informs their view
- Keep it optional - question should work without this

**Example:**
"*[Light Anton tie-in]* You've been in standards meetings where these safety decisions were made. Looking back at 2025 - Safe C++ abandoned, Circle forking, government pressure mounting - did the committee fail? What went wrong?"

## Red Flags (Questions to Avoid)

❌ **Too broad:** "Tell us about C++ safety"
✅ **Specific:** "Safe C++ was withdrawn in September 2025. What happened?"

❌ **Softball:** "What's great about the new features?"
✅ **Challenging:** "Will anyone actually use these features, or are they too complex?"

❌ **Outdated:** "What do you think of C++11?"
✅ **Current:** "C++11 was peak C++ - everything since is complexity creep. Change my mind."

❌ **Academic:** "Discuss the theoretical implications of undefined behavior"
✅ **Practical:** "Can C++ eliminate undefined behavior without becoming Java?"

❌ **No context:** "What about memory safety?"
✅ **Contextualized:** "The White House called out C++ in February 2024. Is government pressure driving the safety agenda?"

## Source Citation Guidelines

**Always include sources for:**
- Specific dates and events
- Proposals, RFCs, or technical documents
- Reddit discussions or GitHub issues
- News articles or announcements
- Conference talks or papers

**Link format:**
- Use markdown: `[Descriptive text](URL)`
- Keep link text concise but meaningful
- Verify links work before including
- Include multiple sources when possible

**Example:**
"**Источники:** [Safe C++ withdrawal September 2025](https://reddit.com/....), [Profiles P3081R2](https://www.open-std.org/...), [NSA memory safety guidance](https://media.defense.gov/...)"

## Russian Translation Tips

**Tone:**
- Use informal "ты" form
- Keep technical terms in English (C++, Rust, GitHub, etc.)
- Translate concepts and explanations

**Common translations:**
- "Why it's important" → "Почему это важно"
- "Sources" → "Источники"
- "Question" → "Вопрос"
- "Guest information" → "Информация о госте"
- "Episode plan" → "План эпизода"

**Keep in English:**
- Programming language names
- Technology names and tools
- URLs and links
- Version numbers (C++26, etc.)
- Technical acronyms (UB, API, SDK, etc.)
