# Target: Water quality cost-effectiveness analysis [September 2025] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1YsdrBZonSUanCnDideLgDtL5jLRnRIFrux5gzxDSLLE
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of Evidence Action's Dispensers for Safe Water (DSW), chlorine dispensers at water points, in Kenya, Uganda and Malawi. It compares GiveWell's 2025 estimate with the one it held when it made a grant to the programme in 2022.
- It is linked from GiveWell's [Lookback: Dispensers for Safe Water](https://www.givewell.org/research/lookbacks/Dispensers-for-Safe-Water-2025).
- The workbook also holds older tabs for in-line chlorination (ILC) and for a May 2022 grant. They are hidden, and most have no units (see below).

## Orientation

| Tab | Role |
|---|---|
| Start Here | General notes, the colour code and links. No calculations. |
| Results summary | The results, one column per country and an overall column E weighted by spending: 2025 estimates (rows 1 to 7), the same without the adjustment for alternative chlorination data (9 to 13), effect on and level of under-5 mortality (15 to 23), estimates as of the 2022 grant (25 to 31), and deaths averted through 2023 (33 to 41). |
| Moral weights | Value of averting a death, by country and age group, from typed weights by age and pasted GBD deaths by age (row 89 on). Rows 3 to 13 are the values the other tabs read. |
| DSW Simple CEA | A shortened restatement of DSW per under-5 child, pulling from it. Row 42 compares its result with DSW. Results summary reads its row 38. |
| DSW | The main model, for the whole grant term. One column per country. Feeds Results summary. |
| DSW Simple CEA (ITT) | Hidden, no units. Another version of the simple CEA, worked per child targeted. |
| ILC&DSW | Hidden, no units. Combines the hidden ILC and DSW tabs into results for the May 2022 grant and for all grants. |
| ILC_long term, ILC_long term (lower-bound) | Hidden, no units. In-line chlorination models. |
| ILC_May22 grant | Hidden, but has units: the visible tab Internal validity adjustment reads its rows 11 and 34. |
| ILC_May22 grant (lower-bound) | Hidden, no units. |
| ILC costs | Hidden, but has units: cost per person for in-line chlorination. Feeds the ILC tabs, ILC_May22 grant among them. |
| DSW_long term | The DSW model again, with start-up costs spread over a longer period. Feeds row 4 of Results summary. |
| DSW_long term (lower-bound), DSW_May22 grant, DSW_May22 grant (lower-bound), DSW_May22 costs | Hidden, no units. Older DSW models and their costs. |
| Source ILC baseline budget | Hidden, but has units: Evidence Action survey costs, mostly redacted. Feeds ILC costs. |
| Baseline mortality | Under-5 mortality in the programme's districts and over-5 mortality by country. Feeds the DSW and ILC models. |
| Mortality effect size | Pools five chlorination trials into one relative risk (`B11`). Feeds the models and the three adjustment tabs. |
| Over-5 mortality scaling factor | Share of over-5 deaths due to enteric infections, relative to the under-5 share. Feeds the models. |
| Morbidity effect size | Relative risk of diarrhoea, adjusted for self-report bias. Feeds the models. |
| Internal validity adjustment | Adjustments for bundled trial interventions and for over-5s, and the caps on a plausible mortality effect. Feeds the models. |
| Deaths linked to water quality | Compares the share of deaths from enteric infections in each country with the trial settings. GBD data pasted from row 24 on. Feeds External validity adjustment. |
| Adherence adjustments | Water treatment caused by vouchers, dispensers and in-line chlorination, against that in the trials (`B122`). Feeds External validity adjustment and DSW Simple CEA. |
| External validity adjustment | Combines the two tabs above. Feeds the models. |
| DSW 2022 to 2023 estimates | The DSW model again, with costs for 2022 and 2023 only. Feeds row 37 of Results summary. |
| DSW 2022 to 2023 estimates as o | A copy of the model as it stood at the 2022 grant, but with the 2022 to 2023 cost per person (its note on `A1` says so). Typed values except rows 156 to 158. Feeds row 41 of Results summary. |
| DSW estimates as of 2022 | A copy of the model as it stood at the 2022 grant. Typed values except rows 144 and 158. Feeds rows 27 and 30 of Results summary. |

**Output cells:** `Results summary!B3:E4`, cost-effectiveness in multiples of GiveDirectly's cash transfers over the grant term (row 3) and in the long term (row 4). `Results summary!B7:E7` (cost per death averted) is a second headline figure. Use `--watch 'Results summary!B3:E4' --watch 'Results summary!B7:E7'` with `recalc.py`.

## Things to know

- **Hidden tabs without units.** Nine hidden legacy tabs were left out of the units because no visible tab reads them. They hold formulas and are in the snapshot, so `trace.py` will list their cells as readers. An error that shows only there changes no published result.
- In the DSW tabs, columns B, C and D are Kenya, Uganda and Malawi. Column E is Nigeria, which has no adherence or mortality adjustment inputs, so much of it is zero or `#DIV/0!`. DSW Simple CEA carries it in column L. No result on Results summary uses it; there, column E is the overall figure.
- `DSW`, `DSW_long term` and `DSW 2022 to 2023 estimates` share one layout, row for row, down to row 126. The rows after that differ slightly.
- The two copies of the 2022 model have a different row layout from the current tabs. They do not respond to changes elsewhere in the workbook.
- Internal validity adjustment and External validity adjustment hold a block or column for each programme (vouchers, ILC, DSW) and country. Only the DSW ones belong to the programme assessed here.
- The Google-only function `AVERAGE.WEIGHTED` is marked in the view as having only a stored result, but `recalc.py` does compute it.
- 70 cells import a value from another workbook (`IMPORTRANGE`): the value of cash transfers per dollar, the cost per person, the funging probability, the long-term estimates as of 2022, `Results summary` rows 11 and 12, and the mortality caps in `Internal validity adjustment!B14:B21`. The last two groups come from workbooks that are not public. The funging probability comes from a working copy that is not included here; compare it with `Funging!B17:D17` in the published version, `sources/1cCwtsgnz-`. The other source workbooks are in `sources/`, where you can compare the imported cell.
- Some tabs import the value of cash transfers (about 33.5 units per $10,000); others hold a typed 33.5 or 0.00335.
- The Start Here tab describes a colour code (blue for calculations, yellow for moral weights). The snapshot does not record colours.
- `recalc.py` reproduces 3,059 of the 3,129 formulas exactly. The other 70 are the imports above and keep their stored values.
- `sources/` holds snapshots of 17 public spreadsheets this workbook cites. **Eight more are not public**, listed at the end of `sources/README.md`. They include the mortality plausibility models behind `Internal validity adjustment!B14:B21`, the 2019 Evidence Action survey data behind the household and dispenser counts in `Baseline mortality` rows 7 to 31, and the source of most Nigeria inputs in column E of the DSW tabs. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
