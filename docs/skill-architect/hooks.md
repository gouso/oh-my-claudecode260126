# Hooks 상세 가이드

> **목적**: 스킬 전용 훅 스크립트 작성 방법
> **위치**: `apps/{skill-name}/hooks/*.sh` 또는 `*.mjs`

---

## 개요

훅은 Claude Code의 **이벤트에 반응**하여 자동으로 실행되는 스크립트입니다.

### 훅 시스템 아키텍처

```
┌─────────────────────────────────────────────────────────────────┐
│                    HOOK SYSTEM ARCHITECTURE                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Claude Code (이벤트 발생)                                       │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ Hook Script (.sh / .mjs)                                 │    │
│  │                                                          │    │
│  │  stdin ──────▶ [처리 로직] ──────▶ stdout               │    │
│  │  (JSON 입력)                        (JSON 출력)          │    │
│  └─────────────────────────────────────────────────────────┘    │
│       │                                                          │
│       ▼                                                          │
│  Claude Code (결과 반영)                                         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 훅 이벤트 타입

| 이벤트 | 시점 | 용도 | 파일명 |
|--------|------|------|--------|
| **UserPromptSubmit** | 사용자 입력 직후 | 트리거 감지, 컨텍스트 주입 | `user-prompt-submit.sh` |
| **PreToolUse** | 도구 실행 전 | 입력 검증, 경고 | `pre-tool-use.sh` |
| **PostToolUse** | 도구 실행 후 | 결과 처리, 상태 저장 | `post-tool-use.sh` |
| **Stop** | 중단 시도 시 | 미완료 방지, 지속 강제 | `stop.sh` |

---

## 입출력 형식

### HookInput (stdin)

```typescript
interface HookInput {
  // 공통 필드
  sessionId?: string;           // 세션 ID
  directory?: string;           // 작업 디렉토리

  // UserPromptSubmit
  prompt?: string;              // 사용자 프롬프트

  // PreToolUse / PostToolUse
  toolName?: string;            // 도구 이름 (Read, Write, Edit, Bash, Task...)
  toolInput?: unknown;          // 도구 입력 파라미터
  toolOutput?: unknown;         // 도구 출력 (PostToolUse만)

  // Stop
  message?: {
    content?: string;           // 중단 메시지
  };
}
```

### HookOutput (stdout)

```typescript
interface HookOutput {
  continue: boolean;            // 계속 진행 여부
  message?: string;             // 컨텍스트에 주입할 메시지
  reason?: string;              // continue=false일 때 이유
  modifiedInput?: unknown;      // 수정된 도구 입력 (PreToolUse만)
}
```

---

## 훅 스크립트 템플릿

### Bash 템플릿 (기본)

```bash
#!/bin/bash
# Hook: [EVENT_TYPE]
# Description: [설명]

# stdin에서 JSON 읽기
INPUT=$(cat)

# 필드 추출 (jq 사용)
SESSION_ID=""
DIRECTORY=""
PROMPT=""
TOOL_NAME=""

if command -v jq &> /dev/null; then
  SESSION_ID=$(echo "$INPUT" | jq -r '.sessionId // ""' 2>/dev/null)
  DIRECTORY=$(echo "$INPUT" | jq -r '.directory // ""' 2>/dev/null)
  PROMPT=$(echo "$INPUT" | jq -r '.prompt // ""' 2>/dev/null)
  TOOL_NAME=$(echo "$INPUT" | jq -r '.toolName // ""' 2>/dev/null)
fi

# 기본 디렉토리 설정
if [ -z "$DIRECTORY" ]; then
  DIRECTORY=$(pwd)
fi

#
# ========== 로직 구현 ==========
#

# 예: 특정 키워드 감지
if echo "$PROMPT" | grep -qi "proposal\|제안서"; then
  # 스킬 활성화 메시지 주입
  echo '{"continue": true, "message": "<proposal-skill>\n제안서 작성 모드가 활성화되었습니다.\n</proposal-skill>"}'
  exit 0
fi

