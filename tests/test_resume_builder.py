from toon_to_pdf.resume_builder import ResumeBuilder, ResumeTheme


def test_resume_builder_generates_structured_schemas():
    builder = ResumeBuilder(ResumeTheme(margin_left=40, margin_top=60))
    builder.add_section_title("Summary")
    builder.add_paragraph("Hands-on ML engineer.")
    builder.add_bullet("Built RAG systems")
    builder.add_divider()
    builder.add_section_title("Skills")
    builder.add_paragraph("Python | PyTorch | LangChain")

    result = builder.build_dict()

    assert result["basePdf"] == "letter"
    assert len(result["schemas"]) == 6
    assert result["schemas"][0]["content"]["text"] == "Summary"
    assert result["schemas"][2]["content"]["type"] == "bullet"
    assert result["schemas"][3]["content"]["type"] == "line"


def test_resume_builder_toon_output_is_string():
    builder = ResumeBuilder()
    builder.add_section_title("Summary")
    builder.add_paragraph("Example content")

    toon_string = builder.build_toon()

    assert isinstance(toon_string, str)
    assert "Summary" in toon_string

