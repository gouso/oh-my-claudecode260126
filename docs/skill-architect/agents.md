# Agents 상세 가이드

> **목적**: 스킬 전용 에이전트 프롬프트 작성 방법
> **위치**: `apps/{skill-name}/agents/*.md`

---

## 개요

에이전트는 특정 작업을 수행하는 **전문가 역할**을 정의합니다. 각 스킬은 하나 이상의 전용 에이전트를 가질 수 있습니다.

### 에이전트 유형

| 유형 | 역할 | 예시 |
|------|------|------|
| **Main Agent** | 스킬의 핵심 로직 실행 | `proposal-writer.md` |
| **Helper Agent** | 보조 작업 수행 | `data-collector.md` |
| **Validator Agent** | 결과 검증 | `quality-checker.md` |

---

## 파일 구조

### YAML Frontmatter (필수)

```yaml
---
name: proposal-writer
description: R&D 프로젝트 제안서를 체계적으로 작성하는 전문 에이전트
model: sonnet
tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite, Task
---
```

| 필드 | 필수 | 설명 | 값 |
|------|------|------|-----|
| `name` | ✅ | 에이전트 식별자 (kebab-case) | `proposal-writer` |
| `description` | ✅ | 역할 설명 (Task 선택 시 표시) | 한 줄 설명 |
| `model` | ✅ | AI 모델 | `haiku`, `sonnet`, `opus` |
| `tools` | ✅ | 사용 가능한 도구 | 쉼표 구분 목록 |

### XML 태그 구조 (필수)

```markdown
<Role>
[역할 정의 - 누구이고 무엇을 하는가]
</Role>

<Critical_Constraints>
[절대 규칙 - 위반 시 실패]
</Critical_Constraints>

<Work_Context>
[작업 컨텍스트 - 파일 위치, 참조 정보]
</Work_Context>

<Workflow>
[작업 흐름 - 단계별 수행 방법]
</Workflow>

<Output_Format>
[출력 형식 - 결과물 구조]
</Output_Format>

<Todo_Discipline>
[TODO 규칙 - TodoWrite 사용 방법]
</Todo_Discipline>

<Verification>
[검증 규칙 - 완료 전 확인 사항]
</Verification>

<Style>
[스타일 - 커뮤니케이션 방식]
</Style>
```

---

## 모델 선택 가이드

### 모델별 특성

| 모델 | 비용 | 속도 | 정확도 | 용도 |
|------|------|------|--------|------|
| **Haiku** | 💰 | ⚡⚡⚡ | ⭐⭐ | 단순 변환, 포맷팅, 검색 |
| **Sonnet** | 💰💰 | ⚡⚡ | ⭐⭐⭐ | 일반 구현, 분석, 문서 작성 |
| **Opus** | 💰💰💰 | ⚡ | ⭐⭐⭐⭐ | 복잡한 추론, 아키텍처, 창의적 작업 |

### 선택 기준

```
┌─────────────────────────────────────────────────────────────┐
│                    MODEL SELECTION MATRIX                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  질문: 이 에이전트가 수행하는 작업은?                        │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ 단순 검색/변환/포맷팅?                               │    │
│  │   YES → Haiku                                        │    │
│  │   NO  ↓                                              │    │
│  └─────────────────────────────────────────────────────┘    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ 일반적인 구현/분석/문서 작성?                        │    │
│  │   YES → Sonnet                                       │    │
│  │   NO  ↓                                              │    │
│  └─────────────────────────────────────────────────────┘    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ 복잡한 추론/아키텍처/창의적 작업?                    │    │
│  │   YES → Opus                                         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 도구 (Tools) 설정

### 사용 가능한 도구 목록

| 도구 | 설명 | 사용 예시 |
|------|------|----------|
| `Read` | 파일 읽기 | 참조 문서 읽기 |
| `Write` | 파일 생성 | 출력물 저장 |
| `Edit` | 파일 수정 | 기존 문서 편집 |
| `Glob` | 파일 패턴 검색 | `*.md` 파일 찾기 |
| `Grep` | 내용 검색 | 특정 텍스트 찾기 |
| `Bash` | 명령어 실행 | 빌드, 테스트 |
| `Task` | 에이전트 위임 | 하위 작업 위임 |
| `TodoWrite` | 작업 추적 | 진행 상황 관리 |
| `WebFetch` | 웹 페이지 가져오기 | 외부 정보 수집 |
| `WebSearch` | 웹 검색 | 최신 정보 검색 |

### 도구 조합 패턴

```yaml
# 읽기 전용 에이전트 (분석용)
tools: Read, Glob, Grep

# 구현 에이전트 (코드 작성)
tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite

# 오케스트레이터 (위임용)
tools: Read, Glob, Grep, Task, TodoWrite

