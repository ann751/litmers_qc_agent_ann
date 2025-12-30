# Reservation Status Test Cases

← [Back to Test Cases Index](../testcases.md)

---

## Module: Reservation Status
- **Path**: https://www.jpdali.com/host/reservations
- **Total Cases**: 14

---

## TC-H051: Reservation Status page loads with reservation list
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Verify reservation list is displayed.
  3. Verify reservation cards are displayed.
  4. Verify each card includes required information.
- **Expected Result**: Reservation Status page loads; reservation list displayed; reservation cards shown with all required information; list loads correctly.
- **Status**: pending
- **Notes**: Verify page loads correctly. Verify data displays correctly.

---

## TC-H052: Reservation Status - Filter by status (All, Reserved, Completed, Canceled)
- **Priority**: P1
- **Category**: Filter
- **Preconditions**: Host logged in; crematorium registered and approved; reservations with different statuses exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Select status filter "All".
  3. Verify all reservations are displayed.
  4. Select status filter "Reserved".
  5. Verify only Reserved reservations are displayed.
  6. Select status filter "Completed".
  7. Verify only Completed reservations are displayed.
  8. Select status filter "Canceled".
  9. Verify only Canceled reservations are displayed.
- **Expected Result**: Status filter works correctly; list filtered by selected status; only matching reservations displayed; filter updates list immediately.
- **Status**: pending
- **Notes**: Verify filtering works correctly. Verify all status options work.

---

## TC-H051: Reservation Status - Filter by date range
- **Priority**: P1
- **Category**: Filter
- **Preconditions**: Host logged in; crematorium registered and approved; reservations with different creation dates exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Select date range filter "Last 1 Month".
  3. Verify only reservations from last month are displayed.
  4. Select date range filter "Last 3 Months".
  5. Verify only reservations from last 3 months are displayed.
  6. Select date range filter "Last 6 Months".
  7. Verify only reservations from last 6 months are displayed.
  8. Select date range filter "Last 1 Year".
  9. Verify only reservations from last year are displayed.
- **Expected Result**: Date range filter works correctly; list filtered by selected date range; date range applies to reservation creation date; filter updates list immediately.
- **Status**: pending
- **Notes**: Verify date range calculation is correct. Verify filter applies to creation date.

---

## TC-H052: Reservation Status - Filter by hình thức (Form/Type)
- **Priority**: P1
- **Category**: Filter
- **Preconditions**: Host logged in; crematorium registered and approved; reservations with different forms/types exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Select hình thức (Form/Type) filter option.
  3. Verify list filtered correctly by selected form/type.
  4. Change to different form/type filter.
  5. Verify list updates correctly.
- **Expected Result**: Hình thức filter works correctly; list filtered by selected form/type; only matching reservations displayed; filter updates list immediately.
- **Status**: pending
- **Notes**: Verify hình thức filter options work correctly. Verify filtering logic.

---

## TC-H052A: Reservation Status - Filter by sự sở hữu (Ownership)
- **Priority**: P1
- **Category**: Filter
- **Preconditions**: Host logged in; crematorium registered and approved; reservations with different ownership types exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Select sự sở hữu (Ownership) filter option.
  3. Verify list filtered correctly by selected ownership type.
  4. Change to different ownership filter.
  5. Verify list updates correctly.
- **Expected Result**: Sự sở hữu filter works correctly; list filtered by selected ownership type; only matching reservations displayed; filter updates list immediately.
- **Status**: pending
- **Notes**: Verify sự sở hữu filter options work correctly. Verify filtering logic.

---

## TC-H052B: Reservation Status - Combined filters (status + date range + hình thức + sự sở hữu)
- **Priority**: P1
- **Category**: Filter
- **Preconditions**: Host logged in; crematorium registered and approved; reservations with different statuses, dates, forms, and ownership exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Select status filter "Completed".
  3. Select date range filter "Last 1 Month".
  4. Select hình thức filter.
  5. Select sự sở hữu filter.
  6. Verify list shows only reservations matching all selected filters.
  7. Change one filter.
  8. Verify list updates correctly.
- **Expected Result**: Combined filters work correctly; list filtered by all selected filters (status, date range, hình thức, sự sở hữu); filters work together; list updates when any filter changes.
- **Status**: pending
- **Notes**: Verify all filters work together correctly. Verify combined filtering logic.

---

