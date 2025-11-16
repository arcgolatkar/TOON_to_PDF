# Resume TOON Prompt Guide

Use this guide when asking an LLM to generate resume content in TOON format that renders cleanly with `toon-to-pdf`.

## Layout Summary

- Page size: `"letter"` (612 × 792 points). Keep a left margin of ~72 and advance the `y` position as you add sections.
- Sections are individual schema entries composed of:
  - A title line (`fontSize: 14`, `bold: true`, accent color `[0.16, 0.32, 0.52]`)
- One or more body paragraphs with `lineHeight: 1.35-1.45`
- Recommended section order: `Summary`, `Experience`, `Education`, `Skills`. Feel free to add `Projects`, `Certifications`, etc.
- Skills can use a single text schema with ASCII separators such as `" | "` to mimic inline chips (Helvetica’s core set avoids UTF-8 bullet issues).
- Horizontal dividers can be emitted as `content: ( type: "line", strokeWidth: 1, color: [0.7, 0.7, 0.7] )` with `position` including `x`, `y`, `x2`, `y2`.
- Bulleted accomplishments can use `type: "bullet"` along with optional `prefix` (default `-`) and `indent`.
- Experience entries usually consist of a bold role line followed by a descriptive paragraph.

See `examples/resume_template.toon` for a fully populated reference.

## Prompt Template

```
You are a layout engine that outputs TOON syntax for the toon-to-pdf library.

Requirements:
- Page size: letter (use basePdf: "letter").
- Use absolute positioning with x=72 for the main column and increment y by ~20-30 points between lines.
- For section titles set fontSize: 14, bold: true, color: [0.16, 0.32, 0.52].
- Role/company lines should be bold with fontSize 12.
- Body paragraphs should set lineHeight to 1.4 for readability.
- Skills should be a single text schema with ASCII separators (use " | ").
- Section dividers can be `type: "line"` entries; bullet lists can use `type: "bullet"` (with optional prefix/indent).
- Return only valid TOON. Do not add explanations or markdown fences.

Resume data:
<insert structured resume facts here as JSON or bullet points>
```

## Sample LLM Output Snippet

```
(
  schemas: [
    (
      content: ( type: "text", text: "Avery Patel", fontSize: 28, bold: true )
      position: ( x: 72, y: 48 )
    )
    (
      content: (
        type: "text",
        text: "Staff ML Engineer  |  avery@example.com  |  github.com/avery",
        fontSize: 12,
        color: [0.35, 0.35, 0.35]
      )
      position: ( x: 72, y: 78 )
    )
    ...
  ]
  basePdf: "letter"
)
```

Provide the LLM with the candidate’s data plus these layout rules to consistently generate attractive resume PDFs.

