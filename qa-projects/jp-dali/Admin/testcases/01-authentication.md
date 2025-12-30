# Authentication Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Authentication
- **Path**: https://www.jpdali.com/admin/login
- **Total Cases**: 1

---

## TC-001: Admin login with correct credentials
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: User logged out; admin account exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/login`.
  2. Enter email: `admin@jpdali.com`.
  3. Enter password: `1234567`.
  4. Click login button (로그인).
- **Expected Result**: Login succeeds; redirected to admin dashboard or member list page; session established.
- **Status**: pending
- **Notes**: Use provided admin credentials. Verify redirect after successful login.

---

