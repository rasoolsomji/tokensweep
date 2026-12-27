# Target: Ambitious Impact, 2024 SDG – CEA – #26 Livelihoods evaluator (income and growth) new

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1YGItQcdngy4HXZw-oUjlOWTVgO06UseqXQ9TkO3XSJo
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of founding a charity evaluator that moves donations to non-profits which raise incomes. It is not tied to a country. The evaluator's costs and money moved are taken from the records of three existing evaluators.
- It is linked from AIM's report "Livelihoods-focused Non-profit Evaluator" (February 2025, https://zenodo.org/records/16411832). An earlier copy of the workbook is also public; this is the later one, hence "new" in the title.

## Orientation

| Tab | Role |
|---|---|
| Intro | What AIM's models are for, and the colour key. No calculations, no units. |
| Main CEA | The model over the evaluator's first five years: assumptions, operating costs, money moved, a year-by-year timeline (rows 42 to 58) and the results (rows 60 to 73). |
| Main CEA - Alt Data | The same model over 16 years instead of five, with its own copies of the entered assumptions. |
| Reference Evaluator Financials | Money moved (rows 8 to 31) and operating costs (rows 33 to 56) of GiveWell, Giving Green and Animal Charity Evaluators: by calendar year, in current and in 2023 US dollars, then lined up by year since each one began. The mean rows (30 and 55) feed both CEA tabs. |
| Probability of Success | Three rough estimates of the chance that the evaluator succeeds, and their average (`B7`). Feeds both CEA tabs. |
| US GDP deflator | Quarterly deflator values, yearly averages and the factor that converts each year to 2023 dollars (column G). Feeds Reference Evaluator Financials. |

**Output cells:** `Main CEA!B73`, US dollars (2023) per DALY-equivalent, weighted by the chance of success; `Main CEA!B66` is the same figure assuming success. `Main CEA!B71:B72` give the expected result per income doubling and per 1,000 dollars. `Main CEA - Alt Data!B95` is the 16-year counterpart of `B73`. Use `--watch 'Main CEA!B62:B73' --watch 'Main CEA - Alt Data!B95'` with `recalc.py`.

## Things to know

- Lower is better for the "USD / ..." rows and higher is better for "Income Doublings per 1000 USD". An income doubling is converted to DALYs with the ratio in `Main CEA!B8`.
- **Changes to costs or money moved do not reach the results in `recalc.py` by themselves.** The timeline picks them up with a `VLOOKUP` that uses approximate matching (rows 44, 45, 52 and 53; rows 66, 67, 74 and 75 in the Alt Data tab), which the tool does not support. To see such an effect, replace those formulas in the same command with an exact match, which gives the same stored values: for example `--set 'Main CEA!C44:G44==VLOOKUP(C43,$A$19:$B$23,2,FALSE)' --set 'Main CEA!C52:E52==VLOOKUP(C43,$A$19:$B$23,2,FALSE)'` together with your change to a cost. In the Alt Data tab the `HLOOKUP`s in `B19:B34` and `B47:B62` are not supported either. Changes to the probability of success or to the value of an income doubling do carry through.
- Results use `NPV` over whole rows, such as `NPV($B$7,44:44)`. The text in columns A and B is ignored.
- In Reference Evaluator Financials, some formulas carry their explanation inside `N("...")`, which adds zero. Columns E to U are the years 2007 to 2023 in the upper rows of each block and years 1 to 17 since the start in the lower rows. `U30` and `U31` show an error because no evaluator has a 17th year; nothing reads them.
- The colour key in the Intro tab (input, subjective judgement, imported, calculation) cannot be seen in the snapshot, which does not record cell colours.
- The Intro tab says AIM puts comparability between its models before accuracy and reuses similar figures across them. Shared default inputs, such as the 4% discount rate, are deliberate.
- `recalc.py` reproduces 1,066 of the 1,152 formulas exactly. The other 86 are the approximate `VLOOKUP`s and the `HLOOKUP`s above and keep their stored values.
