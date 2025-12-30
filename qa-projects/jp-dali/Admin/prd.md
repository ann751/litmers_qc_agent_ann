# jp-dali PRD

## Overview
- **Project Description**: JP Dali Admin Management System
- **Target Audience**: Admin users managing crematorium reservations, members, hosts, notices, and banners
- **Core Value**: Comprehensive admin dashboard for managing all aspects of the JP Dali platform

---

## Page Structure

### 1. User Management (회원 관리)
- **Path**: https://www.jpdali.com/admin/members/member-list
- **Purpose**: View and manage all registered users
- **Description**: User / Member Management - Admin can view, edit, and delete user accounts
- **Key Features**:
  1. **Member Table**
     - Open Member List page → see all users
     - Table columns displayed: No., Name, Phone Number, Email, Join Date, Action
     - Sort by Created Date: Oldest or Newest → list sorted correctly
     - Search by Name / Phone / Email → list filtered correctly
     - Select multiple users (checkbox) → users selected for batch deletion
  2. **Edit Member**
     - Click "Manage" → Edit Member Modal opened
     - Editable fields → Name
     - Submit changes → updates applied in list and modal
     - Cancel → no changes applied
  3. **Delete Member**
     - Click "Delete" (single or multi-select) → delete confirmation popup displayed
     - Confirmation message → "Deleted accounts cannot be recovered."
     - Confirm "Yes" → user removed from list permanently
     - Cancel → user remains visible

### 2. Host List (호스트 관리)
- **Path**: https://www.jpdali.com/admin/members/host-list
- **Purpose**: Display all hosts who have already passed the approval process
- **Description**: Approved Host Management - Manage hosts who are already approved and active
- **Key Features**:
  1. **Approved Host List**
     - Open Host List page → see all approved hosts
     - Table columns displayed: No., Company Name, Phone Number, Email, Representative Name, Join Date, Action: Edit
     - Sort by Created Date: Oldest or Newest
     - Search by Name / Phone / Email → list filtered correctly
  2. **View Host Detail**
     - Click "Edit" → Host Detail Modal opened
     - View host info → Company Name, Phone Number, Email, Company Address, Representative Name, Phone Number
     - Fields are able to editable
  3. **Host Deletion**
     - Click Delete (Multi selection) → confirmation popup displayed
     - Confirm "Yes" → Host record not visible (deleted)
     - Cancel → Host still visible

### 3. Host Approval Waiting (호스트 가입 승인)
- **Path**: https://www.jpdali.com/admin/members/host-approval
- **Purpose**: Approve or reject hosts who submitted a request to join
- **Description**: Host Sign-Up Approval - Review and approve/reject host registration requests
- **Key Features**:
  1. **Host Table**
     - Columns: No., Company Name, Phone Number, Email, Representative Name, Join Date, Action
     - Searchable/Sortable by Company Name, Email, Representative Name
  2. **Edit / Detail Button**
     - Opens modal showing full company info:
       - Company Name
       - Company Phone
       - Company Address
       - Representative Name
       - Representative Phone
       - Email
  3. **Approve / Reject**
     - Individually or via multi-select for batch approval
     - **Confirmation Popup**:
       - Message: "Approve this host account? The host will be able to use the service immediately after approval."
       - Requires admin confirmation before applying action
  4. **Delete**
     - Confirm "Yes" → item cannot be recovered
     - Confirm "No" → item remains displayed
  5. **After Approval**
     - Approved hosts automatically move to the Host List
  6. **Additional Notes**
     - Multi-select checkboxes supported for batch operations
     - All UI elements follow platform style

### 4. Crematorium Info (화장터 관리 - 승인)
- **Path**: https://www.jpdali.com/admin/crematoriums/approval
- **Purpose**: View and manage all crematoriums that have already been approved by the admin
- **Description**: Approved Crematorium Management - Manage crematoriums that are already approved and active
- **Key Features**:
  1. **Crematorium List**
     - Open Crematorium Management page → see all approved crematoriums in a paginated table
     - Table columns displayed: NO, Crematorium Name, Contact Number, Email, Representative Name, Registration Date, Action: Edit
     - Sort by Latest / Oldest registration → list sorted correctly
     - Search by Name / Contact / Email → list filtered correctly
  2. **View Crematorium Detail**
     - Click "View" → crematorium detail page opened
     - View company info → company information visible
     - View crematorium basic info → basic crematorium details visible
     - View furnace list → furnace information visible
     - View operating hours → operating hours visible
  3. **Edit Crematorium**
     - Click "Manage" → crematorium edit page opened
     - Edit company info → Save → changes reflected in detail and list
     - Edit crematorium basic info → Save → changes reflected in detail and list
     - Edit furnace list → Save → updated furnace list visible
     - Edit operating hours → Save → updated operating hours visible
     - Cancel Edit → no changes applied
  4. **Crematorium Deletion**
     - Click Delete (Multi selection) → confirmation popup displayed
     - Confirm "Yes" → Crematorium record not visible (deleted)
     - Cancel → Crematorium still visible

