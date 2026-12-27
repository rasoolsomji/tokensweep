# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1CyRG_r3ZK` | [GiveWell, Ceiling analysis for untreated malnourished children mortality ratios (ALIMA combined protocol, Niger and Nigeria) (public)](https://docs.google.com/spreadsheets/d/1CyRG_r3ZKQXDI8qsgVq6huCpcwmH8ggj3Qtqag-NHnw) | MR ceiling analysis_simple (39), MR ceiling analysis (combined p (142), MR ceiling analysis (standard p (139), Incidence correction factor (IC (52), Effect size sense check (combin (40). Links: gid 1434025425 is "MR ceiling analysis (combined p", gid 448423869 is "Effect size sense check (combin" | Main CEA!A6 |
| `1ZWoQhJwsS` | https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4 | Main calcs (240), Inputs (165). Links: gid 1266854728 is "Main calcs" | Leverage and funging!A105, Main CEA!A98 |
| `1tytvmV_32` | [2022 GiveWell cost-effectiveness analysis — version 5 (public)](https://docs.google.com/spreadsheets/d/1tytvmV_32H8XGGRJlUzRDTKTHrdevPIYmb_uc6aLeas) | Start here (37), Moral weights and discount rate (125), AMF (1159), GiveDirectly (124), Deworm the World (1083), END Fund (719), SCI Foundation (1890), Sightsavers (2859), Malaria Consortium (1381), Helen Keller International (3835), New Incentives (547), Value of counterfactual spendin (119), Supplemental intervention-level (1060). Links: gid 1070538669 is "Helen Keller International", gid 1158468609 is "Value of counterfactual spendin", gid 1176773164 is "New Incentives", gid 791021775 is "Malaria Consortium" | Excluded effects!A15, Excluded effects!A3, Excluded effects!A4, Excluded effects!A5, Excluded effects!A6, Excluded effects!A9 and 7 more |

Not included:

- https://docs.google.com/spreadsheets/d/13sBFRE4iNtlZrlK9Y7VWgQnf5wcSrmwmtLC1iSr3vx4: could not be downloaded (HTTP Error 401: Unauthorized)
