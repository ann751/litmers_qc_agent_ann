# JP Dali Host PRD

## Overview
- **Project Description**: JP Dali Host Management System
- **Target Audience**: Host users managing crematorium reservations and information
- **Core Value**: Comprehensive host dashboard for managing crematorium operations, viewing reservations, and updating crematorium information

---

## Page Structure

### 1. Login (로그인)
- **Path**: `https://www.jpdali.com/login?view=phone`
- **Purpose**: Host authentication and access to host dashboard
- **Description**: Login page for host users to access their dashboard
- **Key Features**:
  1. **Login Form**
     - Email input field
     - Password input field
     - Login button
     - Form validation
  2. **Authentication**
     - Successful login → redirect to Home page
     - Failed login → show error message
     - Session management

---

### 2. Home (홈)
- **Path**: `https://www.jpdali.com/host`
- **Purpose**: Display Today's Reservations and Upcoming Reservations for the host's crematorium
- **Description**: Main dashboard showing reservation overview
- **Key Features**:
  1. **Today's Reservations**
     - Section title: "Today"
     - Display reservations for today only
     - Each reservation card includes:
       - Deceased name (e.g., 홍길동 님)
       - Crematorium name
       - Furnace name + Furnace option
       - Reservation date & time
       - Deceased summary (name, age, gender)
       - Arrow icon → navigate to detail
     - If no reservations for today → Today section is hidden
  2. **Upcoming Reservations (This Week)**
     - Section title: "Upcoming Reservations"
     - Collapsible list (expand/collapse)
     - Same card layout as Today's Reservations
     - Sorted by date/time ascending
     - Loads only for the next 7 days
  3. **No Crematorium Registered (Empty State)**
     - Shown when:
       - Host account is approved
       - But no crematorium information has been registered
     - Displays:
       - Empty-state illustration
       - Message: "There are no reservations available to view yet."
       - Button: "Register My Crematorium"
       - Navigates to Crematorium Registration Page
  4. **Reservation Card Interaction**
     - Clicking a reservation card navigates to the Reservation Detail Page
     - Cards should be clickable across the entire card region
  5. **Rules & Notes**
     - Only display reservations associated with the host's registered crematorium(s)
     - If the host has multiple crematoriums (future scenario), list aggregated reservations
     - Time format follows: `{YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}`

---

### 3. Crematorium Registration - Step 1 (화장터 등록 - 1단계)
- **Path**: `https://www.jpdali.com/host/crematorium/register/step-1`
- **Purpose**: Basic crematorium info submission
- **Description**: First step of crematorium registration process
- **Key Features**:
  1. **Form Fields** (Basic Crematorium Information)
     - Crematorium name (화장터 이름)
     - Address (주소)
     - Description (설명)
     - Contact information
     - Other basic information fields
  2. **Navigation**
     - Next button → proceed to Step 2
     - Cancel button → return to Home
     - Form validation before proceeding

---

### 4. Crematorium Registration - Step 2 (화장터 등록 - 2단계)
- **Path**: `https://www.jpdali.com/host/crematorium/register/step-2`
- **Purpose**: Furnace management for crematorium
- **Description**: Second step to add and configure furnaces
- **Key Features**:
  1. **Furnace Management**
     - Add furnace
     - Furnace name input
     - Furnace option/type selection
     - Price setting
     - Remove furnace
  2. **Navigation**
     - Previous button → return to Step 1
     - Next button → proceed to Step 3
     - Cancel button → return to Home
  3. **Validation**
     - At least one furnace required
     - Furnace name required
     - Price validation

---

### 5. Crematorium Registration - Step 3 (화장터 등록 - 3단계)
- **Path**: `https://www.jpdali.com/host/crematorium/register/step-3`
- **Purpose**: Set crematorium operating schedule
- **Description**: Final step to configure operating hours
- **Key Features**:
  1. **Operating Schedule**
     - Set operating hours for each day of the week
     - Day toggle (enable/disable)
     - Start time and end time picker
     - Operating hours format: `HH:MM ~ HH:MM`
  2. **Navigation**
     - Previous button → return to Step 2
     - Submit button → complete registration
     - Cancel button → return to Home
  3. **Submission**
     - Submit → crematorium registration submitted for admin approval
     - Success message displayed
     - Redirect to Home or My Page
  4. **Validation**
     - At least one day must be enabled
     - Start time must be before end time

---

### 6. My Page (마이페이지)
- **Path**: `https://www.jpdali.com/host/my-page`
- **Purpose**: Provide hosts with quick access to their profile, crematorium information, company information, reservation lists, and account-related actions
- **Description**: Host Profile / Settings page
- **Key Features**:
  1. **My Reservation**
    - Display reservation list
    - If crematorium is not registered, show modal:
      - Message: "Please enter your crematorium information to use the service."
      - Buttons: Cancel / Confirm → Crematorium Registration Page
  2. **My Crematorium**
    - Display crematorium data
    - Host can change data
    - Changes visible after Admin approved
    - All crematorium-related updates must go through admin approval before becoming visible to users
  3. **My Company Information**
    - Host can change data
    - Changes visible immediately (no admin approval required)
    - Company information changes do not require admin approval
  4. **Profile Information**
    - Display host profile information including:
      - Name
      - Phone
      - Email
      - Change password option
    - Click on Edit Profile icon → navigates to Profile Edit Page
    - Host can change data and see the reflect
    - Profile avatar defaults to an initial if no image is uploaded
  5. **Log out**
    - Clears host session and redirects to login
  6. **Withdraw**
    - Account withdrawal functionality
    - Requires confirmation modal
