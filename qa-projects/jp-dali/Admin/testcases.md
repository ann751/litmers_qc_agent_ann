# jp-dali Test Cases - Index

## Meta Info
- Created Date: 2025-12-11T09:31:56Z
- Updated Date: 2025-12-18T12:00:00Z
- PRD Version: 3.0
- Total Cases: 96

---

## Test Cases Organization

Test cases are organized by system modules in separate files. Click on the links below to view detailed test cases for each module:

### Module 1: Authentication
📄 **[View Test Cases →](testcases/01-authentication.md)** (`testcases/01-authentication.md`)
- **Total Cases**: 1
- **Test Cases**: TC-001
- **Path**: https://www.jpdali.com/admin/login

### Module 2: Member Management (회원 관리)
📄 **[View Test Cases →](testcases/02-member-management.md)** (`testcases/02-member-management.md`)
- **Total Cases**: 9
- **Test Cases**: TC-002 to TC-009, TC-009A
- **Path**: https://www.jpdali.com/admin/members/member-list

### Module 3: Notice Management (공지사항 관리)
📄 **[View Test Cases →](testcases/03-notice-management.md)** (`testcases/03-notice-management.md`)
- **Total Cases**: 12
- **Test Cases**: TC-011, TC-011A, TC-012 to TC-021
- **Path**: https://www.jpdali.com/admin/announcements

### Module 4: Host Management (호스트 관리)
📄 **[View Test Cases →](testcases/04-host-management.md)** (`testcases/04-host-management.md`)
- **Total Cases**: 7
- **Test Cases**: TC-019 to TC-025
- **Path**: https://www.jpdali.com/admin/members/host-list

### Module 5: Host Approval (호스트 가입 승인)
📄 **[View Test Cases →](testcases/05-host-approval.md)** (`testcases/05-host-approval.md`)
- **Total Cases**: 11
- **Test Cases**: TC-028 to TC-036, TC-035A
- **Path**: https://www.jpdali.com/admin/members/host-approval

### Module 6: Crematorium Management - Approval (화장터 관리 - 승인)
📄 **[View Test Cases →](testcases/06-crematorium-approval.md)** (`testcases/06-crematorium-approval.md`)
- **Total Cases**: 9
- **Test Cases**: TC-036 to TC-043, TC-043A, TC-043B
- **Path**: https://www.jpdali.com/admin/crematoriums/approval

### Module 7: Crematorium Management - Waiting for Approval (화장터 관리 - 승인 대기)
📄 **[View Test Cases →](testcases/07-crematorium-waiting-approval.md)** (`testcases/07-crematorium-waiting-approval.md`)
- **Total Cases**: 8
- **Test Cases**: TC-044 to TC-050, TC-050A
- **Path**: https://www.jpdali.com/admin/crematoriums/waiting-approval

### Module 8: Crematorium Info Update Approval (화장터 정보 수정 승인)
📄 **[View Test Cases →](testcases/08-crematorium-update-approval.md)** (`testcases/08-crematorium-update-approval.md`)
- **Total Cases**: 8
- **Test Cases**: TC-051 to TC-058
- **Path**: https://www.jpdali.com/admin/crematoriums/update-approval

### Module 9: Reservation Management (예약 관리)
📄 **[View Test Cases →](testcases/09-reservation-management.md)** (`testcases/09-reservation-management.md`)
- **Total Cases**: 16
- **Test Cases**: TC-058 to TC-065, TC-068, TC-068A, TC-069 to TC-073
- **Path**: https://www.jpdali.com/admin/reservations

### Module 10: Banner Management (배너 관리)
📄 **[View Test Cases →](testcases/10-banner-management.md)** (`testcases/10-banner-management.md`)
- **Total Cases**: 6
- **Test Cases**: TC-074 to TC-079
- **Path**: https://www.jpdali.com/admin/banners

### Module 11: Translate Text Feature (번역)
📄 **[View Test Cases →](testcases/11-translate-text.md)** (`testcases/11-translate-text.md`)
- **Total Cases**: 6
- **Test Cases**: TC-084 to TC-089
- **Path**: Available across multiple admin pages

### Module 12: Translate Text Feature - Forms, Messages, Popups (번역 - 폼, 메시지, 팝업)
📄 **[View Test Cases →](testcases/12-translate-text-forms-popups.md)** (`testcases/12-translate-text-forms-popups.md`)
- **Total Cases**: 27
- **Test Cases**: TC-090 to TC-116
- **Path**: Available across multiple admin pages
- **Focus**: Form Create/Edit, Delete Confirmation Dialog, Toast Messages

---

## Quick Reference

