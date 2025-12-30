# Liflow Admin - Product Requirements Document (PRD)

## Overview
- **Project Description**: Liflow Admin Management System
- **Target Audience**: Admin users managing administrators, members, products, content, coupons, and orders
- **Core Value**: Comprehensive admin dashboard for managing all aspects of the Liflow e-commerce platform

---

## Page Structure

### 1. Administrator Account Management
- **Path**: `/admin/administrators` or `/admin/accounts`
- **Purpose**: Manage administrator accounts with permissions and status control
- **Description**: Administrator account listing, creation, editing, and permission management

#### Key Features:

**1.1 Administrator Account Listing**
- Open Permission List page → view all Administrators with pagination
- **Table Columns**: No., Name, Email, Registration Date, Status, Action (permission settings, change status)
- **Searching**: By Name, Email. If not found then should see "Not found" message
- **Filter**: ALL, Active, InActive
- Click a permission settings button → open permission settings
- Click on change status to change from Active → Inactive or Inactive → Active

**1.2 Create Administrator Account**
- Create administrator account form fields: Name, Email, Role, Cancel, Save
- **Validation**:
  - Email: Required, must be valid email format, must be unique (no duplicate emails)
  - Name: Required
  - Role: Required
- Error messages display appropriate meaning when validation fails
- **Required fields**: Skip validation if field has no information (empty/null)
- Submitting the form applies changes and updates the list
- **Success Notification**: Toast message may be displayed when create/edit/delete (optional)

**1.3 Edit Administrator Account**
- Edit: Name, Role, Cancel, Save
- **Validation**:
  - Name: Required
  - Role: Required
- Error messages display appropriate meaning when validation fails
- **Required fields**: Skip validation if field has no information (empty/null)
- Submitting the form applies changes and updates the list
- **Success Notification**: Toast message may be displayed when create/edit/delete (optional)

---

### 2. Member Management
- **Path**: `/admin/members` or `/admin/member-list`
- **Purpose**: Manage customer members, membership levels, points, and purchase history
- **Description**: Member listing, editing, and management with membership level and point system

#### Key Features:

**2.1 Member Listing**
- Open Member List page → view all members with pagination
- **Table Columns**: No., Membership Number, ID, Name, Email, Phone, Membership Level, Point, Date of join, Number of purchase, Amount, Status, Action (Edit)
- **Sorting**: By Status (ALL, Normal, Stop) and Membership Level (Silver, Gold, VIP)
- **Searching**: By Name, ID, Email, Phone. If not found then should see "Not found" message
- Click Edit → view individual member details and order history

**2.2 Edit Member**
- Edit member fields: Membership Number, ID, Name, Email, Phone, Membership Level, membership status, Point Management, Purchase History (Number of Order and Amount)
- **Editable Items**: Level, Status, Point
- **Validation**:
  - Email: Must be valid email format (if edited), must be unique if changed (no duplicate emails)
  - Phone: Numbers only, must be unique if changed (no duplicate phone numbers)
  - Point: Must be valid number (numbers only)
- Error messages display appropriate meaning when validation fails
- **Required fields**: Skip validation if field has no information (empty/null)
- Submitting the form applies changes and updates the list
- **Success Notification**: Toast message may be displayed when create/edit/delete (optional)

---

### 3. Product Management
- **Path**: `/admin/products` or `/admin/product-list`
- **Purpose**: Manage product listing, editing, and deletion
- **Description**: Product CRUD operations with filtering and search capabilities

#### Key Features:

**3.1 Product Listing**
- Open Product List page → view all products with pagination
- **Table Columns**: Image, Product Number, Category, Brand, Sale Price, Status, Special this week, Action (Edit/Delete)
- **Filtered by**: Status (Hiding, On sale, sold out) and Shipping Method (quick, standard)
- **Searching**: Product Name, Brand displays matching products. If not found then should see "Not found" message


---

### 5. Content (Recipe) Management
- **Path**: `/admin/content` or `/admin/recipes`
- **Purpose**: Manage recipe content including creation, editing, and visibility control
- **Description**: Recipe/Content management with categories, status control, and detailed content editing

#### Key Features:

**5.1 Summary Cards**
- Full / Active / Hidden counts display correctly and update in real time

**5.2 Search and Filter**
- **Search**: Search by title / author / content returns correct results. If not found then should see "Not found" message
- **Filter – Category**: All, Recipe, Reviews, Daily
- **Filter – Type (array)**: All, Latest, View Count, By Title
- **Reset**: Reset clears all search and filters

**5.3 Listing**
- **Tabs**: All / Active / Hidden tabs filter data correctly
- **Table Data**: Thumbnail, title, author, category, date, views, status, action (Active, Inactive, Edit, Delete)
- **Hide/Unhide Action**: Toggle visibility updates status and counts correctly
- **Edit Action**: Edit opens correct recipe data
- **Delete Action**: Delete shows confirmation and removes recipe correctly



