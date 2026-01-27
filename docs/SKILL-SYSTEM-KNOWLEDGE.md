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

## SKILL ARCHITECT (Meta-Skill)

> **목적**: 다른 레포지토리의 Claude Code 인스턴스가 이 섹션을 읽고 **완전한 스킬 패키지**를 자율적으로 생성할 수 있도록 하는 메타 스킬

### 📚 상세 문서

| 문서 | 내용 |
|------|------|
| [`skill-architect/INDEX.md`](./skill-architect/INDEX.md) | **⭐ 시작점** - 빠른 시작 가이드, 대화 예시, 트러블슈팅 |
| [`skill-architect/workflow.md`](./skill-architect/workflow.md) | **전체 워크플로우** - 5단계 개발 프로세스, 에러 처리 |
| [`skill-architect/requirements.md`](./skill-architect/requirements.md) | **요구사항 관리** - 인터뷰, 템플릿, 버전 관리 |
| [`skill-architect/changelog.md`](./skill-architect/changelog.md) | **변경 이력** - 자동 업데이트 규칙, 릴리스 |
| [`skill-architect/agents.md`](./skill-architect/agents.md) | 에이전트 프롬프트 작성 상세 가이드 |
| [`skill-architect/commands.md`](./skill-architect/commands.md) | 커맨드 정의 상세 가이드 |
| [`skill-architect/hooks.md`](./skill-architect/hooks.md) | 훅 스크립트 작성 상세 가이드 |
| [`skill-architect/src.md`](./skill-architect/src.md) | 소스 코드 작성 상세 가이드 |
| [`skill-architect/mcp.md`](./skill-architect/mcp.md) | MCP 서버 구현 상세 가이드 |
| [`skill-architect/examples/`](./skill-architect/examples/) | **완전한 예시** - proposal 스킬 전체 구현 |

### 개요

Skill Architect는 스킬을 만드는 스킬입니다. 사용자와의 인터뷰를 통해 요구사항을 정의하고, 표준화된 폴더 구조와 파일 템플릿을 사용하여 완전한 스킬 패키지를 생성합니다.

### 지원 스킬 종류

| 카테고리 | 스킬 예시 | 핵심 요소 | 복잡도 |
|----------|----------|----------|--------|
| **비즈니스 문서** | 제안서, 보고서, PPT, 기획서 | 템플릿, 구조화된 출력, python-docx/pptx | 중 |
| **기술 평가** | 기술이전 예측모델, 기술가치평가 | 알고리즘, 데이터 처리, 수식 | 고 |
| **기획 문서** | 과업지시서, 서비스 기획서, SRS | 요구사항 정의, 인터뷰 워크플로우 | 중 |
| **개발** | 프론트엔드, 백엔드, API, DB | 코드 생성, 아키텍처, 테스트 | 고 |
| **분석** | 데이터 분석, 시장 조사, 경쟁 분석 | 데이터 수집, 시각화, 인사이트 | 중 |
| **자동화** | 워크플로우 자동화, 배치 처리 | 스크립트, 스케줄링, 모니터링 | 중 |

### 스킬 패키지 활용 방식

```
┌─────────────────────────────────────────────────────────────────┐
│                    SKILL PACKAGE LIFECYCLE                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. 생성 (Creation)                                              │
│     ├─ Skill Architect가 인터뷰 수행                            │
│     ├─ 요구사항 정의서 작성 (REQUIREMENTS.md)                    │
│     └─ 전체 폴더 구조 및 파일 생성                               │
│                                                                  │
│  2. 설치 (Installation)                                          │
│     ├─ apps/{skill-name}/ → .omc/skills/ 복사                   │
│     ├─ 또는 ~/.claude/skills/omc-learned/ 에 심볼릭 링크        │
│     └─ scripts/install.sh 실행                                  │
│                                                                  │
│  3. 사용 (Usage)                                                 │
│     ├─ 트리거 키워드로 자동 활성화                               │
│     ├─ /skill-name 커맨드로 명시적 호출                         │
│     └─ 에이전트가 스킬 지침 따라 실행                            │
│                                                                  │
│  4. 유지보수 (Maintenance)                                       │
│     ├─ DEPENDENCIES.md로 연쇄 업데이트 추적                     │
│     ├─ Quality Checklist로 검증                                 │
│     └─ 버전 관리 (REQUIREMENTS.md 변경 이력)                    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## SKILL PACKAGE STRUCTURE

### 표준 폴더 구조

모든 스킬 패키지는 다음 구조를 따릅니다:

```
apps/
├── INDEX.md                        # 마스터 인덱스 (모든 스킬 목록)
│
├── requirements/                   # [필수] 요구사항 전용 폴더 (구현과 분리)
│   ├── INDEX.md                    # 요구사항 목록 및 상태
│   └── {skill-name}/               # 스킬별 요구사항
│       ├── CURRENT.md              # 현재 승인된 요구사항
│       ├── v1.0.0.md               # 버전별 스냅샷
│       ├── INTERVIEW.md            # 인터뷰 기록
│       └── DECISIONS.md            # 주요 결정 사항
│
├── changelog/                      # [필수] 변경 이력 전용 폴더
│   ├── INDEX.md                    # 전체 변경 요약 (자동 생성)
│   └── {skill-name}/               # 스킬별 변경 이력
│       ├── CHANGELOG.md            # 상세 변경 이력
│       └── RELEASES.md             # 릴리스 노트
│
└── {skill-name}/                   # 각 스킬 패키지 루트 (구현)
    │
    ├── SKILL.md                    # [필수] 스킬 정의 (YAML frontmatter + 내용)
    ├── DEPENDENCIES.md             # [필수] 의존성 그래프 및 연쇄 업데이트 규칙
    │
    ├── agents/                     # [권장] 이 스킬 전용 에이전트
    │   ├── main-agent.md           # 주 에이전트 프롬프트
    │   ├── helper-agent.md         # 보조 에이전트 (선택)
    │   └── README.md               # 에이전트 사용법
    │
    ├── commands/                   # [권장] 이 스킬 전용 커맨드
    │   ├── main-command.md         # 주 커맨드 정의
    │   └── sub-commands/           # 하위 커맨드 (선택)
    │       └── {sub}.md
    │
    ├── hooks/                      # [선택] 이 스킬 전용 훅
    │   ├── user-prompt-submit.sh   # 프롬프트 제출 시
    │   ├── pre-tool-use.mjs        # 도구 실행 전
    │   ├── post-tool-use.mjs       # 도구 실행 후
    │   └── stop.sh                 # 중단 시도 시
    │
    ├── scripts/                    # [선택] 빌드/설치/유틸리티 스크립트
    │   ├── install.sh              # 설치 스크립트
    │   ├── uninstall.sh            # 제거 스크립트
    │   ├── build.mjs               # 빌드 스크립트
    │   └── utils/                  # 유틸리티 스크립트
    │       └── {util}.sh
    │
    ├── src/                        # [선택] 소스 코드 (TypeScript/Python)
    │   ├── index.ts                # 진입점
    │   ├── types.ts                # 타입 정의
    │   ├── core/                   # 핵심 로직
    │   │   └── {module}.ts
    │   ├── utils/                  # 유틸리티
    │   │   └── {util}.ts
    │   └── templates/              # 출력 템플릿
    │       └── {template}.hbs
    │
    ├── mcp/                        # [선택] MCP 서버 (Model Context Protocol)
    │   ├── server.ts               # MCP 서버 구현
    │   ├── tools/                  # MCP 도구 정의
    │   │   └── {tool}.ts
    │   └── resources/              # MCP 리소스
    │       └── {resource}.ts
    │
    ├── docs/                       # [권장] 문서
    │   ├── README.md               # 스킬 사용법 (메인 문서)
    │   ├── API.md                  # API 참조 (있는 경우)
    │   ├── ARCHITECTURE.md         # 아키텍처 설명 (복잡한 스킬)
    │   └── CHANGELOG.md            # 변경 로그
    │
    ├── examples/                   # [권장] 예시
    │   ├── basic/                  # 기본 사용 예시
    │   │   ├── input.md            # 입력 예시
    │   │   └── output/             # 출력 예시
    │   └── advanced/               # 고급 사용 예시
    │       └── ...
    │
    ├── tests/                      # [권장] 테스트
    │   ├── unit/                   # 단위 테스트
    │   │   └── {module}.test.ts
    │   ├── integration/            # 통합 테스트
    │   │   └── {flow}.test.ts
    │   └── fixtures/               # 테스트 데이터
    │       └── {fixture}.json
    │
    └── .state/                     # [자동생성] 런타임 상태 (gitignore)
        ├── sessions.json           # 세션 데이터
        ├── cache/                  # 캐시
        └── logs/                   # 로그
