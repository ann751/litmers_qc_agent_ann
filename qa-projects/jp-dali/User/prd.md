# JP Dali User Site PRD

## Overview
- **Project Description**: JP Dali User Site - Customer-facing platform for crematorium reservations
- **Target Audience**: End users (customers) who need to book crematorium services
- **Core Value**: Easy-to-use platform for browsing crematoriums, selecting services, and making reservations

---

## Page Structure

### 1. Login Page
- **Path**: `/login` or `/auth/login`
- **Description**: User authentication page
- **Key Features**:
  - Login with invalid credential validation
  - Login with valid credential
  - Form validation and error handling

---

### 2. Home Page
- **Path**: `/` or `/home`
- **Description**: Main landing page displaying crematorium regions and locations

#### Main Actions
- **Display three major regions**: 
  - Bắc (북부) - Northern region
  - Trung (중부) - Central region
  - Nam (남부) - Southern region
- **City/Province Selection**: 
  - Under each region, show a list of cities/provinces with circular image icons
  - When a user taps a city icon → navigate to the crematorium list page filtered by that location
- **AD Banner Carousel**: 
  - Display at the bottom of the page
  - Clicking the banner opens the registered external link (new tab or internal link)
- **Empty State**: 
  - If a region has no registered crematoriums, show an empty-state message

#### Rules & Notes
- Regions are fixed: Bắc, Trung, Nam
- City icons are clickable and filter crematoriums by location
- Banner carousel supports both external and internal links

---

### 3. Menu with Login
- **Path**: Available when user is logged in
- **Description**: Navigation menu for authenticated users
- **Key Features**:
  - Bookmark
  - My Profile
  - Notification

---

### 4. Menu with No Login
- **Path**: Available when user is not logged in
- **Description**: Navigation menu for non-authenticated users
- **Key Features**:
  - Login option

---

### 5. Notification Page
- **Path**: `/notifications`
- **Description**: User notification center
- **Key Features**:
  - Display list of notifications
  - Click on item → navigate to detail page

---

### 6. Crematorium List Page
- **Path**: `/crematoriums` or `/crematoriums?region={region}&city={city}`
- **Description**: Display list of crematoriums with filtering and sorting options

#### Main Actions
- **Filtering Options** (at top of page):
  - Crematorium Type (hình thức)
  - Ownership Type (sự sở hữu)
- **Sorting Options**:
  - 최신순 (Latest)
  - 찜 많은 순 (Most favorites)
  - 가격 낮은 순 / 가격 높은 순 (Price low to high / high to low) - optional
- **Navigation**: Clicking a crematorium card → navigate to Crematorium Detail Page

#### Data Display (Per Crematorium Card)
- Thumbnail Image
- Furnace Count (excluding backup/standby furnaces)
- Favorite (Wishlist) Button
- Crematorium Name
- Crematorium Address
- Crematorium Type Tags (Columbarium / Arboretum / Cemetery)
- Price Range: Lowest furnace price ~ Highest furnace price
  - Price data pulled from host-registered furnace list

#### Rules & Notes
- If no filter is selected, show all crematoriums in the chosen region
- Filter chips can be multi-select (both Type & Ownership)
- Price range is calculated dynamically based on available furnaces (ignoring inactive ones)
- The number of furnaces displayed excludes "backup" or "disabled" furnaces
- Favorite button requires login; non-logged-in users see a login prompt
- If no crematorium matches the selected filters, show an empty-state message
- Sorting options cover: 최신순, 찜 많은 순, 가격 낮은 순 / 가격 높은 순 (optional)

---

### 7. Crematorium Detail Page
- **Path**: `/crematoriums/{id}` or `/crematoriums/{id}/detail`
- **Description**: Detailed information page for a selected crematorium with reservation flow

#### Purpose
Provide users with detailed information about a selected crematorium, allow them to choose a furnace type, date, and time, and proceed with reservation.

#### Main Actions
- Display crematorium information including images, description, and tags
- User selects a furnace type from the available list
- User selects a date from the calendar field
- User selects start time and end time manually (both times can be selected independently)
- Selected information is displayed in the Reservation Summary panel
- Clicking Reserve navigates to the Deceased Information Input page

#### Data Display

**Crematorium Information**:
- Image carousel
- Name
- Address
- Description text
- Tags (Crematorium Type / Ownership Type)
- Price range (lowest ~ highest furnace price)
- Furnace count info (excluding backup furnaces)

**Furnace Type List**:
- Furnace name
- Furnace description (optional)
- Price
- Selection UI (radio or card highlight)

