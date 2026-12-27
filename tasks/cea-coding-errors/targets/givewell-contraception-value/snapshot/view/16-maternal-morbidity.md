# Maternal morbidity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="DALYs for pregnancy-related conditions (excluding abortion)" | F="Source"
[2] A="Condition" [note] | B="DALYs per person reached" | D="Incidence" | E="Duration" | F="Structure based on Maternal Health Initiative's CEA (MHI CEA)"
    C  =HYPERLINK("https://ghdx.healthdata.org/record/ihme-data/gbd-2021-disability-weights","Disability Weight")   <- as written in C2  fmt #,##0.00
        values: C=Disability Weight
[3] A="Postpartum anemia" [note]
    B  =C3*D3*E3   <- as written in B3  (pattern 1 of 4 in this row)  fmt #,##0.00000
        values: B=0.006478662974
    C  =AVERAGE('Comparisons to other outcomes'!B62,'Comparisons to other outcomes'!B68)   <- as written in C3  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.08150576
    D  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4015593/","0.20")   <- as written in D3  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: D=0.20
    E  =(5/52)*2/3+52/52*1/3   <- as written in E3  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: E=0.3974358974
[4] A="Obstructed labor"
    B  =C4*D4*E4   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=5.019159728e-05
    C  entered values: C=0.32424655  fmt #,##0.00
    D  =227.56844/100000/('Adjusted pregnancies averted mo'!B36/1000)   <- as written in D4  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=0.0112690429
    E  =5/364   <- as written in E4  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=0.01373626374
[5] A="Fistula"
    B  =C5*D5*E5   <- as written in B5  (pattern 1 of 4 in this row)  fmt #,##0.00000
        values: B=0.02241313404
    C  =average(0.5012423 ,0.3416978 )   <- as written in C5  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.42147005
    D  =(1.5885686+30.323135)/100000/('Adjusted pregnancies averted mo'!B36/1000)   <- as written in D5  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: D=0.001580247054
    E  =63.652-30   <- as written in E5  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: E=33.652
[6] A="Postpartum depression"
    B  =C6*D6*E6   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: B=0.040621695
    C  =AVERAGE('Comparisons to other outcomes'!B42,'Comparisons to other outcomes'!B50)   <- as written in C6  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.2708113
    D:E  entered values: D=0.2, E=0.75  fmt #,##0.00
[7] A="Chronic hypertension"
    B  =C7*D7*E7   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: B=0.01484398924
    C:D  entered values: C=0.049011415, D=0.009  fmt #,##0.00
    E  =63.652-30   <- as written in E7  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=33.652
[8] A="Total"
    B  =sum(B3:B7)   <- as written in B8  fmt #,##0.00000
        values: B=0.08440767285
[9] A="Adjustment for other conditions" [note]
    B  entered values: B=1.25
[10] A="Estimate of DALYs lost per birth"
    B  =B8*B9   <- as written in B10  fmt 0.00
        values: B=0.1055095911
```
