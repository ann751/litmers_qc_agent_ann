# Host Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Host Management (호스트 관리)
- **Path**: https://www.jpdali.com/admin/members/host-list
- **Total Cases**: 7

---

## TC-019: Host list loads with required columns
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-list`.
  2. Observe table structure.
  3. Verify table columns displayed: No., Company Name, Phone Number, Email, Representative Name, Join Date, Action: Edit.
  4. Verify pagination controls if hosts exceed one page.
- **Expected Result**: Open Host List page → see all approved hosts; table columns displayed correctly: No., Company Name, Phone Number, Email, Representative Name, Join Date, Action: Edit; pagination controls appear when data exceeds one page; data loads correctly.
- **Status**: pending
- **Notes**: Verify pagination appears if data exceeds one page; verify all required columns are displayed.

---

## TC-020: Host list sorting by Created Date (Oldest or Newest)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple hosts with different join dates.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-list`.
  2. Select sort by Oldest registration.
  3. Verify list sorted correctly.
  4. Select sort by Newest registration.
  5. Verify list sorted correctly.
- **Expected Result**: Sort by Created Date: Oldest or Newest → list sorted correctly; list order changes according to selected option.
- **Status**: pending
- **Notes**: Verify sorting works correctly; verify list updates immediately when sort option is changed.

---

## TC-021: Host search by Name, Phone, Email
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; hosts exist in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-list`.
  2. Enter search keyword matching Name.
  3. Verify list filtered correctly.
  4. Clear search and enter search keyword matching Phone.
  5. Verify list filtered correctly.
  6. Clear search and enter search keyword matching Email.
  7. Verify list filtered correctly.
- **Expected Result**: Search by Name / Phone / Email → list filtered correctly; list shows only matching hosts for each search field.
- **Status**: pending
- **Notes**: Verify search is case-insensitive and handles partial matches; verify search can be cleared and reapplied.

---

## TC-022: View and Edit host detail
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; host exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-list`.
  2. Click "Edit" button on a host.
  3. Verify Host Detail Modal opened.
  4. View host info → verify Company Name, Phone Number, Email, Company Address, Representative Name, Phone Number visible.
  5. Verify fields are editable.
  6. Modify Company Name field.
  7. Modify Phone Number field.
  8. Modify Email field.
  9. Modify Company Address field.
  10. Modify Representative Name field.
  11. Modify Representative Phone Number field.
  12. Click Save button.
  13. Verify changes reflected in host list.
- **Expected Result**: Click "Edit" → Host Detail Modal opened; View host info → Company Name, Phone Number, Email, Company Address, Representative Name, Phone Number visible; Fields are editable; Edit fields → Save → changes reflected in host list; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify data persists after page refresh; verify all fields can be edited.

---

## TC-023: Edit host form validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; edit host modal/form open.
- **Test Steps**:
  1. Clear Name field and attempt to save.
  2. Enter invalid email format and attempt to save.
  3. Enter valid data and save.
- **Expected Result**: Validation errors displayed for empty required fields and invalid email; save blocked until fields are corrected; valid data saves successfully.
- **Status**: pending
- **Notes**: Verify error messages are clear and actionable.

---


## TC-024: Multi selection delete hosts - Confirm "Yes"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple hosts exist in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-list`.
  2. Select multiple hosts using checkboxes.
  3. Verify items selected for bulk action.
  4. Click Delete button (Multi selection).
  5. Verify confirmation popup displayed.
  6. Click "Yes" button to confirm.
  7. Verify selected hosts are no longer visible in the list (deleted).
- **Expected Result**: Select multiple hosts (checkbox) → items selected for bulk action; Click Delete (Multi selection) → confirmation popup displayed; Confirm "Yes" → Host record not visible (deleted); hosts removed from list.
- **Status**: pending
- **Notes**: Verify all selected hosts are deleted in one action; verify deleted hosts cannot be restored.

---

## TC-025: Multi selection delete hosts - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple hosts exist in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-list`.
  2. Select multiple hosts using checkboxes.
  3. Verify items selected for bulk action.
  4. Click Delete button (Multi selection).
  5. Verify confirmation popup displayed.
  6. Click "Cancel" button in confirmation popup.
  7. Verify popup closed.
  8. Verify selected hosts are still visible in the list.
  9. Verify nothing changed (host data unchanged).
- **Expected Result**: Select multiple hosts (checkbox) → items selected for bulk action; Click Delete (Multi selection) → confirmation popup displayed; Cancel → Host still visible; popup closed; host data unchanged.
- **Status**: pending
- **Notes**: Verify hosts are not deleted when Cancel is clicked; verify host data is unchanged; verify "Host still visible" as per PRD.

---

## TC-027: Host list pagination
- **Priority**: P2
- **Category**: Navigation
- **Preconditions**: Admin logged in; hosts exceed one page.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-list`.
  2. Verify pagination controls appear.
  3. Navigate to next page.
  4. Navigate to previous page.
- **Expected Result**: Pagination controls work correctly; data loads for each page; page number updates correctly.
- **Status**: pending
- **Notes**: Verify data consistency across pages.

---