# 기본 응답 (아무 것도 하지 않음)
echo '{"continue": true}'
exit 0
```

### Node.js 템플릿 (복잡한 로직용)

```javascript
#!/usr/bin/env node
// Hook: [EVENT_TYPE]
// Description: [설명]

const fs = require('fs');
const path = require('path');

/**
 * stdin에서 JSON 읽기
 */
async function readStdin() {
  const chunks = [];
  for await (const chunk of process.stdin) {
    chunks.push(chunk);
  }
  return Buffer.concat(chunks).toString('utf-8');
}

/**
 * 상태 파일 경로
 */
function getStatePath(directory, filename) {
  return path.join(directory, '.omc', 'state', filename);
}

/**
 * 상태 읽기
 */
function readState(directory, filename) {
  const statePath = getStatePath(directory, filename);
  try {
    if (fs.existsSync(statePath)) {
      return JSON.parse(fs.readFileSync(statePath, 'utf-8'));
    }
  } catch (e) {
    // 무시
  }
  return null;
}

/**
 * 상태 저장
 */
function writeState(directory, filename, state) {
  const statePath = getStatePath(directory, filename);
  const stateDir = path.dirname(statePath);

  try {
    fs.mkdirSync(stateDir, { recursive: true });
    fs.writeFileSync(statePath, JSON.stringify(state, null, 2), 'utf-8');
  } catch (e) {
    // 무시
  }
}

/**
 * 메인 로직
 */
async function main() {
  try {
    const input = await readStdin();
    const data = JSON.parse(input);

    const {
      sessionId,
      directory = process.cwd(),
      prompt,
      toolName,
      toolInput,
      toolOutput,
      message
    } = data;

    //
    // ========== 로직 구현 ==========
    //

    // 예: 트리거 감지
    if (prompt && /proposal|제안서/i.test(prompt)) {
      // 상태 저장
      writeState(directory, 'proposal-session.json', {
        sessionId,
        activatedAt: new Date().toISOString(),
        status: 'active'
      });

      // 컨텍스트 주입
      console.log(JSON.stringify({
        continue: true,
        message: `<proposal-skill>
제안서 작성 모드가 활성화되었습니다.

## 작업 흐름
1. 프로젝트 정보 수집
2. 구조 설계
3. 내용 작성
4. 검토 및 완성

시작하겠습니다.
</proposal-skill>`
      }));
      return;
    }

    // 기본 응답
    console.log(JSON.stringify({ continue: true }));

  } catch (error) {
    // 에러 시에도 계속 진행
    console.log(JSON.stringify({ continue: true }));
  }
}

main();
```

---

## 이벤트별 상세 가이드

### 1. UserPromptSubmit (사용자 입력 후)

**용도**: 키워드 감지, 스킬 활성화, 컨텍스트 주입

```bash
#!/bin/bash
# Hook: UserPromptSubmit
# Description: 제안서 관련 키워드 감지 및 스킬 활성화

INPUT=$(cat)
PROMPT=$(echo "$INPUT" | jq -r '.prompt // ""' 2>/dev/null)
DIRECTORY=$(echo "$INPUT" | jq -r '.directory // ""' 2>/dev/null)

# 키워드 감지
if echo "$PROMPT" | grep -qiE "proposal|제안서|rnd|연구개발"; then

  # 스킬 파일 읽기
  SKILL_FILE="$DIRECTORY/apps/proposal/SKILL.md"
  if [ -f "$SKILL_FILE" ]; then
    SKILL_CONTENT=$(cat "$SKILL_FILE")
  else
    SKILL_CONTENT="제안서 스킬이 활성화되었습니다."
  fi

  # 컨텍스트 주입
  cat << EOF
{
  "continue": true,
  "message": "<proposal-skill>\n${SKILL_CONTENT}\n</proposal-skill>"
}
EOF
  exit 0
fi

echo '{"continue": true}'
exit 0
```

### 2. PreToolUse (도구 실행 전)

**용도**: 입력 검증, 경고 메시지, 입력 수정

```bash
#!/bin/bash
# Hook: PreToolUse
# Description: 제안서 작성 시 파일 경로 검증

