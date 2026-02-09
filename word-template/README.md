# Word Template Output

커스텀 템플릿이 적용된 Word(.docx) 파일을 생성합니다.

## 방법 1: Python 스크립트 (Quarto 없이)

```bash
# 1. 참조 문서(템플릿) 생성
python create_reference_template.py

# 2. 템플릿을 적용하여 Word 문서 생성
python generate_word.py --template custom-reference.docx --output output.docx
```

## 방법 2: Quarto 사용

Quarto가 설치된 환경에서:

```bash
# 1. 참조 문서(템플릿) 생성
python create_reference_template.py

# 2. Quarto로 렌더링
quarto render report.qmd
```

## 템플릿 커스터마이징

`custom-reference.docx`를 MS Word에서 열어 스타일을 수정하면,
이후 생성되는 모든 문서에 반영됩니다.

수정 가능한 스타일:
- **Title / Subtitle**: 제목, 부제목
- **Heading 1~3**: 섹션 제목
- **Normal**: 본문 텍스트
- **Block Text**: 인용문
- **Source Code**: 코드 블록
- **Caption**: 표/그림 캡션

## 파일 구조

```
word-template/
├── _quarto.yml                  # Quarto 프로젝트 설정
├── report.qmd                   # Quarto 문서 소스
├── create_reference_template.py # 참조 문서 생성 스크립트
├── generate_word.py             # Word 문서 생성 스크립트
├── custom-reference.docx        # 생성된 참조 문서 (템플릿)
└── output.docx                  # 생성된 최종 문서
```
