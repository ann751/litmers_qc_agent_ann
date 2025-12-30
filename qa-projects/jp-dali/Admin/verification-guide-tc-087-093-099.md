# Hướng dẫn Verify Test Cases TC-087, TC-093, TC-099

**Ngày tạo**: 2025-12-19  
**Mục đích**: Hướng dẫn chi tiết để verify các test cases bị SKIPPED do cần thông tin bổ sung

---

## 📋 Tổng quan

Các test cases này thuộc module **Translate Text Feature** và cần verify:
- **TC-087**: Page navigation cho crematorium management pages
- **TC-093**: Host Management có form create/edit không
- **TC-099**: Crematorium Management có form create/edit không

---

## 🔍 TC-087: Verify translated text on crematorium management page matches Figma

### Mục đích
Verify text translation trên các crematorium management pages khớp với Figma design.

### Thông tin cần verify

#### 1. **URLs cần test**
- ✅ `https://www.jpdali.com/admin/crematoriums/approval` (Approved Crematoriums)
- ✅ `https://www.jpdali.com/admin/crematoriums/waiting-approval` (Pending Registration)
- ✅ `https://www.jpdali.com/admin/crematoriums/update-approval` (Update Approval) - Đã test ✅

#### 2. **Text elements cần capture và compare**
- Page heading (화장터 정보 수정 승인 대기 목록, etc.)
- Table headers (No., 화장터 이름, 전화번호, 이메일, 대표자 이름, 가입일, 액션)
- Action buttons (View, Approve, Reject, Delete, Manage, 상세)
- Search labels và placeholders
- Filter options (최신 등록순, 오래된 등록순)
- Bulk action buttons (일괄 승인, 일괄 거절, 선택 삭제)
- Dialog titles và messages
- Toast messages

#### 3. **Figma Design Reference**
- **URL**: `https://www.figma.com/design/laVunWKbRNSJyGrcFXXc2N/JP-Dali-Client-?node-id=23070-2996&t=2ETSN9b4rmBhwcmc-0`
- **Node ID**: `23070:2996`
- **Frame**: Check Figma design

#### 4. **Cách verify**
1. Navigate đến từng URL
2. Capture tất cả visible text elements
3. Fetch Figma design tương ứng
4. Compare từng text element với Figma
5. Document kết quả:
   - ✅ Text matches Figma
   - ❌ Text differs from Figma
   - ⚠️ Text in UI but not in Figma (may need design update)
   - ❌ Text in Figma but not in UI (missing implementation)

#### 5. **Action Required**
- ✅ **TC-087 đã có thể test**: Các pages đã accessible
- Cần verify authentication trước khi test
- Test trên cả 3 pages: approval, waiting-approval, update-approval

---

## 🔍 TC-093: Host Management Form Create/Edit Text Verification

### Mục đích
Verify text translation trên form create/edit của Host Management (nếu có).

### Thông tin cần verify

#### 1. **PRD Analysis**
Theo PRD (Section 2: Host List):
- **Path**: `https://www.jpdali.com/admin/members/host-list`
- **Action**: Click "Edit" → Host Detail Modal opened
- **Fields**: Company Name, Phone Number, Email, Company Address, Representative Name, Phone Number
- **Note**: "Fields are able to editable" - Có thể edit, nhưng không rõ là modal hay form page

#### 2. **Cần verify**
- ✅ **Có form create/edit không?**
  - Nếu có: Test form labels, buttons, validation messages
  - Nếu không: Mark as SKIPPED (expected behavior)
  
- ✅ **Nếu có Edit Modal/Form:**
  - Form title/label
  - Field labels (회사명, 전화번호, 이메일, 회사 주소, 대표자 이름, 대표자 전화번호)
  - Buttons (저장, 취소, Close)
  - Validation messages
  - Success/Error toast messages

#### 3. **Cách verify**
1. Navigate đến `https://www.jpdali.com/admin/members/host-list`
2. Check xem có button "Create" hoặc "Add Host" không
3. Click "Edit" trên một host để xem modal/form
4. Capture tất cả text elements trong form/modal
5. Compare với Figma design (nếu có)
6. Document kết quả

#### 4. **Expected Result (dựa trên PRD)**
- **Có Edit Modal**: PRD nói "Click Edit → Host Detail Modal opened" và "Fields are able to editable"
- **Không có Create Form**: Hosts được tạo qua registration process, không phải admin panel

#### 5. **Action Required**
- ✅ **Verify trên site**: Navigate đến host-list và check Edit modal
- ✅ **Verify PRD**: Confirm với team xem có form create không
- Nếu có Edit modal: Test text translation
- Nếu không có Create form: Mark as SKIPPED (expected)

