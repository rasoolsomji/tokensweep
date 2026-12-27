# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1oc9suw-lb` | [[PUBLIC] YLL Calculation](https://docs.google.com/spreadsheets/d/1oc9suw-lbptAKofLHypgk6sUvp3IdXii76digJXHBU8) | Inputs (50), YLL per death (185), Sheet4 (29), Sheet2 (1), UN Population Prospects E(x) (6170). Links: gid 835635433 is "YLL per death" | Assumptions & Guidance!A51 |
| `1uUsn9jXnr` | [Facility-based MNH BOTEC (public)](https://docs.google.com/spreadsheets/d/1uUsn9jXnrq2XP0u40mIHo41KCtlo06uo49_apW4L14k) | Summary (282), CEA (892), Effect size (59), Randomized Studies (150), Supplementary (377), RFMF (753), Source_data (11506), RFMF_Source_data (5925), Backup of BOTEC (366), Cost studies (5). Links: gid 471914976 is "CEA" | Effects!C14, Effects!C15, Effects!C16, Effects!C32, Effects!C33, Effects!C34 |

Not included:

- https://docs.google.com/spreadsheets/d/14Bj3SJVXxzQWVZ2mw9buNOQ: could not be downloaded (HTTP Error 404: Not Found)
- https://docs.google.com/spreadsheets/d/14Bj3SJVXxzQWVZ2mw9buNOQ0oZEiNfUUa6-q2yCqWYs: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1WRBgRFKxYHiPBad_VDSB1Nsg9YNFfBljqMFBjbLy0Uw: could not be downloaded (HTTP Error 401: Unauthorized)
