# Crematorium Detail Page Module Test Cases

## Module: Crematorium Detail Page

---

## TC-061: Display crematorium information
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User navigates to crematorium detail page
- **Test Steps**:
  1. Navigate to `/crematoriums/{id}` or `/crematoriums/{id}/detail`
  2. Verify crematorium information is displayed:
     - Image carousel
     - Name
     - Address
     - Description text
     - Tags (Crematorium Type / Ownership Type)
     - Price range (lowest ~ highest furnace price)
     - Furnace count info (excluding backup furnaces)
- **Expected Result**: 
  - All crematorium information is displayed correctly
  - Information is accurate and well-formatted
- **Status**: pending
- **Notes**: -

---

## TC-062: Display image carousel
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on crematorium detail page
  - Crematorium has multiple images
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Verify image carousel is displayed
  3. Test carousel navigation (if multiple images)
- **Expected Result**: 
  - Image carousel is visible
  - Multiple images can be viewed via carousel
  - Navigation controls work (if present)
- **Status**: pending
- **Notes**: -

---

## TC-063: Display furnace type list
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium detail page
  - Crematorium has furnaces
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Verify furnace type list is displayed
  3. Check each furnace shows: name, description (optional), price, selection UI
- **Expected Result**: 
  - Furnace types are listed
  - Each furnace displays name, optional description, and price
  - Selection UI (radio or card highlight) is visible
- **Status**: pending
- **Notes**: -

---

## TC-064: Select furnace type
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Click on a furnace type
  3. Verify selection is highlighted
- **Expected Result**: 
  - Furnace type is selected
  - Visual feedback shows selection (radio checked or card highlighted)
  - Selection is maintained
- **Status**: pending
- **Notes**: -

---

## TC-065: Date picker displays calendar
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Click on date picker field
  3. Verify calendar is displayed
- **Expected Result**: 
  - Calendar opens when date field is clicked
  - Calendar shows current and future dates
  - Calendar format is YYYY.MM.DD
- **Status**: pending
- **Notes**: -

---

## TC-066: Past dates are disabled in date picker
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Open date picker
  3. Verify past dates are disabled/grayed out
  4. Try to select a past date
- **Expected Result**: 
  - Past dates are visually disabled
  - Past dates cannot be selected
  - Only current and future dates are selectable
- **Status**: pending
- **Notes**: -

---

## TC-067: Fully booked dates are disabled
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - Crematorium has fully booked dates
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select a furnace type
  3. Open date picker
  4. Verify fully booked dates are disabled
- **Expected Result**: 
  - Fully booked dates are visually disabled
  - Fully booked dates cannot be selected
  - Disabled state is clear
- **Status**: pending
- **Notes**: -

---

## TC-068: Closed dates are disabled
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - Crematorium has closed dates (host operating hours)
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select a furnace type
  3. Open date picker
  4. Verify closed dates are disabled
- **Expected Result**: 
  - Closed dates are visually disabled
  - Closed dates cannot be selected
  - Disabled state is clear
- **Status**: pending
- **Notes**: -

---

## TC-069: Select date from calendar
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - Date picker is open
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Open date picker
  3. Select an available date
  4. Verify date is selected and displayed
- **Expected Result**: 
  - Date is selected successfully
  - Selected date is displayed in date field
  - Date format is YYYY.MM.DD
- **Status**: pending
- **Notes**: -

---

## TC-070: Display time selection grid
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type and date
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Verify time selection grid is displayed
- **Expected Result**: 
  - Time selection grid is visible
  - Time slots are displayed based on host's operating hours
  - Slots are properly formatted
- **Status**: pending
- **Notes**: -

---

## TC-071: Time slots based on minimum reservation duration
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type and date
  - Host has defined minimum reservation duration (e.g., 1 hour)
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Verify time slots are generated based on minimum duration
  5. Check slot increments (e.g., 1-hour minimum → 10:00, 11:00, 12:00)
- **Expected Result**: 
  - Time slots follow minimum reservation duration
  - Increments match host settings (e.g., 1-hour increments)
  - Smaller increments (e.g., 30 minutes) are not shown if not allowed
- **Status**: pending
- **Notes**: Example: 1-hour minimum → 10:00 → 11:00 → 12:00 (30-minute increments not allowed)

---

## TC-072: Disabled time slots reflect existing reservations
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type and date
  - Some time slots are already reserved
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Verify reserved time slots are disabled
- **Expected Result**: 
  - Reserved time slots are visually disabled
  - Reserved slots cannot be selected
  - Available slots are clearly distinguishable
- **Status**: pending
- **Notes**: -

---

