# JP Dali Host Test Cases - Index

## Meta Info
- Created Date: 2025-12-19
- Updated Date: 2025-12-19
- PRD Version: 1.0
- Total Cases: 68

---

## Test Cases Organization

Test cases are organized by system modules in separate files. Click on the links below to view detailed test cases for each module:

---

## Quick Reference

| Module | File Link | Test Cases | Count |
|--------|-----------|------------|-------|
| 01. Authentication | [testcases/01-authentication.md](testcases/01-authentication.md) | TC-H001 to TC-H005 | 5 |
| 01a. Authentication - Visual Styles | [testcases/01-authentication-visual-styles.md](testcases/01-authentication-visual-styles.md) | TC-H006 to TC-H015 | 10 |
| 02. Home Screen (Reservation) | [testcases/02-home-screen.md](testcases/02-home-screen.md) | TC-H004 to TC-H014 | 10 |
| 03. Crematorium Registration | [testcases/03-crematorium-registration.md](testcases/03-crematorium-registration.md) | TC-H012 to TC-H026 | 15 |
| 04. My Page | [testcases/04-my-page.md](testcases/04-my-page.md) | TC-H027 to TC-H040 | 14 |
| 05. Reservation Status | [testcases/05-reservation-status.md](testcases/05-reservation-status.md) | TC-H041 to TC-H052 | 12 |

---

## Test Case Summary by Priority

### P0 (Critical) - 2 cases
- TC-H001: Host login with correct credentials
- TC-H002: Host login with incorrect credentials

### P1 (High) - 40 cases
- **Authentication**: TC-H003 (Form validation)
- **Home Screen**: TC-H004 to TC-H006, TC-H008 to TC-H011, TC-H013, TC-H014 (9 cases)
- **Crematorium Registration**: TC-H012 to TC-H025 (14 cases)
- **My Page**: TC-H027 to TC-H040 (14 cases)
- **Reservation Status**: TC-H041 to TC-H052 (12 cases)

### P2 (Medium) - 20 cases
- **Authentication**: TC-H004, TC-H005 (2 cases)
- **Authentication - Visual Styles**: TC-H006 to TC-H015 (10 cases)
- **Home Screen**: TC-H007, TC-H010, TC-H013, TC-H014 (4 cases)
- **My Page**: TC-H037, TC-H038 (2 cases)
- **Reservation Status**: TC-H050, TC-H051, TC-H052 (3 cases)
- **Crematorium Registration**: TC-H026 (1 case - Complete flow)

---

## Test Case Summary by Category

### Authentication - 3 cases
- Login with correct credentials
- Login with incorrect credentials
- Form validation

### Navigation - 8 cases
- Page loads
- Navigation between pages
- Empty states
- Card navigation

### Form - 8 cases
- Form fields
- Form validation
- Form submission
- Form cancellation

### CRUD - 7 cases
- Create (Registration)
- Read (View information)
- Update (Edit profile, company info, crematorium info)
- Delete (N/A for Host)

### Filter - 6 cases
- Status filter
- Date range filter
- Hình thức (Form/Type) filter
- Sự sở hữu (Ownership) filter
- Combined filters
- Date range filter applies to creation date

### Data - 5 cases
- Data display
- Data accuracy
- Data filtering
- Sorting

### Flow - 2 cases
- Complete registration flow
- Approval flow

### UI/UX - 18 cases
- Text translation verification (Login, Home)
- UI elements match Figma design (Login, Home)
- Visual style tests - Typography (font-family, font-size, font-weight, line-height)
- Visual style tests - Colors (primary, text, white)
- Collapsible sections
- Conditional rendering
- Empty states
- Avatar display

### Restrictions - 1 case
- Cannot cancel reservations

---

## Navigation Guide

### How to View Sub Pages

**Option 1: Click Links**
- Click on any module link above to open the detailed test cases file

**Option 2: File Explorer**
- Open the `testcases/` folder in your file explorer
- Navigate to:
  - `testcases/01-authentication.md` - Authentication test cases (5 cases)
  - `testcases/01-authentication-visual-styles.md` - Visual Style tests (10 cases)
  - `testcases/02-home-screen.md` - Home Screen/Reservation test cases (10 cases)
  - `testcases/03-crematorium-registration.md` - Crematorium Registration test cases (15 cases)
  - `testcases/04-my-page.md` - My Page test cases (14 cases)
  - `testcases/05-reservation-status.md` - Reservation Status test cases (12 cases)

---

## Test Coverage Overview

### Pages Covered
1. ✅ Login (`/host/login`)
2. ✅ Home (`/host`)
3. ✅ Crematorium Registration Step 1 (`/host/crematorium/register/step-1`)
4. ✅ Crematorium Registration Step 2 (`/host/crematorium/register/step-2`)
5. ✅ Crematorium Registration Step 3 (`/host/crematorium/register/step-3`)
6. ✅ My Page (`/host/my-page`)
7. ✅ Reservation Status (`/host/reservations`)

### Features Covered
- ✅ Authentication (Login, Logout)
- ✅ Reservation Display (Today's, Upcoming)
- ✅ Empty State Handling
- ✅ Crematorium Registration (3-Step Process)
- ✅ Profile Management
- ✅ Crematorium Information Management (Requires Approval)
- ✅ Company Information Management (Immediate Update)
- ✅ Reservation List View
- ✅ Filtering (Status, Date Range)
- ✅ Sorting
- ✅ Restrictions (Cannot Cancel Reservations)

---

## Notes

- All test cases follow the format: `TC-H###` where `###` is a sequential number
- Test cases are organized by module and priority
- Each test case includes: Priority, Category, Preconditions, Test Steps, Expected Result, Status, Notes
- Status defaults to `pending` until executed
- Test cases cover both positive and negative scenarios
- Edge cases and validation scenarios are included

---

**Last Updated**: 2025-12-19
