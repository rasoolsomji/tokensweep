# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1VeY5SLEGf` | [GiveWell copy of New Incentives VAS data Cohort-State Population File [August 15 2023] (public)](https://docs.google.com/spreadsheets/d/1VeY5SLEGfz6Y1n55yoqbjDqRzL8ioiTatGyuMBbrLxM) | read.me (34), Coverage by State (518), Cohort Coverage (2085), Cohort Coverage Revision_202305 (1090), Population (15732), State Population (1), Survey Dates (228), Vitamin A data by Cohort (325), Caregiver Perceptions of Immuni (7), Sheet15 (4), CP1. Vaccination Reason (996), CP2. Reasons for Missed Vaccine (1488), CP3. Vaccination Risks (1704), CP4. Vaccination Benefits (1021), CP5. Vaccination Sentiment (695) | VAS coverage!N8 |
