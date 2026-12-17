# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `10FYogDtnL` | [Cohort-State Population [August 12, 2024 copy]](https://docs.google.com/spreadsheets/d/10FYogDtnL45YVMZ5H_YyHU7mb6PPaQ2B) | read.me (46), Coverage by State (945), Cohort Coverage (4160), Population (22599), State Population (1), Survey Dates (565), Vitamin A data by Cohort (512), Caregiver Perceptions of Immuni (7), Sheet16 (4), CP1. Vaccination Reason (1554), CP2. Reasons for Missed Vaccine (2406), CP3. Vaccination Risks (2673), CP4. Vaccination Benefits (1690), CP5. Vaccination Sentiment (1108), Cohort Coverage Revision_202305 (1090), Cohort Coverage Revision_202310 (1183). Links: gid 262571541 is "Cohort Coverage" | Cohort Coverage NI!A1, Coverage by cohort!A1, Coverage by cohort!X2, Coverage by cohort!X42 |
