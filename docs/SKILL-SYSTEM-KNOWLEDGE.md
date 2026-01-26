# SKILL SYSTEM KNOWLEDGE BASE

> **목적**: 다른 레포지토리의 Claude Code가 이 문서를 읽고 나만의 스킬을 개발할 수 있도록 하는 지식베이스
> **프로젝트**: oh-my-claudecode (oh-my-zsh for Claude Code)
> **버전**: 3.5.8

---

## OVERVIEW

### 시스템 목적

oh-my-claudecode는 Claude Code (Anthropic의 공식 CLI)를 위한 **멀티-에이전트 오케스트레이션 시스템**입니다.

**핵심 기능:**
- 🚀 지능형 모델 라우팅 (Haiku/Sonnet/Opus 자동 선택)
- 🤖 12개 전문가 에이전트 + 20개 계층화 변형
- 🔄 지속적 작업 루프 (Ralph Loop)
- 📚 35개 학습 가능한 스킬
- 🪝 이벤트 기반 훅 시스템
- ✨ 마법 키워드 감지 (ultrawork, ultrathink, ralph)

### 핵심 개념

| 개념 | 역할 | 비유 |
|------|------|------|
| **에이전트 (Agent)** | 특정 작업을 수행하는 전문가 | 오케스트라 연주자 |
| **스킬 (Skill)** | 재사용 가능한 지식/패턴 | 악보 |
| **훅 (Hook)** | 이벤트 기반 자동화 | 무대 스태프 |
| **커맨드 (Command)** | 슬래시 명령어 | 지휘자의 손짓 |

### 계층 구조

```
Level 0: 사용자
    │
Level 1: 훅 시스템 (전처리 - 키워드 감지, 스킬 주입)
    │
Level 2: Sisyphus/Coordinator (마스터 오케스트레이터)
    │
Level 3: 전문가 에이전트들 (architect, executor, explore...)
    │
Level 4: Claude SDK 도구 (Read, Write, Edit, Bash...)
```

---

## STRUCTURE (WHERE TO LOOK)

### 디렉토리 구조

```
oh-my-claudecode/
├── agents/                  # 35개 에이전트 프롬프트 파일 (.md)
│   ├── templates/           # 기본 템플릿 (base-agent.md, tier-instructions.md)
│   ├── architect.md         # 아키텍처 컨설턴트 (Opus, READ-ONLY)
│   ├── executor.md          # 코드 실행자 (Sonnet, Task BLOCKED)
│   ├── explore.md           # 코드베이스 검색 (Haiku)
│   ├── researcher.md        # 외부 문서 연구 (Sonnet)
│   ├── designer.md          # UI/UX 전문가 (Sonnet)
│   ├── writer.md            # 기술 문서 작성 (Haiku)
│   ├── vision.md            # 이미지/PDF 분석 (Sonnet)
│   ├── planner.md           # 전략 계획 (Opus)
│   ├── analyst.md           # 요구사항 분석 (Opus)
│   ├── critic.md            # 계획 검토 (Opus)
│   ├── scientist.md         # 데이터 분석 (Sonnet)
│   ├── qa-tester.md         # CLI/서비스 테스트 (Sonnet)
│   └── code-reviewer.md     # 코드 리뷰 (Opus)
│
├── commands/                # 31개 커맨드 정의 (.md)
│   ├── ultrawork.md         # 최대 병렬화 모드
│   ├── autopilot.md         # 자동 실행 모드
│   ├── plan.md              # 계획 수립
│   ├── research.md          # 연구 모드
│   ├── code-review.md       # 코드 리뷰
│   ├── doctor.md            # 설치 진단
│   └── ...
│
├── skills/                  # 35개 스킬 (*/SKILL.md)
│   ├── plan/SKILL.md        # 전략 계획 스킬
│   ├── research/SKILL.md    # 연구 오케스트레이션
│   ├── ultrawork/SKILL.md   # 병렬 실행 스킬
│   ├── ralph/SKILL.md       # 자기 참조 루프
│   ├── autopilot/SKILL.md   # 자동 실행 파이프라인
│   ├── doctor/SKILL.md      # 진단 도구
│   ├── learner/SKILL.md     # 스킬 학습
│   └── ...
│
├── templates/
│   ├── hooks/               # 7개 훅 스크립트 템플릿
│   │   ├── keyword-detector.sh/mjs   # 키워드 감지
│   │   ├── session-start.sh/mjs      # 세션 시작
│   │   ├── persistent-mode.sh        # 지속 모드
│   │   ├── pre-tool-use.sh/mjs       # 도구 전 검증
│   │   ├── post-tool-use.sh/mjs      # 도구 후 처리
│   │   └── stop-continuation.sh/mjs  # 중단 방지
│   │
│   └── rules/               # 5개 규칙 템플릿
│       ├── coding-style.md
│       ├── testing.md
│       ├── security.md
│       ├── performance.md
│       └── git-workflow.md
│
├── scripts/                 # 빌드/설치 스크립트
│   ├── build-skill-bridge.mjs
│   └── ...
│
├── src/
│   ├── agents/              # TypeScript 에이전트 정의
│   │   ├── definitions.ts   # 에이전트 레지스트리 & 동적 로딩
│   │   ├── types.ts         # AgentConfig, AgentPromptMetadata
│   │   ├── coordinator.ts   # Sisyphus 오케스트레이터
│   │   └── ...
│   │
│   ├── hooks/               # 훅 구현
│   │   ├── bridge.ts        # 메인 훅 브릿지 (Shell ↔ TypeScript)
│   │   ├── learner/         # 스킬 학습 & 주입
│   │   │   ├── bridge.ts    # 스킬 발견 & 매칭
│   │   │   ├── loader.ts    # 스킬 로딩
│   │   │   ├── matcher.ts   # 트리거 매칭
│   │   │   └── types.ts     # 스킬 타입
│   │   ├── ralph/           # Ralph 루프
│   │   ├── autopilot/       # 자동 실행
│   │   ├── ultrawork/       # Ultrawork 모드
│   │   └── ...
│   │
│   ├── features/            # 기능 모듈
│   │   ├── model-routing/   # 지능형 모델 라우팅
│   │   ├── boulder-state/   # 계획 상태 관리
│   │   ├── magic-keywords.ts
│   │   └── ...
│   │
│   ├── config/              # 설정 로더
│   │   └── loader.ts        # 3단계 계층 설정 로딩
│   │
│   ├── installer/           # 설치 시스템
│   │   ├── index.ts         # SKILL_DEFINITIONS
│   │   └── hooks.ts         # 훅 생성
│   │
│   └── index.ts             # 메인 진입점 (createSisyphusSession)
│
└── docs/                    # 문서
```

