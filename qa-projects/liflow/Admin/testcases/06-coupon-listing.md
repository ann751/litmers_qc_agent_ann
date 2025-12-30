# Coupon Listing Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Coupon Listing
- **Path**: `/admin/coupons` or `/admin/coupon-list`
- **Total Cases**: 28

---

## TC-093: View Coupon Listing page
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in
- **Test Steps**:
  1. Navigate to Coupon Listing page
  2. Verify page loads successfully
- **Expected Result**: Coupon Listing page displays with all coupons
- **Status**: pending
- **Notes**: Verify page structure and coupon list

---

## TC-094: Verify Coupon List data display
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Coupon Listing page open; at least one coupon exists
- **Test Steps**:
  1. View Coupon List
  2. Verify all coupon information is displayed
- **Expected Result**: Each coupon displays: Name Discount, Discount Rate (badge), Active (badge), Auto Issue (badge), Code, Minimum Purchase Amount, Maximum Discount, Start Date, End Date, Issuance Target, Action (Edit and Delete icons)
- **Status**: pending
- **Notes**: Verify all data fields match PRD specification

---

## TC-095: Create Coupon - Valid data
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Coupon Listing page open
- **Test Steps**:
  1. Click Create button or navigate to create form
  2. Enter Name Discount: "VIP Member Exclusive 10% Discount"
  3. Enter Discount Rate: "10"
  4. Check Active toggle
  5. Enter Code: "VIP10"
  6. Enter Minimum Purchase Amount: "50000"
  7. Enter Maximum Discount: "10000"
  8. Enter Start Date: "2025-10-01" (KR format)
  9. Enter End Date: "2025-12-31" (KR format)
  10. Select Issuance Target: "VIP, VVIP"
  11. Click Save button
- **Expected Result**: Coupon created successfully; new coupon appears in listing; list updates immediately; toast message may be displayed (optional)
- **Status**: pending
- **Notes**: Verify all fields are saved correctly

---

## TC-096: Create Coupon - Empty Name Discount field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Leave Name Discount field empty
  2. Fill all other required fields
  3. Click Save button
- **Expected Result**: Validation error message displayed for Name Discount field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-097: Create Coupon - Empty Discount Rate field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount
  2. Leave Discount Rate field empty
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Discount Rate field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-098: Create Coupon - Invalid Discount Rate format (non-numeric)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount
  2. Enter Discount Rate: "abc"
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Discount Rate field; form does not submit; error message shows appropriate meaning (numbers only)
- **Status**: pending
- **Notes**: Verify Discount Rate accepts numbers only

---

## TC-099: Create Coupon - Empty Code field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount and Discount Rate
  2. Leave Code field empty
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Code field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-100: Create Coupon - Duplicate Code
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open; coupon with code "VIP10" already exists
- **Test Steps**:
  1. Fill Name Discount and Discount Rate
  2. Enter Code: "VIP10"
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Code field; form does not submit; error message shows appropriate meaning (duplicate code)
- **Status**: pending
- **Notes**: Verify unique coupon code validation works correctly

---

## TC-101: Create Coupon - Empty Minimum Purchase Amount field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code
  2. Leave Minimum Purchase Amount field empty
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Minimum Purchase Amount field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-102: Create Coupon - Invalid Minimum Purchase Amount format (non-numeric)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code
  2. Enter Minimum Purchase Amount: "abc"
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Minimum Purchase Amount field; form does not submit; error message shows appropriate meaning (numbers only)
- **Status**: pending
- **Notes**: Verify Minimum Purchase Amount accepts numbers only

---

## TC-103: Create Coupon - Empty Maximum Discount field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code, Minimum Purchase Amount
  2. Leave Maximum Discount field empty
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Maximum Discount field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-104: Create Coupon - Invalid Maximum Discount format (non-numeric)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code, Minimum Purchase Amount
  2. Enter Maximum Discount: "abc"
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Maximum Discount field; form does not submit; error message shows appropriate meaning (numbers only)
- **Status**: pending
- **Notes**: Verify Maximum Discount accepts numbers only

---

## TC-105: Create Coupon - Empty Start Date field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code, Minimum Purchase Amount, Maximum Discount
  2. Leave Start Date field empty
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Start Date field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-106: Create Coupon - Invalid Start Date format
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code, Minimum Purchase Amount, Maximum Discount
  2. Enter Start Date: "invalid-date-format"
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for Start Date field; form does not submit; error message shows appropriate meaning (KR country format: YYYY-MM-DD or YYYY.MM.DD)
- **Status**: pending
- **Notes**: Verify Start Date accepts KR country format only

---

## TC-107: Create Coupon - Empty End Date field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code, Minimum Purchase Amount, Maximum Discount, Start Date
  2. Leave End Date field empty
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for End Date field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-108: Create Coupon - Invalid End Date format
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code, Minimum Purchase Amount, Maximum Discount, Start Date
  2. Enter End Date: "invalid-date-format"
  3. Fill all other required fields
  4. Click Save button
