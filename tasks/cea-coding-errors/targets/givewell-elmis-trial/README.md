# Target: GiveWell, mSupply RCT CEA - April 2026 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1bAThhcipjN1Sy4ZDi1kLlvbPUBVQmR7qJsuliOEbEpo
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the value of a randomised trial in Laos of mSupply, an electronic system for managing medical supplies (eLMIS). It adds the value of what the trial would teach GiveWell to the direct benefit of the programme, which is fewer deaths of children under five.
- GiveWell's page on the grant links it: https://www.givewell.org/research/grants/CHAI-the-mSupply-Foundation-and-University-of-California-Berkeley-Evaluation-of-an-Electronic-Logistics-Management-Information-System-March-2026

## Orientation

| Tab | Role |
|---|---|
| VOI | Value of information. Columns B to E are four cases for GiveWell's future funding bar (6, 8, 10 and 12 times the benchmark). Row 41 weights them into one result. Reads costs and cost-effectiveness from CEA. |
| CEA | Cost-effectiveness of the programme. Column B is the trial in Laos; columns C to P are national programmes in 14 countries. Feeds VOI and LF. |
| LF | Leverage and funging: how other funders might react, in four scenarios. Columns H to V are CEA's columns B to P. Row 103 goes back to CEA row 40. |
| Demographic_data | Population and deaths in Laos by age and cause, 2023. No other tab reads it. |
| Moral weights | Columns G to P are a pasted table of deaths by age and place, 2023. Columns A to E turn it into the value of preventing a death under five, in one block per place. Feeds CEA rows 11 and 23. |
| Population | Pasted table of children under five by country, 2023. Feeds CEA row 10. No formulas, so its unit is a check of data only. |

**Output cells:** `VOI!B41` is the headline: cost-effectiveness of the trial grant, in multiples of GiveWell's benchmark. `VOI!B40:E40` gives it for each funding bar, and `CEA!B41:P41` gives the programme itself, in the same unit. Use `--watch 'VOI!B41' --watch 'CEA!B41:P41'` with `recalc.py`.

## Things to know

- The benchmark is typed as 0.00333 units of value per dollar in VOI row 9 and CEA row 27.
- Countries are found by name: the headings in CEA row 1 are looked up in Moral weights and Population. The Laos columns have the name typed in the formula where the heading differs. "Congo" and "Democratic Republic of the Congo" are separate places in the data; CEA uses the first.
- `VOI!B17:E17` averages CEA row 8 over the countries whose result in CEA row 41 is above the bar, leaving out Nigeria. A small change to an input can move a country across the bar, so VOI can jump, or move the opposite way to CEA.
- CEA and LF refer to each other (CEA row 40 reads LF row 103, and LF row 43 reads CEA row 38). This is not a circular reference.
- For Laos, `CEA!B6` is set equal to `CEA!C6`, so a change to the population of Laos does not move `CEA!C41`.
- Two discount rates are used: 1.4% in CEA (row 21) and 4% in VOI (row 10). The note on `CEA!A21` calls the first a discount for temporal uncertainty.
- Many inputs are marked as guesses or assumptions, in the notes on cells in CEA and LF and in column G of VOI.
- Moral weights also has blocks for ten places that CEA does not use, among them two Indian states.
- `recalc.py` reproduces all 1,281 formulas exactly.
- `sources/` holds snapshots of the eight public spreadsheets this workbook cites.
