"""
커스텀 템플릿(reference document)을 적용하여 Word 문서를 생성하는 스크립트.

Quarto의 reference-doc 방식과 동일한 원리로, 미리 정의된 스타일이 담긴
참조 문서(.docx)를 기반으로 콘텐츠를 채워 넣습니다.

사용법:
    python generate_word.py [--template TEMPLATE_PATH] [--output OUTPUT_PATH]

    기본 템플릿: custom-reference.docx
    기본 출력:   output.docx
"""

import argparse
import os
from datetime import datetime

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn


def apply_table_style(table):
    """테이블에 기본 스타일(테두리, 헤더 음영)을 적용합니다."""
    tbl = table._tbl
    tbl_pr = tbl.tblPr if tbl.tblPr is not None else tbl._add_tblPr()

    # 테두리 설정
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        from lxml import etree
        borders = etree.SubElement(tbl_pr, qn("w:tblBorders"))
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        element = borders.find(qn(f"w:{edge}"))
        if element is None:
            from lxml import etree
            element = etree.SubElement(borders, qn(f"w:{edge}"))
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), "AAAAAA")

    # 헤더 행 음영
    for cell in table.rows[0].cells:
        shading = cell._element.find(qn("w:tcPr"))
        if shading is None:
            from lxml import etree
            shading = etree.SubElement(cell._element, qn("w:tcPr"))
        shd = shading.find(qn("w:shd"))
        if shd is None:
            from lxml import etree
            shd = etree.SubElement(shading, qn("w:shd"))
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "1A478A")
        # 헤더 텍스트 흰색
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.bold = True


