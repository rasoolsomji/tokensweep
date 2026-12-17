# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `15IdcKKIn1` | [Helen Keller Intl, Program database annual report, October 2024 (public)](https://docs.google.com/spreadsheets/d/15IdcKKIn1xGxEca9bzJxQ0gxch6lS0__) | Campaign results (8458), Workforce database (690). Links: gid 1385178543 is "Campaign results" | Budgets of other organizations!A44, Supplements delivered!L106, Supplements delivered!L119, Supplements delivered!L144, Supplements delivered!L180, Supplements delivered!L253 and 3 more |
| `17STqrH5qj` | [GiveWell, Helen Keller International cost per supplement, 2024 v1 (public)](https://docs.google.com/spreadsheets/d/17STqrH5qj99kP1UbXEMmuR-cgnhF5TpDqAP_PZ6ldGQ) | Summary (563), Forward-looking adjustment (202 (457), HKI spending (1009), Supplements delivered (1147), Budgets of other organizations (253), Burkina Faso (136), Cameroon (78), Cote dIvoire (78), DRC (78), Guinea (78), Kenya (78), Mali (78), Niger (78), Nigeria (national) (78), Adamawa (78), Akwa-Ibom (78), Benue (78), Ebonyi (78), Ekiti (78), Nasarawa (78), Taraba (78), FCT (Abuja) (78), Inflation adjustment (479). Links: gid 1325491090 is "Summary", gid 174718198 is "Burkina Faso", gid 1561667447 is "Supplements delivered" | Forward-looking adjustment (202!B14, Forward-looking adjustment (202!B24, Forward-looking adjustment (202!B6 |

Not included:

- https://docs.google.com/spreadsheets/d/1OSiAMXFxevDSyCih4ndDLBATcWaZGhYge7Ow2VKb2BA: could not be downloaded (HTTP Error 401: Unauthorized)
