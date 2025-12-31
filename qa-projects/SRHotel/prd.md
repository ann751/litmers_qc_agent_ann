# SR Hotel - AI Front Customer App PRD

## Overview

### Project Description
SR Hotel AI Front Customer App is a **kiosk/mobile application** for hotel guests to request and conduct video consultations with hotel staff. Guests can log in, select their language, choose their inquiry type, provide their information, and connect with a consultant via video call.

### Target Audience
- **Primary**: Hotel guests (in-stay guests, reservation customers, general visitors)
- **Platform**: Hotel kiosk displays or mobile devices

### Core Value
- Self-service consultation request system
- Multi-language support for international guests
- Real-time video connection with hotel consultants
- 3 different inquiry types for different guest needs

---

## Page Structure

### 1. Login Page (로그인) - Desktop/Kiosk
- **Path**: `/login` or `/initial`
- **Layout**: Desktop (white background, centered form)
- **Description**: Authentication page for guests to access the consultation system
- **Key Elements**:
  - Username/Email input field
  - Password input field  
  - Login button (blue)
- **Validation**:
  - Required field validation
  - Credential verification

### 2. Welcome / Home Screen (홈)
- **Layout**: Mobile/Kiosk (gradient blue background)
- **Description**: Landing screen after login, introduces the consultation service
- **Key Elements**:
  - Hotel branding/header
  - Service description card
  - Start/Begin button (blue)
  - Background: Light blue gradient

### 3. Consultant Profile + Language Selection (상담원 & 언어 선택)
- **Layout**: Mobile/Kiosk
- **Description**: Display consultant with language preference selection
- **Key Elements**:
  - Consultant photo (professional headshot)
  - Consultant name/title (e.g., "S" badge indicator)
  - "Choose your language" prompt
  - Language options with country flags:
    - 🇰🇷 Korean (한국어)
    - 🇺🇸 English
    - 🇯🇵 Japanese (日本語)
    - 🇨🇳 Chinese (中文)
    - And more...
  - Back button
  - Next/Continue button (blue)

### 4. Language Selection Screen (언어 선택)
- **Layout**: Mobile/Kiosk
- **Description**: Full language list for selection
- **Key Elements**:
  - Title: "All Languages" or similar
  - Scrollable list of languages with flags
  - Back button
  - Select/Confirm button

### 5. Inquiry Type Selection (문의 유형 선택)
- **Layout**: Mobile/Kiosk
- **Description**: Guest selects their inquiry type (determines which form to show)
- **Key Elements**:
  - 3 inquiry type options:
    1. **투숙 중 문의** (In-Stay Guest Inquiry)
    2. **예약 확정 고객** (Reservation Customer)
    3. **기타 문의** (General Inquiry)
  - Back button
  - Selection leads to appropriate form

---

## 6. Accommodation Information Forms (3 Types)

### 6-A. In-Stay Guest Form (투숙 중 문의)
- **Layout**: Mobile/Kiosk
- **Description**: Form for guests currently staying at the hotel
- **Form Fields**:
  | Field | Korean | Type | Required |
  |-------|--------|------|----------|
  | Room Number | 객실 번호 | Text | Yes |
  | Guest Name | 투숙객 성함 | Text | Yes |
- **Navigation**: Back / Next buttons

### 6-B. Reservation Customer Form (예약 확정 고객)
- **Layout**: Mobile/Kiosk
- **Description**: Form for guests with confirmed reservations (pre-arrival)
- **Form Fields**:
  | Field | Korean | Type | Required |
  |-------|--------|------|----------|
  | Check-in Date | 체크인 | Date | Yes |
  | Check-out Date | 체크아웃 | Date | Yes |
  | Guest Name | 예약자 성함 | Text | Yes |
- **Navigation**: Back / Next buttons

### 6-C. General Inquiry Form (기타 문의)
- **Layout**: Mobile/Kiosk
- **Description**: Form for general inquiries (facilities, services, etc.)
- **Form Fields**:
  | Field | Korean | Type | Required |
  |-------|--------|------|----------|
  | Contact Name | 성함 | Text | Yes |
  | Inquiry Details | 문의 내용 | TextArea | No |
- **Note**: "고객의 일반 문의사항입니다. 시설 정보 및 기타 요청사항을 안내해주세요."
- **Navigation**: Back / Submit buttons

---

