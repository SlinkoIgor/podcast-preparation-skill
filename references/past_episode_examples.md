# Past Episode Reference Examples

This reference provides guidance on effectively incorporating references to past Podlodka episodes into interview scripts.

## When to Reference Past Episodes

### Good Reasons to Reference

1. **Topic was meaningfully discussed**
   - The topic was a significant part of a past episode
   - A key concept was explained in detail
   - Example: Mentioning LISP when discussing Emacs editor

2. **Competing or alternative technology**
   - Technologies solving similar problems
   - Different approaches to the same challenge
   - Example: Mentioning Swift when discussing Kotlin

3. **Related concepts or evolution**
   - Topic builds on or relates to previous discussion
   - Historical context or evolution of ideas
   - Example: Mentioning C++ when discussing Rust

4. **Guest overlap**
   - Same guest on related topic
   - Guest mentioned in past episode
   - Continuing a conversation

### Poor Reasons to Reference

❌ Superficial mention (just a word mentioned once)
❌ Completely unrelated topic
❌ Forced connection that doesn't add value
❌ Too many references (max 3 total)

## Where to Include References

### 1. In TLDR Section (Always)

Include all relevant past episodes (up to 3) in the TLDR section under "Связь с прошлыми эпизодами" so hosts are aware of potential connections.

**Example:**
```markdown
**Связь с прошлыми эпизодами:**
- Эпизод №234 "Emacs - редактор на все времена" - мы подробно обсуждали влияние LISP на дизайн Emacs
- Эпизод №189 "Haskell для начинающих" - сравнивали функциональное программирование в разных языках
```

### 2. In Specific Questions (Selectively)

For 1-2 questions where the reference adds meaningful context or enables comparison.

**Example 1: Direct comparison**
```markdown
### 5. Сравнение с конкурентами

**Вопрос:** В эпизоде №178 про Swift мы говорили о memory safety через ARC.
Rust решает эту же проблему через ownership и borrow checker. В чём принципиальная
разница подходов, и какой подход эффективнее?

**Источники:** [Rust ownership docs](https://...), [эпизод Подлодки №178](https://github.com/PodlodkaCrew/transcripts/blob/master/178-swift.md)

**Почему это важно:** Позволяет сравнить два современных подхода к безопасности памяти
```

**Example 2: Building on previous discussion**
```markdown
### 12. Влияние на экосистему

**Вопрос:** Когда мы говорили про TypeScript в эпизоде №145, обсуждали, как
система типов изменила JavaScript-экосистему. Rust тоже сильно влияет на
экосистему системного программирования. Какие паттерны из Rust перенимают
другие языки?

**Источники:** [Статья о влиянии Rust](https://...), [эпизод Подлодки №145](https://github.com/PodlodkaCrew/transcripts/blob/master/145-typescript.md)

**Почему это важно:** Показывает более широкое влияние технологии на индустрию
```

## Reference Format

### In TLDR Section

Use clear, concise descriptions:
```markdown
**Связь с прошлыми эпизодами:**
- Эпизод №X "Название" - краткое описание связи
- Эпизод №Y "Название" - краткое описание связи
```

### In Questions

Integrate naturally into question text:
```markdown
В эпизоде №X про Y мы обсуждали [context]. Как это соотносится с...?
```

Always include link in sources:
```markdown
**Источники:** [...other sources...], [эпизод Подлодки №X](https://github.com/PodlodkaCrew/transcripts/blob/master/filename.md)
```

## Search Strategy

When searching for past episodes with `search_past_episodes.py`:

1. **Use multiple keywords**
   - Primary topic name
   - Alternative names or abbreviations
   - Related concepts
   - Example: For "Rust" → rust, ownership, "borrow checker", "systems programming"

2. **Review match context**
   - Not just number of matches
   - Quality of context in snippets
   - Relevance to today's topic

3. **Prioritize meaningful mentions**
   - Episode where topic was discussed in depth (even if fewer mentions)
   - Over episode with many superficial mentions

## Examples by Category

### Competing Technologies

```markdown
**Связь с прошлыми эпизодами:**
- Эпизод №178 "Swift" - конкурирующий подход к системному программированию с безопасностью памяти
- Эпизод №203 "Go" - сравнение философий дизайна языков
```

### Related Concepts

```markdown
**Связь с прошлыми эпизодами:**
- Эпизод №145 "TypeScript" - влияние систем типов на экосистемы языков
- Эпизод №234 "WebAssembly" - Rust как основной язык для компиляции в WASM
```

### Historical Context

```markdown
**Связь с прошлыми эпизодами:**
- Эпизод №089 "C++" - язык, который Rust призван заменить в системном программировании
- Эпизод №156 "Memory Safety" - подробно разбирали проблемы управления памятью
```

## Don'ts

❌ **Don't force it**
```markdown
<!-- Bad: forced connection -->
В эпизоде про Python мы тоже говорили о языках программирования...
```

❌ **Don't be vague**
```markdown
<!-- Bad: too vague -->
Мы касались этого раньше...
```

❌ **Don't overdo it**
```markdown
<!-- Bad: too many references -->
В эпизодах №45, №67, №89, №123, и №156 мы упоминали...
```

✅ **Do be specific and relevant**
```markdown
<!-- Good: specific and adds value -->
В эпизоде №178 про Swift мы обсуждали ARC для memory safety.
Rust решает эту же проблему через ownership. В чём разница?
```
