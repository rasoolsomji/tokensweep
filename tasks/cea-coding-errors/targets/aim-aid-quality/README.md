# Target: Ambitious Impact, "2024 - Replication - #18 Aid quality advocacy CEA"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1sW0erx-1KfTnJQKIAmDwlwZNUqyhsyj7i9dGcpIG2cU
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new policy charity would achieve by persuading donor governments (New Zealand, Sweden, Australia) to spend one average-sized grant on a more cost-effective programme. It has three versions of that programme: structured teaching plans, text-message vaccine reminders, and cash transfers.
- It is linked from Ambitious Impact's report "Aid quality advocacy" (https://zenodo.org/records/18788248).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, columns and colours of Ambitious Impact's template. The numbers in it are examples. Read it first. |
| CEA 1 - Education best buys | Main model for education, with separate results for the three donors. |
| CEA 2 - Health best buys | The same model for health, with separate results for the three donors. |
| CEA 3 - Cash | The same model for cash transfers. New Zealand only. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| BOTECs | Quick estimates, one row each, for the education grants that the new programme would displace. Rows 7 to 9 feed CEA 1. The rows below are blank forms. |
| NZ / Sweden / Australia Education Funding | Lists of each donor's education grants in US dollars, pasted from public aid databases. The average at the foot feeds CEA 1. |
| NZ / Sweden / Australia Health Funding | The same for health grants. They feed CEA 2, and New Zealand's also feeds CEA 3. |
| NEW median salaries | Median salary by country. The United States row feeds the costs of all three models, and three other rows feed BOTECs. |

**Output cells:** US dollars per DALY averted, once chance of success and the displaced grant are counted. Use them with `--watch` in `recalc.py`:

- Education: `'CEA 1 - Education best buys!B134'` (New Zealand), `B137` (Sweden), `B140` (Australia).
- Health: `'CEA 2 - Health best buys!B137'` (New Zealand), `B140` (Sweden), `B302` (Australia).
- Cash: `'CEA 3 - Cash!B113'` (New Zealand).

## Things to know

- In all of these cells lower is better. The results are costs per DALY, not multiples of a benchmark. The cell above each gives DALYs per $1,000.
- The template's final result (`R4`) is not used here. The authors stop at interim result 2 (`R2`) and say so in `A143` of CEA 1, `A142` of CEA 2 and `A118` of CEA 3: the cost-effectiveness they take for the programme already includes discounting. Everything below that line was left unfilled and shows `#DIV/0!`, except Australia's health result in rows 300 to 302 of CEA 2.
- The model does not work per person. The rows for variable costs and reach are empty, and the effect is the size of one average grant multiplied by DALYs per $1,000.
- From that effect the model takes away the DALYs of a real grant of similar size that the donor made. That grant is chosen by hand and described in the row above its figures.
- Other template sections are also left with placeholders: rows with labels in square brackets, and "Combining estimates" with values such as 99999. No result reads them.
- Columns I to L of the three models are an optional uncertainty section, and column K uses random numbers. No result reads them.
- `BOTECs` has `#REF!` cells in the columns for GDP and labour share, because the tabs they used are not in this workbook. The three rows that are used do not depend on them.
- `NZ Health Funding` holds a second list in columns F to H (rows 1001 to 1622). Its averages, in `H1623` and `H1624`, are read by nothing.
- Suggested defaults in square brackets, such as "[Suggest: $130,000]", are part of the template. The authors say in `Key` that they use shared default values across models so that ideas can be compared.
- `recalc.py` reproduces 3,016 of the 3,035 formulas exactly. The other 19 (random numbers in column K, `LOG10` in the placeholder rows, and one cell in the hidden tab) keep their stored values.
- `sources/` holds snapshots of 2 public spreadsheets this workbook cites: Ambitious Impact's "Lesson plans CEA" (behind `CEA 1!B36`) and Taimaka's malnutrition CEA (cited for `CEA 2!B124`). **3 more are not public**, listed at the end of `sources/README.md`: an example named in `Key`, the older vaccine reminder CEA (cited for `CEA 2!B36` and `B37`), and one cited for `CEA 2!B129`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
