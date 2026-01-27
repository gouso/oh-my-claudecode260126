# Proposal Skill - 의존성 그래프

## 파일 의존성 다이어그램

```
┌─────────────────────────────────────────────────────────────────┐
│                     PROPOSAL SKILL DEPENDENCIES                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  SKILL.md ─────────────────┬─────────────────┐                  │
│      │                     │                 │                  │
│      ▼                     ▼                 ▼                  │
│  agents/              commands/          hooks/                 │
│  proposal-writer.md   proposal.md        user-prompt-submit.sh  │
│      │                     │             stop.sh                │
│      │                     │                 │                  │
│      └─────────┬───────────┘                 │                  │
│                │                             │                  │
│                ▼                             ▼                  │
│           .omc/state/                   .omc/outputs/           │
│           proposal-session.json         proposal/               │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## 의존성 테이블

| 파일 | 의존 대상 | 역할 | 변경 시 영향 |
|------|----------|------|--------------|
| `SKILL.md` | - (진입점) | 스킬 정의, 트리거 | agents/, commands/ 재검토 필요 |
| `REQUIREMENTS.md` | - | 요구사항 정의 | 전체 스킬 범위에 영향 |
| `agents/proposal-writer.md` | SKILL.md | 제안서 작성 에이전트 | 출력 형식 변경 시 commands/ 확인 |
| `commands/proposal.md` | SKILL.md, agents/ | 슬래시 커맨드 | 워크플로우 변경 시 hooks/ 확인 |
| `hooks/user-prompt-submit.sh` | SKILL.md | 키워드 감지 | 트리거 변경 시 SKILL.md와 동기화 |
| `hooks/stop.sh` | hooks/user-prompt-submit.sh | 중단 방지 | 상태 파일 구조 의존 |

## 외부 의존성

| 의존성 | 버전 | 용도 | 필수 여부 |
|--------|------|------|----------|
| `jq` | 1.6+ | JSON 파싱 (hooks) | 권장 |
| `bash` | 4.0+ | 훅 스크립트 실행 | 필수 |
| Claude Code | 1.0+ | 에이전트 실행 | 필수 |

## 상태 파일 의존성

```
.omc/
├── state/
│   └── proposal-session.json    # 세션 상태
│       ├── sessionId            # 세션 식별자
│       ├── activatedAt          # 활성화 시간
│       ├── status               # active | completed | cancelled
│       └── phase                # initialization | interview | writing | review
│
├── drafts/
│   └── proposal-{timestamp}.md  # 초안 (임시)
│
└── outputs/
    └── proposal/
        └── {project-name}.md    # 최종 제안서
```

## 연쇄 업데이트 규칙

### Rule 1: SKILL.md 수정 시

```
SKILL.md 수정
    │
    ├─→ agents/proposal-writer.md
    │   └─ Role, Output_Format 섹션 일관성 확인
    │
    ├─→ commands/proposal.md
    │   └─ 워크플로우 단계 일치 확인
    │
    └─→ hooks/user-prompt-submit.sh
        └─ 트리거 키워드 동기화
```

**체크리스트**:
- [ ] 트리거 키워드가 hooks의 grep 패턴과 일치하는가?
- [ ] 워크플로우 단계가 commands와 일치하는가?
- [ ] 품질 기준이 agents의 Verification과 일치하는가?

### Rule 2: agents/*.md 수정 시

```
agents/proposal-writer.md 수정
    │
    ├─→ commands/proposal.md
    │   └─ 에이전트 호출 방식 확인
    │
    └─→ SKILL.md
        └─ 에이전트 설명 업데이트 (필요시)
```

**체크리스트**:
- [ ] 모델 변경 시 commands의 Task() 호출 확인
- [ ] 도구 제한 변경 시 워크플로우 영향 확인
- [ ] 출력 형식 변경 시 후처리 로직 확인

### Rule 3: hooks/*.sh 수정 시

```
hooks/user-prompt-submit.sh 수정
    │
    ├─→ hooks/stop.sh
    │   └─ 상태 파일 구조 일치 확인
    │
    └─→ SKILL.md
        └─ 트리거 조건 업데이트 (필요시)
```

**체크리스트**:
- [ ] 상태 파일 경로가 모든 훅에서 일치하는가?
- [ ] JSON 스키마가 일관되는가?
- [ ] 새 필드 추가 시 다른 훅에서 처리 가능한가?

### Rule 4: commands/*.md 수정 시

```
commands/proposal.md 수정
    │
    ├─→ SKILL.md
    │   └─ 사용법 예시 업데이트
    │
    └─→ docs/README.md
        └─ 커맨드 문서 업데이트
```

**체크리스트**:
- [ ] 옵션 변경 시 SKILL.md 예시 업데이트
- [ ] 워크플로우 변경 시 에이전트 호출 확인
- [ ] aliases 변경 시 문서 전체 검색

## 버전 호환성 매트릭스

| SKILL.md 버전 | agents/ 호환 | commands/ 호환 | hooks/ 호환 |
|---------------|-------------|----------------|-------------|
| 1.0.x | 1.0.x | 1.0.x | 1.0.x |
| 1.1.x | 1.0.x, 1.1.x | 1.1.x | 1.0.x, 1.1.x |

## 테스트 의존성

```
테스트 실행 순서:
1. hooks/user-prompt-submit.sh 단위 테스트
2. hooks/stop.sh 단위 테스트
3. agents/proposal-writer.md 통합 테스트
4. commands/proposal.md E2E 테스트
5. 전체 워크플로우 테스트
```

---

*마지막 업데이트: 2025-01-27*
