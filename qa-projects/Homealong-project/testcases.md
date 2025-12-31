# Homealong Test Cases

## Overview
- **Project**: Homealong-project
- **Base URL**: https://homealong.bubbleapps.io/version-test
- **Environment**: Staging
- **Test Viewports**: Mobile (375x812), Desktop (1920x1080)
- **Generated**: 2025-12-15

---

## Test Case Legend
| Priority | Description |
|----------|-------------|
| **P0** | Critical - Core functionality, must pass |
| **P1** | High - Important features |
| **P2** | Medium - Secondary features |
| **P3** | Low - Edge cases, nice-to-have |

| Status | Symbol |
|--------|--------|
| Not Run | ⬜ |
| Passed | ✅ |
| Failed | ❌ |
| Blocked | 🚫 |
| Skipped | ⏭️ |

---

## 1. Authentication Tests

### TC-AUTH-001: Google Sign-up Button Display
- **Feature**: Google Authentication
- **Priority**: P0
- **Viewport**: Mobile, Desktop
- **Precondition**: User is on login page
- **Steps**:
  1. Navigate to the landing/login page
  2. Observe the "Sign up with Google" button
- **Expected Result**: 
  - Button is visible and clickable
  - Google icon is displayed
  - Button text reads "Sign up with Google"
- **Status**: ⬜

### TC-AUTH-002: Google Sign-up Flow - Success
- **Feature**: Google Authentication
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User has valid Google account
- **Steps**:
  1. Navigate to login page
  2. Tap "Sign up with Google" button
  3. Google OAuth popup/redirect appears
  4. Select/confirm Google account
  5. Complete authentication
- **Expected Result**: 
  - User is authenticated successfully
  - User is redirected to home/dashboard page
  - User session is created
- **Status**: ⬜

### TC-AUTH-003: Google Sign-up - Cancel Flow
- **Feature**: Google Authentication
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on login page
- **Steps**:
  1. Tap "Sign up with Google" button
  2. Google OAuth popup appears
  3. Cancel/close the popup
- **Expected Result**: 
  - User remains on login page
  - No error message displayed
  - User can retry authentication
- **Status**: ⬜

### TC-AUTH-004: Google Sign-up - Network Error
- **Feature**: Google Authentication
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: Network connection is unavailable
- **Steps**:
  1. Disable network connection
  2. Tap "Sign up with Google" button
- **Expected Result**: 
  - Appropriate error message displayed
  - User is prompted to check connection
  - Retry option available
- **Status**: ⬜

### TC-AUTH-005: Session Persistence
- **Feature**: Google Authentication
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Login successfully
  2. Close the app/browser
  3. Reopen the app/browser
  4. Navigate to the app URL
- **Expected Result**: 
  - User session is maintained
  - User is still logged in
  - User sees home/dashboard (not login page)
- **Status**: ⬜

### TC-AUTH-006: Logout Functionality
- **Feature**: Google Authentication
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Navigate to Profile/Settings page
  2. Tap Logout option
  3. Confirm logout if prompted
- **Expected Result**: 
  - User session is terminated
  - User is redirected to login page
  - Protected pages are no longer accessible
- **Status**: ⬜

---

## 2. Login/Landing Page Tests

### TC-LOGIN-001: Page Load and Branding
- **Feature**: Login Page
- **Priority**: P0
- **Viewport**: Mobile, Desktop
- **Precondition**: None
- **Steps**:
  1. Navigate to the app URL
- **Expected Result**: 
  - Page loads within 3 seconds
  - Homealong logo is displayed
  - Tagline "Explore listing and discover our services" is visible
- **Status**: ⬜

### TC-LOGIN-002: 4-Step Process Cards Display
- **Feature**: Login Page
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on login page
- **Steps**:
  1. Observe the 4 process cards on the page
- **Expected Result**: 
  - Step 1: "Request Housing" card visible with icon
  - Step 2: "Browse Listings" card visible with icon
  - Step 3: "Book a Tour" card visible with icon
  - Step 4: "Sign Contract" card visible with icon
  - Cards are arranged in 2x2 grid
- **Status**: ⬜

### TC-LOGIN-003: Visual Design Consistency
- **Feature**: Login Page
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on login page
- **Steps**:
  1. Verify color scheme matches design system
  2. Check typography (Pretendard font)
  3. Verify card styling (rounded corners, shadows)
