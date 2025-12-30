# Authentication Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Authentication
- **Path**: https://www.jpdali.com/login?view=phone
- **Total Cases**: 5

---

## TC-H001: Host login with correct credentials
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: User logged out; host account exists and is approved.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Enter valid host email.
  3. Enter valid host password.
  4. Click login button.
- **Expected Result**: Login succeeds; redirected to Home page (`https://www.jpdali.com/host`); session established; host dashboard displayed.
- **Status**: pending
- **Notes**: Use provided host credentials. Verify redirect after successful login. Verify session is maintained.

---

## TC-H002: Host login with incorrect credentials
- **Priority**: P0
- **Category**: Authentication
- **Preconditions**: User logged out.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Enter invalid email or password.
  3. Click login button.
- **Expected Result**: Login fails; error message displayed; user remains on login page; session not established.
- **Status**: pending
- **Notes**: Verify error message is clear and helpful. Verify form validation works correctly.

---

## TC-H003: Host login form validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User logged out.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Leave email field empty and attempt to login.
  3. Verify validation error.
  4. Enter email but leave password empty and attempt to login.
  5. Verify validation error.
  6. Enter invalid email format and attempt to login.
  7. Verify validation error.
- **Expected Result**: Form validation prevents login with empty fields; validation errors displayed for empty email, empty password, and invalid email format; login button disabled or form does not submit until valid data entered.
- **Status**: pending
- **Notes**: Verify all form validation rules work correctly. Verify error messages are displayed appropriately.

---

## TC-H004: Verify translated text on Host Login page matches Figma
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User logged out; Host Login page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Capture all visible text elements on the page (page title, form labels, button labels, placeholder text, error messages, etc.).
  3. Fetch corresponding Figma design for Host Login page (Frame: 2120414425).
  4. Compare each text element on UI with text in Figma design.
  5. Handle text comparison results:
     - **Text matches**: Mark as verified ✅
     - **Text differs**: Mark as FAILED ❌ with details
     - **Text in UI but not in Figma**: Record in notes, mark as PASSED with warning ⚠️
     - **Text in Figma but not in UI**: Mark as FAILED if critical, SKIPPED if not applicable
  6. Verify all critical text matches exactly with Figma design.
- **Expected Result**: 
  - All critical text elements on the page match the text shown in Figma design
  - Page title, form labels (Email, Password), button labels (Login), placeholder text, and all UI elements are correctly translated
  - Text not found in Figma is documented in notes for review
- **Status**: pending
- **Notes**: 
  - Compare text for: page title, form field labels (Email, Password), button label (Login), placeholder text, error messages, and all text content.
  - **Figma Reference**: https://www.figma.com/design/YppKuUHn8HjnjHDLzxyt9m/JP-dali--design-?node-id=715-26108&t=nzbD2Ma2HfUu4zyD-0
  - **Frame ID**: 2120414425
  - **Node ID**: 715:26108
  - **Handling missing text in Figma**: If text exists on UI but not in Figma, record it in `capturedText` and mark test as PASSED with note "Text not found in Figma - may need design update".
  - **Handling missing text on UI**: If text exists in Figma but not on UI, mark as FAILED with error "Text from Figma not found on UI: [text]".

---

## TC-H005: Verify UI elements on Host Login page match Figma design
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: User logged out; Host Login page loaded; Figma design available for comparison.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Capture screenshot of the page.
  3. Fetch corresponding Figma design for Host Login page (Frame: 2120414425).
  4. **Verify Colors**: Inspect CSS computed styles for:
     - Page background color
     - Form container background color
     - Input field border colors, background colors
     - Button background color and text color
     - Text colors (labels, placeholders, error messages)
     - Link colors (if any)
     - Compare with Figma color palette
  5. **Verify Typography**: Inspect CSS computed styles for:
     - Page title: font-family, font-size, font-weight, line-height
     - Form labels: font-family, font-size, font-weight, line-height
     - Input text: font-family, font-size, font-weight, line-height
     - Button text: font-family, font-size, font-weight, line-height
     - Error messages: font-family, font-size, font-weight, line-height
     - Compare with Figma text styles
  6. Compare UI elements with Figma design:
     - **Layout**: Page layout, form container positioning, spacing
     - **Form Container**: Container size, positioning, background, border radius, shadows, padding
     - **Input Fields**: Email and Password input field styling (border, border radius, padding, height)
     - **Button**: Login button styling (size, padding, border radius, shadows)
     - **Spacing**: Margins, paddings, gaps between elements
     - **Icons**: Input field icons (if any)
  7. Verify each UI element matches Figma design specifications.
  8. Document any differences found (including color and typography differences).
- **Expected Result**: 
  - All UI elements (layout, spacing, colors, typography, components) match the Figma design
  - Form container displays with correct styling
  - Input fields match design specifications (layout, spacing, styling)
  - Login button matches design (colors, typography, spacing)
  - Colors match Figma color palette
  - Typography matches Figma text styles
  - Spacing and margins match Figma specifications
- **Status**: pending
- **Notes**: 
  - Compare visual elements: layout structure, component positioning, spacing, colors, typography, form elements
  - **Figma Reference**: https://www.figma.com/design/YppKuUHn8HjnjHDLzxyt9m/JP-dali--design-?node-id=715-26108&t=nzbD2Ma2HfUu4zyD-0
  - **Frame ID**: 2120414425
  - **Node ID**: 715:26108
  - **Comparison Method**: 
    - Visual comparison using screenshots and Figma design context
    - CSS computed styles inspection using browser console JavaScript
    - Get computed styles: `window.getComputedStyle(element)` for colors, fonts, spacing
  - **Key Elements to Verify**:
    - **Colors**: Page background, form container background, input border/background colors, button colors, text colors
    - **Typography**: Font-family, font-size, font-weight, line-height for all text elements
    - Form container layout and styling
    - Input field component structure and styling
    - Button styles and positioning
    - Overall page layout and spacing
  - **CSS Inspection Method**: 
    - Use browser console to execute: `window.getComputedStyle(element).getPropertyValue('property-name')`
    - Inspect: color, backgroundColor, fontFamily, fontSize, fontWeight, lineHeight, margin, padding, border, borderRadius, etc.
  - **Handling differences**: Document any visual differences (layout, spacing, colors, typography) in notes with details including actual CSS values vs Figma specs

---