| Module | File Link | Test Cases | Count |
|--------|-----------|------------|-------|
| Authentication | [01-authentication.md](testcases/01-authentication.md) | TC-001 | 1 |
| Member Management | [02-member-management.md](testcases/02-member-management.md) | TC-002 to TC-009, TC-009A | 9 |
| Notice Management | [03-notice-management.md](testcases/03-notice-management.md) | TC-011, TC-011A, TC-012 to TC-021 | 12 |
| Host Management | [04-host-management.md](testcases/04-host-management.md) | TC-019 to TC-025 | 7 |
| Host Approval | [05-host-approval.md](testcases/05-host-approval.md) | TC-028 to TC-036, TC-035A | 11 |
| Crematorium Approval | [06-crematorium-approval.md](testcases/06-crematorium-approval.md) | TC-036 to TC-043, TC-043A, TC-043B | 9 |
| Crematorium Waiting Approval | [07-crematorium-waiting-approval.md](testcases/07-crematorium-waiting-approval.md) | TC-044 to TC-050, TC-050A | 8 |
| Crematorium Update Approval | [08-crematorium-update-approval.md](testcases/08-crematorium-update-approval.md) | TC-051 to TC-058 | 8 |
| Reservation Management | [09-reservation-management.md](testcases/09-reservation-management.md) | TC-058 to TC-065, TC-068, TC-068A, TC-069 to TC-073 | 16 |
| Banner Management | [10-banner-management.md](testcases/10-banner-management.md) | TC-074 to TC-079 | 6 |
| Translate Text Feature | [11-translate-text.md](testcases/11-translate-text.md) | TC-084 to TC-089 | 6 |
| Translate Text - Forms/Popups | [12-translate-text-forms-popups.md](testcases/12-translate-text-forms-popups.md) | TC-090 to TC-116 | 27 |

---

## Test Case Summary by Priority

### P0 (Critical)
- TC-001: Admin login with correct credentials
- TC-031: Approve host individually with confirmation
- TC-047: Approve crematorium registration
- TC-055: Approve crematorium update with confirmation

### P1 (High)
- TC-002 to TC-030: Member Management, Notice Management, Host Management, Host Approval
- TC-032 to TC-073: Host Approval, Crematorium Management, Reservation Management
- TC-074 to TC-079: Banner Management
- TC-011 to TC-021: Notice Management (updated with new PRD)

### P2 (Medium)
- TC-010: Prevent duplicate form submission
- TC-018: Fix to top functionality
- TC-027: Host list pagination
- TC-071: Reservation list pagination
- TC-083: Banner image upload validation
- TC-084 to TC-089: Translate Text Feature test cases
- TC-090 to TC-116: Translate Text Feature - Forms, Messages, Popups test cases

---

## Test Case Summary by Category

### Authentication
- TC-001

### Navigation
- TC-002, TC-011, TC-019, TC-028, TC-036, TC-044, TC-051, TC-058, TC-063, TC-074

### CRUD
- TC-003, TC-005, TC-007, TC-008, TC-009, TC-012, TC-013, TC-015, TC-016, TC-017
- TC-020, TC-022, TC-024, TC-025, TC-026, TC-031, TC-032, TC-033, TC-034, TC-035
- TC-037, TC-041, TC-042, TC-043, TC-045, TC-047, TC-048, TC-049, TC-050
- TC-052, TC-054, TC-055, TC-056, TC-057, TC-064, TC-065, TC-066, TC-067, TC-068
- TC-075, TC-078, TC-080, TC-081, TC-082

### Form
- TC-004, TC-006, TC-014, TC-021, TC-023, TC-029, TC-030, TC-030A, TC-038, TC-046, TC-053
- TC-059, TC-060, TC-061, TC-062, TC-072, TC-076, TC-079, TC-083
- TC-011A, TC-014, TC-020, TC-021, TC-022, TC-023, TC-024: Notice Management form features

### UI/UX
- TC-010, TC-018, TC-030A, TC-054, TC-084, TC-085, TC-086, TC-087, TC-088, TC-089
- TC-020, TC-021, TC-022, TC-023: Notice Management Rich Text Editor and File Attachment
- TC-090 to TC-116: Translate Text Feature - Forms, Messages, Popups

### Security
- TC-069, TC-070

---

## Navigation Guide

### How to View Sub Pages

**Option 1: Click Links**
- Click on any **[View Test Cases →]** link above to open the detailed test cases file
- Or click on file names in the Quick Reference table

**Option 2: File Explorer**
- Open the `testcases/` folder in your file explorer
- Navigate to:
  - `testcases/01-authentication.md` - Authentication test cases
  - `testcases/02-member-management.md` - Member Management test cases
  - `testcases/03-notice-management.md` - Notice Management test cases
  - `testcases/04-host-management.md` - Host Management test cases
  - `testcases/05-host-approval.md` - Host Approval test cases
  - `testcases/06-crematorium-approval.md` - Crematorium Approval test cases
  - `testcases/07-crematorium-waiting-approval.md` - Crematorium Waiting Approval test cases
  - `testcases/08-crematorium-update-approval.md` - Crematorium Update Approval test cases
  - `testcases/09-reservation-management.md` - Reservation Management test cases
  - `testcases/10-banner-management.md` - Banner Management test cases
  - `testcases/11-translate-text.md` - Translate Text Feature test cases
  - `testcases/12-translate-text-forms-popups.md` - Translate Text Feature - Forms, Messages, Popups test cases

**Option 3: Direct Path**
- Use relative path: `testcases/[module-name].md`
- Example: `testcases/09-reservation-management.md`

---