```

### 파일별 역할 테이블

| 파일/폴더 | 필수 | 역할 | 생성 시점 |
|-----------|------|------|----------|
| `SKILL.md` | ✅ | 스킬 핵심 정의 (트리거, 워크플로우) | Phase 2 |
| `REQUIREMENTS.md` | ✅ | 요구사항 정의서 | Phase 1 |
| `DEPENDENCIES.md` | ✅ | 의존성 그래프, 연쇄 업데이트 | Phase 2 |
| `agents/` | 📋 | 전용 에이전트 프롬프트 | Phase 3 |
| `commands/` | 📋 | 슬래시 커맨드 정의 | Phase 3 |
| `hooks/` | ⚪ | 이벤트 훅 스크립트 | Phase 3 |
| `scripts/` | ⚪ | 빌드/설치 스크립트 | Phase 3 |
| `src/` | ⚪ | 소스 코드 | Phase 3 |
| `mcp/` | ⚪ | MCP 서버 | Phase 3 |
| `docs/` | 📋 | 문서 | Phase 5 |
| `examples/` | 📋 | 사용 예시 | Phase 5 |
| `tests/` | 📋 | 테스트 | Phase 4 |
| `.state/` | ⚪ | 런타임 상태 (자동) | 런타임 |

**범례**: ✅ 필수, 📋 권장, ⚪ 선택

### 상세 가이드 참조

각 폴더별 상세 작성 가이드, 템플릿, 예시는 `docs/skill-architect/` 폴더를 참조하세요:

| 폴더/주제 | 상세 가이드 | 내용 |
|----------|------------|------|
| **워크플로우** | [`workflow.md`](./skill-architect/workflow.md) | 5단계 개발 프로세스, 단계별 출력 형식, 상태 전이 |
| `requirements/` | [`requirements.md`](./skill-architect/requirements.md) | 인터뷰 프로세스, 요구사항 템플릿, 버전 관리, 승인 절차 |
| `changelog/` | [`changelog.md`](./skill-architect/changelog.md) | 자동 업데이트 규칙, Keep a Changelog 형식, 릴리스 프로세스 |
| `agents/` | [`agents.md`](./skill-architect/agents.md) | 에이전트 프롬프트 작성법, XML 태그 구조, 모델 선택, 완전한 템플릿 |
| `commands/` | [`commands.md`](./skill-architect/commands.md) | 커맨드 유형별 작성법, 옵션 처리, 워크플로우 설계, 예시 |
| `hooks/` | [`hooks.md`](./skill-architect/hooks.md) | 이벤트 타입별 훅 작성법, Bash/Node.js 템플릿, 상태 관리 |
| `src/` | [`src.md`](./skill-architect/src.md) | TypeScript/Python 패턴, 빌드 설정, 테스트 작성법 |
| `mcp/` | [`mcp.md`](./skill-architect/mcp.md) | MCP 서버 구현, 도구/리소스 정의, Claude Code 연동 |

**완전한 예시**: [`docs/skill-architect/examples/`](./skill-architect/examples/) - proposal 스킬 전체 구현 (requirements, changelog, skill 폴더 포함)

---

## REQUIREMENTS TEMPLATE

### REQUIREMENTS.md 복사용 템플릿

```markdown
# {Skill Name} - 요구사항 정의서

## 메타데이터

| 항목 | 값 |
|------|-----|
| **스킬 ID** | {skill-id} |
| **버전** | 1.0.0 |
| **상태** | Draft / Review / Approved |
| **작성일** | YYYY-MM-DD |
| **최종 수정일** | YYYY-MM-DD |
| **작성자** | Claude Code |

---

## 1. 개요

### 1.1 목적

**이 스킬이 해결하는 문제:**
[문제 설명 - 사용자가 현재 겪고 있는 어려움]

**이 스킬이 제공하는 해결책:**
[해결책 설명 - 이 스킬이 어떻게 문제를 해결하는지]

**핵심 가치:**
- [가치 1]
- [가치 2]
- [가치 3]

### 1.2 범위

**포함 (In Scope):**
| ID | 기능 | 설명 |
|----|------|------|
| S-001 | [기능1] | [설명] |
| S-002 | [기능2] | [설명] |
| S-003 | [기능3] | [설명] |

**제외 (Out of Scope):**
| ID | 기능 | 제외 사유 |
|----|------|----------|
| X-001 | [기능1] | [사유] |
| X-002 | [기능2] | [사유] |

### 1.3 대상 사용자

| 페르소나 | 기술 수준 | 사용 목적 | 빈도 |
|----------|----------|----------|------|
| [페르소나1] | 초급/중급/고급 | [목적] | 일간/주간/월간 |
| [페르소나2] | 초급/중급/고급 | [목적] | 일간/주간/월간 |

### 1.4 성공 기준

| ID | 기준 | 측정 방법 | 목표값 |
|----|------|----------|--------|
| SC-001 | [기준1] | [방법] | [값] |
| SC-002 | [기준2] | [방법] | [값] |

---

## 2. 기능 요구사항

### 2.1 핵심 기능

| ID | 기능 | 설명 | 우선순위 | 상태 |
|----|------|------|----------|------|
| FR-001 | [기능명] | [상세 설명] | P0 (필수) | 미구현 |
| FR-002 | [기능명] | [상세 설명] | P1 (높음) | 미구현 |
| FR-003 | [기능명] | [상세 설명] | P2 (중간) | 미구현 |
| FR-004 | [기능명] | [상세 설명] | P3 (낮음) | 미구현 |

**우선순위 정의:**
- P0 (필수): 없으면 스킬이 작동하지 않음
- P1 (높음): 핵심 사용 사례에 필요
- P2 (중간): 사용성 향상
- P3 (낮음): nice-to-have