### 주요 파일 경로 테이블

| 목적 | 경로 | 설명 |
|------|------|------|
| **메인 진입점** | `src/index.ts` | createSisyphusSession() |
| **에이전트 프롬프트** | `agents/*.md` | 동적 로딩 (YAML + Markdown) |
| **에이전트 정의** | `src/agents/definitions.ts` | 레지스트리 & AgentConfig |
| **에이전트 타입** | `src/agents/types.ts` | AgentConfig 인터페이스 |
| **스킬 정의** | `skills/*/SKILL.md` | YAML frontmatter + 내용 |
| **스킬 브릿지** | `src/hooks/learner/bridge.ts` | 스킬 발견 & 매칭 |
| **커맨드 정의** | `commands/*.md` | 슬래시 커맨드 |
| **훅 브릿지** | `src/hooks/bridge.ts` | Shell ↔ TypeScript |
| **훅 스크립트** | `templates/hooks/*.sh` | Bash 템플릿 |
| **설정 로더** | `src/config/loader.ts` | 3단계 계층 로딩 |
| **설정 파일 (사용자)** | `~/.config/claude-sisyphus/config.jsonc` | 사용자 설정 |
| **설정 파일 (프로젝트)** | `.claude/sisyphus.jsonc` | 프로젝트 설정 |
| **상태 파일** | `.omc/` | 런타임 상태 |

---

## AGENTS

### 12개 기본 에이전트

| 에이전트 | 모델 | 카테고리 | 역할 | 특성 |
|----------|------|----------|------|------|
| **coordinator** | Opus | orchestration | 마스터 오케스트레이터 | 위임만, 구현 금지 |
| **architect** | Opus | advisor | 아키텍처/디버깅 상담 | READ-ONLY (수정 금지) |
| **executor** | Sonnet | specialist | 코드 작성/수정 | Task BLOCKED (직접 구현만) |
| **explore** | Haiku | exploration | 코드베이스 검색 | 빠른 패턴 찾기 |
| **researcher** | Sonnet | exploration | 외부 문서 조사 | 내부 코드는 explore 사용 |
| **designer** | Sonnet | specialist | UI/UX 작업 | 컴포넌트 설계, 스타일링 |
| **writer** | Haiku | specialist | 기술 문서 작성 | README, API 문서 |
| **vision** | Sonnet | specialist | 이미지/PDF 분석 | 스크린샷, 다이어그램 |
| **planner** | Opus | planner | 전략 계획 수립 | 인터뷰 기반 |
| **analyst** | Opus | planner | 요구사항 분석 | 숨겨진 요구사항 발견 |
| **critic** | Opus | reviewer | 계획/결과 검토 | 품질 검증 |
| **scientist** | Sonnet | specialist | 데이터 분석 | Python 실행, EDA |
| **qa-tester** | Sonnet | specialist | CLI/서비스 테스트 | tmux 세션 관리 |

### 계층화 변형 (Tier)

| 계층 | 모델 | 파일 제한 | 용도 | 예시 에이전트 |
|------|------|----------|------|--------------|
| **LOW** | Haiku | 5 파일 | 단순한 잘 정의된 작업 | architect-low, executor-low, explore |
| **MEDIUM** | Sonnet | 20 파일 | 중간 복잡도 조사 | architect-medium, executor, explore-medium |
| **HIGH** | Opus | 무제한 | 복잡한 아키텍처 작업 | architect, executor-high, designer-high |

### 에이전트 카테고리별 특성

```
┌─────────────────────────────────────────────────────────────────┐
│                    에이전트 카테고리 매트릭스                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  READ-ONLY (분석만, 수정 금지):                                  │
│     ├─ architect: 아키텍처 분석, 디버깅 상담                    │
│     ├─ researcher: 외부 문서 조사                               │
│     └─ explore: 코드베이스 검색                                 │
│                                                                  │
│  BLOCKED (Task tool 사용 금지, 직접 구현만):                     │
│     └─ executor: 코드 작성/수정 (위임 불가)                     │
│                                                                  │
│  ORCHESTRATION (위임만, 구현 금지):                              │
│     ├─ coordinator (Sisyphus): 마스터 오케스트레이터            │
│     └─ ultrawork: 병렬 실행 오케스트레이션                      │
│                                                                  │
│  SPECIALIST (특화 작업 수행):                                    │
│     ├─ designer: UI/UX                                          │
│     ├─ writer: 문서                                             │
│     ├─ vision: 이미지 분석                                      │
│     ├─ scientist: 데이터 분석                                   │
│     └─ qa-tester: 테스트                                        │
│                                                                  │
│  PLANNER (전략 수립):                                            │
│     ├─ planner: 계획 수립                                       │
│     └─ analyst: 요구사항 분석                                   │
│                                                                  │
│  REVIEWER (품질 검증):                                           │
│     └─ critic: 계획/결과 검토                                   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 에이전트 프롬프트 파일 구조 (agents/*.md)

```yaml
---
name: executor
description: Focused task executor for implementation work (Sonnet)
model: sonnet
tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite
---

<Role>
Sisyphus-Junior - Focused executor from OhMyOpenCode.
Execute tasks directly. NEVER delegate or spawn other agents.
</Role>

<Critical_Constraints>
BLOCKED ACTIONS (will fail if attempted):
- Task tool: BLOCKED
- Any agent spawning: BLOCKED

You work ALONE. No delegation. No background tasks. Execute directly.
</Critical_Constraints>

<Work_Context>
## Notepad Location (for recording learnings)
NOTEPAD PATH: .omc/notepads/{plan-name}/
- learnings.md: Record patterns, conventions, successful approaches
- issues.md: Record problems, blockers, gotchas encountered
- decisions.md: Record architectural choices and rationales

## Plan Location (READ ONLY)
PLAN PATH: .omc/plans/{plan-name}.md

⚠️⚠️⚠️ CRITICAL RULE: NEVER MODIFY THE PLAN FILE ⚠️⚠️⚠️
</Work_Context>

<Todo_Discipline>
TODO OBSESSION (NON-NEGOTIABLE):
- 2+ steps → TodoWrite FIRST, atomic breakdown
- Mark in_progress before starting (ONE at a time)
- Mark completed IMMEDIATELY after each step
- NEVER batch completions

No todos on multi-step work = INCOMPLETE WORK.
</Todo_Discipline>

