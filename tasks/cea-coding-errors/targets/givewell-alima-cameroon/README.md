# Target: BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon (June 2025) (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- A rough estimate (GiveWell calls it a BOTEC, a back-of-the-envelope calculation) of a $1.9 million grant to ALIMA for general health care, maternal care and malnutrition treatment in two health districts of Far North Cameroon, Mokolo and Makary.
- GiveWell's [page on the grant](https://www.givewell.org/research/grants/ALIMA-Primary-Healthcare-and-Malnutrition-Treatment-in-Far-North-Cameroon-June-2025) links it.

## Orientation

| Tab | Role |
|---|---|
| Population level BOTEC | First estimate: deaths averted as a share of all deaths in the population served, for under-fives and over-fives. Best guess in B, pessimistic in C, optimistic in D. |
| People treated BOTEC | Second estimate: deaths averted among the people treated, for under-fives and over-fives. |
| Consultation type BOTEC | Third estimate: deaths averted condition by condition (rows 3 to 15), then discounts and the result. Feeds Simple CEA for CA. |
| Simple CEA for CA | A shortened version of the third estimate using averages across conditions, with typed 25th to 75th percentile ranges in columns E and F. |
| Development effects estimate | Development benefits as a share of under-five mortality benefits, weighted from earlier GiveWell models. Feeds the first and third estimates. |
| Number treated estimate | Turns consultation counts from Data into unique beneficiaries by age group and condition. Feeds the second and third estimates, Development effects estimate and both sense-check tabs. |
| Number treated sense check w hi | A check using 2024 records for Mokolo. Nothing reads it. |
| Sense checks % CE consutaltions | A check on the share of consultations by condition. Nothing reads it. |
| Data | Consultations expected under the grant ("lifeboat data", rows 1 to 14), 2024 records by district and facility, and mortality surveys (rows 69 to 83). |

**Output cells:** cost-effectiveness in multiples of GiveWell's benchmark, once per approach: `Population level BOTEC!B27:D27`, `People treated BOTEC!B37`, `Consultation type BOTEC!B45` and `Simple CEA for CA!D40`. Use `--watch 'Population level BOTEC!B27:D27' --watch 'People treated BOTEC!B37' --watch 'Consultation type BOTEC!B45' --watch 'Simple CEA for CA!D40'` with `recalc.py`.

## Things to know

- The three estimates are separate routes to the same quantity, and no cell combines their results.
- The benchmark is 0.003 units of value per dollar. It is typed in the three BOTEC tabs and inside the formula `Simple CEA for CA!D40`. The note on that cell says why an older value is still used.
- The grant size is typed separately on five tabs (`Population level BOTEC!B3:D3`, `People treated BOTEC!B3` and `B20`, `Consultation type BOTEC!B42`, `Simple CEA for CA!D6`, `Number treated estimate!B58`). To test a different grant size, set them all.
- Discounts are entered as negative numbers and applied as `(100%+x)`.
- Antenatal care and deliveries count two beneficiaries, mother and child: `Number treated estimate` column C multiplies those consultations by 1.95, and the under-five and over-five columns split them.
- Many percentages are GiveWell guesses and are labelled so ("guesstimate").
- In `Data` rows 18 to 33, columns H to K repeat columns A to D in the original French. The number in `K19` is stored as text.
- In `Data`, small unlabelled sums at `F30:G31` and `J79:K83` sit beside the tables. No other tab reads them.
- `Development effects estimate` rows 52 to 58 hold a small block headed CMAM and ANC, without row labels. `E57:F58` show `#REF!`, and no cell outside the block reads it.
- `recalc.py` reproduces all 407 formulas exactly.
- `sources/` holds snapshots of 5 public spreadsheets this workbook cites. **One more is not public**, listed at the end of `sources/README.md`: the kangaroo mother care estimate cited at `Development effects estimate!F52`. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing. ALIMA's programme data and some GiveWell analyses are described in the sheet as unpublished; the same applies to them.
