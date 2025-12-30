# Content (Recipe) Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Content (Recipe) Management
- **Path**: `/admin/content` or `/admin/recipes`
- **Total Cases**: 29

---

## TC-064: View Content (Recipe) Management page
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in
- **Test Steps**:
  1. Navigate to Content (Recipe) Management page
  2. Verify page loads successfully
- **Expected Result**: Content (Recipe) Management page displays with summary cards and recipe listing
- **Status**: pending
- **Notes**: Verify page structure and summary cards

---

## TC-065: Verify Summary Cards - Full count
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. View Summary Cards section
  2. Verify Full count is displayed
- **Expected Result**: Full count displays correctly and updates in real time
- **Status**: pending
- **Notes**: Verify count matches total number of recipes

---

## TC-066: Verify Summary Cards - Active count
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. View Summary Cards section
  2. Verify Active count is displayed
- **Expected Result**: Active count displays correctly and updates in real time
- **Status**: pending
- **Notes**: Verify count matches number of active recipes

---

## TC-067: Verify Summary Cards - Hidden count
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. View Summary Cards section
  2. Verify Hidden count is displayed
- **Expected Result**: Hidden count displays correctly and updates in real time
- **Status**: pending
- **Notes**: Verify count matches number of hidden recipes

---

## TC-068: Search Recipe by Title - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one recipe exists
- **Test Steps**:
  1. Enter recipe title in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching recipes by title
- **Status**: pending
- **Notes**: Verify search is case-insensitive or case-sensitive as per implementation

---

## TC-069: Search Recipe by Title - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Enter non-existent recipe title in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-070: Search Recipe by Author - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one recipe exists
- **Test Steps**:
  1. Enter author name in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching recipes by author
- **Status**: pending
- **Notes**: Verify search matches partial or full author name

---

## TC-071: Search Recipe by Author - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Enter non-existent author name in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-072: Search Recipe by Content - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one recipe exists
- **Test Steps**:
  1. Enter content keyword in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching recipes by content
- **Status**: pending
- **Notes**: Verify search matches content keywords

---

## TC-073: Search Recipe by Content - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Enter non-existent content keyword in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-074: Filter Recipes by Category - All
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Select "All" category filter
- **Expected Result**: Table displays all recipes regardless of category
- **Status**: pending
- **Notes**: Verify filter works correctly

---

## TC-075: Filter Recipes by Category - Recipe
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one Recipe category recipe exists
- **Test Steps**:
  1. Select "Recipe" category filter
- **Expected Result**: Table displays only recipes with Recipe category
- **Status**: pending
- **Notes**: Verify only Recipe category recipes are shown

---

## TC-076: Filter Recipes by Category - Reviews
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one Reviews category recipe exists
- **Test Steps**:
  1. Select "Reviews" category filter
- **Expected Result**: Table displays only recipes with Reviews category
- **Status**: pending
- **Notes**: Verify only Reviews category recipes are shown

---

## TC-077: Filter Recipes by Category - Daily
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one Daily category recipe exists
- **Test Steps**:
  1. Select "Daily" category filter
- **Expected Result**: Table displays only recipes with Daily category
- **Status**: pending
- **Notes**: Verify only Daily category recipes are shown

---

## TC-078: Filter Recipes by Type - Latest
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Select "Latest" type filter
- **Expected Result**: Table displays recipes sorted by latest (newest first)
- **Status**: pending
- **Notes**: Verify recipes are sorted by date (newest first)

---

## TC-079: Filter Recipes by Type - View Count
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Select "View Count" type filter
- **Expected Result**: Table displays recipes sorted by view count (highest first)
- **Status**: pending
- **Notes**: Verify recipes are sorted by view count (descending)

---

## TC-080: Filter Recipes by Type - By Title
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Select "By Title" type filter
- **Expected Result**: Table displays recipes sorted alphabetically by title
- **Status**: pending
- **Notes**: Verify recipes are sorted alphabetically by title

---

