# 07. Waiting / Connecting Screen (연결 중)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Loading screen while waiting for consultant

## Key Elements
- Loading indicator
- Wait time display (e.g., "3분 대기")
- Cancel option

---

## TC-037: Waiting screen displays correctly
- **Priority**: P0
- **Category**: UI/UX
- **Preconditions**: User has submitted a consultation request
- **Test Steps**:
  1. Submit any form (In-Stay, Reservation, or General)
  2. Observe Waiting screen
- **Expected Result**: 
  - Loading indicator is displayed
  - Wait time is shown (e.g., "3분 대기")
  - Cancel option is available
- **Status**: pending
- **Notes**: -

---

## TC-038: Cancel consultation request from Waiting screen
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: User is on Waiting screen
- **Test Steps**:
  1. View Waiting screen
  2. Click Cancel button
  3. Confirm cancellation (if confirmation dialog appears)
- **Expected Result**: Request cancelled, return to Home screen
- **Status**: pending
- **Notes**: May show confirmation dialog before cancelling

---

## Summary
| Priority | Count |
|----------|-------|
| P0 | 1 |
| P1 | 1 |
| **Total** | **2** |

