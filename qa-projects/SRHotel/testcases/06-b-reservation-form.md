# 06-B. Reservation Customer Form (예약 확정 고객)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Form for guests with confirmed reservations (pre-arrival)

## Form Fields
| Field | Korean | Type | Required |
|-------|--------|------|----------|
| Check-in Date | 체크인 | Date | Yes |
| Check-out Date | 체크아웃 | Date | Yes |
| Guest Name | 예약자 성함 | Text | Yes |

---

## TC-027: Submit Reservation form with valid data
- **Priority**: P0
- **Category**: Form
- **Preconditions**: User is on Reservation Customer form
- **Test Steps**:
  1. Enter Check-in Date: `2025.01.01`
  2. Enter Check-out Date: `2025.01.03`
  3. Enter Guest Name: `김민수`
  4. Click Submit/Next button
- **Expected Result**: Form submitted successfully, navigate to Waiting screen
- **Status**: pending
- **Notes**: -

---

## TC-028: Reservation form - empty Check-in Date
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on Reservation Customer form
- **Test Steps**:
  1. Leave Check-in Date empty
  2. Enter Check-out Date: `2025.01.03`
  3. Enter Guest Name: `김민수`
  4. Click Submit button
- **Expected Result**: Display validation error for required Check-in Date
- **Status**: pending
- **Notes**: Error message: "체크인 날짜를 선택해주세요" or similar

---

## TC-029: Reservation form - empty Check-out Date
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on Reservation Customer form
- **Test Steps**:
  1. Enter Check-in Date: `2025.01.01`
  2. Leave Check-out Date empty
  3. Enter Guest Name: `김민수`
  4. Click Submit button
- **Expected Result**: Display validation error for required Check-out Date
- **Status**: pending
- **Notes**: Error message: "체크아웃 날짜를 선택해주세요" or similar

---

## TC-030: Reservation form - empty Guest Name
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on Reservation Customer form
- **Test Steps**:
  1. Enter Check-in Date: `2025.01.01`
  2. Enter Check-out Date: `2025.01.03`
  3. Leave Guest Name empty
  4. Click Submit button
- **Expected Result**: Display validation error for required Guest Name
- **Status**: pending
- **Notes**: Error message: "예약자 성함을 입력해주세요" or similar

---

## TC-031: Reservation form - Check-out before Check-in
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on Reservation Customer form
- **Test Steps**:
  1. Enter Check-in Date: `2025.01.05`
  2. Enter Check-out Date: `2025.01.03` (earlier than check-in)
  3. Enter Guest Name: `김민수`
  4. Click Submit button
- **Expected Result**: Display validation error - Check-out must be after Check-in
- **Status**: pending
- **Notes**: Date logic validation

---

## TC-032: Reservation form - Back button
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: User is on Reservation Customer form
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
| P1 | 5 |
| **Total** | **6** |

