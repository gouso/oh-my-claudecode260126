# MCP 통합 가이드

> **목적**: Model Context Protocol (MCP) 서버 구현 방법
> **위치**: `apps/{skill-name}/mcp/`

---

## 개요

MCP(Model Context Protocol)는 Claude Code와 외부 시스템을 연결하는 **표준 프로토콜**입니다. 스킬에 MCP 서버를 추가하면 Claude가 직접 도구를 호출할 수 있습니다.

### MCP vs 훅

| 방식 | 호출 주체 | 용도 |
|------|----------|------|
| **훅 (Hooks)** | 시스템 (자동) | 이벤트 기반 자동화 |
| **MCP** | Claude (명시적) | 도구로서 직접 호출 |

### 언제 MCP가 필요한가?

| 상황 | MCP 필요 | 대안 |
|------|----------|------|
| 외부 API 호출 | ✅ | Bash curl |
| 데이터베이스 접근 | ✅ | - |
| 복잡한 계산 | ✅ | Python 스크립트 |
| 파일 변환 | ⚪ | Python 스크립트 |
| 단순 텍스트 처리 | ❌ | 에이전트만 |

---

## 폴더 구조

```
mcp/
├── server.ts              # MCP 서버 진입점
├── tools/                 # 도구 정의
│   ├── index.ts           # 도구 레지스트리
│   ├── proposal.ts        # 제안서 관련 도구
│   └── export.ts          # 내보내기 도구
│
├── resources/             # 리소스 정의
│   ├── index.ts           # 리소스 레지스트리
│   └── templates.ts       # 템플릿 리소스
│
└── config.ts              # 서버 설정
```

---

## MCP 서버 구현

### 1. 서버 진입점 (server.ts)

```typescript
// mcp/server.ts

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  ListResourcesRequestSchema,
  ReadResourceRequestSchema
} from '@modelcontextprotocol/sdk/types.js';

import { tools, handleToolCall } from './tools';
import { resources, handleResourceRead } from './resources';

/**
 * MCP 서버 생성
 */
const server = new Server(
  {
    name: 'proposal-skill-mcp',
    version: '1.0.0'
  },
  {
    capabilities: {
      tools: {},
      resources: {}
    }
  }
);

/**
 * 도구 목록 핸들러
 */
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return { tools };
});

/**
 * 도구 호출 핸들러
 */
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;
  return handleToolCall(name, args);
});

/**
 * 리소스 목록 핸들러
 */
server.setRequestHandler(ListResourcesRequestSchema, async () => {
  return { resources };
});

/**
 * 리소스 읽기 핸들러
 */
server.setRequestHandler(ReadResourceRequestSchema, async (request) => {
  const { uri } = request.params;
  return handleResourceRead(uri);
});

/**
 * 서버 시작
 */
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('Proposal MCP Server running on stdio');
}

main().catch(console.error);
```

### 2. 도구 정의 (tools/index.ts)

```typescript
// mcp/tools/index.ts

import { Tool } from '@modelcontextprotocol/sdk/types.js';
import { handleProposalTools } from './proposal';
import { handleExportTools } from './export';

/**
 * 도구 목록
 */
export const tools: Tool[] = [
  // 제안서 생성
  {
    name: 'proposal_generate',
    description: '프로젝트 정보를 기반으로 제안서를 생성합니다',
    inputSchema: {
      type: 'object',
      properties: {
        projectName: {
          type: 'string',
          description: '프로젝트명'
        },
        projectPurpose: {
          type: 'string',
          description: '프로젝트 목적'
        },
        keyFeatures: {
          type: 'array',
          items: { type: 'string' },
          description: '핵심 기능 목록'
        },
        budget: {
          type: 'number',
          description: '예산 (원)'
        },
        duration: {
          type: 'number',
          description: '기간 (개월)'
        }
      },
      required: ['projectName', 'projectPurpose', 'keyFeatures']
    }
  },

  // 제안서 검증
  {
    name: 'proposal_validate',
    description: '생성된 제안서의 품질을 검증합니다',
    inputSchema: {
      type: 'object',
      properties: {
        filePath: {
          type: 'string',
          description: '제안서 파일 경로'
        }
      },
      required: ['filePath']
    }
  },

  // 형식 변환
  {
    name: 'proposal_export',
    description: '제안서를 다른 형식으로 변환합니다',
    inputSchema: {
      type: 'object',
      properties: {
        sourcePath: {
          type: 'string',
          description: '원본 파일 경로'
        },
        format: {
          type: 'string',
          enum: ['docx', 'pdf', 'pptx'],
          description: '출력 형식'
        },
        outputPath: {
          type: 'string',
          description: '출력 파일 경로 (선택)'
        }
      },
      required: ['sourcePath', 'format']
    }
  }
];

/**
 * 도구 호출 핸들러
 */
export async function handleToolCall(
  name: string,
  args: Record<string, unknown>
): Promise<{ content: Array<{ type: string; text: string }> }> {
  try {
    let result: string;

    switch (name) {
      case 'proposal_generate':
      case 'proposal_validate':
        result = await handleProposalTools(name, args);
        break;

      case 'proposal_export':
        result = await handleExportTools(name, args);
        break;

      default:
        throw new Error(`Unknown tool: ${name}`);
    }

    return {
      content: [{ type: 'text', text: result }]
    };
  } catch (error) {
    return {
      content: [{
        type: 'text',
        text: `오류: ${error instanceof Error ? error.message : String(error)}`
      }]
    };
  }
}
```

