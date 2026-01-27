# Source Code 상세 가이드

> **목적**: 스킬 소스 코드 작성 방법 (TypeScript/Python)
> **위치**: `apps/{skill-name}/src/`

---

## 개요

`src/` 폴더는 스킬의 **비즈니스 로직**을 구현합니다. 훅 스크립트가 호출하거나, 독립적으로 실행됩니다.

### 언제 src/ 가 필요한가?

| 상황 | src/ 필요 | 대안 |
|------|----------|------|
| 단순 텍스트 변환 | ❌ | 에이전트 프롬프트만 |
| 외부 API 호출 | ✅ | - |
| 복잡한 데이터 처리 | ✅ | - |
| 파일 형식 변환 (DOCX, PDF) | ✅ | - |
| 상태 머신 로직 | ✅ | - |
| 간단한 검증 | ❌ | 훅 스크립트 |

---

## 폴더 구조

```
src/
├── index.ts              # 진입점 (메인 export)
├── types.ts              # 타입 정의
│
├── core/                 # 핵심 비즈니스 로직
│   ├── processor.ts      # 메인 프로세서
│   ├── validator.ts      # 입력 검증
│   └── transformer.ts    # 데이터 변환
│
├── utils/                # 유틸리티
│   ├── file.ts           # 파일 처리
│   ├── template.ts       # 템플릿 처리
│   └── format.ts         # 포맷팅
│
├── templates/            # 출력 템플릿
│   ├── proposal.hbs      # Handlebars 템플릿
│   └── report.hbs
│
├── generators/           # 출력 생성기
│   ├── markdown.ts       # Markdown 생성
│   ├── docx.ts           # Word 생성
│   └── pptx.ts           # PowerPoint 생성
│
└── __tests__/            # 테스트
    ├── processor.test.ts
    └── validator.test.ts
```

---

## TypeScript 코드 패턴

### 1. 타입 정의 (types.ts)

```typescript
// src/types.ts

/**
 * 제안서 입력 데이터
 */
export interface ProposalInput {
  projectName: string;
  projectPurpose: string;
  budget?: number;
  duration?: number;
  targetAudience: string;
  keyFeatures: string[];
  successCriteria: string[];
}

/**
 * 제안서 섹션
 */
export interface ProposalSection {
  id: string;
  title: string;
  content: string;
  order: number;
}

/**
 * 제안서 출력
 */
export interface ProposalOutput {
  title: string;
  sections: ProposalSection[];
  metadata: {
    createdAt: string;
    version: string;
    author: string;
  };
}

/**
 * 처리 결과
 */
export interface ProcessResult<T> {
  success: boolean;
  data?: T;
  error?: string;
}

/**
 * 출력 형식
 */
export type OutputFormat = 'markdown' | 'docx' | 'pdf' | 'pptx';

/**
 * 설정
 */
export interface ProposalConfig {
  outputFormat: OutputFormat;
  outputDir: string;
  templatePath?: string;
  language: 'ko' | 'en';
}
```

### 2. 메인 프로세서 (core/processor.ts)

```typescript
// src/core/processor.ts

import { ProposalInput, ProposalOutput, ProcessResult, ProposalConfig } from '../types';
import { validateInput } from './validator';
import { generateMarkdown } from '../generators/markdown';
import { generateDocx } from '../generators/docx';

/**
 * 제안서 생성 프로세서
 */
export class ProposalProcessor {
  private config: ProposalConfig;

  constructor(config: ProposalConfig) {
    this.config = config;
  }

  /**
   * 제안서 생성 메인 로직
   */
  async process(input: ProposalInput): Promise<ProcessResult<ProposalOutput>> {
    // 1. 입력 검증
    const validation = validateInput(input);
    if (!validation.valid) {
      return {
        success: false,
        error: `입력 검증 실패: ${validation.errors.join(', ')}`
      };
    }

    // 2. 제안서 구조 생성
    const proposal = this.buildProposal(input);

    // 3. 출력 생성
    try {
      switch (this.config.outputFormat) {
        case 'markdown':
          await generateMarkdown(proposal, this.config.outputDir);
          break;
        case 'docx':
          await generateDocx(proposal, this.config.outputDir);
          break;
        default:
          await generateMarkdown(proposal, this.config.outputDir);
      }

      return {
        success: true,
        data: proposal
      };
    } catch (error) {
      return {
        success: false,
        error: `출력 생성 실패: ${error}`
      };
    }
  }

  /**
   * 제안서 구조 빌드
   */
  private buildProposal(input: ProposalInput): ProposalOutput {
    const sections: ProposalSection[] = [
      {
        id: 'executive-summary',
        title: 'Executive Summary',
        content: this.generateExecutiveSummary(input),
        order: 1
      },
      {
        id: 'as-is',
        title: '1. 현황 분석 (As-Is)',
        content: this.generateAsIsAnalysis(input),
        order: 2
      },
      {
        id: 'to-be',
        title: '2. 제안 내용 (To-Be)',
        content: this.generateToBe(input),
        order: 3
      },
      {
        id: 'roi',
        title: '3. 투자 대비 효과',
        content: this.generateROI(input),
        order: 4
      },
      {
        id: 'conclusion',
        title: '4. 결론',
        content: this.generateConclusion(input),
        order: 5
      }
    ];

    return {
      title: `${input.projectName} 제안서`,
      sections,
      metadata: {
        createdAt: new Date().toISOString(),
        version: '1.0.0',
        author: 'Claude Code'
      }
    };
  }

  private generateExecutiveSummary(input: ProposalInput): string {
    return `
