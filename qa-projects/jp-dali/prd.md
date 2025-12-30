# jp-dali PRD

## Overview
- **Project Description**: JP Dali Admin Management System
- **Target Audience**: Admin users managing crematorium reservations, members, hosts, notices, and banners
- **Core Value**: Comprehensive admin dashboard for managing all aspects of the JP Dali platform

---

## Page Structure

### 1. User Management (회원 관리)
- **Path**: https://www.jpdali.com/admin/members/member-list
- **Description**: Manage user members (회원 목록)
- **Key Features**:
  1. Member List (User List)
     - Columns: No. / Name / Phone Number / Email / Join Date / Action
     - Sorting: Oldest, Newest
     - Search: Keyword search (name, phone, email)
     - Allow Multi-select to delete
  2. Edit Member
     - **Form Fields**: Name / Phone Number / Email
     - Editable fields: Name, Email
     - Submit → save changes
  3. Delete Member
     - Delete confirmation popup
     - Message: "Deleted accounts cannot be recovered."
     - Buttons: Cancel / Yes

### 2. Host Management (호스트 관리)
- **Path**: https://www.jpdali.com/admin/members/host-list (assumed)
- **Description**: Manage approved hosts
- **Key Features**:
  1. Approved Host List
     - Columns: No. / Company Name / Phone Number / Email / Representative Name / Join Date / Action
     - Sorting: Oldest, Newest
     - Search: Keyword search (name, phone, email)
     - Allow Multi-select to delete
  2. Edit Host
     - **Form Fields**: Company Name / Phone Number / Representative Name / Phone / Email
     - Editable fields: Name, Email
     - Submit → save changes
  3. Delete Host
     - Delete confirmation popup
     - Message: "Deleted accounts cannot be recovered."
     - Buttons: Cancel / Yes

### 3. Host Approval (호스트 가입 승인)
- **Path**: https://www.jpdali.com/admin/members/host-approval (assumed)
- **Description**: Approve or reject host registration requests
- **Key Features**:
  1. Host Approval List
     - Sorting: Oldest, Newest
     - Search: Keyword search (name, phone, email)
  2. Actions
     - Approve individually OR multi-select
     - Reject individually OR multi-select
     - Delete individually OR multi-select
  3. After Approval
     - Move to Host List automatically

### 4. Crematorium Management - Approval (화장터 관리 - 승인)
- **Path**: https://www.jpdali.com/admin/crematoriums/approval (assumed)
- **Description**: Manage approved crematoriums
- **Key Features**:
  1. Crematorium List
     - Sorting: Oldest, Newest
     - Search by: Reservation Name, Host Name, Crematorium Name
  2. Actions
     - View / Delete
     - Clicking "Manage" opens crematorium details page
  3. Crematorium Details Page
     - Edit company info
     - Edit crematorium basic info
     - Edit furnace list
     - Edit operating hours
  4. Delete
     - Individually OR multi-select

### 5. Crematorium Management - Waiting for Approval (화장터 관리 - 승인 대기)
- **Path**: https://www.jpdali.com/admin/crematoriums/waiting-approval (assumed)
- **Description**: Review and approve new crematorium registration requests
- **Key Features**:
  1. Waiting Approval List
     - Sorting: Oldest, Newest
     - Search by: Reservation Name, Host Name, Crematorium Name
  2. Actions
     - Approve
     - Reject
     - Delete individually OR multi-select

### 6. Crematorium Info Update Approval (화장터 정보 수정 승인)
- **Path**: https://www.jpdali.com/admin/crematoriums/update-approval (assumed)
- **Description**: Review and approve crematorium information updates
- **Key Features**:
  1. Update Approval List
     - Sorting: Oldest, Newest
     - Search by: Reservation Name, Host Name, Crematorium Name
  2. Actions
     - Approve
     - Reject
     - Delete individually OR multi-select
  3. Approval Flow
     - When approve: Host can see changes and auto move to Management page
     - When reject: Change status = Rejected

### 7. Reservation Management (예약 관리)
- **Path**: https://www.jpdali.com/admin/reservations (assumed)
- **Description**: Manage crematorium reservations
- **Key Features**:
  1. Reservation List
     - Search: By Reservation, Host Name, Crematorium Name
     - Status filter: All, Completed / In Use / Canceled
     - Date filter: Recent 1 month / 3 months / 6 months / 1 year / Custom
     - Multi selection to delete
  2. Reservation Details
     - Opens when clicking "Manage" on each reservation
     - **Form Fields**:
       - **Reservation information**:
         - Purchaser Name
         - Reservation Date & Time
         - Crematorium Name
         - Host of Reservation
       - **Deceased information**:
         - Name
         - Resident ID
         - Gender
  3. Admin Actions
     - Cancel Reservation
       - Opens confirmation popup
       - Once canceled, the reservation cannot be restored
     - Delete Reservation
       - Opens confirmation popup
       - Once deleted, the reservation cannot be restored
  4. Restrictions
     - Should not Edit/Change with Cancel or Completed item