- **Rules & Notes**:
  - Host cannot access reservation pages unless at least one crematorium is registered
  - All crematorium-related updates must go through admin approval before becoming visible to users
  - Company information changes do not require admin approval
  - UI should conditionally render buttons based on host status:
    - Not Registered → emphasize crematorium registration
    - Pending Approval → show disabled or limited access
    - Approved → full access
  - Profile avatar defaults to an initial if no image is uploaded

---

### 7. Reservation Status (예약 현황)
- **Path**: `https://www.jpdali.com/host/reservations`
- **Purpose**: Allow hosts to view all reservations related to their crematorium, categorized by reservation status
- **Description**: Host Reservation List Page
- **Key Features**:
  1. **Reservation List**
    - Display reservation records categorized by status:
      - All
      - Reserved
      - Completed
      - Canceled
    - Date range filter:
      - Last 1 Month
      - Last 3 Months
      - Last 6 Months
      - Last 1 Year
    - Filter by hình thức (Form/Type)
    - Filter by sự sở hữu (Ownership)
    - Sorting: Based on reservation date/time (descending)
  2. **Reservation Card Display** (Per Reservation Card)
    - **Crematorium Detail**
      - Status
      - Submitted Date (timestamp)
      - Thumbnail image
      - Crematorium name
      - Furnace type + Furnace option
      - Address
    - **Note**: In Detail Page, Furnace type/option (e.g., "Service 3") may be displayed above Crematorium name (e.g., "Crematorium Flower")
    - **User (Reserver) Information**
      - User name
      - User age + gender
      - User phone (reservation phone)
    - **Reservation Date & Time**
      - Format: `{YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}`
    - **Price**
      - Total price, formatted
    - **Deceased Information**
      - Name
      - Age + gender
      - CardID (Resident ID)
      - Số giấy chứng tử (Death certificate number)
      - Ghi chú (Notes)
  3. **Reservation Detail**
    - Tapping a reservation card navigates to the Reservation Detail Page
    - Reservation Detail Page provides full information
    - **Field Display Order in Detail Page**:
      1. Crematorium Detail (Status, Submitted Date, Thumbnail, etc.)
      2. Furnace type/option (e.g., "Service 3") - displayed above Crematorium name
      3. Crematorium name (e.g., "Crematorium Flower")
      4. User (Reserver) Information (Name, Age + gender, Phone)
      5. Reservation Date & Time
      6. Price
      7. **Deceased Information** (Name, Age + gender, CardID, Death certificate, Notes) - displayed **below** User (Reserver) Information
    - Host cannot modify reservation information
  4. **Rules & Notes**
    - Hosts cannot cancel reservations
    - Note displayed: "For cancellation requests, please contact the admin."
    - Sorting is based on reservation date/time (descending)
    - Date range filter applies to the reservation creation date (created_at)
    - Reservation data only includes crematoriums owned by the logged-in host
    - If no records exist for a given filter, show an empty-state message

---

## Core Features

### 1. Authentication
- **Description**: Host login and session management
- **User Flow**:
  1. Navigate to login page
  2. Enter email and password
  3. Click login button
  4. System validates credentials
  5. On success → redirect to Home page
  6. On failure → show error message
- **Input**: Email, Password
- **Output**: Session established, redirect to dashboard
- **Exception Handling**: Invalid credentials, network errors

### 2. Reservation Display
- **Description**: Display reservations for host's crematorium
- **User Flow**:
  1. Host logs in
  2. System checks if crematorium is registered
  3. If registered → show Today's and Upcoming Reservations
  4. If not registered → show empty state with registration button
- **Input**: Host account, crematorium registration status
- **Output**: Reservation list or empty state
- **Exception Handling**: No crematorium registered, no reservations available

### 3. Crematorium Registration (3-Step Process)
- **Description**: Multi-step crematorium registration process
- **User Flow**:
  1. Step 1: Enter basic crematorium information
  2. Step 2: Add and configure furnaces
  3. Step 3: Set operating schedule
  4. Submit for admin approval
  5. Status changes to "Pending Approval"
- **Input**: Crematorium details, furnaces, operating hours
- **Output**: Registration submitted, pending approval status
- **Exception Handling**: Form validation errors, incomplete steps

### 4. Crematorium Information Management
- **Description**: Edit crematorium information (requires admin approval)
- **User Flow**:
  1. Navigate to My Page → My Crematorium Information
  2. Edit crematorium details
  3. Submit changes
  4. Changes pending admin approval
  5. After approval → changes visible
