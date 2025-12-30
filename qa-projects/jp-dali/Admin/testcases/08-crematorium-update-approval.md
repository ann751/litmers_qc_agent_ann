# Crematorium Info Update Approval Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Crematorium Info Update Approval (화장터 정보 수정 승인)
- **Path**: https://www.jpdali.com/admin/crematoriums/update-approval
- **Total Cases**: 8

---

## TC-051: Update approval list loads
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Observe list structure.
- **Expected Result**: Update approval list displays correctly; crematorium update requests shown.
- **Status**: pending
- **Notes**: Verify list shows crematoriums with pending updates.

---

## TC-052: Update approval list sorting
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple update requests.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Click sorting option (Oldest or Newest).
  3. Observe list order.
- **Expected Result**: List sorted correctly by date according to selected option.
- **Status**: pending
- **Notes**: Verify sorting works correctly.

---

## TC-053: Update approval search by Representative Name, Phone, Email
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; update requests exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Enter search keyword matching Representative Name.
  3. Verify list filtered correctly.
  4. Clear search and enter search keyword matching Phone.
  5. Verify list filtered correctly.
  6. Clear search and enter search keyword matching Email.
  7. Verify list filtered correctly.
- **Expected Result**: List filtered to show only matching crematoriums; search works for Representative Name, Phone, and Email fields; list filtered correctly for each search field.
- **Status**: pending
- **Notes**: Verify search is case-insensitive and handles partial matches; verify search can be cleared and reapplied.

---

## TC-054: View detail modal with highlighted updated fields
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: Admin logged in; update request exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Click "Detail" button on an update request.
  3. Observe modal content.
- **Expected Result**: Detail modal opens displaying full crematorium information; updated fields are highlighted or clearly marked; all fields are visible and readable.
- **Status**: pending
- **Notes**: Verify updated fields are visually distinct from unchanged fields.

---

## TC-055: Approve crematorium update with confirmation
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin logged in; update request exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Click "Approve" button on an update request.
  3. Verify confirmation modal appears.
  4. Click confirm/approve in modal.
  5. Verify update request is removed from list.
  6. Verify crematorium status changes.
- **Expected Result**: Confirmation modal appears before applying changes; update approved successfully after confirmation; removed from update approval list; changes visible to Host; crematorium auto moved to Management page; success message displayed.
- **Status**: pending
- **Notes**: Verify Host can see approved changes; verify confirmation modal requires admin confirmation.

---

## TC-056: Reject crematorium update with confirmation
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; update request exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Click "Reject" button on an update request.
  3. Verify confirmation modal appears.
  4. Click confirm/reject in modal.
  5. Verify update request status changes.
- **Expected Result**: Confirmation modal appears before applying changes; update rejected successfully after confirmation; status changed to "Rejected"; update request removed from list or marked as rejected; success message displayed.
- **Status**: pending
- **Notes**: Verify rejected status is clearly indicated; verify confirmation modal requires admin confirmation.

---

## TC-057: Bulk approve crematorium updates
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple update requests exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Select multiple update requests using checkboxes.
  3. Click bulk approve button.
  4. Confirm approval in modal.
- **Expected Result**: All selected update requests approved successfully; removed from update approval list; changes visible to Host; success message displayed.
- **Status**: pending
- **Notes**: Verify bulk approval processes all selected requests in one action.

---

## TC-058: Bulk reject crematorium updates
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple update requests exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/update-approval`.
  2. Select multiple update requests using checkboxes.
  3. Click bulk reject button.
  4. Confirm rejection in modal.
- **Expected Result**: All selected update requests rejected successfully; status changed to "Rejected"; removed from list or marked as rejected; success message displayed.
- **Status**: pending
- **Notes**: Verify bulk rejection processes all selected requests in one action.

---