INPUT=$(cat)
TOOL_NAME=$(echo "$INPUT" | jq -r '.toolName // ""' 2>/dev/null)
TOOL_INPUT=$(echo "$INPUT" | jq -r '.toolInput // {}' 2>/dev/null)
DIRECTORY=$(echo "$INPUT" | jq -r '.directory // ""' 2>/dev/null)

# Write/Edit 도구일 때 경로 검증
if [ "$TOOL_NAME" = "Write" ] || [ "$TOOL_NAME" = "Edit" ]; then
  FILE_PATH=$(echo "$TOOL_INPUT" | jq -r '.file_path // ""' 2>/dev/null)

  # 제안서 출력 경로 제한
  if ! echo "$FILE_PATH" | grep -q ".omc/outputs/proposal\|.omc/drafts"; then
    cat << EOF
{
  "continue": true,
  "message": "⚠️ 경고: 제안서 출력은 .omc/outputs/proposal/ 또는 .omc/drafts/에 저장해야 합니다."
}
EOF
    exit 0
  fi
fi

echo '{"continue": true}'
exit 0
```

### 3. PostToolUse (도구 실행 후)

**용도**: 결과 처리, 상태 업데이트, 메모리 저장

```javascript
#!/usr/bin/env node
// Hook: PostToolUse
// Description: 제안서 생성 완료 후 상태 업데이트

const fs = require('fs');
const path = require('path');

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

    const { toolName, toolInput, toolOutput, directory = process.cwd() } = data;

    // Write 도구로 제안서 파일 생성 완료 시
    if (toolName === 'Write') {
      const filePath = toolInput?.file_path || '';

      if (filePath.includes('.omc/outputs/proposal')) {
        // 상태 업데이트
        const statePath = path.join(directory, '.omc', 'state', 'proposal-session.json');
        const stateDir = path.dirname(statePath);

        let state = {};
        try {
          if (fs.existsSync(statePath)) {
            state = JSON.parse(fs.readFileSync(statePath, 'utf-8'));
          }
        } catch (e) {}

        state.lastOutputFile = filePath;
        state.lastOutputAt = new Date().toISOString();
        state.status = 'completed';

        fs.mkdirSync(stateDir, { recursive: true });
        fs.writeFileSync(statePath, JSON.stringify(state, null, 2), 'utf-8');

        // 완료 메시지
        console.log(JSON.stringify({
          continue: true,
          message: `✅ 제안서가 저장되었습니다: ${filePath}`
        }));
        return;
      }
    }

    console.log(JSON.stringify({ continue: true }));

  } catch (error) {
    console.log(JSON.stringify({ continue: true }));
  }
}

main();
```

### 4. Stop (중단 시도 시)

**용도**: 미완료 작업 감지, 강제 지속

```bash
#!/bin/bash
# Hook: Stop
# Description: 제안서 작성 미완료 시 중단 방지

INPUT=$(cat)
DIRECTORY=$(echo "$INPUT" | jq -r '.directory // ""' 2>/dev/null)

# 상태 파일 확인
STATE_FILE="$DIRECTORY/.omc/state/proposal-session.json"

if [ -f "$STATE_FILE" ]; then
  STATUS=$(cat "$STATE_FILE" | jq -r '.status // ""' 2>/dev/null)

  # 활성 상태인데 완료 안 됨
  if [ "$STATUS" = "active" ]; then
    cat << EOF
{
  "continue": false,
  "reason": "⚠️ 제안서 작성이 완료되지 않았습니다. 계속 진행해주세요.\n\n남은 작업:\n- 현황 분석 작성\n- 제안 내용 작성\n- ROI 분석\n\n'/proposal-cancel' 명령으로 취소할 수 있습니다."
}
EOF
    exit 0
  fi
fi