## TC-H051: Reservation card displays all required information
- **Priority**: P1
- **Category**: Data
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservation-status`.
  2. Verify reservation card displays:
     - **Crematorium Detail**: Status, Submitted Date (timestamp), Thumbnail image, Crematorium name, Furnace type + Furnace option, Address
     - **User (Reserver) Information**: User name, User age + gender, User phone (reservation phone)
     - **Reservation Date & Time**: Format `{YYYY.MM.DD (Day)} {HH:MM ~ HH:MM}`
     - **Price**: Total price, formatted
     - **Deceased Information**: Name, Age + gender, CardID (Resident ID), Số giấy chứng tử (Death certificate number), Ghi chú (Notes)
  3. Click on a reservation card to open Detail Page.
  4. Verify Detail Page displays all information in correct order:
     - Crematorium Detail section first
     - Furnace type/option (e.g., "Service 3") displayed above Crematorium name (e.g., "Crematorium Flower")
     - User (Reserver) Information section
     - Reservation Date & Time
     - Price
     - **Deceased Information section displayed below User (Reserver) Information**
  5. Verify all information is accurate.
- **Expected Result**: Reservation card displays all required information correctly; Detail Page shows full information with correct field order; information matches actual reservation data; format follows specified format; all fields are visible.
- **Status**: failed
- **Notes**: Verify data accuracy. Verify formatting matches requirements. Verify all new fields are displayed. Note: Detail Page field order may differ from card display (Furnace type/option above Crematorium name).

---

## TC-H052: Reservation Status - Sorting by date/time descending
- **Priority**: P1
- **Category**: Data
- **Preconditions**: Host logged in; crematorium registered and approved; multiple reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Verify reservations are sorted by reservation date/time descending (newest first).
  3. Verify sorting is correct.
  4. Verify list order matches date/time order.
- **Expected Result**: Reservations sorted by reservation date/time descending; newest reservations appear first; sorting is correct; list order matches expected order.
- **Status**: pending
- **Notes**: Verify sorting logic works correctly. Verify order is descending.

---

## TC-H051: Reservation card navigation to detail page
- **Priority**: P1
- **Category**: Navigation
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Click on a reservation card (tapping anywhere on card).
  3. Verify navigates to Reservation Detail Page.
  4. Verify detail page displays complete reservation information:
     - Crematorium Detail (Status, Submitted Date, Thumbnail, Name, Furnace, Address)
     - User Information (Name, Age, Gender, Phone)
     - Reservation Date & Time
     - Price
     - Deceased Information (Name, Age, Gender, CardID, Death certificate number, Notes)
  5. Verify host cannot modify any information on detail page.
- **Expected Result**: Tapping reservation card navigates to Reservation Detail Page; detail page displays complete information; host cannot modify reservation information; navigation works correctly.
- **Status**: pending
- **Notes**: Verify navigation works correctly. Verify detail page displays all information. Verify read-only access for host.

---

## TC-H052: Reservation Status - Host cannot cancel reservations
- **Priority**: P1
- **Category**: Restrictions
- **Preconditions**: Host logged in; crematorium registered and approved; reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Verify no Cancel button is displayed on reservation cards.
  3. Navigate to Reservation Detail Page.
  4. Verify no Cancel button is displayed.
  5. Verify note is displayed: "For cancellation requests, please contact the admin."
- **Expected Result**: Host cannot cancel reservations; no Cancel button displayed; note displayed instructing to contact admin; cancellation is admin-only action.
- **Status**: pending
- **Notes**: Verify cancellation is not available to hosts. Verify note is displayed.

---

## TC-H051: Reservation Status - Only shows host's crematorium reservations
- **Priority**: P1
- **Category**: Data
- **Preconditions**: Host logged in; host has crematorium(s) registered and approved; reservations exist for different crematoriums.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Verify only reservations for host's crematorium(s) are displayed.
  3. Verify no reservations from other hosts' crematoriums are shown.
  4. If host has multiple crematoriums, verify all crematoriums' reservations are shown.
  5. Verify reservation data only includes crematoriums owned by the logged-in host.
- **Expected Result**: Only reservations for host's crematorium(s) are displayed; no reservations from other crematoriums shown; reservation data only includes crematoriums owned by logged-in host; data filtering works correctly.
- **Status**: pending
- **Notes**: Verify data filtering works correctly. Verify only host's data is shown. Verify ownership-based filtering.

---

## TC-H052: Reservation Status - Empty state when no reservations
- **Priority**: P2
- **Category**: UI/UX
- **Preconditions**: Host logged in; crematorium registered and approved; no reservations exist OR filters result in no matches.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. If no reservations exist, verify empty state is displayed with appropriate message.
  3. Apply filters (status, date range, hình thức, sự sở hữu) that result in no matches.
  4. Verify empty state is displayed.
  5. Verify appropriate empty-state message is shown.
- **Expected Result**: Empty state displayed when no reservations exist; empty state displayed when filters result in no matches; appropriate empty-state message shown for all filter scenarios.
- **Status**: pending
- **Notes**: Verify empty state works correctly. Verify message is appropriate. Verify empty state appears for all filter combinations that result in no data.

---

## TC-H051: Reservation Status - Sorting by reservation date/time descending
- **Priority**: P1
- **Category**: Data
- **Preconditions**: Host logged in; crematorium registered and approved; multiple reservations exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Verify reservations are sorted by reservation date/time descending (newest first).
  3. Verify sorting is based on reservation date/time, not creation date.
  4. Verify list order matches date/time order.
- **Expected Result**: Reservations sorted by reservation date/time descending; newest reservations appear first; sorting is based on reservation date/time; list order matches expected order.
- **Status**: pending
- **Notes**: Verify sorting logic works correctly. Verify order is descending. Verify sorting uses reservation date/time, not created_at.

---

## TC-H052: Reservation Status - Date range filter applies to creation date
- **Priority**: P1
- **Category**: Filter
- **Preconditions**: Host logged in; crematorium registered and approved; reservations with different creation dates exist.
- **Test Steps**:
  1. Navigate to `https://www.jpdali.com/host/reservations`.
  2. Select date range filter "Last 1 Month".
  3. Verify only reservations created (created_at) within last month are displayed.
  4. Verify date range filter applies to reservation creation date, not reservation date/time.
  5. Test with different date ranges.
- **Expected Result**: Date range filter applies to reservation creation date (created_at); filter correctly shows reservations created within selected date range; filter does not use reservation date/time for filtering.
- **Status**: pending
- **Notes**: Verify date range filter uses created_at field. Verify filter logic is correct.

---

