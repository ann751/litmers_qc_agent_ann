# 06-A. In-Stay Guest Form (투숙 중 문의)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Form for guests currently staying at the hotel

## Form Fields
| Field | Korean | Type | Required |
|-------|--------|------|----------|
| Room Number | 객실 번호 | Text | Yes |
| Guest Name | 투숙객 성함 | Text | Yes |

---

## TC-022: Submit In-Stay form with valid data
- **Priority**: P0
- **Category**: Form
- **Preconditions**: User is on In-Stay Guest form
- **Test Steps**:
  1. Enter Room Number: `1205`
  2. Enter Guest Name: `김민수`
  3. Click Submit/Next button
- **Expected Result**: Form submitted successfully, navigate to Waiting screen
- **Status**: pending
- **Notes**: -

---

## TC-023: In-Stay form - empty Room Number
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on In-Stay Guest form
- **Test Steps**:
  1. Leave Room Number empty
  2. Enter Guest Name: `김민수`
  3. Click Submit/Next button
- **Expected Result**: Display validation error for required Room Number field
- **Status**: pending
- **Notes**: Error message: "객실 번호를 입력해주세요" or similar

---

## TC-024: In-Stay form - empty Guest Name
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on In-Stay Guest form
- **Test Steps**:
  1. Enter Room Number: `1205`
  2. Leave Guest Name empty
  3. Click Submit/Next button
- **Expected Result**: Display validation error for required Guest Name field
- **Status**: pending
- **Notes**: Error message: "성함을 입력해주세요" or similar

---

## TC-025: In-Stay form - all fields empty
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on In-Stay Guest form
- **Test Steps**:
  1. Leave Room Number empty
  2. Leave Guest Name empty
  3. Click Submit/Next button
- **Expected Result**: Display validation errors for all required fields
- **Status**: pending
- **Notes**: -

---

## TC-026: In-Stay form - Back button
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: User is on In-Stay Guest form
- **Test Steps**:
  1. Click Back button
- **Expected Result**: Return to Inquiry Type Selection screen
- **Status**: pending
- **Notes**: Form data may or may not be preserved

---

## Summary
| Priority | Count |
|----------|-------|
| P0 | 1 |
| P1 | 4 |
| **Total** | **5** |