**Date Picker**:
- Calendar input (YYYY.MM.DD)
- Past dates disabled
- Fully booked / closed dates disabled

**Time Selection Grid**:
- Time slots shown based on host's operating hours
- Slots generated based on host-defined minimum reservation duration
  - e.g., 1-hour minimum → 10:00 → 11:00 → 12:00 (30-minute increments not allowed)
- User selects start time and end time manually (both times can be selected independently)
- If any time within the selected range is disabled → the entire slot is not selectable
- Time slots reflect existing reservations and blackout times

**Reservation Summary**:
- Selected date
- Selected time (start time – end time)
- Selected furnace type
- Total price

**Primary Action Button**:
- "예약하기 (Reserve)" - Navigates to Deceased Information Input page

#### Rules & Notes
- User must select both furnace type + valid time slot before the Reserve button becomes enabled
- **Minimum reservation duration: 1 hour** - User must select a time range of at least 1 hour (end time - start time >= 1 hour)
- Time slot availability is calculated per furnace type
- If multiple furnaces share the same time slot rules, apply individually based on the selected furnace
- If all inventory is unavailable for the selected date, show an empty-state message
- Tags such as 납골당, 수목원, 공동묘지 follow the crematorium data from Admin settings
- Reservation Summary updates in real-time as user selects furnace/date/time

---

### 8. Deceased Information Input Page (고인정보 입력)
- **Path**: `/reservations/deceased-info` or `/reservations/input`
- **Description**: Form to collect deceased person information required to complete the cremation reservation

#### Purpose
Collect deceased person information required to complete the cremation reservation. Allow users to quickly reuse recently entered data (within the last 2 weeks).

#### Main Actions
- User fills in deceased information using the input form
- User can click "고인 정보 불러오기" to view a list of recently used entries (within 2 weeks)
- User selects one record from the list → form fields auto-filled
- After completing all required fields, user taps "Complete" → moves to Reservation Complete page

#### Data Fields
- **Name** (required)
- **ID**: 2 inputs (front 6 digits / back 7 digits mask)
- **Gender** (Dropdown: 남 / 여)
- **Decease number** (optional or required based on business logic)
- **Upload death certificate image** (optional)
  - JPG/PNG
  - Max 10MB
- **Request** (textarea)
  - Optional
  - Max 500 characters

#### "고인 정보 불러오기" Behavior
- Click button → open modal showing list of deceased info used within the past 14 days
- Each list item is filled automatically
- Radio selection → bottom button "Confirm" button → fills the form

#### Rules & Notes
- Required fields must be validated before enabling "Complete" button
- Uploaded image saved in storage (e.g., Supabase / S3)
- Recently used deceased info stored per user account
- If no recent records exist, "No recent data" empty state 표시
- If user edits auto-filled data, it should simply overwrite the form (no restrictions)

---

### 9. Reservation Complete Page (예약 완료)
- **Path**: `/reservations/complete` or `/reservations/{id}/complete`
- **Description**: Confirmation page after successful reservation submission

#### Purpose
Confirm that the reservation has been successfully submitted and provide the user with a clear summary of the reservation details, including crematorium information and deceased information.

#### Main Actions
- Display a success message and icon indicating the reservation is complete
- Show crematorium reservation details (crematorium info, date/time, selected furnace, price)
- Show the deceased information entered by the user
- Provide a primary action button "예약 내역 바로 가기" linking to the Reservation History page

#### Data Display

**Success Message**:
- "예약이 성공적으로 완료되었습니다."
- "예약 내역에서 확인하실 수 있습니다."

**예약 화장터 정보 (Reservation Crematorium Info)**:
- Crematorium name
- Furnace type name
- Furnace option/type
- Date + day of week (e.g., 25.10.16 (T5))
- Time range (start ~ end)
- Reservation price (formatted)

**고인 정보 (Deceased Info)**:
- 성함 (Name)
- 성별 (Gender)
- 나이 (Age)
- (Optional) 사망 번호, 주민번호, 기타 필드

**Primary Button**:
- "예약 내역 바로 가기" → navigates to Reservation History Page

#### Rules & Notes
- This page is shown after successfully saving the reservation in the database
- If the user refreshes this page, the reservation remains saved and the same confirmation UI is shown
- Price formatting follows locale rules (e.g., 30,000 VND)
- Reservation number (if generated) may be displayed later as an optional field
- The success modal can be closed by clicking the X icon (optional behavior: redirect to Home)

---

### 10. My Page
- **Path**: `/my-page` or `/profile`
- **Description**: User profile and account management page
- **Key Features**:
  - Change Password

---

### 11. My Information Page
- **Path**: `/my-information` or `/profile/info`
- **Description**: User profile information and account actions

