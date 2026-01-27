# Changelog Guide - 변경 이력 자동 작성 가이드

> **목적**: 스킬 파일 변경 시 자동으로 변경 이력을 기록하고 추적하는 방법

---

## 개요

변경 이력(Changelog)은 스킬의 진화 과정을 기록합니다. **모든 파일 수정은 반드시 체인지로그에 기록**되어야 합니다.

### 핵심 원칙

```
┌─────────────────────────────────────────────────────────────────┐
│                    CHANGELOG PRINCIPLES                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. NO CHANGE WITHOUT LOG - 기록 없는 변경 금지                  │
│  2. ATOMIC ENTRIES - 한 변경 = 한 항목                           │
│  3. MEANINGFUL MESSAGES - 의미 있는 변경 메시지                  │
│  4. TRACEABLE - 변경 → 파일 → 이유 추적 가능                    │
│  5. AUTO-UPDATE - Claude가 자동으로 업데이트                     │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 폴더 구조

```
apps/
├── changelog/                       # 변경 이력 전용 폴더
│   │
│   ├── INDEX.md                     # 전체 변경 이력 요약 (자동 생성)
│   │
│   ├── {skill-name}/                # 스킬별 변경 이력
│   │   ├── CHANGELOG.md             # 상세 변경 이력
│   │   └── RELEASES.md              # 릴리스 노트 (버전별)
│   │
│   └── _templates/                  # 체인지로그 템플릿
│       ├── entry.md                 # 단일 항목 템플릿
│       └── release.md               # 릴리스 템플릿
│
└── {skill-name}/                    # 스킬 구현
    └── ...
```

---

## INDEX.md 템플릿 (전체 요약)

```markdown
# Changelog Index - 변경 이력 요약

> 자동 생성됨 - 최종 업데이트: YYYY-MM-DD HH:MM:SS

## 최근 변경 (Last 7 Days)

| 날짜 | 스킬 | 변경 유형 | 요약 | 영향도 |
|------|------|----------|------|--------|
| 2025-01-27 | proposal | 기능 추가 | Word 출력 지원 | 🟡 중간 |
| 2025-01-26 | proposal | 버그 수정 | 인터뷰 루프 수정 | 🟢 낮음 |
| 2025-01-25 | report | 초기 생성 | 스킬 최초 생성 | 🔴 높음 |

## 스킬별 최신 버전

| 스킬 | 현재 버전 | 최종 변경 | 변경 수 |
|------|----------|----------|---------|
| [proposal](./proposal/CHANGELOG.md) | v1.2.0 | 2025-01-27 | 15 |
| [report](./report/CHANGELOG.md) | v1.0.0 | 2025-01-25 | 5 |
| [presentation](./presentation/CHANGELOG.md) | v0.5.0 | 2025-01-24 | 8 |

## 통계

| 기간 | 총 변경 | 기능 추가 | 버그 수정 | 문서 |
|------|---------|----------|----------|------|
| 이번 주 | 12 | 5 | 4 | 3 |
| 이번 달 | 45 | 20 | 15 | 10 |
| 전체 | 128 | 60 | 40 | 28 |

---

*이 파일은 자동 생성됩니다. 수동 편집하지 마세요.*
```

---

## CHANGELOG.md 템플릿 (스킬별)

```markdown
# {Skill Name} - 변경 이력

