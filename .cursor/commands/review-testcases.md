---
description: Review and Improve Test Cases
---

# /review-testcases

Reviews generated test cases and adds missing cases.

## Usage
```
/review-testcases [project-name]
```

## Prerequisites
- `qa-projects/[project-name]/testcases.md` file exists
- `qa-projects/[project-name]/config.json` file exists

## Execution Steps

### 1. Analyze Existing Test Cases
Read `testcases.md` file to check current coverage

### 2. Verify Mandatory Checklist
Check if the following items are included in test cases:

#### 🔐 Authentication
- [ ] Sign up - Normal case
- [ ] Sign up - Duplicate email
- [ ] Sign up - Validation (Password rules etc.)
- [ ] Login - Normal case
- [ ] Login - Invalid credentials
- [ ] Logout
- [ ] Password reset (if applicable)
- [ ] Session expiration handling
- [ ] Social login (if applicable)

#### 🧭 Navigation
- [ ] All menu links work
- [ ] Back button behavior
- [ ] Deep link access (Direct URL entry)
- [ ] 404 page handling
- [ ] Redirect when accessing unauthorized pages

#### 📱 Responsive (if config.features.responsive === true)
- [ ] Desktop layout
- [ ] Tablet layout
- [ ] Mobile layout
- [ ] iOS Safari bottom margin (safe-area-inset-bottom)
- [ ] Mobile menu (Hamburger menu) behavior
- [ ] Touch interaction

#### 🔘 UI Components
- [ ] Verify all buttons are clickable
- [ ] Verify disabled buttons are not clickable
- [ ] Modal open/close
- [ ] Toast/Notification display
- [ ] Loading state display
- [ ] Scroll behavior

#### 📝 Form Processing
- [ ] Error on missing required fields
- [ ] Email format validation
- [ ] Password rule validation
- [ ] Max character limit
- [ ] Special character input
- [ ] Prevent duplicate clicks during form submission

#### 🔒 Security
- [ ] API Key not exposed to client
- [ ] Cannot access other user's data
- [ ] Feature separation by permission (admin vs user)
- [ ] XSS vulnerability (Script input)
- [ ] CSRF protection check

#### ⚠️ Error Handling
- [ ] Error message on network failure
- [ ] Server 500 error handling
- [ ] Timeout handling

### 3. Add Missing Cases
Add missing items from checklist as test cases

### 4. Verify Site with Browser (Optional)
Use Browser MCP to check actual site structure:
```
1. mcp_cursor-ide-browser_browser_navigate - Access site
2. mcp_cursor-ide-browser_browser_snapshot - Check page structure
3. Identify buttons, links, form elements
```

### 5. Summarize Review Results

#### Added Test Cases
Add missing cases to testcases.md

#### Add Review Comments
Can add reviewer comments to each test case:
```markdown
- **Notes**: [Review] Edge case addition needed
```

### 6. Sort Test Cases
Sort by priority: P0 → P1 → P2 → P3

## Completion Message
```
✅ Test Cases Review Complete!

📊 Review Results:
- Existing Cases: N
- Added Cases: N
- Final Cases: N

Added Categories:
- Authentication: +N
- Responsive: +N
- Security: +N

Next Step: /execute-tests [project-name]
```

## Chain Connection
- **Previous command**: `/generate-testcases`
- **Next command**: `/execute-tests`
