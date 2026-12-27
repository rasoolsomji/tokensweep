# Pakistan - No. of children dewo

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Pakistan"
[2] B="Islamabad Capital Territory (ICT)" | F="Khyber Pakhtunkhwa (KP)" | H="Punjab" | I="Sindh"
[3] B="January 2019 (wave 1)" | C="April 2019 (wave 2)" [note]
    D:I  entered values: D=2020, E=2021, F=2019, G=2021, H=2021, I=2021
[4] A="Total children reported dewormed" | D="Analysis not conducted for these rounds of deworming. This is because GiveWell is likely to discontinue support for the campaign in ICT. The ICT campaign is more expensive on a cost per child basis than other provinces in Pakistan, and therefore the data would not be generalizable." | I="Analysis not conducted for this round of deworming. This is because GiveWell is likely to discontinue support for the campaign in Sindh. The Sindh campaign uses a different delivery model to other provinces in Pakistan (with some community-based treatment), and therefore the data would not be generalizable." [note]
    B  ='2019 Pakistan targets and treat'!H22   <- as written in B4  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=110670
    C  ='2019 Pakistan targets and treat'!O22   <- as written in C4  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=89650
    F  ='2019 Pakistan targets and treat'!I46   <- as written in F4  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2705937
    G  ='Pakistan targets and treatment '!AE47   <- as written in G4  (pattern 4 of 5 in this row)  fmt #,##0
        values: G=3839905
    H  ='Pakistan targets and treatment '!AE69   <- as written in H4  (pattern 5 of 5 in this row)  fmt #,##0
        values: H=1607706
    E  EMPTY (no value, no formula)
[5] A="Targeted population"
    B  ='2019 Pakistan targets and treat'!E22   <- as written in B5  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=225387
    C  ='2019 Pakistan targets and treat'!L22   <- as written in C5  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=259762
    F  ='2019 Pakistan targets and treat'!F46   <- as written in F5  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=4318816
    G  =sum('Pakistan targets and treatment '!AA47)   <- as written in G5  (pattern 4 of 5 in this row)  fmt #,##0
        values: G=4296475
    H  =sum('Pakistan targets and treatment '!AA69)   <- as written in H5  (pattern 5 of 5 in this row)  fmt #,##0
        values: H=2016799
    D:E  EMPTY (no value, no formula)
[6] A="Coverage rate from survey" | C="N/A"
    B  entered values: B=0.79  fmt 0%
    F  =(0.74*1990+0.9*1428)/sum(1990,1428)   <- as written in F6  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.8068461088
    G  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1rvdlW8zYqVWeC_boJpYBxSWu2AFc7rtUsqtbnmEwHZs/", "'Results (Nigeria, Pakistan, Kenya 2021 CV)'!G26")   <- Google-only formula recovered from the export wrapper, as in G6; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7302084507
    H  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1rvdlW8zYqVWeC_boJpYBxSWu2AFc7rtUsqtbnmEwHZs/", "'Results (Nigeria, Pakistan, Kenya 2021 CV)'!G30")   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.7534876179
    D:E  EMPTY (no value, no formula)
[7] A="Adjustment factor"
    B,F:H  =1-((B4/B5)-(B6))/(B4/B5)   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.608888859, F=1.287768298, G=0.8170312425, H=0.945218264
    C  =median(B7,F7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.448328578
    D:E  EMPTY (no value, no formula)
[8] A="Adjusted number of children dewormed"
    B:C,F:H  =B4*B7   <- as written in B8  fmt #,##0
        values: B=178055.73, C=129842.657, F=3484619.884, G=3137322.353, H=1519633.074
    D:E  EMPTY (no value, no formula)
[10] A="Sources" | B="Deworm the World monitoring summary [2022], 'Results (Nigeria and Pakistan 2019 CV)' sheet" | F="Deworm the World monitoring summary [2022], 'Results (Nigeria and Pakistan 2019 CV)' sheet" | G:H="Deworm the World monitoring summary [2022], 'Results (Nigeria, Pakistan, Kenya 2021 CV)' sheet" | I="Deworm the World, Sindh, Pakistan PMCV report (year 1), p. 5."
[11] B="Cost per Child Analysis Guide 2019: Deworm the World Initiative, p. 2." | F="Pakistan targets and treatment numbers' sheet" | G="Deworm the World, KP, Pakistan 2021 PMCV report (year 2), pp. 4, 27." | H="Deworm the World, Punjab, Pakistan 2021 PMCV report (year 1), pp. 4, 25."
[12] B="Pakistan targets and treatment numbers' sheet" | G:H="Pakistan targets and treatment numbers' sheet"
```