#### Purpose
Provide users with access to their personal profile, reservation history, customer support, and account actions such as logout and account deletion.

#### Main Actions
- Display the user's profile information (name, email, profile icon)
- Allow users to edit their profile via the Edit Profile button
  - Navigates to Profile Edit Page
- Access Reservation History
- Access Customer Support (TBD page/content)
- Log out from the account
- Delete account (TBD process flow)

#### Data Display
- User Name
- User Email
- Profile Avatar (initial-based or uploaded image)

#### Buttons
- Edit Profile
- Reservation History
- Customer Support
- Logout
- Delete Account

#### Rules & Notes
- "Edit Profile" opens the dedicated profile update page (name, email, etc.)
- "Reservation History" navigates to the full reservation list page
- "Customer Support" leads to FAQ / contact page (content TBD)
- "Logout" immediately clears user session and redirects to Login Page
- "Delete Account" requires confirmation modal (TBD based on policy)
- Elements only display after login; non-authenticated users cannot access this page

---

### 12. Reservation History Page
- **Path**: `/reservations` or `/reservations/history`
- **Description**: View and manage user's cremation reservations

#### Purpose
Allow users to view their past, upcoming, completed, and canceled cremation reservations. Users can filter by crematorium type, ownership, and date range, cancel eligible reservations, and navigate to reservation detail pages.

#### Main Actions
- **Tabs**: Users can switch between the following tabs:
  - All
  - Reserved
  - Completed
  - Canceled
- **Filtering Options**:
  - Crematorium Type
  - Ownership Type
  - Date Range (Last 1 Month / 3 Months / 6 Months / 1 Year)
- **Display**: List of reservation cards including key information
- **Navigation**: Clicking a reservation card navigates to the Reservation Detail Page
- **Cancellation**: If the reservation is eligible for cancellation, show a Cancel Reservation button
  - On click → show cancellation confirmation modal
  - On confirm → show cancellation success modal

#### Data Display (Per Reservation Card)

**Crematorium Information**:
- Thumbnail image
- Crematorium name
- Furnace name
- Crematorium type tags
- Ownership tags

**Deceased Information (Summary)**:
- Name
- Age
- Gender

**Reservation Date & Time**:
- Display format: {YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}
- Backend stored as: {YYYY.MM.DD HH:MM:SS}

**Reservation Amount**:
- Total price

**Reservation Status**:
- Reserved
- Completed
- Canceled

**Cancel Reservation Button**:
- Visible only when reservation is still active and cancelable
- Hidden or disabled for completed/canceled reservations

#### Cancellation Flow
1. User taps "Cancel Reservation" → Show confirmation modal
   - Message example: "Are you sure you want to cancel this reservation? After cancellation, rebooking at the same time slot may not be available."
2. User taps "Confirm" → Trigger API update to cancel the reservation → Update reservation status to "Canceled"
3. Show success modal
   - Message: "Your reservation has been successfully canceled."
   - Subtext: "You can check canceled reservations in the history list."

#### Rules & Notes
- Tabs filter data dynamically without page reload
- The date range filter uses reservation created date (created_at) as reference
- Crematorium Type and Ownership filters allow multi-select
- Cancellation is only allowed for reservations that are still active and have not passed their scheduled time
- After cancellation, the item automatically moves to the Canceled tab
- Clicking a reservation card always opens the Reservation Detail Page

---

## Core Features

### Feature 1: Region-Based Crematorium Browsing
- **Description**: Users can browse crematoriums by selecting regions (Bắc, Trung, Nam) and cities
- **User Flow**:
  1. User lands on Home page
  2. User sees three regions displayed
  3. User taps on a city icon under a region
  4. Navigate to Crematorium List Page filtered by that location
- **Input**: Region selection, city selection
- **Output**: Filtered crematorium list
- **Exception Handling**: Show empty state if no crematoriums in selected region/city

---

### Feature 2: Crematorium Filtering and Sorting
- **Description**: Users can filter crematoriums by type and ownership, and sort by various criteria
- **User Flow**:
  1. User is on Crematorium List Page
  2. User selects filter options (Type, Ownership) - multi-select allowed
  3. User selects sorting option (Latest, Most favorites, Price)
  4. List updates dynamically
- **Input**: Filter selections, sort option
- **Output**: Filtered and sorted crematorium list
- **Exception Handling**: Show empty state if no matches

---

