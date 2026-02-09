"""
Quarto/Pandoc 스타일의 Word Reference Document(템플릿) 생성 스크립트.

이 스크립트는 커스텀 스타일이 정의된 .docx 참조 문서를 생성합니다.
Quarto의 `reference-doc` 옵션에서 사용하거나,
generate_word.py에서 직접 템플릿으로 활용할 수 있습니다.

사용법:
    python create_reference_template.py [output_path]
    기본 출력: custom-reference.docx
"""

import sys
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE


def create_reference_template(output_path: str = "custom-reference.docx") -> None:
    doc = Document()

    # ── 페이지 설정 ──
    section = doc.sections[0]
    section.page_width = Cm(21.0)    # A4
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.18)
    section.right_margin = Cm(3.18)

    # ── 기본 폰트 설정 ──
    style_normal = doc.styles["Normal"]
    font = style_normal.font
    font.name = "Malgun Gothic"  # 맑은 고딕 (한글 지원)
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    paragraph_format = style_normal.paragraph_format
    paragraph_format.space_after = Pt(8)
    paragraph_format.line_spacing = 1.15

    # ── 제목 스타일 (Title) ──
    style_title = doc.styles["Title"]
    style_title.font.name = "Malgun Gothic"
    style_title.font.size = Pt(28)
    style_title.font.bold = True
    style_title.font.color.rgb = RGBColor(0x1A, 0x47, 0x8A)  # 진한 파란색
    style_title.paragraph_format.space_after = Pt(4)
    style_title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # ── 부제목 스타일 (Subtitle) ──
    style_subtitle = doc.styles["Subtitle"]
    style_subtitle.font.name = "Malgun Gothic"
    style_subtitle.font.size = Pt(14)
    style_subtitle.font.italic = True
    style_subtitle.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    style_subtitle.paragraph_format.space_after = Pt(20)

    # ── Heading 1 ──
    h1 = doc.styles["Heading 1"]
    h1.font.name = "Malgun Gothic"
    h1.font.size = Pt(20)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0x1A, 0x47, 0x8A)
    h1.paragraph_format.space_before = Pt(24)
    h1.paragraph_format.space_after = Pt(8)
    h1.paragraph_format.keep_with_next = True

    # ── Heading 2 ──
    h2 = doc.styles["Heading 2"]
    h2.font.name = "Malgun Gothic"
    h2.font.size = Pt(16)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0x2D, 0x6B, 0xB4)
    h2.paragraph_format.space_before = Pt(18)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True

    # ── Heading 3 ──
    h3 = doc.styles["Heading 3"]
    h3.font.name = "Malgun Gothic"
    h3.font.size = Pt(13)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor(0x3D, 0x85, 0xC6)
    h3.paragraph_format.space_before = Pt(12)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True

    # ── 인용 스타일 (Block Quote) ──
    # Pandoc은 "Block Text" 스타일을 사용
    try:
        block_text = doc.styles["Block Text"]
    except KeyError:
        block_text = doc.styles.add_style("Block Text", WD_STYLE_TYPE.PARAGRAPH)
    block_text.font.name = "Malgun Gothic"
    block_text.font.size = Pt(11)
    block_text.font.italic = True
    block_text.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    block_text.paragraph_format.left_indent = Cm(1.27)
    block_text.paragraph_format.space_before = Pt(6)
    block_text.paragraph_format.space_after = Pt(6)

    # ── 코드 스타일 (Source Code) ──
    # Pandoc은 "Source Code" 스타일을 사용
    try:
        source_code = doc.styles["Source Code"]
    except KeyError:
        source_code = doc.styles.add_style("Source Code", WD_STYLE_TYPE.PARAGRAPH)
    source_code.font.name = "Consolas"
    source_code.font.size = Pt(9.5)
    source_code.font.color.rgb = RGBColor(0x2D, 0x2D, 0x2D)
    source_code.paragraph_format.space_before = Pt(4)
    source_code.paragraph_format.space_after = Pt(4)
    source_code.paragraph_format.line_spacing = 1.0

    # ── 인라인 코드 (Verbatim Char) ──
    try:
        verbatim_char = doc.styles["Verbatim Char"]
    except KeyError:
        verbatim_char = doc.styles.add_style("Verbatim Char", WD_STYLE_TYPE.CHARACTER)
    verbatim_char.font.name = "Consolas"
    verbatim_char.font.size = Pt(10)
    verbatim_char.font.color.rgb = RGBColor(0xC7, 0x25, 0x4E)

    # ── 표 스타일 설정 ──
    # 기본 Table Grid 스타일은 이미 존재하므로 활용

    # ── 캡션 스타일 ──
    try:
        caption_style = doc.styles["Caption"]
    except KeyError:
        caption_style = doc.styles.add_style("Caption", WD_STYLE_TYPE.PARAGRAPH)
    caption_style.font.name = "Malgun Gothic"
    caption_style.font.size = Pt(9)
    caption_style.font.italic = True
    caption_style.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    caption_style.paragraph_format.space_before = Pt(4)
    caption_style.paragraph_format.space_after = Pt(12)
    caption_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ── 샘플 텍스트 추가 (스타일 참조용) ──
    doc.add_paragraph("문서 제목 (Title)", style="Title")
    doc.add_paragraph("부제목 (Subtitle)", style="Subtitle")
    doc.add_paragraph("제목 1 (Heading 1)", style="Heading 1")
    doc.add_paragraph(
        "본문 텍스트 예시입니다. 이 참조 문서의 스타일을 수정하면 "
        "Quarto/Pandoc으로 생성하는 모든 Word 문서에 반영됩니다.",
        style="Normal",
    )
    doc.add_paragraph("제목 2 (Heading 2)", style="Heading 2")
    doc.add_paragraph(
        "인용문 예시: 이 텍스트는 블록 인용 스타일을 보여줍니다.",
        style="Block Text",
    )
    doc.add_paragraph("제목 3 (Heading 3)", style="Heading 3")
    doc.add_paragraph("print('코드 블록 예시')", style="Source Code")
    doc.add_paragraph("그림 1: 캡션 예시", style="Caption")

    doc.save(output_path)
    print(f"Reference template created: {output_path}")


if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "custom-reference.docx"
    create_reference_template(output)
