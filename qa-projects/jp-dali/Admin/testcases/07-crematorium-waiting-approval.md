# Crematorium Management - Waiting for Approval Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Crematorium Management - Waiting for Approval (화장터 관리 - 승인 대기)
- **Path**: https://www.jpdali.com/admin/crematoriums/waiting-approval
- **Total Cases**: 8

---

## TC-044: Waiting approval crematorium list loads
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Observe list structure.
  3. Verify table columns displayed: NO, Crematorium Name, Contact, Email, Representative Name, Registration Date, Action.
- **Expected Result**: Open Pending Registration page → see all submitted crematorium registrations; table columns displayed correctly: NO, Crematorium Name, Contact, Email, Representative Name, Registration Date, Action; pending crematorium registrations shown.
- **Status**: pending
- **Notes**: Verify list shows crematoriums waiting for approval; verify all required columns are displayed.

---

## TC-045: Waiting approval list sorting
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple pending crematoriums.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Click sorting option (Oldest or Newest).
  3. Observe list order.
- **Expected Result**: List sorted correctly by date according to selected option.
- **Status**: pending
- **Notes**: Verify sorting works correctly.

---

## TC-046: View crematorium detail modal
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in; pending crematorium exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Click "Detail" button on a crematorium.
  3. Verify crematorium information modal opened.
  4. View company info → verify company details visible.
  5. View representative info → verify representative details visible.
  6. View crematorium info → verify crematorium data visible.
  7. View furnace options → verify furnace list visible.
  8. View operating hours → verify operating hours visible.
- **Expected Result**: Click "Detail" → crematorium information modal opened; company info visible; representative info visible; crematorium info visible; furnace options visible; operating hours visible; all information is readable.
- **Status**: pending
- **Notes**: Verify modal displays all required crematorium information sections.

---

## TC-047: Approve crematorium registration - Confirm "Yes"
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending crematorium exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Click "Approve" button on a crematorium (single).
  3. Verify approval confirmation modal displayed.
  4. Click "Yes" button to confirm.
  5. Verify crematorium is removed from waiting approval list.
  6. Navigate to Approved Crematorium Management page.
  7. Verify crematorium appears in Approved Crematorium list.
- **Expected Result**: Click "Approve" (single) → approval confirmation modal displayed; Confirm "Yes" → crematorium approved and appears in Approved Crematorium list; removed from waiting approval list; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify crematorium appears in Approved Crematorium list after approval.

---

## TC-048: Reject crematorium registration - Confirm "Yes"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending crematorium exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Click "Reject" button on a crematorium (single).
  3. Verify rejection confirmation modal displayed.
  4. Click "Yes" button to confirm.
  5. Verify crematorium is removed from waiting approval list.
  6. Navigate to Approved Crematorium Management page.
  7. Verify crematorium does not appear in Approved Crematorium list.
- **Expected Result**: Click "Reject" (single) → rejection confirmation modal displayed; Confirm "Yes" → registration rejected and does not appear in Approved Crematorium list; removed from waiting approval list; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify rejected crematorium does not appear in Approved Crematorium list.

---

## TC-049: Approve crematorium registration - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending crematorium exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Click "Approve" button on a crematorium (single).
  3. Verify approval confirmation modal displayed.
  4. Click "Cancel" button in confirmation modal.
  5. Verify modal closed.
  6. Verify crematorium remains in waiting approval list (no changes applied).
  7. Navigate to Approved Crematorium Management page.
  8. Verify crematorium does not appear in Approved Crematorium list.
- **Expected Result**: Click "Approve" (single) → approval confirmation modal displayed; Cancel → no changes applied; modal closed; crematorium remains in waiting approval list; does not appear in Approved Crematorium list.
- **Status**: pending
- **Notes**: Verify crematorium is not approved when Cancel is clicked; verify crematorium data is unchanged.

---

## TC-050: Reject crematorium registration - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending crematorium exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Click "Reject" button on a crematorium (single).
  3. Verify rejection confirmation modal displayed.
  4. Click "Cancel" button in confirmation modal.
  5. Verify modal closed.
  6. Verify crematorium remains in waiting approval list (no changes applied).
- **Expected Result**: Click "Reject" (single) → rejection confirmation modal displayed; Cancel → no changes applied; modal closed; crematorium remains in waiting approval list.
- **Status**: pending
- **Notes**: Verify crematorium is not rejected when Cancel is clicked; verify crematorium data is unchanged.

---

## TC-050A: Bulk approve crematorium registrations
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple pending crematoriums exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/waiting-approval`.
  2. Select multiple crematoriums using checkboxes.
  3. Verify items selected for bulk action.
  4. Click "Approve" button (bulk).
  5. Verify approval confirmation modal displayed.
  6. Click "Yes" button to confirm.
  7. Verify selected crematoriums are removed from waiting approval list.
  8. Navigate to Approved Crematorium Management page.
  9. Verify selected crematoriums appear in Approved Crematorium list.
- **Expected Result**: Select multiple items (checkbox) → items selected for bulk action; Click "Approve" (bulk) → approval confirmation modal displayed; Confirm "Yes" → crematoriums approved and appear in Approved Crematorium list; removed from waiting approval list.
- **Status**: pending
- **Notes**: Verify all selected crematoriums are approved in one action; verify crematoriums appear in Approved Crematorium list.

---

