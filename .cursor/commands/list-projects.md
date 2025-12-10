---
description: List QA Projects
---

# /list-projects

Lists all registered QA projects and their current status.

## Usage
```
/list-projects
```

## Execution Steps

### 1. Scan Project Folders
Check all project folders within `qa-projects/` directory

### 2. Collect Project Status
Read `config.json` and `test-status.json` for each project

### 3. Output List
```
📁 QA Project List

┌──────────────────────────────────────────────────────────────────┐
│ #  │ Project Name    │ URL                    │ Status  │ Pass % │
├──────────────────────────────────────────────────────────────────┤
│ 1  │ my-web-app      │ https://myapp.com      │ ✅ Done │ 94%    │
│ 2  │ admin-dashboard │ https://admin.myapp.com│ 🔄 Run  │ 65%    │
│ 3  │ landing-page    │ https://landing.com    │ ⏸️ Wait │ -      │
│ 4  │ mobile-app      │ https://m.myapp.com    │ ❌ Fail │ 45%    │
└──────────────────────────────────────────────────────────────────┘

Status Description:
- ✅ Done: All tests completed
- 🔄 Run: Testing in progress
- ⏸️ Wait: Test cases need preparation
- ❌ Fail: Failure rate 50% or more

💡 View Detail: /project-status [project-name]
💡 New Project: /init-project [project-name]
```

## Status Criteria
- **Done**: All tests executed, failure rate < 50%
- **Run**: Partial tests executed
- **Wait**: No test cases or never executed
- **Fail**: Failure rate >= 50%