### 8. Notice Management (공지사항 관리)
- **Path**: https://www.jpdali.com/admin/announcements
- **Description**: Manage site notices/announcements
- **Key Features**:
  1. Notice List
     - Search by Name
     - Click on "Fix to top": only show fix to top item
     - Delete: single or multi selection delete
  2. Create New Notice
     - **Form Fields**:
       - Title: **Required**
       - Target
       - Fix to top
       - Content: **Required**
       - Attachment: **Not Required**
     - Buttons: Save, Cancel
  3. Edit Existing Notice
     - **Form Fields**: Title, Target, Fix to top, Content
     - Buttons: Save, Cancel
  4. Delete Notice
     - Notice Deletion Confirmation
     - Buttons: Cancel / Delete
     - Once deleted, notices cannot be restored
  5. Note: Not single delete button (only batch delete available)

### 9. Banner Management (배너 관리)
- **Path**: https://www.jpdali.com/admin/banners (assumed)
- **Description**: Manage site banners
- **Key Features**:
  1. Banner List
  2. Create New Banner
     - **Form Fields**:
       - Image: **Required**
       - Link
     - Buttons: Save, Cancel
  3. Edit Existing Banner
     - **Form Fields**: Edit Image, Link
     - Buttons: Save, Cancel
  4. Delete Selected Banners
     - Banner Deletion Confirmation
     - Buttons: Cancel / Delete

### 10. Core Features (공통 기능)
- **Description**: Common features available across admin pages
- **Key Features**:
  1. Create (CUD)
     - Image upload
     - URL input
     - Save button
     - Cancel button
     - Should see item in listing after create
  2. Update (CUD)
     - Image upload/edit
     - URL input/edit
     - Save button
     - Cancel button
     - Should see changes on Detail page after save
  3. Delete (CUD)
     - Click on Delete button next to item
     - Showing confirmation before deleting
     - Buttons: Cancel, Yes
     - Should not see deleted item in Listing after confirm Yes on Delete confirmation

### 11. Search (검색)
- **Description**: Search functionality available on various pages
- **Key Features**:
  - Keyword search across multiple fields
  - Search by name, phone, email (where applicable)
  - Search by Reservation Name, Host Name, Crematorium Name (for crematorium pages)

### 12. Filter (필터)
- **Description**: Filter functionality for data lists
- **Key Features**:
  - Status filter (for reservations: All, Completed / In Use / Canceled)
  - Date filter (Recent 1 month / 3 months / 6 months / 1 year / Custom)

### 13. Translate Text (번역)
- **Description**: Text translation feature
- **Key Features**:
  - Translate text content

### 14. Menu (메뉴)
- **Description**: Navigation menu
- **Key Features**:
  - Menu navigation
  - Same Figma design


---

## UI Components

### Buttons
- Save button
- Cancel button
- Delete button
- Approve button
- Reject button
- Manage button
- View button
- Edit button
- Create/New button

### Form Fields
- **User Management**: Name / Phone Number / Email
- **Host Management**: Company Name / Phone Number / Representative Name / Phone / Email
- **Reservation Management**:
  - Reservation information: Purchaser Name, Reservation Date & Time, Crematorium Name, Host of Reservation
  - Deceased information: Name, Resident ID, Gender
- **Notice Management**: Title (Required), Content (Required), Attachment (Not Required), Target, Fix to top
- **Banner Management**: Image (Required), Link
- Text input (Name, Email, Phone Number, Title, etc.)
- Image upload
- URL input
- Date picker
- Status selector
- Target selector (전체, 유저, 호스트)
- Fix to top toggle/switch
- Rich text editor (Content field)
- File attachment

### Modal/Popup
- Delete confirmation popup
  - Message: "Deleted accounts cannot be recovered." / "Once deleted, cannot be restored."
  - Buttons: Cancel / Yes / Delete
- Edit modal/form
- Create modal/form
- Crematorium details page (modal or separate page)

### Tables/Lists
- Data tables with columns:
  - No. (번호)
  - Name (이름)
  - Phone Number (전화번호)
  - Email (이메일)
  - Join Date (가입일)
  - Company Name (회사명)
  - Representative Name (대표자명)
  - Action column
- Multi-select checkbox
- Pagination
- Sorting controls (Oldest, Newest)

---

## Non-functional Requirements

### Responsive
- Desktop: 1920px+
- Tablet: 768px - 1919px
- Mobile: 375px - 767px

### Performance
- List pages should load efficiently with pagination
- Search and filter should respond quickly
- Image uploads should have size limits

### Security
- Admin authentication required for all pages
- Delete actions require confirmation
- Cannot edit canceled or completed reservations

---

## User Roles

### Admin
- Full access to all management pages
- Can approve/reject hosts and crematoriums
- Can manage all reservations, notices, and banners
- Can delete users, hosts, and other entities

---

## Data Flow

### Host Approval Flow
1. Host submits registration → Waiting for Approval list
2. Admin reviews → Approve/Reject
3. If Approved → Automatically moved to Approved Host List

### Crematorium Approval Flow
1. Host submits crematorium → Waiting for Approval list
2. Admin reviews → Approve/Reject/Delete
3. If Approved → Moved to Approved Crematorium Management page

### Crematorium Update Flow
1. Host updates crematorium info → Update Approval list
2. Admin reviews → Approve/Reject
3. If Approved → Changes visible to Host, auto move to Management page
4. If Rejected → Status = Rejected

### Reservation Status Flow
- In Use → Completed (automatic or manual)
- Can be Canceled (with confirmation)
- Cannot edit Canceled or Completed reservations

---

## Notes
- All delete actions require confirmation
- Deleted items cannot be restored
- Multi-select delete available on most list pages
- Single delete button not available for Notice Management (only batch delete)
- Rich text editor used for Notice content field
