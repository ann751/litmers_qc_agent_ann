# SR Hotel - Customer App Test Cases Index

## Meta Info
- **Created Date**: 2025-12-22
- **PRD Version**: 1.0
- **Total Cases**: 55
- **Platform**: Kiosk/Mobile Customer App

---

## Test Case Files by Page Structure

| # | Page | File | Test Cases | Count |
|---|------|------|------------|-------|
| 1 | Login (로그인) | `01-login.md` | TC-001 ~ TC-017 | 17 |
| 2 | Home (홈) | `02-home.md` | TC-018 | 1 |
| 3 | Consultant + Language (상담원 & 언어) | `03-consultant-language.md` | TC-019 ~ TC-023 | 5 |
| 4 | Language List (언어 목록) | `04-language-list.md` | TC-024 ~ TC-028 | 5 |
| 5 | Inquiry Type (문의 유형) | `05-inquiry-type.md` | TC-029 ~ TC-031 | 3 |
| 6-A | In-Stay Form (투숙 중 문의) | `06-a-instay-form.md` | TC-032 ~ TC-036 | 5 |
| 6-B | Reservation Form (예약 확정) | `06-b-reservation-form.md` | TC-037 ~ TC-042 | 6 |
| 6-C | General Inquiry Form (기타 문의) | `06-c-general-form.md` | TC-043 ~ TC-046 | 4 |
| 7 | Waiting (연결 중) | `07-waiting.md` | TC-047 ~ TC-048 | 2 |
| 8 | Video Call (영상 통화) | `08-video-call.md` | TC-049 ~ TC-052 | 4 |
| 9 | Completion (상담 완료) | `09-completion.md` | TC-053 ~ TC-055 | 3 |
| | | **Total** | | **55** |

---

## Summary by Priority

| Priority | Count | Description |
|----------|-------|-------------|
| P0 (Critical) | 14 | Core functionality |
| P1 (High) | 28 | Important features + UI |
| P2 (Medium) | 12 | UI/UX details |
| P3 (Low) | 1 | Minor features |
| **Total** | **55** | |

---

## Test Case Categories

| Category | Description | Count |
|----------|-------------|-------|
| UI/UX | Layout, Elements, Styling | 15 |
| Authentication | Login/Logout | 3 |
| Form Validation | Required fields, Error handling | 12 |
| Navigation | Page transitions, Back buttons | 12 |
| Form | Data input, Selection | 10 |
| CRUD | Video call operations | 3 |
| **Total** | | **55** |

---

## User Flow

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
