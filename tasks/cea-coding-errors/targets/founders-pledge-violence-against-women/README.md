# Target: Founders Pledge, BOTEC: VAWG impacts (August 2024)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1mvL49ESIGLWWQc3ugH8DhDfpmeThZv1uV1xu1jdxhGY
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- A back-of-the-envelope calculation (BOTEC) of the harm done by one year of violence against women and girls (VAWG), mostly intimate partner violence (IPV): physical health, mental health and income, for the woman and for children in the household. It is about low-income settings, mainly in Africa, and not about one country.
- It is linked from [Violence Against Women and Girls](https://www.founderspledge.com/research/violence-against-women-and-girls) (August 2024), which quotes its result as 1.2 WELLBY-equivalents per year, with a range of 0.1 to 9.7.

## Orientation

| Tab | Role |
|---|---|
| Sheet1 | The version whose results the report quotes. Rows 2 to 51: harm to the woman. Rows 53 to 90: harm to children. Rows 92 to 96: the total. Rows 98 to 130: how the total splits up, with checksums. |
| Sheet2 | Another version of the same calculation, with some different inputs and two extra blocks (rows 75 to 106) on the child's own risk of becoming a victim or a perpetrator later. Total in row 127, split in rows 129 to 161. |

The two tabs do not read each other, and most rows of Sheet2 sit two rows higher than the same row in Sheet1, up to the extra blocks.

**Output cells:** `Sheet1!B96:D96`, the burden of one year of VAWG in WELLBY-equivalents (low, best guess, high). `Sheet2!B127:D127` is the same figure in the other version. Use `--watch 'Sheet1!B96:D96'` with `recalc.py`, and `--watch 'Sheet2!B127:D127'` for units in Sheet2.

## Things to know

- Columns B, C and D are the low bound, best guess and upper bound. In a few rows a smaller number gives the larger harm (for example the length of the relationship), so the low column holds the higher input there. Column E is the unit, F the source and G notes.
- Burdens are added up in WELLBYs. The conversions are typed inside the formulas: 3.82 WELLBYs per DALY, 1.9 per income doubling, and 41.1 DALY-equivalents per adult death.
- Many inputs are labelled as subjective estimates.
- The best guess total, 1.214, is typed into the formulas of `targets/founders-pledge-violence-prevention`, which compares interventions against VAWG. Nothing recalculates there when this workbook changes.
- "CE" in the notes is Charity Entrepreneurship.
- `recalc.py` reproduces all 419 formulas exactly.
- The one spreadsheet this workbook cites, Charity Entrepreneurship's VAWG CEA (behind `Sheet1!G18` and `Sheet2!G16`), is public but **no copy of it is kept here**; `sources/README.md` has its address. A typed value whose row cites it cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
