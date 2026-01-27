#!/bin/bash
# Hook: UserPromptSubmit
# Description: 제안서 관련 키워드 감지 및 스킬 활성화

INPUT=$(cat)

# 필드 추출
PROMPT=""
DIRECTORY=""
SESSION_ID=""

if command -v jq &> /dev/null; then
  PROMPT=$(echo "$INPUT" | jq -r '.prompt // ""' 2>/dev/null)
  DIRECTORY=$(echo "$INPUT" | jq -r '.directory // ""' 2>/dev/null)
  SESSION_ID=$(echo "$INPUT" | jq -r '.sessionId // ""' 2>/dev/null)
fi

# 기본 디렉토리
if [ -z "$DIRECTORY" ]; then
  DIRECTORY=$(pwd)
fi

# 키워드 감지
if echo "$PROMPT" | grep -qiE "proposal|제안서|프로포절|rnd|연구개발"; then

  # 스킬 파일 경로
  SKILL_FILE="$DIRECTORY/apps/proposal/SKILL.md"

  # 스킬 내용 로드
  if [ -f "$SKILL_FILE" ]; then
    # YAML frontmatter 제거하고 본문만 추출
    SKILL_CONTENT=$(sed -n '/^---$/,/^---$/d;p' "$SKILL_FILE" | head -100)
  else
    SKILL_CONTENT="제안서 스킬이 활성화되었습니다."
  fi

  # 상태 파일 업데이트
  STATE_DIR="$DIRECTORY/.omc/state"
  STATE_FILE="$STATE_DIR/proposal-session.json"

  mkdir -p "$STATE_DIR"

  cat > "$STATE_FILE" << EOF
{
  "sessionId": "$SESSION_ID",
  "activatedAt": "$(date -Iseconds)",
  "status": "active",
  "phase": "initialization"
}
EOF

  # 컨텍스트 주입
  cat << EOF
{
  "continue": true,
  "message": "<proposal-skill>\n## Proposal Skill Activated\n\n$SKILL_CONTENT\n</proposal-skill>"
}
EOF
  exit 0
fi

# 키워드 미감지 시
echo '{"continue": true}'
exit 0
