from project import (
    build_output_filename,
    collect_placeholders,
    find_placeholders,
    replace_placeholders,
)


class MockParagraph:
    def __init__(self, text):
        self.text = text


def test_find_placeholders():
    text = "Hello {{name}} from {{city}} and again {{name}}"
    assert find_placeholders(text) == ["city", "name"]


def test_collect_placeholders():
    paragraphs = [
        MockParagraph("{{name}}"),
        MockParagraph("Lives in {{city}}"),
        MockParagraph("No placeholder here"),
    ]
    assert collect_placeholders(paragraphs) == ["city", "name"]


def test_replace_placeholders():
    text = "Hello {{name}}, welcome to {{city}}."
    mapping = {"name": "Joaquín", "city": "Mar del Plata"}
    assert replace_placeholders(text, mapping) == "Hello Joaquín, welcome to Mar del Plata."


def test_replace_placeholders_leaves_unknown_value():
    text = "Hello {{name}} and {{country}}"
    mapping = {"name": "Joaquín"}
    assert replace_placeholders(text, mapping) == "Hello Joaquín and {{country}}"


def test_build_output_filename():
    assert build_output_filename("template.docx") == "template_filled.docx"