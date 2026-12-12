# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `10JFJaWnFA` | [2023 GiveWell cost-effectiveness analysis — version 2 (public)](https://docs.google.com/spreadsheets/d/10JFJaWnFAEKmsv5XjXqGqEoMUx0eM7x3WYwu_vC7FRw) | Start here (37), Moral weights and discount rate (125), AMF (1159), GiveDirectly (124), Deworm the World (1897), END Fund (719), Unlimit Health (1890), Sightsavers (2972), Malaria Consortium (2389), Helen Keller International (3835), New Incentives (5202), Value of counterfactual spendin (123), Supplemental intervention-level (1060). Links: gid 1364064522 is "AMF" | NetsIRS!A36 |
| `1BmFwVYeGM` | [2020 GiveWell cost-effectiveness analysis — version 1](https://docs.google.com/spreadsheets/d/1BmFwVYeGMkpys6hG0tnfHyq__ZFZf-bmXYLSHODGpLY) | Notes (43), User inputs (114), Moral weights (79), Results (66), AMF (1560), GiveDirectly (129), Deworm the World (2485), END Fund (975), SCI Foundation (1454), Sightsavers (1677), Malaria Consortium (1194), HKI (1231), Counterfactual non-philanthropi (81), InclusionExclusion (821), Helper sheet (36). Links: gid 1364064522 is "AMF" | NetsIRS!A35 |
| `1rv0Dxr5E_` | [Comparisons of Net Delivery Costs from Eisele et al. 2012](https://docs.google.com/spreadsheets/d/1rv0Dxr5E_mx9IhkW542qRyfHne-4Gc190N4vt9E5y0I) | Sheet1 (220). Links: gid 0 is "Sheet1" | NetsIRS!A33 |

Not included:

- https://docs.google.com/spreadsheets/d/1bmmBhyVDeUJPKc6PRj1WztoCu_717yZYwbaB7RUo-2g: could not be downloaded (HTTP Error 401: Unauthorized)
