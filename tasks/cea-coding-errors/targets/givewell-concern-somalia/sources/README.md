# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `12Wv5Ti2HE` | [BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon (June 2025) (public)](https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8) | Population level BOTEC (114), People treated BOTEC (115), Consultation type BOTEC (188), Simple CEA for CA (82), Development effects estimate (100), Number treated estimate (230), Number treated sense check w hi (229), Sense checks % CE consutaltions (77), Data (671). Links: gid 2139838269 is "Consultation type BOTEC" | Non-CMAM benefits!C19, Non-CMAM benefits!C20, Non-CMAM benefits!C21, Non-CMAM benefits!C22, Non-CMAM benefits!C23, Non-CMAM benefits!C24 and 6 more |
| `1HRBArys6b` | [GiveWell, Ratio of untreated SAM mortality to all-cause mortality, 2025 (public)](https://docs.google.com/spreadsheets/d/1HRBArys6bLssifPM26yjSTPdTVoAN9JL1fC5xeIA0kw) | Sheet1 (116) | Simple CEA!B17 |
| `1tytvmV_32` | [2022 GiveWell cost-effectiveness analysis — version 5 (public)](https://docs.google.com/spreadsheets/d/1tytvmV_32H8XGGRJlUzRDTKTHrdevPIYmb_uc6aLeas) | Start here (37), Moral weights and discount rate (125), AMF (1159), GiveDirectly (124), Deworm the World (1083), END Fund (719), SCI Foundation (1890), Sightsavers (2859), Malaria Consortium (1381), Helen Keller International (3835), New Incentives (547), Value of counterfactual spendin (119), Supplemental intervention-level (1060). Links: gid 1070538669 is "Helen Keller International", gid 1158468609 is "Value of counterfactual spendin", gid 1176773164 is "New Incentives", gid 791021775 is "Malaria Consortium" | Leverage and funging!A34, Leverage and funging!A36, Supplemental adjustments!A24, Supplemental adjustments!A25, Supplemental adjustments!A26, Supplemental adjustments!A27 |

Not included:

- https://docs.google.com/spreadsheets/d/1GnD-zVEFIXOug_h_cTXZC7LQZza-CKHc: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1aU0_OjAiqK0ZGy5n31FCLYarNYBlN0W5lymdCBm-kUs: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1nG7HlLstKYaWxoMNreugngQrQ9RPnX0g: could not be downloaded (HTTP Error 401: Unauthorized)