- **Expected Result**: 
  - Purple gradient branding applied
  - Correct fonts used
  - Cards have 16px border radius
  - Cards have subtle shadow effect
- **Status**: ⬜

### TC-LOGIN-004: Responsive Layout - Mobile
- **Feature**: Login Page
- **Priority**: P1
- **Viewport**: Mobile (375px)
- **Precondition**: None
- **Steps**:
  1. Open app on mobile viewport (375x812)
  2. Verify all elements are visible without horizontal scroll
- **Expected Result**: 
  - All content fits within mobile viewport
  - No horizontal scrolling required
  - Elements are properly sized for touch
- **Status**: ⬜

### TC-LOGIN-005: Responsive Layout - Desktop
- **Feature**: Login Page
- **Priority**: P2
- **Viewport**: Desktop (1920px)
- **Precondition**: None
- **Steps**:
  1. Open app on desktop viewport (1920x1080)
  2. Verify layout adapts appropriately
- **Expected Result**: 
  - Content is centered or appropriately positioned
  - No layout breaks
  - Readable and usable on large screen
- **Status**: ⬜

---

## 3. Home/Dashboard Tests

### TC-HOME-001: Dashboard Access After Login
- **Feature**: Home/Dashboard
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Complete login process
  2. Observe the dashboard page
- **Expected Result**: 
  - Dashboard page loads successfully
  - User profile/name is visible
  - Main navigation elements present
- **Status**: ⬜

### TC-HOME-002: Navigation to Main Features
- **Feature**: Home/Dashboard
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on dashboard
- **Steps**:
  1. Verify navigation to Request Housing
  2. Verify navigation to Browse Listings
  3. Verify navigation to Profile
- **Expected Result**: 
  - All main features are accessible
  - Navigation is smooth and responsive
- **Status**: ⬜

### TC-HOME-003: Recent Activity Display
- **Feature**: Home/Dashboard
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User has previous activity
- **Steps**:
  1. Login as user with previous activity
  2. Check for recent activity section
- **Expected Result**: 
  - Recent saved listings shown (if any)
  - Recent searches displayed
  - Activity timestamps are correct
- **Status**: ⬜

---

## 4. Request Housing Tests

### TC-REQ-001: Access Request Housing Page
- **Feature**: Request Housing
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Navigate to Request Housing page
- **Expected Result**: 
  - Page loads successfully
  - Form fields are visible
  - Submit button is present
- **Status**: ⬜

### TC-REQ-002: Location Preference Input
- **Feature**: Request Housing
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on Request Housing page
- **Steps**:
  1. Locate location input field
  2. Enter a valid location
  3. Verify input is accepted
- **Expected Result**: 
  - Location field accepts text input
  - Autocomplete suggestions appear (if implemented)
  - Valid location is stored
- **Status**: ⬜

### TC-REQ-003: Budget Range Selection
- **Feature**: Request Housing
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on Request Housing page
- **Steps**:
  1. Locate budget range selector
  2. Set minimum and maximum budget
- **Expected Result**: 
  - Budget slider/input works correctly
  - Min cannot exceed max
  - Values are displayed clearly
- **Status**: ⬜

### TC-REQ-004: Property Type Selection
- **Feature**: Request Housing
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on Request Housing page
- **Steps**:
  1. Locate property type options
  2. Select one or more property types
- **Expected Result**: 
  - Options available: Apartment, House, Studio, etc.
  - Selection is visually indicated
  - Multiple selection works (if supported)
- **Status**: ⬜

### TC-REQ-005: Room Count Selection
- **Feature**: Request Housing
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on Request Housing page
- **Steps**:
  1. Select number of bedrooms
  2. Select number of bathrooms
- **Expected Result**: 
  - Bedroom count selector works
  - Bathroom count selector works
  - Valid range of options available
- **Status**: ⬜

### TC-REQ-006: Move-in Date Selection
- **Feature**: Request Housing
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on Request Housing page
- **Steps**:
  1. Tap on move-in date field
  2. Select a future date
- **Expected Result**: 
  - Date picker appears
  - Past dates are disabled
  - Selected date is displayed correctly
- **Status**: ⬜

### TC-REQ-007: Submit Housing Request - Success
- **Feature**: Request Housing
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: All required fields filled
- **Steps**:
  1. Fill in all required fields
  2. Tap Submit button
