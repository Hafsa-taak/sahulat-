# Test cases
"Logic" = verified by an automated script against the real classes (Streamlit stubbed). "UI" = still to be clicked through manually in the running app.

| ID | Scenario | Input | Expected | Actual (logic) | Logic | UI |
|----|----------|-------|----------|----------------|-------|----|
| TC-01 | Valid booking | Plumbing, Gulshan-e-Iqbal, Medium, 2 h, Urgent | HUB01 / 3 km; 2,000 + 150 + 500 = 2,650; unique ID; Pending | Matches; IDs sequential | Pass | ____ |
| TC-02 | Invalid input | Empty description, hours 0, past date, email "abc", phone "123" | Each rejected, nothing saved | All validators reject | Pass | ____ |
| TC-03 | Cancel within 2 h | Pending, Rs. 2,650, 90 min away | Fee Rs. 265, Cancelled, stored | Fee 265 stored | Pass | ____ |
| TC-04 | Duplicate email | Signup with existing email | Duplicate message | Checked in auth.py | n/a | ____ |
| TC-05 | Login | Wrong then correct password | Error then Dashboard; logout clears | Hash check pass/fail correct | Partial | ____ |
| TC-06 | Dashboard stats | 3 Pending, 1 Completed, 1 Cancelled | 5, 3, 1, 1 | Stats function correct | Pass | ____ |
| TC-07 | Hub mapping | All 10 areas | Correct hub/distance/band | All 10 correct | Pass | ____ |
| TC-08 | Complex pricing | Appliance Repair, Complex, 3 h, Korangi | 5,000 | 5,000 | Pass | ____ |
| TC-09 | Unauthorized access | Other user's booking ID | Denied | Denied (get and cancel) | Pass | ____ |
| TC-10 | Double cancel | Cancel cancelled booking | Rejected | Rejected | Pass | ____ |
| TC-11 | Reschedule | Past slot then valid slot | Rejected then updated | As expected | Pass | ____ |
| TC-12 | Corrupted JSON | Break bookings.json | Warning, .bak created, app runs | Backup + default + warning | Pass | ____ |
