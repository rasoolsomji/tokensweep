# Target: Suvita CEA [March 2023] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/10S755x6CDRkYyRPkKDMnRL90qRrnnqzsMtSWg-WI_Xo
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of Suvita's two programmes to raise childhood vaccination in India: SMS reminders and immunisation ambassadors, each in Bihar and Maharashtra. Linked from GiveWell's page on the [grant to Suvita for SMS reminders and ambassadors](https://www.givewell.org/research/grants/suvita-sms-reminders-ambassadors-immunization-april-2023).

## Orientation

| Tab | Role |
|---|---|
| Overall summary | Results by state and programme, their average weighted by spending, and a summary table for SMS reminders in Maharashtra. Pulls from the two model tabs. |
| Simple version - SMS | A shortened restatement of Suvita - SMS. Nothing reads it. |
| Simple version - Ambassadors | A shortened restatement of Suvita - Ambassadors. Nothing reads it. |
| Suvita - SMS | The model for SMS reminders. Column B is Bihar, C a possible scaled-up version in Bihar, D Maharashtra. |
| Suvita - Ambassadors | The model for ambassadors. Column B is Bihar, C Maharashtra. |
| Moral weights and discount rate | GiveWell's values for deaths averted and consumption. Column B is the active set, chosen by the name in `A17`. Feeds the model tabs, GiveDirectly and Value of counterfactual spendin. |
| AMF | Hidden, no units: a cost-effectiveness model of the Against Malaria Foundation's net distributions. Read only by Value of counterfactual spendin rows 43 and 44, which the Suvita tabs do not use. |
| GiveDirectly | Value per dollar of GiveDirectly's cash transfers, the benchmark for all results. |
| Supplemental intervention-level | Rough effect sizes for outcomes not modelled directly, for several charities. Column A holds a code: `SU` is Suvita, `NI` is New Incentives. Feeds the adjustment rows of the model tabs. |
| Value of counterfactual spendin | What other funders' money would otherwise achieve. The Suvita tabs read only `B42` (government spending). |

**Output cells:** `Overall summary!B3:B6`, cost-effectiveness in multiples of cash transfers: SMS in Maharashtra, SMS in Bihar, ambassadors, and the weighted average. `Overall summary!B8` is the scaled-up Bihar estimate, which its note says is not part of the grant. The same figures by state are in `Suvita - SMS!B291:D291` and `Suvita - Ambassadors !B290:C290`; cost per life saved is in rows 298 and 297. Use `--watch 'Overall summary!B3:B8'` with `recalc.py`.

## Things to know

- The name of the tab `Suvita - Ambassadors ` ends with a space. Keep it in cell addresses: `'Suvita - Ambassadors !B290:C290'`.
- The two model tabs have the same rows down to 198. After that each row of the ambassadors tab sits one row above its counterpart in the SMS tab (the total adjustment factor is row 200 there, row 201 in SMS).
- Results are in multiples of GiveDirectly's value per dollar. Formulas find it by searching the GiveDirectly tab for the text of a row label.
- The rows of supplemental adjustments (`Suvita - SMS` and `Suvita - Ambassadors ` rows 178 to 198) take their labels in column A from a `FILTER` formula in `A178` and `A184`. The labels below those cells look typed but are filled by it, and the values in columns B to D are looked up by label.
- `Overall summary` columns C to F of the lower table hold 25th and 75th percentile guesses; the results in E and F are typed, not formulas. The spending in `C3:C5` is typed and is the weight for the average.
- The adjustment for all-cause mortality in row 55 of the model tabs is a typed goal-seek result. Row 63 checks it.
- The tabs Moral weights and discount rate and GiveDirectly are identical to those in GiveWell's 2023 cost-effectiveness analysis, version 1 (`sources/1OnKTKE8x2`). Supplemental intervention-level and Value of counterfactual spendin differ from it in some cells.
- `recalc.py` reproduces 2,160 of the 2,167 formulas exactly. The other 7 are in `AMF` row 327; it cannot evaluate them and they keep their stored values.
- `sources/` holds snapshots of 30 public spreadsheets this workbook cites. **Eight more are not public**, listed at the end of `sources/README.md`. Those that matter for Suvita are the government and Gavi cost estimates behind rows 24 and 25 of the model tabs, and the malaria chemoprevention analysis behind row 130; the others are cited in AMF and Supplemental intervention-level. A typed value whose row cites one of them cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
- The supplementary calculations behind many typed inputs (probability of death, vaccine efficacy, vaccine coverage) are in `sources/1-8qH7TbCC`.
