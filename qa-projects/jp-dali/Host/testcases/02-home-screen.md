# Home Screen Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Home Screen (Reservation)
- **Path**: https://www.jpdali.com/host
- **Total Cases**: 10

---

## TC-H004: Home page loads with Today's Reservations section
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist for today.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Verify "Today" section is displayed.
  3. Verify reservation cards are displayed in Today section.
  4. Verify each reservation card includes: Deceased name, Crematorium name, Furnace name + option, Reservation date & time, Deceased summary (name, age, gender), Arrow icon.
- **Expected Result**: Home page loads; "Today" section displayed with title "Today"; reservation cards displayed correctly with all required information; time format follows `{YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}`.
- **Status**: pending
- **Notes**: Verify only reservations for today are shown. Verify card layout matches design.

---

## TC-H005: Today's Reservations section hidden when no reservations
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; crematorium registered and approved; no reservations for today.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Verify "Today" section is not displayed or hidden.
  3. Verify "Upcoming Reservations" section is still visible (if reservations exist for this week).
- **Expected Result**: When no reservations for today → Today section is hidden; other sections remain visible if data exists.
- **Status**: pending
- **Notes**: Verify conditional rendering works correctly based on data availability.

---

## TC-H006: Upcoming Reservations section displays correctly
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist for next 7 days.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Verify "Upcoming Reservations" section is displayed with title "Upcoming Reservations".
  3. Verify reservation cards are displayed.
  4. Verify reservations are sorted by date/time ascending.
  5. Verify only reservations for next 7 days are shown.
  6. Verify each card has same layout as Today's Reservations.
- **Expected Result**: "Upcoming Reservations" section displayed; reservations sorted by date/time ascending; only next 7 days shown; card layout matches Today's Reservations.
- **Status**: pending
- **Notes**: Verify sorting is ascending (earliest first). Verify date range is exactly 7 days.

---

## TC-H007: Upcoming Reservations section is collapsible
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist for next 7 days.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Verify "Upcoming Reservations" section is displayed.
  3. Click to collapse the section.
  4. Verify section collapses (cards hidden).
  5. Click to expand the section.
  6. Verify section expands (cards visible).
- **Expected Result**: Upcoming Reservations section can be collapsed and expanded; cards hidden when collapsed, visible when expanded; expand/collapse state persists during session.
- **Status**: pending
- **Notes**: Verify collapsible functionality works smoothly. Verify state management.

---

## TC-H008: Empty state displayed when no crematorium registered
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; host account approved; no crematorium registered.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Verify empty state is displayed.
  3. Verify empty-state illustration is shown.
  4. Verify message: "There are no reservations available to view yet."
  5. Verify button: "Register My Crematorium" is displayed.
  6. Click "Register My Crematorium" button.
  7. Verify navigates to Crematorium Registration Page.
- **Expected Result**: Empty state displayed when host account approved but no crematorium registered; empty-state illustration shown; message displayed correctly; "Register My Crematorium" button navigates to registration page.
- **Status**: pending
- **Notes**: Verify empty state only shows when conditions are met (approved account, no crematorium).

---

## TC-H009: Reservation card navigation to detail page
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Click on a reservation card (anywhere on the card).
  3. Verify navigates to Reservation Detail Page.
- **Expected Result**: Clicking reservation card navigates to Reservation Detail Page; entire card region is clickable; navigation works correctly.
- **Status**: pending
- **Notes**: Verify card is clickable across entire region, not just arrow icon.

---

## TC-H010: Multiple crematoriums aggregate reservations
- **Priority**: P2
- **Category**: Data
- **Preconditions**: Host logged in; host has multiple crematoriums registered and approved; reservations exist for different crematoriums.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Verify reservations from all crematoriums are displayed.
  3. Verify reservations are aggregated correctly.
  4. Verify each reservation shows correct crematorium name.
- **Expected Result**: If host has multiple crematoriums, reservations are aggregated and displayed; all reservations from host's crematoriums are shown; crematorium name displayed correctly on each card.
- **Status**: pending
- **Notes**: Verify aggregation logic works correctly. Verify data is not duplicated.

---

## TC-H011: Reservation card displays correct information
- **Priority**: P1
- **Category**: Data
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Verify reservation card displays:
     - Deceased name (e.g., 홍길동 님)
     - Crematorium name
     - Furnace name + Furnace option
     - Reservation date & time (format: `{YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}`)
     - Deceased summary (name, age, gender)
     - Arrow icon
  3. Verify all information is accurate and matches reservation data.
- **Expected Result**: Reservation card displays all required information correctly; information matches actual reservation data; time format follows specified format.
- **Status**: pending
- **Notes**: Verify data accuracy. Verify formatting matches requirements.

---

