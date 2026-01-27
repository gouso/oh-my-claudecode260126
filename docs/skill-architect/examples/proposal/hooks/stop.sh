#!/bin/bash
# Hook: Stop
# Description: 제안서 작성 미완료 시 중단 방지

INPUT=$(cat)

# 필드 추출
DIRECTORY=""

if command -v jq &> /dev/null; then
  DIRECTORY=$(echo "$INPUT" | jq -r '.directory // ""' 2>/dev/null)
fi

if [ -z "$DIRECTORY" ]; then
  DIRECTORY=$(pwd)
fi

# 상태 파일 확인
STATE_FILE="$DIRECTORY/.omc/state/proposal-session.json"

if [ -f "$STATE_FILE" ]; then
  STATUS=$(cat "$STATE_FILE" | jq -r '.status // ""' 2>/dev/null)
  PHASE=$(cat "$STATE_FILE" | jq -r '.phase // ""' 2>/dev/null)

  # 활성 상태이고 완료되지 않은 경우
  if [ "$STATUS" = "active" ]; then
    cat << EOF
{
  "continue": false,
  "reason": "⚠️ 제안서 작성이 완료되지 않았습니다.\n\n현재 단계: $PHASE\n\n계속 진행해주세요. 취소하려면 '/proposal-cancel'을 사용하세요."
}
EOF
    exit 0
  fi
fi

# 상태 없거나 완료된 경우
echo '{"continue": true}'
exit 0
