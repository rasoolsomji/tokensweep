# Target: CHAI ORS/Zinc CEA - updated costs January 2024 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1aiaRxOoJEieaJWKXSXr000xAk55arJaKN_jVAriBzU4
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of a Clinton Health Access Initiative (CHAI) programme giving free oral rehydration salts and zinc to households with children under five in Bauchi, Nigeria, and of the randomised trial run alongside it. The second part is a value-of-information (VOI) model: what the trial's result could be worth to later funding decisions. Linked from GiveWell's page on the [grant to CHAI for ORS and zinc in Bauchi](https://www.givewell.org/research/grants/clinton-health-access-initiative-oral-rehydration-solution-zinc-bauchi-nigeria-september-2023).

## Orientation

| Tab | Role |
|---|---|
| Simple CEA | A shortened restatement of CEA, pulling from CEA, No_leverage_CEA and No_funging_CEA. Nothing reads it. |
| CEA | The model of the programme itself. Column B uses costs during the trial period, column C costs at scale with wider rotavirus vaccination. Notes are in column D. |
| Supplementary | Baseline population, deaths and DALYs for Bauchi (feeds CEA), and a side calculation of diarrhoea morbidity (feeds Adjustments for excluded effect). |
| Simple VOI | A shortened restatement of VOI. Nothing reads it. |
| VOI | The value-of-information model and the result for the whole grant. Columns B, C and D assume other funding opportunities at 8, 10 and 12 times cash; they are combined with the weights in row 9. |
| VOI_Priors | Probabilities given to 40 ranges of the programme's true effect (columns B to AO), and whether the programme would pass each funding bar at that effect. Rows 5 to 13 feed VOI. Rows 34 to 43 repeat this for Bauchi alone; nothing reads them. |
| Comparison of 2017 and 2019 GBD | Hidden, no units: under-five deaths and probability of death by Nigerian state in two GBD releases. No other tab reads it. |
| VOI3 | Hidden, no units: another version of the VOI tab, with different costs and inputs. No other tab reads it. It refers to a tab, `Priors`, that is not in the workbook, and many cells show `#REF!` or `#N/A`. |
| VOI_Priors_CEA | A copy of the CEA run once per effect size (columns B to AO, one per column of VOI_Priors), for the average of the places in VOI_assumptions. Row 159 feeds VOI_Priors row 10. |
| VOI_assumptions | Population, ORS use, deaths and DALYs for four countries and 14 Nigerian states, with totals and averages in column B. Feeds VOI_Priors_CEA. |
| VOI_Priors_Bauchi | The same as VOI_Priors_CEA, but for Bauchi. Feeds only VOI_Priors row 35, so it does not reach the results. |
| Moral weights | Value of averting an under-five death from diarrhoea, weighted by age at death. Feeds the CEA tabs. |
| Adjustments for excluded effect | Scores and sizes for effects not modelled directly. The sum of column I feeds the CEA tabs. |
| Development effects | Scores for long-run income effects of ORS and zinc relative to malaria chemoprevention, with a scoring rubric. `E10` feeds the CEA tabs. |
| No_leverage_CEA | A copy of CEA. Its first row says it is unchanged, because no leverage is assumed. Row 167 compares it with CEA and feeds Simple CEA. |
| No_funging_CEA | A copy of CEA with the chance of other funders stepping in set to zero (rows 114 to 116). Row 167 compares it with CEA and feeds Simple CEA. |

**Output cells:** `CEA!B158:C158`, cost-effectiveness of the programme in multiples of cash transfers (trial period, at scale), and `VOI!B89`, cost-effectiveness of the whole grant including the value of the trial. Use `--watch 'CEA!B158:C158' --watch 'VOI!B89'` with `recalc.py`. `Simple CEA!B24:C24` and `Simple VOI!B30` restate them.

## Things to know

- The benchmark is GiveDirectly's cash transfers at 0.00335 units of value per dollar. It is typed inside formulas as `335/100000` or `0.00335`, and in `VOI` row 10.
- **No_leverage_CEA, No_funging_CEA, VOI_Priors_CEA and VOI_Priors_Bauchi hold their own typed copies of many CEA inputs.** Changing an input in CEA alone does not change them. To measure a correction to a typed CEA input, set the same cell in No_leverage_CEA and No_funging_CEA as well, or Simple CEA will move by the wrong amount, and set the matching row in VOI_Priors_CEA if the VOI result should follow.
- Below row 18, rows in VOI_Priors_CEA and VOI_Priors_Bauchi sit one lower than the same rows in CEA, because row 19 ("Total effect") was added.
- In `VOI`, costs are in millions of dollars. The grant cost in row 3 is the trial cost in row 4 plus the programme cost from `CEA!B32`.
- `VOI` rows 45 and 55 use the Google-only function `AVERAGE.WEIGHTED`, as does `Simple VOI!B30`. `recalc.py` works them out.
- The two hidden tabs were left out of the units: no visible tab reads them.
- `recalc.py` reproduces 7,254 of the 7,452 formulas exactly. The 50 that differ are all in the hidden tab `VOI3`, where the export stored an error (`#REF!` or `#N/A`) because of the missing references. The other 148 are `QUERY` formulas in the hidden tab `Comparison of 2017 and 2019 GBD`; they are not supported and keep their stored values.
- `sources/` holds snapshots of 9 public spreadsheets this workbook cites. **One more is not public**: the seasonal malaria chemoprevention model cited in row 48 of CEA and its two copies, listed at the end of `sources/README.md`. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
