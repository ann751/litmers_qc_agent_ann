# Notice Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Notice Management (공지사항 관리)
- **Path**: https://www.jpdali.com/admin/announcements
- **Total Cases**: 12

---

## TC-011: Notice list loads with required columns
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Observe notice list structure and columns.
  3. Verify pagination controls if notices exceed one page.
- **Expected Result**: Notice list displays correctly; paginated list showing No, Notice Title, Display Status (ON/OFF), Created Date, Action (Edit); pagination controls appear when data exceeds one page; notices load successfully.
- **Status**: pending
- **Notes**: Verify pagination navigation works (next/previous page); verify all required columns (No, Notice Title, Display Status, Created Date, Action) are displayed.

---

## TC-011A: Notice list search/filter by Title
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; notices with different titles exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Enter search keyword matching a notice's title.
  3. Press Enter or click search icon.
- **Expected Result**: List filtered to show only matching notices; clearing search restores full list.
- **Status**: pending
- **Notes**: Verify search is case-insensitive and handles partial matches.

---

## TC-012: Create new notice and verify it appears in list
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Click "Create New Notice" button.
  3. Enter Notice Title (required field).
  4. Select Target: All (or Host, or User).
  5. Toggle Fix to top ON/OFF.
  6. Enter Content in Rich Text Editor (required field).
  7. Upload File Attachment (optional).
  8. Click Save button.
  9. Verify redirected back to notice list.
  10. Verify the new notice appears in the notice list.
- **Expected Result**: Notice created successfully; redirected to list; new notice appears in the list with all fields displayed; success message displayed (if applicable); changes applied immediately.
- **Status**: pending
- **Notes**: Verify notice appears immediately in listing after create; verify all fields are displayed correctly in the list.

---

## TC-013: Create notice with required fields only
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; create notice form open.
- **Test Steps**:
  1. Enter Notice Title: "Required Fields Only" (required).
  2. Enter Content in Rich Text Editor: "Content text" (required).
  3. Leave Target, Fix to top, File Attachment empty/default.
  4. Click Save button.
- **Expected Result**: Notice created successfully with only required fields (Title and Content); optional fields (Target, Fix to top, File Attachment) use default values; changes applied immediately.
- **Status**: pending
- **Notes**: Verify which fields are required vs optional; verify Save button applies changes immediately.

---

## TC-014: Notice creation form validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; create notice form open.
- **Test Steps**:
  1. Leave Notice Title field empty and attempt to save.
  2. Leave Content field (Rich Text Editor) empty and attempt to save.
  3. Enter valid Notice Title and Content, then save.
- **Expected Result**: Validation errors displayed for empty required fields (Title and Content); save blocked until required fields are filled; valid data saves successfully.
- **Status**: pending
- **Notes**: Verify error messages are clear and actionable; verify Rich Text Editor validation works correctly.

---

## TC-015: Edit existing notice and verify changes reflected in list and detail
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; notice exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Click "Edit" button on an existing notice.
  3. Modify Notice Title field.
  4. Modify Target selection (change to All, Host, or User).
  5. Toggle Fix to top ON/OFF.
  6. Modify Content in Rich Text Editor.
  7. Modify File Attachment (upload new file or remove existing).
  8. Click Save button.
  9. Verify redirected back to notice list.
  10. Verify changes are reflected in the notice list.
  11. Click "Edit" again on the same notice.
  12. Verify changes are reflected in detail view (Edit Page).
- **Expected Result**: Edit Page opens; changes saved successfully; redirected to list; notice list reflects updated values; changes reflected in detail view when editing again; success message displayed (if applicable); changes applied immediately.
- **Status**: pending
- **Notes**: Verify data persists after page refresh; verify Rich Text Editor changes are preserved; verify Target and Fix to top changes are saved correctly.

---

## TC-016: Cancel edit notice action
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; notice exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Click "Edit" button on an existing notice.
  3. Modify Notice Title.
  4. Modify Target selection.
  5. Toggle Fix to top ON/OFF.
  6. Modify Content in Rich Text Editor.
  7. Modify File Attachment.
  8. Click Cancel button.
  9. Verify redirected back to notice list.
  10. Verify no changes applied (original notice data unchanged).
  11. Click "Edit" again on the same notice.
  12. Verify original data is still displayed (nothing changed).
- **Expected Result**: Edit Page opens; Cancel button works; redirected to list; original notice data unchanged; when editing again, original data is displayed; "no changes applied" as per PRD.
- **Status**: pending
- **Notes**: Verify notice data is not modified when Cancel is clicked; verify changes are not saved.

---

## TC-017: Multi selection delete notices with confirmation - Confirm "Delete"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple notices exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Select multiple notices using checkboxes.
  3. Click Delete button (batch delete).
  4. Verify confirmation modal appears.
  5. Verify confirmation message and warning: "Deleted notices cannot be restored".
  6. Click "Delete" button to confirm.
  7. Verify selected notices are no longer visible in the list (deleted permanently).
- **Expected Result**: Confirmation modal appears with warning message; selected notices deleted permanently after confirming "Delete"; notices not visible in list; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify all selected notices are deleted in one action; verify deleted notices cannot be restored.

---

## TC-018: Multi selection delete notices with confirmation - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple notices exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Select multiple notices using checkboxes.
  3. Click Delete button (batch delete).
  4. Verify confirmation modal appears.
  5. Click "Cancel" button in confirmation modal.
  6. Verify selected notices are still visible in the list.
  7. Verify nothing changed (notice data unchanged).
- **Expected Result**: Confirmation modal appears; delete action cancelled after clicking Cancel; notices remain visible in list; modal closed; notice data unchanged.
- **Status**: pending
- **Notes**: Verify notices are not deleted when Cancel is clicked; verify notice data is unchanged; verify "notice still visible" as per PRD.

---

## TC-019: Toggle notice display status ON/OFF
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; notice exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Observe Display Status column showing ON/OFF.
  3. Toggle Display Status of a notice from OFF to ON.
  4. Verify notice visibility updated immediately in service.
  5. Toggle Display Status of a notice from ON to OFF.
  6. Verify notice visibility updated immediately in service.
- **Expected Result**: Display Status changes correctly; status reflected in list immediately; notice visibility updated immediately in service; status persists after page refresh.
- **Status**: pending
- **Notes**: Verify status toggle works correctly; verify changes are applied immediately; verify visibility updated immediately in service as per PRD.

---

## TC-020: Cancel create notice action
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; create notice form open.
- **Test Steps**:
  1. Enter Notice Title and Content in create form.
  2. Click Cancel button.
  3. Verify redirected back to notice list.
  4. Verify no notice created.
- **Expected Result**: Create action cancelled; form closed; redirected to list; no notice created; form data not saved.
- **Status**: pending
- **Notes**: Verify form data is not saved when Cancel is clicked.

---

## TC-021: Notice list pagination
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Admin logged in; multiple notices exist (more than one page).
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements`.
  2. Observe pagination controls (if visible).
  3. Click next page button (if available).
  4. Verify notices on next page are displayed correctly.
  5. Click previous page button.
  6. Verify notices on previous page are displayed correctly.
- **Expected Result**: Pagination controls visible when data exceeds one page; next page displays notices correctly; previous page displays notices correctly; all columns (No, Notice Title, Display Status, Created Date, Action) displayed on all pages.
- **Status**: pending
- **Notes**: Verify pagination works correctly; verify all columns are displayed on each page.

---
