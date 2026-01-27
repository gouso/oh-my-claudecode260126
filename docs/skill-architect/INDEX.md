# Skill Architect - 빠른 시작 가이드

> **이 문서를 읽는 Claude Code를 위한 안내**
>
> 이 INDEX.md는 스킬 개발의 **진입점**입니다. 여기서 시작하세요.

---

## 핵심 원칙 (반드시 준수)

```
┌─────────────────────────────────────────────────────────────────┐
│                    SKILL ARCHITECT PRINCIPLES                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. REQUIREMENTS FIRST - 요구사항 없이 구현 시작 금지            │
│  2. USER APPROVAL - 각 Phase 승인 후 다음 진행                   │
│  3. CHANGELOG ALWAYS - 모든 파일 변경은 체인지로그에 기록        │
│  4. 5-PHASE WORKFLOW - Interview→Design→Implement→Validate→Release│
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 문서 구조 및 읽는 순서

```
docs/skill-architect/
│
├── INDEX.md          ◀── 1. 지금 읽고 있는 문서 (시작점)
│
├── workflow.md       ◀── 2. 전체 워크플로우 이해 (필독)
│
├── requirements.md   ◀── 3. Phase 1: 요구사항 수집 방법
├── changelog.md      ◀── 4. 변경 이력 관리 방법
│
├── agents.md         ◀── 5. Phase 3: 에이전트 작성법
├── commands.md       ◀── 6. Phase 3: 커맨드 작성법
├── hooks.md          ◀── 7. Phase 3: 훅 작성법
├── src.md            ◀── 8. Phase 3: 소스 코드 작성법
├── mcp.md            ◀── 9. Phase 3: MCP 서버 작성법 (선택)
│
└── examples/         ◀── 10. 완전한 예시 참조
    ├── proposal/           # 스킬 구현
    ├── requirements/       # 요구사항 예시
    └── changelog/          # 체인지로그 예시
```

---

## 빠른 시작 체크리스트

사용자가 스킬 개발을 요청하면 다음 순서를 따르세요:

### Phase 1: INTERVIEW (요구사항 수집)

```
□ 1.1 요구사항 폴더 생성
      → apps/requirements/{skill-name}/

□ 1.2 인터뷰 시작 안내
      "스킬 개발을 시작합니다. 몇 가지 질문을 드리겠습니다."

□ 1.3 5개 핵심 질문 순차 진행
      Q1: 목적 → Q2: 문제점 → Q3: 예산/기간 → Q4: 핵심 기능 → Q5: 성공 지표

□ 1.4 수집 정보 요약 및 확인 요청
      "이 정보가 맞나요? 승인하시면 설계를 시작합니다."

□ 1.5 승인 후 파일 생성
      → apps/requirements/{skill-name}/CURRENT.md
      → apps/requirements/{skill-name}/INTERVIEW.md
```

### Phase 2: DESIGN (설계)

```
□ 2.1 스킬 폴더 구조 생성
      → apps/{skill-name}/
      → apps/changelog/{skill-name}/

□ 2.2 SKILL.md 작성
      → YAML frontmatter + 워크플로우 + 품질 기준

□ 2.3 DEPENDENCIES.md 작성
      → 파일 의존성 그래프

□ 2.4 설계 검토 및 승인 요청
      "이 설계가 맞나요? 승인하시면 구현을 시작합니다."
```

### Phase 3: IMPLEMENT (구현)

```
□ 3.1 에이전트 구현
      → agents/{agent-name}.md (agents.md 참조)

□ 3.2 커맨드 구현
      → commands/{command-name}.md (commands.md 참조)

