# Proposal Skill - 변경 이력

> 이 문서는 proposal 스킬의 모든 변경 사항을 기록합니다.
> 형식: [Keep a Changelog](https://keepachangelog.com/ko/1.0.0/)
> 버전: [Semantic Versioning](https://semver.org/lang/ko/)

---

## [Unreleased]

### Added
- (다음 릴리스에 포함될 새 기능)

### Changed
- (다음 릴리스에 포함될 변경 사항)

### Fixed
- (다음 릴리스에 포함될 버그 수정)

---

## [1.0.0] - 2025-01-27

### Added
- 초기 스킬 구현
- 5단계 인터뷰 워크플로우 (#1)
- 표준 제안서 구조 (5섹션) (#2)
- 품질 검증 체크리스트 (#3)
- 모드 자동 감지 (인터뷰/직접) (#4)
- Markdown 출력 지원 (#5)
- 키워드 기반 트리거 (제안서, proposal, rnd) (#6)
- 중단 방지 훅 (#7)

### Files Changed

| 파일 | 변경 유형 | 변경 내용 |
|------|----------|----------|
| `SKILL.md` | Added | 스킬 정의 - 트리거, 워크플로우, 품질 기준 |
| `REQUIREMENTS.md` | Added | 요구사항 정의서 (이동됨: requirements/proposal/) |
| `DEPENDENCIES.md` | Added | 의존성 그래프 및 연쇄 업데이트 규칙 |
| `agents/proposal-writer.md` | Added | 제안서 작성 에이전트 (Sonnet) |
| `commands/proposal.md` | Added | /proposal 슬래시 커맨드 정의 |
| `hooks/user-prompt-submit.sh` | Added | 키워드 감지 및 스킬 활성화 훅 |
| `hooks/stop.sh` | Added | 미완료 세션 중단 방지 훅 |
| `docs/README.md` | Added | 사용자 가이드 |

### Dependencies

| 의존성 | 버전 | 용도 |
|--------|------|------|
| jq | 1.6+ | JSON 파싱 (권장) |
| bash | 4.0+ | 훅 스크립트 실행 |

### Notes

- 최초 릴리스
- Word/PDF 출력은 v1.1에서 추가 예정
- 요구사항 정의서는 `requirements/proposal/CURRENT.md`로 이동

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

- [Unreleased]: /compare/v1.0.0...HEAD
- [1.0.0]: /releases/tag/v1.0.0
