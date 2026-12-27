# Target: Facility-based MNH BOTEC (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1uUsn9jXnrq2XP0u40mIHo41KCtlo06uo49_apW4L14k
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- This back-of-the-envelope calculation estimates the cost-effectiveness of training health workers in facilities to give better care to mothers and newborns (MNH: maternal and newborn health). The note on `CEA!A1` says its ten countries are examples: those with the highest estimated newborn mortality in facilities.
- The workbook carries no date of its own. The note on `Supplementary!A10` cites a page viewed on 13 April 2022.
- GiveWell's page [Valuing Contraception](https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/valuing-contraception) links it as a source. The target `givewell-contraception-value` takes its value for a maternal death from here.

## Orientation

| Tab | Role |
|---|---|
| Summary | A shortened version of CEA, one column per country. It takes its inputs from CEA and works out the result again. Nothing reads it. |
| CEA | The model, one column per country (B to K). Costs, then newborn deaths, fresh stillbirths and maternal deaths averted, then adjustments and results. |
| Effect size | Hidden, no units. Reads a tab that is not in this workbook, so every formula shows `#REF!`. |
| Randomized Studies | Hidden, no units. A table of trials with effect sizes and notes. |
| Supplementary | Side calculations for CEA: cost per delivery (rows 2 to 11), share of newborn deaths that are early (13 to 17, one column per country), downside adjustments (19 to 38), excluded effects (40 to 47), leverage and funging (49 to 94). |
| RFMF | Room for more funding: births, avertable deaths and yearly funding need for 56 countries, with totals for the top 3, 5 and 10 in columns O to Q. Nothing reads it. |
| Source_data | Pasted UNICEF data, one row per country and indicator. No formulas. Feeds CEA and RFMF. It has one unit, as pasted data. |
| RFMF_Source_data | Hidden, no units. A second pasted UNICEF table with fewer indicators. No formulas, and nothing reads it. |
| Backup of BOTEC | Hidden, no units. A separate calculation for scaling up a programme in Uganda. Some cells show `#REF!` because they read a tab that is not in this workbook. |
| Cost studies | Hidden, no units. Text notes on two studies. |

No visible tab reads any of the hidden tabs, so they were left out of the units.

**Output cells:** `CEA!B120:K120`, cost-effectiveness in multiples of GiveDirectly's cash transfers after all adjustments, one per country. `Summary!B45:K45` reaches the same figures in fewer steps. `CEA!B86:K86` (cost per death averted, after downside adjustments) and `RFMF!Q2:Q4` (yearly funding need in millions of dollars) are further results. Use `--watch 'CEA!B120:K120' 'Summary!B45:K45'` with `recalc.py`.

## Things to know

- Columns B to K in `CEA` and `Summary` are Afghanistan, Central African Republic, Côte d'Ivoire, Guinea-Bissau, Lesotho, Liberia, Nigeria, Pakistan, Sierra Leone and South Sudan. Most inputs are the same in every column; the country figures come from `Source_data`.
- The number of pregnancies (`CEA` row 8) is a round 100,000 in every column. The note on it calls the size arbitrary.
- `CEA` and `RFMF` look up `Source_data` by country and indicator name joined together, so both names must match the pasted text exactly. `Supplementary` rows 15 to 17 are looked up by the country names in row 14, which are in a different order from those in `CEA`.
- Results are in multiples of GiveDirectly's value, 0.00335 units of value per dollar, typed inside the formulas (`CEA` rows 80, 90, 98 and 120, `Summary` row 39).
- `Supplementary` works out leverage and funging once, from the costs in column B of `CEA`, and `CEA` uses that result for every country.
- `RFMF` rows 2 and 3 (Mauritius and Seychelles) show `#N/A`, because `Source_data` has no figure for births in facilities there. The totals in columns P and Q start at row 4 and do not read them.
- `recalc.py` reproduces all 1,734 formulas exactly, hidden tabs included.
- `sources/` holds snapshots of four public spreadsheets this workbook cites. The effect sizes and the validity adjustments in `CEA` cite GiveWell's evidence review (folder `1zlHPdWDUP`). Four more cited workbooks could not be downloaded, listed at the end of `sources/README.md`. Only the hidden tab `Backup of BOTEC` cites them, so no unit depends on them.