- **Expected Result**: 
  - Request is submitted successfully
  - Confirmation message displayed
  - User is redirected or shown next steps
- **Status**: ⬜

### TC-REQ-008: Submit Housing Request - Validation
- **Feature**: Request Housing
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: Required fields empty
- **Steps**:
  1. Leave required fields empty
  2. Tap Submit button
- **Expected Result**: 
  - Form is not submitted
  - Validation errors displayed
  - Required fields highlighted
- **Status**: ⬜

---

## 5. Browse Listings Tests

### TC-LIST-001: Access Listings Page
- **Feature**: Browse Listings
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Navigate to Browse Listings page
- **Expected Result**: 
  - Page loads successfully
  - Property cards are displayed
  - Filter options visible
- **Status**: ⬜

### TC-LIST-002: Property Card Display
- **Feature**: Browse Listings
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: Listings are available
- **Steps**:
  1. View property cards on listings page
- **Expected Result**: 
  - Each card shows property image
  - Price is displayed
  - Location information visible
  - View details button/tap area present
- **Status**: ⬜

### TC-LIST-003: Filter by Price
- **Feature**: Browse Listings
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on listings page
- **Steps**:
  1. Open filter options
  2. Set price range filter
  3. Apply filter
- **Expected Result**: 
  - Only properties within price range shown
  - Filter indicator visible
  - Clear filter option available
- **Status**: ⬜

### TC-LIST-004: Filter by Location
- **Feature**: Browse Listings
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on listings page
- **Steps**:
  1. Open filter options
  2. Select/enter location filter
  3. Apply filter
- **Expected Result**: 
  - Only properties in selected location shown
  - Filter correctly applied
- **Status**: ⬜

### TC-LIST-005: Filter by Property Type
- **Feature**: Browse Listings
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on listings page
- **Steps**:
  1. Open filter options
  2. Select property type (e.g., Apartment)
  3. Apply filter
- **Expected Result**: 
  - Only selected property types shown
  - Filter indicator visible
- **Status**: ⬜

### TC-LIST-006: Sort Listings
- **Feature**: Browse Listings
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on listings page
- **Steps**:
  1. Locate sort option
  2. Select sort by price (low to high)
  3. Select sort by price (high to low)
- **Expected Result**: 
  - Listings reorder correctly
  - Sort selection is indicated
- **Status**: ⬜

### TC-LIST-007: No Results State
- **Feature**: Browse Listings
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User applies restrictive filters
- **Steps**:
  1. Apply filters with no matching results
- **Expected Result**: 
  - Empty state message displayed
  - Suggestion to modify filters
  - Clear filters option available
- **Status**: ⬜

### TC-LIST-008: Scroll and Load More
- **Feature**: Browse Listings
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: Many listings available
- **Steps**:
  1. Scroll down through listings
  2. Continue scrolling to load more
- **Expected Result**: 
  - Smooth scrolling
  - Additional listings load (pagination/infinite scroll)
  - Loading indicator shown during fetch
- **Status**: ⬜

### TC-LIST-009: Map View Toggle
- **Feature**: Browse Listings
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on listings page
- **Steps**:
  1. Locate map view toggle
  2. Switch to map view
  3. Switch back to list view
- **Expected Result**: 
  - Map displays property locations
  - Properties are marked on map
  - Toggle works in both directions
- **Status**: ⬜

---

## 6. Property Detail Tests

### TC-DETAIL-001: Access Property Detail Page
- **Feature**: Property Detail
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on listings page
- **Steps**:
  1. Tap on a property card
- **Expected Result**: 
  - Property detail page opens
  - Full property information displayed
  - Back navigation available
- **Status**: ⬜

### TC-DETAIL-002: Image Gallery/Carousel
- **Feature**: Property Detail
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on property detail page
- **Steps**:
  1. View property images
  2. Swipe through carousel (if multiple images)
- **Expected Result**: 
  - Images load correctly
  - Carousel navigation works
  - Image count indicator visible
- **Status**: ⬜

### TC-DETAIL-003: Property Information Display
- **Feature**: Property Detail
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on property detail page
- **Steps**:
  1. Review all property details
- **Expected Result**: 
  - Property size displayed
  - Number of rooms shown
  - Amenities listed
  - Price clearly visible
  - Location/address shown
