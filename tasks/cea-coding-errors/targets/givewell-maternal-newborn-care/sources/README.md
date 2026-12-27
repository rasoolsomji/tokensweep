# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1B1fODKVbn` | [2021 GiveWell cost-effectiveness analysis — version 3](https://docs.google.com/spreadsheets/d/1B1fODKVbnGP4fejsZCVNvBm5zvI1jC7DhkaJpFk6zfo) | Start here (37), Moral weights and discount rate (125), AMF (794), GiveDirectly (124), Deworm the World (966), END Fund (725), SCI Foundation (1890), Sightsavers (1989), Malaria Consortium (862), Helen Keller International (1643), New Incentives (557), Counterfactual non-philanthropi (89), Adjustments for excluded effect (1071). Links: gid 1680005064 is "GiveDirectly" | CEA!A120, CEA!A80 |
| `1Kq6iHSQFr` | [2022 GiveWell cost-effectiveness analysis — version 4](https://docs.google.com/spreadsheets/d/1Kq6iHSQFr3eRz1p9KclHuJTQiaJYkpViOyneSd9KCJc) | Start here (37), Moral weights and discount rate (125), AMF (1034), GiveDirectly (124), Deworm the World (1083), END Fund (719), SCI Foundation (1890), Sightsavers (2859), Malaria Consortium (1381), Helen Keller International (1623), New Incentives (547), Value of counterfactual spendin (119), Supplemental intervention-level (1060). Links: gid 1158468609 is "Value of counterfactual spendin" | Supplementary!A62, Supplementary!A63 |
| `1yWneQFeOr` | https://docs.google.com/spreadsheets/d/1yWneQFeOr6uFPa5242u1MrJOUURNpX1WslQcWr-bjXM | Estimate (359) | Supplementary!A67 |
| `1zlHPdWDUP` | [Facility-based MNH Evidence Review (public)](https://docs.google.com/spreadsheets/d/1zlHPdWDUP9F3UYrU03bkQLoI_4BvnomcyQ02OrMohbw) | Randomized studies (329), Weighting of evidence (131), (old) Internal validity (72), Internal and external validity (49), Non-experimental studies (96), UNICEF Neonatal Mortality Rate (14064). Links: gid 1936804611 is "Internal and external validity", gid 266591403 is "Weighting of evidence" | CEA!A31, CEA!A33, CEA!A34, CEA!A44, CEA!A47, CEA!A48 and 3 more |

Not included:

- https://docs.google.com/spreadsheets/d/1MSQh6JpTp7ycKYkY_e7NxZdHLOdRblAX: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1bmmBhyVDeUJPKc6PRj1WztoCu_717yZYwbaB7RUo-2g: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1iYEiZfFRO591Ah3zlbAQu3KJfPUwmWlNzbeLXSsrDOs: could not be downloaded (HTTP Error 410: Gone)
- https://docs.google.com/spreadsheets/d/1ubn8nt4jvfGzYTY_Qv7s04K-zavOL71uDfh_xj3SUCc: could not be downloaded (HTTP Error 401: Unauthorized)
