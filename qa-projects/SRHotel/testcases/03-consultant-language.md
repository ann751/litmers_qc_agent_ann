# 03. Consultant Profile + Language Selection (상담원 & 언어 선택)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Display consultant with language preference selection

---

## TC-009: Back button from Consultant screen to Home
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: User is on Consultant Profile screen
- **Test Steps**:
  1. View Consultant Profile screen
  2. Click Back button
- **Expected Result**: Return to Welcome/Home screen
- **Status**: pending
- **Notes**: -

---

## TC-010: Consultant profile displays correctly
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User is on Consultant Profile screen
- **Test Steps**:
  1. Navigate to Consultant Profile screen
  2. Observe consultant photo
  3. Verify consultant name/badge is displayed
- **Expected Result**: 
  - Consultant photo loads and displays correctly
  - Name/title badge (e.g., "S") is visible
- **Status**: pending
- **Notes**: -

---

## TC-011: Language options display with flags
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: User is on Consultant Profile screen
- **Test Steps**:
  1. View Consultant Profile screen
  2. Observe "Choose your language" prompt
  3. Check language options display
- **Expected Result**: 
  - Language options visible with country flags
  - 🇰🇷 Korean, 🇺🇸 English, 🇯🇵 Japanese, 🇨🇳 Chinese shown
- **Status**: pending
- **Notes**: -

---

## TC-012: Navigate to full Language List screen
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: User is on Consultant Profile screen
- **Test Steps**:
  1. View Consultant Profile screen
  2. Click on "View all languages" or expand language list
- **Expected Result**: Navigate to full Language List screen
- **Status**: pending
- **Notes**: -

---

## TC-013: Select language and proceed
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: User is on Consultant Profile screen
- **Test Steps**:
  1. Select a language (e.g., Korean)
  2. Click Next/Continue button
- **Expected Result**: Navigate to Inquiry Type Selection screen
- **Status**: pending
- **Notes**: -

---

## TC-014: Language selection changes UI language while title remains unchanged
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: User is on Consultant Profile screen
- **Test Steps**:
  1. View Consultant Profile screen (default language)
  2. Observe the page title
  3. Observe UI text elements (headings, buttons, descriptions)
  4. Select a different language (e.g., English or Japanese)
  5. Verify UI text elements change to selected language
  6. Verify page title remains unchanged
- **Expected Result**: 
  - UI text elements (headings, buttons, descriptions) change to the selected language
  - Page title remains in original language (unchanged)
- **Status**: pending
- **Notes**: Verify that language selection affects UI content but not the page title

---

## Summary
| Priority | Count |
|----------|-------|
| P0 | 1 |
| P1 | 4 |
| P2 | 1 |
| **Total** | **6** |
