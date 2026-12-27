# Target: Ambitious Impact, Lesson plans CEA

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1qp0I0djz4P3lFmQXKjkBtRi2ECpNEkLMX_0bfcx80gM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that introduces structured lesson plans in primary schools: a one-year pilot in private schools, then scale-up in government schools. It is worked out for Rwanda and for an average country in Sub-Saharan Africa (SSA).
- It is linked from AIM's report "Structured pedagogy to improve education quality" (2024, https://zenodo.org/records/22211748).

## Orientation

| Tab | Role |
|---|---|
| Summary | Costs, benefits, benefit-cost ratio (BCR) and dollars per DALY-equivalent for the two cases and their average, read from the two CEA tabs. |
| CEA (Rwanda) | The model for Rwanda: inputs (rows 2 to 66), method 1 based on individual incomes (rows 69 to 89), method 2 based on national growth (rows 91 to 107), and the two combined (rows 109 to 126). |
| CEA (SSA) | The same for the average SSA country. Takes the weights of the two methods from the Rwanda tab. |
| Calculations | Inputs worked out from the literature. The CEA tabs read four results: growth per year (`D98`), teacher absence (`D124`), years to model (`A128:A132`) and delay (`A136:A138`); the SSA tab also reads the average population (`B190`). |

**Output cells:** `Summary!B4:D4`, benefit-cost ratio, and `Summary!B5:D5`, dollars per DALY-equivalent, for Rwanda, the SSA average and the mean of the two. Use `--watch 'Summary!B4:D5'` with `recalc.py`.

## Things to know

- Higher is better in row 4 of Summary, lower is better in row 5.
- In the CEA tabs, inputs and results are in column B; the yearly timelines run from column B (year 1) to AL or AM (year 37 or 38).
- The benefit of the two methods is averaged with the weights in rows 110 to 112 of `CEA (Rwanda)`, the mean of two people's judgements. A note beside them says that the growth method gets more weight on purpose, to keep the estimate conservative. Column F of the combined block is a second set of weights to play with; Summary does not read it.
- The SSA tab has two more input rows than the Rwanda tab, so its rows are shifted by two from row 24 to the weights. From row 116 on the two tabs line up again.
- Method 1 uses a discount rate of 1% and method 2 a rate of 4%. The note beside the 1% rate says why.
- `Calculations` reads the effect size and the delay from the Rwanda tab only, so the growth figure in the SSA case rests on the Rwandan values. The averages of schooling and test-score effects in rows 16, 23 and 67 are for reference: the income effect in the CEA tabs is typed (10%, the low end of one study, as its note says).
- Rows 101 to 112 of `Calculations` are headed "OLD NOTES TO BE IGNORED". Nothing outside them reads them.
- `recalc.py` reproduces all 798 formulas exactly.
- `sources/` holds snapshots of the four public spreadsheets this workbook cites, by GiveWell and by other groups that modelled education programmes. No cited spreadsheet is missing.
