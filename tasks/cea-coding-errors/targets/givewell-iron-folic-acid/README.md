# Target: GiveWell, IFA in Bihar and Uttar Pradesh BOTEC [July 2024] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1KB6l8A-K22glpy8cXbS9WTVqmFwfhZT3Ero3j34GugM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- A rough estimate (BOTEC) of the cost-effectiveness of Evidence Action's support for iron and folic acid (IFA) tablets for people under 20 in the Indian states of Bihar and Uttar Pradesh, 2025 to 2029.
- GiveWell's [page on a later grant](https://www.givewell.org/research/grants/Evidence-Action-Funding-IDinsight-for-Coverage-Analysis-of-Baseline-Surveys-in-Uttar-Pradesh-and-Bihar-February-2025), for analysing the baseline surveys, links it. The target `givewell-rice-fortification` is a related model and shares several tabs with this one.

## Orientation

| Tab | Role |
|---|---|
| Simple iron fortification CEA (hidden) | A short version of the fortification model. No visible tab reads it, so it has no units. |
| Simple iron supplementation CEA | A short version of the main model, for comparison with other programmes. It takes its inputs from Iron supplementation CEA. Nothing reads it. |
| Iron fortification CEA (hidden) | A full model of iron-fortified wheat flour. The main model takes two rows from it: the reduction in anaemia (`D35:F35`) and the gain in income (`D54:F54`). It therefore has units, although hidden. |
| Iron supplementation CEA | The main model: cost, anaemia, income in later life, adjustments, and the result after leverage and funging. |
| Andersen Iron supplementation C (hidden) | A copy of the main model with a different anaemia risk ratio for the two states (0.61, not 0.5). Only the next Andersen tab reads it, so it has no units. |
| Counterfactual burden | Anaemia in people under 20: the past trend in India, then a forecast to 2029 for each state. Feeds the main model. |
| Bihar and UP budget | Evidence Action's budget by state and IDinsight's survey budget. Typed figures only. Feeds the grant size. |
| GBD 2021 estimates | Five pasted tables side by side, over 13,000 rows. No formulas, no view file and no units; other tabs look values up in it. |
| Addl GBD 2021 estimates | Pasted table of anaemia in India by age and year. Feeds Counterfactual burden. |
| Leverage and funging | What the government would do without Evidence Action. Reads value per dollar from the main model and returns the final result (`B65:C65`). |
| Andersen Leverage and funging (hidden) | The same for the Andersen copy, and read only by it. No units. |
| Iron fortification trials | No units: it is identical to the tab of that name in `targets/givewell-rice-fortification`, where an error in it belongs. Trials of fortified flour or cereal, with the share of anaemia due to iron deficiency in each. `M13` feeds Iron fortification CEA. |
| Iron supplementation trials | The same for trials of iron tablets; also identical to the tab in `givewell-rice-fortification` and without units here. `K10` feeds the main model. |
| Work capacity supplementary cal | Productivity gains in three trials, and employment shares in India. Feeds Iron fortification CEA. |
| Tetanye cluster adjustment | Effective sample size of one trial. No cell reads it. |
| GBD dietary iron deficiency | Pasted table: iron deficiency in women aged 15 to 49. Feeds Neonatal mortality supplemental. |
| Neonatal mortality supplemental | Iron deficiency in women in the three trials on newborn deaths, compared with India. Feeds Iron fortification CEA. |

The other pasted tables (Bihar and UP budget, Addl GBD 2021 estimates, GBD dietary iron deficiency) are audited as data units.

**Output cells:** `Iron supplementation CEA!E70:F70` (repeated in `E2:F2`), cost-effectiveness for Bihar and Uttar Pradesh in multiples of cash transfers. `Simple iron supplementation CEA!B30:D30` is the short version, with a column for India as well. Use `--watch 'Iron supplementation CEA!E70:F70' --watch 'Simple iron supplementation CEA!B30:D30'` with `recalc.py`.

## Things to know

- Column D (India) of the main model uses a made-up grant of $1,000,000 and has no leverage and funging. Its last result is `D68`. Bihar and Uttar Pradesh are columns E and F.
- Grant size does not move the result. People reached is grant size divided by cost per person, so it cancels out. The cost per person (row 9) is what counts.
- The benchmark is the value per dollar given as cash by GiveDirectly, about 0.00335 units. It is typed in row 67 of the main model and inside the formulas of `Leverage and funging!B65:C65`.
- In Iron fortification CEA, rows 55 to 129 lead only to the hidden short version. The newborn deaths and work capacity tabs feed only those rows, so a slip in them does not reach the output cells. To see its effect, watch `Simple iron fortification CEA!B56`.
- Column C labels each row: "input", "calc", "supp" (from another tab) or "feed" (from higher up the same tab). Most percentage adjustments are written as changes, so -20% means multiply by 0.8.
- `Counterfactual burden!F3:G3` and `F24:G24` should read as age groups 5-9 and 10-14. The spreadsheet stored them as dates (9 May and 14 October), so the snapshot shows 44690 and 44848.
- **Lookups that `recalc.py` recomputes:** every `FILTER` into the pasted GBD tabs, including all those in Counterfactual burden, and every `AVERAGE.WEIGHTED`.
- **Lookups it cannot recompute:** the 31 cells that use `QUERY` on `GBD 2021 estimates`. They are `Iron supplementation CEA!D22:F22` and `D51:F51`, the same cells in the hidden Andersen copy, `Iron fortification CEA!D65` and `D95`, `Iron fortification trials!N3:N7` and `P3:P7`, and `Iron supplementation trials!M2:M8`. They keep their stored value even when `--set` changes the data they read. To check one, read its `SELECT ... WHERE ...` text, find the rows by hand and do the sum.
- To find rows in a pasted table, give `lookup.py` pieces of text from the row, for example `lookup.py $T 'GBD 2021 estimates' 'Bihar' 'Under 20' 'YLDs'` (YLDs are years lived with disability). It searches text only, so leave the year out and pick it from the rows printed. Spellings differ between the five tables ("Under 5", "<5 years"; "All Ages", "All ages"), and case is ignored.
- The tables in `GBD 2021 estimates` start at columns B, N, Z, AJ and AU, with headers in row 3. The titles in row 2 say which are GBD 2021 (B and AU) and which GBD 2019. In the first table, 18 rows between 9112 and 9132 repeat rows between 4 and 25 with the same values, so `lookup.py` prints them twice. The rice target holds the same tab, except for the last 240 rows here.
- In the two trials tabs, only `M13` and `K10` go on to other tabs. The averages of the inflammation columns are read by nothing.
- `recalc.py` reproduces 819 of the 850 formulas exactly. The other 31 are the `QUERY` cells above and keep their stored values.
- `sources/` holds snapshots of 9 public spreadsheets this workbook cites. One, `13K6VKs62v`, is the Evidence Action model that `Iron supplementation CEA!G9` calls unpublished. Many inputs cite documents that are not public (GiveWell's intervention report, an email from Evidence Action, IDinsight's proposal). A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