- **Status**: ⬜

### TC-DETAIL-004: Location Map Display
- **Feature**: Property Detail
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on property detail page
- **Steps**:
  1. Scroll to location section
  2. View map
- **Expected Result**: 
  - Map loads correctly
  - Property location marked
  - Map is interactive (zoom, pan)
- **Status**: ⬜

### TC-DETAIL-005: Book a Tour Button
- **Feature**: Property Detail
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on property detail page
- **Steps**:
  1. Locate "Book a Tour" button
  2. Tap the button
- **Expected Result**: 
  - Button is visible and clickable
  - User is navigated to booking page
- **Status**: ⬜

### TC-DETAIL-006: Save/Favorite Property
- **Feature**: Property Detail
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on property detail page
- **Steps**:
  1. Locate favorite/save button
  2. Tap to save property
  3. Tap again to unsave
- **Expected Result**: 
  - Property is saved to favorites
  - Visual feedback (icon change)
  - Toggle works correctly
- **Status**: ⬜

### TC-DETAIL-007: Contact Agent/Landlord
- **Feature**: Property Detail
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on property detail page
- **Steps**:
  1. Locate contact button/link
  2. Tap to contact
- **Expected Result**: 
  - Contact option available (call, message, email)
  - Action is initiated correctly
- **Status**: ⬜

---

## 7. Book a Tour Tests

### TC-TOUR-001: Access Booking Page
- **Feature**: Book a Tour
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User taps "Book a Tour" from property detail
- **Steps**:
  1. Navigate to booking page
- **Expected Result**: 
  - Booking page loads
  - Property info shown
  - Date/time selection available
- **Status**: ⬜

### TC-TOUR-002: Calendar Date Selection
- **Feature**: Book a Tour
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on booking page
- **Steps**:
  1. View calendar
  2. Select an available date
- **Expected Result**: 
  - Calendar displays current and future dates
  - Past dates disabled
  - Unavailable dates indicated
  - Selected date highlighted
- **Status**: ⬜

### TC-TOUR-003: Time Slot Selection
- **Feature**: Book a Tour
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: Date is selected
- **Steps**:
  1. View available time slots
  2. Select a time slot
- **Expected Result**: 
  - Available time slots displayed
  - Unavailable slots disabled/hidden
  - Selected slot highlighted
- **Status**: ⬜

### TC-TOUR-004: Tour Type Selection
- **Feature**: Book a Tour
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on booking page
- **Steps**:
  1. Locate tour type options
  2. Select "In-person" or "Virtual"
- **Expected Result**: 
  - Both options available
  - Selection is indicated
  - Virtual may show additional info (video link)
- **Status**: ⬜

### TC-TOUR-005: Confirm Booking - Success
- **Feature**: Book a Tour
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: Date, time, and type selected
- **Steps**:
  1. Complete all booking fields
  2. Tap Confirm/Book button
- **Expected Result**: 
  - Booking is confirmed
  - Confirmation message displayed
  - Booking details shown
  - Notification/email sent
- **Status**: ⬜

### TC-TOUR-006: Booking Validation
- **Feature**: Book a Tour
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: Required fields incomplete
- **Steps**:
  1. Leave date or time unselected
  2. Tap Confirm button
- **Expected Result**: 
  - Booking not processed
  - Validation errors shown
  - Required fields indicated
- **Status**: ⬜

### TC-TOUR-007: Time Slot Unavailable
- **Feature**: Book a Tour
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: Selected slot becomes unavailable
- **Steps**:
  1. Select a time slot
  2. Simulate slot becoming unavailable
  3. Try to confirm
- **Expected Result**: 
  - Error message displayed
  - Alternative slots suggested
  - User can select different time
- **Status**: ⬜

---

## 8. Sign Contract Tests

### TC-CONTRACT-001: Access Contract Page
- **Feature**: Sign Contract
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User has completed tour or is eligible
- **Steps**:
  1. Navigate to Sign Contract page
- **Expected Result**: 
  - Contract page loads
  - Document is viewable
  - Signature area visible
- **Status**: ⬜

### TC-CONTRACT-002: Contract Document Viewing
- **Feature**: Sign Contract
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on contract page
- **Steps**:
  1. View contract document
  2. Scroll through all pages/sections
