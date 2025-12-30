# Reservation History Page Module Test Cases

## Module: Reservation History Page

---

## TC-137: Display reservation history tabs
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is logged in
- **Test Steps**:
  1. Navigate to `/reservations` or `/reservations/history`
  2. Verify tabs are displayed:
     - All
     - Reserved
     - Completed
     - Canceled
- **Expected Result**: 
  - All tabs are visible
  - Tabs are properly labeled
  - Tabs are clickable
- **Status**: pending
- **Notes**: -

---

## TC-138: Switch between tabs - All
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on Reservation History page
  - User has reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click on "All" tab
  3. Verify reservations are displayed
- **Expected Result**: 
  - "All" tab is selected
  - All reservations are displayed (regardless of status)
  - List updates without page reload
- **Status**: pending
- **Notes**: Tabs filter data dynamically without page reload

---

## TC-139: Switch between tabs - Reserved
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on Reservation History page
  - User has reserved reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click on "Reserved" tab
  3. Verify reservations are displayed
- **Expected Result**: 
  - "Reserved" tab is selected
  - Only reserved status reservations are displayed
  - List updates without page reload
- **Status**: pending
- **Notes**: -

---

## TC-140: Switch between tabs - Completed
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on Reservation History page
  - User has completed reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click on "Completed" tab
  3. Verify reservations are displayed
- **Expected Result**: 
  - "Completed" tab is selected
  - Only completed status reservations are displayed
  - List updates without page reload
- **Status**: pending
- **Notes**: -

---

## TC-141: Switch between tabs - Canceled
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on Reservation History page
  - User has canceled reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click on "Canceled" tab
  3. Verify reservations are displayed
- **Expected Result**: 
  - "Canceled" tab is selected
  - Only canceled status reservations are displayed
  - List updates without page reload
- **Status**: pending
- **Notes**: -

---

## TC-142: Display reservation card information
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - User has reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Verify reservation cards display:
     - Crematorium Information (thumbnail image, name, furnace name, type tags, ownership tags)
     - Deceased Information (Name, Age, Gender)
     - Reservation Date & Time (format: YYYY.MM.DD (Day) HH:MM ~ HH:MM)
     - Reservation Amount (total price)
     - Reservation Status (Reserved/Completed/Canceled)
- **Expected Result**: 
  - All reservation card information is displayed correctly
  - Information is accurate and well-formatted
  - Cards are properly styled
- **Status**: pending
- **Notes**: -

---

## TC-143: Filter by Crematorium Type
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - Filter options are available
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click on Crematorium Type filter
  3. Select one or more types
  4. Verify list updates
- **Expected Result**: 
  - Filter chips/options are available
  - Multi-select is supported
  - List updates to show only matching reservations
  - Filter works across all tabs
- **Status**: pending
- **Notes**: Multi-select allowed

---

## TC-144: Filter by Ownership Type
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - Filter options are available
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click on Ownership Type filter
  3. Select one or more ownership types
  4. Verify list updates
- **Expected Result**: 
  - Filter chips/options are available
  - Multi-select is supported
  - List updates to show only matching reservations
  - Filter works across all tabs
- **Status**: pending
- **Notes**: Multi-select allowed

---

## TC-145: Filter by Date Range - Last 1 Month
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - Date range filter is available
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Select "Last 1 Month" from date range filter
  3. Verify list updates
- **Expected Result**: 
  - Date range filter is available
  - "Last 1 Month" option works
  - List shows only reservations created within last 1 month
  - Filter uses created_at as reference
- **Status**: pending
- **Notes**: Date range filter uses reservation created date (created_at)

---

## TC-146: Filter by Date Range - Last 3 Months
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Select "Last 3 Months" from date range filter
  3. Verify list updates
- **Expected Result**: 
  - "Last 3 Months" option works
  - List shows only reservations created within last 3 months
- **Status**: pending
- **Notes**: -

---

## TC-147: Filter by Date Range - Last 6 Months
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Select "Last 6 Months" from date range filter
  3. Verify list updates
- **Expected Result**: 
  - "Last 6 Months" option works
  - List shows only reservations created within last 6 months
- **Status**: pending
- **Notes**: -

---

## TC-148: Filter by Date Range - Last 1 Year
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Select "Last 1 Year" from date range filter
  3. Verify list updates
- **Expected Result**: 
  - "Last 1 Year" option works
  - List shows only reservations created within last 1 year
- **Status**: pending
- **Notes**: -

---

## TC-149: Combined filters (Type, Ownership, Date Range)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Select Crematorium Type filter
  3. Select Ownership Type filter
  4. Select Date Range filter
  5. Verify combined filter results
- **Expected Result**: 
  - Multiple filters can be applied simultaneously
  - List shows reservations matching all selected filters
  - Filter combinations work correctly
- **Status**: pending
- **Notes**: -

---

## TC-150: Click reservation card navigates to detail page
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on Reservation History page
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click on a reservation card
  3. Verify navigation
