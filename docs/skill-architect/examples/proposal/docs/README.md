# Proposal Skill - 사용자 가이드

## 개요

R&D 프로젝트 제안서를 체계적으로 생성하는 스킬입니다. 정부 과제, 기업 프로젝트, 투자 제안서 등 다양한 형태의 제안서를 표준화된 구조로 작성합니다.

## 설치

### 요구사항

- Claude Code 1.0+
- jq 1.6+ (권장)
- Bash 4.0+

### 설치 방법

```bash
# 스킬 디렉토리 복사
cp -r proposal/ ~/.claude/skills/proposal/

# 훅 스크립트 권한 설정
chmod +x ~/.claude/skills/proposal/hooks/*.sh

# 설정 파일에 스킬 등록 (선택)
# ~/.claude/settings.json 또는 프로젝트의 .claude/settings.json
```

## 사용법

### 기본 사용

```bash
# 키워드로 자동 활성화
> AI 품질검사 시스템 제안서 작성해줘

# 슬래시 커맨드
> /proposal 스마트팩토리 구축

# 별칭 사용
> /prop 빅데이터 분석 플랫폼
> /rnd 신약 개발 프로젝트
```

### 옵션

| 옵션 | 설명 | 기본값 | 예시 |
|------|------|--------|------|
| `--skip-interview` | 인터뷰 모드 생략 | false | `/proposal 프로젝트명 --skip-interview` |
| `--format` | 출력 형식 | md | `/proposal 프로젝트명 --format docx` |
| `--template` | 템플릿 선택 | default | `/proposal 프로젝트명 --template government` |

### 출력 형식

- `md` - Markdown (기본)
- `docx` - Microsoft Word
- `pdf` - PDF (docx 변환)

### 템플릿

| 템플릿 | 용도 | 특징 |
|--------|------|------|
| `default` | 일반 제안서 | 표준 5섹션 구조 |
| `government` | 정부 R&D 과제 | 연구 목표, 추진 체계, 예산 |
| `investment` | 투자 제안서 | 시장 분석, 재무 예측, Exit 전략 |
| `internal` | 내부 프로젝트 | 간소화된 구조 |

## 워크플로우

### 1. 스킬 활성화

키워드 감지 또는 슬래시 커맨드로 스킬이 활성화됩니다.

```
[PROPOSAL MODE ACTIVATED]

프로젝트 정보 분석 중...
- 입력: [요약]
- 모드: [Interview / Direct]
```

### 2. 모드 선택

**Interview Mode** (정보 부족 시):
- 순차적 질문으로 정보 수집
- 5개 핵심 질문

**Direct Mode** (정보 충분 시):
- 즉시 제안서 작성
- `--skip-interview` 옵션 사용

### 3. 구조 설계

```markdown
## 제안서 구조

1. Executive Summary
2. 현황 분석 (As-Is)
3. 제안 내용 (To-Be)
4. 투자 대비 효과
5. 결론

이 구조로 진행할까요?
```

### 4. 내용 생성

에이전트가 각 섹션을 순차적으로 작성합니다.

### 5. 검증 및 출력

```
## 검증 결과

점수: 85/100

파일 생성:
- .omc/outputs/proposal/프로젝트명.md
```

## 인터뷰 질문

Interview Mode에서 묻는 질문:

1. "프로젝트의 핵심 목적은 무엇인가요?"
2. "해결하려는 주요 문제점은?"
3. "예상 예산과 기간은?"
4. "핵심 기능 3가지를 말씀해주세요"
5. "성공 지표는 무엇인가요?"

## 출력 구조

```markdown
# [프로젝트명] 제안서

> 작성일: YYYY-MM-DD
> 버전: 1.0

---

## Executive Summary
[1-2 페이지 핵심 요약]

## 1. 현황 분석 (As-Is)
### 1.1 현재 상태
### 1.2 문제점
### 1.3 개선 필요성

## 2. 제안 내용 (To-Be)
### 2.1 솔루션 개요
### 2.2 상세 실행 계획
### 2.3 일정

## 3. 투자 대비 효과
### 3.1 소요 비용
### 3.2 예상 효과 (ROI)
### 3.3 리스크 및 대응

## 4. 결론
[핵심 요약 및 승인 요청]
```

## 파일 위치

| 파일 유형 | 경로 |
|----------|------|
| 세션 상태 | `.omc/state/proposal-session.json` |
| 초안 | `.omc/drafts/proposal-{timestamp}.md` |
| 최종 출력 | `.omc/outputs/proposal/{project-name}.md` |

## 트러블슈팅

### 스킬이 활성화되지 않음

**원인**: 키워드가 감지되지 않음

**해결**:
```bash
# 훅 스크립트 권한 확인
ls -la hooks/user-prompt-submit.sh

# jq 설치 확인
which jq

# 직접 슬래시 커맨드 사용
/proposal 프로젝트명
```

### 중단할 수 없음

**원인**: 진행 중인 세션이 있음

**해결**:
```bash
# 세션 상태 확인
cat .omc/state/proposal-session.json

# 강제 취소
/proposal-cancel

# 상태 파일 삭제 (최후 수단)
rm .omc/state/proposal-session.json
```

### 출력 파일이 생성되지 않음

**원인**: 에이전트가 완료 전 중단됨

**해결**:
```bash
# 초안 확인
ls .omc/drafts/

# 초안에서 복구
cp .omc/drafts/proposal-*.md .omc/outputs/proposal/
```

## 품질 기준

생성된 제안서는 다음 기준을 충족해야 합니다:

### 구조 (필수)
- [x] Executive Summary
- [x] 현황 분석 (As-Is)
- [x] 제안 내용 (To-Be)
- [x] ROI 분석
- [x] 결론

### 품질 (권장)
- [x] 모든 주장에 근거/데이터
- [x] 정량적 목표 (최소 3개)
- [x] 리스크-대응 쌍
- [x] 오타/문법 오류 없음

## API 참조

### 에이전트

| 에이전트 | 역할 | 모델 |
|---------|------|------|
| `proposal-writer` | 제안서 작성 | Sonnet |

### 훅

| 훅 | 이벤트 | 역할 |
|----|--------|------|
| `user-prompt-submit.sh` | UserPromptSubmit | 키워드 감지, 스킬 활성화 |
| `stop.sh` | Stop | 미완료 세션 중단 방지 |

### 상태 파일 스키마

```json
{
  "sessionId": "string",
  "activatedAt": "ISO8601",
  "status": "active | completed | cancelled",
  "phase": "initialization | interview | writing | review"
}
```

---

*버전: 1.0.0 | 마지막 업데이트: 2025-01-27*
