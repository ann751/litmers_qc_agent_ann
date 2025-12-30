# Member Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Member Management (회원 관리)
- **Path**: https://www.jpdali.com/admin/members/member-list
- **Total Cases**: 9

---

## TC-002: Member list loads with required columns
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Observe table structure.
  3. Verify table columns displayed: No., Name, Phone Number, Email, Join Date, Action.
  4. Verify pagination controls if members exceed one page.
- **Expected Result**: Open Member List page → see all users; table columns displayed correctly: No., Name, Phone Number, Email, Join Date, Action; pagination controls appear when data exceeds one page; data loads correctly.
- **Status**: pending
- **Notes**: Verify pagination appears if data exceeds one page; verify all required columns are displayed.

---

## TC-003: Member list sorting by Created Date (Oldest or Newest)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple members with different join dates.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Select sort by Oldest registration.
  3. Verify list sorted correctly.
  4. Select sort by Newest registration.
  5. Verify list sorted correctly.
- **Expected Result**: Sort by Created Date: Oldest or Newest → list sorted correctly; list order changes according to selected option.
- **Status**: pending
- **Notes**: Verify sorting works correctly; verify list updates immediately when sort option is changed.

---

## TC-004: Member search by Name, Phone, Email
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; members with distinct names, phones, emails.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Enter search keyword matching Name.
  3. Verify list filtered correctly.
  4. Clear search and enter search keyword matching Phone.
  5. Verify list filtered correctly.
  6. Clear search and enter search keyword matching Email.
  7. Verify list filtered correctly.
- **Expected Result**: Search by Name / Phone / Email → list filtered correctly; table filters to show only matching members; clearing search restores full list.
- **Status**: pending
- **Notes**: Verify case-insensitive search behavior; verify search can be cleared and reapplied.

---

## TC-005: Edit member (Name only)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; member exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Click "Manage" action on a member row.
  3. Verify Edit Member Modal opened.
  4. Verify editable fields → Name (only Name is editable).
  5. Edit Name field with new value.
  6. Click Submit/Save button.
  7. Verify changes applied in list.
  8. Click "Manage" again on the same member.
  9. Verify changes applied in modal.
- **Expected Result**: Click "Manage" → Edit Member Modal opened; Editable fields → Name; Edit Name → Submit changes → updates applied in list and modal; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify data persists after page refresh; verify only Name field is editable.

---

## TC-006: Cancel edit member action
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; member exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Click "Manage" action on a member row.
  3. Verify Edit Member Modal opened.
  4. Edit Name field with new value.
  5. Click Cancel button.
  6. Verify modal closed.
  7. Verify no changes applied (original member data unchanged).
  8. Click "Manage" again on the same member.
  9. Verify original data is still displayed (nothing changed).
- **Expected Result**: Click "Manage" → Edit Member Modal opened; Edit Name → Cancel → no changes applied; modal closed; original member data unchanged; when editing again, original data is displayed.
- **Status**: pending
- **Notes**: Verify member data is not modified when Cancel is clicked; verify changes are not saved.

---

## TC-007: Delete single member with confirmation - Confirm "Yes"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; member exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Click "Delete" button on a member (single).
  3. Verify delete confirmation popup displayed.
  4. Verify confirmation message: "Deleted accounts cannot be recovered."
  5. Click "Yes" button to confirm.
  6. Verify member removed from list permanently.
  7. Verify member is not visible after page refresh.
- **Expected Result**: Click "Delete" (single) → delete confirmation popup displayed; Confirmation message → "Deleted accounts cannot be recovered."; Confirm "Yes" → user removed from list permanently; member not visible after page refresh.
- **Status**: pending
- **Notes**: Verify member is not visible after page refresh; verify deleted member cannot be restored.

---

## TC-008: Delete single member with confirmation - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; member exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Click "Delete" button on a member (single).
  3. Verify delete confirmation popup displayed.
  4. Click "Cancel" button in popup.
  5. Verify popup closed.
  6. Verify member remains visible in the listing page.
  7. Verify nothing changed (member data unchanged).
- **Expected Result**: Click "Delete" (single) → delete confirmation popup displayed; Cancel → user remains visible; popup closed; member data unchanged.
- **Status**: pending
- **Notes**: Verify member is not deleted when Cancel is clicked; verify member data is unchanged; verify "user remains visible" as per PRD.

---

## TC-009: Delete members via multi-select - Confirm "Yes"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple members available.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Select multiple members using checkboxes.
  3. Verify users selected for batch deletion.
  4. Click "Delete" button (multi-select).
  5. Verify delete confirmation popup displayed.
  6. Verify confirmation message: "Deleted accounts cannot be recovered."
  7. Click "Yes" button to confirm.
  8. Verify selected members removed from list permanently.
- **Expected Result**: Select multiple users (checkbox) → users selected for batch deletion; Click "Delete" (multi-select) → delete confirmation popup displayed; Confirmation message → "Deleted accounts cannot be recovered."; Confirm "Yes" → users removed from list permanently; selected members not visible after page refresh.
- **Status**: pending
- **Notes**: Verify all selected members are deleted, not just one; verify deleted members cannot be restored.

---

## TC-009A: Delete members via multi-select - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple members available.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Select multiple members using checkboxes.
  3. Verify users selected for batch deletion.
  4. Click "Delete" button (multi-select).
  5. Verify delete confirmation popup displayed.
  6. Click "Cancel" button in popup.
  7. Verify popup closed.
  8. Verify selected members are still visible in the listing page.
  9. Verify nothing changed (member data unchanged).
- **Expected Result**: Select multiple users (checkbox) → users selected for batch deletion; Click "Delete" (multi-select) → delete confirmation popup displayed; Cancel → users remain visible; popup closed; member data unchanged.
- **Status**: pending
- **Notes**: Verify members are not deleted when Cancel is clicked; verify member data is unchanged; verify "users remain visible" as per PRD.

---