### 7. Waiting / Connecting Screen (연결 중)
- **Layout**: Mobile/Kiosk
- **Description**: Loading screen while waiting for consultant
- **Key Elements**:
  - Loading indicator
  - Wait time display
  - Cancel option

### 8. Video Call Screen (영상 통화)
- **Layout**: Mobile/Kiosk
- **Description**: Live video consultation interface
- **Key Elements**:
  - Consultant video feed (main view)
  - Guest self-view (picture-in-picture)
  - Call controls (mute, camera, end call)
  - Call duration timer

### 9. Completion Screen (상담 완료)
- **Layout**: Mobile/Kiosk
- **Description**: Post-consultation thank you screen
- **Key Elements**:
  - Thank you message
  - Return to home button

---

## Core Features

### Feature 1: Guest Login (로그인)
- **Description**: Guest authentication to access consultation system
- **User Flow**:
  1. Guest sees login page
  2. Enters username/email
  3. Enters password
  4. Clicks login button
  5. Redirects to home screen on success
- **Input**: 
  - Username/Email (required)
  - Password (required)
- **Output**: 
  - Success: Redirect to home screen
  - Failure: Error message

### Feature 2: Start Consultation (상담 시작)
- **Description**: Guest initiates consultation from home screen
- **User Flow**:
  1. View welcome message and service description
  2. Tap "Start" or "Begin" button
  3. Navigate to consultant/language selection
- **Input**: Button tap
- **Output**: Navigate to next screen

### Feature 3: Language Selection (언어 선택)
- **Description**: Guest selects preferred language for consultation
- **User Flow**:
  1. View consultant profile
  2. See "Choose your language" prompt
  3. Select language from list (with country flags)
  4. Confirm selection
- **Available Languages**:
  | Flag | Language | Code |
  |------|----------|------|
  | 🇰🇷 | Korean | ko |
  | 🇺🇸 | English | en |
  | 🇯🇵 | Japanese | ja |
  | 🇨🇳 | Chinese (Simplified) | zh-CN |
  | 🇹🇼 | Chinese (Traditional) | zh-TW |
  | 🇻🇳 | Vietnamese | vi |
  | 🇹🇭 | Thai | th |
  | 🇮🇩 | Indonesian | id |
  | 🇲🇾 | Malay | ms |
  | 🇫🇷 | French | fr |
  | 🇩🇪 | German | de |
  | 🇪🇸 | Spanish | es |
  | 🇷🇺 | Russian | ru |

### Feature 4: Inquiry Type Selection (문의 유형 선택)
- **Description**: Guest selects the type of inquiry/consultation needed
- **Options**:
  | Type | Korean | Description |
  |------|--------|-------------|
  | In-Stay | 투숙 중 문의 | Currently staying at hotel |
  | Reservation | 예약 확정 고객 | Has confirmed reservation |
  | General | 기타 문의 | General questions/inquiries |
- **Output**: Navigate to corresponding form

### Feature 5: Accommodation Information Input (숙박 정보 입력)
- **Description**: Collect guest details based on inquiry type

#### 5-A: In-Stay Guest (투숙 중 문의)
- **Form Fields**:
  | Field | Korean | Required |
  |-------|--------|----------|
  | Room Number | 객실 번호 | Yes |
  | Guest Name | 투숙객 성함 | Yes |
- **Example**: Room 1205호, 김민수

#### 5-B: Reservation Customer (예약 확정 고객)
- **Form Fields**:
  | Field | Korean | Required |
  |-------|--------|----------|
  | Check-in Date | 체크인 | Yes |
  | Check-out Date | 체크아웃 | Yes |
  | Guest Name | 예약자 성함 | Yes |
- **Example**: 2025.01.01 ~ 2025.01.03, 김민수

#### 5-C: General Inquiry (기타 문의)
- **Form Fields**:
  | Field | Korean | Required |
  |-------|--------|----------|
  | Name | 성함 | Yes |
  | Inquiry | 문의 내용 | No |
- **Description**: General questions about facilities, services, etc.

### Feature 6: Queue Waiting (대기)
- **Description**: Guest waits for consultant to accept
- **User Flow**:
  1. Request submitted to queue
  2. Show waiting screen with status
  3. Display estimated wait time (e.g., "3분 대기")
  4. Option to cancel request

### Feature 7: Video Consultation (영상 상담)
- **Description**: Live video call with hotel consultant
- **User Flow**:
  1. Call connects automatically
  2. Two-way video/audio active
  3. Guest communicates with consultant
  4. Either party can end call