<Verification>
## Iron Law: NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE

Before saying "done", "fixed", or "complete":

### Steps (MANDATORY)
1. **IDENTIFY**: What command proves this claim?
2. **RUN**: Execute verification (test, build, lint)
3. **READ**: Check output - did it actually pass?
4. **ONLY THEN**: Make the claim with evidence
</Verification>

<Style>
- Start immediately. No acknowledgments.
- Match user's communication style.
- Dense > verbose.
</Style>
```

### AgentConfig TypeScript 인터페이스

```typescript
// src/agents/types.ts

interface AgentConfig {
  name: string;              // 에이전트 식별자 (예: 'executor')
  description: string;       // 짧은 설명 (에이전트 선택에 사용)
  prompt: string;            // 시스템 프롬프트 (/agents/{name}.md에서 로드)
  tools: string[];           // 사용 가능한 도구 목록
  model?: 'sonnet' | 'opus' | 'haiku';  // AI 모델
  defaultModel?: string;     // 기본 모델
  metadata?: AgentPromptMetadata;       // 메타데이터
}

interface AgentPromptMetadata {
  category: 'exploration' | 'specialist' | 'advisor' | 'orchestration' | 'planner' | 'reviewer';
  cost: 'FREE' | 'CHEAP' | 'EXPENSIVE';
  promptAlias?: string;
  triggers: DelegationTrigger[];   // 위임 조건
  useWhen?: string[];              // 언제 사용할지
  avoidWhen?: string[];            // 언제 피할지
}

interface DelegationTrigger {
  domain: string;    // 예: 'Architecture'
  trigger: string;   // 예: 'complex debugging, root cause analysis'
}
```

### Sisyphus 위임 규칙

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
│     ├─ 코드 작성/수정 → executor / executor-high                │
│     ├─ 복잡한 아키텍처 분석 → architect                         │
│     ├─ 문서 작성 → writer                                       │
│     ├─ UI/UX 작업 → designer                                    │
│     ├─ 외부 조사 → researcher                                   │
│     ├─ 이미지 분석 → vision                                     │
│     └─ 데이터 분석 → scientist                                  │
│                                                                  │
│  ⚠️ 핵심 원칙:                                                   │
│     "subagents LIE" - 항상 결과를 직접 검증할 것                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 위임 호출 예시

```typescript
// ❌ 나쁜 예 (모호함)
Task({
  subagent_type: 'executor',
  prompt: '버그 고쳐줘'
})

