# Commands 상세 가이드

> **목적**: 스킬 전용 슬래시 커맨드 작성 방법
> **위치**: `apps/{skill-name}/commands/*.md`

---

## 개요

커맨드는 사용자가 **슬래시(/)로 호출**하는 명시적 스킬 활성화 방법입니다.

### 트리거 vs 커맨드

| 방식 | 예시 | 특징 |
|------|------|------|
| **트리거** | "제안서 작성해줘" | 자동 감지, 암시적 |
| **커맨드** | `/proposal` | 명시적 호출, 정확함 |

---

## 파일 구조

### YAML Frontmatter (필수)

```yaml
---
description: R&D 프로젝트 제안서를 체계적으로 생성합니다
aliases: [prop, 제안서]
---
```

| 필드 | 필수 | 설명 | 예시 |
|------|------|------|------|
| `description` | ✅ | 커맨드 설명 (/help에 표시) | "제안서를 생성합니다" |
| `aliases` | ⬜ | 단축 명령어 목록 | `[prop, 제안서]` |

### 본문 구조 (권장)

```markdown
# Command Name

커맨드 개요 (1-2문장)

## When Activated

커맨드 실행 시 수행하는 작업 목록

## Workflow

### Step 1: [단계명]
[상세 설명]

### Step 2: [단계명]
[상세 설명]

## Options (선택)

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| `--format` | 출력 형식 | md |

## Examples

사용 예시

## Verification Checklist

완료 전 확인 사항
```

---

## 커맨드 유형별 패턴

### 1. 단순 실행 커맨드

```yaml
---
description: 스킬 설치 상태를 진단합니다
aliases: [check, 진단]
---

# Doctor

스킬 설치 및 설정 상태를 진단합니다.

## When Activated

1. 필수 파일 존재 확인
2. 설정 파일 유효성 검사
3. 의존성 패키지 확인
4. 진단 결과 출력

## Output

```
✅ SKILL.md 존재
✅ REQUIREMENTS.md 존재
⚠️  hooks/pre-tool-use.sh 실행 권한 없음
❌ python-docx 미설치

진단 결과: 2개 문제 발견
```
```

### 2. 인터뷰 기반 커맨드

```yaml
---
description: 사용자 인터뷰를 통해 요구사항을 수집합니다
aliases: [interview, 인터뷰]
---

# Interview

사용자와의 Q&A를 통해 요구사항을 체계적으로 수집합니다.

## When Activated

1. **인터뷰 모드 활성화**
2. **순차적 질문 진행** (한 번에 1개만)
3. **응답 기록 및 요약**
4. **REQUIREMENTS.md 초안 생성**

## Interview Protocol

### CRITICAL: 한 번에 하나의 질문만

| 나쁜 예 | 좋은 예 |
|---------|--------|
| "목적이 뭐고 범위는 뭐고 사용자는?" | "이 스킬의 핵심 목적은 무엇인가요?" |

### 질문 순서

1. 목적 질문 (5개)
2. 범위 질문 (6개)
3. 사용자 질문 (5개)
4. 워크플로우 질문 (6개)
5. 품질 질문 (5개)

## Completion

인터뷰 완료 시:
- `.omc/drafts/requirements-{timestamp}.md` 생성
- 사용자에게 검토 요청
```

### 3. 위임 기반 커맨드 (Orchestration)

```yaml
---
description: 최대 병렬화 모드로 제안서를 생성합니다
aliases: [fast, 빠른제안서]
---

# Proposal Ultrawork

병렬 에이전트 실행으로 제안서를 빠르게 생성합니다.

## When Activated

1. **Ultrawork 모드 활성화**
2. **병렬 에이전트 실행**
3. **결과 수집 및 통합**
4. **품질 검증**

## DELEGATION ENFORCEMENT (CRITICAL)

**YOU ARE AN ORCHESTRATOR, NOT AN IMPLEMENTER.**

| Action | YOU Do | DELEGATE |
|--------|--------|----------|
| Read files for context | ✓ | |
| Track progress (TODO) | ✓ | |
| Spawn parallel agents | ✓ | |
| **Write proposal content** | ✗ NEVER | proposal-writer |
| **Research market data** | ✗ NEVER | researcher |
| **Review quality** | ✗ NEVER | critic |

## Parallel Execution

```
// 동시에 실행
Task(researcher, "시장 조사...")        // Background
Task(proposal-writer, "구조 설계...")   // Background
Task(data-collector, "데이터 수집...")  // Background

// 결과 수집 후
Task(proposal-writer, "최종 작성...")
Task(critic, "품질 검토...")
```

## Verification Checklist

- [ ] 모든 에이전트 작업 완료
- [ ] 결과물 통합 완료
- [ ] 품질 검증 통과
- [ ] 최종 파일 저장
```

