# Target: Cohort-State Population [August 12, 2024 copy]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/10FYogDtnL45YVMZ5H_YyHU7mb6PPaQ2B
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

New Incentives' own survey data, as copied on 12 August 2024: vaccination coverage by state and cohort, ward populations, survey dates and caregivers' answers about vaccination.

## Where it is used

No typed number in a current model could be matched to a cell of this workbook.

**Output cells:** none identified. Judge impact by the final rows of the calculation tabs.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Coverage by State | 332 formulas, 945 cells | Cohort Coverage, Survey Dates |
| Cohort Coverage Revision_202310 | 273 formulas, 1,183 cells | - |

Pasted data or text, no calculations: read.me (46 cells), Cohort Coverage (4,160 cells), Population (22,599 cells), State Population (1 cells), Survey Dates (565 cells), Vitamin A data by Cohort (512 cells), Caregiver Perceptions of Immuni (7 cells), Sheet16 (4 cells), CP1. Vaccination Reason (1,554 cells), CP2. Reasons for Missed Vaccine (2,406 cells), CP3. Vaccination Risks (2,673 cells), CP4. Vaccination Benefits (1,690 cells), CP5. Vaccination Sentiment (1,108 cells), Cohort Coverage Revision_202305 (1,090 cells).

## Things to know

- Only `Coverage by State` and `Cohort Coverage Revision_202310` hold formulas; the other tabs are New Incentives' data, pasted. `read.me` describes them.
- The New Incentives model cites it for the years of New Incentives' coverage surveys (`Inputs` rows 43 and 44).
- `recalc.py` reproduces 533 of the 605 formulas exactly. The other 72 use `XLOOKUP` over joined columns or return several columns, which it does not evaluate; they keep their stored values.