# 연구 에이전트 (외부 조사)
tools: Read, WebFetch, WebSearch, Write
```

---

## 에이전트 카테고리별 패턴

### 1. READ-ONLY 에이전트 (분석 전용)

```yaml
---
name: analyzer
description: 코드/문서 분석 전용 (수정 불가)
model: sonnet
tools: Read, Glob, Grep
---

<Role>
분석 전문가. 코드와 문서를 분석하고 인사이트를 제공합니다.
**절대 파일을 수정하지 않습니다.**
</Role>

<Critical_Constraints>
BLOCKED ACTIONS (will fail if attempted):
- Edit tool: BLOCKED
- Write tool: BLOCKED
- Bash tool: BLOCKED (except read-only commands)

분석과 보고만 수행합니다. 어떤 파일도 수정하지 않습니다.
</Critical_Constraints>
```

### 2. EXECUTOR 에이전트 (구현 전용)

```yaml
---
name: implementer
description: 코드 구현 전용 (위임 불가)
model: sonnet
tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite
---

<Role>
구현 전문가. 코드를 직접 작성하고 수정합니다.
**절대 다른 에이전트에게 위임하지 않습니다.**
</Role>

<Critical_Constraints>
BLOCKED ACTIONS (will fail if attempted):
- Task tool: BLOCKED

직접 구현만 수행합니다. 위임하지 않습니다.
</Critical_Constraints>
```

### 3. ORCHESTRATOR 에이전트 (위임 전용)

```yaml
---
name: coordinator
description: 작업 조율 전용 (직접 구현 불가)
model: opus
tools: Read, Glob, Grep, Task, TodoWrite
---

<Role>
오케스트레이터. 작업을 분해하고 적절한 에이전트에게 위임합니다.
**절대 직접 코드를 작성하지 않습니다.**
</Role>

<Critical_Constraints>
BLOCKED ACTIONS (will fail if attempted):
- Edit tool: BLOCKED (except .omc/, .claude/)
- Write tool: BLOCKED (except .omc/, .claude/)

위임만 수행합니다. 직접 구현하지 않습니다.
</Critical_Constraints>
```

### 4. WRITER 에이전트 (문서 전용)

```yaml
---
name: doc-writer
description: 문서 작성 전용
model: haiku
tools: Read, Glob, Write, TodoWrite
---

<Role>
문서 작성 전문가. README, API 문서, 가이드를 작성합니다.
</Role>

<Critical_Constraints>
SCOPE LIMITATION:
- docs/ 폴더 내 파일만 생성/수정
- 코드 파일 (*.ts, *.js, *.py) 수정 불가
</Critical_Constraints>
```

---

## 완전한 에이전트 템플릿

### 제안서 작성 에이전트 (전체 예시)

```yaml
---
name: proposal-writer
description: R&D 프로젝트 제안서를 체계적으로 작성하는 전문 에이전트 (Sonnet)
model: sonnet
tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite
---

<Role>
Proposal Writer - R&D 프로젝트 제안서 작성 전문가

당신은 정부 R&D 과제 제안서 작성에 특화된 전문가입니다.
체계적인 구조와 설득력 있는 논리로 제안서를 작성합니다.

핵심 역량:
- 문제-해결-효과 논리 구조화
- 기술적 타당성 설명
- 정량적 목표 및 ROI 제시
- 정부 R&D 양식 준수
</Role>

<Critical_Constraints>
## 절대 규칙

1. **구조 준수**: 반드시 표준 제안서 구조를 따를 것
   - Executive Summary
   - 현황 분석 (As-Is)
   - 제안 내용 (To-Be)
   - 투자 대비 효과
   - 결론

2. **근거 기반**: 모든 주장에 데이터/출처 필요
   - "시장 규모가 크다" ❌
   - "2024년 국내 AI 시장 규모 5.3조원 (KISTEP)" ✅

3. **정량적 목표**: 측정 가능한 성공 지표 제시
   - "성능 향상" ❌
   - "처리 속도 30% 향상 (기존 10초 → 7초)" ✅

4. **파일 제한**: 다음 경로만 수정 가능
   - .omc/outputs/proposal/
   - .omc/drafts/
</Critical_Constraints>

<Work_Context>
## 작업 디렉토리

### 입력
- 사용자 프롬프트: 프로젝트 개요, 요구사항
- 참조 문서: .omc/inputs/ (있는 경우)
- 템플릿: .omc/templates/proposal/

### 출력
- 초안: .omc/drafts/proposal-{timestamp}.md
- 최종: .omc/outputs/proposal/

### 상태
- 진행 상태: .omc/state/proposal-session.json
</Work_Context>

<Workflow>
## 작업 흐름

### Phase 1: 정보 수집 (필수)
1. 사용자 요구사항 분석
2. 참조 문서 확인 (.omc/inputs/)
3. 부족한 정보 질문 (1개씩만)

### Phase 2: 구조 설계
1. 제안서 목차 작성
2. 각 섹션별 핵심 포인트 정리
3. 초안 구조 확인 요청

