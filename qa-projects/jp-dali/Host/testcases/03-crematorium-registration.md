# Crematorium Registration Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Crematorium Registration
- **Path**: https://www.jpdali.com/host/crematorium/register
- **Total Cases**: 15

---

## TC-H012: Navigate to Crematorium Registration Step 1
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; no crematorium registered or crematorium registration not started.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host` (or click "Register My Crematorium" from empty state).
  2. Navigate to Crematorium Registration Step 1.
  3. Verify Step 1 page loads.
  4. Verify form fields are displayed: Crematorium name, Address, Description, Contact information.
  5. Verify navigation buttons: Next, Cancel.
- **Expected Result**: Step 1 page loads correctly; all form fields displayed; Next and Cancel buttons visible; form is ready for input.
- **Status**: pending
- **Notes**: Verify URL is correct. Verify form structure matches PRD.

---

## TC-H013: Crematorium Registration Step 1 - Fill basic information
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Host logged in; on Crematorium Registration Step 1 page.
- **Test Steps**:
  1. Enter Crematorium name (화장터 이름).
  2. Enter Address (주소).
  3. Enter Description (설명).
  4. Enter Contact information.
  5. Fill other basic information fields.
  6. Click Next button.
- **Expected Result**: Form fields accept input correctly; Next button proceeds to Step 2; form validation passes; data is saved for next step.
- **Status**: pending
- **Notes**: Verify all required fields are filled. Verify form validation works.

---

## TC-H014: Crematorium Registration Step 1 - Form validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Host logged in; on Crematorium Registration Step 1 page.
- **Test Steps**:
  1. Leave required fields empty and click Next.
  2. Verify validation errors displayed.
  3. Fill required fields with invalid data and click Next.
  4. Verify validation errors displayed.
  5. Fill all fields with valid data and click Next.
  6. Verify proceeds to Step 2.
- **Expected Result**: Form validation prevents proceeding with empty or invalid data; validation errors displayed appropriately; valid data allows proceeding to Step 2.
- **Status**: pending
- **Notes**: Verify all validation rules work correctly. Verify error messages are clear.

---

## TC-H015: Crematorium Registration Step 1 - Cancel action
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; on Crematorium Registration Step 1 page; form fields filled.
- **Test Steps**:
  1. Fill form fields with data.
  2. Click Cancel button.
  3. Verify navigates back to Home page.
  4. Verify form data is not saved.
  5. Navigate back to Step 1.
  6. Verify form is empty (data not persisted).
- **Expected Result**: Cancel button navigates to Home; form data not saved; returning to Step 1 shows empty form.
- **Status**: pending
- **Notes**: Verify cancellation works correctly. Verify data is not persisted.

---

## TC-H016: Navigate to Crematorium Registration Step 2
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; completed Step 1 with valid data.
- **Test Steps**:
  1. Complete Step 1 and click Next.
  2. Verify navigates to Step 2.
  3. Verify Step 2 page loads.
  4. Verify furnace management interface is displayed.
  5. Verify navigation buttons: Previous, Next, Cancel.
- **Expected Result**: Step 2 page loads correctly; furnace management interface displayed; Previous, Next, Cancel buttons visible.
- **Status**: pending
- **Notes**: Verify navigation from Step 1 to Step 2 works correctly.

---

## TC-H017: Crematorium Registration Step 2 - Add furnace
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Host logged in; on Crematorium Registration Step 2 page.
- **Test Steps**:
  1. Click Add furnace button (or similar action).
  2. Enter Furnace name.
  3. Select Furnace option/type.
  4. Set Price.
  5. Verify furnace is added to list.
  6. Repeat to add multiple furnaces.
- **Expected Result**: Add furnace functionality works; furnace added to list with entered information; multiple furnaces can be added; furnace information displayed correctly.
- **Status**: pending
- **Notes**: Verify add furnace works correctly. Verify all fields are saved.

---

## TC-H018: Crematorium Registration Step 2 - Remove furnace
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Host logged in; on Crematorium Registration Step 2 page; at least one furnace added.
- **Test Steps**:
  1. Add a furnace.
  2. Click Remove furnace button on the furnace.
  3. Verify furnace is removed from list.
  4. Verify can remove multiple furnaces.
- **Expected Result**: Remove furnace functionality works; furnace removed from list; can remove multiple furnaces; list updates correctly.
- **Status**: pending
- **Notes**: Verify remove functionality works correctly. Verify list updates immediately.

---

## TC-H019: Crematorium Registration Step 2 - Furnace validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Host logged in; on Crematorium Registration Step 2 page.
- **Test Steps**:
  1. Try to proceed to Step 3 without adding any furnace.
  2. Verify validation error: "At least one furnace required".
  3. Add furnace but leave Furnace name empty.
  4. Try to proceed to Step 3.
  5. Verify validation error: "Furnace name required".
  6. Add furnace with invalid price (e.g., negative or non-numeric).
  7. Verify validation error for price.
  8. Add valid furnace and proceed to Step 3.
  9. Verify proceeds successfully.
- **Expected Result**: Validation prevents proceeding without furnaces; validation errors displayed for missing name and invalid price; valid data allows proceeding to Step 3.
- **Status**: pending
- **Notes**: Verify all validation rules: at least one furnace, furnace name required, price validation.

---

## TC-H020: Crematorium Registration Step 2 - Navigation buttons
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; on Crematorium Registration Step 2 page.
- **Test Steps**:
  1. Click Previous button.
  2. Verify returns to Step 1.
  3. Verify Step 1 data is preserved.
  4. Navigate back to Step 2.
  5. Click Cancel button.
  6. Verify returns to Home page.
- **Expected Result**: Previous button returns to Step 1 with data preserved; Cancel button returns to Home; navigation works correctly.
- **Status**: pending
- **Notes**: Verify data persistence between steps. Verify navigation works correctly.

---

## TC-H021: Navigate to Crematorium Registration Step 3
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; completed Step 1 and Step 2 with valid data.
- **Test Steps**:
  1. Complete Step 1 and Step 2, then click Next.
  2. Verify navigates to Step 3.
  3. Verify Step 3 page loads.
  4. Verify operating schedule interface is displayed.
  5. Verify navigation buttons: Previous, Submit, Cancel.
- **Expected Result**: Step 3 page loads correctly; operating schedule interface displayed; Previous, Submit, Cancel buttons visible.
- **Status**: pending
- **Notes**: Verify navigation from Step 2 to Step 3 works correctly.

---

## TC-H022: Crematorium Registration Step 3 - Set operating hours
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Host logged in; on Crematorium Registration Step 3 page.
- **Test Steps**:
  1. Enable a day toggle (e.g., Monday).
  2. Set Start time (e.g., 10:00).
  3. Set End time (e.g., 19:00).
  4. Verify operating hours format: `HH:MM ~ HH:MM`.
  5. Repeat for multiple days.
  6. Disable a day toggle.
  7. Verify day is disabled.
- **Expected Result**: Day toggle enables/disables correctly; start and end time pickers work; operating hours format follows `HH:MM ~ HH:MM`; multiple days can be configured.
- **Status**: pending
- **Notes**: Verify time pickers work correctly. Verify format matches requirements.

---

## TC-H023: Crematorium Registration Step 3 - Operating hours validation
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Host logged in; on Crematorium Registration Step 3 page.
- **Test Steps**:
  1. Try to submit without enabling any day.
  2. Verify validation error: "At least one day must be enabled".
  3. Enable a day but set Start time after End time.
  4. Try to submit.
  5. Verify validation error: "Start time must be before end time".
  6. Enable a day with valid times (Start < End).
  7. Submit form.
  8. Verify proceeds successfully.
- **Expected Result**: Validation prevents submission without enabled days; validation prevents start time after end time; valid data allows submission.
- **Status**: pending
- **Notes**: Verify all validation rules: at least one day enabled, start time < end time.

---

## TC-H024: Crematorium Registration Step 3 - Submit registration
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Host logged in; completed all 3 steps with valid data.
- **Test Steps**:
  1. Complete Step 1, Step 2, and Step 3 with valid data.
  2. Click Submit button.
  3. Verify registration is submitted for admin approval.
  4. Verify success message is displayed.
  5. Verify redirects to Home or My Page.
  6. Navigate to My Page.
  7. Verify Host Status Badge shows "Pending Approval".
- **Expected Result**: Submit completes registration; success message displayed; redirects to Home or My Page; status changes to "Pending Approval"; crematorium appears in admin approval queue.
- **Status**: pending
- **Notes**: Verify submission works correctly. Verify status update. Verify admin can see pending registration.

---

## TC-H025: Crematorium Registration Step 3 - Cancel action
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; on Crematorium Registration Step 3 page; form fields filled.
- **Test Steps**:
  1. Fill Step 3 form fields with data.
  2. Click Cancel button.
  3. Verify navigates back to Home page.
  4. Verify registration is not submitted.
  5. Verify status remains unchanged.
- **Expected Result**: Cancel button navigates to Home; registration not submitted; status unchanged; no data saved.
- **Status**: pending
- **Notes**: Verify cancellation works correctly. Verify no partial registration is created.

---

## TC-H026: Crematorium Registration - Complete flow
- **Priority**: P1
- **Category**: Flow
- **Preconditions**: Host logged in; no crematorium registered.
- **Test Steps**:
  1. Navigate to Step 1.
  2. Fill Step 1 with valid data and click Next.
  3. Fill Step 2 with at least one furnace and click Next.
  4. Fill Step 3 with at least one day enabled and valid times, then click Submit.
  5. Verify all steps completed successfully.
  6. Verify registration submitted.
  7. Verify can navigate back and forth between steps.
  8. Verify data persists when navigating between steps.
- **Expected Result**: Complete 3-step registration flow works correctly; data persists between steps; can navigate back and forth; final submission works; registration submitted for approval.
- **Status**: pending
- **Notes**: Verify end-to-end flow works correctly. Verify data persistence throughout the flow.

---