> 이 문서는 {skill-name} 스킬의 모든 변경 사항을 기록합니다.
> 형식: [Keep a Changelog](https://keepachangelog.com/ko/1.0.0/)
> 버전: [Semantic Versioning](https://semver.org/lang/ko/)

---

## [Unreleased]

### Added
- 아직 릴리스되지 않은 새 기능

### Changed
- 아직 릴리스되지 않은 변경 사항

### Fixed
- 아직 릴리스되지 않은 버그 수정

---

## [1.2.0] - 2025-01-27

### Added
- Word(DOCX) 출력 형식 지원 (#15)
- 템플릿 선택 옵션 `--template` (#14)

### Changed
- 인터뷰 질문 순서 최적화 (#13)
- 기본 출력 경로 변경: `.omc/outputs/` → `.omc/outputs/proposal/` (#12)

### Fixed
- 예산 입력 시 천단위 구분자 처리 오류 (#11)

### Files Changed
| 파일 | 변경 유형 | 변경 내용 |
|------|----------|----------|
| `SKILL.md` | Modified | 트리거 키워드 추가 |
| `agents/proposal-writer.md` | Modified | 출력 형식 섹션 추가 |
| `commands/proposal.md` | Modified | --template 옵션 추가 |
| `hooks/post-tool-use.mjs` | Added | DOCX 변환 훅 추가 |

### Dependencies Updated
| 의존성 | 이전 | 이후 | 이유 |
|--------|------|------|------|
| `hooks/user-prompt-submit.sh` | - | 재검토 | 트리거 변경 |

---

## [1.1.0] - 2025-01-25

### Added
- 인터뷰 모드 자동 감지 (#8)
- 진행 상황 표시 기능 (#7)

### Changed
- 기본 모델 Haiku → Sonnet 변경 (#6)

### Deprecated
- `--quick` 옵션 (v2.0에서 제거 예정) (#5)

### Files Changed
| 파일 | 변경 유형 | 변경 내용 |
|------|----------|----------|
| `SKILL.md` | Modified | 모드 감지 로직 추가 |
| `agents/proposal-writer.md` | Modified | 모델 변경 |

---

## [1.0.0] - 2025-01-20

### Added
- 초기 릴리스
- 기본 제안서 생성 기능
- 5단계 인터뷰 워크플로우
- Markdown 출력 지원

### Files Changed
| 파일 | 변경 유형 | 변경 내용 |
|------|----------|----------|
| `SKILL.md` | Added | 초기 생성 |
| `REQUIREMENTS.md` | Added | 초기 생성 |
| `DEPENDENCIES.md` | Added | 초기 생성 |
| `agents/proposal-writer.md` | Added | 초기 생성 |
| `commands/proposal.md` | Added | 초기 생성 |
| `hooks/user-prompt-submit.sh` | Added | 초기 생성 |
| `hooks/stop.sh` | Added | 초기 생성 |

---

## 변경 유형 정의

| 유형 | 설명 | 버전 영향 |
|------|------|----------|
| **Added** | 새로운 기능 추가 | MINOR+ |
| **Changed** | 기존 기능 변경 | MINOR |
| **Deprecated** | 곧 제거될 기능 | MINOR |
| **Removed** | 제거된 기능 | MAJOR |
| **Fixed** | 버그 수정 | PATCH |
| **Security** | 보안 취약점 수정 | PATCH+ |

---

## 링크

- [Unreleased]: /compare/v1.2.0...HEAD
- [1.2.0]: /compare/v1.1.0...v1.2.0
- [1.1.0]: /compare/v1.0.0...v1.1.0
- [1.0.0]: /releases/tag/v1.0.0
```

---

## 변경 항목 작성 규칙

### 변경 메시지 형식

```
{변경 유형}: {무엇을} {어떻게} 변경 ({이유})

예시:
- Added: Word 출력 형식 지원 (사용자 요청 #15)
- Fixed: 예산 입력 천단위 구분자 오류 수정 (버그 리포트 #11)
- Changed: 기본 모델을 Sonnet으로 변경 (품질 향상)
```

### 좋은 변경 메시지

| ✅ 좋음 | ❌ 나쁨 |
|---------|---------|
| "Added: Word 출력 형식 지원 (사용자 요청)" | "파일 수정" |
| "Fixed: 인터뷰 루프 무한 반복 버그 수정" | "버그 수정" |
| "Changed: 기본 출력 경로를 `.omc/outputs/`로 통일" | "경로 변경" |
| "Removed: 사용되지 않는 `--legacy` 옵션 제거" | "옵션 삭제" |

### 파일 변경 기록 규칙

모든 변경은 **Files Changed** 테이블에 기록:

```markdown
### Files Changed
| 파일 | 변경 유형 | 변경 내용 |
|------|----------|----------|
| `path/to/file.md` | Added/Modified/Deleted | 구체적인 변경 내용 |
```

**변경 유형:**
- `Added` - 새 파일 생성
- `Modified` - 기존 파일 수정
- `Deleted` - 파일 삭제
- `Renamed` - 파일 이름 변경
- `Moved` - 파일 위치 이동

---

## 자동 업데이트 규칙

### Claude Code가 따라야 할 규칙

```
┌─────────────────────────────────────────────────────────────────┐
│                    AUTO-UPDATE RULES                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  파일 생성/수정/삭제 시:                                         │
│                                                                  │
│  1. 해당 스킬의 CHANGELOG.md [Unreleased] 섹션 업데이트          │
│     - 적절한 카테고리 (Added/Changed/Fixed 등)에 항목 추가       │
│     - Files Changed 테이블에 파일 기록                           │
│                                                                  │
│  2. DEPENDENCIES.md 확인                                         │
│     - 의존 파일에 영향이 있는지 확인                             │
│     - 영향 있으면 Dependencies Updated 섹션에 기록               │
│                                                                  │
│  3. changelog/INDEX.md 업데이트                                  │
│     - 최근 변경 테이블에 항목 추가                               │
│     - 스킬별 최신 버전 테이블 업데이트                           │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 업데이트 시점

| 이벤트 | CHANGELOG.md | INDEX.md | RELEASES.md |
|--------|--------------|----------|-------------|
| 파일 생성 | ✅ [Unreleased]에 추가 | ✅ 최근 변경 | - |
| 파일 수정 | ✅ [Unreleased]에 추가 | ✅ 최근 변경 | - |
| 파일 삭제 | ✅ [Unreleased]에 추가 | ✅ 최근 변경 | - |
| 버전 릴리스 | ✅ 새 버전 섹션 생성 | ✅ 버전 테이블 | ✅ 릴리스 노트 |

### 자동 업데이트 예시

**상황**: `agents/proposal-writer.md` 파일 수정

**Claude가 수행할 작업:**

1. 파일 수정
2. CHANGELOG.md 업데이트:
```markdown
## [Unreleased]

### Changed
- 에이전트 출력 형식 섹션 추가 (품질 향상)

### Files Changed
| 파일 | 변경 유형 | 변경 내용 |
|------|----------|----------|
| `agents/proposal-writer.md` | Modified | Output_Format 섹션 추가 |
```

3. INDEX.md 업데이트:
```markdown
## 최근 변경 (Last 7 Days)

| 날짜 | 스킬 | 변경 유형 | 요약 | 영향도 |
|------|------|----------|------|--------|
| 2025-01-27 | proposal | Changed | 에이전트 출력 형식 추가 | 🟢 낮음 |
```

---

## 릴리스 프로세스

### 버전 릴리스 시

```
┌─────────────────────────────────────────────────────────────────┐
│                    RELEASE PROCESS                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. [Unreleased] 내용 확인                                       │
│     - 모든 변경 사항이 기록되었는지 확인                         │
│     - 변경 유형이 올바른지 확인                                  │
│                                                                  │
│  2. 버전 번호 결정                                               │
│     - Breaking changes → MAJOR                                   │
│     - New features → MINOR                                       │
│     - Bug fixes only → PATCH                                     │
│                                                                  │
│  3. CHANGELOG.md 업데이트                                        │
│     - [Unreleased] → [X.Y.Z] - YYYY-MM-DD                       │
│     - 새로운 빈 [Unreleased] 섹션 추가                          │
│                                                                  │
│  4. RELEASES.md 업데이트                                         │
│     - 릴리스 노트 추가                                          │
│                                                                  │
│  5. INDEX.md 업데이트                                            │
│     - 스킬별 최신 버전 테이블 업데이트                          │
│                                                                  │
│  6. 요구사항 버전 스냅샷                                         │
│     - requirements/{skill}/CURRENT.md → vX.Y.Z.md               │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 릴리스 명령

사용자가 릴리스를 요청하면:

```
사용자: "proposal 스킬 v1.2.0으로 릴리스해줘"

Claude:
## 릴리스 진행

스킬: proposal
버전: v1.2.0
날짜: 2025-01-27

### 변경 사항 요약

**Added (2)**
- Word 출력 형식 지원
- 템플릿 선택 옵션

**Changed (2)**
- 인터뷰 질문 순서 최적화
- 기본 출력 경로 변경

**Fixed (1)**
- 예산 입력 천단위 구분자 오류

### 업데이트된 파일

- [x] changelog/proposal/CHANGELOG.md
- [x] changelog/proposal/RELEASES.md
- [x] changelog/INDEX.md
- [x] requirements/proposal/v1.2.0.md

릴리스가 완료되었습니다.
```

---

## RELEASES.md 템플릿

```markdown
# {Skill Name} - 릴리스 노트

> 주요 릴리스 정보와 업그레이드 가이드

---

## v1.2.0 (2025-01-27)

### 하이라이트

🎉 **Word 출력 지원** - 이제 제안서를 Word 문서로 직접 내보낼 수 있습니다!

### 새로운 기능

- **Word 출력**: `--format docx` 옵션으로 Word 문서 생성
- **템플릿 선택**: `--template` 옵션으로 다양한 템플릿 적용
  - `default`: 기본 템플릿
  - `government`: 정부 R&D 과제용
  - `investment`: 투자 제안서용

### 변경 사항

- 인터뷰 질문이 더 자연스러운 순서로 변경됨
- 출력 파일 경로가 `.omc/outputs/proposal/`로 통일됨

### 버그 수정

- 예산 입력 시 "5,000만원" 형태가 제대로 파싱되지 않던 문제 수정

### 업그레이드 가이드

기존 v1.1.x에서 업그레이드 시:

1. 기존 출력물은 `.omc/outputs/`에서 `.omc/outputs/proposal/`로 이동하세요
2. `--quick` 옵션은 deprecated되었습니다. `--skip-interview`를 사용하세요

### 호환성

- 최소 Claude Code 버전: 1.0.0
- 권장 모델: Sonnet 4

---

## v1.1.0 (2025-01-25)

### 하이라이트

🤖 **자동 모드 감지** - 이제 입력에 따라 인터뷰/직접 모드를 자동 판단합니다.

### 새로운 기능

- 모드 자동 감지
- 진행 상황 실시간 표시

### 변경 사항

- 기본 모델이 Haiku에서 Sonnet으로 변경 (품질 향상)

### Deprecated

- `--quick` 옵션: v2.0에서 제거 예정. `--skip-interview` 사용 권장

---

## v1.0.0 (2025-01-20)

### 초기 릴리스

proposal 스킬의 첫 번째 정식 릴리스입니다.

### 기능

- 5단계 인터뷰 워크플로우
- 표준 제안서 구조 (Executive Summary, As-Is, To-Be, ROI, 결론)
- Markdown 출력
- 품질 검증 체크리스트

---

*전체 변경 이력은 [CHANGELOG.md](./CHANGELOG.md)를 참조하세요.*
```

---

## 영향도 판단 기준

변경의 영향도를 판단하는 기준:

| 영향도 | 아이콘 | 기준 | 예시 |
|--------|--------|------|------|
| 🔴 높음 | Critical | 핵심 기능 변경, Breaking change | SKILL.md 구조 변경, 에이전트 삭제 |
| 🟡 중간 | Moderate | 기능 추가/수정, 동작 변경 | 새 옵션 추가, 출력 형식 변경 |
| 🟢 낮음 | Low | 문서, 오타, 스타일 | README 수정, 주석 추가 |

### 자동 판단 규칙

```
영향도 = f(파일 유형, 변경 크기, 의존성 수)

파일별 기본 영향도:
- SKILL.md: 🔴 높음
- agents/*.md: 🟡 중간
- commands/*.md: 🟡 중간
- hooks/*: 🟡 중간
- docs/*: 🟢 낮음
- README.md: 🟢 낮음

수정 사항:
- 파일 삭제: +1 레벨
- 10개 이상 의존 파일: +1 레벨
- 문서만 수정: -1 레벨
```

---

## Claude Code 지침

### 파일 변경 시 체크리스트

```
┌─────────────────────────────────────────────────────────────────┐
│                    CHANGE CHECKLIST                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  파일 수정 전:                                                   │
│  □ DEPENDENCIES.md 확인 - 의존 파일 파악                        │
│                                                                  │
│  파일 수정 후:                                                   │
│  □ CHANGELOG.md [Unreleased] 업데이트                           │
│    - 적절한 카테고리에 변경 내용 추가                           │
│    - Files Changed 테이블에 파일 기록                           │
│  □ changelog/INDEX.md 최근 변경 테이블 업데이트                 │
│  □ 의존 파일 영향 확인 및 기록                                  │
│                                                                  │
│  다중 파일 수정 시:                                              │
│  □ 모든 파일을 하나의 변경 항목으로 그룹화                      │
│  □ 관련된 파일들을 Files Changed에 모두 기록                    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 변경 보고 형식

파일 수정 후 사용자에게 보고:

```
## 변경 완료

### 수정된 파일
- `agents/proposal-writer.md` - Output_Format 섹션 추가

### 체인지로그 업데이트
- `changelog/proposal/CHANGELOG.md` - [Unreleased] 섹션에 기록
- `changelog/INDEX.md` - 최근 변경 테이블에 추가

### 영향받는 파일
- `commands/proposal.md` - 재검토 권장 (에이전트 출력 형식 변경)
```

---

## 훅을 통한 자동화 (선택)

변경 이력 자동 기록을 위한 훅 예시:

### post-tool-use.mjs (자동 체인지로그)

```javascript
#!/usr/bin/env node

/**
 * Post Tool Use Hook - 자동 체인지로그 업데이트
 *
 * Edit, Write 도구 사용 후 자동으로 체인지로그 업데이트
 */

import { readFileSync, writeFileSync, existsSync } from 'fs';
import { join, dirname } from 'path';

const input = JSON.parse(readFileSync(0, 'utf-8'));

// Edit 또는 Write 도구인 경우에만 처리
if (!['Edit', 'Write'].includes(input.tool_name)) {
  console.log(JSON.stringify({ continue: true }));
  process.exit(0);
}

const filePath = input.tool_input?.file_path;
if (!filePath) {
  console.log(JSON.stringify({ continue: true }));
  process.exit(0);
}

// 스킬 폴더 내 파일인지 확인
const appsMatch = filePath.match(/apps\/([^\/]+)\//);
if (!appsMatch) {
  console.log(JSON.stringify({ continue: true }));
  process.exit(0);
}

const skillName = appsMatch[1];
const changelogPath = join(process.cwd(), 'apps', 'changelog', skillName, 'CHANGELOG.md');

// 체인지로그가 없으면 생성 권장 메시지
if (!existsSync(changelogPath)) {
  console.log(JSON.stringify({
    continue: true,
    message: `⚠️ 체인지로그가 없습니다. 다음 명령으로 생성하세요:\nmkdir -p apps/changelog/${skillName} && touch apps/changelog/${skillName}/CHANGELOG.md`
  }));
  process.exit(0);
}

// 변경 유형 판단
const changeType = input.tool_name === 'Write' && !existsSync(filePath) ? 'Added' : 'Modified';
const relativePath = filePath.replace(process.cwd() + '/', '');

// 자동 업데이트 메시지
console.log(JSON.stringify({
  continue: true,
  message: `📝 체인지로그 업데이트 필요:\n- 파일: ${relativePath}\n- 유형: ${changeType}\n- 체인지로그: apps/changelog/${skillName}/CHANGELOG.md`
}));
```

---

## 예시: 전체 변경 플로우

### 시나리오: Word 출력 기능 추가

```
1. 사용자 요청
   "proposal 스킬에 Word 출력 기능 추가해줘"

2. Claude 작업

   [파일 수정]
   - agents/proposal-writer.md (Modified)
   - commands/proposal.md (Modified)
   - hooks/post-tool-use.mjs (Added)

   [체인지로그 업데이트]

   // changelog/proposal/CHANGELOG.md
   ## [Unreleased]

   ### Added
   - Word(DOCX) 출력 형식 지원 (사용자 요청)

   ### Files Changed
   | 파일 | 변경 유형 | 변경 내용 |
   |------|----------|----------|
   | `agents/proposal-writer.md` | Modified | DOCX 출력 로직 추가 |
   | `commands/proposal.md` | Modified | --format docx 옵션 추가 |
   | `hooks/post-tool-use.mjs` | Added | DOCX 변환 훅 추가 |

   // changelog/INDEX.md
   ## 최근 변경
   | 날짜 | 스킬 | 변경 유형 | 요약 | 영향도 |
   |------|------|----------|------|--------|
   | 2025-01-27 | proposal | Added | Word 출력 기능 추가 | 🟡 중간 |

3. 완료 보고

   ## 변경 완료

   ### 새 기능
   - Word 출력 지원 (`--format docx`)

   ### 수정된 파일 (3개)
   - `agents/proposal-writer.md`
   - `commands/proposal.md`
   - `hooks/post-tool-use.mjs` (신규)

   ### 체인지로그
   - ✅ changelog/proposal/CHANGELOG.md 업데이트
   - ✅ changelog/INDEX.md 업데이트

   테스트: `/proposal 테스트 --format docx`
```

---

*이 가이드를 따라 변경 이력을 관리하면 스킬의 진화 과정을 완벽하게 추적할 수 있습니다.*
