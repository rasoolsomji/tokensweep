# Target: Founders Pledge, Impact over time (climate philanthropy, January 2021)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1g77AgrZaYC_glnCrUPQ1Ets4xbEKtBDV5sTv_x_klKw
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model asks how the value of a donation to US-focused climate philanthropy changes with the year in which it is spent, from 2020 to 2030. It combines general trends (carbon lock-in, policy stickiness, growth of the field, learning) with the chances of different election results in the United States.
- It is linked from [The implications of Biden's victory for impact-focused climate philanthropy](https://www.founderspledge.com/research/the-implications-of-bidens-victory-for-impact-focused-climate-philanthropy) (4 January 2021). The probabilities are judgements of that time, made before the results of the Georgia Senate run-offs were known.

## Orientation

| Tab | Role |
|---|---|
| Base | Yearly rates by which impact rises or falls, guessed by two researchers and averaged, and what they imply for each year to 2030. Feeds Integrated view. |
| Politics | Probability of each kind of government for each year from 2021 to 2030 (rows 7 to 16), worked out from the entered probabilities and reasoning in rows 20 to 74. Feeds Leverage. |
| Value | Points for how much climate policy each kind of government makes possible: policy leadership plus energy innovation. Feeds Leverage. |
| Leverage | Copies the probabilities and values (rows 3 to 20), adds entered factors for special moments (rows 22 to 32) and for how open politics is to influence in each year (rows 35 to 45), and multiplies them into an expected value per year (`I62:I72`). Feeds Integrated view. |
| Integrated view | Brings the yearly trend from Base and the expected value from Leverage together, for three comparisons and two sets of guesses. |

**Output cells:** `Integrated view!C34:H44`, the expected return in each year relative to 2021 (2021 = 1, no other unit). The workbook's main charts plot columns G and H. Use `--watch 'Integrated view!C34:H44'` with `recalc.py`. Row 35 is 2021 and is always 1. `Leverage!I62:I72` holds the political part alone, in points.

## Things to know

- Nothing here is in tonnes of CO2 or dollars. The points in `Value` and `Leverage` only have meaning relative to each other.
- In `Integrated view`, columns C and D leave out the investment and behaviour variables, E and F compare with investing to give later, and G and H compare with holding the money without investing it. The first of each pair is the conservative guess, the second the best guess.
- In `Base`, column I holds the direction of each factor: 1 if it favours giving later, -1 if it favours giving earlier. The rates themselves are entered without that sign. Columns J and K are for investing to give later, L and M for giving later with a low return.
- `Base` holds the yearly path twice: rows 19 to 31 for the best guess and rows 76 to 88 for the conservative guess, one column further right. Rows 32 to 75 are empty.
- In `Politics` and `Leverage`, columns B and C are who holds the presidency and columns D to G are the state of Congress and the presidency together. Each group sums to 1 on its own (`Politics` column I checks the second). `Leverage` adds the value of both groups.
- In `Leverage`, the cycle factors in `K35:K45` are typed. Columns N to S beside them hold a small calculation, normalised to 2021.
- The seven charts in the workbook are not in the snapshot.
- `recalc.py` reproduces all 881 formulas exactly.
- `sources/` holds a snapshot of the one public spreadsheet this workbook cites, "georgia", behind `Politics!B23`. The other links in `Politics` column C go to Google Docs, which are not included.
