# Target: GiveWell's summary of Malaria Consortium SMC Coverage Surveys [2022] (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1WqNL0PEA4cT470ALp0nItEEU8gM_IlhVNIJK1GqnFVE
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Summary of Malaria Consortium's chemoprevention coverage surveys, 2015 to 2021.

## Where it is used

No typed number in a current model could be matched to a cell of this workbook.

Typed on rows that cite this workbook but matching nothing in it: `givewell-smc` Inputs!H93. A row often cites several sources, so this alone is not a sign of an error.

**Output cells:** none identified. Judge impact by the final rows of the calculation tabs.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Results Analysis (2015-2021) | 555 formulas, 1,169 cells | Calculation Nigeria 2021 post-c, Results post-cycle coverage (20, Source 2018 SMC cycles received, Source 2018 post-cycle coverage, Source 2018 target population f, Source 2019 SMC cycles received, Source 2019 post-cycle coverage, Source 2019 post-round coverage, Source 2020 SMC cycles received, Source 2020 post-round coverage, Source 2021 SMC cycles received, Source 2021 post-round coverage |
| Results post-cycle coverage (20 | 40 formulas, 225 cells | Calculation Nigeria 2021 post-c, Source 2019 post-cycle coverage, Source 2020 post-cycle coverage, Source 2021 post-cycle and post |
| Results post-round coverage (20 | 53 formulas, 224 cells | Source 2019 post-round coverage, Source 2020 post-round coverage, Source 2021 post-cycle and post, Source 2021 post-round coverage |
| Results cycles per child (2019- | 81 formulas, 253 cells | Source 2019 SMC cycles received, Source 2020 SMC cycles received, Source 2021 SMC cycles received |
| Source 2021 post-cycle and post | 15 formulas, 263 cells | - |
| Calculation Nigeria 2021 post-c | 47 formulas, 219 cells | - |
| Source 2020 post-cycle coverage | 6 formulas, 182 cells | Calculation Nigeria 2020 post-c |
| Source 2020 post-round coverage | 4 formulas, 79 cells | - |
| Calculation Nigeria 2020 post-c | 25 formulas, 47 cells | Source 2020 post-cycle coverage |
| old Source 2020 SMC cycles rece | 24 formulas, 224 cells | - |
| Source 2019 post-cycle coverage | 3 formulas, 144 cells | Calculation Nigeria 2019 post-c |
| Calculation Nigeria 2019 post-c | 19 formulas, 37 cells | Source 2019 post-cycle coverage |
| Source 2019 post-round coverage | 24 formulas, 154 cells | Source 2019 post-cycle coverage |
| Source 2018 post-cycle coverage | 36 formulas, 154 cells | - |
| Source 2018 SMC cycles received | 51 formulas, 153 cells | - |

Pasted data or text, no calculations: Methods Mozambique post-cycle ( (62 cells), Methods Mozambique post-round ( (62 cells), Methods Burkina Faso post-cycle (120 cells), Methods Burkina Faso post-round (121 cells), Methods Uganda post-round (2021 (62 cells), Methods Uganda post-cycle (2021 (62 cells), Methods Chad post-cycle (2019-2 (120 cells), Methods Chad post-round (2019-2 (120 cells), Methods Nigeria post-cycle (201 (120 cells), Methods Nigeria post-round (201 (120 cells), Methods Togo post-cycle (2021) (62 cells), Methods Togo post-round (2020-2 (91 cells), Methods (2015-2018) (463 cells), Sources (2019-21) (27 cells), Source 2021 SMC cycles received (111 cells), Source 2021 post-round coverage (55 cells), Source 2020 SMC cycles received (74 cells), Source 2019 SMC cycles received (215 cells), Source 2018 target population f (67 cells).

## Things to know

- Many `Methods` and `Source` tabs are pasted text and tables. The calculations are in `Results` and `Calculation` tabs and in columns GiveWell added to some `Source` tabs.
- Four formulas import from workbooks that are not public.
- `recalc.py` reproduces 979 of the 983 formulas exactly. The other 4 keep their stored values.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
