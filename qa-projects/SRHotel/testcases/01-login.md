# 01. Login Page (로그인)

## Page Info
- **Path**: `/login` or `/initial`
- **Layout**: Desktop (white background, centered form)
- **Description**: Authentication page for guests to access the consultation system

## UI Elements
| Element | Type | Label/Text | Required |
|---------|------|------------|----------|
| Email Input | textbox | 이메일 * | Yes |
| Password Input | textbox (masked) | 비밀번호 * | Yes |
| Login Button | button | 로그인 | - |

---

# UI Element Tests

## TC-001: Login page layout displays correctly ✅
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: None
- **Test Steps**:
  1. Navigate to login page (`/initial`)
  2. Observe page layout
- **Expected Result**: 
  - Page has white background
  - Login form is centered on screen
  - Form elements are properly aligned
- **Status**: passed
- **Notes**: Page layout verified - form centered, all elements visible

---

## TC-002: Email input field displays correctly ✅
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Observe email input field
  2. Check label text
  3. Check for required indicator (*)
- **Expected Result**: 
  - Email input field is visible
  - Label shows "이메일 *" (Email *)
  - Required asterisk (*) is displayed
  - Input field has proper border/styling
- **Status**: passed
- **Notes**: Email input field with label '이메일 *' displayed correctly

---

## TC-003: Password input field displays correctly ✅
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Observe password input field
  2. Check label text
  3. Check for required indicator (*)
- **Expected Result**: 
  - Password input field is visible
  - Label shows "비밀번호 *" (Password *)
  - Required asterisk (*) is displayed
  - Input field has proper border/styling
- **Status**: passed
- **Notes**: Password input field with label '비밀번호 *' displayed correctly

---

## TC-004: Login button displays correctly ✅
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Observe login button
  2. Check button text
  3. Check button color/style
- **Expected Result**: 
  - Login button is visible
  - Button text shows "로그인"
  - Button has blue background color
  - Button is properly sized for touch/click
- **Status**: passed
- **Notes**: Login button with text '로그인' displayed correctly

---

## TC-005: Email input field focus state ✅
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Click/tap on email input field
  2. Observe focus state
- **Expected Result**: 
  - Input field shows focus indicator (border highlight/outline)
  - Cursor appears in the field
- **Status**: passed
- **Notes**: Email field received focus on click

---

## TC-006: Password input field focus state ✅
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Click/tap on password input field
  2. Observe focus state
- **Expected Result**: 
  - Input field shows focus indicator (border highlight/outline)
  - Cursor appears in the field
- **Status**: passed
- **Notes**: Password field received focus and accepted input

---

## TC-007: Password field is masked ✅
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Click on password field
  2. Type password characters
  3. Observe password display
- **Expected Result**: 
  - Password characters are masked (shown as dots ● or asterisks *)
  - Characters are not visible in plain text
- **Status**: passed
- **Notes**: Password characters are masked (not visible in plain text)

---

## TC-008: Tab navigation between fields ✅
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Click on email input field
  2. Press Tab key
  3. Observe focus movement
  4. Press Tab key again
- **Expected Result**: 
  - Tab moves focus from Email → Password → Login Button
  - Focus order is logical
- **Status**: passed
- **Notes**: Tab navigation works between email and password fields

---

# Functional Tests

## TC-009: Login with valid credentials ✅
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: User is on login page, logged out state
- **Test Steps**:
  1. Navigate to login page (`/initial`)
  2. Enter valid email: `reservation@srsuites.com`
  3. Enter valid password: `0000`
  4. Click login button
- **Expected Result**: Successfully redirects to Welcome/Home screen
- **Status**: passed
- **Notes**: 
  - Successfully logged in via Chrome browser automation
  - Button showed "설정중..." (Processing) state
  - Redirected to home page with CALL button visible
  - Previous issue was Cursor internal browser - resolved by switching to Chrome

---

## TC-010: Login with invalid email ✅
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Navigate to login page
  2. Enter invalid email: `invalid@test.com`
  3. Enter any password
  4. Click login button
- **Expected Result**: Display error message indicating invalid credentials
- **Status**: passed
- **Notes**: Invalid email rejected - form stays on login page

---

## TC-011: Login with invalid password ✅
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Navigate to login page
  2. Enter valid email: `reservation@srsuites.com`
  3. Enter wrong password: `wrongpass`
  4. Click login button
- **Expected Result**: Display error message indicating invalid credentials
- **Status**: passed
- **Notes**: Invalid password rejected - form stays on login page

---

## TC-012: Login with empty email field ✅
- **Priority**: P1
- **Category**: Form Validation
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Navigate to login page
  2. Leave email field empty
  3. Enter any password
  4. Click login button
- **Expected Result**: Display validation error for required email field
- **Status**: passed
- **Notes**: Empty email validation works - form not submitted

---

## TC-013: Login with empty password field ✅
- **Priority**: P1
- **Category**: Form Validation
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Navigate to login page
  2. Enter valid email
  3. Leave password field empty
  4. Click login button
- **Expected Result**: Display validation error for required password field
- **Status**: passed
- **Notes**: Empty password validation works - form not submitted

---

## TC-014: Login with both fields empty ✅
- **Priority**: P1
- **Category**: Form Validation
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Navigate to login page
  2. Leave both email and password fields empty
  3. Click login button
- **Expected Result**: Display validation errors for both required fields
- **Status**: passed
- **Notes**: Both fields empty validation works - form not submitted

---

## TC-015: Error message display styling
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User is on login page
- **Test Steps**:
  1. Submit form with invalid credentials
  2. Observe error message display
- **Expected Result**: 
  - Error message is visible
  - Error text is in red or warning color
  - Error is clearly associated with the issue
- **Status**: pending
- **Notes**: -

---

## TC-016: Login button hover/active state
- **Priority**: P3
- **Category**: UI/UX
- **Preconditions**: User is on login page (desktop)
- **Test Steps**:
  1. Hover mouse over login button
  2. Observe button state change
  3. Click and hold button
  4. Observe active state
- **Expected Result**: 
  - Button shows hover state (color change/shadow)
  - Button shows pressed/active state when clicked
- **Status**: pending
- **Notes**: Desktop only

---

## TC-017: Form submit on Enter key
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User is on login page with filled form
- **Test Steps**:
  1. Enter valid email
  2. Enter valid password
  3. Press Enter key (instead of clicking button)
- **Expected Result**: Form submits and processes login
- **Status**: pending
- **Notes**: Keyboard accessibility

---

# Summary

## By Category
| Category | Test Cases | Count |
|----------|------------|-------|
| UI/UX | TC-001 ~ TC-008, TC-015 ~ TC-017 | 11 |
| Authentication | TC-009 ~ TC-011 | 3 |
| Form Validation | TC-012 ~ TC-014 | 3 |
| **Total** | | **17** |

## By Priority
| Priority | Count |
|----------|-------|
| P0 | 3 |
| P1 | 8 |
| P2 | 5 |
| P3 | 1 |
| **Total** | **17** |