---

### 6. Coupon Listing
- **Path**: `/admin/coupons` or `/admin/coupon-list`
- **Purpose**: Manage discount coupons with creation, editing, and activation control
- **Description**: Coupon management system with discount rules, validity periods, and issuance targets

#### Key Features:

**7.1 Coupon List – Data Display**
- **Name Discount**: VIP Member Exclusive 10% Discount
- **Discount Rate (badge)**: 10%
- **Active (badge)**
- **Auto Issue (badge)**
- **Code**: VIP10
- **Minimum Purchase Amount**: 50,000 KRW
- **Maximum Discount**: 10,000 KRW
- **Start Date**: 2025-10-01
- **End Date**: 2025-12-31
- **Issuance Target**: VIP, VVIP (Once per month)
- **Action**: Edit and Delete (icon)

**7.2 Delete Coupon Flow**
- **Delete Action**: Clicking "Delete" (single) opens a confirmation dialog
- **Confirmation Dialog**:
  - Dialog displays confirmation message
  - Options: "Yes" (confirm delete) and "Cancel" (cancel delete)
- **Delete Confirmation**:
  - Clicking "Yes" → Removes the selected coupon(s) from the list permanently
  - Clicking "Cancel" → Keeps the coupon(s) visible in the list, no changes made
- **Result**: After deletion, coupon list updates immediately
- **Success Notification**: Toast message may be displayed when delete (optional)

**7.3 Create/Edit Coupon Flow**
- **Form Fields**:
  - **Name Discount**: Required, valid text
  - **Discount Rate**: Required, valid number (numbers only)
  - **Active**: Toggle/checkbox to activate/deactivate coupon
  - **Code**: Required, unique coupon code
  - **Minimum Purchase Amount**: Required, valid number (numbers only)
  - **Maximum Discount**: Required, valid number (numbers only)
  - **Start Date**: Required, KR country format (YYYY-MM-DD or YYYY.MM.DD)
  - **End Date**: Required, KR country format (YYYY-MM-DD or YYYY.MM.DD)
  - **Issuance Target**: Required, selectable (e.g., VIP, VVIP, membership levels)
  - **Save Button**: Submit form
  - **Cancel Button**: Discard changes
- **Validation**:
  - All required fields must be filled
  - Coupon Code must be unique
  - Discount Rate must be valid number (numbers only)
  - Minimum Purchase Amount must be valid number (numbers only)
  - Maximum Discount must be valid number (numbers only)
  - Date Range: Start date must be ≤ End date
  - Date format: KR country format (YYYY-MM-DD or YYYY.MM.DD)
- Error messages display appropriate meaning when validation fails
- **Required fields**: Skip validation if field has no information (empty/null)
- **Form Behavior**:
  - Submitting the form applies the changes and updates the list and modal
  - Clicking "Cancel" discards the changes, no updates made
- **Result**: After save, coupon appears/updates in list immediately
- **Success Notification**: Toast message may be displayed when create/edit/delete (optional)

---

## Rules & Notes

### General Rules
- All forms should have validation before submission
- Delete actions should show confirmation dialogs
- Changes should be reflected immediately in listings after save
- Search and filter should work together
- Pagination should handle large datasets efficiently

### Validation Rules

**Email Validation**
- Email field must have valid email format validation
- Email for registration/creation must be unique (no duplicates)
- Error message should display appropriate meaning when validation fails

**Phone Number Validation**
- Phone field accepts numbers only
- Phone for registration/creation must be unique (no duplicates)
- Error message should display appropriate meaning when validation fails

**Number Field Validation**
- Number fields (price, quantity, point, discount value, etc.) accept numbers only
- Decimal numbers may be allowed for price fields
- Error message should display appropriate meaning when validation fails

**General Validation**
- Required fields must be filled before submission
- **Required fields**: Skip validation if field has no information (empty/null)
- Error messages should show correct meaning for each validation case
- Error messages should be clear and user-friendly

**Search Functionality**
- When search returns no results, display "Not found" message
- Message should be clear and user-friendly

### UI/UX
- **File Upload**: File upload functionality may be skipped if MCP (test automation) does not support
- Forms should have Cancel and Save buttons
- Confirmation dialogs should clearly state consequences
- **Success Notifications**: Toast messages may be displayed when create/edit/delete (optional, minor feature)

### Data Format Standards

**Date Format**
- Use KR country format: `YYYY-MM-DD` or `YYYY.MM.DD`
- Examples: `2025-12-22` or `2025.12.22`
- Date pickers should follow this format

**Currency Format**
- Use KR country format: `50,000 KRW` (with thousand separators)
- Examples: `10,000 KRW`, `1,000,000 KRW`
- Currency display should include thousand separators and KRW suffix

---

*This PRD will be updated as additional requirements are defined.*
