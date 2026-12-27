# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1AVbQ4uV18` | [AfH CEA](https://docs.google.com/spreadsheets/d/1AVbQ4uV18A8DbFQACCI6vkqWBNYlKWpIIMyZDzKLkcM) | Main CEA (164), Output of BA (32), Subjective CEA inputs (68), Discounting Bayesian update (52), Bayesian update (36), Hyperparameters of prior (81), Hyperparameters of prior Method (131), Sheet12 (60), Total discount calculations (53). Links: gid 511184847 is "Main CEA" | CEA European Medicines Agency a!E30, CEA US, Canada, Israel approval!E31 |
| `1zLmPuddUm` | [2019 GiveWell Cost-Effectiveness Analysis — Version 6 (public)](https://docs.google.com/spreadsheets/d/1zLmPuddUmKsy3v55AfG_e1Quk-ngDdNzW-FDx0T-Y94) | Notes (45), User inputs (114), Moral weights (79), Results (148), Bednets (1515), Cash (122), Deworming - DtW (2268), Deworming - END (884), Deworming - SCI (1345), Deworming - SS (1563), SMC (1175), VAS (1060), Counterfactual non-philanthropi (81), InclusionExclusion (748), Sources (128), Helper sheet (42) | CEA European Medicines Agency a!E37, CEA US, Canada, Israel approval!E37 |

Not included:

- https://docs.google.com/spreadsheets/d/1wRdWOx61k0hk26mAPWvrQKWGk_aDi3V_9OaEPLWS7HA: could not be downloaded (HTTP Error 401: Unauthorized)
