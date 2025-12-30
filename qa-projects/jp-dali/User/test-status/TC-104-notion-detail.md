# [TC-104] Click Complete button navigates to Reservation Complete page

## Bug Description

Cannot complete reservation because time slot is already booked. Error message displayed but navigation to Reservation Complete page cannot be tested.

## Issue

When clicking "Hoàn tất" (Complete) button on Deceased Information Input page after filling all required fields, system displays error message "Khung giờ này đã có người đặt" (This time slot has been booked). Cannot test navigation to Reservation Complete page without available time slot.

## Steps to Reproduce

1. Navigate to Crematorium Detail page
2. Select furnace type (Service 1)
3. Select date (22/12/2025)
4. Select start time (12:00)
5. Select end time (14:00)
6. Click "Đặt chỗ" (Reserve) button
7. Navigate to Deceased Information Input page
8. Fill all required fields:
   - Name: "Test Name"
   - ID: "1234567890123"
   - Gender: "Nam"
9. Fill optional fields (if desired)
10. Click "Hoàn tất" (Complete) button

## Expected Result

- User is navigated to Reservation Complete page
- Form data is saved
- Reservation is created
- Navigation is smooth

## Actual Result

- Error message displayed: "Khung giờ này đã có người đặt"
- User remains on Deceased Information Input page
- Navigation to Reservation Complete page cannot be tested
- Time slot 12:00-14:00 on 22/12/2025 for Service 1 is already booked

## Test Case Info

- **Test Case ID**: TC-104
- **Priority**: P0
- **Category**: Navigation
- **Module**: Deceased Information Input
- **Failed At**: https://www.jpdali.com/app/booking/customer-info
- **Error**: Time slot already booked - cannot complete reservation

## Notes

Need to select different time slot or date to test this functionality. The error message indicates that the time slot validation is working correctly, but we cannot verify the navigation flow without an available time slot.

## Recommendation

1. Test with a different time slot that is available
2. Test with a different date
3. Verify that error message is displayed correctly when time slot is booked
4. Verify navigation works when time slot is available

