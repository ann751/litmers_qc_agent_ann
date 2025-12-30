# My Page Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: My Page
- **Path**: https://www.jpdali.com/host/my-page
- **Total Cases**: 14

---

## TC-H027: My Page loads with profile section
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Verify Profile Section is displayed.
  3. Verify Name is displayed.
  4. Verify Phone is displayed.
  5. Verify Email is displayed.
  6. Verify Host Status Badge is displayed.
  7. Verify Edit Profile icon is displayed.
  8. Verify Change Password option is available.
- **Expected Result**: My Page loads; Profile Section displayed with Name, Phone, Email, Host Status Badge, Edit Profile icon, Change Password option; all information is accurate.
- **Status**: pending
- **Notes**: Verify profile information matches logged-in host. Verify status badge shows correct status. Verify phone and change password are displayed.

---

## TC-H028: Host Status Badge displays correct status
- **Priority**: P1
- **Category**: Data
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Verify Host Status Badge displays one of:
     - "Crematorium Not Registered" (if no crematorium registered)
     - "Pending Approval" (if crematorium submitted but not approved)
     - "Approved" (if crematorium approved)
  3. Verify badge matches actual host status.
- **Expected Result**: Host Status Badge displays correct status based on crematorium registration state; badge updates when status changes.
- **Status**: pending
- **Notes**: Verify status badge reflects actual state. Verify badge updates correctly.

---

## TC-H029: Edit Profile functionality
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Click Edit Profile icon.
  3. Verify Profile Edit Page/Modal opens.
  4. Verify editable fields: Name, Phone, Email, Avatar (optional).
  5. Edit Name field.
  6. Edit Phone field.
  7. Save changes.
  8. Verify changes are reflected in Profile Section immediately.
  9. Refresh page.
  10. Verify changes persist.
- **Expected Result**: Edit Profile icon navigates to Profile Edit Page; editable fields displayed (Name, Phone, Email, Avatar); changes saved and reflected in Profile Section immediately; changes persist after refresh; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify edit functionality works correctly. Verify changes persist. Verify phone field can be edited.

---

## TC-H030: My Reservation - With crematorium registered
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; crematorium registered and approved.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Click "My Reservation" menu item.
  3. Verify navigates to reservation list page.
  4. Verify reservation list is displayed.
  5. Verify no modal is shown.
- **Expected Result**: My Reservation menu item navigates to reservation list; reservation list displayed correctly; no modal shown when crematorium is registered.
- **Status**: pending
- **Notes**: Verify navigation works when crematorium is registered. Verify reservation list displays correctly.

---

## TC-H031: My Reservation - Without crematorium registered
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; no crematorium registered.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Click "My Reservation" menu item.
  3. Verify modal is displayed.
  4. Verify message: "Please enter your crematorium information to use the service."
  5. Verify buttons: Cancel / Confirm.
  6. Click Cancel.
  7. Verify modal closes, remains on My Page.
  8. Click "My Reservation" again.
  9. Click Confirm.
  10. Verify navigates to Crematorium Registration Page.
- **Expected Result**: When crematorium not registered, clicking My Reservation shows modal with message "Please enter your crematorium information to use the service."; Cancel closes modal; Confirm navigates to Crematorium Registration Page; host cannot access reservation pages without registered crematorium.
- **Status**: pending
- **Notes**: Verify modal only shows when crematorium not registered. Verify message matches PRD exactly. Verify navigation works correctly.

---

## TC-H032: My Crematorium - View and edit
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Host logged in; crematorium registered (approved or pending).
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Click "My Crematorium" menu item.
  3. Verify crematorium data is displayed.
  4. Verify crematorium management/edit page opens.
  5. Edit crematorium details.
  6. Submit changes.
  7. Verify changes are submitted for admin approval.
  8. Verify status shows "Pending Approval" for changes.
  9. Verify changes are not visible yet.
  10. (Admin approves changes - manual step)
  11. Refresh page or navigate back to My Crematorium.
  12. Verify changes are now visible after admin approval.
- **Expected Result**: My Crematorium displays crematorium data; host can change data; changes submitted for admin approval; status updated to "Pending Approval"; changes not visible until admin approves; after admin approval, changes become visible and reflected.
- **Status**: pending
- **Notes**: Verify changes require admin approval. Verify status updates correctly. Verify changes become visible after admin approval.

---

## TC-H033: My Crematorium - Changes require approval
- **Priority**: P1
- **Category**: Flow
- **Preconditions**: Host logged in; crematorium registered and approved.
- **Test Steps**:
  1. Navigate to My Page → My Crematorium.
  2. Edit crematorium information.
  3. Submit changes.
  4. Verify success message indicates approval required.
  5. Verify changes are not immediately visible.
  6. Verify status shows "Pending Approval".
  7. (Admin approves changes - manual step)
  8. Verify changes become visible after approval.
