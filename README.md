# QA Agent - Automated QA Testing System for Web Services

An automated QA testing agent utilizing Cursor's Commands feature and MCP (Figma, Browser).

## 🚀 Quick Start

### 1. Start a New Project
```
/init-project my-web-app
```

### 2. Run Full QA Flow
```
/run-full-qa my-web-app
```

## 📁 Project Structure

```
cursor_agent_qa/
├── .cursor/
│   ├── rules/
│   │   └── qa-agent.mdc           # Main Agent Rules (Always)
│   └── commands/                  # Command Files (Called via /)
│       ├── init-project.md
│       ├── generate-prd.md
│       ├── generate-testcases.md
│       ├── review-testcases.md
│       ├── execute-tests.md
│       ├── generate-report.md
│       ├── retest-failed.md
│       ├── run-full-qa.md
│       ├── list-projects.md
│       └── project-status.md
│
└── qa-projects/
    ├── .templates/                # Template Files
    └── [project-name]/            # Individual Project Folders
        ├── config.json
        ├── credentials.json       # ⚠️ gitignore
        ├── prd.md
        ├── testcases.md
        ├── test-status.json
        └── reports/
            ├── YYYY-MM-DD-report.md
            └── screenshots/
```

## 🔧 Available Commands

| Command | Description |
|---------|-------------|
| `/init-project [name]` | Create a new QA project |
| `/generate-prd [name]` | Automatically generate PRD from Figma |
| `/generate-testcases [name]` | Generate test cases based on PRD |
| `/review-testcases [name]` | Review and improve test cases |
| `/execute-tests [name]` | Execute tests in browser |
| `/generate-report [name]` | Generate result report |
| `/retest-failed [name]` | Retest failed cases only |
| `/run-full-qa [name]` | Run full QA flow |
| `/list-projects` | List all projects |
| `/project-status [name]` | View detailed project status |

## 🔗 Command Chain

Full QA Flow:
```
init-project → generate-prd → generate-testcases → review-testcases → execute-tests → generate-report
      ↓              ↓                                                       ↓
 (if needed)    (Figma integration)                                    retest-failed
```

## 📊 Test Priority

- **P0 (Critical)**: Core features like Login, Sign-up, Payments
- **P1 (High)**: Major CRUD features
- **P2 (Medium)**: UI/UX, Responsive layouts
- **P3 (Low)**: Minor features, Edge cases

## 🔒 Security Notes

- Never commit `credentials.json` to Git
- Be careful with sensitive information like API Keys and passwords

## 📋 Mandatory Checklist

Default checks applied to all projects:
- ✅ All buttons/links work
- ✅ Form validation
- ✅ Error handling
- ✅ Mobile responsiveness (including iOS safe-area)
- ✅ Security: API Key exposure, Privilege separation

## 🛠 Prerequisites

- Cursor IDE
- Figma MCP connection (for PRD generation)
- Browser MCP connection (for test execution)
