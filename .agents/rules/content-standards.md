# Content Standards — Engineering Knowledge Base

## Language & Bilingual Structure

- Write all primary content in **formal English**.
- Do not use emojis, icons, or informal language to maintain a highly professional presentation.
- Retain technical terminology, design patterns, and concepts in their standard English forms.
- **Bilingual Support (Mandatory)**: Every single section of the document must include a Vietnamese translation hidden within an HTML `<details>` toggle to maintain a clean English presentation while assisting readers. The Vietnamese translation block MUST be placed immediately below the section header (or at the top of the file for the Summary), BEFORE the English text.
  
  Format the toggle exactly as follows:
  ```html
  <details>
  <summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
  <br>

  [Vietnamese translation in Markdown goes here]

  </details>
  ```

## The "ELI5 + 6-Layer" Template

Every `.md` file regarding a technology or concept **must** adhere exactly to the following structure and section names:

### 1. Document Header & Summary
The document starts with the main title, followed by the Vietnamese translation of the summary, and then the English summary.
```markdown
# [Technology / Concept Name]

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: [Vietnamese summary...]

</details>

> **Summary**: [English summary...]
```

### 2. ELI5 Section
Before diving into technical details, provide an "Explain Like I'm 5" analogy.
```markdown
## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Vietnamese analogy...]
</details>

[English analogy...]
```

### 3. Layer 1: What is it? (What)
```markdown
## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
...
</details>

- A concise 1-2 sentence definition.
- Classification (e.g., framework, library, protocol, pattern, service).
- High-level architecture overview (utilize ASCII diagrams or Mermaid).
```

### 4. Layer 2: Why does it exist? (Why)
```markdown
## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
...
</details>

- The specific problem it solves.
- A brief history (creator, year, origin).
- A comparison with the legacy solutions it replaces.
```

### 5. Layer 3: Without vs. With Comparison (Compare)
```markdown
## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
...
</details>

- Code or architecture WITHOUT the technology to demonstrate specific pain points.
- Code or architecture WITH the technology to illustrate the improvements.
- Include a comparative metrics table if applicable.
```

### 6. Layer 4: Common Use Cases
```markdown
## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
...
</details>

- Practical use cases derived from production systems.
- Scenarios where it should NOT be used (anti-patterns).
```

### 7. Layer 5: Deep Practice — Real-world Experience
```markdown
## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
...
</details>

- Best practices and conventions.
- Common pitfalls and how to avoid them.
- Performance tuning tips.
```

### 8. Layer 6: Code Templates & Integration
```markdown
## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
...
</details>

- Ready-to-use boilerplate code for new projects.
- Integration patterns with other technologies.
```

## Code Example Rules

- Use **Java 17+** and **Spring Boot 3.x** for backend examples.
- Use **TypeScript** and **React 18+** for frontend examples.
- Use **Python 3.11+** for data and AI examples.
- Every code block must include a language tag (e.g., ```java, ```typescript).
- Code must be **compilable and runnable** — avoid pseudo-code.

## Formatting Rules

- **Do not use emojis for headers or lists.**
- Use standard Markdown headers (H1, H2, H3) for structural hierarchy.
- Use GitHub Flavored Markdown alerts (`> [!NOTE]`, `> [!TIP]`, `> [!WARNING]`, `> [!CAUTION]`) for important callouts.
- Use Markdown tables for comparisons.
- Cross-reference related files using relative links (e.g., `[SOLID Principles](../../01-fundamentals/programming/solid-principles.md)`).
