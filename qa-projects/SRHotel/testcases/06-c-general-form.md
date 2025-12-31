# 06-C. General Inquiry Form (기타 문의)

## Page Info
- **Layout**: Mobile/Kiosk
- **Description**: Form for general inquiries (facilities, services, etc.)
- **Note**: "고객의 일반 문의사항입니다. 시설 정보 및 기타 요청사항을 안내해주세요."

## Form Fields
| Field | Korean | Type | Required |
|-------|--------|------|----------|
| Contact Name | 성함 | Text | Yes |
| Inquiry Details | 문의 내용 | TextArea | No |

---

## TC-033: Submit General Inquiry form with valid data
- **Priority**: P0
- **Category**: Form
- **Preconditions**: User is on General Inquiry form
- **Test Steps**:
  1. Enter Name: `홍길동`
  2. Enter Inquiry Details: `시설 이용 문의`
  3. Click Submit button
- **Expected Result**: Form submitted successfully, navigate to Waiting screen
- **Status**: pending
- **Notes**: -

---

## TC-034: General Inquiry form - name only (no details)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on General Inquiry form
- **Test Steps**:
  1. Enter Name: `홍길동`
  2. Leave Inquiry Details empty (optional field)
  3. Click Submit button
- **Expected Result**: Form submitted successfully (Inquiry Details is optional)
- **Status**: pending
- **Notes**: Optional field should not cause validation error

---

## TC-035: General Inquiry form - empty Name
- **Priority**: P1
- **Category**: Form
- **Preconditions**: User is on General Inquiry form
- **Test Steps**:
  1. Leave Name empty
  2. Enter Inquiry Details: `시설 이용 문의`
  3. Click Submit button
- **Expected Result**: Display validation error for required Name field
- **Status**: pending
- **Notes**: Error message: "성함을 입력해주세요" or similar

---

## TC-036: General Inquiry form - Back button
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: User is on General Inquiry form
- **Test Steps**:
  1. Click Back button
- **Expected Result**: Return to Inquiry Type Selection screen
- **Status**: pending
- **Notes**: Form data may or may not be preserved

---

## Summary
| Priority | Count |
|----------|-------|
| P0 | 1 |
| P1 | 3 |
| **Total** | **4** |