## TC-H013: Verify translated text on Host Reservation Home page matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Host logged in; Host Reservation Home page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Capture all visible text elements on the page (section headings, labels, buttons, empty state messages, reservation card labels, etc.).
  3. Fetch corresponding Figma design for Host Reservation Home page (Frame: 2120414474).
  4. Compare each text element on UI with text in Figma design.
  5. Handle text comparison results:
     - **Text matches**: Mark as verified ✅
     - **Text differs**: Mark as FAILED ❌ with details
     - **Text in UI but not in Figma**: Record in notes, mark as PASSED with warning ⚠️
     - **Text in Figma but not in UI**: Mark as FAILED if critical, SKIPPED if not applicable
  6. Verify all critical text matches exactly with Figma design.
- **Expected Result**: 
  - All critical text elements on the page match the text shown in Figma design
  - Section headings ("Today"/"Hôm nay", "Upcoming Reservations"), reservation card labels, empty state messages, button labels, and all UI elements are correctly translated
  - Text not found in Figma is documented in notes for review
- **Status**: pending
- **Notes**: 
  - Compare text for: section headings ("Today"/"Hôm nay", "Upcoming Reservations"), reservation card labels (Deceased name, Crematorium name, Furnace name + option, Date & time format), empty state message ("There are no reservations available to view yet."/"Chưa có đặt chỗ nào"), button labels ("Register My Crematorium"/"Xem thông tin cơ sở của tôi", "Xem tất cả đặt chỗ"), and all text content.
  - **Figma Reference**: https://www.figma.com/design/YppKuUHn8HjnjHDLzxyt9m/JP-dali--design-?node-id=715-23247&t=Cc2CqBdxSympIHFC-0
  - **Frame ID**: 2120414474
  - **Node ID**: 715:23247
  - **Handling missing text in Figma**: If text exists on UI but not in Figma, record it in `capturedText` and mark test as PASSED with note "Text not found in Figma - may need design update".
  - **Handling missing text on UI**: If text exists in Figma but not on UI, mark as FAILED with error "Text from Figma not found on UI: [text]".

---

## TC-H014: Verify UI elements on Host Reservation Home page match Figma design
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Host logged in; Host Reservation Home page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host`.
  2. Capture screenshot of the page.
  3. Fetch corresponding Figma design for Host Reservation Home page (Frame: 2120414474).
  4. **Verify Colors**: Inspect CSS computed styles for:
     - Empty state message text color
     - Button background color and text color
     - Section header colors (if visible)
     - Card background colors (if reservations displayed)
     - Compare with Figma color palette
  5. **Verify Typography**: Inspect CSS computed styles for:
     - Empty state message: font-family, font-size, font-weight, line-height
     - Button text: font-family, font-size, font-weight, line-height
     - Section headers: font-family, font-size, font-weight (if visible)
     - Card text: font-family, font-size, font-weight (if reservations displayed)
     - Compare with Figma text styles
  6. Compare UI elements with Figma design:
     - **Layout**: Section positioning, spacing between sections
     - **Section Headers**: "Today" section header style, "Upcoming Reservations" section header style
     - **Reservation Cards**: Card layout, spacing, border radius, shadows, padding
     - **Card Elements**: Deceased name position, Crematorium name position, Furnace info position, Date & time position, Arrow icon position
     - **Empty State**: Illustration/image, message positioning, button styling
     - **Spacing**: Margins, paddings, gaps between elements
     - **Icons**: Arrow icons, empty state icons
     - **Buttons**: "Xem tất cả đặt chỗ" button style, "Register My Crematorium" button style
  7. Verify each UI element matches Figma design specifications.
  8. Document any differences found (including color and typography differences).
- **Expected Result**: 
  - All UI elements (layout, spacing, colors, typography, components) match the Figma design
  - Section headers display with correct styling
  - Reservation cards match design specifications (layout, spacing, styling)
  - Empty state matches design (illustration, message, button)
  - Colors match Figma color palette
  - Typography matches Figma text styles
  - Spacing and margins match Figma specifications
- **Status**: pending
- **Notes**: 
  - Compare visual elements: layout structure, component positioning, spacing, colors, typography, icons, buttons
  - **Figma Reference**: https://www.figma.com/design/YppKuUHn8HjnjHDLzxyt9m/JP-dali--design-?node-id=715-23247&t=Cc2CqBdxSympIHFC-0
  - **Frame ID**: 2120414474
  - **Node ID**: 715:23247
  - **Comparison Method**: 
    - Visual comparison using screenshots and Figma design context
    - CSS computed styles inspection using browser console JavaScript
    - Get computed styles: `window.getComputedStyle(element)` for colors, fonts, spacing
  - **Key Elements to Verify**:
    - **Colors**: Empty state text color, button colors, section header colors, card colors
    - **Typography**: Font-family, font-size, font-weight, line-height for all text elements
    - Section header layout and styling
    - Reservation card component structure and styling
    - Card content layout (text positioning, spacing)
    - Empty state component (illustration, text, button)
    - Button styles and positioning
    - Overall page layout and spacing
  - **CSS Inspection Method**: 
    - Use browser console to execute: `window.getComputedStyle(element).getPropertyValue('property-name')`
    - Inspect: color, backgroundColor, fontFamily, fontSize, fontWeight, lineHeight, margin, padding, etc.
  - **Handling differences**: Document any visual differences (layout, spacing, colors, typography) in notes with details including actual CSS values vs Figma specs

---