### 2.2 입력 명세

**입력 채널:**
| 채널 | 형식 | 예시 |
|------|------|------|
| 사용자 프롬프트 | 자연어 텍스트 | "제안서 작성해줘" |
| 파일 업로드 | [형식 목록] | .docx, .pdf, .xlsx |
| URL | [URL 패턴] | https://... |
| 이전 출력물 | [형식] | .omc/outputs/{skill}/ |

**입력 검증 규칙:**
```
1. [규칙1]: [설명]
2. [규칙2]: [설명]
3. [규칙3]: [설명]
```

**입력 예시:**
```
[실제 입력 예시]
```

### 2.3 출력 명세

**출력 형식:**
| 형식 | 확장자 | 라이브러리 | 용도 |
|------|--------|-----------|------|
| Markdown | .md | - | 기본 출력, 미리보기 |
| Word | .docx | python-docx | 공식 문서 |
| PowerPoint | .pptx | python-pptx | 발표자료 |
| PDF | .pdf | weasyprint/reportlab | 최종 배포용 |
| JSON | .json | - | 데이터 구조 |

**출력 위치:**
```
.omc/outputs/{skill-name}/
├── {timestamp}/
│   ├── output.md           # Markdown 원본
│   ├── output.docx         # Word 변환본
│   └── metadata.json       # 메타데이터
```

**출력 예시:**
```
[실제 출력 예시 또는 examples/ 참조]
```

### 2.4 기능 상세

#### FR-001: [기능명]

**설명:**
[상세 기능 설명]

**선행 조건:**
- [조건1]
- [조건2]

**정상 흐름:**
1. [단계1]
2. [단계2]
3. [단계3]

**대안 흐름:**
- A1: [대안 상황] → [대안 처리]
- A2: [대안 상황] → [대안 처리]

**예외 흐름:**
- E1: [예외 상황] → [예외 처리]
- E2: [예외 상황] → [예외 처리]

**후행 조건:**
- [결과1]
- [결과2]

---

## 3. 비기능 요구사항

### 3.1 성능

| 항목 | 목표값 | 측정 방법 |
|------|--------|----------|
| 응답 시간 (단순) | < 30초 | 첫 출력까지 |
| 응답 시간 (복잡) | < 2분 | 전체 완료까지 |
| 토큰 사용량 (단순) | < 10K | 입력+출력 합계 |
| 토큰 사용량 (복잡) | < 50K | 입력+출력 합계 |

### 3.2 호환성

**Claude 모델:**
| 계층 | 모델 | 용도 |
|------|------|------|
| LOW | Haiku | 단순 변환, 포맷팅 |
| MEDIUM | Sonnet | 일반 생성, 분석 |
| HIGH | Opus | 복잡한 추론, 창의적 작업 |

**의존성:**
| 패키지 | 버전 | 용도 | 필수 여부 |
|--------|------|------|----------|
| [패키지1] | ^x.y.z | [용도] | 필수/선택 |
| [패키지2] | ^x.y.z | [용도] | 필수/선택 |

**환경:**
- Node.js: >= 18.0.0
- Python: >= 3.9 (문서 생성 시)
- OS: Linux, macOS, Windows (WSL)

### 3.3 보안

| 항목 | 요구사항 |
|------|----------|
| 민감 데이터 | [처리 방법] |
| 파일 접근 | [범위 제한] |
| 외부 API | [인증 방식] |

### 3.4 유지보수성

| 항목 | 요구사항 |
|------|----------|
| 코드 스타일 | ESLint + Prettier |
| 테스트 커버리지 | >= 70% |
| 문서화 | JSDoc/TSDoc |

---

## 4. 워크플로우

### 4.1 전체 흐름

```
┌──────────────────────────────────────────────────────────────┐
│                      SKILL WORKFLOW                           │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  START                                                        │
│    │                                                          │
│    ▼                                                          │
│  ┌─────────────────┐                                         │
│  │ Phase 1: 입력  │ ← 사용자 프롬프트/파일                    │
│  └────────┬────────┘                                         │
│           │                                                   │
│           ▼                                                   │
│  ┌─────────────────┐                                         │
│  │ Phase 2: 분석  │ ← 요구사항 파악, 컨텍스트 수집           │
│  └────────┬────────┘                                         │
│           │                                                   │
│           ▼                                                   │
│  ┌─────────────────┐     ┌──────────────┐                    │
│  │ Phase 3: 처리  │ ──▶ │ 에이전트 위임 │ (필요시)           │
│  └────────┬────────┘     └──────────────┘                    │
│           │                                                   │
│           ▼                                                   │
│  ┌─────────────────┐                                         │
│  │ Phase 4: 검증  │ ← 품질 체크, 테스트                      │
│  └────────┬────────┘                                         │
│           │                                                   │
│           ▼                                                   │
│  ┌─────────────────┐                                         │
│  │ Phase 5: 출력  │ ← 결과물 생성, 저장                      │
│  └────────┬────────┘                                         │
│           │                                                   │
│           ▼                                                   │
│  END                                                          │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

### 4.2 단계별 상세

#### Phase 1: 입력 수집
**설명:** [이 단계에서 수행하는 작업]

**입력:**
- [입력1]
- [입력2]

**출력:**
- [출력1]
- [출력2]

**담당:** 훅 (user-prompt-submit) / 메인 에이전트

#### Phase 2: 분석
[동일 구조로 작성]

#### Phase 3: 처리
[동일 구조로 작성]

#### Phase 4: 검증
[동일 구조로 작성]

#### Phase 5: 출력
[동일 구조로 작성]

### 4.3 예외 처리

| 예외 상황 | 감지 방법 | 처리 방법 | 복구 전략 |
|----------|----------|----------|----------|
| [예외1] | [감지] | [처리] | [복구] |
| [예외2] | [감지] | [처리] | [복구] |
| [예외3] | [감지] | [처리] | [복구] |

### 4.4 상태 관리

**세션 상태 (필요시):**
```json
{
  "sessionId": "uuid",
  "phase": "analysis",
  "startedAt": "ISO8601",
  "inputs": { ... },
  "intermediateResults": { ... },
  "errors": []
}
```

**저장 위치:** `.state/sessions.json`

---

## 5. 인터페이스

### 5.1 트리거

**자동 트리거 (learner 훅):**
| 키워드 | 매칭 모드 | 우선순위 |
|--------|----------|----------|
| [키워드1] | exact | 10 |
| [키워드2] | exact | 10 |
| [키워드3] | fuzzy | 5 |

**명시적 커맨드:**
```
/oh-my-claudecode:{skill-name} [options]
```

**별칭:**
```
/{alias1}, /{alias2}
```

### 5.2 에이전트 연동

**위임 대상:**
| 에이전트 | 계층 | 용도 | 호출 조건 |
|----------|------|------|----------|
| executor | MEDIUM | 코드 생성/수정 | src/ 파일 작업 시 |
| writer | LOW | 문서 생성 | docs/ 작업 시 |
| researcher | MEDIUM | 정보 조사 | 외부 정보 필요 시 |

**호출 패턴:**
```typescript
// 기본 호출
Task({
  subagent_type: 'executor',
  model: 'sonnet',
  prompt: `
    TASK: [작업 설명]

    CONTEXT:
    - [컨텍스트1]
    - [컨텍스트2]

    FILES:
    - [파일1]: [역할]
    - [파일2]: [역할]

    EXPECTED OUTPUT:
    - [출력1]
    - [출력2]

    CONSTRAINTS:
    - [제약1]
    - [제약2]
  `
})
```

### 5.3 훅 연동

| 훅 이벤트 | 스크립트 | 역할 |
|----------|----------|------|
| UserPromptSubmit | hooks/user-prompt-submit.sh | 트리거 감지, 컨텍스트 주입 |
| PreToolUse | hooks/pre-tool-use.mjs | 입력 검증, 경고 |
| PostToolUse | hooks/post-tool-use.mjs | 결과 처리, 상태 업데이트 |
| Stop | hooks/stop.sh | 미완료 방지 |

---

## 6. 테스트 케이스

### 6.1 단위 테스트

| ID | 모듈 | 테스트 케이스 | 입력 | 예상 출력 | 상태 |
|----|------|--------------|------|----------|------|
| UT-001 | [모듈] | [케이스] | [입력] | [출력] | ⬜ |
| UT-002 | [모듈] | [케이스] | [입력] | [출력] | ⬜ |

### 6.2 통합 테스트

| ID | 시나리오 | 선행 조건 | 단계 | 예상 결과 | 상태 |
|----|----------|----------|------|----------|------|
| IT-001 | [시나리오] | [조건] | [단계] | [결과] | ⬜ |
| IT-002 | [시나리오] | [조건] | [단계] | [결과] | ⬜ |

### 6.3 E2E 테스트

| ID | 사용자 스토리 | 입력 | 예상 출력 | 검증 방법 | 상태 |
|----|--------------|------|----------|----------|------|
| E2E-001 | [스토리] | [입력] | [출력] | [방법] | ⬜ |
| E2E-002 | [스토리] | [입력] | [출력] | [방법] | ⬜ |

**상태 범례:** ⬜ 미테스트, ✅ 통과, ❌ 실패, 🔄 진행중

---

## 7. 변경 이력

| 버전 | 날짜 | 변경 내용 | 작성자 | 검토자 |
|------|------|----------|--------|--------|
| 1.0.0 | YYYY-MM-DD | 초기 작성 | Claude | - |
| | | | | |

---

## 8. 승인

| 역할 | 이름 | 서명/확인 | 날짜 |
|------|------|----------|------|
| 요청자 | | | |
| 검토자 | | | |
| 승인자 | | | |
```

