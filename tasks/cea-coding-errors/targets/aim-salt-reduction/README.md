# Target: Ambitious Impact, 2023 - SDG+ - #3 Salt CEA

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1cAfQyfg0ZQplaTV3cxIl6X11ds3LZ_VOXcIA4yeUiIs
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that lobbies governments to make food producers lower the salt in their products. Indonesia is the main case and Georgia the alternative.
- It is linked from AIM's report "Advocacy for salt intake reduction" (February 2024, https://zenodo.org/records/16410732) and from the report's update of December 2025 (https://zenodo.org/records/17998244).

## Orientation

| Tab | Role |
|---|---|
| Start here! | Explains the tabs and the layout of AIM's CEA template, with example rows. Read it first. Its few formulas belong to the examples. |
| 1.a MAIN Indonesia CEA | The model for Indonesia: chance of success, costs, effect per person, reach, results (from row 117). |
| 1.b ALT. Georgia CEA | The same for Georgia, row for row, with its own typed inputs. |
| Sheet33 | Hidden. Lengths of some year ranges, with their average. Nothing reads it, so it has no units. |
| 3. Costs | Reasoning behind the cost inputs, WHO cost figures and an estimate of the price of a urine test. |
| 4. Benefits | Studies behind the two effect sizes, with a weighted average (row 12). |
| 5. IHME Data - Summary | Hidden. Heart disease and stroke linked to salt in Indonesia by year, and the yearly rate of change (`C5`). Reads the next three tabs. No visible tab reads it, so it has no units. |
| 5.1, 5.2 and 5.3 DALY rate tabs | Hidden. Pasted disease-burden data for stroke, hypertensive heart disease and ischaemic heart disease. No formulas, no units. |
| 6. Population Data - Indonesia | Pasted UN population projections for 2023 to 2100, and the yearly growth rate (`AC1`). |

**Output cells:** `B131`, dollars of charity cost per DALY averted, and `B132`, DALYs per 1,000 dollars, in each CEA tab. Use `--watch '1.a MAIN Indonesia CEA!B131:B132' --watch '1.b ALT. Georgia CEA!B131:B132'` with `recalc.py`.

## Things to know

- Lower is better in `B131`, higher is better in `B132`. Rows 121 to 125 give the result per year at full scale, and rows 139 to 144 assume the charity succeeds. The block for government costs (rows 135 and 136) was left empty and shows `#DIV/0!`; nothing reads it.
- **No formula reads another visible tab.** The CEA tabs hold typed copies of figures worked out elsewhere in the workbook: the salt reduction and its range (`B63`, `D63:E63`) from `4. Benefits!C12:E12`, population and its growth (`B108`, `B98`) from `6. Population Data - Indonesia!AA2` and `AC1`, and the growth of the disease burden (`B99`, rounded) from the hidden `5. IHME Data - Summary!C5`. A change in those tabs does not reach the results.
- In the Georgia tab, the labels of rows 98 and 99 say that population growth and disease growth are "Not adjusted to Georgia": both keep the Indonesian values on purpose. `B109` holds the words "not needed", and `E111` is a loose check of `B129`.
- Only column B feeds the results. Column C names a distribution for AIM's Monte Carlo software and columns D and E hold its 5% and 95% points. Columns K and L are the mean and median of that distribution. They are filled by one array formula in row 4, so they look like typed numbers, and they show `#N/A` where the distribution type is not one the formula knows.
- The effect is counted for the whole population from year 3 to year 100,000, in practice for ever, with a discount rate (`B101`) that allows for the chance that the policy would have come anyway.
- `recalc.py` reproduces 183 of the 194 formulas exactly. The other 11 are the `SPLIT` formulas in the hidden Sheet33 and one text cell under the results of each CEA tab, and keep their stored values.
- The workbook cites no spreadsheets, so `sources/` is empty.
