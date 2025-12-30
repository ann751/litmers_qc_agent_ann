# Banner Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Banner Management (배너 관리)
- **Path**: https://www.jpdali.com/admin/banners
- **Total Cases**: 6

---

## TC-074: Banner list displays with pagination and required columns
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/banners`.
  2. Observe list structure and columns displayed.
  3. Verify pagination controls are visible (if multiple pages exist).
  4. If pagination exists, click next page button (if available).
  5. Verify banners on next page are displayed correctly.
  6. Click previous page button.
  7. Verify banners on previous page are displayed correctly.
- **Expected Result**: Banner list displays correctly; paginated table showing Image, Link columns; Action column with Edit and Delete buttons; existing banners shown with required information; pagination controls visible when data exceeds one page; pagination works correctly (next/previous page displays banners correctly); all columns (Image, Link, Action) displayed on all pages.
- **Status**: pending
- **Notes**: Verify list loads efficiently; verify Image, Link, and Action columns are displayed correctly; verify pagination behavior works correctly.

---

## TC-075: Create new banner and verify it appears in list
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/banners`.
  2. Click "Create" button.
  3. Verify redirected to Create Page.
  4. Enter Banner Title (required field).
  5. Upload Image.
  6. Click Save button.
  7. Verify redirected back to banner list.
  8. Verify the new banner appears in the banner list with Image and Link displayed.
- **Expected Result**: Create Page opens; banner created successfully; redirected to list; new banner appears in the list with Image and Link fields displayed; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify banner appears immediately in listing after create; verify Image and Link are displayed correctly in the list.

---

## TC-076: Edit existing banner and verify changes reflected in list and detail
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; banner exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/banners`.
  2. Click "Edit" button on an existing banner.
  3. Verify Edit Page opens.
  4. Modify Banner Title.
  5. Modify Image (upload new image).
  6. Click Save button.
  7. Verify redirected back to banner list.
  8. Verify changes are reflected in the banner list.
  9. Click "Edit" again on the same banner.
  10. Verify changes are reflected in detail view (Edit Page).
- **Expected Result**: Edit Page opens; banner updated successfully; redirected to list; changes reflected in banner list (Banner Title and Image updated); changes reflected in detail view when editing again; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify data persists after page refresh; verify both Banner Title and Image changes are visible in list and detail.

---

## TC-077: Cancel edit banner action
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; banner exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/banners`.
  2. Click "Edit" button on an existing banner.
  3. Verify Edit Page opens.
  4. Modify Banner Title.
  5. Modify Image (upload new image or change existing).
  6. Click Cancel button.
  7. Verify redirected back to banner list.
  8. Verify no changes applied (original banner data unchanged).
  9. Click "Edit" again on the same banner.
  10. Verify original Banner Title and Image are still displayed (nothing changed).
- **Expected Result**: Edit Page opens; Cancel button works; redirected to list; original banner data unchanged; when editing again, original Banner Title and Image are displayed; "no changes applied" as per PRD.
- **Status**: pending
- **Notes**: Verify banner data is not modified when Cancel is clicked; verify changes are not saved.

---

## TC-078: Delete banner with confirmation - Confirm "Yes"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; banner exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/banners`.
  2. Click "Delete" button on a banner.
  3. Verify confirmation popup appears.
  4. Click "Yes" or "Delete" button in confirmation popup.
  5. Verify the banner is no longer visible in the list (deleted permanently).
- **Expected Result**: Confirmation popup appears; banner deleted permanently after confirming "Yes"; banner not visible in list; success message displayed (if applicable).
- **Status**: pending
- **Notes**: Verify deleted banner cannot be restored; verify banner is completely removed from the list.

---

## TC-079: Delete banner with confirmation - Confirm "No" or Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; banner exists in list.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/banners`.
  2. Click "Delete" button on a banner.
  3. Verify confirmation popup appears.
  4. Click "No" or "Cancel" button in confirmation popup.
  5. Verify the banner is still visible in the list.
  6. Verify nothing changed (banner data unchanged).
- **Expected Result**: Confirmation popup appears; delete action cancelled after clicking "No" or Cancel; banner remains visible in list; popup closed; banner data unchanged.
- **Status**: pending
- **Notes**: Verify banner is not deleted when Cancel/No is clicked; verify banner data is unchanged; verify "banner still visible" as per PRD.

---


