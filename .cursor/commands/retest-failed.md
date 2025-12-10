---
description: Retest Failed Test Cases Only
---

# /retest-failed

Retests only the cases that failed in the previous test execution.

## Usage
```
/retest-failed [project-name]
```

## Prerequisites
- `qa-projects/[project-name]/test-status.json` must contain failed cases

## Execution Steps

### 1. Extract Failed Cases
Filter cases with `status: "failed"` from `test-status.json`

### 2. Confirm Retest
```
🔄 Cases to Retest:

1. TC-003: Sign up Email Duplication Check (P0)
2. TC-015: Open Mobile Menu (P2)
3. TC-032: Payment Cancellation Processing (P1)

Total 3 cases will be retested. Proceed?
```

### 3. Execute Tests
Execute only failed cases in the same way as `/execute-tests`

### 4. Update Results
- Passed cases: Change to `status: "passed"`
- Still failed: Keep `status: "failed"`, save new screenshot

### 5. Compare Results
Compare previous failure results with retest results:
```
📊 Retest Results:

| Case | Previous | Current | Change |
|-------|-----|-----|------|
| TC-003 | ❌ | ✅ | Fixed ✨ |
| TC-015 | ❌ | ❌ | Still Failing |
| TC-032 | ❌ | ✅ | Fixed ✨ |
```

## Completion Message
```
✅ Retest Complete!

📊 Result:
- Retested: 3
- Fixed: 2 ✨
- Still Failing: 1

Still Failing Cases:
- TC-015: Open Mobile Menu

New Report: /generate-report [project-name]
```

## Chain Connection
- **Previous command**: `/execute-tests` or `/generate-report`
- **Next command**: `/generate-report`
