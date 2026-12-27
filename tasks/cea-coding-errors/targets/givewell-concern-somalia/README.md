# Target: GiveWell, cost-effectiveness analysis of Concern Worldwide's malnutrition treatment and primary healthcare program in Somalia, 2025 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1h5Y-tjkesCuwArsSioo7QCmX95oD-NGrbXmahzU1jYA
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Estimates the cost-effectiveness of an 18-month grant (July 2025 to December 2026) to Concern Worldwide for malnutrition treatment and primary health care in the Banadir, Gedo and Lower Shabelle regions of Somalia, and of a later top-up to buy therapeutic food.
- GiveWell's [page on the grant](https://www.givewell.org/research/grants/Concern-Worldwide-Malnutrition-Treatment-and-Primary-Healthcare-in-Somalia-July-2025-April-2026) links it. The cell notes record changes made in August and October 2026, after the grant was approved.

## Orientation

| Tab | Role |
|---|---|
| Simple CEA | The model, despite its name. Key inputs in rows 3 to 13, then mortality reduction, development effects, adjustments and the result. One column. |
| RUTF gap BOTEC | A separate estimate for the top-up: ready-to-use therapeutic food (RUTF) for August 2026 to February 2027. Reads the value per case from Simple CEA; nothing reads it. |
| All-cause mortality | Best guess of under-five mortality in the three regions, from national estimates and surveys. Feeds Simple CEA. |
| Regional burden | A rough comparison of malnutrition severity between these regions and the country. No other tab reads it. |
| Caseload | Additional children treated for severe acute malnutrition (SAM) because of the grant, the share who would be treated anyway (`H25`), and sense checks. Feeds Simple CEA and Non-CMAM benefits. |
| Supplemental adjustments | Percentage adjustments for downsides and for effects not modelled. Feeds Simple CEA. |
| Budget | Concern's 18-month budget, turned into an annual cost. Feeds Simple CEA, Caseload and Leverage and funging. |
| Treatment effect | Mortality ratios of untreated to treated children by country. Column H is Somalia. Feeds Simple CEA. |
| Non-CMAM benefits | Value of treating other illnesses, deliveries and newborn care, as a share of the value of community-based management of acute malnutrition (CMAM). Feeds Simple CEA. |
| Mortality data | Three pasted tables side by side: GBD death rates (A to C), GBD probability of death (E to G), UN estimates (I to L). No formulas; it is audited as a data unit. Feeds All-cause mortality. |
| Leverage and funging | How the government, UNICEF and other funders respond to the grant. Reads total value from Simple CEA and returns a percentage (`B114`). |

**Output cells:** `Simple CEA!B71` (repeated in `B13`), cost-effectiveness of the main grant in multiples of GiveWell's benchmark. `RUTF gap BOTEC!B25` is the same measure for the top-up, including transport; `B24` leaves transport out. Use `--watch 'Simple CEA!B71' --watch 'RUTF gap BOTEC!B24:B25'` with `recalc.py`.

## Things to know

- The benchmark is typed in `Simple CEA!B70`: 33.3 units of value per $10,000. The older malnutrition models use 33.5, for GiveDirectly's cash transfers.
- Only SAM is counted. `Simple CEA!B6`, the caseload of moderate acute malnutrition (MAM), is 0 by design, and its note says why.
- Figures from Concern cover 18 months; formulas with `*12/18` turn them into annual ones.
- Some cell notes refer to columns that are not in this copy, such as `Simple CEA!H11` or "the other geography columns". Somalia's figures, which those notes place in column H, are in column B here (still in H in `Treatment effect`), and sources cited "at G17" are in column C.
- Read the note before questioning a typed value. Many notes say that a figure was carried over from an earlier model of ALIMA's programme in Chad, corrected, or kept on purpose. This applies above all to `Leverage and funging`.
- `Treatment effect` has no estimate for Somalia; column H copies Chad. Its row labels say IRC, for treatment supported by a charity.
- The three tables in `Mortality data` list different places in different orders and hold several years. `All-cause mortality!B3:B6` picks the Somalia rows with the Google function `FILTER`, which `recalc.py` does compute, as it does `AVERAGE.WEIGHTED`.
- `recalc.py` reproduces all 168 formulas exactly.
- `sources/` holds snapshots of 3 public spreadsheets this workbook cites. **Three more are not public**, listed at the end of `sources/README.md`: the ones cited at `RUTF gap BOTEC!D5` and `D18` and at `Caseload!F22`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing. The same goes for the many inputs whose source is described as unpublished.
- One of the sources, `12Wv5Ti2HE`, is the target `givewell-alima-cameroon`. An error inside it belongs there.
