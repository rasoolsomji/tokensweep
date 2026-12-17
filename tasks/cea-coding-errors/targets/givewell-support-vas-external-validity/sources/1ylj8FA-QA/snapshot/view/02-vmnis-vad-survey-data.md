# VMNIS VAD survey data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: WHO Vitamin and Mineral Nutrition Information System (VMNIS) database; all VAD results in children under 5 for relevant countries collected by either retinol-binding protein (RBP), serum or plasma retinol, or modified relative dose response (MRDR) methods; accessed April 29, 2022."
[2] A="Country" | B="Year" | C="Test type" | D="Age group" | E="Sample size" | F="VAD prevalence" | G="Notes on quality"
[3] A="Ghana" | C="RBP" [note] | D="6-59 mos" [note] | G="Nationally representative. Results adjusted for inflammation. Survey conducted towards the very end of the dry season with limited food availability, so results may be on high side of annual average." [note]
    B,E:F  entered values: B=2017, E=1165, F=0.208
[4] A="Ghana" | C="MRDR" [note] | D="18-59 mos" [note] | G="High quality testing conducted on a much smaller subsample of the 2017 national survey." [note]
    B,E:F  entered values: B=2017, E=149, F=0.067
[5] A="Zambia" | C="Serum retinol" [note] | D="6-72 mos" [note] | G="National survey, but participants were randomly selected out of polio vaccination clinic attendees, so it may be biased toward households with more health-seeking behavior. There appear to be some discrepancies in assessment of Vitamin A status of the samples. Values reported are corrected values (correction factor of 0.82 applied) due to discrepancies between analysis in Tropical Disease Research…" [note]
    B,E:F  entered values: B=1997, E=900, F=0.657
[6] A="Zambia" | C="Plasma retinol" [note] | D="6-59 mos" [note] | G="Result unadjusted for inflammation, but a partially adjusted result is available." [note]
    B,E:F  entered values: B=2003, E=659, F=0.54
[8] A="NOTE: the Ghana micronutrient survey references past VAD results not listed above. See cell note." [note]
```
