# Target: Founders Pledge, BOTEC: VAWG interventions (August 2024)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1Hp-BslT_Nh4Ky1LLGU7ojXk7SFsMeGMbEWKhV2oxZAs
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- A back-of-the-envelope calculation (BOTEC) that compares five ways of reducing violence against women and girls (VAWG), measured as years of intimate partner violence (IPV) avoided for 500,000 US dollars.
- It is linked from [Violence Against Women and Girls](https://www.founderspledge.com/research/violence-against-women-and-girls) (August 2024). The report says it should not be taken literally.

## Orientation

| Tab | Role |
|---|---|
| Sheet1 | The whole model. One row per intervention (2 to 6): Community Activist Social Empowerment, edutainment, legal land ownership reform, cash transfers, alcohol tax. Columns B to G and K are inputs; H to J and L to O are calculated. |

**Output cells:** `Sheet1!N2:N6`, US dollars per WELLBY-equivalent, and `Sheet1!O2:O6`, the same as a multiple of GiveDirectly's cash transfers. Use `--watch 'Sheet1!N2:O6'` with `recalc.py`.

## Things to know

- The reasoning behind almost every input is in the cell notes. Read them with the numbers.
- Three constants are typed inside the formulas: 500,000 dollars of spending (column N), 1.214 WELLBY-equivalents per year of IPV (column M) and 171 dollars per WELLBY for GiveDirectly (column O).
- The 1.214 comes from `Sheet1!C96` of the workbook in `targets/founders-pledge-violence-against-women`. An error inside that workbook belongs there.
- Column E is 100% where the measured effect in column B is for all women and not only for those already experiencing IPV. Column F is 100% for programmes that are delivered directly, and lower for campaigns to change a law.
- `recalc.py` reproduces all 36 formulas exactly.
- `sources/` holds a snapshot of one public spreadsheet this workbook cites, the one in `targets/founders-pledge-violence-against-women`. **Two more are not here**: Charity Entrepreneurship's VAWG CEA behind `Sheet1!B2`, whose snapshot is in `targets/aim-violence-against-women`, and the calculation of the effect of alcohol tax behind `Sheet1!B6`, which is not public. Both are listed at the end of `sources/README.md`. `whence.py` searches neither: compare `B2` by hand, and do not call `B6` stale or mistyped on the ground that `whence.py` finds nothing.
