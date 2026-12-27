# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1lTX-qNY1c` | [2022 GiveWell cost-effectiveness analysis — version 3](https://docs.google.com/spreadsheets/d/1lTX-qNY1cSo-L3yZCNzMbzIM1kqWC1vSEhbyFAYr6E0) | Start here (37), Moral weights and discount rate (125), AMF (1034), GiveDirectly (124), Deworm the World (1083), END Fund (719), SCI Foundation (1890), Sightsavers (2859), Malaria Consortium (1381), Helen Keller International (1623), New Incentives (547), Value of counterfactual spendin (119), Supplemental intervention-level (1060) | Impacts at the country level!C11, Impacts at the country level!C12, Impacts at the country level!C13, Impacts at the country level!C6 |
