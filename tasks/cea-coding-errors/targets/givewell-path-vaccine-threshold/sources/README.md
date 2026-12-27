# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `112uuyYt6Q` | https://docs.google.com/spreadsheets/d/112uuyYt6QLRZuJojwz6fHv4JQ-GHNeIpiT-SauY3kmM | Sheet1 (306). Links: gid 0 is "Sheet1" | Inputs!E64, Inputs!P64 |
| `1EPmGcfoi3` | https://docs.google.com/spreadsheets/d/1EPmGcfoi3IRzp6poF5soJwn4ZNyoa23fVCQCfDPHo18 | Child mortality meta-analysis (71), GBD data for child mortality me (1453), Mortality rate calculations (121), Nigeria state-level mortality r (718), Declines in malaria mortality a (23), GBD 2019 mortality (970), GBD 2019 Nigeria state-level da (34111), GBD 2019 population (325) | Inputs!E48 |
| `1GAcGQSyBQ` | https://docs.google.com/spreadsheets/d/1GAcGQSyBQxcB6oGJFGGWCYqwY-jW7oahJJK-cTZOkMc | GiveWells moral weights and dis (108), Comparison to conventional valu (134). Links: gid 1087538420 is "GiveWells moral weights and dis" | Inputs!P62, Inputs!P69, Inputs!P70, Inputs!P71, Key!E64 |
| `1W-_XtJPo2` | https://docs.google.com/spreadsheets/d/1W-_XtJPo2OYKyCdJ2Iyih_n2nCcQC5WSpEKNzfC2cwo | Overall (35), BOTECs >> (0), NetsIRS (95), SMC (45), CM (50), HIV (38), TB (34), Burden >> (0), Calcs (943), ByCountry (2428), GBD data (6115). Links: gid 0 is "Overall" | Inputs!P112, Key!E67 |
| `1YgMgML21R` | https://docs.google.com/spreadsheets/d/1YgMgML21RLKFHb0QlHphR-KwfJiukMdlIJ7Oub_TyQE | Key (39), Deworming (125), Immunizations (159), ITNs (127), SMC (127), Cash (59), VAS (104) | Inputs!P100, Inputs!P101, Inputs!P94, Inputs!P95, Inputs!P96, Inputs!P97 and 3 more |
| `1ZWoQhJwsS` | https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4 | Main calcs (240), Inputs (165). Links: gid 1266854728 is "Main calcs" | Inputs!P76 |
| `1fS2wwpvNK` | [MVIP costs / coverage calcs [January 2025] (public)](https://docs.google.com/spreadsheets/d/1fS2wwpvNKrmSsO0Z4EgIO_oJX8bnozODXKYBk-Tt1S8) | Government introductiondelivery (27), Source Cost of malaria vaccinat (88), Dose 34 dropoff (60) | Inputs!P12, Inputs!P13 |
| `1lWE_IQzlX` | https://docs.google.com/spreadsheets/d/1lWE_IQzlX8QfAeUgK1OpcHTxJ7H6uOxRciSK215k9sI | Relative effect size (16), Population treated (135) | Inputs!E53 |
| `1qD5vdD2rO` | [Gavi Co-financing [January 2025] (public)](https://docs.google.com/spreadsheets/d/1qD5vdD2rOpJn2KGUVvFv7_rkHao3TtP-xt8J26zM0N4) | Sheet1 (22) | Inputs!P14, Inputs!P15 |
| `1y0xZlu9CF` | https://docs.google.com/spreadsheets/d/1y0xZlu9CFNOgDSlARiXAByw3lyjl4gexGISLn_Df7eA | Relative effect size (18), Population treated (135) | Inputs!P53 |
| `1zeVV1nDmM` | https://docs.google.com/spreadsheets/d/1zeVV1nDmM6CnvPK36fRGpujYxIMvPJUHruHwNA_KnXQ | Main calcs (115), Age profile summary (75), IHME malaria age profile data (805), Historical population (18), Bleakley OLS vs. IV results com (38) | Inputs!E60, Inputs!P60 |
| `1zl2r2tHhz` | https://docs.google.com/spreadsheets/d/1zl2r2tHhzkWBSTZJwfinBWaEBnfBn5EsKAIK_gsDMmg | Value of counterfactual spendin (132) | Inputs!P111, Inputs!P113, Key!E66 |

Not included:

- https://docs.google.com/spreadsheets/d/1ru1SNtgj0D9-vLAHEdTM27GEq_P17ySzG-aTxKD6Fzg: could not be downloaded (HTTP Error 401: Unauthorized)
