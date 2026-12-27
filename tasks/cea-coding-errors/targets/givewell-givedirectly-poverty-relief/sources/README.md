# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `18ROI6dRdK` | [2023 GiveWell cost-effectiveness analysis – version 4 (public)](https://docs.google.com/spreadsheets/d/18ROI6dRdKsNfXg5gIyBa1_7eYOjowfbw5n65zkrLnvc) | Start here (35), Moral weights and discount rate (125), AMF (1197), GiveDirectly (124), Deworm the World (1897), Unlimit Health (1890), Sightsavers (5736), Malaria Consortium (2389), Helen Keller International (3993), New Incentives (8795), Value of counterfactual spendin (127), Supplemental intervention-level (1048). Links: gid 1362437801 is "Moral weights and discount rate", gid 1680005064 is "GiveDirectly" | New CEA!A20, New CEA!A28, New CEA!A52 |