## TC-073: Disabled time slots reflect blackout times
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type and date
  - Host has set blackout times
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Verify blackout time slots are disabled
- **Expected Result**: 
  - Blackout time slots are visually disabled
  - Blackout slots cannot be selected
  - Disabled state is clear
- **Status**: pending
- **Notes**: -

---

## TC-074: Entire slot disabled if any time within range is disabled
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type and date
  - A time slot has partial availability (some times disabled)
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Verify that if any time within a slot range is disabled, the entire slot is not selectable
- **Expected Result**: 
  - Entire slot is disabled if any part is unavailable
  - User cannot select partially available slots
  - Only fully available slots are selectable
- **Status**: pending
- **Notes**: -

---

## TC-075: Select start time slot
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type and date
  - Available time slots are displayed
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Click on an available time slot (start time)
  5. Verify selection
- **Expected Result**: 
  - Start time slot is selected
  - Visual feedback shows selection
  - End time selection becomes available after start time is selected
- **Status**: pending
- **Notes**: Start time is selected first, then end time can be selected manually. End time selection is available after start time is selected.

---

## TC-076: Select end time manually
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type, date, and start time
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Select start time (e.g., 12:00)
  5. Verify end time selection is available
  6. Select end time manually (e.g., 14:00) - must be at least 1 hour after start time
  7. Verify end time is displayed
  8. Verify time range is at least 1 hour
- **Expected Result**: 
  - End time can be selected manually (similar to start time)
  - End time selection is available after start time is selected
  - Selected end time is displayed
  - End time must be after start time
  - **Time range must be at least 1 hour (end time - start time >= 1 hour)**
  - System validates minimum duration requirement
- **Status**: pending
- **Notes**: End time is selected manually, not automatically calculated. User must select a time range of at least 1 hour. System should validate and prevent selection if duration is less than 1 hour.

---

## TC-077: Display reservation summary panel
- **Priority**: P0
- **Category**: UI/UX
- **Preconditions**: 
  - User is on crematorium detail page
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Verify reservation summary panel is displayed
- **Expected Result**: 
  - Reservation summary panel is visible
  - Panel shows selected information (when selections are made)
  - Panel updates in real-time
- **Status**: pending
- **Notes**: -

---

## TC-078: Reservation summary updates in real-time
- **Priority**: P0
- **Category**: UI/UX
- **Preconditions**: 
  - User is on crematorium detail page
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Verify summary updates with furnace selection
  4. Select date
  5. Verify summary updates with date
  6. Select time slot
  7. Verify summary updates with time and total price
- **Expected Result**: 
  - Summary updates immediately when selections change
  - Selected date, time (start ~ end), furnace type, and total price are displayed
  - Updates occur without page refresh
- **Status**: pending
- **Notes**: -

---

## TC-079: Reserve button disabled until required selections made
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Verify "예약하기" (Reserve) button is disabled initially
  3. Select only furnace type (no date/time)
  4. Verify button remains disabled
  5. Select date (no time)
  6. Verify button remains disabled
  7. Select time slot
  8. Verify button becomes enabled
- **Expected Result**: 
  - Reserve button is disabled until both furnace type and valid time slot are selected
  - Button enables only when all required fields are selected
  - Visual state clearly indicates disabled/enabled
- **Status**: pending
- **Notes**: -

---

## TC-080: Click Reserve button navigates to Deceased Information Input
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type, date, and time slot
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date
  4. Select time slot
  5. Click "예약하기" (Reserve) button
  6. Verify navigation
- **Expected Result**: 
  - User is navigated to Deceased Information Input page
  - Selected information is passed to next page
  - Navigation is smooth
- **Status**: pending
- **Notes**: Expected path: `/reservations/deceased-info` or `/reservations/input`

---

## TC-081: Time slot availability calculated per furnace type
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on crematorium detail page
  - Multiple furnace types exist
  - Different furnaces have different availability
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select Furnace Type A
  3. Select date
  4. Note available time slots
  5. Select Furnace Type B
  6. Verify time slots update based on Furnace Type B availability
- **Expected Result**: 
  - Time slot availability is calculated individually per furnace type
  - Changing furnace type updates available time slots
  - Each furnace type shows its own availability
- **Status**: pending
- **Notes**: -

---

## TC-082: Empty state when all inventory unavailable for selected date
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on crematorium detail page
  - User has selected furnace type and date
  - All time slots are unavailable for selected date
- **Test Steps**:
  1. Navigate to crematorium detail page
  2. Select furnace type
  3. Select date with no available slots
  4. Verify empty state message
- **Expected Result**: 
  - Empty state message is displayed
  - Message indicates no available time slots for selected date
  - Message suggests selecting different date
- **Status**: pending
- **Notes**: -

---




