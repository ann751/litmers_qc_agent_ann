# 08. Video Call Screen (영상 통화)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Live video consultation interface

## Key Elements
- Consultant video feed (main view)
- Guest self-view (picture-in-picture)
- Call controls (mute, camera, end call)
- Call duration timer

---

## TC-039: Video call connects successfully
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Consultant has accepted the request
- **Test Steps**:
  1. Wait for consultant to accept request
  2. Observe video call screen
- **Expected Result**: 
  - Video call connects automatically
  - Consultant video is visible in main view
  - Self-view (PIP) is visible
  - Call timer starts counting
- **Status**: pending
- **Notes**: Requires consultant to accept from their dashboard

---

## TC-040: Mute/Unmute audio during call
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: Video call is active
- **Test Steps**:
  1. During active video call
  2. Click Mute button
  3. Verify muted state (icon change, indicator)
  4. Click Unmute button
  5. Verify unmuted state
- **Expected Result**: Audio toggles between muted and unmuted states correctly
- **Status**: pending
- **Notes**: Visual indicator should clearly show current state

---

## TC-041: Toggle camera during call
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: Video call is active
- **Test Steps**:
  1. During active video call
  2. Click Camera toggle button
  3. Verify camera off (PIP shows placeholder/black)
  4. Click Camera toggle again
  5. Verify camera on (PIP shows live video)
- **Expected Result**: Camera toggles between on and off states correctly
- **Status**: pending
- **Notes**: Visual indicator should clearly show current state

---

## TC-042: End call from guest side
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: Video call is active
- **Test Steps**:
  1. During active video call
  2. Click End Call button (red button)
  3. Confirm end call (if confirmation appears)
- **Expected Result**: Call ends, navigate to Completion screen
- **Status**: pending
- **Notes**: -

---

## Summary
| Priority | Count |
|----------|-------|
| P0 | 2 |
| P1 | 2 |
| **Total** | **4** |

