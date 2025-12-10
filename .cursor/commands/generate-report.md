---
description: Generate Test Result Report
---

# /generate-report

Analyzes test execution results and generates a detailed report.

## Usage
```
/generate-report [project-name]
```

## Prerequisites
- `qa-projects/[project-name]/test-status.json` file exists
- Tests have been executed at least once

## Execution Steps

### 1. Data Collection
```
- Read test-status.json
- Read testcases.md
- Read config.json
- Check reports/screenshots/ directory
```

### 2. Generate Report File
Create `qa-projects/[project-name]/reports/[YYYY-MM-DD]-report.md`:

```markdown
# QA Test Report

## 📋 Basic Info
| Item | Content |
|-----|------|
| Project | [Project Name] |
| Test URL | https://example.com |
| Execution Time | 2024-01-15 10:30:00 |
| Environment | Production |
| Total Duration | 15m 32s |

---

## 📊 Summary

### Overall Results
```
Total Tests: 50
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Passed     45  ████████████████████░░░░ 90%
❌ Failed      3  █░░░░░░░░░░░░░░░░░░░░░░░  6%
⏭️ Skipped     2  ░░░░░░░░░░░░░░░░░░░░░░░░  4%
```

### Results by Priority
| Priority | Total | Passed | Failed | Skipped | Pass Rate |
|---------|---|-----|-----|-------|-------|
| P0 (Critical) | 10 | 9 | 1 | 0 | 90% |
| P1 (High) | 15 | 14 | 1 | 0 | 93% |
| P2 (Medium) | 20 | 18 | 1 | 1 | 90% |
| P3 (Low) | 5 | 4 | 0 | 1 | 80% |

### Results by Category
| Category | Total | Passed | Failed | Pass Rate |
|---------|---|-----|-----|-------|
| Authentication | 8 | 7 | 1 | 87.5% |
| Navigation | 6 | 6 | 0 | 100% |
| Form | 12 | 11 | 1 | 91.7% |
| Responsive | 10 | 9 | 1 | 90% |
| Security | 5 | 5 | 0 | 100% |

---

## ❌ Failed Test Cases

### TC-003: Sign up Email Duplication Check
- **Priority**: P0 (Critical)
- **Category**: Authentication
- **Expected Result**: "Email already exists" message displayed
- **Actual Result**: Proceeded without error message
- **Screenshot**: ![TC-003](screenshots/TC-003-failed.png)
- **Reproduction Steps**:
  1. Access /signup page
  2. Enter existing email
  3. Click sign up button
- **Recommendation**: Check server-side email duplication check API

---

### TC-015: Open Mobile Menu
- **Priority**: P2 (Medium)
- **Category**: Responsive
- **Expected Result**: Sidebar opens when hamburger menu clicked
- **Actual Result**: No response on click
- **Screenshot**: ![TC-015](screenshots/TC-015-failed.png)
- **Test Environment**: Mobile (375x812)
- **Recommendation**: Check mobile menu click event handler

---

### TC-032: Payment Cancellation Processing
- **Priority**: P1 (High)
- **Category**: Payment
- **Expected Result**: Refund processed after cancellation confirmation
- **Actual Result**: 500 Server Error
- **Screenshot**: ![TC-032](screenshots/TC-032-failed.png)
- **Recommendation**: Check payment cancellation API error logs

---

## ⏭️ Skipped Test Cases

### TC-020: Password Reset Email
- **Reason**: Email server test environment not configured
- **Recommendation**: Test email server setup required

### TC-045: Social Login (Google)
- **Reason**: OAuth test account not provided
- **Recommendation**: Google test account required

---

## 📈 Comparison with Previous Test

| Metric | Previous (01-10) | Current (01-15) | Change |
|-----|-------------|-------------|------|
| Pass Rate | 85% | 90% | +5% ⬆️ |
| Failed Cases | 5 | 3 | -2 ⬇️ |
| Total Cases | 45 | 50 | +5 ⬆️ |

---

## 🔧 Action Summary

### Immediate Fix Required (P0)
1. **TC-003**: Fix email duplication check API

### Quick Fix Required (P1)
1. **TC-032**: Fix payment cancellation API error

### Improvement Needed (P2)
1. **TC-015**: Fix mobile menu event

---

## 📎 Attachments
- Screenshots: reports/screenshots/
- Full Test Cases: testcases.md
- Execution Log: test-status.json
```

### 3. Calculate Report Statistics
- Calculate pass rate
- Aggregate by category/priority
- Compare with previous report (if exists)

### 4. Analyze Failed Cases
For each failed case:
- Organize error messages
- Add screenshot links
- Propose recommendations

## Completion Message
```
✅ Report Generation Complete!

📄 File Location: qa-projects/[project-name]/reports/2024-01-15-report.md

📊 Summary:
- Overall Pass Rate: 90%
- Immediate Fix Required: 1
- Quick Fix Required: 1

🔗 Open Report: [File Path]
```

## Chain Connection
- **Previous command**: `/execute-tests`
- **Next command**: None (Flow ends) or `/retest-failed`
