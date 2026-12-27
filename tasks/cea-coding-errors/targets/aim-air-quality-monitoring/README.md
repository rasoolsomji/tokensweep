# Target: Ambitious Impact, "#27 AQ monitoring CEA"

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1wHSuuPQz0fHfFzWPiWjGIG88SYTkvQmix-o12F3KYLU
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a new charity would achieve by supporting local groups that measure air quality and campaign for cleaner air in cities in low- and middle-income countries. It has two pathways ("ToC", theory of change): more groups win funding, and funded groups are more likely to succeed.
- It is linked from Ambitious Impact's report "Strengthening Air Quality Monitoring and Advocacy in Low- and Middle-Income Countries" (https://zenodo.org/records/16410801).

## Orientation

| Tab | Role |
|---|---|
| Key | Describes the tabs, columns and colours of Ambitious Impact's template. The numbers in it are examples. Read it first. |
| Summary | Brings the results of the two pathways and the climate estimate together. |
| ToC #1 More local groups | Model of the first pathway: training so that more local groups win grants. Feeds the other model tabs. |
| ToC #2 Stronger local teams | Model of the second pathway: support so that funded groups are more likely to bring pollution down. Takes many inputs from ToC #1. |
| GHG BOTEC | Quick estimate of the CO2 averted alongside the fine-particle pollution (PM2.5). Feeds Summary. |
| OLD 2023 CEA (hidden) | Unfilled copy of an older template. Read by no other tab. No units. |
| Cities | Twenty cities and their populations. The geometric mean feeds both pathways. |

**Output cells:** `Summary!G2:G4`, US dollars per DALY averted over the charity's life (first pathway, second pathway, both), and `Summary!D6`, US dollars per ton of CO2 averted. Use `--watch 'Summary!G2:G4' 'Summary!D6'` with `recalc.py`.

## Things to know

- In all output cells lower is better. The results are costs per unit of benefit, not multiples of a benchmark.
- `Summary` columns B to D describe one year at full scale. Columns E to G are discounted totals over the years the charity is modelled to run (8 years). The "Total GHD" row adds the DALYs of both pathways and counts the cost once.
- The tab name `ToC #2 Stronger local teams ` ends with a space. Keep it when you name the tab to a tool.
- Each pathway tab works out the discounted totals twice: with closed formulas under "Timing to scale and discounting", and year by year under "Timeline check". The final result (`R4`) uses the timeline. A cell beside each total says "ERROR" if the two disagree.
- Discounting is written as `(1 - rate)^years` throughout.
- Chance of success is set to 100% in both pathways. The authors put the chance that a local group brings pollution down into the effect size instead, and model the effect as a number of years by which change comes sooner.
- Columns I to L of both pathway tabs are an optional uncertainty section. Column K uses random numbers and has `#REF!` cells. No result reads it. The `#DIV/0!` cells further down belong to an optional section on costs to governments that was left unfilled, and "Combining estimates" holds placeholders such as 99999.
- Suggested defaults in square brackets, such as "[Suggest: $130,000]", are part of the template. The authors say in `Key` that they use shared default values across models so that ideas can be compared.
- `recalc.py` reproduces 1,555 of the 1,568 formulas exactly. The other 13 (random numbers in column K, `LOG10` in the placeholder rows, and one cell in the hidden tab) keep their stored values.
- `sources/` holds a snapshot of 1 public spreadsheet this workbook cites, the "Pure Earth BOTEC", named in the note beside `ToC #2 Stronger local teams !B66`. One more is not public: an example named in `Key`, behind no value in the model.