- **Expected Result**: Validation error message displayed for End Date field; form does not submit; error message shows appropriate meaning (KR country format: YYYY-MM-DD or YYYY.MM.DD)
- **Status**: pending
- **Notes**: Verify End Date accepts KR country format only

---

## TC-109: Create Coupon - Invalid date range (Start Date > End Date)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill Name Discount, Discount Rate, Code, Minimum Purchase Amount, Maximum Discount
  2. Enter Start Date: "2025-12-31"
  3. Enter End Date: "2025-10-01"
  4. Fill all other required fields
  5. Click Save button
- **Expected Result**: Validation error message displayed; form does not submit; error message shows appropriate meaning (Start date must be ≤ End date)
- **Status**: pending
- **Notes**: Verify date range validation works correctly

---

## TC-110: Create Coupon - Empty Issuance Target field
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill all other required fields
  2. Leave Issuance Target field empty/unselected
  3. Click Save button
- **Expected Result**: Validation error message displayed for Issuance Target field; form does not submit; error message shows appropriate meaning
- **Status**: pending
- **Notes**: Verify validation works as per PRD (skip validation if field has no information)

---

## TC-111: Create Coupon - Cancel action
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Create Coupon form open
- **Test Steps**:
  1. Fill all form fields
  2. Click Cancel button
- **Expected Result**: Form closes; no coupon created; returns to listing page; changes are discarded
- **Status**: pending
- **Notes**: Verify Cancel button works correctly

---

## TC-112: Edit Coupon - Valid data
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Coupon Listing page open; at least one coupon exists
- **Test Steps**:
  1. Click Edit button for a coupon
  2. Update Name Discount: "Updated VIP Discount"
  3. Update Discount Rate: "15"
  4. Update Minimum Purchase Amount: "60000"
  5. Update Maximum Discount: "15000"
  6. Click Save button
- **Expected Result**: Coupon updated successfully; changes appear in listing; list updates immediately; toast message may be displayed (optional)
- **Status**: pending
- **Notes**: Verify all editable fields are updated correctly

---

## TC-113: Edit Coupon - Duplicate Code (different coupon)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Coupon form open; another coupon with code "EXISTING10" already exists
- **Test Steps**:
  1. Update Code: "EXISTING10"
  2. Click Save button
- **Expected Result**: Validation error message displayed for Code field; form does not submit; error message shows appropriate meaning (duplicate code)
- **Status**: pending
- **Notes**: Verify unique coupon code validation works correctly for edit

---

## TC-114: Edit Coupon - Invalid date range (Start Date > End Date)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Coupon form open
- **Test Steps**:
  1. Update Start Date: "2025-12-31"
  2. Update End Date: "2025-10-01"
  3. Click Save button
- **Expected Result**: Validation error message displayed; form does not submit; error message shows appropriate meaning (Start date must be ≤ End date)
- **Status**: pending
- **Notes**: Verify date range validation works correctly for edit

---

## TC-115: Edit Coupon - Cancel action
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Edit Coupon form open
- **Test Steps**:
  1. Update form fields
  2. Click Cancel button
- **Expected Result**: Form closes; no changes saved; returns to listing page; changes are discarded
- **Status**: pending
- **Notes**: Verify Cancel button works correctly

---

## TC-116: Delete Coupon - Confirmation dialog
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Coupon Listing page open; at least one coupon exists
- **Test Steps**:
  1. Click Delete button for a coupon
- **Expected Result**: Confirmation dialog opens; displays confirmation message; options: "Yes" (confirm delete) and "Cancel" (cancel delete)
- **Status**: pending
- **Notes**: Verify Delete shows confirmation dialog

---

## TC-117: Delete Coupon - Confirm deletion
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Delete confirmation dialog open
- **Test Steps**:
  1. Click "Yes" in confirmation dialog
- **Expected Result**: Coupon is removed from list permanently; coupon list updates immediately; toast message may be displayed (optional)
- **Status**: pending
- **Notes**: Verify Delete removes coupon correctly and list updates

---

## TC-118: Delete Coupon - Cancel deletion
- **Priority**: P2
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Delete confirmation dialog open
- **Test Steps**:
  1. Click "Cancel" in confirmation dialog
- **Expected Result**: Confirmation dialog closes; coupon remains visible in list; no changes made
- **Status**: pending
- **Notes**: Verify Cancel keeps coupon visible in list

---

## TC-119: Toggle Active status - Activate coupon
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Create/Edit Coupon form open
- **Test Steps**:
  1. Check Active toggle/checkbox
  2. Click Save button
- **Expected Result**: Coupon is activated; Active badge displays in list
- **Status**: pending
- **Notes**: Verify Active toggle works correctly

---

## TC-120: Toggle Active status - Deactivate coupon
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Edit Coupon form open; coupon is currently active
- **Test Steps**:
  1. Uncheck Active toggle/checkbox
  2. Click Save button
- **Expected Result**: Coupon is deactivated; Active badge removed from list
- **Status**: pending
- **Notes**: Verify Active toggle works correctly

---

