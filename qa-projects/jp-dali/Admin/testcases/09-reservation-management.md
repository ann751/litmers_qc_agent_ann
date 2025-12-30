# Reservation Management Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Reservation Management (예약 관리)
- **Path**: https://www.jpdali.com/admin/bookings
- **Total Cases**: 12

---

## TC-058: Reservation list loads
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Observe list structure.
  3. Verify pagination controls if reservations exceed one page.
- **Expected Result**: Reservation list displays correctly; all reservations in the system shown in paginated list; pagination controls appear when data exceeds one page; reservations load successfully.
- **Status**: pending
- **Notes**: Verify list loads efficiently; verify pagination works correctly.

---

## TC-059: Reservation search by Crematorium Name, Host Name, Reservation Name
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Select search field: "예약자 이름" (Reserver Name) or "화장터 이름" (Crematorium Name) or "호스트 이름" (Host Name).
  3. Enter search keyword (e.g., "yourte").
  4. Verify list filtered correctly (global search across Crematorium Name, Host Name, Reservation Name).
  5. Clear search.
  6. Select search field: "화장터 이름" (Crematorium Name).
  7. Enter search keyword (e.g., "Book").
  8. Verify list filtered correctly (global search across Crematorium Name, Host Name, Reservation Name).
  9. Clear search.
  10. Select search field: "호스트 이름" (Host Name).
  11. Enter search keyword (e.g., "Ho t").
  12. Verify list filtered correctly (global search across Crematorium Name, Host Name, Reservation Name).
- **Expected Result**: List filtered to show only matching reservations; search works globally across Crematorium Name, Host Name, Reservation Name fields; list filtered correctly for each search field.
- **Status**: passed
- **Notes**: Verify search is case-insensitive and handles partial matches; verify search can be cleared and reapplied. Search functions as a global search across the selected fields, not a strict filter for a single field.

---

## TC-060: Filter by Status (ALL, Completed, In Use, Canceled)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; reservations with different statuses exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Select status filter: ALL.
  3. Verify all reservations are displayed.
  4. Select status filter: Completed.
  5. Verify only Completed reservations are shown.
  6. Select status filter: In Use.
  7. Verify only In Use reservations are shown.
  8. Select status filter: Canceled.
  9. Verify only Canceled reservations are shown.
- **Expected Result**: List filtered correctly by selected status; only reservations matching status are shown; "ALL" shows all reservations; filter applies correctly for each status option.
- **Status**: pending
- **Notes**: Verify filter persists after page refresh; verify filter can be changed and list updates immediately.

---

## TC-061: Filter by Date (Recent 1 month, 3 months, 6 months, 1 year)
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; reservations with different dates exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Select date filter: Recent 1 month.
  3. Verify list filtered correctly by date range.
  4. Select date filter: Recent 3 months.
  5. Verify list filtered correctly by date range.
  6. Select date filter: Recent 6 months.
  7. Verify list filtered correctly by date range.
  8. Select date filter: Recent 1 year.
  9. Verify list filtered correctly by date range.
- **Expected Result**: List filtered correctly by selected date range; only reservations within date range are shown; filter applies correctly for each date option.
- **Status**: pending
- **Notes**: Verify date calculations are accurate; verify filter can be changed and list updates immediately.

---

## TC-062: Filter by Custom Date Range
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Select "Custom" date filter option.
  3. Enter start date and end date.
  4. Apply filter.
  5. Verify list filtered correctly by custom date range.
- **Expected Result**: List filtered correctly by custom date range; only reservations within custom range are shown; custom date filter applies correctly.
- **Status**: pending
- **Notes**: Verify custom date picker works correctly; verify date range validation works (start date <= end date).

---

## TC-063: View reservation detail modal (Manage button)
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Admin logged in; reservation exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Click "Manage" button on a reservation.
  3. Verify detail modal opened.
  4. Observe **Reservation Information**:
     - Purchaser Name
     - Date & Time (Reservation Date & Time)
     - Crematorium Name
     - Furnace Type
  5. Observe **Deceased Information**:
     - Name
     - Resident ID
     - Gender
- **Expected Result**: Click "Manage" → detail modal opened; Reservation Information displayed correctly: Purchaser Name, Date & Time, Crematorium Name, Furnace Type; Deceased Information displayed correctly: Name, Resident ID, Gender; all information is visible and readable.
- **Status**: pending
- **Notes**: Verify modal displays all required reservation and deceased information fields; verify information is organized clearly into Reservation Information and Deceased Information sections.

---

## TC-064: Cancel reservation with confirmation - Confirm "강제 취소"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; reservation exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Click "Manage" button on a reservation.
  3. Click "Cancel" button in Detail modal.
  4. Verify confirmation popup displayed with title "예약 강제 취소 확인".
  5. Verify popup message: "해당 예약을 강제 취소하시겠습니까?".
  6. Verify warning: "취소된 예약은 복구할 수 없습니다.".
  7. Verify buttons: "취소" (Cancel) / "강제 취소" (Force Cancel).
  8. Click "강제 취소" (Force Cancel) button to confirm.
  9. Verify reservation status changed to "취소" (Canceled).
  10. Verify canceled reservation remains visible in list with status "취소".
  11. Verify reservation cannot be restored.
