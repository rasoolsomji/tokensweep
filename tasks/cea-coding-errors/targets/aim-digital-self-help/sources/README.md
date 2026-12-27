# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1oc9suw-lb` | [[PUBLIC] YLL Calculation](https://docs.google.com/spreadsheets/d/1oc9suw-lbptAKofLHypgk6sUvp3IdXii76digJXHBU8) | Inputs (50), YLL per death (185), Sheet4 (29), Sheet2 (1), UN Population Prospects E(x) (6170). Links: gid 835635433 is "YLL per death" | Assumptions & Guidance!A25 |

Not included:

- https://docs.google.com/spreadsheets/d/14vDWBorsdnsJPWA4mplhTNdCNkfgw9uI0knWp6sPQzk: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1_q1jrOiOSs6BNohV5wq5wFrBor1NSkv19AuvV69lPtI: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1yRZFC5D77s3HRJOrsBs1lIwJhNl1_G3PoC2O1mHF2Tc: could not be downloaded (HTTP Error 401: Unauthorized)
- Kaya Guides' public cost-effectiveness analysis: left out, because it holds data on single study participants.
