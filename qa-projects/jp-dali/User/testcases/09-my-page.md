# My Page Module Test Cases

## Module: My Page

---

## TC-121: Display My Page
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is logged in
- **Test Steps**:
  1. Navigate to `/my-page` or `/profile`
  2. Verify My Page is displayed
- **Expected Result**: 
  - My Page loads correctly
  - Page is accessible
  - User information is displayed
- **Status**: pending
- **Notes**: -

---

## TC-122: Change Password option available
- **Priority**: P0
- **Category**: Security
- **Preconditions**: 
  - User is logged in
  - User is on My Page
- **Test Steps**:
  1. Navigate to My Page
  2. Verify "Change Password" option is available
  3. Click on Change Password option
- **Expected Result**: 
  - Change Password option is visible
  - Option is clickable
  - Navigates to password change page or opens modal
- **Status**: pending
- **Notes**: -

---

## TC-123: My Page requires authentication
- **Priority**: P0
- **Category**: Security
- **Preconditions**: 
  - User is logged out
- **Test Steps**:
  1. Try to navigate to `/my-page` or `/profile` while logged out
  2. Verify access control
- **Expected Result**: 
  - User is redirected to login page
  - Or access is denied with appropriate message
  - My Page is not accessible without authentication
- **Status**: pending
- **Notes**: -

---


