# Target: GiveWell, Malnutrition treatment CEA (combined protocol ALIMA, Niger and Nigeria) (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1sdCMECxGXmImnyXNQw8ZILrMnxkXU27IhO2sWJ30Twc
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of a three-year grant (2023 to 2025) to ALIMA to treat acute malnutrition in children aged 6 to 59 months under its combined protocol, in Niger (Dakoro and Mirriah departments) and Nigeria (Kaita local government area, Katsina state).
- GiveWell's page on [community-based management of acute malnutrition](https://www.givewell.org/international/technical/programs/community-based-management-acute-malnutrition) links it. Four other targets are GiveWell malnutrition models: `givewell-malnutrition-irc`, `givewell-malnutrition-taimaka`, `givewell-alima-cameroon` and `givewell-concern-somalia`.

## Orientation

| Tab | Role |
|---|---|
| Moral weights | Value of averting a death by age, averaged with the age split of treated children (`B11`), and development benefits per treatment-year of seasonal malaria chemoprevention (`B22`). Feeds Main CEA. |
| Simple CEA | A shortened restatement of the Niger column of Main CEA, with typed 25th to 75th percentile ranges in columns G and H. |
| Main CEA | The model: value from mortality reduction, development effects, vaccination and malaria treatment, then adjustments, cost and result. Column B is Niger, column C Nigeria. |
| Leverage and funging | How government, UNICEF and other funders respond to the grant. Takes total value from Main CEA and returns the adjusted value to it. |
| Untreated mortality | Annual mortality of children with untreated moderate (MAM) and severe (SAM) acute malnutrition. The results are in rows 43 and 44; the supporting calculations are in the rows below. Feeds Main CEA, Caseload and Moral weights. |
| Treatment effect | Typed mortality ratios of untreated to treated children, for government and NGO treatment. No formulas; it is audited as a data unit. Feeds Main CEA and Leverage and funging. |
| Treatment change | How many children move from no treatment, or from government treatment, to ALIMA treatment. Feeds Main CEA, Leverage and funging and Simple CEA. |
| Caseload | Projected cases treated per year, 2023 to 2027, and the share that would be treated without ALIMA. Feeds Treatment change. |
| Excluded effects | Percentage adjustments for effects not modelled. Feeds Main CEA. |
| Costs | ALIMA's three-year budget. Feeds Main CEA and Leverage and funging. |
| Vaccination | Baseline vaccination rates, the benefit of earlier vaccination, a double-counting adjustment and survey data on ALIMA's effect. Feeds Main CEA. |
| Malaria mortality rates | Malaria mortality in children under five. Feeds Main CEA. |
| Downside adjustment | Typed percentages for wastage, monitoring and similar risks. Feeds Main CEA. |

**Output cells:** `Main CEA!B99:C99`, cost-effectiveness in multiples of GiveDirectly's cash transfers (Niger, Nigeria). `Simple CEA!F33` restates the Niger figure; `Simple CEA!F35` is the cost per life saved in Niger, in dollars. Use `--watch 'Main CEA!B99:C99' --watch 'Simple CEA!F33:F35'` with `recalc.py`.

## Things to know

- Column order differs between tabs. Most have Niger in B and Nigeria in C. `Treatment effect` has Nigeria in B and Niger in C. `Untreated mortality` (rows 1 to 47), `Excluded effects` and the double-counting block of `Vaccination` have Niger in B and Nigeria in D.
- `Treatment change` and `Costs` hold three-year totals. `Main CEA` works per year and divides them by 3. `Caseload` is per year.
- Cases and children are different counts: `Treatment change` row 5 converts one into the other.
- The benchmark is typed in `Main CEA` row 98: 33.5 units of value per $10,000 given to GiveDirectly.
- `Main CEA` rows 108 to 112 (a sensitivity case without vaccination benefits, and two rows marked "for reference only") feed nothing.
- Several formulas use the Google function `AVERAGE.WEIGHTED`. The view marks them as recovered from the export; `recalc.py` does compute them.
- `recalc.py` reproduces all 688 formulas exactly.
- `sources/` holds snapshots of 3 public spreadsheets this workbook cites. **One more is not public**, listed at the end of `sources/README.md`: the development effects workbook behind `Main CEA!B42:C42`. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing. Much of the rest comes from files, reports and emails that are not in `sources/`; the cell notes name them.
