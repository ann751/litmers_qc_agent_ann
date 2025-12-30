# Home Page Module Test Cases

## Module: Home Page

---

## TC-011: Display three major regions
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User navigates to home page (`/` or `/home`)
- **Test Steps**:
  1. Navigate to home page
  2. Verify three regions are displayed:
     - Bắc (북부) - Northern region
     - Trung (중부) - Central region
     - Nam (남부) - Southern region
- **Expected Result**: 
  - All three regions are visible on the page
  - Region labels are displayed correctly (both Vietnamese and Korean)
  - Regions are clearly distinguishable
- **Status**: pending
- **Notes**: -

---

## TC-012: Display cities under each region
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on home page
  - Regions have registered cities
- **Test Steps**:
  1. Navigate to home page
  2. Verify cities are displayed under each region
  3. Check that city icons are circular image icons
  4. Verify cities are organized under their respective regions
- **Expected Result**: 
  - Cities are displayed as circular image icons
  - Cities are grouped under correct regions
  - Icons are visible and properly formatted
- **Status**: pending
- **Notes**: -

---

## TC-013: Navigate to crematorium list when clicking city icon
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on home page
  - City icons are displayed
- **Test Steps**:
  1. Navigate to home page
  2. Click on a city icon under any region
  3. Verify navigation occurs
- **Expected Result**: 
  - User is navigated to crematorium list page
  - URL includes filter parameters for selected region and city
  - Crematorium list is filtered by the selected location
- **Status**: pending
- **Notes**: Expected URL format: `/crematoriums?region={region}&city={city}`

---

## TC-014: Display AD banner carousel at bottom
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on home page
  - Banners are configured
- **Test Steps**:
  1. Navigate to home page
  2. Scroll to bottom of page
  3. Verify AD banner carousel is displayed
  4. Check carousel functionality (if multiple banners)
- **Expected Result**: 
  - AD banner carousel is visible at bottom of page
  - Carousel displays banners (if multiple)
  - Banners are properly formatted and visible
- **Status**: pending
- **Notes**: -

---

## TC-015: Click AD banner opens external link
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: 
  - User is on home page
  - AD banner with external link is displayed
- **Test Steps**:
  1. Navigate to home page
  2. Scroll to AD banner carousel
  3. Click on a banner with external link
  4. Verify link behavior
- **Expected Result**: 
  - External link opens in new tab (or same tab based on configuration)
  - Link URL is correct
  - Page navigation works as expected
- **Status**: pending
- **Notes**: -

---

## TC-016: Click AD banner opens internal link
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: 
  - User is on home page
  - AD banner with internal link is displayed
- **Test Steps**:
  1. Navigate to home page
  2. Scroll to AD banner carousel
  3. Click on a banner with internal link
  4. Verify navigation
- **Expected Result**: 
  - Internal link navigates to correct page within the site
  - Navigation occurs in same tab
  - Target page loads correctly
- **Status**: pending
- **Notes**: -

---

## TC-017: Empty state when region has no crematoriums
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on home page
  - A region has no registered crematoriums
- **Test Steps**:
  1. Navigate to home page
  2. Click on a city icon in a region with no crematoriums
  3. Verify empty state message
- **Expected Result**: 
  - Empty state message is displayed
  - Message indicates no crematoriums available in selected region/city
  - Message is user-friendly and clear
- **Status**: pending
- **Notes**: -

---