## TC-081: Reset Search and Filters
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; search and filters are applied
- **Test Steps**:
  1. Apply search term and select filters
  2. Click Reset button
- **Expected Result**: All search and filters are cleared; table displays all recipes
- **Status**: pending
- **Notes**: Verify Reset clears all search and filters correctly

---

## TC-082: Filter Recipes by Tab - All
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Click "All" tab
- **Expected Result**: Table displays all recipes regardless of status
- **Status**: pending
- **Notes**: Verify tab filters data correctly

---

## TC-083: Filter Recipes by Tab - Active
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one active recipe exists
- **Test Steps**:
  1. Click "Active" tab
- **Expected Result**: Table displays only active recipes; Active count updates
- **Status**: pending
- **Notes**: Verify tab filters data correctly and counts update

---

## TC-084: Filter Recipes by Tab - Hidden
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one hidden recipe exists
- **Test Steps**:
  1. Click "Hidden" tab
- **Expected Result**: Table displays only hidden recipes; Hidden count updates
- **Status**: pending
- **Notes**: Verify tab filters data correctly and counts update

---

## TC-085: Verify Recipe Listing table columns
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. View Recipe Listing table
  2. Verify all columns are displayed
- **Expected Result**: Table displays columns: Thumbnail, title, author, category, date, views, status, action (Active, Inactive, Edit, Delete)
- **Status**: pending
- **Notes**: Verify column headers match PRD specification

---

## TC-086: Hide Recipe - Toggle visibility
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one active recipe exists
- **Test Steps**:
  1. Click "Inactive" or "Hide" action button for an active recipe
- **Expected Result**: Recipe status changes to Hidden; Hidden count increases; Active count decreases; status updates correctly
- **Status**: pending
- **Notes**: Verify toggle visibility updates status and counts correctly

---

## TC-087: Unhide Recipe - Toggle visibility
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one hidden recipe exists
- **Test Steps**:
  1. Click "Active" or "Unhide" action button for a hidden recipe
- **Expected Result**: Recipe status changes to Active; Active count increases; Hidden count decreases; status updates correctly
- **Status**: pending
- **Notes**: Verify toggle visibility updates status and counts correctly

---

## TC-088: Edit Recipe - Open correct recipe data
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one recipe exists
- **Test Steps**:
  1. Click Edit action button for a recipe
- **Expected Result**: Edit page/form opens; displays correct recipe data
- **Status**: pending
- **Notes**: Verify Edit opens correct recipe data

---

## TC-089: Delete Recipe - Confirmation dialog
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open; at least one recipe exists
- **Test Steps**:
  1. Click Delete action button for a recipe
- **Expected Result**: Confirmation dialog opens; displays confirmation message with options (Yes/Cancel)
- **Status**: pending
- **Notes**: Verify Delete shows confirmation dialog

---

## TC-090: Delete Recipe - Confirm deletion
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Delete confirmation dialog open
- **Test Steps**:
  1. Click "Yes" in confirmation dialog
- **Expected Result**: Recipe is removed from list; counts update correctly (Full count decreases)
- **Status**: pending
- **Notes**: Verify Delete removes recipe correctly and counts update

---

## TC-091: Delete Recipe - Cancel deletion
- **Priority**: P2
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Delete confirmation dialog open
- **Test Steps**:
  1. Click "Cancel" in confirmation dialog
- **Expected Result**: Confirmation dialog closes; recipe remains in list; no changes made
- **Status**: pending
- **Notes**: Verify Cancel keeps recipe visible in list

---

## TC-092: Search and Filter combination
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Content (Recipe) Management page open
- **Test Steps**:
  1. Select filter: "Recipe" category
  2. Select filter: "Latest" type
  3. Select tab: "Active"
  4. Enter search term: "recipe title"
  5. Verify results
- **Expected Result**: Table displays only Active, Recipe category, Latest sorted recipes matching search term; search and filter work together
- **Status**: pending
- **Notes**: Verify search, filters, and tabs can be used simultaneously

---