- **Input**: Updated crematorium information
- **Output**: Changes submitted, pending approval
- **Exception Handling**: Validation errors, approval rejection

### 5. Company Information Management
- **Description**: Edit company information (immediate update, no approval required)
- **User Flow**:
  1. Navigate to My Page → My Company Information
  2. Edit company details
  3. Save changes
  4. Changes applied immediately
- **Input**: Updated company information
- **Output**: Changes saved immediately
- **Exception Handling**: Validation errors

### 6. Reservation List View
- **Description**: View all reservations with filtering and status categorization
- **User Flow**:
  1. Navigate to Reservation Status page
  2. Select status filter (All, Reserved, Completed, Canceled)
  3. Select date range filter
  4. View filtered reservation list
  5. Click reservation card → view detail
- **Input**: Status filter, date range filter
- **Output**: Filtered reservation list
- **Exception Handling**: No reservations found, filter errors

---

## User Roles

### Host
- **Permissions**:
  - View reservations for their crematorium(s)
  - Register crematorium (3-step process)
  - Edit crematorium information (requires admin approval)
  - Edit company information (immediate update)
  - View reservation details
  - Cannot cancel reservations (must contact admin)
- **Restrictions**:
  - Cannot access reservation pages unless crematorium is registered
  - Crematorium changes require admin approval
  - Cannot delete account (TBD)

---

## UI Components

### Buttons
- Login button
- Register My Crematorium button
- Next / Previous buttons (registration steps)
- Submit button
- Cancel button
- Edit Profile button
- Logout button
- Delete Account button (TBD)

### Form Fields
- **Login Form**: Email, Password
- **Crematorium Registration Step 1**:
  - Crematorium name
  - Address
  - Description
  - Contact information
- **Crematorium Registration Step 2**:
  - Furnace name
  - Furnace option/type
  - Price
- **Crematorium Registration Step 3**:
  - Day toggle (enable/disable)
  - Start time picker
  - End time picker
- **Profile Edit**: Name, Email, Avatar (optional)
- **Company Information**: Company Name, Phone, Address, Representative Name, etc.

### Reservation Cards
- Deceased name
- Crematorium name
- Furnace information
- Reservation date & time
- Deceased summary
- User information
- Reservation amount
- Status timestamp
- Arrow icon (navigate to detail)

### Modals/Popups
- Empty state modal (no crematorium registered)
- Registration confirmation modal
- Profile edit modal
- Company information edit modal
- Crematorium information edit modal
- Delete account confirmation modal (TBD)

### Filters
- Status filter: All, Reserved, Completed, Canceled
- Date range filter: Last 1 Month / 3 Months / 6 Months / 1 Year

### Lists/Sections
- Today's Reservations section
- Upcoming Reservations section (collapsible)
- Reservation list (filtered by status and date)

---

## Data Flow

### Host Registration Flow
1. Host submits registration → Admin reviews
2. Admin approves → Host account activated
3. Host can login and access dashboard

### Crematorium Registration Flow
1. Host completes 3-step registration → Submitted for approval
2. Admin reviews → Approve/Reject
3. If Approved → Crematorium visible, reservations can be made
4. If Rejected → Host can resubmit

### Crematorium Update Flow
1. Host edits crematorium information → Changes submitted
2. Admin reviews → Approve/Reject
3. If Approved → Changes visible to users
4. If Rejected → Original information remains

### Reservation Flow
1. User makes reservation → Reservation appears in Host dashboard
2. Host views reservation → Can see details but cannot cancel
3. Reservation status changes: Reserved → In Use → Completed
4. Host can view completed and canceled reservations

---

## Non-functional Requirements

### Responsive
- **Mobile**: Primary platform (375px - 767px)
- **Tablet**: Supported (768px - 1023px)
- **Desktop**: Supported (1024px+)

### Performance
- Reservation list should load efficiently
- Filter and search should respond quickly
- Image uploads should have size limits

### Security
- Host authentication required for all pages
- Session management
- Cannot access reservations without registered crematorium
- Cannot cancel reservations (admin only)

---

## State Management

### Host Status States
- **Not Registered**: No crematorium registered yet
- **Pending Approval**: Crematorium registration submitted, waiting for admin approval
- **Approved**: Crematorium approved, full access

### Reservation Status States
- **Reserved**: Reservation confirmed
- **In Use**: Reservation currently active
- **Completed**: Reservation completed
- **Canceled**: Reservation canceled (by admin)

---

## Notes

- All crematorium-related changes require admin approval
- Company information changes are immediate (no approval)
- Hosts cannot cancel reservations (must contact admin)
- Empty state shown when no crematorium registered
- Reservation cards are clickable across entire card region
- Time format: `{YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}`
- Date range filter applies to reservation creation date
- Profile avatar defaults to initial if no image uploaded

---

**Source**: Google Sheets - Host Sheet  
**Last Updated**: 2025-12-19

