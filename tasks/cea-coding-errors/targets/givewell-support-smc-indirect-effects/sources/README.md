# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `11uH8PyYaz` | [GiveWell SMC cost per treatment estimate [2017]](https://docs.google.com/spreadsheets/d/11uH8PyYazAs4Jw4OKO3vGrf_GPfgyCNU8uW-zmG6OTU) | Main (115), 2015 ACCESS-SMC costs (452), 2016 ACCESS-SMC costs (505), Research costs (105), Other cost estimates (122), Coverage (404), Adherence (182). Links: gid 1104629736 is "Coverage" | Population treated!L21, Population treated!L22, Population treated!L23, Population treated!L24, Population treated!L25, Population treated!L26 and 3 more |
