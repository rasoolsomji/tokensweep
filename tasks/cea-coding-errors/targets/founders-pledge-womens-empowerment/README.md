# Target: Founders Pledge cause area report on Women's Empowerment: cost-effectiveness analyses (2018 to 2019)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1kPqBeHN3b7tq9gxho-9M7VGCuO-14CCI1YEsywmy66E
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- Four small, separate models of charities: StrongMinds (group therapy for depression), Bandhan's Targeting the Hardcore Poor programme (THP, India), Village Enterprise (Uganda) and No Means No Worldwide (preventing sexual assault).
- It is linked from the [Women's Empowerment cause area report](https://www.founderspledge.com/downloads/fp-womens-empowerment) (PDF, last updated May 2019). Its data were gathered in 2018. It reflects the judgement of that time and is not Founders Pledge's current view of these charities.

## Orientation

| Tab | Role |
|---|---|
| StrongMinds | From the fall in depression scores (PHQ-9) to DALYs averted and cost per DALY. |
| Bandhans THP programme | From consumption gains measured up to 10 years after the programme to the cost of doubling one person's consumption for one year. |
| Village Enterprise | The same method for a similar programme, with shorter follow-up. |
| No Means No Worldwide | From the fall in the rate of sexual violence in three studies to the cost per assault prevented. |

The tabs do not read each other.

**Output cells:** each tab ends in its own unit, always in US dollars, so the tabs cannot be compared directly. Use these with `recalc.py`:
- `--watch 'StrongMinds!B14:D15'`: cost per DALY averted, and per year of severe major depressive disorder prevented.
- `--watch 'Bandhans THP programme!B25:D25'` and `--watch 'Village Enterprise!B16:D16'`: cost to double consumption for one person for one year.
- `--watch 'No Means No Worldwide!B9:D9'`: cost per case of sexual assault prevented.

## Things to know

- Columns B, C and D are the conservative, best guess and optimistic estimates. An input that is the same for all three is entered once, in column C, and the formulas in B and D read it from there.
- Column E names the source; columns F and G hold further sources. Much of the reasoning is in cell notes.
- Several inputs cite private correspondence or files in Google Drive, which are not included.
- `recalc.py` reproduces all 77 formulas exactly.
- `sources/` is empty: the workbook cites no public spreadsheets.