## 핵심 요약

**프로젝트명**: ${input.projectName}

**목적**: ${input.projectPurpose}

**핵심 기능**:
${input.keyFeatures.map(f => `- ${f}`).join('\n')}

**성공 지표**:
${input.successCriteria.map(c => `- ${c}`).join('\n')}
    `.trim();
  }

  private generateAsIsAnalysis(input: ProposalInput): string {
    // 구현...
    return '현황 분석 내용...';
  }

  private generateToBe(input: ProposalInput): string {
    // 구현...
    return '제안 내용...';
  }

  private generateROI(input: ProposalInput): string {
    // 구현...
    return 'ROI 분석...';
  }

  private generateConclusion(input: ProposalInput): string {
    // 구현...
    return '결론...';
  }
}
```

### 3. 입력 검증 (core/validator.ts)

```typescript
// src/core/validator.ts

import { z } from 'zod';
import { ProposalInput } from '../types';

/**
 * Zod 스키마 정의
 */
const ProposalInputSchema = z.object({
  projectName: z.string().min(1, '프로젝트명은 필수입니다'),
  projectPurpose: z.string().min(10, '프로젝트 목적은 10자 이상이어야 합니다'),
  budget: z.number().positive().optional(),
  duration: z.number().positive().optional(),
  targetAudience: z.string().min(1, '대상 독자는 필수입니다'),
  keyFeatures: z.array(z.string()).min(1, '핵심 기능은 1개 이상이어야 합니다'),
  successCriteria: z.array(z.string()).min(1, '성공 지표는 1개 이상이어야 합니다')
});

/**
 * 검증 결과
 */
export interface ValidationResult {
  valid: boolean;
  errors: string[];
}

/**
 * 입력 검증
 */
export function validateInput(input: ProposalInput): ValidationResult {
  const result = ProposalInputSchema.safeParse(input);

  if (result.success) {
    return { valid: true, errors: [] };
  }

  return {
    valid: false,
    errors: result.error.errors.map(e => e.message)
  };
}

/**
 * 부분 검증 (특정 필드만)
 */
export function validateField(field: string, value: unknown): ValidationResult {
  try {
    const schema = ProposalInputSchema.shape[field as keyof typeof ProposalInputSchema.shape];
    if (!schema) {
      return { valid: false, errors: [`알 수 없는 필드: ${field}`] };
    }

    schema.parse(value);
    return { valid: true, errors: [] };
  } catch (error) {
    if (error instanceof z.ZodError) {
      return {
        valid: false,
        errors: error.errors.map(e => e.message)
      };
    }
    return { valid: false, errors: ['검증 중 오류 발생'] };
  }
}
```

### 4. Markdown 생성기 (generators/markdown.ts)

```typescript
// src/generators/markdown.ts

import * as fs from 'fs';
import * as path from 'path';
import { ProposalOutput } from '../types';

/**
 * Markdown 생성
 */
export async function generateMarkdown(
  proposal: ProposalOutput,
  outputDir: string
): Promise<string> {
  // 출력 디렉토리 생성
  fs.mkdirSync(outputDir, { recursive: true });

  // Markdown 내용 생성
  const content = buildMarkdownContent(proposal);

  // 파일 저장
  const filename = `${sanitizeFilename(proposal.title)}.md`;
  const filepath = path.join(outputDir, filename);
  fs.writeFileSync(filepath, content, 'utf-8');

  return filepath;
}

/**
 * Markdown 내용 빌드
 */
function buildMarkdownContent(proposal: ProposalOutput): string {
  const lines: string[] = [];

  // 제목
  lines.push(`# ${proposal.title}`);
  lines.push('');
  lines.push(`> 작성일: ${proposal.metadata.createdAt}`);
  lines.push(`> 버전: ${proposal.metadata.version}`);
  lines.push('');
  lines.push('---');
  lines.push('');

  // 목차
  lines.push('## 목차');
  lines.push('');
  for (const section of proposal.sections) {
    lines.push(`- [${section.title}](#${sectionIdToAnchor(section.id)})`);
  }
  lines.push('');
  lines.push('---');
  lines.push('');

  // 섹션들
  for (const section of proposal.sections.sort((a, b) => a.order - b.order)) {
    lines.push(`## ${section.title}`);
    lines.push('');
    lines.push(section.content);
    lines.push('');
    lines.push('---');
    lines.push('');
  }

  return lines.join('\n');
}

