# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1Y4mfEplnI` | [New Incentives CEA supplemental information [June 2021] (public)](https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s) | Notes (6), Probability of death (121), Vaccine efficacy data (93), Vaccine efficacy in older age g (95), Baseline vaccination coverage (135), Deaths before vaccine administe (121), Adjustment for vaccines with mu (99). Links: gid 139563792 is "Deaths before vaccine administe" | Main!C19, Main!C56, Main!C59 |
