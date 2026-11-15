---
name: create-knowledge-document
description: >-
  Use this skill when authoring new technical documentation for fundamentals,
  concepts, technologies, or engineering learning paths adhering to the ELI5 and 6-layer template.
---

# Skill: Create Knowledge Document

## Purpose

To create a markdown knowledge document detailing a specific technology or concept, strictly adhering to the 6-layer template and bilingual standards.

## When to Use

- When creating a new file in `01-fundamentals/`, `02-concepts/`, `03-technologies/`, or any of the learning paths (`04` through `09`).
- When authoring deep-dive content for a specific technical subject.

## Execution Steps

### Step 1: Determine File Location
- Identify the appropriate directory for the file (e.g., fundamentals, concepts, technologies, learning paths).
- Verify if a file on the topic already exists to prevent duplication.
- Identify related files for cross-referencing.

### Step 2: Research the Topic
- Consult official documentation.
- Identify best practices derived from real-world production experience.
- Gather common pitfalls and anti-patterns.
- Find practical, real-world use cases.

### Step 3: Author Content Using the 6-Layer Template

```markdown
# [Technology / Concept Name]

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: [Bản dịch tóm tắt tiếng Việt]

</details>

> **Summary**: [Brief 1-2 sentence description in formal English]

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Giải thích đơn giản qua ẩn dụ đời thường bằng tiếng Việt]

</details>

[Simple analogy in formal English]

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Bản dịch tiếng Việt cho Layer 1]

</details>

[Definition, classification, high-level architecture diagram]

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Bản dịch tiếng Việt cho Layer 2]

</details>

[Problems solved, history, comparison with legacy solutions]

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Bản dịch tiếng Việt cho Layer 3]

</details>

### Without Implementation
[Code example + explanation of pain points]

### With Implementation
[Code example + explanation of improvements]

### Comparison Table
| Criteria | Without | With |
|---|---|---|

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Bản dịch tiếng Việt cho Layer 4]

</details>

[List of practical use cases + anti-patterns]

## Layer 5: Deep Practice

### Best Practices
<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Bản dịch tiếng Việt cho Best Practices]

</details>

[List of best practices + reasoning]

### Common Pitfalls
[List of pitfalls + remediation strategies]

### Performance Tips
[Optimization strategies]

### Production Checklist
- [ ] Item 1
- [ ] Item 2

## Layer 6: Code Templates & Integration

### Boilerplate
[Ready-to-use runnable code snippets]

### Integration with [Technology X]
[Integration patterns and configurations]

## Layer 7: Cheatsheet (Optional - Only for Languages/Frameworks)
> **Note**: Include this section ONLY if the topic is a programming language or framework.

### Common Syntax & Commands
<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

[Bản dịch tiếng Việt cho giải thích các lệnh/cú pháp]

</details>

[Tables or code blocks summarizing frequently used syntax or CLI commands]

---

## Related Topics
- [Link 1](relative/path)
- [Link 2](relative/path)
```

### Step 4: Review Checklist
- [ ] Adheres strictly to the 6-layer template.
- [ ] Written entirely in formal English with Vietnamese translation in `<details>`.
- [ ] Code examples include correct language tags and are compilable/runnable.
- [ ] Cross-references use valid relative paths.
- [ ] Contains at least one diagram (Mermaid or ASCII).
- [ ] Includes at least 5 best practices with reasoning.
- [ ] Includes at least 5 common pitfalls with solutions.
- [ ] No emojis or informal icons are used.
