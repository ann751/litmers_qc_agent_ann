# Crematorium List Page Module Test Cases

## Module: Crematorium List Page

---

## TC-039: Display crematorium list
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User navigates to `/crematoriums` or filtered URL
  - Crematoriums exist in database
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Verify crematorium cards are displayed
  3. Check each card displays required information
- **Expected Result**: 
  - Crematorium cards are displayed in list
  - Each card shows: thumbnail image, furnace count, favorite button, name, address, type tags, price range
  - Cards are properly formatted and readable
- **Status**: pending
- **Notes**: -

---

## TC-040: Crematorium card displays thumbnail image
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on crematorium list page
  - Crematoriums have images
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Verify thumbnail images are displayed on cards
  3. Check image loading and display
- **Expected Result**: 
  - Thumbnail images are visible on each card
  - Images load correctly
  - Images are properly sized and formatted
- **Status**: pending
- **Notes**: -

---

## TC-041: Crematorium card displays furnace count
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Verify furnace count is displayed on cards
  3. Check that backup/standby furnaces are excluded
- **Expected Result**: 
  - Furnace count is displayed on each card
  - Count excludes backup/standby furnaces
  - Count is accurate
- **Status**: pending
- **Notes**: -

---

## TC-042: Crematorium card displays favorite button
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Verify favorite (wishlist) button is displayed on cards
  3. Check button is clickable
- **Expected Result**: 
  - Favorite button is visible on each card
  - Button is properly styled
  - Button is clickable
- **Status**: pending
- **Notes**: -

---

## TC-043: Favorite button requires login - logged out user
- **Priority**: P0
- **Category**: Security
- **Preconditions**: 
  - User is logged out
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page while logged out
  2. Click on favorite button
  3. Verify login prompt appears
- **Expected Result**: 
  - Login prompt/modal is displayed
  - User is prompted to login
  - Favorite action is not completed without login
- **Status**: pending
- **Notes**: -

---

## TC-044: Favorite button works for logged in user
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is logged in
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page while logged in
  2. Click on favorite button for a crematorium
  3. Verify crematorium is added to favorites
  4. Click again to verify unfavorite works
- **Expected Result**: 
  - Favorite button toggles favorite status
  - Visual feedback shows favorite/unfavorite state
  - Crematorium is added/removed from favorites list
- **Status**: pending
- **Notes**: -

---

## TC-045: Crematorium card displays name and address
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Verify crematorium name is displayed on cards
  3. Verify crematorium address is displayed on cards
- **Expected Result**: 
  - Name is clearly visible and readable
  - Address is clearly visible and readable
  - Text is properly formatted
- **Status**: pending
- **Notes**: -

---

## TC-046: Crematorium card displays type tags
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
  - Crematoriums have type tags
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Verify crematorium type tags are displayed on cards
  3. Check tags show correct types (Columbarium / Arboretum / Cemetery)
- **Expected Result**: 
  - Type tags are visible on cards
  - Tags display correct crematorium types
  - Tags are properly styled
- **Status**: pending
- **Notes**: -

---

## TC-047: Crematorium card displays price range
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
  - Crematoriums have furnaces with prices
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Verify price range is displayed on cards
  3. Check format: "Lowest price ~ Highest price"
  4. Verify prices exclude inactive furnaces
- **Expected Result**: 
  - Price range is displayed correctly
  - Format shows lowest ~ highest price
  - Prices are calculated from active furnaces only
  - Price data comes from host-registered furnace list
- **Status**: pending
- **Notes**: -

---

## TC-048: Filter by Crematorium Type
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
  - Filter options are available
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Click on Crematorium Type filter
  3. Select one or more types
  4. Verify list updates
- **Expected Result**: 
  - Filter chips/options are available
  - Multi-select is supported
  - List updates to show only matching crematoriums
  - Filter state is maintained
- **Status**: pending
- **Notes**: -

---

## TC-049: Filter by Ownership Type
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
  - Filter options are available
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Click on Ownership Type filter
  3. Select one or more ownership types
  4. Verify list updates
- **Expected Result**: 
  - Filter chips/options are available
  - Multi-select is supported
  - List updates to show only matching crematoriums
  - Filter state is maintained
- **Status**: pending
- **Notes**: -

---

## TC-050: Multi-select filters (Type and Ownership)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Select multiple Crematorium Types
  3. Select multiple Ownership Types
  4. Verify combined filter results
- **Expected Result**: 
  - Multiple filters can be selected simultaneously
  - List shows crematoriums matching all selected filters
  - Filter combinations work correctly
- **Status**: pending
- **Notes**: -

---

## TC-051: Sort by 최신순 (Latest)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
  - Sorting dropdown is available
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Open sorting dropdown
  3. Select "최신순" (Latest)
  4. Verify list is sorted by latest first
- **Expected Result**: 
  - Sorting dropdown is accessible
  - "최신순" option is available
  - List is sorted correctly (newest first)
- **Status**: pending
- **Notes**: -

---

## TC-052: Sort by 찜 많은 순 (Most favorites)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
  - Sorting dropdown is available
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Open sorting dropdown
  3. Select "찜 많은 순" (Most favorites)
  4. Verify list is sorted by favorites count
- **Expected Result**: 
  - "찜 많은 순" option is available
  - List is sorted correctly (most favorites first)
- **Status**: pending
- **Notes**: -

---

## TC-055: No filters selected shows all crematoriums
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Ensure no filters are selected
  3. Verify all crematoriums in chosen region are displayed
- **Expected Result**: 
  - All crematoriums in the region are shown
  - No filtering is applied
  - List shows complete set
- **Status**: pending
- **Notes**: -

---

## TC-056: Click crematorium card navigates to detail page
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Click on a crematorium card
  3. Verify navigation occurs
- **Expected Result**: 
  - User is navigated to Crematorium Detail Page
  - URL includes crematorium ID
  - Detail page loads correctly
- **Status**: pending
- **Notes**: Expected URL format: `/crematoriums/{id}` or `/crematoriums/{id}/detail`

---

## TC-057: Empty state when no crematoriums match filters
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on crematorium list page
- **Test Steps**:
  1. Navigate to crematorium list page
  2. Apply filters that result in no matches
  3. Verify empty state message
- **Expected Result**: 
  - Empty state message is displayed
  - Message indicates no crematoriums match the filters
  - Message is user-friendly
- **Status**: pending
- **Notes**: -

---


