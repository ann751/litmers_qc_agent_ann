---
description: Generate Test Cases based on PRD
---

# /generate-testcases

Analyzes the PRD document to generate a systematic list of test cases.

## Usage
```
/generate-testcases [project-name]
```

## Prerequisites
- `qa-projects/[project-name]/prd.md` file must exist
- Or user provides PRD content directly

## Execution Steps

### 1. Read PRD File
Read and analyze `qa-projects/[project-name]/prd.md` file

### 2. Test Case Generation Criteria
Generate test cases for each feature/page with the following perspectives:

#### Feature Testing
- **Happy Path**: Normal scenarios
- **Edge Cases**: Boundary values, special characters, empty values, etc.
- **Error Cases**: Error situation handling

#### Priority Classification
- **P0 (Critical)**: Core service features, Authentication, Payment
- **P1 (High)**: Major CRUD features
- **P2 (Medium)**: UI/UX, Responsive
- **P3 (Low)**: Minor features

### 3. Generate Test Case Document
Create `qa-projects/[project-name]/testcases.md` file:

```markdown
# [Project Name] Test Cases

## Meta Info
- Created Date: YYYY-MM-DD
- PRD Version: 1.0
- Total Cases: N

---

## TC-001: [Test Case Name]
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: Logout state
- **Test Steps**:
  1. Access login page
  2. Enter email: test@example.com
  3. Enter password: ********
  4. Click login button
- **Expected Result**: Redirect to dashboard page
- **Status**: pending
- **Notes**: -

---

## TC-002: [Test Case Name]
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: Logout state
- **Test Steps**:
  1. Access login page
  2. Enter invalid email
  3. Click login button
- **Expected Result**: Display error message
- **Status**: pending
- **Notes**: -

---

... (Additional Test Cases)
```

### 4. Classification by Category
Classify test cases into the following categories:

| Category | Description |
|----------|-------------|
| Authentication | Login, Sign-up, Logout, Password |
| Navigation | Page navigation, Routing, Deep links |
| CRUD | Data Create, Read, Update, Delete |
| Form | Form input, Validation |
| UI/UX | Buttons, Modals, Toasts, Loading |
| Responsive | Responsive layouts |
| Security | Permissions, Auth, Data protection |
| Performance | Loading speed, Optimization |

### 5. Update test-status.json
```json
{
  "totalCases": N,
  "completed": 0,
  "passed": 0,
  "failed": 0,
  "skipped": 0,
  "lastRun": null,
  "cases": {
    "TC-001": { "status": "pending", "lastRun": null },
    "TC-002": { "status": "pending", "lastRun": null }
  }
}
```

## Completion Message
```
✅ Test Cases Generation Complete!

📊 Generation Results:
- P0 (Critical): N
- P1 (High): N
- P2 (Medium): N
- P3 (Low): N
- Total: N

📄 File Location: qa-projects/[project-name]/testcases.md

Next Step: /review-testcases [project-name]
```

## Chain Connection
- **Previous command**: `/generate-prd` or `/init-project`
- **Next command**: `/review-testcases`
