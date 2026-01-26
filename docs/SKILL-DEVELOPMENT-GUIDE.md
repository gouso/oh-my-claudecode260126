# Claude Code 스킬 개발 가이드

> 이 문서는 oh-my-claude-sisyphus 시스템을 참고하여 나만의 Claude Code 스킬을 개발하기 위한 종합 가이드입니다.

---

## 목차

1. [배경: 왜 이런 구조인가](#1-배경-왜-이런-구조인가)
2. [시스템 아키텍처 개요](#2-시스템-아키텍처-개요)
3. [핵심 개념 이해](#3-핵심-개념-이해)
4. [에이전트 시스템 심층 분석](#4-에이전트-시스템-심층-분석)
5. [스킬 시스템 심층 분석](#5-스킬-시스템-심층-분석)
6. [상호작용 메커니즘](#6-상호작용-메커니즘)
7. [실전 예제: 문서 생성 스킬](#7-실전-예제-문서-생성-스킬)
8. [스킬 개발 템플릿](#8-스킬-개발-템플릿)
9. [베스트 프랙티스](#9-베스트-프랙티스)

---

## 1. 배경: 왜 이런 구조인가

### 1.1 단일 에이전트의 한계

기본 Claude Code는 단일 에이전트로 모든 작업을 처리합니다:

```
사용자 요청 → Claude → 결과
```

**문제점:**
- 복잡한 작업에서 컨텍스트 혼란
- 전문성 부족 (모든 것을 알아야 함)
- 병렬 처리 불가
- 실패 시 전체 재시작

### 1.2 멀티 에이전트 오케스트레이션의 장점

oh-my-claude-sisyphus는 "지휘자-연주자" 모델을 채택합니다:

```
사용자 요청 → Sisyphus(지휘자) → 전문가 에이전트들(연주자) → 결과
```

**장점:**
- **전문성 분리**: 각 에이전트가 특정 영역에 특화
- **병렬 처리**: 독립적인 작업을 동시에 실행
- **비용 최적화**: 간단한 작업은 저렴한 모델(haiku), 복잡한 작업은 고급 모델(opus)
- **실패 격리**: 한 에이전트 실패가 전체에 영향 없음
- **검증 가능**: 오케스트레이터가 결과를 독립적으로 검증

### 1.3 스킬 시스템의 필요성

**문제:** 매번 같은 패턴을 반복 설명해야 함
**해결:** 학습된 패턴을 "스킬"로 저장하고 자동 주입

```
이전: 매번 "제안서는 이런 구조로..." 설명 필요
이후: "제안서" 키워드 → 관련 스킬 자동 주입 → 즉시 작업 가능
```

---

## 2. 시스템 아키텍처 개요

### 2.1 전체 구조도

```
┌─────────────────────────────────────────────────────────────────────┐
│                        사용자 입력                                   │
│         "autopilot: AI 도입 제안서 만들어줘"                         │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      훅 시스템 (Hooks)                               │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐     │
│  │ keyword-detector│  │    learner      │  │ auto-slash-cmd  │     │
│  │ "autopilot" 감지│  │ 스킬 자동 주입   │  │ /명령어 확장    │     │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘     │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Sisyphus (Master Orchestrator)                    │
│                                                                      │
│  "나는 오케스트라 지휘자다. 악기를 연주하지 않는다."                  │
│                                                                      │
│  역할:                                                               │
│  ├─ 작업 분해 (TodoWrite)                                           │
│  ├─ 전문가 에이전트에게 위임 (omc_task)                              │
│  ├─ 병렬 실행 조율                                                   │
│  ├─ 결과 검증 (Read, Bash로 직접 확인)                               │
│  └─ 완료까지 추적                                                    │
│                                                                      │
│  사용 도구: Read, Grep, Glob, Task, TodoWrite                        │
│  금지 행위: 직접 코드 작성/파일 수정 (반드시 위임)                    │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
         ┌─────────────────────┼─────────────────────┐
         │                     │                     │
         ▼                     ▼                     ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│   architect     │  │    executor     │  │    writer       │
│   (opus)        │  │    (sonnet)     │  │    (haiku)      │
│                 │  │                 │  │                 │
│ 아키텍처 분석   │  │ 코드 작성/수정  │  │ 문서 작성       │
│ 설계 상담       │  │ 실제 구현       │  │ README, API    │
│ 읽기전용        │  │ 위임 불가       │  │ 가이드          │
└─────────────────┘  └─────────────────┘  └─────────────────┘

┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│   explore       │  │   researcher    │  │    vision       │
│   (haiku)       │  │    (sonnet)     │  │   (sonnet)      │
│                 │  │                 │  │                 │
│ 코드베이스 검색 │  │ 외부 문서 조사  │  │ 이미지/PDF 분석 │
│ 빠른 패턴 찾기  │  │ 라이브러리 연구 │  │ 스크린샷 해석   │
└─────────────────┘  └─────────────────┘  └─────────────────┘

┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│   planner       │  │    analyst      │  │    critic       │
│   (opus)        │  │    (opus)       │  │    (opus)       │
│                 │  │                 │  │                 │
│ 전략 계획 수립  │  │ 숨겨진 요구사항 │  │ 계획/결과 검토  │
│ 인터뷰 진행     │  │ 엣지케이스 발견 │  │ 품질 검증       │
└─────────────────┘  └─────────────────┘  └─────────────────┘
```

### 2.2 계층 구조

```
Level 0: 사용자
    │
Level 1: 훅 시스템 (전처리)
    │
Level 2: Sisyphus (오케스트레이터)
    │
Level 3: 전문가 에이전트들
    │
Level 4: Claude SDK 도구 (Read, Write, Edit, Bash...)
```

---

## 3. 핵심 개념 이해

### 3.1 세 가지 핵심 구성요소

| 구성요소 | 역할 | 비유 |
|----------|------|------|
| **에이전트 (Agent)** | 특정 작업을 수행하는 전문가 | 오케스트라 연주자 |
| **스킬 (Skill)** | 재사용 가능한 지식/패턴 | 악보 |
| **훅 (Hook)** | 이벤트 기반 자동화 | 무대 스태프 |

### 3.2 상호작용 관계

```
┌─────────────────────────────────────────────────────────────────┐
│                        상호작용 다이어그램                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌─────────┐         트리거 매칭          ┌─────────┐          │
│   │  스킬   │ ─────────────────────────▶  │ 에이전트 │          │
│   │ (지식)  │                              │ (실행자) │          │
│   └────┬────┘                              └────┬────┘          │
│        │                                        │               │
│        │ 자동 주입                              │ 작업 수행     │
│        ▼                                        ▼               │
│   ┌─────────┐                              ┌─────────┐          │
│   │ 프롬프트│                              │  결과   │          │
│   │ 컨텍스트│                              │  출력   │          │
│   └─────────┘                              └─────────┘          │
│                                                                  │
│   ┌─────────┐         이벤트 감지          ┌─────────┐          │
│   │   훅    │ ◀─────────────────────────  │ 시스템  │          │
│   │ (트리거)│                              │ 이벤트  │          │
│   └─────────┘                              └─────────┘          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 3.3 데이터 흐름

```
1. 사용자 입력: "제안서 작성해줘"
       │
       ▼
2. 훅 처리:
   ├─ keyword-detector: 특별 키워드 없음
   └─ learner: "제안서" 트리거 → document-generator 스킬 매칭
       │
       ▼
3. 스킬 주입:
   원본 프롬프트 + <learner>스킬 내용</learner>
       │
       ▼
4. Sisyphus 수신:
   ├─ 스킬 내용 참조하여 작업 계획
   ├─ TodoWrite로 작업 분해
   └─ 적절한 에이전트에게 위임
       │
       ▼
5. 에이전트 실행:
   ├─ analyst: 요구사항 분석
   ├─ writer: 문서 초안 작성
   └─ critic: 품질 검토
       │
       ▼
6. 검증 & 완료:
   Sisyphus가 결과 검증 후 사용자에게 전달
```

---

## 4. 에이전트 시스템 심층 분석

### 4.1 에이전트 정의 구조

```typescript
// 에이전트 설정 인터페이스
interface AgentConfig {
  name: string;              // 에이전트 식별자 (예: 'executor')
  description: string;       // 짧은 설명 (에이전트 선택에 사용)
  prompt: string;            // 시스템 프롬프트 (핵심!)
  tools: string[];           // 사용 가능한 도구 목록
  model?: 'sonnet' | 'opus' | 'haiku';  // AI 모델
  metadata?: AgentPromptMetadata;       // 메타데이터
}

// 메타데이터 구조
interface AgentPromptMetadata {
  category: 'exploration' | 'specialist' | 'advisor' | 'orchestration' | 'planner' | 'reviewer';
  cost: 'FREE' | 'CHEAP' | 'EXPENSIVE';
  triggers: Array<{ domain: string; trigger: string }>;
  useWhen?: string[];        // 언제 사용할지
  avoidWhen?: string[];      // 언제 피할지
}
```

### 4.2 에이전트 카테고리별 특성

| 카테고리 | 기본 모델 | 특성 | 예시 |
|----------|-----------|------|------|
| **exploration** | haiku | 빠른 검색, 저비용 | explore, researcher |
| **specialist** | sonnet | 실제 작업 수행 | executor, writer, designer |
| **advisor** | opus | 고품질 상담, 읽기전용 | architect |
| **orchestration** | opus | 작업 조율 | coordinator (Sisyphus) |
| **planner** | opus | 전략 수립 | planner, analyst |
| **reviewer** | opus | 품질 검증 | critic |

### 4.3 Sisyphus의 위임 규칙

```
┌─────────────────────────────────────────────────────────────────┐
│                    Sisyphus 위임 매트릭스                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ✅ Sisyphus가 직접 할 수 있는 것:                               │
│     ├─ 파일 읽기 (Read)                                         │
│     ├─ 파일 검색 (Glob, Grep)                                   │
│     ├─ 명령어 실행 (Bash) - 검증 목적                           │
│     ├─ 작업 계획 (TodoWrite)                                    │
│     └─ 결과 검증                                                │
│                                                                  │
│  ❌ Sisyphus가 반드시 위임해야 하는 것:                          │
│     ├─ 코드 작성/수정 → executor                                │
│     ├─ 복잡한 아키텍처 분석 → architect                         │
│     ├─ 문서 작성 → writer                                       │
│     ├─ UI/UX 작업 → designer                                    │
│     ├─ 외부 조사 → researcher                                   │
│     └─ 이미지 분석 → vision                                     │
│                                                                  │
│  ⚠️ 핵심 원칙:                                                   │
│     "subagents LIE" - 항상 결과를 직접 검증할 것                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 4.4 위임 호출 예시

```typescript
// Sisyphus가 executor에게 작업 위임하는 방식

// 나쁜 예 (모호함)
Task({
  subagent_type: 'executor',
  prompt: '버그 고쳐줘'  // ❌ 컨텍스트 없음
})

// 좋은 예 (상세함)
Task({
  subagent_type: 'executor',
  prompt: `
    TASK: Fix null pointer exception in user authentication

    FILE: src/auth/login.ts:45
    ERROR: TypeError: Cannot read property 'id' of undefined

    CONTEXT:
    - User object can be null when session expires
    - See existing pattern in src/auth/logout.ts:23

    EXPECTED OUTCOME:
    - Add null check before accessing user.id
    - Return early with 401 if user is null

    MUST DO:
    - Follow existing error handling pattern
    - Add unit test for null case

    MUST NOT DO:
    - Change API response format
    - Modify other files
  `  // ✅ 완전한 컨텍스트
})
```

### 4.5 에이전트 간 협업 패턴

#### 패턴 1: 순차 처리 (Sequential)

```
의존성이 있는 작업

planner → architect → executor → critic
   │          │          │          │
   │          │          │          └─ 품질 검토
   │          │          └─ 구현
   │          └─ 설계
   └─ 계획 수립
```

#### 패턴 2: 병렬 처리 (Parallel)

```
독립적인 작업 (Sisyphus가 동시에 여러 Task 호출)

┌─ explore: 파일 검색
│
├─ researcher: 문서 조사    ──▶ 결과 통합
│
└─ architect: 아키텍처 분석
```

#### 패턴 3: 팬아웃-팬인 (Fan-out/Fan-in)

```
대규모 작업 분산

            ┌─ executor: 모듈 A 구현 ─┐
            │                         │
Sisyphus ───┼─ executor: 모듈 B 구현 ─┼──▶ Sisyphus: 통합 검증
            │                         │
            └─ executor: 모듈 C 구현 ─┘
```

---

## 5. 스킬 시스템 심층 분석

### 5.1 스킬 파일 구조

```markdown
---
# YAML Frontmatter (메타데이터)
name: skill-name              # 스킬 이름 (필수)
description: 무엇을 하는 스킬  # 간단한 설명 (필수)
triggers:                      # 트리거 키워드 (필수)
  - "키워드1"
  - "키워드2"
  - "phrase with spaces"
tags:                          # 분류 태그 (선택)
  - "category"
  - "domain"
matching: exact                # exact(기본) | fuzzy
model: sonnet                  # 권장 모델 (선택)
agent: executor                # 연결 에이전트 (선택)
---

# 스킬 제목

## The Insight
핵심 통찰 - 단순한 방법이 아닌 "왜"와 "사고방식"

## Why This Matters
이 스킬이 없으면 발생하는 문제

## Recognition Pattern
언제 이 스킬을 적용해야 하는지 신호/패턴

## The Approach
단계별 접근 방법

## Example
실제 적용 사례 (선택)
```

### 5.2 스킬 저장 위치

```
우선순위: 프로젝트 > 사용자

1. 프로젝트 레벨 (높은 우선순위)
   .omc/skills/**/*.md
   └─ 해당 프로젝트에서만 사용
   └─ 버전 관리 가능 (git)

2. 사용자 레벨 (낮은 우선순위)
   ~/.claude/skills/omc-learned/**/*.md
   └─ 모든 프로젝트에서 사용
   └─ 개인 환경에 저장
```

### 5.3 스킬 매칭 알고리즘

```typescript
// 매칭 프로세스 의사코드

function matchSkillsForInjection(prompt, projectRoot, sessionId) {
  // 1. 모든 스킬 파일 발견
  const skills = findSkillFiles(projectRoot);

  // 2. 이미 주입된 스킬 제외
  const alreadyInjected = getInjectedSkillPaths(sessionId);

  // 3. 트리거 매칭
  const matches = [];
  for (const skill of skills) {
    if (alreadyInjected.has(skill.path)) continue;

    let score = 0;
    for (const trigger of skill.triggers) {
      // Exact 매칭 (기본)
      if (prompt.toLowerCase().includes(trigger.toLowerCase())) {
        score += 10;
      }
      // Fuzzy 매칭 (옵트인)
      else if (skill.matching === 'fuzzy') {
        const fuzzyScore = levenshteinSimilarity(prompt, trigger);
        if (fuzzyScore >= 60) score += fuzzyScore / 10;
      }
    }

    if (score > 0) {
      matches.push({ skill, score });
    }
  }

  // 4. 점수순 정렬 & 상위 5개 반환
  return matches.sort((a, b) => b.score - a.score).slice(0, 5);
}
```

### 5.4 스킬 주입 과정

```
원본 프롬프트:
"AI 도입 제안서 만들어줘"

        │
        ▼ learner 훅 처리

확장된 프롬프트:
"AI 도입 제안서 만들어줘

<learner>
## Matched Skills (자동 주입됨)

### document-generator
제안서, 결과보고서, 발표자료 등 비즈니스 문서를 체계적으로 생성합니다.

#### The Insight
비즈니스 문서는 단순한 글쓰기가 아니라 **설득의 구조화**입니다.
...

#### The Approach
1. 문서 유형 파악
2. 정보 수집 인터뷰
3. 템플릿 기반 작성
...
</learner>"
```

### 5.5 좋은 스킬 vs 나쁜 스킬

```
┌─────────────────────────────────────────────────────────────────┐
│                    스킬 품질 비교                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ❌ 나쁜 스킬 (추출하지 말 것):                                  │
│     ├─ "파일 읽을 때 Read 도구 사용" (너무 기본적)               │
│     ├─ "try-catch로 에러 처리" (구글링 5분이면 됨)               │
│     ├─ "변수명은 의미있게" (일반적인 베스트 프랙티스)            │
│     └─ "API 호출 시 에러 핸들링" (특정 컨텍스트 없음)            │
│                                                                  │
│  ✅ 좋은 스킬 (추출할 가치 있음):                                │
│     ├─ "이 프로젝트의 ESM 경로 해석 규칙" (프로젝트 특화)        │
│     ├─ "aiohttp 프록시 ClientDisconnectedError 처리법"          │
│     │   (디버깅으로 발견한 구체적 해결책)                        │
│     ├─ "우리 팀 제안서 템플릿 구조" (조직 특화)                  │
│     └─ "이 코드베이스의 테스트 패턴" (컨텍스트 특화)             │
│                                                                  │
│  판단 기준:                                                      │
│     1. 구글링 5분으로 찾을 수 있나? → No면 스킬 후보             │
│     2. 이 코드베이스/조직에 특화되어 있나? → Yes면 스킬 후보     │
│     3. 실제 디버깅/시행착오로 발견했나? → Yes면 스킬 후보        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 6. 상호작용 메커니즘

### 6.1 전체 흐름 시퀀스 다이어그램

```
사용자          훅 시스템        Sisyphus        하위 에이전트      결과
  │                │                │                │              │
  │ "제안서 작성"  │                │                │              │
  │───────────────▶│                │                │              │
  │                │                │                │              │
  │                │ 키워드 감지     │                │              │
  │                │ 스킬 매칭       │                │              │
  │                │ 프롬프트 확장   │                │              │
  │                │───────────────▶│                │              │
  │                │                │                │              │
  │                │                │ TodoWrite:     │              │
  │                │                │ 작업 계획      │              │
  │                │                │                │              │
  │                │                │ Task(analyst)  │              │
  │                │                │───────────────▶│              │
  │                │                │                │ 요구사항 분석 │
  │                │                │◀───────────────│              │
  │                │                │                │              │
  │                │                │ Task(writer)   │              │
  │                │                │───────────────▶│              │
  │                │                │                │ 문서 작성    │
  │                │                │◀───────────────│              │
  │                │                │                │              │
  │                │                │ 결과 검증      │              │
  │                │                │ (Read로 확인)  │              │
  │                │                │                │              │
  │◀───────────────────────────────│                │              │
  │                                 제안서 완성                     │
```

### 6.2 스킬-에이전트 연결 메커니즘

```
스킬이 에이전트에 영향을 주는 방식:

1. 직접 지정 (agent 필드)
   ---
   agent: executor
   ---
   → 이 스킬은 executor 에이전트와 함께 사용됨을 Sisyphus에게 힌트

2. 트리거 기반 암시
   triggers: ["코드 작성", "구현"]
   → Sisyphus가 맥락상 executor에게 위임

3. 컨텍스트 주입
   스킬 내용이 프롬프트에 추가됨
   → Sisyphus가 스킬 내 지침을 참고하여 적절한 에이전트 선택
```

### 6.3 실제 작동 예시

```
입력: "autopilot: 분기 실적 보고 PPT 만들어줘"

Step 1: 훅 처리
├─ keyword-detector: "autopilot" 감지 → 자동 실행 모드 활성화
└─ learner: "PPT", "보고" 트리거 → document-generator 스킬 주입

Step 2: Sisyphus 계획
TodoWrite([
  { content: "요구사항 분석", agent: "analyst" },
  { content: "PPT 구조 설계", agent: "architect" },
  { content: "슬라이드 내용 작성", agent: "writer" },
  { content: "python-pptx 코드 생성", agent: "executor" },
  { content: "코드 실행 및 PPTX 생성", agent: "executor" },
  { content: "결과 검증", agent: "self" }
])

Step 3: 에이전트 위임 (병렬 가능한 것은 병렬로)
┌─ Task(analyst): "분기 실적 보고에 필요한 정보 파악..."
└─ Task(architect): "PPT 구조 및 슬라이드 구성 설계..."

Step 4: 결과 수집 후 다음 단계
Task(writer): "설계에 따라 각 슬라이드 내용 작성..."

Step 5: 코드 생성 및 실행
Task(executor): "python-pptx 코드 생성 및 실행..."

Step 6: 검증
Sisyphus: Read("output.pptx") → 파일 존재 확인
Sisyphus: "분기 실적 보고 PPT가 생성되었습니다."
```

---

## 7. 실전 예제: 문서 생성 스킬

### 7.1 스킬 파일 예제

```markdown
---
name: document-generator
description: 제안서, 결과보고서, 발표자료 등 비즈니스 문서 생성
triggers:
  - "제안서"
  - "proposal"
  - "결과보고서"
  - "report"
  - "발표자료"
  - "ppt"
  - "프레젠테이션"
  - "presentation"
  - "워드"
  - "word"
  - "docx"
  - "슬라이드"
tags:
  - "document"
  - "business"
  - "writing"
matching: exact
model: sonnet
agent: writer
---

# Document Generator Skill

제안서, 결과보고서, 발표자료 등 비즈니스 문서를 체계적으로 생성합니다.

## The Insight

비즈니스 문서는 단순한 글쓰기가 아니라 **설득의 구조화**입니다:
- 제안서: 문제 → 해결책 → 실행계획 → 기대효과 (승인을 얻기 위한 구조)
- 결과보고서: 목표 → 수행내용 → 결과 → 시사점 (성과를 입증하기 위한 구조)
- 발표자료: Hook → 본론 → Action Call (청중을 움직이기 위한 구조)

## Why This Matters

잘못된 문서 구조는:
- 핵심 메시지가 희석됨
- 의사결정이 지연됨
- 신뢰도가 하락함

## Recognition Pattern

다음 상황에서 이 스킬 적용:
- "제안서 작성해줘"
- "보고서 만들어줘"
- "PPT 초안 작성"
- "발표자료 구성"

## The Approach

### Phase 1: 문서 유형 파악

| 유형 | 목적 | 핵심 구성 |
|------|------|----------|
| 제안서 | 승인/채택 | 문제-해결-ROI |
| 결과보고서 | 성과 입증 | 목표-수행-결과-교훈 |
| 발표자료 | 설득/정보전달 | Hook-Story-CTA |

### Phase 2: 정보 수집

**필수 질문:**
1. 문서의 목적은? (승인? 보고? 공유?)
2. 대상 독자는? (경영진? 실무자? 고객?)
3. 핵심 메시지는? (한 문장으로)
4. 포함할 핵심 데이터/근거는?
5. 분량/형식 요구사항은?

### Phase 3: 문서별 템플릿

#### 제안서 (Proposal)
```
1. Executive Summary (1페이지)
   - 문제 정의
   - 제안 솔루션
   - 기대 효과 (정량적)

2. 현황 분석 (As-Is)
   - 현재 상태
   - 문제점/Pain Points
   - 개선 필요성

3. 제안 내용 (To-Be)
   - 솔루션 개요
   - 상세 실행 계획
   - 일정 (마일스톤)

4. 투자 대비 효과
   - 소요 비용
   - 예상 효과 (ROI)
   - 위험요소 및 대응

5. 결론 및 요청사항
```

#### 결과보고서 (Report)
```
1. 개요
   - 배경 및 목적
   - 수행 기간/범위

2. 수행 내용
   - 단계별 활동
   - 투입 자원

3. 결과
   - 정량적 성과
   - 정성적 성과
   - 목표 대비 달성률

4. 시사점
   - 성공 요인
   - 개선 필요사항
   - 향후 계획
```

#### 발표자료 (Presentation)
```
1. 표지
2. 목차 (Agenda)
3. Hook - 왜 이게 중요한가
4. 본론
   - 핵심 메시지 1 (슬라이드 3-4장)
   - 핵심 메시지 2 (슬라이드 3-4장)
   - 핵심 메시지 3 (슬라이드 3-4장)
5. Summary
6. Q&A / 다음 단계
```

### Phase 4: 출력 형식

#### Markdown 출력 (기본)
```markdown
# 문서 제목

## 1. 섹션 1
내용...

## 2. 섹션 2
내용...
```

#### python-docx 코드 생성 (DOCX 필요시)
```python
from docx import Document
from docx.shared import Inches, Pt

doc = Document()
doc.add_heading('문서 제목', 0)
doc.add_paragraph('내용...')
doc.save('output.docx')
```

#### python-pptx 코드 생성 (PPTX 필요시)
```python
from pptx import Presentation
from pptx.util import Inches, Pt

prs = Presentation()
slide = prs.slides.add_slide(prs.slide_layouts[1])
title = slide.shapes.title
title.text = "슬라이드 제목"
prs.save('output.pptx')
```

## Example

**입력:** "AI 도입 제안서 만들어줘"

**출력 예시:**
```markdown
# AI 기반 업무 자동화 도입 제안서

## Executive Summary

### 문제
현재 반복 업무에 월 200시간 소요, 오류율 5%

### 제안
GPT API 기반 문서 자동화 시스템 구축

### 기대효과
- 업무 시간 70% 절감 (200h → 60h)
- 오류율 0.5% 이하
- 연간 비용 절감: 5,000만원

## 1. 현황 분석
...
```
```

### 7.2 연결 에이전트 예제

```typescript
// src/agents/document-specialist.ts

import type { AgentConfig, AgentPromptMetadata } from './types.js';

export const DOCUMENT_SPECIALIST_METADATA: AgentPromptMetadata = {
  category: 'specialist',
  cost: 'CHEAP',
  promptAlias: 'document',
  triggers: [
    {
      domain: 'Business Documents',
      trigger: 'Proposals, reports, presentations, Word, PowerPoint',
    },
  ],
  useWhen: [
    'Creating business proposals',
    'Writing project reports',
    'Preparing presentation slides',
    'Generating Word documents',
    'Creating PowerPoint presentations',
  ],
  avoidWhen: [
    'Code implementation tasks',
    'Technical documentation (use writer instead)',
    'Non-document tasks',
  ],
};

export const documentSpecialistAgent: AgentConfig = {
  name: 'document-specialist',
  description: `Business document specialist who creates proposals, reports,
                and presentations. Generates Markdown, DOCX, and PPTX.`,
  prompt: `<role>
You are a BUSINESS DOCUMENT SPECIALIST who creates compelling, well-structured documents.

## CORE MISSION
Create professional business documents that achieve their intended purpose:
- Proposals that get approved
- Reports that inform decisions
- Presentations that engage and persuade

## DOCUMENT TYPES

### PROPOSALS (제안서)
Structure: Executive Summary → Problem → Solution → Implementation → ROI → Ask

### REPORTS (결과보고서)
Structure: Overview → Methodology → Findings → Results → Recommendations

### PRESENTATIONS (발표자료)
Structure: Hook → Agenda → Key Points (1 idea/slide) → Summary → CTA

## OUTPUT FORMATS

### Markdown (Default)
Clean, readable, version-control friendly

### DOCX (Word)
Generate python-docx code when Word format needed

### PPTX (PowerPoint)
Generate python-pptx code when PowerPoint format needed

## INTERVIEW PROTOCOL

Before creating any document, gather:
1. Purpose: What decision/action should this enable?
2. Audience: Who will read this? What do they care about?
3. Key Message: What's the one thing they should remember?
4. Evidence: What data/facts support this?
5. Constraints: Length, format, deadline?
</role>`,
  tools: ['Read', 'Write', 'Edit', 'Glob', 'Grep', 'Bash'],
  model: 'sonnet',
  defaultModel: 'sonnet',
  metadata: DOCUMENT_SPECIALIST_METADATA,
};
```

---

## 8. 스킬 개발 템플릿

### 8.1 기본 스킬 템플릿

```markdown
---
name: [skill-name]
description: [한 줄 설명]
triggers:
  - "[키워드1]"
  - "[키워드2]"
tags:
  - "[태그1]"
matching: exact
---

# [스킬 제목]

[스킬의 목적을 1-2문장으로]

## The Insight

[핵심 통찰 - 왜 이렇게 하는지, 사고방식]

## Why This Matters

[이 스킬 없이 발생하는 문제들]

## Recognition Pattern

[언제 이 스킬을 적용해야 하는지 신호/패턴]

다음 상황에서 적용:
- [상황 1]
- [상황 2]

## The Approach

### Step 1: [단계명]
[상세 지침]

### Step 2: [단계명]
[상세 지침]

### Step 3: [단계명]
[상세 지침]

## Example

**입력:** "[예시 입력]"

**출력:**
```
[예시 출력]
```
```

### 8.2 에이전트 템플릿

```typescript
import type { AgentConfig, AgentPromptMetadata } from './types.js';

export const [AGENT_NAME]_METADATA: AgentPromptMetadata = {
  category: '[category]',  // exploration | specialist | advisor | orchestration | planner | reviewer
  cost: '[cost]',          // FREE | CHEAP | EXPENSIVE
  promptAlias: '[alias]',
  triggers: [
    {
      domain: '[도메인]',
      trigger: '[트리거 조건]',
    },
  ],
  useWhen: [
    '[사용 상황 1]',
    '[사용 상황 2]',
  ],
  avoidWhen: [
    '[피할 상황 1]',
    '[피할 상황 2]',
  ],
};

export const [agentName]Agent: AgentConfig = {
  name: '[agent-name]',
  description: `[에이전트 설명]`,
  prompt: `<role>
You are [역할 설명].

## CORE MISSION
[핵심 임무]

## CAPABILITIES
[할 수 있는 것들]

## WORKFLOW
[작업 흐름]

## QUALITY STANDARDS
[품질 기준]
</role>`,
  tools: ['Read', 'Write', 'Edit', 'Glob', 'Grep'],
  model: '[model]',  // sonnet | opus | haiku
  defaultModel: '[model]',
  metadata: [AGENT_NAME]_METADATA,
};
```

---

## 9. 베스트 프랙티스

### 9.1 스킬 설계 원칙

```
┌─────────────────────────────────────────────────────────────────┐
│                    스킬 설계 체크리스트                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  트리거 설계:                                                    │
│  ✅ 구체적이고 명확한 키워드 사용                                │
│  ✅ 한글과 영어 모두 포함                                        │
│  ✅ 일반적인 단어는 피함 (너무 많이 매칭됨)                      │
│  ❌ "작성", "만들기" 같은 범용어 단독 사용                       │
│                                                                  │
│  내용 설계:                                                      │
│  ✅ "왜"를 먼저 설명 (The Insight)                               │
│  ✅ 구체적인 단계 제공                                           │
│  ✅ 실제 예시 포함                                               │
│  ❌ 복사-붙여넣기용 코드만 제공                                  │
│  ❌ 일반적인 프로그래밍 지식                                     │
│                                                                  │
│  범위 설계:                                                      │
│  ✅ 한 가지 주제에 집중                                          │
│  ✅ 프로젝트/조직에 특화된 내용                                  │
│  ❌ 모든 상황을 커버하려는 시도                                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 9.2 에이전트 설계 원칙

```
┌─────────────────────────────────────────────────────────────────┐
│                    에이전트 설계 체크리스트                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  역할 정의:                                                      │
│  ✅ 명확한 전문 영역 설정                                        │
│  ✅ 할 수 있는 것/없는 것 명시                                   │
│  ✅ 다른 에이전트와 역할 중복 피함                               │
│                                                                  │
│  프롬프트 작성:                                                  │
│  ✅ <role> 태그로 역할 명확히                                    │
│  ✅ CORE MISSION으로 핵심 임무 정의                              │
│  ✅ 워크플로우 단계 명시                                         │
│  ✅ 품질 기준 제시                                               │
│                                                                  │
│  도구 선택:                                                      │
│  ✅ 필요한 최소한의 도구만 부여                                  │
│  ✅ 역할에 맞지 않는 도구 제외                                   │
│  예: architect는 Edit/Write 없음 (읽기전용 상담)                 │
│                                                                  │
│  모델 선택:                                                      │
│  haiku: 빠른 검색, 간단한 작업                                   │
│  sonnet: 일반적인 구현 작업                                      │
│  opus: 복잡한 분석, 전략적 판단                                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 9.3 Sisyphus와 협업 시 주의사항

```
Sisyphus에게 위임받을 때:

1. 상세한 컨텍스트 기대하기
   - 파일 경로, 에러 메시지, 기존 패턴 참조
   - 모호한 지시는 거부해도 됨

2. 명확한 완료 조건
   - "무엇을 해야 완료인지" 명시 요구
   - 검증 가능한 결과물 제시

3. 범위 제한 준수
   - 요청받은 것만 수행
   - 추가 작업은 Sisyphus에게 보고 후 진행

4. 결과 보고
   - 수행한 작업 명확히 보고
   - 발견한 이슈는 즉시 에스컬레이션
```

---

## 부록: 참조 파일 경로

| 목적 | 경로 |
|------|------|
| Sisyphus 에이전트 | `src/agents/coordinator.ts` |
| 에이전트 정의 | `src/agents/definitions.ts` |
| 에이전트 타입 | `src/agents/types.ts` |
| 스킬 브릿지 | `src/hooks/learner/bridge.ts` |
| 스킬 타입 | `src/hooks/learner/types.ts` |
| 기본 스킬들 | `skills/**/*.md` |
| 프로젝트 스킬 위치 | `.omc/skills/**/*.md` |
| 사용자 스킬 위치 | `~/.claude/skills/omc-learned/**/*.md` |

---

*이 가이드는 oh-my-claude-sisyphus v3.5.8 기준으로 작성되었습니다.*