echo '{"continue": true}'
exit 0
```

---

## 상태 관리 패턴

### 상태 파일 구조

```
.omc/state/
├── proposal-session.json    # 현재 세션 상태
├── proposal-history.json    # 히스토리
└── proposal-config.json     # 설정
```

### 상태 파일 예시

```json
{
  "sessionId": "abc123",
  "activatedAt": "2024-01-15T10:30:00Z",
  "status": "active",
  "phase": "content-writing",
  "progress": {
    "requirements": true,
    "structure": true,
    "executive-summary": true,
    "analysis": false,
    "proposal": false,
    "roi": false,
    "conclusion": false
  },
  "lastOutputFile": null,
  "lastOutputAt": null
}
```

### 상태 전이 다이어그램

```
┌─────────────────────────────────────────────────────────────────┐
│                    STATE TRANSITIONS                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────┐   활성화    ┌──────────┐   완료    ┌──────────┐  │
│  │  (없음)  │ ─────────▶ │  active  │ ───────▶ │ completed│  │
│  └──────────┘            └──────────┘           └──────────┘  │
│                                │                                │
│                                │ 취소                           │
│                                ▼                                │
│                          ┌──────────┐                          │
│                          │ cancelled│                          │
│                          └──────────┘                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 훅 체이닝 패턴

### 여러 훅 연결

```bash
#!/bin/bash
# Hook: UserPromptSubmit
# Description: 다중 스킬 처리

INPUT=$(cat)
PROMPT=$(echo "$INPUT" | jq -r '.prompt // ""' 2>/dev/null)
MESSAGES=""

# 제안서 스킬 체크
if echo "$PROMPT" | grep -qiE "proposal|제안서"; then
  MESSAGES="${MESSAGES}<proposal-skill>제안서 모드 활성화</proposal-skill>\n"
fi

# 연구 스킬 체크
if echo "$PROMPT" | grep -qiE "research|연구|조사"; then
  MESSAGES="${MESSAGES}<research-skill>연구 모드 활성화</research-skill>\n"
fi

# 분석 스킬 체크
if echo "$PROMPT" | grep -qiE "analyze|분석"; then
  MESSAGES="${MESSAGES}<analysis-skill>분석 모드 활성화</analysis-skill>\n"
fi

# 결과 출력
if [ -n "$MESSAGES" ]; then
  echo "{\"continue\": true, \"message\": \"$MESSAGES\"}"
else
  echo '{"continue": true}'
fi

exit 0
```

---

## 디버깅

### 로그 출력

```bash
#!/bin/bash
# 디버그 모드 활성화
DEBUG=${OMC_DEBUG:-false}

log_debug() {
  if [ "$DEBUG" = "true" ]; then
    echo "[DEBUG] $1" >> /tmp/hook-debug.log
  fi
}

INPUT=$(cat)
log_debug "Input: $INPUT"

# ... 로직 ...

log_debug "Output: $OUTPUT"
echo "$OUTPUT"
```

### 테스트 방법

```bash
# 훅 직접 테스트
echo '{"prompt": "제안서 작성해줘", "directory": "/project"}' | ./hooks/user-prompt-submit.sh

# 결과 확인
# {"continue": true, "message": "<proposal-skill>..."}
```

---

## 체크리스트

### 훅 스크립트 검증

```markdown
## 훅 품질 체크리스트

### 기본 요구사항
- [ ] 실행 권한 설정 (chmod +x)
- [ ] Shebang 포함 (#!/bin/bash 또는 #!/usr/bin/env node)
- [ ] stdin에서 JSON 읽기
- [ ] stdout으로 JSON 출력

### 입출력 검증
- [ ] 유효한 JSON 출력
- [ ] continue 필드 항상 포함
- [ ] 에러 시에도 JSON 출력

### 에러 처리
- [ ] jq 없을 때 대체 처리
- [ ] 파일 없을 때 처리
- [ ] 잘못된 입력 처리

### 성능
- [ ] 빠른 실행 (1초 이내)
- [ ] 불필요한 외부 호출 없음
- [ ] 메모리 누수 없음
```

---

## 참고

- [메인 문서](../SKILL-SYSTEM-KNOWLEDGE.md) - 전체 시스템 개요
- [Agents 가이드](./agents.md) - 에이전트 작성 방법
- [Commands 가이드](./commands.md) - 커맨드 작성 방법
- [예시: proposal](./examples/proposal/) - 완전한 제안서 스킬 예시