### 5. Pending Crematorium Registration Approval (화장터 관리 - 승인 대기)
- **Path**: https://www.jpdali.com/admin/crematoriums/waiting-approval
- **Purpose**: Approve crematoriums submitted by hosts after their account approval
- **Description**: Review and approve new crematorium registration requests from approved hosts
- **Flow**:
  1. After a host account is approved, they submit their crematorium via a 3-step registration form
  2. All submitted crematoriums appear in the Pending Registration List for admin review
- **Key Features**:
  1. **Pending Registration List**
     - Open Pending Registration page → see all submitted crematorium registrations
     - Table columns displayed: NO, Crematorium Name, Contact, Email, Representative Name, Registration Date, Action
     - Select multiple items (checkbox) → items selected for bulk action
  2. **View Crematorium Detail**
     - Click "Detail" → crematorium information modal opened
     - View company info → company details visible
     - View representative info → representative details visible
     - View crematorium info → crematorium data visible
     - View furnace options → furnace list visible
     - View operating hours → operating hours visible
  3. **Approve Registration**
     - Click "Approve" (single or bulk) → approval confirmation modal displayed
     - Confirm "Yes" → crematorium approved and appears in Approved Crematorium list
     - Cancel → no changes applied
  4. **Reject Registration**
     - Click "Reject" (single or bulk) → rejection confirmation modal displayed
     - Confirm "Yes" → registration rejected and does not appear in Approved Crematorium list
     - Cancel → no changes applied

### 6. Crematorium Info Update Approval (화장터 정보 수정 승인)
- **Path**: https://www.jpdali.com/admin/crematoriums/update-approval
- **Purpose**: Approve updates submitted by hosts for already registered crematoriums
- **Description**: Review and approve crematorium information updates from hosts
- **Flow**:
  1. Hosts edit crematorium info via Host App
  2. Changes are stored in Admin Pending Updates, not applied immediately
  3. Admin reviews and approves or rejects the updates
-   **Key Features**:
  1. **Pending Update List**
     - Open Pending Updates page → see all crematoriums with pending edits
     - Table columns displayed: No, Crematorium Name, Contact, Email, Representative Name, Last Updated, Action: Edit
     - **Filter**: Oldest or Newest
     - **Search**: Representative Name, Phone, Email
     - Select multiple items (checkbox) → items selected for bulk action
  2. **View Update Detail**
     - Click "Detail" → updated information view opened
     - View full crematorium information → all current data visible
     - Updated fields highlighted → changes clearly distinguishable
  3. **Approve Update**
     - Click "Approve" (single or bulk) → approval confirmation modal displayed
     - Confirm "Yes" → updates applied to crematorium info and visible in Crematorium Detail/List
     - Cancel → no changes applied
  4. **Reject Update**
     - Click "Reject" (single or bulk) → rejection confirmation modal displayed
     - Confirm "Yes" → updates discarded and original info remains unchanged
     - Cancel → no changes applied

### 7. Reservation Management (예약 관리)
- **Path**: https://www.jpdali.com/admin/bookings
- **Purpose**: Admin can view and manage all reservation records across crematoriums and users
- **Description**: Manage crematorium reservations - View, filter, and manage all reservation records
- **Key Features**:
  1. **Reservation List**
    - Displays all reservations in a paginated list
    - **Filter**:
      - Status: ALL, Completed / In Use / Canceled
      - Date: Recent 1 month / 3 months / 6 months / 1 year / Custom
    - **Search by**: Crematorium Name, Host Name, Reservation Name (global search across these fields)
    - Select multiple reservations (checkbox) → items selected for Cancel action
    - Click "선택 강제 취소" (Select Force Cancel) → confirmation popup displayed
  2. **Reservation Detail Modal**
    - Click "Manage" on a reservation → detail modal opened
    - **Reservation Information**:
      - Purchaser Name
      - Date & Time (Reservation Date & Time)
      - Crematorium Name
      - Furnace Type
    - **Deceased Information**:
      - Name
      - Resident ID
      - Gender
  3. **Cancel Reservation**
    - Click "Cancel" in Detail modal or click "선택 강제 취소" with multiple selections → confirmation popup displayed
    - Dialog title: "예약 강제 취소 확인" (Reservation Force Cancel Confirmation)
    - Message: "해당 예약을 강제 취소하시겠습니까?" (Do you want to force cancel this reservation?)
    - Warning: "취소된 예약은 복구할 수 없습니다." (Canceled reservations cannot be restored)
    - Buttons: "취소" (Cancel) / "강제 취소" (Force Cancel)
    - Confirm "강제 취소" → reservation status changed to Canceled and cannot be restored
    - Cancel → reservation remains unchanged
    - Canceled reservations remain visible in the list with status "취소"
  4. **Restrictions**
    - Should not Edit/Change with Cancel or Completed item
    - Canceled reservations cannot be restored

