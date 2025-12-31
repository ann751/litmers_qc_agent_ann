# 05. Inquiry Type Selection (문의 유형 선택)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Guest selects their inquiry type (determines which form to show)

## Inquiry Types
1. **투숙 중 문의** (In-Stay Guest Inquiry)
2. **예약 확정 고객** (Reservation Customer)
3. **기타 문의** (General Inquiry)

---

## TC-019: Select In-Stay Guest inquiry type
- **Priority**: P0
- **Category**: Form
- **Preconditions**: User is on Inquiry Type Selection screen
- **Test Steps**:
  1. View 3 inquiry type options
  2. Select "투숙 중 문의" (In-Stay Guest)
- **Expected Result**: Navigate to In-Stay Guest form
- **Status**: pending
- **Notes**: Form should show Room Number and Guest Name fields

---

## TC-020: Select Reservation Customer inquiry type
- **Priority**: P0
- **Category**: Form
- **Preconditions**: User is on Inquiry Type Selection screen
- **Test Steps**:
  1. View 3 inquiry type options
  2. Select "예약 확정 고객" (Reservation Customer)
- **Expected Result**: Navigate to Reservation Customer form
- **Status**: pending
- **Notes**: Form should show Check-in, Check-out, and Guest Name fields

---

## TC-021: Select General Inquiry type
- **Priority**: P0
- **Category**: Form
- **Preconditions**: User is on Inquiry Type Selection screen
- **Test Steps**:
  1. View 3 inquiry type options
  2. Select "기타 문의" (General Inquiry)
- **Expected Result**: Navigate to General Inquiry form
- **Status**: pending
- **Notes**: Form should show Name and Inquiry Details fields

---

## Summary
| Priority | Count |
|----------|-------|
| P0 | 3 |
| **Total** | **3** |

