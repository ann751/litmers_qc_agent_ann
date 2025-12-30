# Administrator Account Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Administrator Account Management
- **Path**: `/admin/administrators` or `/admin/accounts`
- **Total Cases**: 22

---

## TC-001: View Administrator Account Listing page
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in
- **Test Steps**:
  1. Navigate to Administrator Account Management page
  2. Verify page loads successfully
- **Expected Result**: Permission List page displays with all Administrators; pagination visible if data exceeds page limit
- **Status**: pending
- **Notes**: Verify table structure and pagination controls

---

## TC-002: Verify Administrator Account Listing table columns
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Administrator Account Listing page open
- **Test Steps**:
  1. View Administrator Account Listing table
  2. Verify all columns are displayed
- **Expected Result**: Table displays columns: No., Name, Email, Registration Date, Status, Action (permission settings, change status)
- **Status**: pending
- **Notes**: Verify column headers match PRD specification

---

## TC-003: Search Administrator by Name - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one administrator exists
- **Test Steps**:
  1. Enter administrator name in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching administrators by name
- **Status**: pending
- **Notes**: Verify search is case-insensitive or case-sensitive as per implementation

---

## TC-004: Search Administrator by Name - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open
- **Test Steps**:
  1. Enter non-existent administrator name in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-005: Search Administrator by Email - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one administrator exists
- **Test Steps**:
  1. Enter administrator email in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching administrators by email
- **Status**: pending
- **Notes**: Verify search matches partial or full email

---

## TC-006: Search Administrator by Email - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open
- **Test Steps**:
  1. Enter non-existent administrator email in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-007: Filter Administrators by ALL status
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open
- **Test Steps**:
  1. Select "ALL" filter option
- **Expected Result**: Table displays all administrators regardless of status
- **Status**: pending
- **Notes**: Verify filter works correctly

---

## TC-008: Filter Administrators by Active status
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one active administrator exists
- **Test Steps**:
  1. Select "Active" filter option
- **Expected Result**: Table displays only active administrators
- **Status**: pending
- **Notes**: Verify only active status administrators are shown

---

## TC-009: Filter Administrators by InActive status
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one inactive administrator exists
- **Test Steps**:
  1. Select "InActive" filter option
- **Expected Result**: Table displays only inactive administrators
- **Status**: pending
- **Notes**: Verify only inactive status administrators are shown

---

## TC-010: Open permission settings
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one administrator exists
- **Test Steps**:
  1. Click permission settings button for an administrator
- **Expected Result**: Permission settings modal/page opens
- **Status**: pending
- **Notes**: Verify permission settings interface is accessible

---

## TC-011: Change administrator status from Active to Inactive
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one active administrator exists
- **Test Steps**:
  1. Click change status button for an active administrator
- **Expected Result**: Administrator status changes from Active to Inactive; status updates immediately in table
- **Status**: pending
- **Notes**: Verify status change is reflected immediately

---

## TC-012: Change administrator status from Inactive to Active
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one inactive administrator exists
- **Test Steps**:
  1. Click change status button for an inactive administrator
- **Expected Result**: Administrator status changes from Inactive to Active; status updates immediately in table
- **Status**: pending
- **Notes**: Verify status change is reflected immediately

---

## TC-013: Create Administrator Account - Valid data
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Administrator Account Listing page open
- **Test Steps**:
  1. Click Create button or navigate to create form
  2. Enter Name: "Test Admin"
  3. Enter Email: "testadmin@example.com"
  4. Select Role: "Administrator"
  5. Click Save button
- **Expected Result**: Administrator account created successfully; new account appears in listing; list updates immediately; toast message may be displayed (optional)
- **Status**: pending
- **Notes**: Verify all fields are saved correctly

---

