# Authentication Module Test Cases

## Module: Authentication (Login Page)

---

## TC-001: Login with valid credentials
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: 
  - User is logged out
  - Valid user account exists
- **Test Steps**:
  1. Navigate to: `https://www.jpdali.com/login?view=phone`
  2. Enter valid email address
  3. Enter valid password
  4. Click login button
- **Expected Result**: 
  - User is successfully logged in
  - Redirected to home page or dashboard
  - User session is created
- **Status**: pending
- **Notes**: -

---

## TC-002: Login with invalid email
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: 
  - User is logged out
- **Test Steps**:
  1. Navigate to: `https://www.jpdali.com/login?view=phone`
  2. Enter invalid email format (e.g., "invalid-email")
  3. Enter any password
  4. Click login button
- **Expected Result**: 
  - Error message displayed for invalid email format
  - User remains on login page
  - User is not logged in
- **Status**: pending
- **Notes**: -

---

## TC-003: Login with invalid password
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: 
  - User is logged out
  - Valid user account exists
- **Test Steps**:
  1. Navigate to `/login` or `/auth/login`
  2. Enter valid email address
  3. Enter incorrect password
  4. Click login button
- **Expected Result**: 
  - Error message displayed (e.g., "Invalid email or password")
  - User remains on login page
  - User is not logged in
- **Status**: pending
- **Notes**: -

---

## TC-004: Login with empty email field
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: 
  - User is logged out
- **Test Steps**:
  1. Navigate to: `https://www.jpdali.com/login?view=phone`
  2. Leave email field empty
  3. Enter any password
  4. Click login button
- **Expected Result**: 
  - Validation error displayed for empty email field
  - Login button may be disabled or error shown
  - User is not logged in
- **Status**: pending
- **Notes**: -

---

## TC-005: Login with empty password field
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: 
  - User is logged out
  - Valid user account exists
- **Test Steps**:
  1. Navigate to: `https://www.jpdali.com/login?view=phone`
  2. Enter valid email address
  3. Leave password field empty
  4. Click login button
- **Expected Result**: 
  - Validation error displayed for empty password field
  - Login button may be disabled or error shown
  - User is not logged in
- **Status**: pending
- **Notes**: -

---

## TC-006: Login form validation - email format
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is logged out
- **Test Steps**:
  1. Navigate to: `https://www.jpdali.com/login?view=phone`
  2. Enter invalid email formats:
     - "test" (no @)
     - "test@" (no domain)
     - "@domain.com" (no username)
     - "test@domain" (no TLD)
  3. Observe validation behavior
- **Expected Result**: 
  - Real-time or on-submit validation errors shown for invalid formats
  - Clear error messages indicating email format requirements
- **Status**: pending
- **Notes**: -

---

