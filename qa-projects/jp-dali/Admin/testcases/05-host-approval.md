# Host Approval Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Host Approval (호스트 가입 승인)
- **Path**: https://www.jpdali.com/admin/members/host-approval
- **Total Cases**: 11

---

## TC-028: Host approval list loads
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Observe list structure.
- **Expected Result**: Host approval list displays correctly; pending host registrations shown.
- **Status**: pending
- **Notes**: Verify list shows hosts waiting for approval.

---

## TC-029: Host approval list sorting
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple pending hosts.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Click sorting option (Oldest or Newest).
  3. Observe list order.
- **Expected Result**: List sorted correctly by date according to selected option.
- **Status**: pending
- **Notes**: Verify sorting works correctly.

---

## TC-030: Host approval keyword search
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; pending hosts exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Enter search keyword (Company Name, Email, or Representative Name) in search field.
  3. Press Enter or click search icon.
- **Expected Result**: List filtered to show only matching hosts; search works for Company Name, Email, and Representative Name fields.
- **Status**: pending
- **Notes**: Verify search is case-insensitive and handles partial matches.

---

## TC-030A: View host detail modal with full company info
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: Admin logged in; pending host exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Click "Edit" or "Detail" button on a host.
  3. Observe modal content.
- **Expected Result**: Modal opens displaying full company information: Company Name, Company Phone, Company Address, Representative Name, Representative Phone, Email; all fields are visible and readable.
- **Status**: pending
- **Notes**: Verify modal displays all required company information fields.

---

## TC-031: Approve host individually with confirmation
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending host exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Click "Approve" button on a host.
  3. Verify confirmation popup appears.
  4. Verify confirmation message: "Approve this host account? The host will be able to use the service immediately after approval."
  5. Click confirm/approve in popup.
  6. Verify host is removed from approval list.
  7. Navigate to Host List page.
- **Expected Result**: Confirmation popup appears with correct message; host approved successfully after confirmation; removed from approval list; automatically moved to Approved Host List; success message displayed.
- **Status**: pending
- **Notes**: Verify confirmation popup requires admin confirmation before applying action; verify host appears in Host Management page after approval.

---

## TC-032: Reject host individually
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending host exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Click "Reject" button on a host.
  3. Verify host is removed from approval list.
- **Expected Result**: Host rejected successfully; removed from approval list; does not appear in Host List; success message displayed.
- **Status**: pending
- **Notes**: Verify rejected host status is updated.

---

## TC-033: Multi-select approve hosts
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple pending hosts exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Select multiple hosts using checkboxes.
  3. Click batch approve button.
  4. Confirm approval.
- **Expected Result**: All selected hosts approved successfully; removed from approval list; moved to Host List; success message displayed.
- **Status**: pending
- **Notes**: Verify all selected hosts are processed in one action.

---

## TC-034: Multi-select reject hosts
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple pending hosts exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Select multiple hosts using checkboxes.
  3. Click batch reject button.
  4. Confirm rejection.
- **Expected Result**: All selected hosts rejected successfully; removed from approval list; success message displayed.
- **Status**: pending
- **Notes**: Verify all selected hosts are processed in one action.

---

## TC-035: Delete host from approval list
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending host exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Click delete action on a host (individually or multi-select).
  3. Verify confirmation popup appears.
  4. Click "Yes" to confirm deletion.
- **Expected Result**: Confirmation popup appears; host deleted successfully after confirmation; removed from approval list; success message displayed.
- **Status**: pending
- **Notes**: Verify deleted host cannot be restored; verify "No" button keeps host in list.

---

## TC-035A: Cancel delete host from approval list
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending host exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Click delete action on a host.
  3. Verify confirmation popup appears with warning message.
  4. Click "No" or "Cancel" button in popup.
  5. Verify host is still visible in the approval list.
- **Expected Result**: Confirmation popup closes; host remains visible in approval list; no deletion occurs; host status unchanged.
- **Status**: pending
- **Notes**: Verify host data is unchanged and still appears in the table after canceling delete.

---

## TC-036: Cancel host approval action
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; pending host exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Click "Approve" button on a host.
  3. Verify confirmation popup appears.
  4. Click "Cancel" or "No" in confirmation popup.
- **Expected Result**: Confirmation popup closes; host remains in approval list; no approval action occurs; host status unchanged.
- **Status**: pending
- **Notes**: Verify canceling approval does not change host status.

---