## TC-014: Administrator Account - Empty Name field validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create/Edit Administrator Account form open
- **Test Steps**:
  **For Create Form:**
  1. Leave Name field empty
  2. Enter Email: "testadmin@example.com"
  3. Select Role: "Administrator"
  4. Click Save button
  **For Edit Form:**
  1. Clear Name field (make it empty)
  2. Keep Role selected
  3. Click Save button
- **Expected Result**: Validation error message displayed for Name field in both Create and Edit forms; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information) for both Create and Edit forms

---

## TC-015: Create Administrator Account - Empty Email field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Administrator Account form open
- **Test Steps**:
  1. Enter Name: "Test Admin"
  2. Leave Email field empty
  3. Select Role: "Administrator"
  4. Click Save button
- **Expected Result**: Validation error message displayed for Email field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-016: Administrator Account - Empty Role field validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create/Edit Administrator Account form open
- **Test Steps**:
  **For Create Form:**
  1. Enter Name: "Test Admin"
  2. Enter Email: "testadmin@example.com"
  3. Leave Role field empty/unselected
  4. Click Save button
  **For Edit Form:**
  1. Keep Name field filled
  2. Clear/unselect Role field
  3. Click Save button
- **Expected Result**: Validation error message displayed for Role field in both Create and Edit forms; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information) for both Create and Edit forms

---

## TC-017: Create Administrator Account - Invalid email format
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Administrator Account form open
- **Test Steps**:
  1. Enter Name: "Test Admin"
  2. Enter Email: "invalid-email-format"
  3. Select Role: "Administrator"
  4. Click Save button
- **Expected Result**: Validation error message displayed for Email field; form does not submit; error message shows appropriate meaning (invalid email format)
- **Status**: pending
- **Notes**: Verify email format validation works correctly

---

## TC-018: Create Administrator Account - Duplicate email
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Administrator Account form open; administrator with email "existing@example.com" already exists
- **Test Steps**:
  1. Enter Name: "Test Admin"
  2. Enter Email: "existing@example.com"
  3. Select Role: "Administrator"
  4. Click Save button
- **Expected Result**: Validation error message displayed for Email field; form does not submit; error message shows appropriate meaning (duplicate email)
- **Status**: pending
- **Notes**: Verify unique email validation works correctly

---

## TC-019: Administrator Account - Cancel action
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Create/Edit Administrator Account form open
- **Test Steps**:
  **For Create Form:**
  1. Enter Name: "Test Admin"
  2. Enter Email: "testadmin@example.com"
  3. Select Role: "Administrator"
  4. Click Cancel button
  **For Edit Form:**
  1. Update Name: "Updated Admin Name"
  2. Update Role: "Super Administrator"
  3. Click Cancel button
- **Expected Result**: Form closes; no changes saved (no account created for Create, no updates for Edit); returns to listing page; changes are discarded
- **Status**: pending
- **Notes**: Verify Cancel button works correctly for both Create and Edit forms

---

## TC-020: Edit Administrator Account - Valid data
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; at least one administrator exists
- **Test Steps**:
  1. Click Edit button for an administrator
  2. Update Name: "Updated Admin Name"
  3. Update Role: "Super Administrator"
  4. Click Save button
- **Expected Result**: Administrator account updated successfully; changes appear in listing; list updates immediately; toast message may be displayed (optional)
- **Status**: pending
- **Notes**: Verify all editable fields are updated correctly

---

## TC-021: Pagination - Navigate to next page
- **Priority**: P2
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Administrator Account Listing page open; more than one page of administrators exists
- **Test Steps**:
  1. Click next page button or page number
- **Expected Result**: Next page of administrators displayed; pagination controls update correctly
- **Status**: pending
- **Notes**: Verify pagination handles large datasets efficiently

---

## TC-022: Search and Filter combination
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Administrator Account Listing page open
- **Test Steps**:
  1. Select filter: "Active"
  2. Enter search term: "admin"
  3. Verify results
- **Expected Result**: Table displays only active administrators matching search term; search and filter work together
- **Status**: pending
- **Notes**: Verify search and filter can be used simultaneously

---