□ 3.3 훅 구현 (필요시)
      → hooks/*.sh 또는 *.mjs (hooks.md 참조)

□ 3.4 문서 작성
      → docs/README.md

□ 3.5 체인지로그 업데이트
      → changelog/{skill-name}/CHANGELOG.md [Unreleased]
```

### Phase 4: VALIDATE (검증)

```
□ 4.1 구조 검증
      - 필수 파일 존재 확인
      - YAML frontmatter 유효성

□ 4.2 요구사항 대조
      - 모든 기능 요구사항 충족 여부

□ 4.3 품질 체크리스트
      - 문서 완성도
      - 코드 스타일
```

### Phase 5: RELEASE (릴리스)

```
□ 5.1 버전 결정 (MAJOR.MINOR.PATCH)

□ 5.2 체인지로그 완성
      → [Unreleased] → [X.Y.Z] - YYYY-MM-DD

□ 5.3 릴리스 노트 작성
      → changelog/{skill-name}/RELEASES.md

□ 5.4 요구사항 스냅샷
      → requirements/{skill-name}/vX.Y.Z.md

□ 5.5 완료 보고
```

---

## 전체 대화 시나리오 예시

### 시나리오: "제안서 스킬 만들어줘"

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: 제안서 스킬 만들어줘
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
## 스킬 개발 시작: proposal

요구사항을 정의하기 위해 몇 가지 질문을 드리겠습니다.
총 5개의 핵심 질문이 있습니다.

---

### 질문 1/5: 목적

"이 제안서 스킬의 핵심 목적은 무엇인가요?"

예시:
- "R&D 제안서 작성 시간을 단축하고 싶어요"
- "일관된 품질의 제안서를 만들고 싶어요"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: R&D 제안서 작성을 자동화하고 싶어. 매번 8시간씩 걸려서 힘들어
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
### 질문 2/5: 문제점

목적 확인: "R&D 제안서 작성 자동화, 시간 단축 (현재 8시간)" ✓

"현재 제안서 작성 시 겪는 주요 문제점은 무엇인가요?"

예시:
- "매번 구조를 새로 잡아야 해요"
- "필수 항목을 자주 누락해요"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: 구조도 매번 새로 잡고, ROI 분석이랑 리스크 항목을 자주 빼먹어
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
### 질문 3/5: 예산/기간

문제점 확인: "구조 반복 설계, ROI/리스크 항목 누락" ✓

"예상 예산과 기간은 어떻게 되나요?"

예시:
- "내부 도구라 예산은 없어요"
- "이번 주 안에 사용하고 싶어요"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: 예산은 따로 없고, 바로 쓸 수 있으면 좋겠어
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
### 질문 4/5: 핵심 기능

예산/기간 확인: "예산 없음, 즉시 사용" ✓

"반드시 포함해야 할 핵심 기능 3가지를 말씀해주세요."

예시:
- "질문으로 정보 수집"
- "표준 구조 적용"
- "품질 검증"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: 1. 대화로 정보 수집 2. 표준 템플릿 적용 3. 빠진 항목 체크
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
### 질문 5/5: 성공 지표

핵심 기능 확인: "인터뷰 정보 수집, 표준 템플릿, 품질 검증" ✓

"이 스킬이 성공했다고 판단할 수 있는 지표는 무엇인가요?"

예시:
- "작성 시간 2시간 이내"
- "필수 항목 누락 0건"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: 2시간 안에 끝나고, 필수 항목 빠짐없이 들어가면 성공이야
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
## Phase 1 완료 - 인터뷰 요약

### 수집된 정보

| 항목 | 값 |
|------|-----|
| 목적 | R&D 제안서 작성 자동화 |
| 문제점 | 구조 반복, ROI/리스크 누락, 8시간 소요 |
| 예산/기간 | 없음 / 즉시 |
| 핵심 기능 | 인터뷰, 표준 템플릿, 품질 검증 |
| 성공 지표 | 2시간 이내, 누락 0건 |

### 생성된 파일
- ✅ apps/requirements/proposal/CURRENT.md
- ✅ apps/requirements/proposal/INTERVIEW.md

---

이 정보가 맞나요?
- **승인**: "OK" 또는 "승인"
- **수정**: 수정할 내용을 말씀해주세요

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: 승인
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
## Phase 2: 설계 시작

요구사항을 바탕으로 스킬을 설계합니다.

### 생성할 구조

apps/proposal/
├── SKILL.md
├── DEPENDENCIES.md
├── agents/proposal-writer.md
├── commands/proposal.md
├── hooks/user-prompt-submit.sh
├── hooks/stop.sh
└── docs/README.md

apps/changelog/proposal/
├── CHANGELOG.md
└── RELEASES.md

### 워크플로우

[사용자 입력] → [키워드 감지] → [모드 판단] → [인터뷰/직접] → [생성] → [검증] → [출력]

---

이 설계가 맞나요?
- **승인**: "OK" 또는 "승인"
- **수정**: 수정할 내용을 말씀해주세요

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
사용자: OK
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Claude:
## Phase 3: 구현 시작

설계를 바탕으로 파일을 생성합니다.

### 진행 상황

- ✅ agents/proposal-writer.md
- ✅ commands/proposal.md
- ✅ hooks/user-prompt-submit.sh
- ✅ hooks/stop.sh
- ✅ docs/README.md
- ✅ SKILL.md
- ✅ DEPENDENCIES.md

### 체인지로그 업데이트
- ✅ changelog/proposal/CHANGELOG.md [Unreleased]

---

## Phase 4: 검증

### 구조 검증 ✅
- 모든 필수 파일 존재
- YAML frontmatter 유효

### 요구사항 대조 ✅
- FR-001 인터뷰 정보 수집: ✅
- FR-002 표준 템플릿: ✅
- FR-003 품질 검증: ✅

### 품질 점수: 95/100

---

## Phase 5: 릴리스

버전: v1.0.0
날짜: 2025-01-27

### 업데이트된 파일
- ✅ changelog/proposal/CHANGELOG.md
- ✅ changelog/proposal/RELEASES.md
- ✅ requirements/proposal/v1.0.0.md

---

## 🎉 스킬 개발 완료!

### 사용 방법

# 키워드로 활성화
> 제안서 만들어줘

# 슬래시 커맨드
> /proposal AI 품질검사 시스템

### 출력 위치
.omc/outputs/proposal/{project-name}.md
```

---

## 트러블슈팅

### 문제 1: 인터뷰 중간에 사용자가 떠남

**상황**: Phase 1 인터뷰 도중 세션 중단

**해결**:
```
1. 현재 상태 저장
   → .omc/state/skill-development/{skill-name}.json

2. 재개 시 안내
   "이전 세션에서 proposal 스킬 개발이 중단되었습니다.
    질문 3/5에서 멈췄습니다. 계속할까요? (Y/n)"

3. 사용자가 Y 선택 시
   → 저장된 상태에서 이어서 진행
```

### 문제 2: 파일 생성 실패

**상황**: Write 도구 실패

**해결**:
```
1. 에러 메시지 확인
   "파일 생성에 실패했습니다: [에러 내용]"

2. 재시도
   → 최대 3회 재시도

3. 계속 실패 시
   "파일 생성이 실패했습니다. 수동으로 생성해주세요:
    경로: apps/proposal/SKILL.md
    내용: [내용 출력]"
```

### 문제 3: 요구사항 변경

**상황**: Phase 3 구현 중 요구사항 변경 요청

**해결**:
```
1. 변경 영향 분석
   "요구사항 변경이 다음 파일에 영향을 줍니다:
    - agents/proposal-writer.md
    - commands/proposal.md"

2. 선택지 제시
   "A: Phase 1로 돌아가서 요구사항 수정
    B: 현재 구현에 변경사항만 반영
    어떻게 진행할까요?"

3. 체인지로그 업데이트
   → 변경 사항 기록
```

### 문제 4: 검증 실패

**상황**: Phase 4에서 품질 체크리스트 실패

**해결**:
```
1. 실패 항목 표시
   "검증 실패 항목:
    - [ ] 정량적 목표 3개 이상 (현재 2개)"

2. 자동 수정 시도
   → 누락된 정량적 목표 추가

3. 재검증
   → 통과할 때까지 반복
```

---

## 폴더 구조 참조

### 최종 생성되는 구조

```
apps/
├── requirements/                    # 요구사항 (Phase 1)
│   ├── INDEX.md
│   └── {skill-name}/
│       ├── CURRENT.md              # 현재 승인된 요구사항
│       ├── INTERVIEW.md            # 인터뷰 기록
│       └── v1.0.0.md               # 버전 스냅샷
│
├── changelog/                       # 변경 이력 (Phase 3, 5)
│   ├── INDEX.md
│   └── {skill-name}/
│       ├── CHANGELOG.md            # 상세 변경 이력
│       └── RELEASES.md             # 릴리스 노트
│
└── {skill-name}/                    # 스킬 구현 (Phase 2, 3)
    ├── SKILL.md                    # 스킬 정의
    ├── DEPENDENCIES.md             # 의존성
    ├── agents/                     # 에이전트
    ├── commands/                   # 커맨드
    ├── hooks/                      # 훅
    └── docs/                       # 문서
```

---

## 상세 가이드 참조

| 주제 | 문서 | 언제 읽나요? |
|------|------|-------------|
| 전체 워크플로우 | [workflow.md](./workflow.md) | 항상 먼저 |
| 요구사항 관리 | [requirements.md](./requirements.md) | Phase 1 |
| 변경 이력 | [changelog.md](./changelog.md) | Phase 3, 5 |
| 에이전트 작성 | [agents.md](./agents.md) | Phase 3 |
| 커맨드 작성 | [commands.md](./commands.md) | Phase 3 |
| 훅 작성 | [hooks.md](./hooks.md) | Phase 3 |
| 소스 코드 | [src.md](./src.md) | Phase 3 (선택) |
| MCP 서버 | [mcp.md](./mcp.md) | Phase 3 (선택) |

---

## 예시 참조

완전한 예시는 `examples/` 폴더를 참조하세요:

| 폴더 | 내용 |
|------|------|
| `examples/proposal/` | proposal 스킬 전체 구현 |
| `examples/requirements/proposal/` | 요구사항 예시 (CURRENT.md, INTERVIEW.md) |
| `examples/changelog/proposal/` | 체인지로그 예시 (CHANGELOG.md, RELEASES.md) |

---

*이 문서를 시작점으로 삼아 스킬을 개발하세요. 문제가 있으면 트러블슈팅 섹션을 참조하세요.*
