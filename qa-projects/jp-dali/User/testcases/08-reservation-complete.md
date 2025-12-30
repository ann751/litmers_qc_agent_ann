# Reservation Complete Page Module Test Cases

## Module: Reservation Complete Page (예약 완료)

---

## TC-109: Display success message
- **Priority**: P0
- **Category**: UI/UX
- **Preconditions**: 
  - User has completed reservation form
  - User is navigated to Reservation Complete page
- **Test Steps**:
  1. Navigate to `/reservations/complete` or `/reservations/{id}/complete`
  2. Verify success message is displayed
- **Expected Result**: 
  - Success message is displayed: "예약이 성공적으로 완료되었습니다."
  - Sub-message is displayed: "예약 내역에서 확인하실 수 있습니다."
  - Success icon is displayed
- **Status**: pending
- **Notes**: -

---

## TC-110: Display crematorium reservation details
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Verify crematorium reservation details are displayed:
     - Crematorium name
     - Furnace type name
     - Furnace option/type
     - Date + day of week (e.g., 25.10.16 (T5))
     - Time range (start ~ end)
     - Reservation price (formatted)
- **Expected Result**: 
  - All crematorium reservation details are displayed correctly
  - Information matches user's selections
  - Format is correct (date with day of week, time range)
- **Status**: pending
- **Notes**: -

---

## TC-111: Display deceased information
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Verify deceased information is displayed:
     - 성함 (Name)
     - 성별 (Gender)
     - 나이 (Age)
     - (Optional) 사망 번호, 주민번호, 기타 필드
- **Expected Result**: 
  - Deceased information is displayed correctly
  - Information matches user's input
  - Optional fields are shown if provided
- **Status**: pending
- **Notes**: -

---

## TC-112: Date format with day of week
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Verify date format includes day of week
  3. Check format example: 25.10.16 (T5)
- **Expected Result**: 
  - Date is formatted as YYYY.MM.DD (Day)
  - Day of week is displayed in parentheses
  - Format is consistent and readable
- **Status**: pending
- **Notes**: Example format: 25.10.16 (T5)

---

## TC-113: Price formatting follows locale rules
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Verify price is formatted correctly
  3. Check format example: 30,000 VND
- **Expected Result**: 
  - Price is formatted according to locale rules
  - Thousands separators are used (e.g., 30,000)
  - Currency symbol is displayed (VND)
  - Format is consistent
- **Status**: pending
- **Notes**: Example: 30,000 VND

---

## TC-114: "예약 내역 바로 가기" button navigates to Reservation History
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Click "예약 내역 바로 가기" button
  3. Verify navigation
- **Expected Result**: 
  - User is navigated to Reservation History Page
  - Navigation is smooth
  - Reservation appears in history list
- **Status**: pending
- **Notes**: Expected path: `/reservations` or `/reservations/history`

---

## TC-115: Reservation saved to database
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User completes reservation form
- **Test Steps**:
  1. Complete reservation form
  2. Navigate to Reservation Complete page
  3. Verify reservation is saved
  4. Check database or Reservation History
- **Expected Result**: 
  - Reservation is successfully saved to database
  - Reservation can be retrieved from Reservation History
  - All data is correctly stored
- **Status**: pending
- **Notes**: -

---

## TC-116: Refresh page shows same confirmation UI
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Refresh the page
  3. Verify same confirmation UI is shown
- **Expected Result**: 
  - Page refresh shows same confirmation UI
  - Reservation remains saved
  - No errors occur
- **Status**: pending
- **Notes**: -

---

## TC-117: Reservation number display (if generated)
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Reservation Complete page
  - System generates reservation numbers
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Verify reservation number is displayed (if implemented)
- **Expected Result**: 
  - Reservation number is displayed (if feature is implemented)
  - Number is unique and formatted correctly
- **Status**: pending
- **Notes**: Optional field - may be displayed later

---

## TC-118: Success modal can be closed with X icon
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Reservation Complete page
  - Success modal has X icon
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Click X icon on success modal
  3. Verify modal closes or redirects
- **Expected Result**: 
  - X icon closes modal or redirects to Home
  - Behavior matches implementation
- **Status**: pending
- **Notes**: Optional behavior - may redirect to Home

---

## TC-119: Reservation Complete page responsive design
- **Priority**: P2
- **Category**: Responsive
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Test on desktop (1920x1080)
  2. Test on tablet (768x1024)
  3. Test on mobile (375x812)
  4. Verify layout and content
- **Expected Result**: 
  - Layout adapts to screen size
  - All information is readable
  - Button is accessible
  - Content is properly formatted
- **Status**: pending
- **Notes**: -

---

## TC-120: Reservation Complete page accessibility
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Reservation Complete page
- **Test Steps**:
  1. Navigate to Reservation Complete page
  2. Test keyboard navigation
  3. Verify screen reader compatibility
  4. Check focus indicators
- **Expected Result**: 
  - All elements are keyboard accessible
  - Screen reader can read success message and details
  - Focus indicators are visible
- **Status**: pending
- **Notes**: -
