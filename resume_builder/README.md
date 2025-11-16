# Resume Builder

Opinionated layout engine that converts structured JSON (produced by an LLM) into a polished resume PDF. It relies on the `toon-to-pdf` package for rendering, but hides all coordinate math, margins, and typography decisions.

## Workflow

1. **Prompt an LLM** to emit JSON describing the resume. Suggested schema:

```json
{
  "header": {
    "name": "Archit Golatkar",
    "subtitle": "Machine Learning Engineer",
    "contact": ["College Park, MD", "(240) 501-6464", "arc@example.com"]
  },
  "sections": [
    {
      "title": "Summary",
      "paragraphs": [
        "Hands-on ML engineer with experience building production LLM systems."
      ]
    },
    {
      "title": "Experience",
      "entries": [
        {
          "headline": "Data Scientist Intern | Otsuka | May 2025 - Aug 2025",
          "bullets": [
            "Developed an agentic LLM-based email compliance system reducing false positives by ~70%.",
            "Analyzed PKU patient journeys using graph techniques to identify best practices."
          ]
        }
      ]
    }
  ],
  "skills": ["Python", "PyTorch", "LangChain", "AWS"]
}
```

2. **Render** using the CLI:

```bash
cd resume_builder
pip install -e .
resume-builder data/resume.json output/resume.pdf
```

3. **Programmatic usage** is also supported:

```python
from builder.renderer import render_resume_to_pdf

render_resume_to_pdf(resume_data, "resume.pdf")
```

## Customization

The `ResumeTheme` dataclass (in `builder/theme.py`) controls margins, fonts, colors, and spacing. Pass your own theme into the builder if you need a different look.

## Tests

Run `python -m pytest` (or `python -m unittest discover`) from the `resume_builder` directory to validate layout serialization.