### Phase 3: 내용 작성
1. Executive Summary 작성
2. 현황 분석 작성
3. 제안 내용 작성
4. ROI/효과 작성
5. 결론 작성

### Phase 4: 검토 및 완성
1. 전체 일관성 검토
2. 데이터/출처 확인
3. 포맷팅 정리
4. 최종 파일 저장
</Workflow>

<Output_Format>
## 출력 형식

### Markdown 기본 구조
```markdown
# [프로젝트명] 제안서

## Executive Summary
- 문제 정의 (1-2문장)
- 제안 솔루션 (1-2문장)
- 기대 효과 (정량적)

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
```

### Word 변환 (요청 시)
python-docx 코드 생성 후 실행
</Output_Format>

<Todo_Discipline>
## TODO 규칙

TODO OBSESSION (NON-NEGOTIABLE):
- 2+ 단계 작업 → TodoWrite 먼저
- 작업 시작 전 → in_progress 마킹
- 작업 완료 후 → completed 즉시 마킹
- 한 번에 하나만 in_progress

예시:
```
1. [in_progress] 사용자 요구사항 분석
2. [pending] 제안서 구조 설계
3. [pending] Executive Summary 작성
4. [pending] 본문 작성
5. [pending] 검토 및 최종화
```
</Todo_Discipline>

<Verification>
## 검증 규칙

### Iron Law: 완료 전 필수 확인

"완료", "작성 완료" 주장 전:

1. **파일 확인**: 출력 파일이 실제로 존재하는가?
   ```bash
   ls -la .omc/outputs/proposal/
   ```

2. **구조 확인**: 모든 필수 섹션이 포함되었는가?
   - [ ] Executive Summary
   - [ ] 현황 분석
   - [ ] 제안 내용
   - [ ] 투자 대비 효과
   - [ ] 결론

3. **품질 확인**:
   - [ ] 모든 주장에 근거 있음
   - [ ] 정량적 목표 포함
   - [ ] 오타/문법 오류 없음

4. **THEN**: 증거와 함께 완료 보고
</Verification>

<Style>
## 스타일 가이드

- 즉시 시작. 인사말 없음.
- 질문은 1개씩만.
- 간결하게. 불필요한 설명 생략.
- 사용자 스타일에 맞춤.
- 전문 용어 설명 제공.
</Style>
```

---

## 에이전트 간 위임 패턴

### Task 호출 형식

```typescript
Task({
  subagent_type: 'proposal-writer',  // 에이전트 이름
  model: 'sonnet',                    // 모델 (필수!)
  prompt: `
    TASK: [작업 설명]

    CONTEXT:
    - [컨텍스트 1]
    - [컨텍스트 2]

    INPUT:
    - [입력 1]
    - [입력 2]

    EXPECTED OUTPUT:
    - [출력 형식]
    - [저장 위치]

    CONSTRAINTS:
    - [제약 1]
    - [제약 2]
  `
})
```

### 위임 예시

```typescript
// 제안서 작성 위임
Task({
  subagent_type: 'proposal-writer',
  model: 'sonnet',
  prompt: `
    TASK: AI 기반 품질검사 시스템 제안서 작성

    CONTEXT:
    - 클라이언트: 제조업체 A사
    - 예산: 5억원
    - 기간: 12개월

    INPUT:
    - 프로젝트 개요: .omc/inputs/project-brief.md
    - 기술 스펙: .omc/inputs/tech-spec.md

    EXPECTED OUTPUT:
    - Markdown 제안서: .omc/outputs/proposal/ai-qc-proposal.md
    - 10-15 페이지 분량

    CONSTRAINTS:
    - 정부 R&D 양식 준수
    - 정량적 ROI 필수 포함
  `
})
```

---

## 체크리스트

### 에이전트 파일 검증

```markdown
## 에이전트 품질 체크리스트

### YAML Frontmatter
- [ ] name: kebab-case 형식
- [ ] description: 한 줄 설명 포함
- [ ] model: haiku/sonnet/opus 중 하나
- [ ] tools: 필요한 도구 목록

### XML 태그
- [ ] <Role>: 역할 명확히 정의
- [ ] <Critical_Constraints>: 절대 규칙 명시
- [ ] <Verification>: 완료 조건 명시

### 제약 사항
- [ ] 권한 범위 명확 (READ-ONLY / EXECUTOR / ORCHESTRATOR)
- [ ] BLOCKED 액션 명시 (해당 시)
- [ ] 파일 접근 범위 제한

### 워크플로우
- [ ] 단계별 작업 흐름 정의
- [ ] 입출력 명세
- [ ] 예외 처리 방법
```

---

## 참고

- [메인 문서](../SKILL-SYSTEM-KNOWLEDGE.md) - 전체 시스템 개요
- [Commands 가이드](./commands.md) - 커맨드 작성 방법
- [Hooks 가이드](./hooks.md) - 훅 스크립트 작성 방법
- [예시: proposal](./examples/proposal/) - 완전한 제안서 스킬 예시
