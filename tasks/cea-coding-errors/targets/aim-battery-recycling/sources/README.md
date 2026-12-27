# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `15h60n8jDS` | [Fortify Health iron fortification CEA [December 2021] (public)](https://docs.google.com/spreadsheets/d/15h60n8jDSQMFpmA_y4ilYOUE0mP-C9SRosEMHuWDnug) | FH (India) Iron fortification (173), Annual cost per person (53), Counterfactual (612), InclusionExclusion (95). Links: gid 121288328 is "Annual cost per person", gid 154585324 is "FH (India) Iron fortification" | Main model!E79, Top Down - BLL!F15, Top Down - BLL!H15 |
| `1x0BchpoMp` | [Pure Earth BOTEC (public)](https://docs.google.com/spreadsheets/d/1x0BchpoMphvAqSe71hJqM2gBByeRIf2oaz3WGVrVdow) | Pure Earth BOTEC (Simple) (80), Pure earth BOTEC (more detailed (333), Pure Earth budget (334), US BLLs historical (131), Mortality BOTEC (979), IHME live births forecast (9868). Links: gid 109713399 is "Pure Earth BOTEC (Simple)" |  Top Down - GBD!B47 |

Not included:

- https://docs.google.com/spreadsheets/d/15pBoqao1aC7r8xlFjMmvVFL_tGGScH8iJGtiM2O0S3A: could not be downloaded (HTTP Error 401: Unauthorized)