---

## 5-PHASE WORKFLOW

### 스킬 개발 5단계 프로세스

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    SKILL DEVELOPMENT WORKFLOW (5 PHASES)                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ╔═══════════════════════════════════════════════════════════════════╗  │
│  ║  PHASE 1: INTERVIEW (요구사항 수집)                     [1-2시간] ║  │
│  ╠═══════════════════════════════════════════════════════════════════╣  │
│  ║                                                                    ║  │
│  ║  목표: 사용자 요구사항을 완전히 이해                               ║  │
│  ║                                                                    ║  │
│  ║  활동:                                                             ║  │
│  ║  ├─ 27개 인터뷰 질문 순차 진행                                    ║  │
│  ║  ├─ 응답 기반 요구사항 도출                                       ║  │
│  ║  └─ REQUIREMENTS.md 초안 작성                                     ║  │
│  ║                                                                    ║  │
│  ║  산출물:                                                           ║  │
│  ║  └─ REQUIREMENTS.md (Draft)                                       ║  │
│  ║                                                                    ║  │
│  ║  완료 조건:                                                        ║  │
│  ║  ├─ 모든 필수 질문 응답 완료                                      ║  │
│  ║  ├─ 범위(In/Out Scope) 명확                                       ║  │
│  ║  └─ 사용자 승인                                                   ║  │
│  ║                                                                    ║  │
│  ╚═══════════════════════════════════════════════════════════════════╝  │
│                               │                                          │
│                               ▼                                          │
│  ╔═══════════════════════════════════════════════════════════════════╗  │
│  ║  PHASE 2: DESIGN (설계)                                 [2-4시간] ║  │
│  ╠═══════════════════════════════════════════════════════════════════╣  │
│  ║                                                                    ║  │
│  ║  목표: 스킬 아키텍처 설계                                          ║  │
│  ║                                                                    ║  │
│  ║  활동:                                                             ║  │
│  ║  ├─ 폴더 구조 생성 (apps/{skill-name}/)                           ║  │
│  ║  ├─ SKILL.md 초안 작성                                            ║  │
│  ║  ├─ 에이전트 역할 정의                                            ║  │
│  ║  ├─ 훅 이벤트 매핑                                                ║  │
│  ║  └─ DEPENDENCIES.md 작성                                          ║  │
│  ║                                                                    ║  │
│  ║  산출물:                                                           ║  │
│  ║  ├─ SKILL.md (Draft)                                              ║  │
│  ║  ├─ DEPENDENCIES.md                                               ║  │
│  ║  └─ 폴더 구조 (빈 디렉토리)                                       ║  │
│  ║                                                                    ║  │
│  ║  완료 조건:                                                        ║  │
│  ║  ├─ 모든 필수 폴더 생성                                           ║  │
│  ║  ├─ 의존성 그래프 완성                                            ║  │
│  ║  └─ 설계 검토 완료                                                ║  │
│  ║                                                                    ║  │
│  ╚═══════════════════════════════════════════════════════════════════╝  │
│                               │                                          │
│                               ▼                                          │
│  ╔═══════════════════════════════════════════════════════════════════╗  │
│  ║  PHASE 3: IMPLEMENT (구현)                              [4-8시간] ║  │
│  ╠═══════════════════════════════════════════════════════════════════╣  │
│  ║                                                                    ║  │
│  ║  목표: 모든 구성 요소 구현                                         ║  │
│  ║                                                                    ║  │
│  ║  활동:                                                             ║  │
│  ║  ├─ 에이전트 프롬프트 작성 (agents/*.md)                          ║  │
│  ║  ├─ 커맨드 정의 작성 (commands/*.md)                              ║  │
│  ║  ├─ 훅 스크립트 작성 (hooks/*.sh|mjs)                             ║  │
│  ║  ├─ 소스 코드 작성 (src/)                                         ║  │
│  ║  ├─ MCP 서버 구현 (mcp/) - 선택                                   ║  │
│  ║  └─ 설치 스크립트 작성 (scripts/)                                 ║  │
│  ║                                                                    ║  │
│  ║  산출물:                                                           ║  │
│  ║  ├─ agents/*.md                                                   ║  │
│  ║  ├─ commands/*.md                                                 ║  │
│  ║  ├─ hooks/*.sh|mjs                                                ║  │
│  ║  ├─ src/**                                                        ║  │
│  ║  └─ scripts/*                                                     ║  │
│  ║                                                                    ║  │
│  ║  완료 조건:                                                        ║  │
│  ║  ├─ 모든 필수 파일 작성                                           ║  │
│  ║  ├─ 린트/타입체크 통과                                            ║  │
│  ║  └─ 훅 실행 권한 설정                                             ║  │
│  ║                                                                    ║  │
│  ╚═══════════════════════════════════════════════════════════════════╝  │
│                               │                                          │
│                               ▼                                          │
│  ╔═══════════════════════════════════════════════════════════════════╗  │
│  ║  PHASE 4: VALIDATE (검증)                               [2-4시간] ║  │
│  ╠═══════════════════════════════════════════════════════════════════╣  │
│  ║                                                                    ║  │
│  ║  목표: 품질 보증 및 버그 수정                                      ║  │
│  ║                                                                    ║  │
│  ║  활동:                                                             ║  │
│  ║  ├─ Quality Checklist 확인                                        ║  │
│  ║  ├─ 단위 테스트 실행                                              ║  │
│  ║  ├─ 통합 테스트 실행                                              ║  │
│  ║  ├─ E2E 테스트 실행                                               ║  │
│  ║  ├─ 의존성 검증 (순환 참조 등)                                    ║  │
│  ║  └─ 버그 수정                                                     ║  │
│  ║                                                                    ║  │
│  ║  산출물:                                                           ║  │
│  ║  ├─ tests/**                                                      ║  │
│  ║  ├─ 테스트 결과 리포트                                            ║  │
│  ║  └─ 버그 수정 커밋                                                ║  │
│  ║                                                                    ║  │
│  ║  완료 조건:                                                        ║  │
│  ║  ├─ Quality Checklist 100% 통과                                   ║  │
│  ║  ├─ 테스트 커버리지 >= 70%                                        ║  │
│  ║  └─ Critical 버그 0개                                             ║  │
│  ║                                                                    ║  │
│  ╚═══════════════════════════════════════════════════════════════════╝  │
│                               │                                          │
│                               ▼                                          │
│  ╔═══════════════════════════════════════════════════════════════════╗  │
│  ║  PHASE 5: DOCUMENT (문서화)                             [1-2시간] ║  │
│  ╠═══════════════════════════════════════════════════════════════════╣  │
│  ║                                                                    ║  │
│  ║  목표: 사용자/개발자 문서 완성                                     ║  │
│  ║                                                                    ║  │
│  ║  활동:                                                             ║  │
│  ║  ├─ docs/README.md 작성                                           ║  │
│  ║  ├─ docs/API.md 작성 (해당 시)                                    ║  │
│  ║  ├─ examples/ 샘플 추가                                           ║  │
│  ║  ├─ REQUIREMENTS.md 최종화                                        ║  │
│  ║  ├─ SKILL.md 최종화                                               ║  │
│  ║  └─ apps/INDEX.md 업데이트                                        ║  │
│  ║                                                                    ║  │
│  ║  산출물:                                                           ║  │
│  ║  ├─ docs/README.md                                                ║  │
│  ║  ├─ docs/API.md                                                   ║  │
│  ║  ├─ examples/**                                                   ║  │
│  ║  └─ INDEX.md (업데이트)                                           ║  │
│  ║                                                                    ║  │
│  ║  완료 조건:                                                        ║  │
│  ║  ├─ README.md 설치/사용법 완비                                    ║  │
│  ║  ├─ 최소 1개 예시 포함                                            ║  │
│  ║  └─ INDEX.md에 등록                                               ║  │
│  ║                                                                    ║  │
│  ╚═══════════════════════════════════════════════════════════════════╝  │
│                               │                                          │
│                               ▼                                          │
│                          ┌────────┐                                      │
│                          │ 완료!  │                                      │
│                          └────────┘                                      │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### Phase 전환 체크리스트

| Phase | 다음 Phase로 전환 조건 |
|-------|----------------------|
| 1→2 | REQUIREMENTS.md Draft 완성, 사용자 승인 |
| 2→3 | 폴더 구조 생성, DEPENDENCIES.md 완성, 설계 검토 |
| 3→4 | 모든 필수 파일 작성, 린트/타입체크 통과 |
| 4→5 | Quality Checklist 통과, 테스트 통과 |
| 5→완료 | 문서 완성, INDEX.md 등록 |

---

## INTERVIEW QUESTIONS

### 27개 인터뷰 질문 (5단계)

> **중요**: 한 번에 하나의 질문만 진행합니다. 응답을 받은 후 다음 질문으로 넘어갑니다.

#### Phase 1: 목적 (Purpose) - 5 questions

| # | 질문 | 목적 | 좋은 응답 예시 |
|---|------|------|---------------|
| 1 | "이 스킬의 핵심 목적은 무엇인가요?" | 스킬의 존재 이유 파악 | "R&D 프로젝트 제안서를 자동으로 생성하고 싶습니다" |
| 2 | "어떤 문제를 해결하려 하나요?" | 해결해야 할 Pain Point | "제안서 작성에 3일씩 걸리는데 반복 작업이 많습니다" |
| 3 | "이 스킬 없이는 어떻게 작업하고 있나요?" | 현재 워크플로우 이해 | "매번 이전 제안서를 복사해서 수정하고 있습니다" |
| 4 | "성공 기준은 무엇인가요?" | 측정 가능한 목표 설정 | "제안서 작성 시간을 1일 이내로 줄이고 싶습니다" |
| 5 | "이 스킬을 한 문장으로 설명하면?" | 핵심 가치 명확화 | "R&D 프로젝트 제안서를 템플릿 기반으로 자동 생성하는 스킬" |

#### Phase 2: 범위 (Scope) - 6 questions

| # | 질문 | 목적 | 좋은 응답 예시 |
|---|------|------|---------------|
| 6 | "꼭 포함해야 할 핵심 기능 3가지는?" | 필수 기능 정의 | "1. 템플릿 선택 2. 자동 채우기 3. Word 출력" |
| 7 | "명확히 제외할 기능은?" | 범위 제한 | "예산 자동 계산, 협업 기능은 제외" |
| 8 | "입력 데이터 형식은? (텍스트/파일/URL)" | 입력 채널 정의 | "주로 텍스트 프롬프트, 가끔 기존 문서 참조" |
| 9 | "출력 형식은? (MD/DOCX/PPTX/코드)" | 출력 형식 정의 | "기본은 Markdown, 최종본은 DOCX" |
| 10 | "예외 상황은 어떻게 처리할까요?" | 에러 처리 전략 | "정보 부족 시 사용자에게 추가 질문" |
| 11 | "이 스킬이 의존하는 외부 도구/서비스는?" | 의존성 파악 | "python-docx 라이브러리, 내부 템플릿 DB" |

#### Phase 3: 사용자 (Users) - 5 questions

| # | 질문 | 목적 | 좋은 응답 예시 |
|---|------|------|---------------|
| 12 | "주 사용자는 누구인가요?" | 타겟 페르소나 정의 | "R&D 기획팀 담당자, PM" |
| 13 | "사용자의 기술 수준은?" | 복잡도 조절 기준 | "중급 - 기본적인 문서 작성 가능, 코딩은 어려움" |
| 14 | "어떤 상황에서 이 스킬을 호출하나요?" | 사용 컨텍스트 | "새 프로젝트 착수 시, 분기별 제안서 작성 시" |
| 15 | "사용 빈도는? (매일/주간/월간)" | 사용량 예측 | "월 2-3회 정도" |
| 16 | "사용자 피드백 루프가 필요한가요?" | 상호작용 수준 | "네, 초안 검토 후 수정 요청 가능해야 합니다" |

#### Phase 4: 워크플로우 (Workflow) - 6 questions

| # | 질문 | 목적 | 좋은 응답 예시 |
|---|------|------|---------------|
| 17 | "작업의 주요 단계를 순서대로 설명해주세요" | 워크플로우 매핑 | "1. 프로젝트 정보 입력 2. 템플릿 선택 3. 초안 생성 4. 검토/수정 5. 최종 출력" |
| 18 | "자동화해야 할 부분은?" | 자동화 범위 | "정보 채우기, 포맷팅, Word 변환" |
| 19 | "사용자 개입이 필요한 시점은?" | 수동 개입 포인트 | "템플릿 선택, 초안 검토, 최종 승인" |
| 20 | "다른 스킬/에이전트와 연동이 필요한가요?" | 통합 요구사항 | "researcher로 시장 조사, writer로 문서 정리" |
| 21 | "상태를 저장해야 하나요? (세션 유지)" | 상태 관리 필요성 | "네, 수정 이력 추적 필요" |
| 22 | "병렬 처리가 필요한 작업이 있나요?" | 성능 최적화 | "여러 섹션을 동시에 생성하면 좋겠습니다" |

#### Phase 5: 품질 (Quality) - 5 questions

| # | 질문 | 목적 | 좋은 응답 예시 |
|---|------|------|---------------|
| 23 | "품질 기준은 무엇인가요?" | 품질 지표 정의 | "문법 오류 없음, 일관된 어조, 완성도 높은 구조" |
| 24 | "테스트는 어떻게 할 건가요?" | 검증 전략 | "샘플 프로젝트로 제안서 생성 후 실무자 검토" |
| 25 | "예상되는 실패 시나리오는?" | 리스크 파악 | "정보 부족, 템플릿 불일치, 포맷 오류" |
| 26 | "성능 요구사항이 있나요? (속도/토큰)" | 성능 제약 | "5분 이내 초안 생성, 토큰 비용 $1 이하" |
| 27 | "유지보수 계획은?" | 장기 관리 | "분기별 템플릿 업데이트, 피드백 기반 개선" |

### 인터뷰 진행 가이드

```
┌─────────────────────────────────────────────────────────────────┐
│                    INTERVIEW PROTOCOL                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. 한 번에 하나의 질문만                                        │
│     ├─ ❌ "목적이 뭐고 범위는 뭐고 사용자는 누구에요?"            │
│     └─ ✅ "이 스킬의 핵심 목적은 무엇인가요?"                    │
│                                                                  │
│  2. 응답 확인 후 다음 질문                                       │
│     ├─ 응답이 불명확하면 후속 질문                               │
│     └─ "좀 더 구체적으로 말씀해주시겠어요?"                      │
│                                                                  │
│  3. 필수 vs 선택 질문 구분                                       │
│     ├─ 필수 (1-17): 반드시 답변 필요                            │
│     └─ 선택 (18-27): 상황에 따라 스킵 가능                      │
│                                                                  │
│  4. 응답 기록                                                    │
│     ├─ 각 응답을 REQUIREMENTS.md에 반영                         │
│     └─ 불명확한 부분 표시 ([TBD], [확인필요])                   │
│                                                                  │
│  5. 인터뷰 종료 조건                                             │
│     ├─ 모든 필수 질문 완료                                      │
│     ├─ 범위(In/Out Scope) 명확                                  │
│     └─ 사용자 "진행해주세요" 승인                               │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## QUALITY CHECKLIST

### 스킬 품질 검증 체크리스트

#### 1. 필수 파일 검증 (MUST)

```markdown
## 필수 파일 체크리스트

### 핵심 파일
- [ ] `SKILL.md` 존재
  - [ ] YAML frontmatter 유효 (name, description 포함)
  - [ ] 트리거 키워드 정의
  - [ ] 워크플로우 섹션 포함
  - [ ] 품질 기준 섹션 포함

- [ ] `REQUIREMENTS.md` 존재
  - [ ] 메타데이터 섹션 완성
  - [ ] 개요 섹션 (목적, 범위, 사용자)
  - [ ] 기능 요구사항 섹션
  - [ ] 비기능 요구사항 섹션
  - [ ] 워크플로우 섹션
  - [ ] 인터페이스 섹션
  - [ ] 테스트 케이스 섹션

- [ ] `DEPENDENCIES.md` 존재
  - [ ] 파일 의존성 그래프
  - [ ] 연쇄 업데이트 규칙

- [ ] `docs/README.md` 존재
  - [ ] 설치 방법
  - [ ] 사용법 (기본/고급)
  - [ ] 예시
```

#### 2. 구조 검증 (STRUCTURE)

```markdown
## 구조 체크리스트

### 폴더 구조
- [ ] 표준 폴더 구조 준수
  - [ ] agents/ (에이전트 있는 경우)
  - [ ] commands/ (커맨드 있는 경우)
  - [ ] hooks/ (훅 있는 경우)
  - [ ] src/ (코드 있는 경우)
  - [ ] docs/
  - [ ] examples/

### 에이전트 파일 (agents/*.md)
- [ ] YAML frontmatter
  - [ ] name: 필수
  - [ ] description: 필수
  - [ ] model: sonnet | opus | haiku
  - [ ] tools: 사용할 도구 목록
- [ ] XML 태그 구조
  - [ ] <Role>: 역할 정의
  - [ ] <Critical_Constraints>: 제약 사항
  - [ ] <Verification>: 검증 절차

### 커맨드 파일 (commands/*.md)
- [ ] YAML frontmatter
  - [ ] description: 필수
  - [ ] aliases: 선택 (배열)
- [ ] 본문 섹션
  - [ ] When Activated
  - [ ] Workflow 또는 Steps
  - [ ] Verification Checklist

### 훅 스크립트 (hooks/*.sh|mjs)
- [ ] 실행 권한 (chmod +x)
- [ ] stdin에서 JSON 읽기
- [ ] stdout으로 JSON 출력
  - [ ] continue: boolean
  - [ ] message?: string
```

#### 3. 기능 검증 (FUNCTION)

```markdown
## 기능 체크리스트

### 트리거 매칭
- [ ] 정의된 키워드로 스킬 활성화 테스트
- [ ] fuzzy 매칭 (설정된 경우) 테스트
- [ ] 중복 트리거 충돌 없음

### 입력 → 출력 변환
- [ ] 정상 입력 → 정상 출력
- [ ] 빈 입력 → 적절한 안내
- [ ] 잘못된 입력 → 에러 메시지

### 에이전트 위임
- [ ] Task() 호출 시 model 파라미터 명시
- [ ] 위임된 에이전트 정상 실행
- [ ] 결과 수집 및 검증

### 훅 동작
- [ ] UserPromptSubmit 훅 정상 동작
- [ ] PreToolUse 훅 검증 동작
- [ ] PostToolUse 훅 후처리 동작
- [ ] Stop 훅 지속 모드 동작
```

#### 4. 의존성 검증 (DEPENDENCY)

```markdown
## 의존성 체크리스트

### 내부 의존성
- [ ] DEPENDENCIES.md 그래프 정확
- [ ] 순환 의존성 없음
- [ ] 누락된 의존성 없음

### 외부 의존성
- [ ] package.json/requirements.txt 명시
- [ ] 버전 범위 적절
- [ ] 라이선스 호환

### 연쇄 업데이트
- [ ] SKILL.md 수정 → agents/, commands/ 검토
- [ ] agents/*.md 수정 → hooks/ 검토
- [ ] hooks/ 수정 → src/ 검토
- [ ] src/ 수정 → tests 재실행
```

#### 5. 문서 검증 (DOC)

```markdown
## 문서 체크리스트

### README.md
- [ ] 개요 (한 줄 설명)
- [ ] 설치 방법 (단계별)
- [ ] 빠른 시작 (Quick Start)
- [ ] 사용법 (기본)
- [ ] 사용법 (고급)
- [ ] 설정 옵션
- [ ] 트러블슈팅
- [ ] FAQ

### examples/
- [ ] 최소 1개 기본 예시
- [ ] 입력 파일/텍스트
- [ ] 예상 출력물

### API.md (해당 시)
- [ ] 함수/클래스 목록
- [ ] 파라미터 설명
- [ ] 반환값 설명
- [ ] 사용 예시
```

#### 6. 테스트 검증 (TEST)

```markdown
## 테스트 체크리스트

### 단위 테스트
- [ ] 각 모듈별 테스트 존재
- [ ] 경계값 테스트
- [ ] 에러 케이스 테스트

### 통합 테스트
- [ ] 에이전트 연동 테스트
- [ ] 훅 체인 테스트
- [ ] 상태 관리 테스트

### E2E 테스트
- [ ] 전체 워크플로우 테스트
- [ ] 실제 사용 시나리오

### 커버리지
- [ ] 라인 커버리지 >= 70%
- [ ] 브랜치 커버리지 >= 60%
```

### 품질 등급

| 등급 | 조건 | 설명 |
|------|------|------|
| **A (Production Ready)** | 모든 필수 + 90% 권장 통과 | 실무 사용 가능 |
| **B (Beta)** | 모든 필수 + 70% 권장 통과 | 테스트 사용 가능 |
| **C (Alpha)** | 모든 필수 통과 | 개발 중, 기능 동작 |
| **D (Draft)** | 일부 필수 미통과 | 초기 개발 단계 |

---

## DEPENDENCY TRACKING

### DEPENDENCIES.md 템플릿

```markdown
# {Skill Name} - 의존성 그래프

## 개요

이 문서는 스킬 내부 파일 간의 의존성과 연쇄 업데이트 규칙을 정의합니다.

---

## 파일 의존성 그래프

### 시각적 그래프 (Mermaid)

```mermaid
graph TD
    subgraph Core[핵심 파일]
        SKILL[SKILL.md]
        REQ[REQUIREMENTS.md]
        DEP[DEPENDENCIES.md]
    end

    subgraph Agents[에이전트]
        A1[agents/main-agent.md]
        A2[agents/helper-agent.md]
    end

    subgraph Commands[커맨드]
        C1[commands/main-command.md]
    end

    subgraph Hooks[훅]
        H1[hooks/user-prompt-submit.sh]
        H2[hooks/pre-tool-use.mjs]
        H3[hooks/post-tool-use.mjs]
    end

    subgraph Source[소스]
        S1[src/index.ts]
        S2[src/core/processor.ts]
        S3[src/types.ts]
    end

    subgraph Tests[테스트]
        T1[tests/unit/processor.test.ts]
        T2[tests/integration/flow.test.ts]
    end

    %% 의존성 화살표
    SKILL --> A1
    SKILL --> A2
    SKILL --> C1

    REQ --> SKILL

    A1 --> H1
    A1 --> H2
    C1 --> H2

    H2 --> S1
    H3 --> S1

    S1 --> S2
    S1 --> S3
    S2 --> S3

    S2 --> T1
    S1 --> T2

    %% 스타일
    classDef core fill:#f9f,stroke:#333,stroke-width:2px
    classDef agent fill:#bbf,stroke:#333
    classDef hook fill:#bfb,stroke:#333
    classDef source fill:#fbb,stroke:#333

    class SKILL,REQ,DEP core
    class A1,A2 agent
    class H1,H2,H3 hook
    class S1,S2,S3 source
```

---

## 의존성 매트릭스

### 상세 의존성 테이블

| 파일 | 의존 대상 | 의존 이유 | 변경 시 영향도 |
|------|----------|----------|---------------|
| `SKILL.md` | `REQUIREMENTS.md` | 요구사항 반영 | 🔴 높음 |
| `agents/main-agent.md` | `SKILL.md` | 역할/제약 정의 참조 | 🟡 중간 |
| `agents/helper-agent.md` | `SKILL.md` | 역할/제약 정의 참조 | 🟢 낮음 |
| `commands/main-command.md` | `SKILL.md` | 트리거/워크플로우 참조 | 🟡 중간 |
| `hooks/user-prompt-submit.sh` | `agents/main-agent.md` | 에이전트 호출 | 🟡 중간 |
| `hooks/pre-tool-use.mjs` | `agents/*.md` | 검증 규칙 참조 | 🟡 중간 |
| `hooks/post-tool-use.mjs` | `src/index.ts` | 결과 처리 로직 | 🟢 낮음 |
| `src/index.ts` | `src/types.ts` | 타입 정의 | 🔴 높음 |
| `src/core/processor.ts` | `src/types.ts` | 타입 정의 | 🔴 높음 |
| `tests/*.test.ts` | `src/**` | 테스트 대상 | 🟢 낮음 |

**영향도 범례:**
- 🔴 높음: 변경 시 다수 파일 영향
- 🟡 중간: 변경 시 일부 파일 영향
- 🟢 낮음: 변경 시 최소 영향

---

## 연쇄 업데이트 규칙

### 자동 검토 트리거

파일 수정 시 자동으로 검토해야 할 파일 목록:

| 수정된 파일 | 검토 필요 파일 | 검토 항목 |
|------------|---------------|----------|
| `REQUIREMENTS.md` | `SKILL.md` | 요구사항 반영 여부 |
| `SKILL.md` | `agents/*.md` | 역할/제약 일관성 |
| `SKILL.md` | `commands/*.md` | 트리거/워크플로우 일관성 |
| `agents/*.md` | `hooks/*.sh\|mjs` | 호출 패턴 일치 |
| `hooks/*.sh\|mjs` | `src/*.ts` | 인터페이스 일치 |
| `src/types.ts` | `src/**/*.ts` | 타입 호환성 |
| `src/**/*.ts` | `tests/**/*.test.ts` | 테스트 업데이트 |

### 연쇄 업데이트 체크리스트

```markdown
## 연쇄 업데이트 수행 시 체크리스트

### REQUIREMENTS.md 수정 시
- [ ] SKILL.md의 기능 목록 업데이트
- [ ] 입출력 명세 변경 여부 확인
- [ ] 테스트 케이스 추가/수정

### SKILL.md 수정 시
- [ ] agents/*.md 역할 정의 일관성 확인
- [ ] commands/*.md 워크플로우 일관성 확인
- [ ] 트리거 키워드 변경 시 테스트

### agents/*.md 수정 시
- [ ] hooks/ 에이전트 호출부 확인
- [ ] Task() 호출 패턴 일치 확인
- [ ] model 파라미터 명시 확인

### hooks/*.sh|mjs 수정 시
- [ ] src/ 연동 함수 확인
- [ ] JSON I/O 포맷 확인
- [ ] 에러 처리 로직 확인

### src/**/*.ts 수정 시
- [ ] 관련 테스트 재실행
- [ ] 타입 호환성 확인
- [ ] 빌드 성공 확인
```

---

## 외부 의존성

### npm 패키지

| 패키지 | 버전 | 용도 | 필수 여부 |
|--------|------|------|----------|
| `typescript` | ^5.0.0 | 타입스크립트 컴파일 | 필수 |
| `zod` | ^3.22.0 | 입력 검증 | 선택 |
| `python-docx` | ^0.8.11 | Word 문서 생성 | 선택 |
| `python-pptx` | ^0.6.21 | PPT 생성 | 선택 |

### 시스템 요구사항

| 요구사항 | 최소 버전 | 비고 |
|----------|----------|------|
| Node.js | 18.0.0 | LTS 권장 |
| Python | 3.9 | 문서 생성 시 |
| Claude Code | 1.0.0 | CLI |

---

## 버전 히스토리

| 버전 | 날짜 | 변경 내용 |
|------|------|----------|
| 1.0.0 | YYYY-MM-DD | 초기 의존성 그래프 작성 |
```

### 연쇄 업데이트 자동화 (Pre-commit Hook 예시)

```bash
#!/bin/bash
# .git/hooks/pre-commit

# 수정된 파일 목록 가져오기
MODIFIED_FILES=$(git diff --cached --name-only)

# 연쇄 업데이트 체크
check_cascade_update() {
    local file=$1

    case $file in
        REQUIREMENTS.md)
            echo "⚠️  REQUIREMENTS.md 수정됨 - SKILL.md 검토 필요"
            ;;
        SKILL.md)
            echo "⚠️  SKILL.md 수정됨 - agents/, commands/ 검토 필요"
            ;;
        agents/*.md)
            echo "⚠️  에이전트 수정됨 - hooks/ 검토 필요"
            ;;
        hooks/*)
            echo "⚠️  훅 수정됨 - src/ 검토 필요"
            ;;
        src/*.ts)
            echo "⚠️  소스 수정됨 - tests/ 재실행 필요"
            ;;
    esac
}

echo "🔍 연쇄 업데이트 체크 중..."

for file in $MODIFIED_FILES; do
    check_cascade_update "$file"
done

echo "✅ 커밋 전 연쇄 업데이트 영향 확인 완료"
```

---

## INDEX TEMPLATE

### apps/INDEX.md 마스터 인덱스 템플릿

```markdown
# Apps Index - 스킬 패키지 목록

> **최종 업데이트**: YYYY-MM-DD
> **총 스킬 수**: N개

---

## 개요

이 인덱스는 모든 스킬 패키지를 카테고리별로 정리합니다.

### 상태 범례

| 상태 | 의미 |
|------|------|
| ✅ 완료 (Production) | 실무 사용 가능 |
| 🔄 개발중 (Beta) | 테스트 사용 가능 |
| 📋 계획중 (Planned) | 개발 예정 |
| ⚠️ 유지보수 (Maintenance) | 수정 중 |
| 🚫 폐기 (Deprecated) | 사용 중단 |

---

## 비즈니스 문서

| 스킬 | 버전 | 상태 | 설명 | 트리거 |
|------|------|------|------|--------|
| [proposal](./proposal/) | 1.0.0 | ✅ | R&D 프로젝트 제안서 생성 | `제안서`, `proposal` |
| [report](./report/) | 1.0.0 | ✅ | 결과보고서 생성 | `보고서`, `report` |
| [presentation](./presentation/) | 0.9.0 | 🔄 | PPT 발표자료 생성 | `ppt`, `발표` |
| [service-plan](./service-plan/) | 0.5.0 | 🔄 | 서비스 기획서 생성 | `기획서`, `서비스기획` |
| [task-order](./task-order/) | 0.3.0 | 📋 | 과업지시서 생성 | `과업지시서` |

---

## 기술 평가

| 스킬 | 버전 | 상태 | 설명 | 트리거 |
|------|------|------|------|--------|
| [tech-transfer](./tech-transfer/) | 0.5.0 | 🔄 | 기술이전 예측 모델 | `기술이전`, `tech-transfer` |
| [tech-valuation](./tech-valuation/) | 0.3.0 | 📋 | 기술가치평가 모델 | `기술가치`, `valuation` |

---

## 개발

| 스킬 | 버전 | 상태 | 설명 | 트리거 |
|------|------|------|------|--------|
| [frontend](./frontend/) | 1.2.0 | ✅ | 프론트엔드 컴포넌트 생성 | `프론트엔드`, `frontend`, `ui` |
| [backend](./backend/) | 1.1.0 | ✅ | 백엔드 API 생성 | `백엔드`, `backend`, `api` |
| [database](./database/) | 0.8.0 | 🔄 | 데이터베이스 스키마 설계 | `db`, `database`, `스키마` |

---

## 분석

| 스킬 | 버전 | 상태 | 설명 | 트리거 |
|------|------|------|------|--------|
| [data-analysis](./data-analysis/) | 1.0.0 | ✅ | 데이터 분석 및 시각화 | `데이터분석`, `eda` |
| [market-research](./market-research/) | 0.7.0 | 🔄 | 시장 조사 리포트 | `시장조사`, `market` |
| [competitor-analysis](./competitor-analysis/) | 0.5.0 | 🔄 | 경쟁사 분석 | `경쟁분석`, `competitor` |

---

## 자동화

| 스킬 | 버전 | 상태 | 설명 | 트리거 |
|------|------|------|------|--------|
| [workflow](./workflow/) | 0.6.0 | 🔄 | 워크플로우 자동화 | `워크플로우`, `workflow` |
| [batch](./batch/) | 0.4.0 | 📋 | 배치 처리 자동화 | `배치`, `batch` |

---

## 빠른 시작

### 스킬 사용하기

```bash
# 방법 1: 트리거 키워드 (자동)
"제안서 작성해줘"

# 방법 2: 명시적 커맨드
/oh-my-claudecode:proposal

# 방법 3: 별칭
/proposal
```

### 새 스킬 추가하기

1. `apps/{skill-name}/` 폴더 생성
2. [5-Phase Workflow](#) 따라 개발
3. 이 INDEX.md에 등록

---

## 통계

| 카테고리 | 완료 | 개발중 | 계획중 | 합계 |
|----------|------|--------|--------|------|
| 비즈니스 문서 | 2 | 2 | 1 | 5 |
| 기술 평가 | 0 | 1 | 1 | 2 |
| 개발 | 2 | 1 | 0 | 3 |
| 분석 | 1 | 2 | 0 | 3 |
| 자동화 | 0 | 1 | 1 | 2 |
| **합계** | **5** | **7** | **3** | **15** |

---

## 변경 이력

| 날짜 | 변경 내용 |
|------|----------|
| YYYY-MM-DD | 초기 인덱스 생성 |
| | |

---

*이 인덱스는 새 스킬이 추가될 때마다 업데이트됩니다.*
```

---

*이 문서는 oh-my-claudecode v3.5.8 기준으로 작성되었습니다.*
