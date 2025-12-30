# Crematorium Management - Approval Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Crematorium Management - Approval (화장터 관리 - 승인)
- **Path**: https://www.jpdali.com/admin/crematoriums/approval
- **Total Cases**: 9

---

## TC-036: Approved crematorium list loads
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval`.
  2. Observe list structure.
  3. Verify table columns displayed: NO, Crematorium Name, Contact Number, Email, Representative Name, Registration Date, Action: Edit.
  4. Verify pagination controls if crematoriums exceed one page.
- **Expected Result**: Open Crematorium Management page → see all approved crematoriums in a paginated table; table columns displayed correctly: NO, Crematorium Name, Contact Number, Email, Representative Name, Registration Date, Action: Edit; pagination controls appear when data exceeds one page.
- **Status**: pending
- **Notes**: Verify list shows all approved crematoriums; verify all required columns are displayed.

---

## TC-037: Crematorium list sorting
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple approved crematoriums.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval`.
  2. Select sort by Latest registration.
  3. Verify list sorted correctly.
  4. Select sort by Oldest registration.
  5. Verify list sorted correctly.
- **Expected Result**: Sort by Latest / Oldest registration → list sorted correctly; list order changes according to selected option.
- **Status**: pending
- **Notes**: Verify sorting works correctly; verify list updates immediately when sort option is changed.

---

## TC-038: Crematorium search by Name, Contact, Email
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; approved crematoriums exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval`.
  2. Enter search keyword matching Name (Crematorium Name).
  3. Verify list filtered correctly.
  4. Clear search and enter search keyword matching Contact.
  5. Verify list filtered correctly.
  6. Clear search and enter search keyword matching Email.
  7. Verify list filtered correctly.
- **Expected Result**: Search by Name / Contact / Email → list filtered correctly; list shows only matching crematoriums for each search field.
- **Status**: pending
- **Notes**: Verify search is case-insensitive and handles partial matches; verify search can be cleared and reapplied.

---

## TC-039: View crematorium details
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in; approved crematorium exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval`.
  2. Click "View" button on a crematorium.
  3. Verify crematorium detail page opened.
  4. View company info → verify company information visible.
  5. View crematorium basic info → verify basic crematorium details visible.
  6. View furnace list → verify furnace information visible.
  7. View operating hours → verify operating hours visible.
- **Expected Result**: Click "View" → crematorium detail page opened; company info visible; crematorium basic info visible; furnace list visible; operating hours visible; all information is readable.
- **Status**: pending
- **Notes**: Verify all crematorium details are displayed correctly; verify information is organized clearly into sections.

---

## TC-040: Edit crematorium - Open edit page
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in; approved crematorium exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval`.
  2. Click "Manage" button on a crematorium.
  3. Verify crematorium edit page opened.
  4. Verify editable sections are accessible: company info, crematorium basic info, furnace list, operating hours.
- **Expected Result**: Click "Manage" → crematorium edit page opened; editable sections accessible: company info, crematorium basic info, furnace list, operating hours.
- **Status**: pending
- **Notes**: Verify all sections are accessible and editable.

---

## TC-041: Edit crematorium company info and verify changes
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; crematorium edit page open.
- **Test Steps**:
  1. Navigate to crematorium edit page via "Manage" button.
  2. Edit company info fields.
  3. Click Save button.
  4. Verify redirected back to list or detail page.
  5. Verify changes reflected in detail page (click "View").
  6. Verify changes reflected in list page.
- **Expected Result**: Edit company info → Save → changes reflected in detail and list; company info updated successfully; changes visible in detail page and list page.
- **Status**: pending
- **Notes**: Verify data persists after page refresh; verify changes are reflected in both detail and list views.

---

## TC-042: Edit crematorium basic info, furnace list, operating hours and verify changes
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; crematorium edit page open.
- **Test Steps**:
  1. Navigate to crematorium edit page via "Manage" button.
  2. Edit crematorium basic info.
  3. Edit furnace list (add/remove furnaces).
  4. Edit operating hours.
  5. Click Save button.
  6. Verify redirected back to list or detail page.
  7. Verify changes reflected in detail page (click "View").
  8. Verify updated furnace list visible.
  9. Verify updated operating hours visible.
- **Expected Result**: Edit crematorium basic info → Save → changes reflected in detail and list; Edit furnace list → Save → updated furnace list visible; Edit operating hours → Save → updated operating hours visible; all changes saved successfully.
- **Status**: pending
- **Notes**: Verify all sections can be edited independently; verify changes are reflected in detail and list views.

---

## TC-043: Cancel edit crematorium action
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; crematorium edit page open.
- **Test Steps**:
  1. Navigate to crematorium edit page via "Manage" button.
  2. Edit company info fields.
  3. Edit crematorium basic info.
  4. Edit furnace list.
  5. Edit operating hours.
  6. Click Cancel button.
  7. Verify redirected back to list or detail page.
  8. Verify no changes applied (original crematorium data unchanged).
  9. Click "Manage" again on the same crematorium.
  10. Verify original data is still displayed (nothing changed).
- **Expected Result**: Cancel Edit → no changes applied; redirected back to list; original crematorium data unchanged; when editing again, original data is displayed.
- **Status**: pending
- **Notes**: Verify crematorium data is not modified when Cancel is clicked; verify changes are not saved.

---

## TC-043A: Multi selection delete crematoriums - Confirm "Yes"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple approved crematoriums exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval`.
  2. Select multiple crematoriums using checkboxes.
  3. Verify items selected for bulk action.
  4. Click Delete button (Multi selection).
  5. Verify confirmation popup displayed.
  6. Click "Yes" button to confirm.
  7. Verify selected crematoriums are no longer visible in the list (deleted).
- **Expected Result**: Select multiple crematoriums (checkbox) → items selected for bulk action; Click Delete (Multi selection) → confirmation popup displayed; Confirm "Yes" → Crematorium record not visible (deleted); crematoriums removed from list.
- **Status**: pending
- **Notes**: Verify all selected crematoriums are deleted in one action; verify deleted crematoriums cannot be restored.

---

## TC-043B: Multi selection delete crematoriums - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple approved crematoriums exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval`.
  2. Select multiple crematoriums using checkboxes.
  3. Verify items selected for bulk action.
  4. Click Delete button (Multi selection).
  5. Verify confirmation popup displayed.
  6. Click "Cancel" button in confirmation popup.
  7. Verify popup closed.
  8. Verify selected crematoriums are still visible in the list.
  9. Verify nothing changed (crematorium data unchanged).
- **Expected Result**: Select multiple crematoriums (checkbox) → items selected for bulk action; Click Delete (Multi selection) → confirmation popup displayed; Cancel → Crematorium still visible; popup closed; crematorium data unchanged.
- **Status**: pending
- **Notes**: Verify crematoriums are not deleted when Cancel is clicked; verify crematorium data is unchanged; verify "Crematorium still visible" as per PRD.

---

