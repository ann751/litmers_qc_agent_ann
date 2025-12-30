# Menu Module Test Cases

## Module: Menu (with Login / No Login)

---

## TC-023: Menu with Login - Display options
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is logged in
- **Test Steps**:
  1. Navigate to any page while logged in
  2. Open menu/navigation
  3. Verify menu options are displayed:
     - Bookmark
     - My Profile
     - Notification
- **Expected Result**: 
  - All menu options are visible
  - Options are correctly labeled
  - Menu is accessible
- **Status**: pending
- **Notes**: -

---

## TC-024: Menu with Login - Bookmark option
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: 
  - User is logged in
  - Menu is accessible
- **Test Steps**:
  1. Open menu while logged in
  2. Click on "Bookmark" option
  3. Verify navigation
- **Expected Result**: 
  - User is navigated to bookmark/favorites page
  - Page displays user's bookmarked crematoriums
- **Status**: pending
- **Notes**: -

---

## TC-025: Menu with Login - My Profile option
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is logged in
  - Menu is accessible
- **Test Steps**:
  1. Open menu while logged in
  2. Click on "My Profile" option
  3. Verify navigation
- **Expected Result**: 
  - User is navigated to My Profile/My Information page
  - Profile information is displayed
- **Status**: pending
- **Notes**: -

---

## TC-026: Menu with Login - Notification option
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: 
  - User is logged in
  - Menu is accessible
- **Test Steps**:
  1. Open menu while logged in
  2. Click on "Notification" option
  3. Verify navigation
- **Expected Result**: 
  - User is navigated to Notification page
  - Notifications list is displayed
- **Status**: pending
- **Notes**: -

---

## TC-027: Menu with No Login - Display options
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is logged out
- **Test Steps**:
  1. Navigate to any page while logged out
  2. Open menu/navigation
  3. Verify menu options are displayed:
     - Login option
- **Expected Result**: 
  - Login option is visible
  - Option is correctly labeled
  - Menu is accessible
- **Status**: pending
- **Notes**: -

---

## TC-028: Menu with No Login - Login option
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is logged out
  - Menu is accessible
- **Test Steps**:
  1. Open menu while logged out
  2. Click on "Login" option
  3. Verify navigation
- **Expected Result**: 
  - User is navigated to Login page
  - Login form is displayed
- **Status**: pending
- **Notes**: -

---

## TC-029: Menu state changes on login/logout
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: 
  - User can login and logout
- **Test Steps**:
  1. While logged out, verify menu shows "Login" option
  2. Login successfully
  3. Verify menu updates to show "Bookmark", "My Profile", "Notification"
  4. Logout
  5. Verify menu updates back to "Login" option
- **Expected Result**: 
  - Menu updates dynamically based on login state
  - Changes occur immediately after login/logout
  - No page refresh required (if SPA)
- **Status**: pending
- **Notes**: -

---

## TC-030: Menu accessibility
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: 
  - Menu is accessible
- **Test Steps**:
  1. Open menu
  2. Test keyboard navigation
  3. Verify screen reader compatibility
  4. Check focus indicators
- **Expected Result**: 
  - Menu can be opened via keyboard
  - All menu items are keyboard accessible
  - Screen reader can read menu options
  - Focus indicators are visible
- **Status**: pending
- **Notes**: -

---

## TC-031: Menu responsive design
- **Priority**: P2
- **Category**: Responsive
- **Preconditions**: 
  - Menu is accessible
- **Test Steps**:
  1. Test menu on desktop (1920x1080)
  2. Test menu on tablet (768x1024)
  3. Test menu on mobile (375x812)
  4. Verify menu display and interactions
- **Expected Result**: 
  - Menu displays correctly on all screen sizes
  - Menu items are accessible and properly sized
  - Touch interactions work on mobile/tablet
- **Status**: pending
- **Notes**: -
