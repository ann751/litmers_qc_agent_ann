# Member Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Member Management
- **Path**: `/admin/members` or `/admin/member-list`
- **Total Cases**: 26

---

## TC-023: View Member Listing page
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in
- **Test Steps**:
  1. Navigate to Member Management page
  2. Verify page loads successfully
- **Expected Result**: Member List page displays with all members; pagination visible if data exceeds page limit
- **Status**: pending
- **Notes**: Verify table structure and pagination controls

---

## TC-024: Verify Member Listing table columns
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Member Listing page open
- **Test Steps**:
  1. View Member Listing table
  2. Verify all columns are displayed
- **Expected Result**: Table displays columns: No., Membership Number, ID, Name, Email, Phone, Membership Level, Point, Date of join, Number of purchase, Amount, Status, Action (Edit)
- **Status**: pending
- **Notes**: Verify column headers match PRD specification

---

## TC-025: Search Member by Name - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one member exists
- **Test Steps**:
  1. Enter member name in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching members by name
- **Status**: pending
- **Notes**: Verify search is case-insensitive or case-sensitive as per implementation

---

## TC-026: Search Member by Name - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open
- **Test Steps**:
  1. Enter non-existent member name in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-027: Search Member by ID - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one member exists
- **Test Steps**:
  1. Enter member ID in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching members by ID
- **Status**: pending
- **Notes**: Verify search matches partial or full ID

---

## TC-028: Search Member by ID - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open
- **Test Steps**:
  1. Enter non-existent member ID in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-029: Search Member by Email - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one member exists
- **Test Steps**:
  1. Enter member email in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching members by email
- **Status**: pending
- **Notes**: Verify search matches partial or full email

---

## TC-030: Search Member by Email - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open
- **Test Steps**:
  1. Enter non-existent member email in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-031: Search Member by Phone - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one member exists
- **Test Steps**:
  1. Enter member phone in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching members by phone
- **Status**: pending
- **Notes**: Verify search matches partial or full phone number

---

## TC-032: Search Member by Phone - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open
- **Test Steps**:
  1. Enter non-existent member phone in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-033: Sort Members by Status - ALL
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open
- **Test Steps**:
  1. Select "ALL" status filter
- **Expected Result**: Table displays all members regardless of status
- **Status**: pending
- **Notes**: Verify filter works correctly

---

## TC-034: Sort Members by Status - Normal
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one normal status member exists
- **Test Steps**:
  1. Select "Normal" status filter
- **Expected Result**: Table displays only members with Normal status
- **Status**: pending
- **Notes**: Verify only Normal status members are shown

---

## TC-035: Sort Members by Status - Stop
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one stop status member exists
- **Test Steps**:
  1. Select "Stop" status filter
- **Expected Result**: Table displays only members with Stop status
- **Status**: pending
- **Notes**: Verify only Stop status members are shown

---

## TC-036: Sort Members by Membership Level - Silver
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one Silver level member exists
- **Test Steps**:
  1. Select "Silver" membership level filter
- **Expected Result**: Table displays only members with Silver membership level
- **Status**: pending
- **Notes**: Verify only Silver level members are shown

---

## TC-037: Sort Members by Membership Level - Gold
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one Gold level member exists
- **Test Steps**:
  1. Select "Gold" membership level filter
- **Expected Result**: Table displays only members with Gold membership level
- **Status**: pending
- **Notes**: Verify only Gold level members are shown

---

## TC-038: Sort Members by Membership Level - VIP
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open; at least one VIP level member exists
- **Test Steps**:
  1. Select "VIP" membership level filter
- **Expected Result**: Table displays only members with VIP membership level
- **Status**: pending
- **Notes**: Verify only VIP level members are shown

---

## TC-039: Open Edit Member page
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Member Listing page open; at least one member exists
- **Test Steps**:
  1. Click Edit button for a member
- **Expected Result**: Edit Member page opens; displays individual member details and order history
- **Status**: pending
- **Notes**: Verify all member information is displayed correctly

---

## TC-040: Edit Member - Valid data
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Edit Member page open
- **Test Steps**:
  1. Update Membership Level: "Gold"
  2. Update Status: "Normal"
  3. Update Point: "5000"
  4. Click Save button
- **Expected Result**: Member updated successfully; changes appear in listing; list updates immediately; toast message may be displayed (optional)
- **Status**: pending
- **Notes**: Verify all editable fields (Level, Status, Point) are updated correctly

---

## TC-041: Edit Member - Invalid email format
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Member page open
- **Test Steps**:
  1. Update Email: "invalid-email-format"
  2. Click Save button
- **Expected Result**: Validation error message displayed for Email field; form does not submit; error message shows appropriate meaning (invalid email format)
- **Status**: pending
- **Notes**: Verify email format validation works correctly

---

## TC-042: Edit Member - Duplicate email
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Member page open; another member with email "existing@example.com" already exists
- **Test Steps**:
  1. Update Email: "existing@example.com"
  2. Click Save button
- **Expected Result**: Validation error message displayed for Email field; form does not submit; error message shows appropriate meaning (duplicate email)
- **Status**: pending
- **Notes**: Verify unique email validation works correctly

---

## TC-043: Edit Member - Invalid phone format (non-numeric)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Member page open
- **Test Steps**:
  1. Update Phone: "abc123def"
  2. Click Save button
- **Expected Result**: Validation error message displayed for Phone field; form does not submit; error message shows appropriate meaning (numbers only)
- **Status**: pending
- **Notes**: Verify phone accepts numbers only

---

## TC-044: Edit Member - Duplicate phone
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Member page open; another member with phone "01012345678" already exists
- **Test Steps**:
  1. Update Phone: "01012345678"
  2. Click Save button
- **Expected Result**: Validation error message displayed for Phone field; form does not submit; error message shows appropriate meaning (duplicate phone)
- **Status**: pending
- **Notes**: Verify unique phone validation works correctly

---

## TC-045: Edit Member - Invalid point format (non-numeric)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Member page open
- **Test Steps**:
  1. Update Point: "abc123"
  2. Click Save button
- **Expected Result**: Validation error message displayed for Point field; form does not submit; error message shows appropriate meaning (numbers only)
- **Status**: pending
- **Notes**: Verify point accepts numbers only

---

## TC-046: Edit Member - Cancel action
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Member page open
- **Test Steps**:
  1. Update Membership Level: "Gold"
  2. Update Status: "Normal"
  3. Update Point: "5000"
  4. Click Cancel button
- **Expected Result**: Form closes; no changes saved; returns to listing page; changes are discarded
- **Status**: pending
- **Notes**: Verify Cancel button works correctly

---

## TC-047: Pagination - Navigate to next page
- **Priority**: P2
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Member Listing page open; more than one page of members exists
- **Test Steps**:
  1. Click next page button or page number
- **Expected Result**: Next page of members displayed; pagination controls update correctly
- **Status**: pending
- **Notes**: Verify pagination handles large datasets efficiently

---

## TC-048: Search and Filter combination
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Member Listing page open
- **Test Steps**:
  1. Select filter: "Normal" status
  2. Select filter: "Gold" membership level
  3. Enter search term: "admin"
  4. Verify results
- **Expected Result**: Table displays only Normal status, Gold level members matching search term; search and filter work together
- **Status**: pending
- **Notes**: Verify search and filter can be used simultaneously

---