- **Expected Result**: 
  - Document is readable
  - All pages accessible
  - Zoom/pinch supported (if applicable)
- **Status**: ⬜

### TC-CONTRACT-003: Terms and Conditions
- **Feature**: Sign Contract
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on contract page
- **Steps**:
  1. Locate terms and conditions
  2. Review and accept checkbox
- **Expected Result**: 
  - Terms are viewable
  - Checkbox to accept is present
  - Cannot proceed without accepting
- **Status**: ⬜

### TC-CONTRACT-004: Document Upload
- **Feature**: Sign Contract
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on contract page
- **Steps**:
  1. Locate document upload section
  2. Upload required documents (ID, proof of income)
- **Expected Result**: 
  - Upload interface works
  - Supported formats indicated
  - Upload progress shown
  - Successful upload confirmed
- **Status**: ⬜

### TC-CONTRACT-005: Digital Signature
- **Feature**: Sign Contract
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: Documents uploaded
- **Steps**:
  1. Locate signature field
  2. Draw/enter digital signature
- **Expected Result**: 
  - Signature pad works
  - Signature is captured
  - Clear/retry option available
- **Status**: ⬜

### TC-CONTRACT-006: Submit Signed Contract - Success
- **Feature**: Sign Contract
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: All requirements met, signed
- **Steps**:
  1. Complete all requirements
  2. Tap Submit/Sign button
- **Expected Result**: 
  - Contract is submitted
  - Confirmation message displayed
  - User receives copy/confirmation
- **Status**: ⬜

### TC-CONTRACT-007: Missing Documents Validation
- **Feature**: Sign Contract
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: Required documents not uploaded
- **Steps**:
  1. Attempt to submit without documents
- **Expected Result**: 
  - Submission blocked
  - Missing documents highlighted
  - Error message displayed
- **Status**: ⬜

---

## 9. Profile/Settings Tests

### TC-PROFILE-001: Access Profile Page
- **Feature**: Profile/Settings
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Navigate to Profile page
- **Expected Result**: 
  - Profile page loads
  - User information displayed
  - Settings options visible
- **Status**: ⬜

### TC-PROFILE-002: View Personal Information
- **Feature**: Profile/Settings
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on profile page
- **Steps**:
  1. View personal info section
- **Expected Result**: 
  - Name displayed
  - Email displayed
  - Profile photo (if set)
- **Status**: ⬜

### TC-PROFILE-003: Edit Personal Information
- **Feature**: Profile/Settings
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on profile page
- **Steps**:
  1. Tap edit button
  2. Modify personal info
  3. Save changes
- **Expected Result**: 
  - Edit mode enabled
  - Changes can be saved
  - Confirmation displayed
- **Status**: ⬜

### TC-PROFILE-004: View Saved Listings
- **Feature**: Profile/Settings
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User has saved listings
- **Steps**:
  1. Navigate to saved listings section
- **Expected Result**: 
  - Saved properties displayed
  - Can tap to view details
  - Can remove from saved
- **Status**: ⬜

### TC-PROFILE-005: View Tour History
- **Feature**: Profile/Settings
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User has booked tours
- **Steps**:
  1. Navigate to tour history section
- **Expected Result**: 
  - Past and upcoming tours listed
  - Tour details visible
  - Status indicators present
- **Status**: ⬜

### TC-PROFILE-006: View Contract History
- **Feature**: Profile/Settings
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User has contracts
- **Steps**:
  1. Navigate to contract history
- **Expected Result**: 
  - Contract history displayed
  - Status of each contract shown
  - Can view contract details
- **Status**: ⬜

### TC-PROFILE-007: Notification Settings
- **Feature**: Profile/Settings
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on settings page
- **Steps**:
  1. Navigate to notification settings
  2. Toggle notification preferences
- **Expected Result**: 
  - Notification options displayed
  - Toggles work correctly
  - Settings are saved
- **Status**: ⬜

---

## 10. Navigation & UI Tests

### TC-NAV-001: Bottom Navigation Bar
- **Feature**: Navigation
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Verify bottom navigation is visible
  2. Tap each navigation item
- **Expected Result**: 
  - Navigation bar visible on main screens
  - Each item navigates correctly
  - Active state indicated
- **Status**: ⬜

