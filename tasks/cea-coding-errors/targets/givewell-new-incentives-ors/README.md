# Target: GiveWell's CEA of New Incentives' program, with the addition of ORSZ [January 2025] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1GmgRFJZY_eYGR8ymB4CZY6qguGEBuYCzofE0rf_IqxQ
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of New Incentives handing out oral rehydration salts and zinc (ORSZ) to the infants enrolled in its cash incentives for vaccination programme in Nigeria, state by state, and of the two programmes combined. Linked from GiveWell's page on the [grant to New Incentives for ORS and zinc distribution](https://www.givewell.org/research/grants/new-incentives-oral-rehydration-solution-and-zinc-distribution-october-2024).
- Only the ORSZ side is modelled here. The value of the vaccination side is typed in (`ORS Main CEA` row 257). The vaccination model is a target of its own, `targets/givewell-new-incentives`, in a later version than the one cited here.

## Orientation

| Tab | Role |
|---|---|
| ORS Simple CEA | A shortened restatement of ORS Main CEA for the ORSZ side only, pulling from it. Nothing reads it. |
| ORS Main CEA | The model. One column per state (I to AU), column H for values shared by all states. Costs, ORS use, deaths averted, income and medical cost benefits, adjustments, leverage and funging, then the results from row 245 on. |
| ORS Inputs | Entered values, with the source in columns AW and AX and reasoning in cell notes; other values looked up from MICS2021 ORS and GBD estimates_ORS. Feeds ORS Main CEA. |
| MICS2021 ORS | ORS and zinc use by state, pasted from the Nigeria 2021 MICS report; column H (region) and column I (zonal average) were added by GiveWell. No formulas. Feeds ORS Inputs rows 28 and 29. |
| GBD estimates_ORS | Pasted disease-burden data for Nigeria and its states, seven tables side by side. The only formulas are column I and cell `BH1714`. Feeds ORS Inputs. |
| ORS Moral weights | Value of averting a death from diarrhoea under age 1 and under age 5, weighting GiveWell's values by age at death. Feeds ORS Inputs rows 95 and 96. |

**Output cells:** `ORS Main CEA!I253:AU253`, cost-effectiveness of adding ORSZ, and `ORS Main CEA!I261:AU261`, cost-effectiveness of ORSZ and vaccination incentives together, both in multiples of GiveDirectly's cash transfers, one per state (rows 4 and 6 repeat them). `ORS Main CEA!I283:AU283` (cost per death counterfactually averted by ORSZ) is a further headline figure. Use `--watch 'ORS Main CEA!I253:AU253' --watch 'ORS Main CEA!I261:AU261'` with `recalc.py`.

## Things to know

- Every location is a Nigerian state. Row 1 heads columns I to Q as states where New Incentives works and R to AU as prospective states. Two columns are cohorts inside a state: `L` is Kaduna cohort 17 (the whole state is `AG`) and `AM` is Niger cohort 32 (the whole state is `AL`). Their lookups name the state directly or copy the state's column, because the cohort name is not in the data tabs.
- ORS Simple CEA uses the same columns but stops at AT (Taraba); Yobe (`AU`) is only in the other tabs.
- Enrolment comes from New Incentives where it gave an estimate (`ORS Inputs` row 8). For the other states that row holds a dash, and `ORS Main CEA` uses a grant of $1,000,000 (`H10`) divided by the cost per infant instead.
- Results are in multiples of the value per dollar in `ORS Inputs!H105` (0.003355). Its note says why this out-of-date estimate is still used.
- `ORS Main CEA` row 257, the units of value from vaccination, is typed and scaled to each state's spending in row 256. Its note cites the September 2024 New Incentives model (`sources/1QMxEUilbd`, `Main CEA` row 242), which works with $1,000,000 per state, so `whence.py` finds no match. Compare the multiples in row 258 with that row 242 instead: they agree to within about 0.4%. From Ogun on, that model's columns are one to the right of the ones here.
- `ORS Main CEA` rows 137 and 142 are typed comparison figures, not used in the result.
- Where the MICS report gives no state figure, `MICS2021 ORS` holds the text `(*)`, `ORS Inputs` row 29 shows a dash and the zonal average in row 28 is used.
- In `GBD estimates_ORS` the tables start in columns B, K, V, AG, AP, BA and BL. `ORS Inputs` reads the ones in K (incidence), AG (probability of death), AP (DALYs), BA (deaths) and BL (rotavirus deaths). No other tab reads the ones in B and V.
- A dash (`-`) is used as text for "not applicable". Column G holds a "type" tag for each row (`input`, `calc`, `supp`, `main`, `feed`); there is no key tab here, but the Key tab of `targets/givewell-new-incentives` defines them.
- Many `ORS Inputs` formulas use Google's `FILTER`. The view says that the export keeps only their stored result, but `recalc.py` does work them out, so a change in a data tab carries through to the results.
- `recalc.py` reproduces all 6,734 formulas exactly.
- `sources/` holds snapshots of 9 public spreadsheets this workbook cites. Some rows cite GiveWell or New Incentives work described as unpublished (for example `ORS Inputs` rows 8 and 89). A typed value in such a row cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