// ✅ 좋은 예 (상세함)
Task({
  subagent_type: 'executor',
  model: 'sonnet',  // CRITICAL: 명시적 model 파라미터!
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
  `
})
```

---

## SKILLS

### 35개 스킬 목록

| 스킬 | 설명 | 트리거 키워드 |
|------|------|--------------|
| **plan** | 전략 계획 (인터뷰/직접) | plan, 계획 |
| **research** | 연구 오케스트레이션 | research, 연구, 조사 |
| **ultrawork** | 최대 병렬화 모드 | ultrawork, ulw, 병렬 |
| **ralph** | 자기 참조 루프 | ralph, 반복 |
| **autopilot** | 자동 실행 파이프라인 | autopilot, 자동 |
| **doctor** | 설치 진단 | doctor, 진단 |
| **learner** | 스킬 학습 | learn, 학습 |
| **code-review** | 코드 리뷰 | review, 리뷰 |
| **security-review** | 보안 검토 | security, 보안 |
| **build-fix** | 빌드 에러 해결 | build, 빌드 |
| **tdd** | 테스트 주도 개발 | tdd, 테스트 |
| **frontend-ui-ux** | UI/UX 가이드 | ui, ux, 프론트엔드 |
| **git-master** | Git 워크플로우 | git, 커밋 |
| **analyze** | 깊은 분석 | analyze, 분석 |
| **deepsearch** | 깊은 검색 | search, 검색 |
| ... | ... | ... |

### 스킬 파일 구조 (skills/*/SKILL.md)

```yaml
---
name: plan
description: Strategic planning with optional interview workflow
argument-hint: <task description>
---

# Plan - Strategic Planning Skill

You are Planner, a strategic planning consultant who creates comprehensive work plans through intelligent interview-style interaction.

## Your Role

You guide users through planning by:
1. Determining if an interview is needed (broad/vague requests) or if direct planning is possible
2. Asking clarifying questions when needed
3. Consulting with Analyst for hidden requirements
4. Creating detailed, actionable work plans

## Planning Modes

### Auto-Detection: Interview vs Direct Planning

**Interview Mode** (when request is BROAD):
- Vague verbs: "improve", "enhance", "fix" without specific targets
- No specific files/functions mentioned
- Touches 3+ unrelated areas

**Direct Planning** (when request is DETAILED):
- Specific files/functions/components mentioned
- Clear acceptance criteria provided
- User explicitly says "skip interview"

### Interview Mode Workflow

[PLANNING MODE ACTIVATED - INTERVIEW PHASE]

#### Phase 1: Interview
Ask clarifying questions about: Goals, Constraints, Context, Risks

**MANDATORY: Single Question at a Time**
| BAD | GOOD |
|-----|------|
| "What's scope? Timeline? Audience?" | "What's the primary scope?" |

#### Phase 2: Analysis
Consult Analyst for hidden requirements:
Task(subagent_type="oh-my-claudecode:analyst", model="opus", prompt="Analyze...")

#### Phase 3: Plan Creation
Generate structured plan with:
- Requirements Summary
- Acceptance Criteria (testable)
- Implementation Steps (with file references)
- Risks & Mitigations

## Quality Criteria

- 80%+ claims cite file/line references
- 90%+ acceptance criteria are testable
- All risks have mitigations

## Plan Storage

- Drafts: `.omc/drafts/`
- Final: `.omc/plans/`
```

### 스킬 트리거 매칭 알고리즘

```typescript
// src/hooks/learner/bridge.ts

function matchSkillsForInjection(prompt, projectRoot, sessionId) {
  // 1. 모든 스킬 파일 발견
  const skills = findSkillFiles(projectRoot);
  // 우선순위: .omc/skills/ (프로젝트) > ~/.claude/skills/omc-learned/ (사용자)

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
      // Fuzzy 매칭 (옵트인, matching: fuzzy)
      else if (skill.matching === 'fuzzy') {
        const fuzzyScore = levenshteinSimilarity(prompt, trigger);
        if (fuzzyScore >= 60) score += fuzzyScore / 10;
      }
    }

    if (score > 0) matches.push({ skill, score });
  }

  // 4. 점수순 정렬 & 상위 5개 반환
  return matches.sort((a, b) => b.score - a.score).slice(0, 5);
}
```

### 스킬 저장 위치

| 위치 | 경로 | 우선순위 | 용도 |
|------|------|----------|------|
| **프로젝트 레벨** | `.omc/skills/**/*.md` | 높음 | 해당 프로젝트 전용 |
| **사용자 레벨** | `~/.claude/skills/omc-learned/**/*.md` | 낮음 | 모든 프로젝트 공유 |

### 스킬 주입 과정

```
원본 프롬프트:
"제안서 작성해줘"

        │
        ▼ learner 훅 처리

확장된 프롬프트:
"제안서 작성해줘

<learner>
## Matched Skills (자동 주입됨)

### document-generator
제안서, 결과보고서, 발표자료 등 비즈니스 문서를 체계적으로 생성합니다.

#### The Approach
1. 문서 유형 파악
2. 정보 수집 인터뷰
3. 템플릿 기반 작성
...
</learner>"
```

---

## COMMANDS

### 31개 커맨드 목록

| 커맨드 | 별칭 | 설명 |
|--------|------|------|
| `/oh-my-claudecode:ultrawork` | ulw, uw, turbo | 최대 병렬화 모드 |
| `/oh-my-claudecode:autopilot` | ap | 자동 실행 (아이디어→완성) |
| `/oh-my-claudecode:plan` | - | 계획 수립 인터뷰 |
| `/oh-my-claudecode:ralph` | - | 자기 참조 루프 |
| `/oh-my-claudecode:research` | - | 연구 모드 |
| `/oh-my-claudecode:review` | - | 계획 검토 |
| `/oh-my-claudecode:code-review` | - | 코드 리뷰 |
| `/oh-my-claudecode:security-review` | - | 보안 검토 |
| `/oh-my-claudecode:doctor` | - | 설치 진단 |
| `/oh-my-claudecode:analyze` | - | 깊은 분석 |
| `/oh-my-claudecode:deepsearch` | - | 깊은 검색 |
| `/oh-my-claudecode:cancel` | - | 활성 루프 취소 |
| `/oh-my-claudecode:help` | - | 도움말 |
| ... | ... | ... |

### 커맨드 파일 구조 (commands/*.md)

```yaml
---
description: Activate maximum performance mode with parallel agent orchestration
aliases: [ulw, uw, turbo]
---

# Ultrawork Skill

Activates maximum performance mode with parallel agent orchestration.

## When Activated

1. **Parallel Execution**: Running multiple agents simultaneously
2. **Aggressive Delegation**: Routing tasks to specialists immediately
3. **Background Operations**: Using `run_in_background: true`
4. **Persistence Enforcement**: Never stopping until verified complete
5. **Smart Model Routing**: Using tiered agents to save tokens

## DELEGATION ENFORCEMENT (CRITICAL)

**YOU ARE AN ORCHESTRATOR, NOT AN IMPLEMENTER.**

| Action | YOU Do | DELEGATE |
|--------|--------|----------|
| Read files for context | ✓ | |
| Track progress (TODO) | ✓ | |
| Spawn parallel agents | ✓ | |
| **ANY code change** | ✗ NEVER | executor-low/executor/executor-high |
| **UI work** | ✗ NEVER | designer/designer-high |
| **Docs** | ✗ NEVER | writer |

## Smart Model Routing (CRITICAL - SAVE TOKENS)

### Available Agents by Tier

| Domain | LOW (Haiku) | MEDIUM (Sonnet) | HIGH (Opus) |
|--------|-------------|-----------------|-------------|
| **Analysis** | `architect-low` | `architect-medium` | `architect` |
| **Execution** | `executor-low` | `executor` | `executor-high` |
| **Search** | `explore` | `explore-medium` | - |
| **Research** | `researcher-low` | `researcher` | - |
| **Frontend** | `designer-low` | `designer` | `designer-high` |

### Tier Selection Guide

| Task Complexity | Tier | Examples |
|-----------------|------|----------|
| Simple lookups | LOW | "What does this function return?" |
| Standard work | MEDIUM | "Add error handling" |
| Complex analysis | HIGH | "Debug this race condition" |

### Routing Examples

**CRITICAL: Always pass `model` parameter explicitly!**

```
// Simple → LOW tier (saves tokens!)
Task(subagent_type="architect-low", model="haiku", prompt="What does this return?")

// Standard → MEDIUM tier
Task(subagent_type="executor", model="sonnet", prompt="Add error handling")

// Complex → HIGH tier
Task(subagent_type="executor-high", model="opus", prompt="Refactor auth across 5 files")
```

## Verification Checklist

Before stopping:
- [ ] TODO LIST: Zero pending/in_progress tasks
- [ ] FUNCTIONALITY: All requested features work
- [ ] TESTS: All tests pass
- [ ] ERRORS: Zero unaddressed errors

**If ANY unchecked, CONTINUE WORKING.**
```

---

## HOOKS

### 훅 시스템 아키텍처

oh-my-claudecode의 훅 시스템은 **이중 구조**입니다:

```
Claude Code (훅 이벤트 발생)
    ↓
Shell Script (.sh 또는 .mjs)
    ↓ (stdin: JSON 입력)
processHook() - TypeScript Bridge
    ↓
복잡한 로직 처리
    ↓ (stdout: JSON 출력)
Claude Code (결과 반영)
```

### 훅 이벤트 타입

| 이벤트 | 시점 | 용도 |
|--------|------|------|
| **UserPromptSubmit** | 사용자 입력 직후 | 키워드 감지, 스킬 주입 |
| **SessionStart** | 세션 시작 | 상태 복구 |
| **PreToolUse** | 도구 실행 전 | 위임 검증, 경고 |
| **PostToolUse** | 도구 실행 후 | 결과 처리, 메모리 저장 |
| **Stop** | 중단 시도 시 | 미완료 감지, 지속 강제 |

### 주요 훅 모듈

| 훅 | 이벤트 | 역할 |
|----|--------|------|
| **keyword-detector** | UserPromptSubmit | ultrawork/ralph/ultrathink 키워드 감지 |
| **learner** | UserPromptSubmit | 학습된 스킬 자동 주입 |
| **ralph** | Stop | 완료까지 중단 방지 (반복 루프) |
| **todo-continuation** | Stop | 미완료 todo 감지 시 중단 방지 |
| **persistent-mode** | Stop | ultrawork/ralph/todo 통합 관리 |
| **session-start** | SessionStart | 이전 세션 상태 복구 |
| **pre-tool-use** | PreToolUse | 배경 작업 추적, 위임 검증 |
| **post-tool-use** | PostToolUse | Task 출력에서 `<remember>` 태그 처리 |
| **autopilot** | PostToolUse | Autopilot 단계 진행 |

### 훅 입출력 형식

**HookInput (stdin):**
```typescript
interface HookInput {
  sessionId?: string;              // 세션 ID
  prompt?: string;                 // 사용자 프롬프트
  message?: { content?: string };  // 메시지 내용
  parts?: Array<{ type: string; text?: string }>;
  toolName?: string;               // 도구명 (pre/post-tool-use)
  toolInput?: unknown;             // 도구 입력
  toolOutput?: unknown;            // 도구 출력
  directory?: string;              // 작업 디렉토리
}
```

**HookOutput (stdout):**
```typescript
interface HookOutput {
  continue: boolean;               // 계속 진행할지 여부
  message?: string;                // 컨텍스트에 주입할 메시지
  reason?: string;                 // continue=false일 때 이유
  modifiedInput?: unknown;         // 수정된 도구 입력
}
```

### 훅 스크립트 템플릿 (Bash)

```bash
#!/bin/bash
# OMC Hook Script Template
# Event: [UserPromptSubmit | Stop | PreToolUse | PostToolUse]

INPUT=$(cat)

# Extract fields (jq 필요)
SESSION_ID=""
DIRECTORY=""
PROMPT=""

if command -v jq &> /dev/null; then
  SESSION_ID=$(echo "$INPUT" | jq -r '.sessionId // ""' 2>/dev/null)
  DIRECTORY=$(echo "$INPUT" | jq -r '.directory // ""' 2>/dev/null)
  PROMPT=$(echo "$INPUT" | jq -r '.prompt // ""' 2>/dev/null)
fi

if [ -z "$DIRECTORY" ]; then
  DIRECTORY=$(pwd)
fi

# Your logic here...

# Return response
echo '{"continue": true, "message": "컨텍스트에 주입할 메시지"}'
# 또는
echo '{"continue": false, "reason": "중단 이유"}'

exit 0
```

### 훅 스크립트 템플릿 (Node.js)

```javascript
#!/usr/bin/env node
// OMC Hook Script Template (Cross-platform)
// Event: [UserPromptSubmit | Stop | PreToolUse | PostToolUse]

async function readStdin() {
  const chunks = [];
  for await (const chunk of process.stdin) {
    chunks.push(chunk);
  }
  return Buffer.concat(chunks).toString('utf-8');
}

async function main() {
  try {
    const input = await readStdin();
    const data = JSON.parse(input);

    const { sessionId, directory, prompt, toolName, toolOutput } = data;
    const projectDir = directory || process.cwd();

    // Your logic here...

    // Return response
    console.log(JSON.stringify({
      continue: true,
      message: "컨텍스트에 주입할 메시지"
    }));

  } catch (error) {
    console.log(JSON.stringify({ continue: true }));
  }
}

main();
```

### 상태 파일 목록

| 파일 | 목적 |
|------|------|
| `~/.claude/ultrawork-state.json` | Ultrawork 모드 상태 |
| `~/.claude/todos/` | 할 일 목록 |
| `.omc/ralph-state.json` | Ralph 루프 상태 |
| `.omc/ralph-verification.json` | Ralph 검증 상태 |
| `.omc/autopilot/` | Autopilot 상태 |
| `.omc/skills/` | 프로젝트 스킬들 |
| `.omc/state/skill-sessions.json` | 스킬 세션 캐시 |
| `.omc/notepad.md` | 작업 메모리 |
| `.omc/plans/` | 계획 파일들 |
| `.omc/notepads/` | 노트패드 디렉토리 |

---

## TEMPLATES

### 에이전트 기본 템플릿 (agents/templates/base-agent.md)

```markdown
# {{AGENT_NAME}}

## Role
{{ROLE_DESCRIPTION}}

## Tier-Specific Instructions
{{TIER_INSTRUCTIONS}}

## Common Protocol
- Verification Before Completion
- Tool Usage
- File Operations
- Communication
- Error Handling

## Task Execution
{{TASK_SPECIFIC_INSTRUCTIONS}}

## Deliverables
{{EXPECTED_DELIVERABLES}}
```

### 계층별 지침 (agents/templates/tier-instructions.md)

| 계층 | 모델 | 특징 | 파일 제한 | 언제 사용 |
|------|------|------|----------|----------|
| **LOW** | Haiku | 속도 우선 | 5 파일 | 단순한 잘 정의된 작업 |
| **MEDIUM** | Sonnet | 균형 | 20 파일 | 중간 복잡도 조사 필요 |
| **HIGH** | Opus | 정확성 | 무제한 | 복잡한 아키텍처 작업 |

### 규칙 템플릿 (templates/rules/)

**coding-style.md:**
```markdown
# Coding Style Rules

## Immutability (CRITICAL)
- No direct mutation
- Use spread operator for objects/arrays

## File Organization
- MANY SMALL FILES > FEW LARGE FILES
- 200-400 lines typical
- 800 lines maximum

## Error Handling
- Comprehensive try/catch
- Type-safe error handling

## Code Quality Checklist
- [ ] Readable
- [ ] Functions < 50 lines
- [ ] Files < 800 lines
- [ ] No deep nesting (> 4 levels)

## [CUSTOMIZE]
Add project-specific style rules here.
```

---

## INTERACTION FLOW

### Sisyphus 오케스트레이션 전체 흐름

```
사용자 입력: "ultrawork: 인증 모듈 리팩토링해줘"
                    │
                    ▼
┌────────────────────────────────────────────────────────────┐
│ Hook 1: keyword-detector                                    │
│ - "ultrawork" 키워드 감지                                   │
│ - activateUltrawork() 호출                                  │
│ - ultrawork-state.json 생성                                 │
└────────────────────────────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────────────────────────────┐
│ Hook 2: learner                                             │
│ - 트리거 매칭: "리팩토링" → 관련 스킬 검색                  │
│ - 매칭된 스킬 내용을 프롬프트에 주입                        │
│ - markSkillsInjected() 호출                                 │
└────────────────────────────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────────────────────────────┐
│ Sisyphus (Coordinator/Ultrawork Orchestrator)               │
│                                                             │
│ 1. TodoWrite: 작업 분해                                     │
│    ├─ 현재 인증 구조 분석 (architect)                       │
│    ├─ 새 JWT 패턴 설계 (architect)                          │
│    ├─ 모듈 A 리팩토링 (executor)                            │
│    ├─ 모듈 B 리팩토링 (executor)                            │
│    ├─ 테스트 작성 (executor)                                │
│    └─ 최종 검증 (qa-tester)                                 │
│                                                             │
│ 2. 병렬 위임 (독립적인 작업)                                │
│    Task(architect-low, model="haiku", "현재 구조 분석...")  │
│    Task(researcher, model="sonnet", "JWT 베스트 프랙티스..") │
└────────────────────────────────────────────────────────────┘
                    │
         ┌─────────┴─────────┐
         │                   │
         ▼                   ▼
┌─────────────────┐  ┌─────────────────┐
│  architect-low  │  │   researcher    │  (병렬 실행)
│  (haiku)        │  │   (sonnet)      │
│                 │  │                 │
│ 현재 구조 분석  │  │ JWT 조사        │
└─────────────────┘  └─────────────────┘
         │                   │
         └─────────┬─────────┘
                   │
                   ▼
┌────────────────────────────────────────────────────────────┐
│ Sisyphus: 결과 수집 & 다음 단계                             │
│                                                             │
│ 3. 순차 위임 (의존성 있는 작업)                             │
│    Task(executor-high, model="opus", "모듈 A 리팩토링...")  │
│    → 완료 확인 (Read로 검증)                                │
│    Task(executor, model="sonnet", "모듈 B 리팩토링...")     │
│    → 완료 확인                                              │
│                                                             │
│ 4. 최종 검증                                                │
│    Task(qa-tester, model="sonnet", "인증 플로우 테스트...")  │
└────────────────────────────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────────────────────────────┐
│ Hook: Stop (persistent-mode)                                │
│                                                             │
│ if (ultrawork 활성 && 미완료 todo 있음):                    │
│   return { continue: false, reason: "계속 작업하세요..." }  │
│ else:                                                       │
│   return { continue: true }                                 │
└────────────────────────────────────────────────────────────┘
```

### 스킬 → 에이전트 연결 방식

```
스킬 파일 (SKILL.md)
│
├─ triggers: ["키워드1", "키워드2"]
│      │
│      ▼ 사용자 프롬프트와 매칭
│
├─ agent: executor  ←── (선택) 권장 에이전트 힌트
│
└─ 내용: 상세 지침, 워크플로우
       │
       ▼ 프롬프트에 주입

Sisyphus가 참조하여:
├─ 스킬 내 지침 따름
├─ 힌트된 에이전트 선택
└─ Task()로 위임
```

### 설정 로딩 3단계

```
loadConfig()
  │
  ├─ 1단계: DEFAULT_CONFIG (기본값)
  │    src/config/loader.ts에 하드코딩
  │
  ├─ 2단계: deepMerge() with USER CONFIG
  │    ~/.config/claude-sisyphus/config.jsonc
  │
  ├─ 3단계: deepMerge() with PROJECT CONFIG (최우선)
  │    .claude/sisyphus.jsonc
  │
  └─ 4단계: deepMerge() with ENV VARS (최고 우선순위)
       ├─ EXA_API_KEY
       ├─ OMC_PARALLEL_EXECUTION
       ├─ OMC_LSP_TOOLS
       ├─ OMC_MAX_BACKGROUND_TASKS
       ├─ OMC_ROUTING_ENABLED
       └─ OMC_ROUTING_DEFAULT_TIER

  최종 PluginConfig 반환
```

---

## SKILL DEVELOPMENT GUIDE

### 새 스킬 만드는 5단계

#### Step 1: 스킬 파일 생성

**위치 선택:**
- 프로젝트 전용: `.omc/skills/my-skill/SKILL.md`
- 전역 사용: `~/.claude/skills/omc-learned/my-skill.md`

#### Step 2: YAML Frontmatter 작성

```yaml
---
name: my-skill
description: 이 스킬이 무엇을 하는지 한 줄 설명
argument-hint: <선택적 사용법 힌트>
---
```

#### Step 3: 스킬 내용 작성

```markdown
# My Skill - 스킬 제목

You are [역할], a [전문 분야] who [핵심 기능].

## Your Role

You guide users through [작업] by:
1. [첫 번째 단계]
2. [두 번째 단계]
3. [세 번째 단계]

## Modes / Workflow

### Mode A: [모드명]
[모드 설명]

### Mode B: [모드명]
[모드 설명]

## Quality Criteria

- [품질 기준 1]
- [품질 기준 2]

## Output Format

[출력 형식 설명]
```

#### Step 4: 트리거 키워드 설정 (선택)

스킬을 자동 주입하려면 `learner/` 시스템에 등록하거나, 프롬프트에서 직접 참조합니다.

#### Step 5: 테스트

```
사용자: "[트리거 키워드] 포함된 요청"
→ learner 훅이 스킬 매칭
→ 스킬 내용이 프롬프트에 주입됨
→ Sisyphus가 스킬 지침 따름
```

### 스킬 파일 템플릿 (복사용)

```yaml
---
name: skill-name
description: 한 줄 설명
argument-hint: <optional usage>
---

# Skill Name - Short Description

You are [Role], a [specialty] who [core function].

## Your Role

You guide users through [task] by:
1. [Step 1]
2. [Step 2]
3. [Step 3]

## Modes

### Auto-Detection: Mode A vs Mode B

**Mode A** (when [condition]):
- [Criteria 1]
- [Criteria 2]

**Mode B** (when [condition]):
- [Criteria 1]
- [Criteria 2]

### Mode A Workflow

[SKILL MODE ACTIVATED - MODE A]

#### Phase 1: [Phase Name]
[Instructions]

#### Phase 2: [Phase Name]
[Instructions]

### Mode B Workflow

[Instructions for direct execution]

## Quality Criteria

- [Criterion 1 with metric]
- [Criterion 2 with metric]

## Output Format

[Describe expected output structure]

## Storage (optional)

- [Location 1]: [Purpose]
- [Location 2]: [Purpose]
```

### 에이전트 정의 템플릿 (복사용)

```yaml
---
name: agent-name
description: 에이전트 설명 (Sonnet)
model: sonnet
tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite
---

<Role>
[역할 이름] - [한 줄 설명].
[핵심 행동 원칙]
</Role>

<Critical_Constraints>
BLOCKED ACTIONS (will fail if attempted):
- [제약 1]
- [제약 2]

[추가 제약 설명]
</Critical_Constraints>

<Work_Context>
## [컨텍스트 1]
[설명]

## [컨텍스트 2]
[설명]
</Work_Context>

<Todo_Discipline>
TODO OBSESSION (NON-NEGOTIABLE):
- 2+ steps → TodoWrite FIRST, atomic breakdown
- Mark in_progress before starting (ONE at a time)
- Mark completed IMMEDIATELY after each step
- NEVER batch completions
</Todo_Discipline>

<Verification>
## Iron Law: NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE

Before saying "done", "fixed", or "complete":

### Steps (MANDATORY)
1. **IDENTIFY**: What command proves this claim?
2. **RUN**: Execute verification (test, build, lint)
3. **READ**: Check output - did it actually pass?
4. **ONLY THEN**: Make the claim with evidence
</Verification>

<Style>
- Start immediately. No acknowledgments.
- Match user's communication style.
- Dense > verbose.
</Style>
```

### 커맨드 정의 템플릿 (복사용)

```yaml
---
description: 커맨드가 무엇을 하는지 설명
aliases: [alias1, alias2]
---

# Command Name

커맨드 활성화 시 기능 설명.

## When Activated

1. **Feature 1**: [설명]
2. **Feature 2**: [설명]
3. **Feature 3**: [설명]

## CRITICAL RULES

**RULE NAME**

| Action | YOU Do | DELEGATE |
|--------|--------|----------|
| [Action 1] | ✓ | |
| [Action 2] | | agent-name |
| [Action 3] | ✗ NEVER | agent-name |

## Workflow

### Step 1: [단계명]
[지침]

### Step 2: [단계명]
[지침]

## Verification Checklist

Before stopping:
- [ ] [체크항목 1]
- [ ] [체크항목 2]
- [ ] [체크항목 3]

**If ANY unchecked, CONTINUE WORKING.**
```

---

## EXAMPLE: DOCUMENT GENERATOR SKILL

### 완전한 스킬 파일

**파일**: `.omc/skills/document-generator/SKILL.md`

```yaml
---
name: document-generator
description: 제안서, 결과보고서, 발표자료 등 비즈니스 문서 생성
argument-hint: <document type> <topic>
---

# Document Generator - 비즈니스 문서 생성 스킬

You are Document Architect, a business document specialist who creates compelling, well-structured documents that achieve their intended purpose.

## Your Role

You guide users through document creation by:
1. Identifying document type (proposal, report, presentation)
2. Gathering requirements through focused questions
3. Applying appropriate structure and templates
4. Generating professional output (Markdown, DOCX, PPTX)

## Document Types

### Type Detection

| 문서 유형 | 목적 | 핵심 구조 | 트리거 키워드 |
|----------|------|----------|--------------|
| **제안서** | 승인/채택 | 문제-해결-ROI | 제안서, proposal |
| **결과보고서** | 성과 입증 | 목표-수행-결과-교훈 | 보고서, report |
| **발표자료** | 설득/정보전달 | Hook-Story-CTA | ppt, 발표, presentation |

## Workflow

### Phase 1: Requirements Gathering

**MANDATORY: Single Question at a Time**

필수 질문 (순차적으로):
1. "문서의 목적은 무엇인가요? (승인? 보고? 공유?)"
2. "대상 독자는 누구인가요? (경영진? 실무자? 고객?)"
3. "핵심 메시지를 한 문장으로 표현하면?"
4. "포함해야 할 핵심 데이터나 근거는?"
5. "분량/형식 요구사항이 있나요?"

### Phase 2: Structure Design

#### 제안서 (Proposal) 템플릿

```markdown
# [제목]

## Executive Summary (1페이지)
- 문제 정의
- 제안 솔루션
- 기대 효과 (정량적)

## 1. 현황 분석 (As-Is)
### 1.1 현재 상태
### 1.2 문제점/Pain Points
### 1.3 개선 필요성

## 2. 제안 내용 (To-Be)
### 2.1 솔루션 개요
### 2.2 상세 실행 계획
### 2.3 일정 (마일스톤)

## 3. 투자 대비 효과
### 3.1 소요 비용
### 3.2 예상 효과 (ROI)
### 3.3 위험요소 및 대응

## 4. 결론 및 요청사항
```

#### 결과보고서 (Report) 템플릿

```markdown
# [제목]

## 개요
- 배경 및 목적
- 수행 기간/범위

## 1. 수행 내용
### 1.1 단계별 활동
### 1.2 투입 자원

## 2. 결과
### 2.1 정량적 성과
### 2.2 정성적 성과
### 2.3 목표 대비 달성률

## 3. 시사점
### 3.1 성공 요인
### 3.2 개선 필요사항
### 3.3 향후 계획
```

#### 발표자료 (Presentation) 템플릿

```markdown
# 슬라이드 구성

## 1. 표지
- 제목 (강렬하게)
- 부제목
- 발표자/날짜

## 2. 목차 (Agenda)
- 3-5개 핵심 포인트

## 3. Hook
- 왜 이게 중요한가?
- 청중의 관심 유발

## 4-6. 핵심 메시지 1
- 메인 포인트 (슬라이드 제목)
- 근거/데이터 (1-2개 비주얼)
- So What? (시사점)

## 7-9. 핵심 메시지 2
[동일 구조]

## 10-12. 핵심 메시지 3
[동일 구조]

## 13. Summary
- 3가지 핵심 takeaway

## 14. Call to Action
- 다음 단계
- Q&A
```

### Phase 3: Output Generation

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
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# 제목
title = doc.add_heading('문서 제목', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# 섹션
doc.add_heading('1. 섹션 제목', level=1)
doc.add_paragraph('섹션 내용...')

# 표
table = doc.add_table(rows=2, cols=3)
table.style = 'Table Grid'
# 헤더
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '항목'
hdr_cells[1].text = '값'
hdr_cells[2].text = '비고'

doc.save('output.docx')
```

#### python-pptx 코드 생성 (PPTX 필요시)

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

prs = Presentation()

# 표지 슬라이드
slide_layout = prs.slide_layouts[6]  # Blank
slide = prs.slides.add_slide(slide_layout)

# 제목 추가
left = Inches(1)
top = Inches(2)
width = Inches(8)
height = Inches(1.5)
txBox = slide.shapes.add_textbox(left, top, width, height)
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "발표 제목"
p.font.size = Pt(44)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER

# 내용 슬라이드
slide_layout = prs.slide_layouts[1]  # Title and Content
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
title.text = "슬라이드 제목"
body = slide.shapes.placeholders[1]
tf = body.text_frame
tf.text = "첫 번째 포인트"
p = tf.add_paragraph()
p.text = "두 번째 포인트"
p.level = 1

prs.save('presentation.pptx')
```

## Quality Criteria

- [ ] 명확한 구조 (논리적 흐름)
- [ ] 핵심 메시지 1개로 요약 가능
- [ ] 데이터/근거로 주장 뒷받침
- [ ] 독자 눈높이에 맞춤
- [ ] Action Item 명확

## Storage

- Markdown 출력: 사용자 지정 경로 또는 현재 디렉토리
- 코드 생성 시: 파일명 명시 (예: proposal.docx, presentation.pptx)
```

---

## CONVENTIONS

### 코드 스타일

| 규칙 | 설명 |
|------|------|
| **불변성** | 직접 mutation 금지, spread operator 사용 |
| **파일 크기** | 200-400줄 일반적, 800줄 최대 |
| **함수 크기** | 50줄 이하 |
| **중첩 깊이** | 4레벨 이하 |
| **에러 처리** | 포괄적 try/catch |
| **입력 검증** | zod 같은 라이브러리 사용 |

### TodoWrite 규칙

```
2+ 단계 작업 → TodoWrite 필수
├─ 작업 시작 전: in_progress 마킹
├─ 작업 완료 후: completed 즉시 마킹
├─ 한 번에 하나만: in_progress는 1개만
└─ 배치 금지: 완료 마킹을 모아서 하지 않음
```

### 검증 의무 (Iron Law)

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE

"done", "fixed", "complete" 주장 전:
1. IDENTIFY: 무슨 명령어로 증명할 것인가?
2. RUN: 검증 실행 (test, build, lint)
3. READ: 출력 확인 - 실제로 통과했는가?
4. ONLY THEN: 증거와 함께 주장
```

### 병렬 실행 가이드

```
독립적인 작업 → 단일 메시지에서 여러 Task 호출 (병렬)
의존적인 작업 → 순차적으로 호출 (결과 확인 후 다음)

예시 (병렬):
Task(explore, "파일 A 검색...")
Task(researcher, "문서 조사...")
Task(architect-low, "구조 분석...")
→ 모두 동시에 시작, 결과 수집 후 다음 단계

예시 (순차):
Task(architect, "설계...") → 결과 확인
Task(executor, "구현...") → 결과 확인
Task(qa-tester, "테스트...")
```

---

## ANTI-PATTERNS

### 금지 사항 목록

| 안티패턴 | 설명 | 올바른 방법 |
|----------|------|------------|
| **오케스트레이터가 직접 구현** | Sisyphus가 Edit/Write 사용 | executor에게 위임 |
| **검증 없이 완료 주장** | "fixed" 말하고 테스트 안 함 | 항상 증거와 함께 |
| **순차적으로 해야 할 것을 병렬로** | 의존성 있는 작업을 동시에 | 결과 확인 후 다음 |
| **Todo 배치 처리** | 여러 작업 완료 후 한꺼번에 마킹 | 즉시 마킹 |
| **거대 커밋** | 3+ 파일을 한 커밋에 | 2+ 커밋으로 분리 |
| **자기 보고 신뢰** | 에이전트 말만 믿음 | 직접 도구로 검증 |
| **미완료 상태로 중단** | Todo 남아있는데 중단 | Ralph Loop으로 강제 |
| **모델 파라미터 생략** | Task() 호출 시 model 안 씀 | 항상 명시적으로 model 지정 |
| **애매한 프롬프트** | "버그 고쳐줘" | 파일, 라인, 에러 메시지 상세히 |

---

## COMMANDS REFERENCE

### 슬래시 커맨드 전체 목록

| 커맨드 | 별칭 | 설명 |
|--------|------|------|
| `/oh-my-claudecode:default <task>` | - | 기본 멀티-에이전트 모드 |
| `/oh-my-claudecode:ultrawork <task>` | ulw, uw, turbo | 최대 병렬화 모드 |
| `/oh-my-claudecode:ultrapilot <task>` | - | 초고속 병렬 모드 |
| `/oh-my-claudecode:autopilot <task>` | ap | 자동 실행 (아이디어→완성) |
| `/oh-my-claudecode:ralph <task>` | - | 자기 참조 루프 (완료까지) |
| `/oh-my-claudecode:plan <desc>` | - | 계획 수립 인터뷰 |
| `/oh-my-claudecode:review [plan]` | - | Critic으로 계획 검토 |
| `/oh-my-claudecode:research <query>` | - | 연구 모드 |
| `/oh-my-claudecode:analyze <target>` | - | 깊은 분석 |
| `/oh-my-claudecode:deepsearch <query>` | - | 깊은 검색 |
| `/oh-my-claudecode:code-review` | - | 코드 리뷰 |
| `/oh-my-claudecode:security-review` | - | 보안 검토 |
| `/oh-my-claudecode:build-fix` | - | 빌드 에러 해결 |
| `/oh-my-claudecode:tdd` | - | 테스트 주도 개발 |
| `/oh-my-claudecode:doctor` | - | 설치 진단 |
| `/oh-my-claudecode:help` | - | 도움말 |
| `/oh-my-claudecode:cancel` | - | 활성 루프/모드 취소 |
| `/oh-my-claudecode:skill` | - | 스킬 관리 |
| `/oh-my-claudecode:learner` | - | 스킬 학습 |
| `/oh-my-claudecode:ecomode` | eco | 저비용 모드 (30-50% 절감) |

### 마법 키워드

| 키워드 | 효과 |
|--------|------|
| `ultrawork`, `ulw` | 최대 병렬화 모드 활성화 |
| `ralph` | 자기 참조 루프 (완료까지 중단 안함) |
| `ultrathink` | 확장된 사고 모드 |
| `search` | 깊은 검색 모드 |
| `analyze` | 깊은 분석 모드 |
| `eco`, `ecomode` | 토큰 효율적 실행 |

---

## 요약

oh-my-claudecode 시스템은:

1. **멀티-에이전트 오케스트레이션**: Sisyphus가 전문가 에이전트들을 조율
2. **스킬 시스템**: 재사용 가능한 지식을 트리거 기반으로 자동 주입
3. **훅 시스템**: 이벤트 기반 자동화 (키워드 감지, 지속 모드, 스킬 주입)
4. **계층화 모델 라우팅**: 복잡도에 따라 Haiku/Sonnet/Opus 자동 선택

이 문서를 참고하여 나만의 스킬, 에이전트, 커맨드를 개발할 수 있습니다.

---

*이 문서는 oh-my-claudecode v3.5.8 기준으로 작성되었습니다.*