### 3. 제안서 도구 구현 (tools/proposal.ts)

```typescript
// mcp/tools/proposal.ts

import * as fs from 'fs';
import * as path from 'path';
import { ProposalProcessor } from '../../src/core/processor';
import { ProposalInput, ProposalConfig } from '../../src/types';
import { validateInput } from '../../src/core/validator';

/**
 * 제안서 도구 핸들러
 */
export async function handleProposalTools(
  name: string,
  args: Record<string, unknown>
): Promise<string> {
  switch (name) {
    case 'proposal_generate':
      return generateProposal(args);

    case 'proposal_validate':
      return validateProposal(args);

    default:
      throw new Error(`Unknown proposal tool: ${name}`);
  }
}

/**
 * 제안서 생성
 */
async function generateProposal(args: Record<string, unknown>): Promise<string> {
  const input: ProposalInput = {
    projectName: args.projectName as string,
    projectPurpose: args.projectPurpose as string,
    keyFeatures: args.keyFeatures as string[],
    budget: args.budget as number | undefined,
    duration: args.duration as number | undefined,
    targetAudience: '일반',
    successCriteria: ['프로젝트 목표 달성']
  };

  // 검증
  const validation = validateInput(input);
  if (!validation.valid) {
    return `입력 검증 실패:\n${validation.errors.join('\n')}`;
  }

  // 생성
  const config: ProposalConfig = {
    outputFormat: 'markdown',
    outputDir: '.omc/outputs/proposal',
    language: 'ko'
  };

  const processor = new ProposalProcessor(config);
  const result = await processor.process(input);

  if (!result.success) {
    return `생성 실패: ${result.error}`;
  }

  return `제안서 생성 완료!\n\n파일 위치: ${config.outputDir}\n\n${JSON.stringify(result.data, null, 2)}`;
}

/**
 * 제안서 검증
 */
async function validateProposal(args: Record<string, unknown>): Promise<string> {
  const filePath = args.filePath as string;

  if (!fs.existsSync(filePath)) {
    return `파일을 찾을 수 없습니다: ${filePath}`;
  }

  const content = fs.readFileSync(filePath, 'utf-8');

  // 검증 로직
  const checks = [
    { name: 'Executive Summary', pattern: /## (Executive Summary|핵심 요약)/i },
    { name: '현황 분석', pattern: /## .*(현황|As-Is)/i },
    { name: '제안 내용', pattern: /## .*(제안|To-Be)/i },
    { name: 'ROI 분석', pattern: /## .*(ROI|투자|효과)/i },
    { name: '결론', pattern: /## .*(결론|Conclusion)/i }
  ];

  const results = checks.map(check => ({
    name: check.name,
    passed: check.pattern.test(content)
  }));

  const passed = results.filter(r => r.passed).length;
  const total = results.length;

  return `제안서 검증 결과: ${passed}/${total} 통과

${results.map(r => `${r.passed ? '✅' : '❌'} ${r.name}`).join('\n')}

${passed === total ? '모든 검증 통과!' : '일부 섹션이 누락되었습니다.'}`;
}
```

### 4. 리소스 정의 (resources/index.ts)

