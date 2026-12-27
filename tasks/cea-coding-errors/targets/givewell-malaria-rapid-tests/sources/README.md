# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1GAcGQSyBQ` | https://docs.google.com/spreadsheets/d/1GAcGQSyBQxcB6oGJFGGWCYqwY-jW7oahJJK-cTZOkMc | GiveWells moral weights and dis (108), Comparison to conventional valu (134). Links: gid 1087538420 is "GiveWells moral weights and dis" | Main!D116, Main!D117, Main!D144 |
| `1VEtie59Tg` | https://docs.google.com/spreadsheets/d/1VEtie59TgRvZSEVjfG7qcKBKcQyJn8zO91Lau9YNqXc | Key (120), Main CEA (1703), Effective coverage (1087), Counterfactual malaria (298), Insecticide resistance (461), LeverageFunging (907), Inputs (1534), Net decay model (630), Simple CEA (274), Confidence intervals (299), Sensitivity analysis (726). Links: gid 710516405 is "Effective coverage", gid 1266854728 is "Main CEA". Left out as too large: GBD estimates (48842 cells) | Main!D132, Main!D134, Main!D135, Main!D137, Main!D139 |
| `1hVu4R14yL` | [Analysis of CFRs for malaria (October 2025)](https://docs.google.com/spreadsheets/d/1hVu4R14yLSav9s_dsBP7zZbrmoB77IqIgG_oIV8suNA) | Summary (410), NGA 2021 MIS (235), WHO Malaria Deaths (913), WHO Malaria Incidence (347), GBD 2021 (924), Additional GBD data (396). Links: gid 42850293 is "Summary" | Main!D73 |

Not included:

- https://docs.google.com/spreadsheets/d/1-q8XqeNcMvyUYW1erqpZJCZFniw3cy1DZnQhu7RoFdU: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1lD2JslodYy6RP2dUc5HG44233M5VwHcW_OnDKlL1hWw: could not be downloaded (HTTP Error 401: Unauthorized)
