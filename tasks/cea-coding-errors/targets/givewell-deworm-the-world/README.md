# Target: GiveWell's cost-effectiveness analysis for Deworm the World [2024 renewal] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/19q9tQbVHLOiX4YSvSeEHwGo5siJX-rpp4muX6hVrvHY
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of giving to Evidence Action's Deworm the World programme, which supports government deworming of children, in Kenya, seven areas of Pakistan and five states of Nigeria. Nearly all the modelled benefit is higher income in adulthood.
- GiveWell's page on the 2024 renewal grant links it: https://www.givewell.org/research/grants/evidence-action-deworm-the-world-nigeria-pakistan-kenya-india-march-2024

## Orientation

The workbook has one tab, `Deworm the World`, with one column per location. It runs from top to bottom:

| Rows | What they do |
|---|---|
| 5 to 27 | The effect of a year of deworming on adult income, from the follow-ups to the Miguel and Kremer trial, adjusted, discounted and summed over a working life. The same in every column. |
| 29 to 47 | Who pays for the programme, the worm burden adjustment, the cost per child, and the children dewormed by a donation of arbitrary size. The inputs that differ between locations are here. |
| 49 to 63 | Units of value and the first cost-effectiveness estimate. |
| 65 to 90 | Adjustments for the grantee (wastage, monitoring, use of funds) and the result after them. |
| 92 to 116 | Adjustments for effects the model leaves out, and the result after them. |
| 118 to 215 | Leverage and funging: what governments and drug donors would do without the funding, in three scenarios weighted by probability (rows 147 to 149). |
| 217 to 223 | Final results. |

**Output cells:** `Deworm the World!B222:N222`, cost-effectiveness in multiples of cash transfers after all adjustments, one per location. Rows 63, 90 and 116 hold the same measure at earlier stages. Use `--watch 'Deworm the World!B222:N222'` with `recalc.py`.

## Things to know

- Column B is Kenya. C to I are Azad Jammu and Kashmir, Balochistan, Gilgit-Baltistan, Islamabad Capital Territory, Khyber Pakhtunkhwa, Punjab and Sindh (Pakistan). J to N are Lagos, Oyo, Ogun, Rivers and Cross River (Nigeria).
- Every location column uses the same formula in every row, so a slip in a formula affects all of them. Differences between columns come from typed values.
- Results are in multiples of GiveDirectly's value per dollar, typed in row 61 (0.0033545).
- The donation in row 39 is an arbitrary 100,000 dollars.
- The six areas of Pakistan other than Khyber Pakhtunkhwa share one national estimate of cost per child; the notes on row 46 explain why, and which locations were updated in 2023. Their cost shares in rows 31 to 35 are also the same.
- The leverage and funging scenarios are numbered 1, 3 and 4. There is no scenario 2.
- Rows 55 to 57 copy rows 43, 44 and 47, labels included.
- Some notes were written for the larger GiveWell workbook this tab came from. The note on `A92` mentions a "Supplemental intervention-level adjustments" tab, which this workbook does not have.
- `recalc.py` reproduces all 1,043 formulas exactly.
- `sources/` holds snapshots of nine public spreadsheets this workbook cites, among them GiveWell's 2019, 2022 and 2023 estimates of the cost per child; a cost figure may match any of them. **One more is not public**, listed at the end of `sources/README.md`: the workbook behind the worm burden adjustments in row 42. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