function sanitizeFilename(name: string): string {
  return name.replace(/[^a-zA-Z0-9가-힣\s-]/g, '').replace(/\s+/g, '-');
}

function sectionIdToAnchor(id: string): string {
  return id.toLowerCase().replace(/\s+/g, '-');
}
```

### 5. Word 생성기 (generators/docx.ts)

```typescript
// src/generators/docx.ts

import * as fs from 'fs';
import * as path from 'path';
import { ProposalOutput } from '../types';

// python-docx를 사용하는 Python 스크립트 생성
// 또는 docx 라이브러리 사용

/**
 * Word 문서 생성 (Python 스크립트 생성 방식)
 */
export async function generateDocx(
  proposal: ProposalOutput,
  outputDir: string
): Promise<string> {
  fs.mkdirSync(outputDir, { recursive: true });

  const filename = `${sanitizeFilename(proposal.title)}.docx`;
  const filepath = path.join(outputDir, filename);

  // Python 스크립트 생성
  const pythonScript = generatePythonScript(proposal, filepath);
  const scriptPath = path.join(outputDir, '_generate_docx.py');
  fs.writeFileSync(scriptPath, pythonScript, 'utf-8');

  // 스크립트 실행은 호출자 책임
  // exec(`python ${scriptPath}`)

  return filepath;
}

/**
 * python-docx 스크립트 생성
 */
function generatePythonScript(proposal: ProposalOutput, outputPath: string): string {
  return `
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
자동 생성된 Word 문서 생성 스크립트
"""

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    doc = Document()

    # 제목
    title = doc.add_heading('${escapeForPython(proposal.title)}', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 메타데이터
    doc.add_paragraph(f'작성일: ${proposal.metadata.createdAt}')
    doc.add_paragraph(f'버전: ${proposal.metadata.version}')
    doc.add_paragraph('')

    # 구분선
    doc.add_paragraph('─' * 50)

${proposal.sections.map(section => `
    # ${section.title}
    doc.add_heading('${escapeForPython(section.title)}', level=1)
    doc.add_paragraph('''${escapeForPython(section.content)}''')
    doc.add_paragraph('')
`).join('')}

    # 저장
    doc.save('${escapeForPython(outputPath)}')
    print(f'Word 문서 생성 완료: ${outputPath}')

if __name__ == '__main__':
    main()
`;
}

function sanitizeFilename(name: string): string {
  return name.replace(/[^a-zA-Z0-9가-힣\s-]/g, '').replace(/\s+/g, '-');
}

function escapeForPython(str: string): string {
  return str.replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/"/g, '\\"');
}
```

### 6. 진입점 (index.ts)

```typescript
// src/index.ts

export { ProposalProcessor } from './core/processor';
export { validateInput, validateField } from './core/validator';
export { generateMarkdown } from './generators/markdown';
export { generateDocx } from './generators/docx';
export * from './types';

// CLI 지원
import { ProposalProcessor } from './core/processor';
import { ProposalConfig, ProposalInput } from './types';

/**
 * CLI 진입점
 */
export async function cli(args: string[]): Promise<void> {
  // 인자 파싱
  const config: ProposalConfig = {
    outputFormat: 'markdown',
    outputDir: '.omc/outputs/proposal',
    language: 'ko'
  };

  // stdin에서 입력 읽기
  const input = await readStdin();
  const data: ProposalInput = JSON.parse(input);

  // 처리
  const processor = new ProposalProcessor(config);
  const result = await processor.process(data);

  // 결과 출력
  console.log(JSON.stringify(result, null, 2));
}

async function readStdin(): Promise<string> {
  const chunks: Buffer[] = [];
  for await (const chunk of process.stdin) {
    chunks.push(chunk);
  }
  return Buffer.concat(chunks).toString('utf-8');
}

// 직접 실행 시
if (require.main === module) {
  cli(process.argv.slice(2)).catch(console.error);
}
```

---

## Python 코드 패턴

### 파일 생성 유틸리티

```python
# src/generators/docx_generator.py

from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from typing import Dict, List, Any
import json
import sys