### 4. 옵션 기반 커맨드

```yaml
---
description: 다양한 형식으로 제안서를 출력합니다
aliases: [export, 출력]
---

# Proposal Export

생성된 제안서를 다양한 형식으로 변환합니다.

## Usage

```
/proposal-export [source] --format [format] --output [path]
```

## Options

| 옵션 | 설명 | 값 | 기본값 |
|------|------|-----|--------|
| `--format`, `-f` | 출력 형식 | md, docx, pdf, pptx | md |
| `--output`, `-o` | 출력 경로 | 파일 경로 | ./output/ |
| `--template`, `-t` | 템플릿 | default, formal, simple | default |
| `--lang` | 언어 | ko, en | ko |

## Examples

```bash
# Markdown → Word 변환
/proposal-export draft.md --format docx

# 특정 템플릿으로 PDF 생성
/proposal-export draft.md -f pdf -t formal

# 영문 버전 생성
/proposal-export draft.md -f docx --lang en
```

## Format-Specific Notes

### DOCX (Word)
- python-docx 필요
- 스타일 템플릿 적용
- 목차 자동 생성

### PDF
- weasyprint 또는 reportlab 필요
- CSS 스타일 지원

### PPTX (PowerPoint)
- python-pptx 필요
- 슬라이드 자동 분할
```

---

## 완전한 커맨드 템플릿

### 제안서 생성 커맨드 (전체 예시)

```yaml
---
description: R&D 프로젝트 제안서를 체계적으로 생성합니다
aliases: [prop, 제안서, rnd]
---

# Proposal

R&D 프로젝트 제안서를 체계적으로 생성하는 커맨드입니다.

## Overview

이 커맨드는 다음 기능을 제공합니다:
- 인터뷰 기반 요구사항 수집
- 템플릿 기반 구조화된 제안서 생성
- 다양한 출력 형식 지원 (MD, DOCX, PDF)

## When Activated

1. **모드 감지**: 인터뷰 필요 여부 판단
2. **정보 수집**: 필요시 인터뷰 진행
3. **구조 설계**: 제안서 목차 및 구조 결정
4. **내용 생성**: 각 섹션별 내용 작성
5. **품질 검증**: 체크리스트 기반 검증
6. **출력 생성**: 요청된 형식으로 출력

## Mode Detection

### Interview Mode (요구사항 불명확)

다음 조건 중 하나라도 해당되면 인터뷰 모드:
- 프로젝트명만 제시됨
- 구체적 목표 없음
- "제안서 만들어줘" 같은 모호한 요청

### Direct Mode (요구사항 명확)

다음 조건 모두 충족 시 직접 생성:
- 프로젝트 목적 명확
- 예산/기간 제시
- 주요 기능 나열됨
- "인터뷰 생략" 명시

## Workflow

### Phase 1: 초기화

```
[PROPOSAL MODE ACTIVATED]

프로젝트 정보를 분석 중...
- 입력된 정보: [요약]
- 모드: [Interview / Direct]
```

### Phase 2: 정보 수집 (Interview Mode)

**MANDATORY: Single Question at a Time**

질문 순서:
1. "프로젝트의 핵심 목적은 무엇인가요?"
2. "해결하려는 주요 문제점은?"
3. "예상 예산과 기간은?"
4. "주요 기능 3가지를 말씀해주세요"
5. "성공 지표는 무엇인가요?"

### Phase 3: 구조 설계

```markdown
## 제안서 구조

1. Executive Summary
2. 현황 분석 (As-Is)
   - 현재 상태
   - 문제점
   - 개선 필요성
3. 제안 내용 (To-Be)
   - 솔루션 개요
   - 상세 실행 계획
   - 일정
4. 투자 대비 효과
   - 소요 비용
   - 예상 효과 (ROI)
   - 리스크
5. 결론

이 구조로 진행할까요? (수정 요청 가능)
```

### Phase 4: 내용 생성

에이전트 위임:
```typescript
Task({
  subagent_type: 'proposal-writer',
  model: 'sonnet',
  prompt: `[수집된 정보 기반 제안서 작성]`
})
```

### Phase 5: 검증

```markdown
## 제안서 검증 결과

### 구조 체크
- [✅] Executive Summary 포함
- [✅] 현황 분석 포함
- [✅] 제안 내용 포함
- [✅] ROI 분석 포함
- [✅] 결론 포함

### 품질 체크
- [✅] 모든 주장에 근거 있음
- [✅] 정량적 목표 포함
- [⚠️] 일부 섹션 분량 부족

