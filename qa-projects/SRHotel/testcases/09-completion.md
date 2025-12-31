# 09. Completion Screen (상담 완료)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Post-consultation thank you screen

## Key Elements
- Thank you message
- Return to home button

---

## TC-043: Completion screen displays after call
- **Priority**: P0
- **Category**: UI/UX
- **Preconditions**: Video call has ended
- **Test Steps**:
  1. End video call (or consultant ends call)
  2. Observe Completion screen
- **Expected Result**: 
  - Thank you message is displayed
  - Return to Home button is visible
- **Status**: pending
- **Notes**: -

---

## TC-044: Return to Home from Completion screen
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: User is on Completion screen
- **Test Steps**:
  1. View Completion screen
  2. Click "Return to Home" button
- **Expected Result**: Navigate to Welcome/Home screen
- **Status**: pending
- **Notes**: Session should remain active, user can start new consultation

---

## TC-045: Auto-redirect after timeout (if applicable)
- **Priority**: P2
- **Category**: Navigation
- **Preconditions**: User is on Completion screen
- **Test Steps**:
  1. View Completion screen
  2. Wait without any interaction (e.g., 30 seconds)
- **Expected Result**: Auto-redirect to Home screen after timeout (if feature exists)
- **Status**: pending
- **Notes**: This may not be implemented - verify with actual behavior

---

## Summary
| Priority | Count |
|----------|-------|
| P0 | 1 |
| P1 | 1 |
| P2 | 1 |
| **Total** | **3** |

