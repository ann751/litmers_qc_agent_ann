---
description: View Project Status Detail
---

# /project-status

View detailed status and test results of a specific QA project.

## Usage
```
/project-status [project-name]
```

## Execution Steps

### 1. Read Project Files
```
- config.json
- test-status.json
- testcases.md
- Latest report file
```

### 2. Output Status
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Project Status: my-web-app
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📋 Basic Info
├── URL: https://myapp.com
├── Environment: Production
├── Created: 2024-01-10
└── Last Test: 2024-01-15 10:30

📈 Test Status
├── Total Cases: 50
├── ✅ Passed: 47 (94%)
├── ❌ Failed: 3 (6%)
└── ⏭️ Skipped: 0

📊 Status by Priority
├── P0 (Critical): 10/10 (100%) ████████████████████
├── P1 (High):     14/15 (93%)  ██████████████████░░
├── P2 (Medium):   18/20 (90%)  ██████████████████░░
└── P3 (Low):       5/5 (100%)  ████████████████████

❌ Failed Cases
1. TC-003: Sign up Email Duplication Check (P0)
2. TC-015: Open Mobile Menu (P2)
3. TC-032: Payment Cancellation Processing (P1)

📁 File Status
├── PRD: ✅ Exists (prd.md)
├── Test Cases: ✅ Exists (testcases.md)
├── Latest Report: ✅ 2024-01-15-report.md
└── Screenshots: 3

💡 Available Actions:
- /execute-tests my-web-app (Retest All)
- /retest-failed my-web-app (Retest Failed Only)
- /generate-report my-web-app (Regenerate Report)
```

## If File Not Found
```
⚠️ Project 'unknown-project' not found.

Registered Projects: /list-projects
Create New Project: /init-project [project-name]
```