```typescript
// mcp/resources/index.ts

import { Resource } from '@modelcontextprotocol/sdk/types.js';
import * as fs from 'fs';
import * as path from 'path';

/**
 * 리소스 목록
 */
export const resources: Resource[] = [
  {
    uri: 'proposal://templates/default',
    name: '기본 제안서 템플릿',
    description: '표준 R&D 제안서 템플릿',
    mimeType: 'text/markdown'
  },
  {
    uri: 'proposal://templates/formal',
    name: '공식 제안서 템플릿',
    description: '정부 R&D 과제용 공식 템플릿',
    mimeType: 'text/markdown'
  },
  {
    uri: 'proposal://examples/ai-qc',
    name: 'AI 품질검사 제안서 예시',
    description: 'AI 기반 품질검사 시스템 제안서 샘플',
    mimeType: 'text/markdown'
  }
];

/**
 * 리소스 읽기 핸들러
 */
export async function handleResourceRead(
  uri: string
): Promise<{ contents: Array<{ uri: string; mimeType: string; text: string }> }> {
  const content = await loadResourceContent(uri);

  return {
    contents: [{
      uri,
      mimeType: 'text/markdown',
      text: content
    }]
  };
}

/**
 * 리소스 내용 로드
 */
async function loadResourceContent(uri: string): Promise<string> {
  // URI 파싱
  const match = uri.match(/^proposal:\/\/(\w+)\/(.+)$/);
  if (!match) {
    throw new Error(`Invalid resource URI: ${uri}`);
  }

  const [, type, name] = match;

  // 파일 경로 결정
  const basePath = path.join(__dirname, '..', '..', 'templates');
  let filePath: string;

  switch (type) {
    case 'templates':
      filePath = path.join(basePath, `${name}.md`);
      break;
    case 'examples':
      filePath = path.join(basePath, 'examples', `${name}.md`);
      break;
    default:
      throw new Error(`Unknown resource type: ${type}`);
  }

  if (!fs.existsSync(filePath)) {
    throw new Error(`Resource not found: ${filePath}`);
  }

  return fs.readFileSync(filePath, 'utf-8');
}
```

---

## Claude Code 설정

### settings.json에 MCP 서버 등록

```json
{
  "mcpServers": {
    "proposal-skill": {
      "command": "node",
      "args": ["./apps/proposal/mcp/dist/server.js"],
      "cwd": "${workspaceFolder}"
    }
  }
}
```

### 또는 .claude/settings.local.json

```json
{
  "mcpServers": {
    "proposal-skill": {
      "command": "npx",
      "args": ["ts-node", "./apps/proposal/mcp/server.ts"]
    }
  }
}
```

---

## 도구 사용 예시

### Claude가 도구 호출

```
사용자: AI 품질검사 시스템 제안서 만들어줘

Claude: proposal_generate 도구를 사용하겠습니다.

[MCP 도구 호출]
tool: proposal_generate
args: {
  "projectName": "AI 기반 품질검사 시스템",
  "projectPurpose": "제조 라인의 불량품을 AI로 자동 검출하여 품질 향상",
  "keyFeatures": [
    "실시간 영상 분석",
    "불량 패턴 학습",
    "알림 시스템"
  ],
  "budget": 500000000,
  "duration": 12
}

[결과]
제안서 생성 완료!

파일 위치: .omc/outputs/proposal
...
```

---

## 빌드 및 배포

### package.json

```json
{
  "name": "@skill/proposal-mcp",
  "version": "1.0.0",
  "type": "module",
  "main": "dist/server.js",
  "scripts": {
    "build": "tsc",
    "start": "node dist/server.js",
    "dev": "ts-node server.ts"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.0.0",
    "ts-node": "^10.0.0"
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "./dist",
    "rootDir": ".",
    "strict": true,
    "esModuleInterop": true
  },
  "include": ["./**/*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

---

## 디버깅

### 로그 출력

```typescript
// 표준 에러로 로그 출력 (표준 출력은 MCP 통신용)
console.error('[DEBUG] Tool called:', name, args);
```

### 테스트

```bash
# MCP Inspector 사용
npx @modelcontextprotocol/inspector ./apps/proposal/mcp/dist/server.js

# 또는 직접 stdin/stdout 테스트
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node dist/server.js
```

---

## 체크리스트

### MCP 서버 검증

```markdown
## MCP 품질 체크리스트

### 구조
- [ ] server.ts: 진입점 존재
- [ ] tools/: 도구 정의
- [ ] resources/: 리소스 정의 (선택)

### 도구
- [ ] 모든 도구에 inputSchema 정의
- [ ] 필수/선택 파라미터 명시
- [ ] 에러 처리 완비

### 설정
- [ ] settings.json에 등록
- [ ] command/args 정확
- [ ] cwd 설정 (필요시)

### 테스트
- [ ] MCP Inspector로 테스트
- [ ] 실제 Claude Code에서 호출 테스트
```

---

## 참고

- [MCP 공식 문서](https://modelcontextprotocol.io/)
- [MCP SDK](https://github.com/modelcontextprotocol/sdk)
- [메인 문서](../SKILL-SYSTEM-KNOWLEDGE.md) - 전체 시스템 개요
- [src 가이드](./src.md) - 소스 코드 구현
- [예시: proposal](./examples/proposal/) - 완전한 제안서 스킬 예시