### TC-NAV-002: Back Navigation
- **Feature**: Navigation
- **Priority**: P0
- **Viewport**: Mobile
- **Precondition**: User is on inner page
- **Steps**:
  1. Navigate to a detail page
  2. Tap back button
- **Expected Result**: 
  - User returns to previous page
  - Page state preserved (scroll position, etc.)
- **Status**: ⬜

### TC-NAV-003: Page Transitions
- **Feature**: Navigation
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User navigates between pages
- **Steps**:
  1. Navigate between various pages
  2. Observe transitions
- **Expected Result**: 
  - Transitions are smooth
  - No jarring jumps
  - Loading states shown when needed
- **Status**: ⬜

### TC-NAV-004: Touch Target Size
- **Feature**: UI Components
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: User is on any page
- **Steps**:
  1. Verify buttons and interactive elements
  2. Check touch target sizes
- **Expected Result**: 
  - Minimum 44x44px touch targets
  - Easy to tap without misclicks
- **Status**: ⬜

---

## 11. Performance Tests

### TC-PERF-001: Initial Page Load Time
- **Feature**: Performance
- **Priority**: P1
- **Viewport**: Mobile
- **Precondition**: Clear cache
- **Steps**:
  1. Clear browser/app cache
  2. Navigate to app URL
  3. Measure load time
- **Expected Result**: 
  - Page loads within 3 seconds
  - Content is visible quickly
- **Status**: ⬜

### TC-PERF-002: Page Transition Speed
- **Feature**: Performance
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is logged in
- **Steps**:
  1. Navigate between pages
  2. Measure transition times
- **Expected Result**: 
  - Transitions complete within 1 second
  - No visible lag
- **Status**: ⬜

### TC-PERF-003: Image Loading
- **Feature**: Performance
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on listings page
- **Steps**:
  1. Load listings page
  2. Observe image loading
- **Expected Result**: 
  - Images load progressively
  - Lazy loading implemented
  - Placeholders shown while loading
- **Status**: ⬜

---

## 12. Responsive Tests

### TC-RESP-001: Mobile Viewport (375px)
- **Feature**: Responsive
- **Priority**: P0
- **Viewport**: 375x812
- **Precondition**: None
- **Steps**:
  1. Set viewport to 375x812
  2. Navigate through all main pages
- **Expected Result**: 
  - All pages display correctly
  - No horizontal scroll
  - All features accessible
- **Status**: ⬜

### TC-RESP-002: Desktop Viewport (1920px)
- **Feature**: Responsive
- **Priority**: P1
- **Viewport**: 1920x1080
- **Precondition**: None
- **Steps**:
  1. Set viewport to 1920x1080
  2. Navigate through all main pages
- **Expected Result**: 
  - Layout adapts to larger screen
  - Content readable and usable
  - No broken layouts
- **Status**: ⬜

### TC-RESP-003: Orientation Change
- **Feature**: Responsive
- **Priority**: P2
- **Viewport**: Mobile
- **Precondition**: User is on any page
- **Steps**:
  1. Rotate device/viewport (portrait to landscape)
  2. Verify layout adjustment
- **Expected Result**: 
  - Layout adapts to orientation
  - No content cut off
  - Functionality maintained
- **Status**: ⬜

---

## Summary

| Category | Total | P0 | P1 | P2 | P3 |
|----------|-------|----|----|----|----|
| Authentication | 6 | 3 | 3 | 0 | 0 |
| Login/Landing | 5 | 2 | 1 | 2 | 0 |
| Home/Dashboard | 3 | 2 | 0 | 1 | 0 |
| Request Housing | 8 | 4 | 2 | 0 | 0 |
| Browse Listings | 9 | 2 | 3 | 4 | 0 |
| Property Detail | 7 | 3 | 3 | 1 | 0 |
| Book a Tour | 7 | 3 | 2 | 2 | 0 |
| Sign Contract | 7 | 5 | 1 | 0 | 0 |
| Profile/Settings | 7 | 1 | 2 | 4 | 0 |
| Navigation & UI | 4 | 2 | 1 | 1 | 0 |
| Performance | 3 | 0 | 1 | 2 | 0 |
| Responsive | 3 | 1 | 1 | 1 | 0 |
| **TOTAL** | **69** | **28** | **20** | **18** | **0** |

---

*Generated: 2025-12-15*
*Test Cases Version: 1.0*