### 8. Notice Management (공지사항 관리)
- **Path**: https://www.jpdali.com/admin/announcements
- **Purpose**: View, create, edit, and delete notices in the service (web/app)
- **Description**: Manage site notices/announcements - Control notice display and content across the platform
- **Key Features**:
  1. **Notice List**
     - Paginated list with columns: No, Notice Title, Display Status (ON/OFF), Created Date, Action (Edit)
     - Search/filter by Title
     - Pagination controls when data exceeds one page
  2. **Actions & Results**
     - **Create**: Click "Create New Notice" → Save → see new notice in list
     - **Edit**: Click "Edit" → Save → see changes reflected in list and detail
     - **Cancel Edit**: Click Cancel → no changes applied
     - **Delete (Multi selection)**: Click Delete → confirmation modal:
       - Confirm "Delete" → notice not visible (deleted permanently)
       - Cancel → notice still visible
     - **Toggle Status**: ON/OFF → notice visibility updated immediately in service
  3. **Notice Creation / Edit Page**
     - **Form Fields**:
       - Notice Title: **Required**
       - Target: All, Host, User (dropdown/selector)
       - Fix to top: Toggle ON/OFF
       - Rich Text Content: **Required** (Rich Text Editor)
       - File Attachment: Optional (drag & drop, upload, paste)
     - **Buttons**: Cancel, Save
     - Save → changes applied immediately
  4. **Notice Deletion Confirmation**
     - Triggered by Delete or Multi selection Delete action
     - Modal shows warning: "Deleted notices cannot be restored" (irreversible deletion)
     - Buttons: Cancel / Delete
     - Confirm "Delete" → notice removed from list (deleted permanently)
     - Confirm "Cancel" → deletion cancelled, notice remains visible
  5. **Additional Notes**
     - Deleted notices cannot be restored
     - Multi selection delete supported via checkboxes
     - Rich text editor supports formatting options
     - File attachments support drag & drop, upload, and paste functionality

### 9. Banner Management (배너 관리)
- **Path**: https://www.jpdali.com/admin/banners
- **Purpose**: View, create, edit, and delete banners in the service (web/app)
- **Description**: Manage site banners - Control banner display across the platform
- **Key Features**:
  1. **Banner List**
     - Paginated list showing Banner Title, Display Status (ON/OFF), Created Date, Action (Edit)
     - Search/filter by Title
  2. **Create New Banner**
     - **Form Fields**:
       - Image: **Required**
       - Link (Landing Link)
     - Buttons: Save, Cancel
  3. **Edit Existing Banner**
     - **Form Fields**: Edit Image, Link
     - Buttons: Save, Cancel
  4. **Delete Selected Banners**
     - Banner Deletion Confirmation
     - Buttons: Cancel / Delete
     - Confirmation message: "해당 배너를 삭제하시겠습니까?" (Do you want to delete this banner?)
     - Warning: "삭제된 배너는 복구할 수 없습니다." (Deleted banners cannot be recovered)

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
  - Search by Crematorium Name, Host Name, Reservation Name (for reservation pages - global search across these fields)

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
- **Notice Management**: Notice Title (Required), Target (All, Host, User), Fix to top (Toggle ON/OFF), Rich Text Content (Required - Rich Text Editor), File Attachment (Optional - drag & drop, upload, paste)
- **Banner Management**: Image (Required), Link
- Text input (Name, Email, Phone Number, Title, etc.)
- Image upload
- URL input
- Date picker
- Status selector
- Target selector (전체, 유저, 호스트)
- Fix to top toggle/switch
- Rich text editor (Content field for Notice Management - supports formatting options)
- File attachment (Notice Management - supports drag & drop, upload, and paste functionality)
- Display Status toggle/switch (ON/OFF for Notice Management)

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
