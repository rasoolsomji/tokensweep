# Target: Ambitious Impact, #94 Digital Pulmonary Rehabilitation 2024 GHD - CEA

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1-iivf8M_XzvuliM2OyOIdah9S_hnU1goX4iDmmd32KM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that brings digital pulmonary rehabilitation (PR) to people who have been in hospital with severe chronic obstructive pulmonary disease (COPD). It is worked out for Nepal, Thailand and India with an existing app (myCOPD), and for Nepal with an app of the charity's own.
- It is linked from AIM's report "Digital pulmonary rehabilitation" (2024, https://zenodo.org/records/16411785).

## Orientation

| Tab | Role |
|---|---|
| Key | Colour key only. The paragraph in it describes another AIM model (radio shows, Rwanda), not this one. No calculations, no units. |
| Nepal myCOPD partnership model | The model for Nepal with the existing app: costs, effects per person, number of people reached, results. |
| Thailand myCOPD partnership mod | The same for Thailand, with one more row (145, share of the country reached). |
| India myCOPD partnership model | The same for India, with the same extra row. |
| Nepal self-develop (video super | The same for Nepal with an app the charity develops itself. Adds a development cost and the cost of therapists. |
| old in person PR CEA | An earlier model of rehabilitation in person, in Nepal. Only Timeline reads it. |
| Timeline | An unfinished sheet: a discount rate, a row of years and three empty labelled rows. Nothing reads it. |
| Standard inputs  tools  resourc | AIM's shared inputs and small calculators. No other tab reads it, and the calculators show `#N/A` because no country is chosen. |
| Standard inputs | A shorter copy of the shared inputs. No other tab reads it. |
| GBD data | Pasted disease-burden data. Its 33,043 formulas only join place and cause into lookup keys, and no other tab reads it, so it has no units. |
| Other data tables | Pasted tables side by side: population, birth rates, population growth, price levels and median incomes by country, and a wage calculated from the last two (column AH). The Thailand tab reads its population here; other tabs hold typed copies. |

**Output cells:** dollars per DALY averted, with DALYs per 1,000 dollars in the row below: `Nepal myCOPD partnership model!B200:B201`, `Thailand myCOPD partnership mod!B201:B202`, `India myCOPD partnership model!B201:B202`, `Nepal self-develop (video super!B205:B206`. Six rows above each is the same result with the one-off costs of entering a country or developing the app added (for example `Nepal myCOPD partnership model!B194:B195`). With `recalc.py` use `--watch 'Nepal myCOPD partnership model!B194:B201'`, and likewise for the other tabs. The old tab's result is `old in person PR CEA!B172:B173`.

## Things to know

- Lower is better for dollars per DALY. The word "output" in column C marks the figure AIM's simulation software reads (`B201` in the Nepal tab).
- Each model tab has several result blocks: at full scale without discounting, in net present value with and without the one-off costs, for a charity that succeeds, and ignoring counterfactuals. The last block, "Charity costs and government costs", was left empty and shows `#DIV/0!`; nothing reads it.
- Only column B feeds the results. Column C names a distribution for the simulation software and columns D and E hold its 5% and 95% points. Columns K and L are the mean and median of that distribution. They are filled by one array formula in row 4, so they look like typed numbers. In 17 or 18 rows per tab the typed value in column B equals the mean in column K; it is a pasted copy and does not move when D or E change.
- In the three partnership tabs the only cost per patient that reaches the result is the app's running cost (`B61`). The rows on hospitals, therapists, programme staff and therapy sessions (41 to 60 and 62 to 68) are calculated but not used. In the self-develop tab the salaries and the therapy sessions are used, the count of hospitals is not.
- The four current tabs do not read each other: every shared assumption is typed in each. Rows line up between the Thailand and India tabs; the Nepal tab is one row shorter from row 145 on, and the self-develop tab is shifted by two to five rows.
- `recalc.py` reproduces 33,879 of the 33,884 formulas exactly. The other five are text cells under the results that name a row (`CELL`) and keep their stored values.
- `sources/` holds snapshots of two public spreadsheets this workbook cites. **One more is not public**, listed at the end of `sources/README.md`: the full table of population growth rates cited in `Other data tables!K3`. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
