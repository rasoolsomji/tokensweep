# Target: Ambitious Impact, 2023 SDG+ - Participatory learning and action PLA-MLH - CEA

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1LKt_FY1DvuNxOkd5EbRknxmAYGreZChCqTdJkpSMHT0
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that trains community health workers to run women's groups on maternal and newborn health (participatory learning and action, PLA). It is worked out separately for Sierra Leone, Nigeria and Guinea.
- It is linked from AIM's report "Participatory Learning and Action groups" (February 2024, https://zenodo.org/records/22211689). The workbook was corrected in August 2024; its `Update change log` tab says what changed.

## Orientation

| Tab | Role |
|---|---|
| Key | Explains the tabs and the layout of AIM's CEA template, with example rows. Read it first. Its few formulas belong to the examples, and some show errors. |
| Update change log | The August 2024 corrections, with the old and new headline results of all six CEA tabs side by side. |
| Sierra Leone CEA | The model for Sierra Leone: reach, costs, benefits per birth (mothers, newborns, children after the first month, stillbirths), results. Feeds Training timelines and Update change log. |
| wo <5 Sierra Leone CEA | The same without the benefit to children after the first month of life ("without under-five"), which AIM considers quite uncertain. |
| Nigeria CEA, wo <5 Nigeria CEA | The same pair for Nigeria. |
| Guinea CEA, wo <5 Guinea CEA | The same pair for Guinea. |
| Training timelines | Facilitators to be trained each year, one block per country, years 1 to 124. Reads the three main country tabs and feeds the training costs of all six CEA tabs. |
| Standard inputs  tools  resourc | AIM's shared inputs. Rows 27 to 34, DALYs per death by age at death, feed the CEA tabs. The rest (a price converter, wages, a conversion from income to DALYs) is not read by them. |
| GBD data | Pasted disease-burden data. Its 33,043 formulas only join place and cause into lookup keys, and no other tab reads it, so it has no units. |
| Other data tables | Pasted tables side by side: population, birth rates, population growth, price levels and median incomes by country, and a wage calculated from the last two (column AH). The CEA tabs look up population, birth and growth rates here. |

**Output cells:** `Update change log!B20:G20`, dollars of charity cost per DALY averted, one per CEA tab. They repeat `B263` of the three main country tabs and `B247` of the three "wo <5" tabs. Use `--watch 'Update change log!B20:G20'` with `recalc.py`. The rows below those cells give the cost per life saved.

## Things to know

- Lower is better. The unit is US dollars per DALY; the row below each result gives DALYs per 1,000 dollars.
- Each CEA tab has several result blocks: at full scale without discounting, in net present value (the headline), for a charity that succeeds, and ignoring counterfactuals.
- Only column B feeds the results. Column C names a distribution for AIM's Monte Carlo software and columns D to H hold its 5% and 95% points and other parameters. Columns K and L are the mean and median of that distribution. They are filled by one array formula in row 4, so they look like typed numbers, and they show `#N/A` where the distribution type is not one the formula knows. Nothing in column B depends on them.
- The rows of the Nigeria and Guinea tabs match each other. The Sierra Leone tabs differ by up to two rows in the first half, because they hold the two discount rates in rows 16 and 17 and the others hold them further down. The "wo <5" tabs lack a block of rows and end 16 rows earlier.
- The "wo <5" tabs have their own copies of the entered values, but take the number of facilitators from Training timelines, which reads the main tab of that country. A change to the reach in a main tab therefore moves the "wo <5" result a little.
- The Key tab says that AIM later preferred lay workers to the community health workers modelled here, and did not expect that to change the result much.
- In `wo <5 Sierra Leone CEA`, apostrophes in the text are followed by a stray `XXXX`. No formula contains it.
- Column P of the country tabs records values that were replaced ("Was: ...") in the August 2024 update.
- `recalc.py` reproduces 35,897 of the 35,903 formulas exactly. The other six are text cells under the results that name a row (`CELL`) and keep their stored values.
- `sources/` holds snapshots of two public spreadsheets this workbook cites. **Two more are not public**, listed at the end of `sources/README.md`: GiveWell's analysis of urban and rural mortality, behind the rural adjustment in row 172 (row 169 of the "wo <5" tabs), and the full table of population growth rates cited in `Other data tables!K3`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
