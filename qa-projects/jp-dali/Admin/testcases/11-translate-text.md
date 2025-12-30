# Translate Text Feature Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Translate Text Feature (번역)
- **Path**: Available across multiple admin pages
- **Total Cases**: 6
- **Testing Approach**: Compare UI text with Figma design to verify translation accuracy

---

## TC-084: Verify translated text on member list page matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Admin logged in; member list page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/member-list`.
  2. Capture all visible text elements on the page (headers, labels, buttons, table headers, etc.).
  3. Fetch corresponding Figma design for member list page.
  4. Compare each text element on UI with text in Figma design.
  5. Verify all text matches exactly with Figma design.
- **Expected Result**: All text elements on the page match the text shown in Figma design; translation is accurate and consistent.
- **Status**: pending
- **Notes**: Compare text for: page heading "회원 목록", table headers (No., 이름, 연락처, 이메일, 가입일, 액션), buttons (선택 삭제, 관리), filters, and all UI labels.

---

## TC-085: Verify translated text on host list page matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Admin logged in; host list page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/members/host-approval`.
  2. Capture all visible text elements on the page (headers, labels, buttons, table headers, etc.).
  3. Fetch corresponding Figma design for host list page.
  4. Compare each text element on UI with text in Figma design.
  5. Verify all text matches exactly with Figma design.
- **Expected Result**: All text elements on the page match the text shown in Figma design; translation is accurate and consistent.
- **Status**: pending
- **Notes**: Compare text for: page heading, table headers, buttons, filters, form labels, and all UI elements.

---

## TC-086: Verify translated text on reservation management page matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Admin logged in; reservation management page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Capture all visible text elements on the page (headers, labels, buttons, filters, status options, etc.).
  3. Fetch corresponding Figma design for reservation management page.
  4. Compare each text element on UI with text in Figma design.
  5. Verify all text matches exactly with Figma design.
- **Expected Result**: All text elements on the page match the text shown in Figma design; filter labels, status options, and all UI elements are correctly translated.
- **Status**: pending
- **Notes**: Compare text for: page heading, status filters (All, Completed, In Use, Canceled), date filter options, table headers, buttons, and all text content.

---

## TC-087: Verify translated text on crematorium management page matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Admin logged in; crematorium management page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/crematoriums/approval` (or waiting-approval, update-approval).
  2. Capture all visible text elements on the page (headers, labels, buttons, table headers, etc.).
  3. Fetch corresponding Figma design for crematorium management page.
  4. Compare each text element on UI with text in Figma design.
  5. Verify all text matches exactly with Figma design.
- **Expected Result**: All text elements on the page match the text shown in Figma design; translation is accurate and consistent across all crematorium management pages.
- **Status**: pending
- **Notes**: Compare text for: page heading, table headers, action buttons (View, Approve, Reject, Delete, Manage), search labels, and all UI elements. Test on all three crematorium pages (approval, waiting-approval, update-approval).

---

## TC-088: Verify translated text on notice management page matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Admin logged in; notice or banner management page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/announcements` or `https://www.jpdali.com/admin/banners`.
  2. Capture all visible text elements on the page (headers, labels, buttons, form fields, validation messages, etc.).
  3. Fetch corresponding Figma design for notice/banner management page.
  4. Compare each text element on UI with text in Figma design.
  5. Handle text comparison results:
     - **Text matches**: Mark as verified ✅
     - **Text differs**: Mark as FAILED ❌ with details
     - **Text in UI but not in Figma**: Record in notes, mark as PASSED with warning ⚠️
     - **Text in Figma but not in UI**: Mark as FAILED if critical, SKIPPED if not applicable
  6. Verify all critical text matches exactly with Figma design.
- **Expected Result**: 
  - All critical text elements on the page match the text shown in Figma design
  - Form labels, buttons, validation messages, and all UI elements are correctly translated
  - Text not found in Figma is documented in notes for review
- **Status**: pending
- **Notes**: 
  - Compare text for: page heading, form field labels (Title, Content, Attachment, Image, Link), buttons (Save, Cancel, Delete), validation messages, and all text content.
  - **Handling missing text in Figma**: If text exists on UI but not in Figma, record it in `capturedText` and mark test as PASSED with note "Text not found in Figma - may need design update". This indicates the text is present but Figma may need to be updated.
  - **Handling missing text on UI**: If text exists in Figma but not on UI, mark as FAILED with error "Text from Figma not found on UI: [text]". This indicates a missing implementation.

---

## TC-089: Verify translated text consistency across all admin pages matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Admin logged in; Figma designs available for all admin pages.
- **Test Steps**:
  1. Navigate through all admin pages (member list, host list, reservations, crematoriums, notices, banners).
  2. Capture common UI elements (navigation menu items, common buttons, labels) on each page.
  3. Fetch corresponding Figma designs for each page.
  4. Compare common elements across pages to verify consistency.
  5. Verify all text matches Figma designs and is consistent across pages.
- **Expected Result**: Common UI elements (menu items, buttons, labels) have consistent translation across all pages; all text matches Figma designs; translation is accurate and uniform throughout the admin interface.
- **Status**: pending
- **Notes**: Verify consistency for: navigation menu items (회원 관리, 화장터 관리, 예약 관리, 공지사항 관리, 배너 관리, 설정), common buttons (Save, Cancel, Delete, Edit), and shared labels across all pages.

---
