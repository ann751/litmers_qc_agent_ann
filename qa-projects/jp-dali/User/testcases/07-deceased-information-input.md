# Deceased Information Input Page Module Test Cases

## Module: Deceased Information Input Page (고인정보 입력)

---

## TC-086: Display deceased information input form
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User navigates from Crematorium Detail page after selecting furnace/date/time
- **Test Steps**:
  1. Navigate to `/reservations/deceased-info` or `/reservations/input`
  2. Verify form is displayed with all required fields
- **Expected Result**: 
  - Form is displayed with all fields:
    - Name (required)
    - ID (2 inputs: front 6 digits / back 7 digits mask)
    - Gender (Dropdown: 남 / 여)
    - Decease number (optional or required)
    - Upload death certificate image (optional)
    - Request (textarea, optional, max 500 characters)
- **Status**: pending
- **Notes**: -

---

## TC-087: Name field is required
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Leave Name field empty
  3. Fill other required fields
  4. Try to submit form
  5. Verify validation
- **Expected Result**: 
  - Validation error is displayed for empty Name field
  - "Complete" button is disabled or error shown
  - Form cannot be submitted without name
- **Status**: pending
- **Notes**: -

---

## TC-088: ID field - front 6 digits input
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Enter text in ID front 6 digits field
  3. Verify input mask/format
  4. Try to enter more than 6 digits
- **Expected Result**: 
  - Field accepts only 6 digits
  - Input mask is applied
  - More than 6 digits cannot be entered
- **Status**: pending
- **Notes**: -

---

## TC-089: ID field - back 7 digits input
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Enter text in ID back 7 digits field
  3. Verify input mask/format
  4. Try to enter more than 7 digits
- **Expected Result**: 
  - Field accepts only 7 digits
  - Input mask is applied
  - More than 7 digits cannot be entered
- **Status**: pending
- **Notes**: -

---

## TC-090: Gender dropdown selection
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Click on Gender dropdown
  3. Verify options: 남 / 여
  4. Select an option
- **Expected Result**: 
  - Dropdown opens showing options: 남 / 여
  - Selected option is displayed
  - Selection is maintained
- **Status**: pending
- **Notes**: -

---

## TC-091: Decease number field (optional or required)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Verify Decease number field exists
  3. Check if field is required or optional based on business logic
  4. Enter value or leave empty
- **Expected Result**: 
  - Field is displayed
  - Field behavior matches business logic (required or optional)
  - If optional, form can be submitted without it
- **Status**: pending
- **Notes**: Depends on business logic

---

## TC-092: Upload death certificate image - JPG format
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Click on file upload button
  3. Select a JPG image file
  4. Verify file is uploaded
- **Expected Result**: 
  - JPG file is accepted
  - File is uploaded successfully
  - File name or preview is displayed
- **Status**: pending
- **Notes**: -

---

## TC-093: Upload death certificate image - PNG format
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Click on file upload button
  3. Select a PNG image file
  4. Verify file is uploaded
- **Expected Result**: 
  - PNG file is accepted
  - File is uploaded successfully
  - File name or preview is displayed
- **Status**: pending
- **Notes**: -

---

## TC-094: Upload death certificate image - file size limit (max 10MB)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Try to upload file larger than 10MB
  3. Verify error message
- **Expected Result**: 
  - File larger than 10MB is rejected
  - Error message indicates file size limit (max 10MB)
  - File is not uploaded
- **Status**: pending
- **Notes**: -

---

## TC-095: Upload death certificate image - invalid file type
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Try to upload non-image file (e.g., PDF, DOC)
  3. Verify error message
- **Expected Result**: 
  - Invalid file type is rejected
  - Error message indicates only JPG/PNG allowed
  - File is not uploaded
- **Status**: pending
- **Notes**: -

---

## TC-096: Request textarea - max 500 characters
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Enter text in Request textarea
  3. Try to enter more than 500 characters
  4. Verify character limit
- **Expected Result**: 
  - Textarea accepts up to 500 characters
  - Character counter shows remaining characters (if implemented)
  - More than 500 characters cannot be entered
- **Status**: pending
- **Notes**: -

---

## TC-097: Request textarea is optional
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Fill all required fields
  3. Leave Request textarea empty
  4. Submit form
- **Expected Result**: 
  - Form can be submitted without Request field
  - No validation error for empty Request field
  - Form submission succeeds
