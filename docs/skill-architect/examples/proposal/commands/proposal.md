---
description: R&D 프로젝트 제안서를 체계적으로 생성합니다
aliases: [prop, 제안서, rnd]
---

# Proposal

R&D 프로젝트 제안서를 체계적으로 생성하는 커맨드입니다.

## When Activated

1. **모드 감지**: 정보 충분 여부에 따라 인터뷰/직접 모드 결정
2. **정보 수집**: 필요시 순차적 인터뷰 진행
3. **구조 설계**: 표준 제안서 구조 적용
4. **내용 생성**: 각 섹션별 내용 작성
5. **품질 검증**: 체크리스트 기반 검증
6. **출력 생성**: Markdown/Word 파일 생성

## Mode Detection

### Interview Mode
다음 조건 중 하나라도 해당:
- 프로젝트명만 제시됨
- 목적/범위 불명확
- "제안서 만들어줘" 같은 모호한 요청

### Direct Mode
다음 조건 모두 충족:
- 프로젝트 목적 명확
- 예산/기간 제시됨
- 핵심 기능 나열됨
- "--skip-interview" 옵션

## Workflow

### Phase 1: 초기화

```
[PROPOSAL MODE ACTIVATED]

프로젝트 정보 분석 중...
- 입력: [요약]
- 모드: [Interview / Direct]
```

### Phase 2: 정보 수집 (Interview Mode)

**MANDATORY: Single Question at a Time**

질문 순서:
1. "프로젝트의 핵심 목적은 무엇인가요?"
2. "해결하려는 주요 문제점은?"
3. "예상 예산과 기간은?"
4. "핵심 기능 3가지를 말씀해주세요"
5. "성공 지표는 무엇인가요?"

### Phase 3: 구조 설계

```markdown
## 제안서 구조

1. Executive Summary
2. 현황 분석 (As-Is)
3. 제안 내용 (To-Be)
4. 투자 대비 효과
5. 결론

이 구조로 진행할까요?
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

### Phase 5: 검증 및 출력

```
## 검증 결과

### 구조 ✅
- [✅] Executive Summary
- [✅] 현황 분석
- [✅] 제안 내용
- [✅] ROI 분석
- [✅] 결론

### 품질 ✅
- [✅] 근거 있는 주장
- [✅] 정량적 목표
- [⚠️] 일부 분량 부족

점수: 85/100
```

## Options

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| `--skip-interview` | 인터뷰 생략 | false |
| `--format` | 출력 형식 (md/docx) | md |
| `--template` | 템플릿 선택 | default |

## Examples

```bash
# 기본 사용
/proposal AI 품질검사 시스템

# 인터뷰 생략
/proposal 스마트팩토리 --skip-interview

# Word 출력
/proposal 빅데이터 분석 --format docx
```

## Verification Checklist

완료 전 확인:
- [ ] 모든 필수 섹션 포함
- [ ] 정량적 목표 명시 (최소 3개)
- [ ] 근거/데이터 포함
- [ ] 파일 정상 생성

**If ANY unchecked, CONTINUE WORKING.**
