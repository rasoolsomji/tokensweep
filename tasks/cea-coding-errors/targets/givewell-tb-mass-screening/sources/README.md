# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1GgT3Ro61l` | [Cost of illness averted model for malaria treatment (public)](https://docs.google.com/spreadsheets/d/1GgT3Ro61lNU54_JuJnLFHVpUdC3sjetOHUB8cd5_Hz0) | Malaria full model (811), Malaria simple model (297), Cost estimates from IHME (274), IHME malaria burden data (137). Links: gid 1897365444 is "Malaria simple model" | CEA!A49 |
| `1otZFJSMM8` | [2023 GiveWell cost-effectiveness analysis — version 3 (public)](https://docs.google.com/spreadsheets/d/1otZFJSMM8yH5R6DkBIYmlsWy5T7VHsX_E7wDF7HSLaM) | Start here (35), Moral weights and discount rate (125), AMF (1197), GiveDirectly (124), Deworm the World (1897), Unlimit Health (1890), Sightsavers (5736), Malaria Consortium (2389), Helen Keller International (3993), New Incentives (5202), Value of counterfactual spendin (127), Supplemental intervention-level (1060). Links: gid 1176773164 is "New Incentives", gid 1680005064 is "GiveDirectly", gid 791021775 is "Malaria Consortium" | CEA!A57, Simple CEA!C12 |
| `1tytvmV_32` | [2022 GiveWell cost-effectiveness analysis — version 5 (public)](https://docs.google.com/spreadsheets/d/1tytvmV_32H8XGGRJlUzRDTKTHrdevPIYmb_uc6aLeas) | Start here (37), Moral weights and discount rate (125), AMF (1159), GiveDirectly (124), Deworm the World (1083), END Fund (719), SCI Foundation (1890), Sightsavers (2859), Malaria Consortium (1381), Helen Keller International (3835), New Incentives (547), Value of counterfactual spendin (119), Supplemental intervention-level (1060). Links: gid 1070538669 is "Helen Keller International", gid 1158468609 is "Value of counterfactual spendin", gid 1176773164 is "New Incentives", gid 791021775 is "Malaria Consortium", gid 1362437801 is "Moral weights and discount rate", gid 1680005064 is "GiveDirectly", gid 472531943 is "Deworm the World" | CEA_RCT_superceded!A77, CEA_superceded!A179 |

Not included:

- https://docs.google.com/spreadsheets/d/1YiZmHQb-JsDIDJF_tKKVte2x5NOL0CGUTndJNoB0iHo: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1bmmBhyVDeUJPKc6PRj1WztoCu_717yZYwbaB7RUo-2g: could not be downloaded (HTTP Error 401: Unauthorized)
