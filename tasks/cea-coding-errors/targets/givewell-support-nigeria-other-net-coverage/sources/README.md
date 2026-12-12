# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1-wDxFjmnX` | [GW's analysis of ITN usage following mass campaigns, December 2024](https://docs.google.com/spreadsheets/d/1-wDxFjmnXUlo8qdx7PAFvJ5ucr0h4c_2uIDBdgumZkQ) | Aggregated estimates (501), GW summary of DHSMISMICS data (736), DHSMIS data (3673), MICS data (361), AMF PDMs (220), Self-report adjustment (36), AMF monitoring data (AMF spread (1107), AMF monitoring data (copied fro (2104). Links: gid 227855614 is "Aggregated estimates" | Calculations!D12 |