전체 점수: 85/100
```

### Phase 6: 출력

```
제안서 생성 완료!

📄 파일 위치:
- Markdown: .omc/outputs/proposal/ai-qc-proposal.md
- Word: .omc/outputs/proposal/ai-qc-proposal.docx

다음 작업:
- /proposal-export --format pdf  (PDF 변환)
- /proposal-review               (상세 리뷰)
```

## Options

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| `--skip-interview` | 인터뷰 생략 | false |
| `--format` | 출력 형식 (md/docx/pdf) | md |
| `--template` | 템플릿 (default/formal/simple) | default |
| `--lang` | 언어 (ko/en) | ko |

## Examples

```bash
# 기본 사용 (인터뷰 진행)
/proposal AI 기반 품질검사 시스템

# 인터뷰 생략 (정보 충분할 때)
/proposal AI 품질검사 시스템 --skip-interview

# Word 형식으로 직접 출력
/proposal 스마트팩토리 구축 --format docx

# 영문 제안서
/proposal Smart Factory --lang en
```

## Related Commands

| 커맨드 | 설명 |
|--------|------|
| `/proposal-review` | 생성된 제안서 상세 리뷰 |
| `/proposal-export` | 다른 형식으로 변환 |
| `/proposal-template` | 템플릿 관리 |

## Verification Checklist

완료 전 확인:
- [ ] 모든 필수 섹션 포함
- [ ] Executive Summary가 핵심 내용 요약
- [ ] 모든 주장에 근거/데이터 포함
- [ ] 정량적 목표 및 ROI 명시
- [ ] 출력 파일 정상 생성
- [ ] 포맷팅 오류 없음

**If ANY unchecked, CONTINUE WORKING.**

## Troubleshooting

| 문제 | 원인 | 해결 |
|------|------|------|
| Word 변환 실패 | python-docx 미설치 | `pip install python-docx` |
| 인터뷰 무한 반복 | 응답 감지 실패 | 명확한 응답 요청 |
| 빈 섹션 | 정보 부족 | 추가 질문 또는 기본값 |
```

---

## 커맨드 호출 흐름

```
┌─────────────────────────────────────────────────────────────────┐
│                    COMMAND EXECUTION FLOW                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  사용자 입력: /proposal AI 품질검사                              │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ 1. 커맨드 파싱                                           │    │
│  │    - 커맨드: proposal                                    │    │
│  │    - 인자: "AI 품질검사"                                 │    │
│  │    - 옵션: (없음)                                        │    │
│  └─────────────────────────────────────────────────────────┘    │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ 2. 커맨드 파일 로드                                      │    │
│  │    - apps/proposal/commands/proposal.md                  │    │
│  │    - YAML frontmatter 파싱                               │    │
│  │    - 본문 내용 로드                                      │    │
│  └─────────────────────────────────────────────────────────┘    │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ 3. 컨텍스트 주입                                         │    │
│  │    - 커맨드 내용을 시스템 프롬프트에 추가                │    │
│  │    - 관련 스킬 (SKILL.md) 내용 추가                      │    │
│  └─────────────────────────────────────────────────────────┘    │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ 4. 실행                                                  │    │
│  │    - 커맨드 지침에 따라 작업 수행                        │    │
│  │    - 에이전트 위임 (필요시)                              │    │
│  │    - 출력 생성                                           │    │
│  └─────────────────────────────────────────────────────────┘    │
│       │                                                          │
│       ▼                                                          │
│  완료                                                            │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 체크리스트

### 커맨드 파일 검증

```markdown
## 커맨드 품질 체크리스트

### YAML Frontmatter
- [ ] description: 한 줄 설명
- [ ] aliases: 단축 명령어 (선택)

### 본문 구조
- [ ] # Command Name: 커맨드 제목
- [ ] Overview/개요: 기능 요약
- [ ] When Activated: 실행 시 동작
- [ ] Workflow: 단계별 흐름

### 옵션 (해당 시)
- [ ] 옵션 테이블 포함
- [ ] 기본값 명시
- [ ] 사용 예시

### 예시
- [ ] 기본 사용 예시
- [ ] 옵션 사용 예시
- [ ] 에지 케이스 예시

### 검증
- [ ] Verification Checklist 포함
- [ ] Troubleshooting 섹션 (복잡한 커맨드)
```

---

## 참고

- [메인 문서](../SKILL-SYSTEM-KNOWLEDGE.md) - 전체 시스템 개요
- [Agents 가이드](./agents.md) - 에이전트 작성 방법
- [Hooks 가이드](./hooks.md) - 훅 스크립트 작성 방법
- [예시: proposal](./examples/proposal/) - 완전한 제안서 스킬 예시