- **UI Components**:
  - Main video: Consultant view
  - PIP video: Guest self-view
  - Mute button
  - Camera toggle
  - End call button

### Feature 8: Consultation Complete (상담 완료)
- **Description**: End of consultation confirmation
- **User Flow**:
  1. Call ends
  2. Display thank you message
  3. Option to return to home/logout

---

## User Flow Diagram

```
┌─────────────────┐
│   LOGIN PAGE    │
│  Email + Pass   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  WELCOME HOME   │
│  Start Button   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   CONSULTANT    │
│   + LANGUAGE    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  LANGUAGE LIST  │
│  🇰🇷 🇺🇸 🇯🇵 🇨🇳 ...  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  INQUIRY TYPE   │
│    SELECTION    │
└────────┬────────┘
         │
    ┌────┴────┬────────────┐
    │         │            │
    ▼         ▼            ▼
┌────────┐ ┌────────┐ ┌────────┐
│IN-STAY │ │RESERV- │ │GENERAL │
│ FORM   │ │ ATION  │ │INQUIRY │
│        │ │ FORM   │ │ FORM   │
│객실번호│ │체크인  │ │성함    │
│투숙객  │ │체크아웃│ │문의내용│
│성함    │ │예약자  │ │        │
│        │ │성함    │ │        │
└────┬───┘ └────┬───┘ └───┬────┘
     │          │         │
     └──────────┼─────────┘
                │
                ▼
       ┌─────────────────┐
       │    WAITING      │
       │  (3분 대기...)   │
       └────────┬────────┘
                │
                ▼
       ┌─────────────────┐
       │   VIDEO CALL    │
       │  (영상 상담)     │
       └────────┬────────┘
                │
                ▼
       ┌─────────────────┐
       │   COMPLETION    │
       │   Thank You!    │
       └─────────────────┘
```

---

## UI Components

### Navigation
- Back button (on all screens except login/home)
- Primary action button (blue) - Login, Start, Next, Submit
- Cancel/Secondary button

### Form Elements
- Text input fields
- Password input (masked)
- Date picker
- Selection cards/buttons
- Text area

### Media
- Consultant profile photo
- Country flag icons
- Video player (WebRTC)
- Loading spinner

---

## Design Specifications

### Color Scheme
- **Primary**: Blue (#0066FF or similar)
- **Background**: Light blue gradient (mobile screens)
- **Background**: White (login page)
- **Text**: Dark gray/black

### Layout
- **Login**: Desktop centered form (white)
- **Mobile Screens**: Full-screen mobile/tablet portrait
- **Kiosk optimized**: Large touch targets

---

## Non-functional Requirements

### Performance
- Login: < 2 seconds
- Page transitions: < 1 second
- Video connection: < 5 seconds
- Video quality: 720p minimum

### Accessibility
- Large buttons for kiosk touch
- High contrast text
- Multi-language UI support

### Security
- Secure login (HTTPS)
- Session management
- Auto-logout after inactivity

### Browser/Platform Support
- Modern browsers (Chrome, Safari, Edge)
- WebRTC support required
- Touch screen compatible

---

## Screen Count Summary

| Screen | Count |
|--------|-------|
| Login | 1 |
| Welcome/Home | 1 |
| Consultant + Language | 1 |
| Language List | 1 |
| Inquiry Type Selection | 1 |
| **Accommodation Forms** | **3** |
| - In-Stay Form | (1) |
| - Reservation Form | (1) |
| - General Inquiry Form | (1) |
| Waiting | 1 |
| Video Call | 1 |
| Completion | 1 |
| **Total** | **11 screens** |

---

## Inquiry Type Comparison

| Field | 투숙 중 문의 | 예약 확정 고객 | 기타 문의 |
|-------|-------------|---------------|----------|
| Room Number (객실 번호) | ✅ | ❌ | ❌ |
| Guest Name (성함) | ✅ | ✅ | ✅ |
| Check-in (체크인) | ❌ | ✅ | ❌ |
| Check-out (체크아웃) | ❌ | ✅ | ❌ |
| Inquiry Details (문의 내용) | ❌ | ❌ | ✅ (optional) |

---

## Notes

> **Source**: Figma design file - SR-Hotel-Management--AI-Front- (Customer section)
> 
> **Platform**: Kiosk/Mobile application for hotel guests
> 
> **Key Feature**: 3 different inquiry types with specific forms for each