- **Status**: pending
- **Notes**: -

---

## TC-098: Click "고인 정보 불러오기" button opens modal
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Deceased Information Input page
  - User is logged in
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Click "고인 정보 불러오기" button
  3. Verify modal opens
- **Expected Result**: 
  - Modal opens displaying list of recently used entries
  - Modal is properly formatted
  - Modal can be closed
- **Status**: pending
- **Notes**: -

---

## TC-099: "고인 정보 불러오기" modal shows recent entries (last 14 days)
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Deceased Information Input page
  - User has used deceased information within last 14 days
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Click "고인 정보 불러오기" button
  3. Verify modal shows entries from last 14 days
  4. Verify entries older than 14 days are not shown
- **Expected Result**: 
  - Modal displays only entries from last 14 days
  - Entries are properly formatted
  - Older entries are excluded
- **Status**: pending
- **Notes**: -

---

## TC-100: "고인 정보 불러오기" modal empty state
- **Priority**: P1
- **Category**: UI/UX
- **Preconditions**: 
  - User is on Deceased Information Input page
  - User has no recent entries (within 14 days)
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Click "고인 정보 불러오기" button
  3. Verify empty state message
- **Expected Result**: 
  - Empty state message is displayed: "No recent data"
  - Message is clear and user-friendly
  - Modal can be closed
- **Status**: pending
- **Notes**: -

---

## TC-101: Select entry from "고인 정보 불러오기" modal
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
  - User has recent entries
  - Modal is open
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Click "고인 정보 불러오기" button
  3. Select an entry from the list (radio selection)
  4. Click "Confirm" button
  5. Verify form fields are auto-filled
- **Expected Result**: 
  - Entry is selected (radio button checked)
  - "Confirm" button is available
  - Form fields are auto-filled with selected entry data
  - Modal closes after confirmation
- **Status**: pending
- **Notes**: -

---

## TC-102: Edit auto-filled data from "고인 정보 불러오기"
- **Priority**: P1
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
  - User has loaded data from "고인 정보 불러오기"
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Load data from "고인 정보 불러오기"
  3. Edit any auto-filled field
  4. Verify edits are saved
- **Expected Result**: 
  - Auto-filled data can be edited
  - Edits overwrite auto-filled values
  - No restrictions on editing
  - Form accepts edited values
- **Status**: pending
- **Notes**: -

---

## TC-103: Required fields validation before enabling Complete button
- **Priority**: P0
- **Category**: Form
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Verify "Complete" button is disabled initially
  3. Fill required fields one by one
  4. Verify button enables only when all required fields are filled
- **Expected Result**: 
  - "Complete" button is disabled until all required fields are filled
  - Button enables when all required fields are valid
  - Validation occurs in real-time or on blur
- **Status**: pending
- **Notes**: -

---

## TC-104: Click Complete button navigates to Reservation Complete page
- **Priority**: P0
- **Category**: Navigation
- **Preconditions**: 
  - User is on Deceased Information Input page
  - All required fields are filled
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Fill all required fields
  3. Fill optional fields (if desired)
  4. Click "Complete" button
  5. Verify navigation
- **Expected Result**: 
  - User is navigated to Reservation Complete page
  - Form data is saved
  - Reservation is created
  - Navigation is smooth
- **Status**: pending
- **Notes**: Expected path: `/reservations/complete` or `/reservations/{id}/complete`

---

## TC-105: Uploaded image saved to storage
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is on Deceased Information Input page
- **Test Steps**:
  1. Navigate to Deceased Information Input page
  2. Upload death certificate image
  3. Submit form
  4. Verify image is saved
- **Expected Result**: 
  - Image is uploaded to storage (Supabase / S3)
  - Image URL/reference is saved with reservation
  - Image can be retrieved later
- **Status**: pending
- **Notes**: -

---

## TC-106: Recently used deceased info stored per user account
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: 
  - User is logged in
  - User completes reservation with deceased information
- **Test Steps**:
  1. Complete a reservation with deceased information
  2. Navigate to Deceased Information Input page again
  3. Click "고인 정보 불러오기"
  4. Verify previous entry appears in list
- **Expected Result**: 
  - Deceased information is stored per user account
  - Entry appears in "고인 정보 불러오기" list
  - Entry is available for reuse within 14 days
- **Status**: pending
- **Notes**: -

---


