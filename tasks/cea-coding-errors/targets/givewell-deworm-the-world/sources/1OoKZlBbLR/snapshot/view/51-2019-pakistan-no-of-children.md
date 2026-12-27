# 2019 Pakistan - No. of children

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Pakistan"
[2] B="Islamabad Capital Territory (ICT)" | D="Khyber Pakhtunkhwa (KP)"
[3]
    B:D  entered values: B=43466, C=43556, D=43739  fmt mmmm yyyy
[4] A="Total children reported dewormed"
    B  ='2019 Pakistan targets and treat'!H22   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=110670
    C  ='2019 Pakistan targets and treat'!O22   <- as written in C4  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=89650
    D  ='2019 Pakistan targets and treat'!I46   <- as written in D4  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2705937
[5] A="Targeted population"
    B  ='2019 Pakistan targets and treat'!E22   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=225387
    C  ='2019 Pakistan targets and treat'!L22   <- as written in C5  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=259762
    D  ='2019 Pakistan targets and treat'!F46   <- as written in D5  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4318816
[6] A="Coverage rate from survey" | C="N/A"
    B  entered values: B=0.79  fmt 0%
    D  =(0.74*1990+0.9*1428)/sum(1990,1428)   <- as written in D6  fmt 0%
        values: D=0.8068461088
[7] A="Adjustment factor"
    B,D  =1-((B4/B5)-(B6))/(B4/B5)   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.608888859, D=1.287768298
    C  =median(B7,D7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.448328578
[8] A="Adjusted number of children dewormed"
    B:D  =B4*B7   <- as written in B8  fmt #,##0
        values: B=178055.73, C=129842.657, D=3484619.884
[10] A="Sources" | B="Deworm the World monitoring summary [2020]" | D="Deworm the World monitoring summary [2020]"
```