class ProposalDocxGenerator:
    """제안서 Word 문서 생성기"""

    def __init__(self, template_path: str = None):
        """
        Args:
            template_path: 템플릿 파일 경로 (없으면 기본 문서)
        """
        if template_path:
            self.doc = Document(template_path)
        else:
            self.doc = Document()
            self._setup_default_styles()

    def _setup_default_styles(self):
        """기본 스타일 설정"""
        styles = self.doc.styles

        # 제목 스타일
        # ... 스타일 설정

    def generate(self, data: Dict[str, Any], output_path: str) -> str:
        """
        제안서 생성

        Args:
            data: 제안서 데이터
            output_path: 출력 경로

        Returns:
            생성된 파일 경로
        """
        # 제목
        self._add_title(data.get('title', '제안서'))

        # 메타데이터
        self._add_metadata(data.get('metadata', {}))

        # 섹션들
        for section in data.get('sections', []):
            self._add_section(section)

        # 저장
        self.doc.save(output_path)
        return output_path

    def _add_title(self, title: str):
        """제목 추가"""
        heading = self.doc.add_heading(title, 0)
        heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

    def _add_metadata(self, metadata: Dict[str, str]):
        """메타데이터 추가"""
        for key, value in metadata.items():
            p = self.doc.add_paragraph()
            p.add_run(f'{key}: ').bold = True
            p.add_run(str(value))

    def _add_section(self, section: Dict[str, Any]):
        """섹션 추가"""
        # 제목
        self.doc.add_heading(section.get('title', ''), level=1)

        # 내용
        content = section.get('content', '')
        for para in content.split('\n\n'):
            if para.strip():
                self.doc.add_paragraph(para.strip())


def main():
    """CLI 진입점"""
    if len(sys.argv) < 3:
        print('Usage: python docx_generator.py <input.json> <output.docx>')
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    generator = ProposalDocxGenerator()
    result = generator.generate(data, output_path)
    print(f'Generated: {result}')


if __name__ == '__main__':
    main()
```

---

## 빌드 설정

### package.json

```json
{
  "name": "@skill/proposal",
  "version": "1.0.0",
  "description": "R&D 제안서 생성 스킬",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "test": "jest",
    "lint": "eslint src/",
    "clean": "rm -rf dist/"
  },
  "dependencies": {
    "zod": "^3.22.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.0.0",
    "jest": "^29.0.0",
    "@types/jest": "^29.0.0",
    "ts-jest": "^29.0.0",
    "eslint": "^8.0.0"
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

---

## 테스트 패턴

### Jest 테스트

```typescript
// src/__tests__/processor.test.ts

import { ProposalProcessor } from '../core/processor';
import { ProposalInput, ProposalConfig } from '../types';

describe('ProposalProcessor', () => {
  const config: ProposalConfig = {
    outputFormat: 'markdown',
    outputDir: '/tmp/test-output',
    language: 'ko'
  };

  const validInput: ProposalInput = {
    projectName: '테스트 프로젝트',
    projectPurpose: '테스트를 위한 프로젝트입니다',
    targetAudience: '개발자',
    keyFeatures: ['기능1', '기능2'],
    successCriteria: ['지표1']
  };

  it('유효한 입력으로 제안서 생성', async () => {
    const processor = new ProposalProcessor(config);
    const result = await processor.process(validInput);

    expect(result.success).toBe(true);
    expect(result.data).toBeDefined();
    expect(result.data?.title).toContain('테스트 프로젝트');
  });

  it('잘못된 입력 시 에러 반환', async () => {
    const processor = new ProposalProcessor(config);
    const invalidInput = { ...validInput, projectName: '' };
    const result = await processor.process(invalidInput);

    expect(result.success).toBe(false);
    expect(result.error).toContain('필수');
  });
});
```

---

## 체크리스트

### 소스 코드 검증

```markdown
## 소스 코드 품질 체크리스트

### 구조
- [ ] index.ts: 메인 export 정의
- [ ] types.ts: 타입 정의
- [ ] core/: 비즈니스 로직
- [ ] utils/: 유틸리티

### 코드 품질
- [ ] TypeScript strict 모드
- [ ] 모든 함수에 JSDoc
- [ ] 에러 처리 완비
- [ ] 입력 검증 (zod 등)

### 테스트
- [ ] 단위 테스트 존재
- [ ] 커버리지 >= 70%
- [ ] 에지 케이스 테스트

### 빌드
- [ ] npm run build 성공
- [ ] npm run lint 통과
- [ ] npm run test 통과
```

---

## 참고

- [메인 문서](../SKILL-SYSTEM-KNOWLEDGE.md) - 전체 시스템 개요
- [Hooks 가이드](./hooks.md) - 훅과 src 연동
- [MCP 가이드](./mcp.md) - MCP 서버 구현
- [예시: proposal](./examples/proposal/) - 완전한 제안서 스킬 예시
