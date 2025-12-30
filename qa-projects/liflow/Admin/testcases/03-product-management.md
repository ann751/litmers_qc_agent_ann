# Product Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Product Management
- **Path**: `/admin/products` or `/admin/product-list`
- **Total Cases**: 15

---

## TC-049: View Product Listing page
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in
- **Test Steps**:
  1. Navigate to Product Management page
  2. Verify page loads successfully
- **Expected Result**: Product List page displays with all products; pagination visible if data exceeds page limit
- **Status**: pending
- **Notes**: Verify table structure and pagination controls

---

## TC-050: Verify Product Listing table columns
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Product Listing page open
- **Test Steps**:
  1. View Product Listing table
  2. Verify all columns are displayed
- **Expected Result**: Table displays columns: Image, Product Number, Category, Brand, Sale Price, Status, Special this week, Action (Edit/Delete)
- **Status**: pending
- **Notes**: Verify column headers match PRD specification

---

## TC-051: Search Product by Product Name - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open; at least one product exists
- **Test Steps**:
  1. Enter product name in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching products by product name
- **Status**: pending
- **Notes**: Verify search is case-insensitive or case-sensitive as per implementation

---

## TC-052: Search Product by Product Name - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open
- **Test Steps**:
  1. Enter non-existent product name in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-053: Search Product by Brand - Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open; at least one product exists
- **Test Steps**:
  1. Enter brand name in search field
  2. Click search or press Enter
- **Expected Result**: Table displays only matching products by brand
- **Status**: pending
- **Notes**: Verify search matches partial or full brand name

---

## TC-054: Search Product by Brand - Not Found
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open
- **Test Steps**:
  1. Enter non-existent brand name in search field
  2. Click search or press Enter
- **Expected Result**: "Not found" message displayed; table shows no results
- **Status**: pending
- **Notes**: Verify message is clear and user-friendly

---

## TC-055: Filter Products by Status - Hiding
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open; at least one hiding status product exists
- **Test Steps**:
  1. Select "Hiding" status filter
- **Expected Result**: Table displays only products with Hiding status
- **Status**: pending
- **Notes**: Verify only Hiding status products are shown

---

## TC-056: Filter Products by Status - On sale
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open; at least one on sale status product exists
- **Test Steps**:
  1. Select "On sale" status filter
- **Expected Result**: Table displays only products with On sale status
- **Status**: pending
- **Notes**: Verify only On sale status products are shown

---

## TC-057: Filter Products by Status - Sold out
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open; at least one sold out status product exists
- **Test Steps**:
  1. Select "Sold out" status filter
- **Expected Result**: Table displays only products with Sold out status
- **Status**: pending
- **Notes**: Verify only Sold out status products are shown

---

## TC-058: Filter Products by Shipping Method - Quick
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open; at least one quick shipping product exists
- **Test Steps**:
  1. Select "quick" shipping method filter
- **Expected Result**: Table displays only products with quick shipping method
- **Status**: pending
- **Notes**: Verify only quick shipping products are shown

---

## TC-059: Filter Products by Shipping Method - Standard
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open; at least one standard shipping product exists
- **Test Steps**:
  1. Select "standard" shipping method filter
- **Expected Result**: Table displays only products with standard shipping method
- **Status**: pending
- **Notes**: Verify only standard shipping products are shown

---

## TC-060: Open Edit Product page
- **Priority**: P0
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Product Listing page open; at least one product exists
- **Test Steps**:
  1. Click Edit button for a product
- **Expected Result**: Edit Product page opens; displays product details
- **Status**: pending
- **Notes**: Verify product information is displayed correctly

---

## TC-061: Delete Product - Confirmation dialog
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Product Listing page open; at least one product exists
- **Test Steps**:
  1. Click Delete button for a product
- **Expected Result**: Confirmation dialog opens; displays confirmation message with options (Yes/Cancel)
- **Status**: pending
- **Notes**: Verify delete action shows confirmation dialog as per PRD general rules

---

## TC-062: Pagination - Navigate to next page
- **Priority**: P2
- **Category**: CRUD
- **Preconditions**: Admin user logged in; Product Listing page open; more than one page of products exists
- **Test Steps**:
  1. Click next page button or page number
- **Expected Result**: Next page of products displayed; pagination controls update correctly
- **Status**: pending
- **Notes**: Verify pagination handles large datasets efficiently

---

## TC-063: Search and Filter combination
- **Priority**: P2
- **Category**: Form
- **Preconditions**: Admin user logged in; Product Listing page open
- **Test Steps**:
  1. Select filter: "On sale" status
  2. Select filter: "quick" shipping method
  3. Enter search term: "product name"
  4. Verify results
- **Expected Result**: Table displays only On sale status, quick shipping products matching search term; search and filter work together
- **Status**: pending
- **Notes**: Verify search and filter can be used simultaneously

---

