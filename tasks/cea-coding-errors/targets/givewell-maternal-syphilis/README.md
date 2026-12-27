# Target: Maternal syphilis cost-effectiveness analysis for Zambia and Cameroon (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1mR8KHlwSg1F8Zh-FC96Hec1a7jlF2QVmPBHoP7v6owo
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- This model estimates the cost-effectiveness of Evidence Action's technical assistance to the governments of Zambia and Cameroon, to replace HIV tests in antenatal care with dual HIV/syphilis tests and to treat more of the women who test positive.
- GiveWell's page on [the July 2022 grant](https://www.givewell.org/research/grants/evidence-action-syphilis-july-2022) links it.

## Orientation

| Tab | Role |
|---|---|
| Summary CEA | A shortened version of Main CEA, in yearly averages over 10 years. It takes its inputs from Main CEA and Treatment effects and works out the result again. Nothing reads it. |
| Main CEA | The model: number of women screened and treated with and without the programme, benefits, costs, leverage and cost-effectiveness. Notes in column E. |
| Treatment effects | How often maternal syphilis leads to each bad outcome and how much treatment helps, before (rows 3 to 12) and after (rows 30 to 39) adjustments. The adjusted rows feed both other tabs. Rows 41 to 47 hold test-accuracy figures. |

**Output cells:** `Main CEA!B2:D2`, cost-effectiveness in multiples of GiveDirectly's cash transfers, for the whole grant, Zambia and Cameroon. `Main CEA!B122:D122` is the cost per life saved, where lives include miscarriages and stillbirths. `Summary CEA!B46:C46` and `Summary CEA!B52` reach the multiples by the shorter route. Use `--watch 'Main CEA!B2:D2' 'Summary CEA!B46:C46' 'Summary CEA!B52'` with `recalc.py`.

## Things to know

- The columns differ between tabs. In `Main CEA`, B is the whole grant, C is Zambia and D is Cameroon. In `Summary CEA`, B is Zambia and C is Cameroon.
- Column B of `Main CEA` is filled only for budgets, totals and shares of benefits; most rows are blank there.
- Impact is modelled over 10 years: a five-year grant period (`Main CEA` row 41) and five years after it (row 37).
- Results are in multiples of GiveDirectly's value, 335 units of value per $100,000 (`Main CEA` row 116). `Summary CEA` row 46 has the same figure typed inside its formula.
- Some notes in `Main CEA` column E mention Nigeria. This workbook has no Nigeria column.
- `Main CEA` rows 29 and 30 are not used in the result, as the note on row 30 says.
- `Main CEA!C82:D82` (benefits to later pregnancies) is typed from GiveWell's model of the same programme in Liberia, which is in `sources/`. A later model for Liberia is a target of its own (`givewell-syphilis-liberia`).
- Many inputs quote Evidence Action's scoping reports, survey reports or studies in a cell note. Read the note before judging a typed value.
- `recalc.py` reproduces all 185 formulas exactly.
- `sources/` holds snapshots of the three public spreadsheets this workbook cites.
