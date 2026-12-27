# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1W-_XtJPo2` | https://docs.google.com/spreadsheets/d/1W-_XtJPo2OYKyCdJ2Iyih_n2nCcQC5WSpEKNzfC2cwo | Overall (35), BOTECs >> (0), NetsIRS (95), SMC (45), CM (50), HIV (38), TB (34), Burden >> (0), Calcs (943), ByCountry (2428), GBD data (6115) | LeverageFunging!E49 |
| `1o0l0xucYB` | https://docs.google.com/spreadsheets/d/1o0l0xucYBa8rjVKwDHh_K5PZTN6GeoenaKz77bTMXa4 | Main (41). Links: gid 1110574950 is "Main" | Simple CEA!A17 |
| `1xdNZCpzI7` | [GiveWell, Simple CEA/BOTEC of CHAI TSUs, April 2025 [public]](https://docs.google.com/spreadsheets/d/1xdNZCpzI7-w7uoeJT7GTtY6oDpnPjkOKuaSxif_56qM) | BOTEC (291). Links: gid 1581874280 is "BOTEC" | LeverageFunging!K48 |
| `1zl2r2tHhz` | https://docs.google.com/spreadsheets/d/1zl2r2tHhzkWBSTZJwfinBWaEBnfBn5EsKAIK_gsDMmg | Value of counterfactual spendin (132). Links: gid 399484065 is "Value of counterfactual spendin" | LeverageFunging!E48, LeverageFunging!K48 |
