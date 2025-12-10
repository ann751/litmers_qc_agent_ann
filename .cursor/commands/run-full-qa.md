---
description: Run Full QA Chain Flow
---

# /run-full-qa

Command chain that sequentially executes the entire project QA flow.

## Usage
```
/run-full-qa [project-name]
/run-full-qa [project-name] --from-prd    # Start from PRD generation
/run-full-qa [project-name] --from-test   # Start from test execution
```

## Options
- `--from-prd`: Start from generating PRD from Figma
- `--from-test`: If test cases already exist, start from test execution
- `--skip-review`: Skip test case review step

## Command Chain

### Full Flow
```
┌─────────────────┐
│  /init-project  │ ← Only if project doesn't exist
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  /generate-prd  │ ← Only if PRD doesn't exist (--from-prd)
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│ /generate-testcases │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  /review-testcases  │ ← Can skip with --skip-review
└────────┬────────────┘
         │
         ▼
┌─────────────────┐
│  /execute-tests │
└────────┬────────┘
         │
         ▼
┌──────────────────┐
│ /generate-report │
└──────────────────┘
```

## Execution Steps

### 1. Check Project Status
```
Check existence of qa-projects/[project-name]/
├── None → Run /init-project
├── config.json Missing → Run /init-project
├── prd.md Empty → Suggest /generate-prd
└── testcases.md Empty → Start from /generate-testcases
```

### 2. Display Execution Plan
```
🚀 QA Full Flow Execution Plan

Project: [project-name]
URL: https://example.com

Steps to Execute:
1. ⏭️ /init-project (Already Done)
2. ⏭️ /generate-prd (PRD Exists)
3. ▶️ /generate-testcases
4. ▶️ /review-testcases
5. ▶️ /execute-tests
6. ▶️ /generate-report

Estimated Time: approx. 20-30 mins

Proceed? (Y/n)
```

### 3. Step-by-Step Execution
Execute each command sequentially and display progress:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📍 Step 3/6: Generate Test Cases
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Running /generate-testcases...

✅ Complete! Total 45 test cases generated

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📍 Step 4/6: Review Test Cases
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Running /review-testcases...

✅ Complete! 5 cases added (Total 50)

... (Continue)
```

### 4. Interrupt and Resume
On error or user interruption:
```
⚠️ Interrupted at Step 5

Completed Steps:
✅ /init-project
✅ /generate-prd
✅ /generate-testcases
✅ /review-testcases
❌ /execute-tests (Interrupted)
⏸️ /generate-report

To resume: /run-full-qa [project-name] --from-test
```

### 5. Final Result Summary
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎉 QA Full Flow Complete!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Final Results:
- Test Cases: 50
- Passed: 47 (94%)
- Failed: 3 (6%)

📄 Generated Files:
- PRD: qa-projects/[project-name]/prd.md
- Test Cases: qa-projects/[project-name]/testcases.md
- Report: qa-projects/[project-name]/reports/2024-01-15-report.md

⏱️ Total Duration: 18m 45s

Next Steps:
- After fixing failed cases: /retest-failed [project-name]
- Full retest: /execute-tests [project-name]
```

## Error Handling

### Figma MCP Not Connected
```
⚠️ Figma MCP is not connected.

Options:
1. Retry after connecting Figma plugin
2. Write PRD file manually then run /run-full-qa --from-test
```

### Browser MCP Not Connected
```
⚠️ Browser MCP is not connected.

Browser MCP connection is required for test execution.
Please connect and run /execute-tests [project-name].
```

## Chain Connection
This command is a meta command that sequentially calls all other commands.
