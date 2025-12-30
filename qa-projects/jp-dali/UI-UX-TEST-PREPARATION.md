# 📋 Hướng dẫn chuẩn bị thông tin để Execute UI/UX Tests

**Ngày tạo**: 2025-12-19  
**Mục đích**: Tổng hợp các thông tin cần thiết để execute UI/UX test cases

---

## 🎯 Tổng quan

UI/UX tests thường verify:
- ✅ Text translation accuracy (so sánh với Figma design)
- ✅ UI text consistency across pages
- ✅ Conditional rendering based on status/role
- ✅ UI component display (avatar, badges, etc.)
- ✅ Responsive layout (nếu có)

---

## 📦 Thông tin BẮT BUỘC cần chuẩn bị

### 1. **Figma Design Information** 🔴 REQUIRED

Để compare UI text với design, cần:

#### a) Figma URL
```
Format: https://www.figma.com/design/{fileKey}/{fileName}?node-id={nodeId}
Example: https://www.figma.com/design/laVunWKbRNSJyGrcFXXc2N/JP-Dali-Client-?node-id=23070-2996
```

#### b) Node ID
```
Format: {frameId}:{nodeId} hoặc {frameId}-{nodeId}
Example: 23070:2996 hoặc 23070-2996
```

#### c) Frame ID (nếu cần)
```
Để identify specific frame trong Figma design
```

#### d) Cách lấy thông tin:
1. Mở Figma design
2. Select frame/page cần test
3. Copy URL từ browser
4. Extract:
   - `fileKey`: từ URL (phần sau `/design/`)
   - `node-id`: từ query parameter `?node-id=...`
   - `frameId`: từ node-id (phần trước `:` hoặc `-`)

---

### 2. **Page Information** 🔴 REQUIRED

#### a) Page URL
```
Example: https://www.jpdali.com/admin/members/member-list
```

#### b) Authentication Requirements
- ✅ Admin account credentials (nếu test admin pages)
- ✅ Host account credentials (nếu test host pages)
- ✅ User account credentials (nếu test user pages)

#### c) Preconditions
- ✅ Login status required?
- ✅ Specific data needed? (e.g., reservations exist, crematorium registered)
- ✅ Page accessible?

---

### 3. **Expected Text Elements** 🔴 REQUIRED

Cần list tất cả text elements cần verify:

#### a) Page-level elements:
- Page heading/title
- Navigation menu items
- Breadcrumbs (nếu có)

#### b) Component-level elements:
- Table headers
- Button labels
- Form field labels
- Placeholders
- Filter options
- Status labels

#### c) Message elements:
- Success messages
- Error messages
- Validation messages
- Toast notifications
- Dialog titles and messages

#### d) Example list:
```markdown
Expected Text Elements cho Member List Page:
- Page heading: "회원 목록"
- Table headers: ["No.", "이름", "연락처", "이메일", "가입일", "액션"]
- Buttons: ["선택 삭제", "관리"]
- Filters: ["최신 가입순", "오래된 가입순"]
- Search placeholder: "검색어 입력"
```

---

### 4. **Comparison Logic** 🔴 REQUIRED

Quy tắc compare UI text với Figma:

| Scenario | Result | Action |
|----------|--------|--------|
| Text matches Figma exactly | ✅ PASSED | Mark as verified |
| Text differs from Figma | ❌ FAILED | Record difference in error field |
| Text in UI but not in Figma | ⚠️ PASSED with warning | Record in notes: "Text not found in Figma - may need design update" |
| Text in Figma but not in UI | ❌ FAILED (if critical) | Record error: "Text from Figma not found on UI: [text]" |
| Text in Figma but not in UI | ⏭️ SKIPPED (if not critical) | Record in notes |

---

## 📝 Thông tin TÙY CHỌN (Optional)

### 1. **PRD Reference**
- Expected behavior từ PRD
- Text requirements từ PRD
- UI specifications

### 2. **Screenshot References**
- Expected screenshots (nếu có)
- Design mockups

### 3. **Language/Locale**
- Language code (e.g., `ko`, `vi`, `en`)
- Locale settings

---

## 🔧 Cấu hình trong config.json

Đảm bảo `config.json` có section `figmaDesigns`:

```json
{
  "figmaDesigns": {
    "admin-base": "https://www.figma.com/design/...?node-id=...",
    "member-list": "https://www.figma.com/design/...?node-id=...",
    "host-list": "https://www.figma.com/design/...?node-id=...",
    "reservation-management": "https://www.figma.com/design/...?node-id=...",
    "crematorium-approval": "https://www.figma.com/design/...?node-id=...",
    "host-base": "https://www.figma.com/design/...?node-id=...",
    "host-my-page": "https://www.figma.com/design/...?node-id=...",
    "host-reservation-status": "https://www.figma.com/design/...?node-id=..."
  }
}
```

