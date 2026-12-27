# Target: GiveWell, CEA of Nutrition International's rice fortification program, 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/145-2SzApMbKGpeCSWCAcMKPBrMJ2KXRJsthBaM08xjk
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of Nutrition International's support to the Indian states of West Bengal and Madhya Pradesh, which helps more of the rice given out through public programmes reach the iron content the government requires. An eight-month first phase is followed by three years of support.
- GiveWell's [page on the grant](https://www.givewell.org/research/grants/Nutrition-International-Rice-Fortification-in-India-September-2024) links it. The target `givewell-iron-folic-acid` is a related model and shares several tabs with this one.

## Orientation

| Tab | Role |
|---|---|
| Key | GiveWell's guide: what each tab holds, terms, and the source labels used in the model. No formulas, so no units. |
| Simple iron fortification CEA | A shorter version for comparison with other programmes. It takes most inputs from the full model and computes the result again. Nothing reads it. |
| Iron fortification CEA | The full model, one column per state: costs, extra iron, then four benefits (anaemia, income in later life, newborn deaths, work capacity), adjustments and the result. |
| NI EV | External validity adjustments for tea drinking and for inflammation. Feeds the full model. |
| Effect on iron intake | Iron given per week in the trials and in the programme, people reached, and iron content of tested rice. Feeds both CEA tabs. |
| NI Cost | Nutrition International's two budgets, ration card counts for West Bengal, and cost comparisons. Feeds the full model, Effect on iron intake and VOI. |
| VOI | How much the impact evaluation in the grant would have to change later funding decisions to be worth its cost. Nothing reads it. |
| Iron supplementation CEA | A small model of iron tablets for people under 20. The full model uses its anaemia effect (`D33` and `D29`) to scale tablet results down to fortified food. |
| GBD 2021 estimates | Five pasted tables side by side, over 13,000 rows. No formulas, no view file and no units; other tabs look values up in it. |
| Iron fortification trials | Trials of fortified flour or cereal, with the share of anaemia due to iron deficiency in each. `M13` feeds the full model. |
| Iron supplementation trials | The same for trials of iron tablets. `K10` feeds Iron supplementation CEA. |
| Work capacity supplementary cal | Productivity gains in three trials, and employment shares in India. Feeds the full model. |
| Tetanye cluster adjustment | Effective sample size of one trial. No cell reads it. |
| GBD dietary iron deficiency | Pasted table: iron deficiency in women aged 15 to 49. Feeds Neonatal mortality supplemental. |
| Neonatal mortality supplemental | Iron deficiency in women in the three trials on newborn deaths, compared with India. Feeds the full model. |
| Source GBD 2019 data on infecti | Pasted disease rates for children by country. Feeds NI EV. |
| NFHS-5 Anemia Data, GBD 2021 Prevalence Data | Pasted tables that no formula reads. |
| GBD 2021 Anemia YLD Data, GBD 2021 State-level Data | Pasted tables of years lived with disability (YLDs) from anaemia, for India and for its states. Both feed row 27 of the full model. |
| Bioavailability-adjusted iron a | How well the body absorbs different iron compounds in wheat flour. Feeds the full model. |

All tabs are visible. The pasted tables are audited as data units, except GBD 2021 estimates, which is too large.

**Output cells:** `Iron fortification CEA!E144:F144` (repeated in `E2:F2`), cost-effectiveness for West Bengal and Madhya Pradesh in multiples of cash transfers. `Simple iron fortification CEA!B66:C66` is the short version of the same result. Use `--watch 'Iron fortification CEA!E144:F144' --watch 'Simple iron fortification CEA!B66:C66'` with `recalc.py`. `VOI!B11` is a separate result.

## Things to know

- The benchmark is typed in `Iron fortification CEA!E138:F138`: 0.0033545 units of value per dollar given as cash by GiveDirectly.
- Column C of the full model labels each row: "input", "calc", "supp" (from another tab) or "feed" (from higher up the same tab). The Key tab defines them.
- Iron amounts are converted to their equivalent in NaFeEDTA, an iron compound the model uses as its yardstick for absorption. The programme uses ferric pyrophosphate.
- Cost and people reached both cover three years. Most percentage adjustments are written as changes, so -20% means multiply by 0.8.
- Some labels and notes speak of wheat flour, or of Fortify Health, another GiveWell grantee. The programme here is rice.
- The budget tables in `NI Cost` rows 1 to 35 are typed, totals included, so changing one line with `--set` does not change its total. The ration card counts in rows 62 to 85 are mostly text in Indian digit grouping (`1,59,968`). Row 86 types the totals again as numbers.
- **Lookups that `recalc.py` recomputes:** every `FILTER` (into `GBD 2021 estimates`, `GBD dietary iron deficiency` and one short list), and every `AVERAGE.WEIGHTED`.
- **Lookups it cannot recompute:** the 20 cells that use `QUERY` on `GBD 2021 estimates`. They are `Iron fortification CEA!E79` and `E109`, `Iron supplementation CEA!D21`, `Iron fortification trials!N3:N7` and `P3:P7`, and `Iron supplementation trials!M2:M8`. They keep their stored value even when `--set` changes the data they read. To check one, read its `SELECT ... WHERE ...` text, find the rows by hand and do the sum.
- To find rows in a pasted table, give `lookup.py` pieces of text from the row, for example `lookup.py $T 'GBD 2021 estimates' 'Brazil' '5-14 years' 'Malaria'`. It searches text only, so leave the year out and pick it from the rows printed. Spellings differ between the five tables ("Under 5", "<5 years"; "All Ages", "All ages"), and case is ignored.
- The tables in `GBD 2021 estimates` start at columns B, N, Z, AJ and AU, with headers in row 3. The titles in row 2 say which are GBD 2021 (B and AU) and which GBD 2019. In the first table, 18 rows between 9112 and 9132 repeat rows between 4 and 25 with the same values, so `lookup.py` prints them twice.
- In the two trials tabs, only `M13` and `K10` go on to the results. The averages of the inflammation columns are read by nothing.
- `recalc.py` reproduces 587 of the 607 formulas exactly. The other 20 are the `QUERY` cells above and keep their stored values.
- `sources/` holds snapshots of 9 public spreadsheets this workbook cites. Many inputs cite documents that are not public (GiveWell's intervention report, emails and test results from Nutrition International). A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
