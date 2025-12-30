# Visual Style Tests - Host Login Page

← [Back to Test Cases Index](../testcases.md)

---

## Module: Authentication - Visual Styles
- **Path**: https://www.jpdali.com/login?view=phone
- **Total Cases**: 10
- **Test Strategy**: Deduplicated by computed style - ONE test per unique style value

---

## TC-H006: Verify font-family style
- **Priority**: P2
- **Category**: Visual Style - Typography
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed font-family from any text element.
  3. Assert font-family equals `Roboto, "Roboto Fallback"`.
- **Expected Result**: All text elements use font-family `Roboto, "Roboto Fallback"`.
- **Status**: pending
- **Notes**: Single assertion for font-family. All elements share this style.

---

## TC-H007: Verify font-size 16px style
- **Priority**: P2
- **Category**: Visual Style - Typography
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed font-size from labels or button.
  3. Assert font-size equals `16px`.
- **Expected Result**: Labels and button use font-size `16px`.
- **Status**: pending
- **Notes**: Single assertion for 16px font-size style.

---

## TC-H008: Verify font-size 14px style
- **Priority**: P2
- **Category**: Visual Style - Typography
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed font-size from input fields or forgot password link.
  3. Assert font-size equals `14px`.
- **Expected Result**: Input fields and forgot password link use font-size `14px`.
- **Status**: pending
- **Notes**: Single assertion for 14px font-size style.

---

## TC-H009: Verify font-weight 400 style
- **Priority**: P2
- **Category**: Visual Style - Typography
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed font-weight from input fields or forgot password link.
  3. Assert font-weight equals `400`.
- **Expected Result**: Input fields and forgot password link use font-weight `400`.
- **Status**: pending
- **Notes**: Single assertion for font-weight 400 style.

---

## TC-H010: Verify font-weight 500 style
- **Priority**: P2
- **Category**: Visual Style - Typography
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed font-weight from labels or button.
  3. Assert font-weight equals `500`.
- **Expected Result**: Labels and button use font-weight `500`.
- **Status**: pending
- **Notes**: Single assertion for font-weight 500 style.

---

## TC-H011: Verify line-height 24px style
- **Priority**: P2
- **Category**: Visual Style - Typography
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed line-height from labels or button.
  3. Assert line-height equals `24px`.
- **Expected Result**: Labels and button use line-height `24px`.
- **Status**: pending
- **Notes**: Single assertion for 24px line-height style.

---

## TC-H012: Verify line-height 20px style
- **Priority**: P2
- **Category**: Visual Style - Typography
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed line-height from input fields or forgot password link.
  3. Assert line-height equals `20px`.
- **Expected Result**: Input fields and forgot password link use line-height `20px`.
- **Status**: pending
- **Notes**: Single assertion for 20px line-height style.

---

## TC-H013: Verify primary color rgb(144, 103, 38)
- **Priority**: P2
- **Category**: Visual Style - Color
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed border-color from input fields or background-color from button.
  3. Assert color equals `rgb(144, 103, 38)`.
- **Expected Result**: Input borders and button background use color `rgb(144, 103, 38)`.
- **Status**: pending
- **Notes**: Single assertion for primary color style.

---

## TC-H014: Verify text color rgb(50, 53, 55)
- **Priority**: P2
- **Category**: Visual Style - Color
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed color from labels or forgot password link.
  3. Assert color equals `rgb(50, 53, 55)`.
- **Expected Result**: Labels and forgot password link use text color `rgb(50, 53, 55)`.
- **Status**: pending
- **Notes**: Single assertion for text color style.

---

## TC-H015: Verify white background color rgb(255, 255, 255)
- **Priority**: P2
- **Category**: Visual Style - Color
- **Preconditions**: Host Login page loaded.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/login?view=phone`.
  2. Execute JavaScript to get computed background-color from input fields or button text.
  3. Assert background-color equals `rgb(255, 255, 255)`.
- **Expected Result**: Input backgrounds and button text use color `rgb(255, 255, 255)`.
- **Status**: pending
- **Notes**: Single assertion for white color style.

---

## Test Execution Notes

### Style Deduplication Rules:
- Elements with identical computed styles are grouped together
- Only ONE test is generated per unique style value
- Each test contains MAX 1 assertion per property type (font, color, size)

### Test Coverage:
- **Typography**: font-family (1), font-size (2), font-weight (2), line-height (2) = 7 tests
- **Colors**: primary color (1), text color (1), white color (1) = 3 tests
- **Total**: 10 visual style tests

### Execution Method:
1. Use `window.getComputedStyle(element)` to get CSS values
2. Compare with expected values from captured CSS styles
3. Single assertion per test case
4. No per-element tests - only style-based tests

### Expected CSS Values (from captured styles):
- Font-family: `Roboto, "Roboto Fallback"`
- Font-size: `16px` (labels/button), `14px` (inputs/link)
- Font-weight: `500` (labels/button), `400` (inputs/link)
- Line-height: `24px` (labels/button), `20px` (inputs/link)
- Primary color: `rgb(144, 103, 38)` (borders/button background)
- Text color: `rgb(50, 53, 55)` (labels/link)
- White color: `rgb(255, 255, 255)` (input backgrounds/button text)