---

## 🔍 TC-099: Crematorium Management Form Create/Edit Text Verification

### Mục đích
Verify text translation trên form create/edit của Crematorium Management (nếu có).

### Thông tin cần verify

#### 1. **PRD Analysis**
Theo PRD (Section 4: Crematorium Info):
- **Path**: `https://www.jpdali.com/admin/crematoriums/approval`
- **Edit Crematorium**: Click "Manage" → crematorium edit page opened
- **Editable sections**:
  - Company info
  - Crematorium basic info
  - Furnace list
  - Operating hours
- **Note**: Có Edit page, nhưng không rõ là form create hay chỉ edit

#### 2. **Cần verify**
- ✅ **Có form create/edit không?**
  - Nếu có: Test form labels, buttons, validation messages
  - Nếu không: Mark as SKIPPED (expected behavior)
  
- ✅ **Nếu có Edit Page/Form:**
  - Form title/label
  - Section labels (회사 정보, 화장터 기본 정보, 화구 정보, 운영 시간)
  - Field labels trong từng section
  - Buttons (저장, 취소, Cancel Edit)
  - Validation messages
  - Success/Error toast messages

#### 3. **Cách verify**
1. Navigate đến `https://www.jpdali.com/admin/crematoriums/approval`
2. Check xem có button "Create" hoặc "Add Crematorium" không
3. Click "Manage" trên một crematorium để xem edit page
4. Capture tất cả text elements trong edit page
5. Compare với Figma design (nếu có)
6. Document kết quả

#### 4. **Expected Result (dựa trên PRD)**
- **Có Edit Page**: PRD nói "Click Manage → crematorium edit page opened"
- **Không có Create Form**: Crematoriums được tạo qua registration/approval process, không phải admin panel

#### 5. **Action Required**
- ✅ **Verify trên site**: Navigate đến crematoriums/approval và check Manage button
- ✅ **Verify PRD**: Confirm với team xem có form create không
- Nếu có Edit page: Test text translation
- Nếu không có Create form: Mark as SKIPPED (expected)

---

## 📝 Checklist để Verify

### TC-087: Crematorium Management Pages
- [ ] Navigate đến `/admin/crematoriums/approval` - Verify accessible
- [ ] Navigate đến `/admin/crematoriums/waiting-approval` - Verify accessible
- [ ] Navigate đến `/admin/crematoriums/update-approval` - Verify accessible (đã test ✅)
- [ ] Capture text elements trên mỗi page
- [ ] Fetch Figma design cho mỗi page
- [ ] Compare text với Figma
- [ ] Document kết quả

### TC-093: Host Management Form
- [ ] Navigate đến `/admin/members/host-list`
- [ ] Check có button "Create" hoặc "Add Host" không
- [ ] Click "Edit" trên một host
- [ ] Verify Edit modal/form mở
- [ ] Capture text elements trong form/modal
- [ ] Compare với Figma design (nếu có)
- [ ] Document kết quả:
  - Có form create: Test text translation
  - Không có form create: Mark as SKIPPED (expected)

### TC-099: Crematorium Management Form
- [ ] Navigate đến `/admin/crematoriums/approval`
- [ ] Check có button "Create" hoặc "Add Crematorium" không
- [ ] Click "Manage" trên một crematorium
- [ ] Verify Edit page mở
- [ ] Capture text elements trong edit page
- [ ] Compare với Figma design (nếu có)
- [ ] Document kết quả:
  - Có form create: Test text translation
  - Không có form create: Mark as SKIPPED (expected)

---

## 🎯 Kết quả mong đợi

### TC-087
- **Expected**: Tất cả 3 pages accessible và text elements match Figma
- **Action**: Test và compare với Figma design

### TC-093
- **Expected**: 
  - Có Edit modal với editable fields (theo PRD)
  - Không có Create form (hosts created through registration)
- **Action**: Verify Edit modal text translation

### TC-099
- **Expected**:
  - Có Edit page với editable sections (theo PRD)
  - Không có Create form (crematoriums created through registration/approval)
- **Action**: Verify Edit page text translation

---

## 📌 Notes

1. **Authentication**: Đảm bảo đã login với admin account trước khi test
2. **Figma Design**: Cần Figma URL và Node ID để compare
3. **Text Capture**: Capture tất cả visible text elements (headings, labels, buttons, placeholders, messages)
4. **Comparison**: Compare từng element với Figma design
5. **Documentation**: Document kết quả chi tiết trong test status file

---

**Generated by**: QA Test Execution System  
**Last Updated**: 2025-12-19