def generate_document(template_path: str, output_path: str) -> None:
    """템플릿을 기반으로 새 문서를 생성합니다."""

    if os.path.exists(template_path):
        # 템플릿의 스타일을 상속받아 새 문서 생성
        doc = Document(template_path)
        # 템플릿의 샘플 텍스트 제거 (본문만)
        for paragraph in doc.paragraphs:
            p_element = paragraph._element
            p_element.getparent().remove(p_element)
        print(f"Template loaded: {template_path}")
    else:
        print(f"Warning: Template not found at '{template_path}'. Using default styles.")
        doc = Document()

    # ── 제목 페이지 ──
    doc.add_paragraph("Oh My Claude Code", style="Title")
    doc.add_paragraph("프로젝트 보고서", style="Subtitle")

    # 날짜 및 저자 정보
    date_para = doc.add_paragraph()
    date_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = date_para.add_run(f"작성일: {datetime.now().strftime('%Y년 %m월 %d일')}")
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    author_para = doc.add_paragraph()
    author_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = author_para.add_run("작성자: Claude Code")
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    # ── 본문 시작 ──
    doc.add_paragraph("개요", style="Heading 1")
    doc.add_paragraph(
        "Oh My Claude Code는 Claude Code CLI를 위한 멀티 에이전트 오케스트레이션 시스템입니다. "
        "32개 이상의 전문 에이전트를 통해 소프트웨어 개발 워크플로우를 자동화합니다."
    )

    doc.add_paragraph("주요 기능", style="Heading 1")

    doc.add_paragraph("에이전트 시스템", style="Heading 2")
    doc.add_paragraph(
        "다양한 전문 에이전트가 작업을 분담하여 처리합니다. "
        "아키텍트, 실행자, 연구자, QA 테스터, 보안 리뷰어 등 "
        "역할별로 최적화된 에이전트가 협업합니다."
    )

    # 에이전트 목록 테이블
    doc.add_paragraph("주요 에이전트 목록", style="Heading 3")
    table = doc.add_table(rows=6, cols=3)
    headers = ["에이전트", "역할", "설명"]
    data = [
        ["Architect", "설계", "시스템 아키텍처 설계 및 계획 수립"],
        ["Executor", "실행", "코드 작성 및 구현 작업 수행"],
        ["Researcher", "연구", "코드베이스 탐색 및 정보 수집"],
        ["QA Tester", "테스트", "품질 보증 및 테스트 자동화"],
        ["Security Reviewer", "보안", "보안 취약점 분석 및 리뷰"],
    ]
    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = header
    for row_idx, row_data in enumerate(data, start=1):
        for col_idx, cell_text in enumerate(row_data):
            table.rows[row_idx].cells[col_idx].text = cell_text

    apply_table_style(table)
    doc.add_paragraph("표 1: 주요 에이전트 목록", style="Caption")

    doc.add_paragraph("스킬 시스템", style="Heading 2")
    doc.add_paragraph(
        "35개의 빌트인 스킬이 슬래시 명령어를 통해 활성화됩니다. "
        "코드 리뷰, 보안 감사, TDD 가이드, 자동 파일럿 등 "
        "다양한 워크플로우를 지원합니다."
    )

    # 스킬 예시 (블록 인용)
    try:
        doc.add_paragraph(
            "/autopilot - 자동 파일럿 모드로 작업을 연속 수행합니다.\n"
            "/code-review - 코드 품질 리뷰를 자동으로 실행합니다.\n"
            "/security-review - 보안 취약점을 분석합니다.",
            style="Block Text",
        )
    except KeyError:
        para = doc.add_paragraph(
            "/autopilot - 자동 파일럿 모드로 작업을 연속 수행합니다.\n"
            "/code-review - 코드 품질 리뷰를 자동으로 실행합니다.\n"
            "/security-review - 보안 취약점을 분석합니다.",
        )
        para.paragraph_format.left_indent = Cm(1.27)

    doc.add_paragraph("기술 스택", style="Heading 1")
    doc.add_paragraph(
        "프로젝트는 다음 기술 스택을 기반으로 구축되었습니다:"
    )

    # 기술 스택 테이블
    tech_table = doc.add_table(rows=5, cols=2)
    tech_headers = ["기술", "용도"]
    tech_data = [
        ["TypeScript", "핵심 코드베이스"],
        ["Node.js 20+", "런타임 환경"],
        ["Vitest", "테스트 프레임워크"],
        ["Python", "브릿지 모듈"],
    ]
    for i, header in enumerate(tech_headers):
        tech_table.rows[0].cells[i].text = header
    for row_idx, row_data in enumerate(tech_data, start=1):
        for col_idx, cell_text in enumerate(row_data):
            tech_table.rows[row_idx].cells[col_idx].text = cell_text

    apply_table_style(tech_table)
    doc.add_paragraph("표 2: 기술 스택", style="Caption")

    # 코드 예시
    doc.add_paragraph("설치 방법", style="Heading 2")
    doc.add_paragraph("다음 명령어로 설치할 수 있습니다:")
    try:
        doc.add_paragraph(
            "npm install -g oh-my-claude-sisyphus\n"
            "omc setup",
            style="Source Code",
        )
    except KeyError:
        code_para = doc.add_paragraph(
            "npm install -g oh-my-claude-sisyphus\n"
            "omc setup",
        )
        for run in code_para.runs:
            run.font.name = "Consolas"
            run.font.size = Pt(9.5)

    doc.add_paragraph("결론", style="Heading 1")
    doc.add_paragraph(
        "Oh My Claude Code는 Claude Code CLI의 기능을 극대화하는 "
        "강력한 플러그인 시스템입니다. 멀티 에이전트 협업을 통해 "
        "소프트웨어 개발의 생산성을 크게 향상시킬 수 있습니다."
    )

    doc.save(output_path)
    print(f"Document generated: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="커스텀 템플릿을 적용하여 Word 문서를 생성합니다."
    )
    parser.add_argument(
        "--template",
        default="custom-reference.docx",
        help="참조 문서(템플릿) 경로 (기본: custom-reference.docx)",
    )
    parser.add_argument(
        "--output",
        default="output.docx",
        help="출력 파일 경로 (기본: output.docx)",
    )
    args = parser.parse_args()
    generate_document(args.template, args.output)


if __name__ == "__main__":
    main()
