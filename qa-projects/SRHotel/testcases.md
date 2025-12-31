# SR Hotel - Customer App Test Cases

## Meta Info
- **Created Date**: 2025-12-22
- **PRD Version**: 1.0
- **Total Cases**: 55
- **Platform**: Kiosk/Mobile Customer App

---

## 📁 Test Cases Structure

Test cases are organized by page structure in the `testcases/` folder:

```
testcases/
├── 00-index.md              # Index & Summary
├── 01-login.md              # Login Page (17 cases) ⬆️ Updated with UI elements
├── 02-home.md               # Home Screen (1 case)
├── 03-consultant-language.md # Consultant + Language (5 cases)
├── 04-language-list.md      # Language List (5 cases)
├── 05-inquiry-type.md       # Inquiry Type Selection (3 cases)
├── 06-a-instay-form.md      # In-Stay Form (5 cases)
├── 06-b-reservation-form.md # Reservation Form (6 cases)
├── 06-c-general-form.md     # General Inquiry Form (4 cases)
├── 07-waiting.md            # Waiting Screen (2 cases)
├── 08-video-call.md         # Video Call (4 cases)
└── 09-completion.md         # Completion Screen (3 cases)
```

---

## 📊 Summary by Page

| # | Page | File | Test Cases | Count |
|---|------|------|------------|-------|
| 1 | Login (로그인) | [01-login.md](testcases/01-login.md) | TC-001 ~ TC-017 | **17** |
| 2 | Home (홈) | [02-home.md](testcases/02-home.md) | TC-018 | 1 |
| 3 | Consultant + Language | [03-consultant-language.md](testcases/03-consultant-language.md) | TC-019 ~ TC-023 | 5 |
| 4 | Language List | [04-language-list.md](testcases/04-language-list.md) | TC-024 ~ TC-028 | 5 |
| 5 | Inquiry Type | [05-inquiry-type.md](testcases/05-inquiry-type.md) | TC-029 ~ TC-031 | 3 |
| 6-A | In-Stay Form (투숙 중) | [06-a-instay-form.md](testcases/06-a-instay-form.md) | TC-032 ~ TC-036 | 5 |
| 6-B | Reservation Form (예약 확정) | [06-b-reservation-form.md](testcases/06-b-reservation-form.md) | TC-037 ~ TC-042 | 6 |
| 6-C | General Form (기타 문의) | [06-c-general-form.md](testcases/06-c-general-form.md) | TC-043 ~ TC-046 | 4 |
| 7 | Waiting (연결 중) | [07-waiting.md](testcases/07-waiting.md) | TC-047 ~ TC-048 | 2 |
| 8 | Video Call (영상 통화) | [08-video-call.md](testcases/08-video-call.md) | TC-049 ~ TC-052 | 4 |
| 9 | Completion (상담 완료) | [09-completion.md](testcases/09-completion.md) | TC-053 ~ TC-055 | 3 |
| | | **Total** | | **55** |

---

## 📈 Summary by Priority

| Priority | Count | Description |
|----------|-------|-------------|
| P0 (Critical) | 14 | Core functionality |
| P1 (High) | 28 | Important features + UI |
| P2 (Medium) | 12 | UI/UX details |
| P3 (Low) | 1 | Minor features |
| **Total** | **55** | |

---

## 🔄 User Flow

```
[01-Login] → [02-Home] → [03-Consultant+Language] → [04-Language List]
                                    ↓
                           [05-Inquiry Type]
                                    ↓
              ┌─────────────────────┼─────────────────────┐
              ↓                     ↓                     ↓
    [06-A In-Stay]        [06-B Reservation]      [06-C General]
              ↓                     ↓                     ↓
              └─────────────────────┼─────────────────────┘
                                    ↓
                            [07-Waiting]
                                    ↓
                           [08-Video Call]
                                    ↓
                           [09-Completion]
```

---

## 📋 Login Page Test Cases (01-login.md)

### UI Element Tests
| TC | Description | Priority |
|----|-------------|----------|
| TC-001 | Login page layout displays correctly | P1 |
| TC-002 | Email input field displays correctly | P1 |
| TC-003 | Password input field displays correctly | P1 |
| TC-004 | Login button displays correctly | P1 |
| TC-005 | Email input field focus state | P2 |
| TC-006 | Password input field focus state | P2 |
| TC-007 | Password field is masked | P1 |
| TC-008 | Tab navigation between fields | P2 |

### Functional Tests
| TC | Description | Priority |
|----|-------------|----------|
| TC-009 | Login with valid credentials | P0 |
| TC-010 | Login with invalid email | P0 |
| TC-011 | Login with invalid password | P0 |
| TC-012 | Login with empty email field | P1 |
| TC-013 | Login with empty password field | P1 |
| TC-014 | Login with both fields empty | P1 |
| TC-015 | Error message display styling | P2 |
| TC-016 | Login button hover/active state | P3 |
| TC-017 | Form submit on Enter key | P2 |