---

## 📋 Checklist trước khi Execute UI/UX Tests

### ✅ Pre-execution Checklist

- [ ] **Figma Design URLs** đã được cập nhật trong `config.json`
- [ ] **Node IDs** đã được extract từ Figma URLs
- [ ] **Page URLs** đã được verify (accessible, authenticated)
- [ ] **Expected text list** đã được chuẩn bị (từ Figma hoặc PRD)
- [ ] **Authentication credentials** đã sẵn sàng
- [ ] **Preconditions** đã được đáp ứng (data exists, status correct, etc.)
- [ ] **Comparison logic** đã được hiểu rõ

### ✅ During Execution Checklist

- [ ] Navigate đến page
- [ ] Capture tất cả visible text elements
- [ ] Fetch Figma design (sử dụng Figma MCP)
- [ ] Compare từng text element với Figma
- [ ] Document kết quả:
  - ✅ Matches
  - ❌ Differences
  - ⚠️ Warnings
  - ⏭️ Skipped items

### ✅ Post-execution Checklist

- [ ] Update `test-status.json` với kết quả
- [ ] Record `capturedText` trong test status
- [ ] Record `figmaUrl` và `figmaNodeId` trong test status
- [ ] Document differences/warnings trong `notes`
- [ ] Create Notion tickets cho failed cases (nếu cần)

---

## 🎯 Example: Chuẩn bị cho TC-087

### Thông tin cần chuẩn bị:

#### 1. Figma Design
```
URL: https://www.figma.com/design/laVunWKbRNSJyGrcFXXc2N/JP-Dali-Client-?node-id=23070-2996
Node ID: 23070:2996
File Key: laVunWKbRNSJyGrcFXXc2N
```

#### 2. Page URLs
```
- https://www.jpdali.com/admin/crematoriums/approval
- https://www.jpdali.com/admin/crematoriums/waiting-approval
- https://www.jpdali.com/admin/crematoriums/update-approval
```

#### 3. Expected Text Elements
```
Page headings:
- "화장터 정보 수정 승인 대기 목록"
- "화장터 승인 대기 목록"
- "화장터 목록"

Table headers:
- ["No.", "화장터 이름", "전화번호", "이메일", "대표자 이름", "가입일", "액션"]

Buttons:
- ["View", "Approve", "Reject", "Delete", "Manage", "상세"]
- ["일괄 승인", "일괄 거절", "선택 삭제"]

Filters:
- ["최신 등록순", "오래된 등록순"]
```

#### 4. Authentication
```
Admin account: admin@jpdali.com / 1234567
```

#### 5. Preconditions
```
- Admin logged in
- Crematorium data exists (for testing)
```

---

## 📚 Resources

### Figma MCP Tools
- `mcp_Figma_get_design_context`: Get UI code and design info
- `mcp_Figma_get_metadata`: Get node structure
- `mcp_Figma_get_screenshot`: Capture screenshots

### Browser MCP Tools
- `browser_navigate`: Navigate to page
- `browser_snapshot`: Capture page content (text elements)
- `browser_click`: Interact with UI

### Test Status Structure
```json
{
  "cases": {
    "TC-087": {
      "status": "passed",
      "capturedText": {
        "pageHeading": "회원 목록",
        "tableHeaders": ["No.", "이름", "연락처", "이메일", "가입일", "액션"],
        "buttons": ["선택 삭제", "관리"]
      },
      "figmaUrl": "https://www.figma.com/design/...",
      "figmaNodeId": "23070:2996",
      "comparison": {
        "matches": ["pageHeading", "tableHeaders"],
        "differences": [],
        "warnings": []
      }
    }
  }
}
```

---

## ⚠️ Common Issues & Solutions

### Issue 1: Figma URL không accessible
**Solution**: 
- Verify Figma file is shared/public
- Check fileKey và node-id format
- Try accessing URL directly in browser

### Issue 2: Text không match Figma
**Solution**:
- Check language/locale settings
- Verify correct Figma frame/page
- Check if design đã được update

### Issue 3: Text trong UI nhưng không có trong Figma
**Solution**:
- Mark as PASSED with warning
- Record in notes: "Text not found in Figma - may need design update"
- Notify design team

### Issue 4: Text trong Figma nhưng không có trong UI
**Solution**:
- If critical: Mark as FAILED
- If not critical: Mark as SKIPPED
- Record error: "Text from Figma not found on UI: [text]"
- Notify development team

---

**Generated by**: QA Test Execution System  
**Last Updated**: 2025-12-19