- **Expected Result**: Crematorium changes submitted for admin approval; changes not visible until approved; status shows "Pending Approval"; after admin approval, changes become visible.
- **Status**: pending
- **Notes**: Verify approval flow works correctly. Verify changes are queued for approval.

---

## TC-H034: My Company Information - Edit freely
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Click "My Company Information" menu item.
  3. Verify company information edit page/modal opens.
  4. Verify editable fields: Company Name, Phone, Address, Representative Name, etc.
  5. Edit company information.
  6. Save changes.
  7. Verify changes are applied immediately.
  8. Verify no approval required.
  9. Verify changes are visible immediately.
  10. Verify changes are reflected (can see the reflect).
- **Expected Result**: My Company Information opens edit page; host can change data; changes saved immediately; no admin approval required; changes visible immediately and reflected; success message displayed.
- **Status**: pending
- **Notes**: Verify immediate update works correctly. Verify no approval queue. Verify changes are reflected immediately.

---

## TC-H035: My Company Information - Immediate update verification
- **Priority**: P1
- **Category**: Data
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to My Page → My Company Information.
  2. Note current company information.
  3. Edit company information with new values.
  4. Save changes.
  5. Verify changes are saved.
  6. Refresh page.
  7. Navigate back to My Company Information.
  8. Verify changes are persisted and visible.
- **Expected Result**: Company information changes saved immediately; changes persist after page refresh; changes visible when viewing again; no approval required.
- **Status**: pending
- **Notes**: Verify data persistence. Verify immediate update works correctly.

---

## TC-H036: Logout functionality
- **Priority**: P1
- **Category**: Authentication
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Click Logout button.
  3. Verify session is cleared.
  4. Verify redirects to login page.
  5. Try to navigate back to host pages.
  6. Verify redirects to login (session cleared).
- **Expected Result**: Logout clears host session; redirects to login page; cannot access host pages after logout; session management works correctly.
- **Status**: pending
- **Notes**: Verify session is properly cleared. Verify redirect works correctly.

---

## TC-H037: UI conditional rendering based on host status
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page` with status "Not Registered".
  2. Verify UI emphasizes crematorium registration.
  3. Verify registration button is prominent.
  4. Change status to "Pending Approval" (via admin approval process).
  5. Verify UI shows disabled or limited access.
  6. Change status to "Approved" (via admin approval).
  7. Verify UI shows full access.
  8. Verify all menu items are accessible.
- **Expected Result**: UI conditionally renders based on host status; Not Registered → emphasizes registration; Pending Approval → limited access; Approved → full access; buttons and menu items reflect status.
- **Status**: pending
- **Notes**: Verify conditional rendering works correctly. Verify UI reflects status accurately.

---

## TC-H038: Profile avatar defaults to initial
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Host logged in; no avatar image uploaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Verify Profile Section displays avatar.
  3. Verify if no image uploaded, avatar defaults to initial (e.g., first letter of name).
  4. Upload avatar image.
  5. Verify avatar displays uploaded image.
- **Expected Result**: Profile avatar defaults to initial if no image uploaded; uploaded image displays correctly; avatar updates when image is uploaded.
- **Status**: pending
- **Notes**: Verify default avatar works correctly. Verify image upload works.

---

## TC-H039: Change Password functionality
- **Priority**: P1
- **Category**: Authentication
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Verify Change Password option is displayed in Profile Section.
  3. Click Change Password option.
  4. Verify Change Password page/modal opens.
  5. Enter current password.
  6. Enter new password.
  7. Confirm new password.
  8. Submit changes.
  9. Verify password is changed.
  10. Logout and login with new password.
  11. Verify login succeeds with new password.
- **Expected Result**: Change Password option is available; Change Password page/modal opens; password can be changed; changes are saved; login works with new password.
- **Status**: pending
- **Notes**: Verify change password functionality works correctly. Verify password validation.

---

## TC-H040: Withdraw account functionality
- **Priority**: P1
- **Category**: Account Management
- **Preconditions**: Host logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/my-page`.
  2. Verify Withdraw option is displayed.
  3. Click Withdraw.
  4. Verify confirmation modal is displayed.
  5. Verify modal shows warning message about account deletion.
  6. Click Cancel.
  7. Verify modal closes, account remains active.
  8. Click Withdraw again.
  9. Click Confirm in confirmation modal.
  10. Verify account is withdrawn/deleted.
  11. Verify redirects to login or home page.
  12. Try to login with withdrawn account.
  13. Verify login fails.
- **Expected Result**: Withdraw option is displayed; clicking Withdraw shows confirmation modal; Cancel closes modal; Confirm withdraws account; account is deleted; cannot login with withdrawn account.
- **Status**: pending
- **Notes**: Verify withdrawal process works correctly. Verify confirmation modal is shown. Verify account is properly deleted.

---