### Feature 3: Crematorium Reservation Flow
- **Description**: Complete flow from viewing crematorium details to completing reservation
- **User Flow**:
  1. User views Crematorium Detail Page
  2. User selects furnace type
  3. User selects date from calendar
  4. User selects time slot
  5. Reservation Summary updates in real-time
  6. User clicks "예약하기" → Navigate to Deceased Information Input Page
  7. User fills in deceased information (or loads from recent entries)
  8. User clicks "Complete" → Navigate to Reservation Complete Page
  9. User sees confirmation and can navigate to Reservation History
- **Input**: Furnace selection, date, time, deceased information
- **Output**: Completed reservation
- **Exception Handling**: 
  - Disable Reserve button if required fields not selected
  - Show validation errors for required fields
  - Handle unavailable time slots

---

### Feature 4: Recent Deceased Information Reuse
- **Description**: Users can quickly reuse recently entered deceased information (within 2 weeks)
- **User Flow**:
  1. User is on Deceased Information Input Page
  2. User clicks "고인 정보 불러오기"
  3. Modal shows list of recent entries (last 14 days)
  4. User selects one entry
  5. Form fields auto-filled
  6. User can edit if needed
  7. User confirms
- **Input**: Selection from recent entries list
- **Output**: Auto-filled form
- **Exception Handling**: Show empty state if no recent records

---

### Feature 5: Reservation Management
- **Description**: Users can view, filter, and cancel their reservations
- **User Flow**:
  1. User navigates to Reservation History Page
  2. User switches between tabs (All, Reserved, Completed, Canceled)
  3. User applies filters (Type, Ownership, Date Range)
  4. User views reservation cards
  5. User clicks on card → View details
  6. User clicks "Cancel Reservation" (if eligible) → Confirmation modal → Success modal
- **Input**: Tab selection, filter selections, cancellation confirmation
- **Output**: Filtered reservation list, canceled reservation
- **Exception Handling**: 
  - Disable cancel for completed/canceled reservations
  - Show appropriate status indicators

---

## User Roles

### Regular User
- Browse crematoriums
- View crematorium details
- Make reservations
- Manage reservations (view, cancel)
- Manage profile
- View notifications
- Use bookmarks/favorites (requires login)

### Guest User (Not Logged In)
- Browse crematoriums
- View crematorium details
- Cannot make reservations (prompted to login)
- Cannot use favorites/bookmarks (prompted to login)
- Cannot access My Page features

---

## UI Components

### Common Components
- **Header/Navigation**: Menu with login/no-login states
- **Region Cards**: Display Bắc, Trung, Nam regions
- **City Icons**: Circular image icons for city selection
- **Crematorium Cards**: Display crematorium information with image, name, address, tags, price range
- **Filter Chips**: Multi-select filters for Type and Ownership
- **Sort Dropdown**: Sorting options (Latest, Most favorites, Price)
- **Date Picker**: Calendar component with disabled dates
- **Time Slot Grid**: Time selection grid based on operating hours
- **Reservation Summary Panel**: Real-time summary of selected options
- **Form Inputs**: Text inputs, dropdowns, textarea, file upload
- **Modal/Dialog**: Confirmation modals, information modals
- **Banner Carousel**: AD banner display at bottom of home page
- **Empty State**: Message when no data available
- **Tabs**: Tab navigation for filtering (All, Reserved, Completed, Canceled)

---

## Non-functional Requirements

### Responsive Design
- **Desktop**: 1920x1080 and above
- **Tablet**: 768x1024
- **Mobile**: 375x812

### Performance Requirements
- Page load time: < 3 seconds
- Image optimization: Lazy loading for crematorium images
- Filter/sort operations: < 1 second response time

### Security Requirements
- User authentication required for reservations
- Session management for logged-in users
- Secure file upload for death certificate images
- Input validation and sanitization

### Browser Support
- Chrome (latest)
- Safari (latest)
- Firefox (latest)
- Edge (latest)

---

## Data Flow

### Reservation Flow Summary
1. **Home** → Select Region/City → **Crematorium List**
2. **Crematorium List** → Select Crematorium → **Crematorium Detail**
3. **Crematorium Detail** → Select Furnace/Date/Time → Click Reserve → **Deceased Information Input**
4. **Deceased Information Input** → Fill Form → Click Complete → **Reservation Complete**
5. **Reservation Complete** → Click "예약 내역 바로 가기" → **Reservation History**

### Navigation Flow
- **Home** ↔ **Crematorium List** ↔ **Crematorium Detail**
- **My Page** → **My Information** → **Reservation History**
- **Notification** → **Detail Page** (context-dependent)
- **Menu** → Various pages based on login state

---

**Last Updated**: 2025-12-15  
**PRD Version**: 1.0  
**Source**: Google Sheets - User Sheet (gid=1068451305)