- **Expected Result**: 
  - User is navigated to Reservation Detail Page
  - Detail page shows full reservation information
  - Navigation is smooth
- **Status**: pending
- **Notes**: -

---

## TC-151: Cancel Reservation button visible for active reservations
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - User has active (reserved) reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Verify "Cancel Reservation" button is visible on active reservations
  3. Check button is not visible on completed/canceled reservations
- **Expected Result**: 
  - "Cancel Reservation" button is visible only for active reservations
  - Button is hidden or disabled for completed/canceled reservations
  - Button state is clear
- **Status**: pending
- **Notes**: Visible only when reservation is still active and cancelable

---

## TC-152: Cancel Reservation button hidden for completed reservations
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - User has completed reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Switch to "Completed" tab
  3. Verify "Cancel Reservation" button is not visible
- **Expected Result**: 
  - "Cancel Reservation" button is not visible on completed reservations
  - Completed reservations show only view details option
- **Status**: pending
- **Notes**: -

---

## TC-153: Cancel Reservation button hidden for canceled reservations
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - User has canceled reservations
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Switch to "Canceled" tab
  3. Verify "Cancel Reservation" button is not visible
- **Expected Result**: 
  - "Cancel Reservation" button is not visible on canceled reservations
  - Canceled reservations show only view details option
- **Status**: pending
- **Notes**: -

---

## TC-154: Click Cancel Reservation shows confirmation modal
- **Priority**: P0
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Reservation History page
  - User has active reservation
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Click "Cancel Reservation" button on an active reservation
  3. Verify confirmation modal appears
- **Expected Result**: 
  - Confirmation modal is displayed
  - Modal message: "Are you sure you want to cancel this reservation? After cancellation, rebooking at the same time slot may not be available."
  - Modal has Confirm and Cancel options
- **Status**: pending
- **Notes**: -

---

## TC-155: Confirm cancellation updates reservation status
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation History page
  - User clicked Cancel Reservation and confirmation modal is open
- **Test Steps**:
  1. Click "Confirm" in cancellation confirmation modal
  2. Verify API update is triggered
  3. Verify reservation status updates to "Canceled"
- **Expected Result**: 
  - API update is triggered to cancel reservation
  - Reservation status is updated to "Canceled"
  - Success modal is displayed
- **Status**: pending
- **Notes**: -

---

## TC-156: Cancellation success modal displayed
- **Priority**: P0
- **Category**: UI/UX
- **Preconditions**: 
  - User confirmed cancellation
- **Test Steps**:
  1. Confirm cancellation
  2. Verify success modal is displayed
- **Expected Result**: 
  - Success modal is displayed
  - Message: "Your reservation has been successfully canceled."
  - Subtext: "You can check canceled reservations in the history list."
- **Status**: pending
- **Notes**: -

---

## TC-157: Canceled reservation moves to Canceled tab automatically
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User canceled a reservation
- **Test Steps**:
  1. Cancel a reservation
  2. Verify reservation automatically moves to Canceled tab
  3. Switch to Canceled tab and verify reservation appears
- **Expected Result**: 
  - After cancellation, reservation automatically moves to Canceled tab
  - Reservation no longer appears in Reserved tab
  - Reservation appears in Canceled tab
- **Status**: pending
- **Notes**: -

---

## TC-158: Cancellation only allowed for active reservations
- **Priority**: P0
- **Category**: Security
- **Preconditions**: 
  - User is on Reservation History page
- **Test Steps**:
  1. Verify cancellation is only allowed for reservations that are still active
  2. Verify cancellation is not allowed for reservations that have passed scheduled time
  3. Check button visibility/state
- **Expected Result**: 
  - Cancellation is only allowed for active reservations
  - Reservations that have passed scheduled time cannot be canceled
  - Button state reflects cancellation eligibility
- **Status**: pending
- **Notes**: Cancellation is only allowed for reservations that are still active and have not passed their scheduled time

---

## TC-159: Reservation date format display
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Reservation History page
- **Test Steps**:
  1. Navigate to Reservation History page
  2. Verify reservation date format: {YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}
  3. Check format matches specification
- **Expected Result**: 
  - Date format is displayed as: YYYY.MM.DD (Day) HH:MM ~ HH:MM
  - Format is consistent across all reservations
  - Format is readable
- **Status**: pending
- **Notes**: Display format: {YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}, Backend stored as: {YYYY.MM.DD HH:MM:SS}

---

## TC-160: Reservation History page requires authentication
- **Priority**: P0
- **Category**: Security
- **Preconditions**: 
  - User is logged out
- **Test Steps**:
  1. Try to navigate to `/reservations` or `/reservations/history` while logged out
  2. Verify access control
- **Expected Result**: 
  - User is redirected to login page
  - Or access is denied with appropriate message
  - Reservation History page is not accessible without authentication
- **Status**: pending
- **Notes**: -

---