- **Expected Result**: Click "Cancel" in Detail modal → confirmation popup displayed; Confirm "강제 취소" → reservation status changed to Canceled and cannot be restored; canceled reservation remains visible in list with Canceled status.
- **Status**: pending
- **Notes**: Verify canceled reservation cannot be edited; verify status change is reflected immediately in list; verify canceled reservation remains visible in list.

---

## TC-065: Cancel reservation with confirmation - Cancel
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; reservation exists.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Click "Manage" button on a reservation.
  3. Click "Cancel" button in Detail modal.
  4. Verify confirmation popup displayed with title "예약 강제 취소 확인".
  5. Verify popup message: "해당 예약을 강제 취소하시겠습니까?".
  6. Verify warning: "취소된 예약은 복구할 수 없습니다.".
  7. Click "취소" (Cancel) button in confirmation popup.
  8. Verify popup closed.
  9. Verify reservation remains unchanged (status not changed).
  10. Verify reservation still visible in list with original status.
- **Expected Result**: Click "Cancel" in Detail modal → confirmation popup displayed; Cancel → reservation remains unchanged; popup closed; reservation still visible with original status.
- **Status**: pending
- **Notes**: Verify reservation is not canceled when Cancel is clicked; verify reservation data is unchanged.

---


## TC-068: Multi selection cancel reservations - Confirm "강제 취소"
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Select multiple reservations using checkboxes.
  3. Verify items selected for Cancel action.
  4. Click "선택 강제 취소" (Select Force Cancel) button.
  5. Verify confirmation popup displayed with title "예약 강제 취소 확인".
  6. Verify popup message: "해당 예약을 강제 취소하시겠습니까?".
  7. Verify warning: "취소된 예약은 복구할 수 없습니다.".
  8. Click "강제 취소" (Force Cancel) button to confirm.
  9. Verify selected reservations status changed to "취소" (Canceled).
  10. Verify canceled reservations remain visible in the list with status "취소".
- **Expected Result**: Select multiple reservations (checkbox) → items selected for Cancel action; Click "선택 강제 취소" → confirmation popup displayed; Confirm "강제 취소" → reservation status changed to Canceled; canceled reservations remain visible in list with status "취소"; canceled reservations cannot be restored.
- **Status**: passed
- **Notes**: Verify all selected reservations are canceled in one action; verify canceled reservations remain visible in list; verify canceled reservations cannot be restored.

---

## TC-068A: Multi selection cancel reservations - Cancel action
- **Priority**: P1
- **Category**: CRUD
- **Preconditions**: Admin logged in; multiple reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Select multiple reservations using checkboxes.
  3. Verify items selected for Cancel action.
  4. Click "선택 강제 취소" (Select Force Cancel) button.
  5. Verify confirmation popup displayed with title "예약 강제 취소 확인".
  6. Click "취소" (Cancel) button in confirmation popup.
  7. Verify popup closed.
  8. Verify selected reservations are still visible in the list.
  9. Verify nothing changed (reservation status unchanged).
- **Expected Result**: Select multiple reservations (checkbox) → items selected for Cancel action; Click "선택 강제 취소" → confirmation popup displayed; Cancel → reservation still visible; popup closed; reservation status unchanged.
- **Status**: pending
- **Notes**: Verify reservations are not canceled when Cancel is clicked; verify reservation status is unchanged; verify reservations remain visible as per PRD.

---

## TC-071: Reservation list pagination
- **Priority**: P2
- **Category**: Navigation
- **Preconditions**: Admin logged in; reservations exceed one page.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Verify pagination controls appear.
  3. Navigate to next page.
  4. Navigate to previous page.
- **Expected Result**: Pagination controls work correctly; data loads for each page; page number updates correctly.
- **Status**: pending
- **Notes**: Verify data consistency across pages.

---

## TC-072: Combined search and filter
- **Priority**: P1
- **Category**: Form
- **Preconditions**: Admin logged in; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/admin/bookings`.
  2. Apply search keyword (Crematorium Name, Host Name, Reservation Name).
  3. Apply status filter (ALL, Completed, In Use, or Canceled).
  4. Apply date filter (1M / 3M / 6M / 1Y / Custom).
  5. Verify list shows reservations matching all applied filters.
  6. Clear search and verify status and date filters still apply.
  7. Clear status filter and verify search and date filters still apply.
  8. Clear date filter and verify search and status filters still apply.
- **Expected Result**: All filters work together correctly; list shows reservations matching all applied filters; filters can be combined and cleared independently; list updates correctly when filters are cleared.
- **Status**: pending
- **Notes**: Verify filters can be combined and cleared independently; verify list updates immediately when filters are changed.

---

