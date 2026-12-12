# Values explorer

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Settings"
[2] A="Name" | B="Elie"
[3] A="Outcome A" | B="averting the death of an individual under 5 — AMF"
[4] A="Outcome B" | B="doubling consumption for one person for one year"
[5] A="Comparison order" | B="Outcome B compared to Outcome A"
[6] A="Result"
[8]
    A  =if(B5 = "Outcome A compared to Outcome B", concatenate(B3, " is valued as [ ]X as good as ", B4), concatenate(B4, " is valued as [ ]X as good as ", B3))   <- as written in A8  (pattern 1 of 2 in this row)
        values: A=doubling consumption for one person for …
    B  =if(if(B5 = "Outcome A compared to Outcome B", B11/B12, B12/B11)>1, fixed(if(B5 = "Outcome A compared to Outcome B", B11/B12, B12/B11),2), concatenate(fixed(if(B5 = "Outcome A compared to Outcome B", B11/B12, B12/B11),3)*100,"%"))   <- as written in B8  (pattern 2 of 2 in this row)  fmt 0.0
        values: B=1.1%
[10] A="Assigned values"
[11]
    A  =B3   <- as written in A11  (pattern 1 of 2 in this row)
        values: A=averting the death of an individual unde…
    B  =index('Moral weights'!$A$1:$ZU$98,match(CONCATENATE("Value assigned to ",A11),'Moral weights'!$A$1:$A$98,0),match($B$2,'Moral weights'!$A$1:$ZU$1,0))   <- as written in B11  (pattern 2 of 2 in this row)  fmt 0
        values: B=36.52783105
[12]
    A  =B4   <- as written in A12  (pattern 1 of 2 in this row)
        values: A=doubling consumption for one person for …
    B  =index('Moral weights'!$A$1:$ZU$98,match(CONCATENATE("Value assigned to ",A12),'Moral weights'!$A$1:$A$98,0),match($B$2,'Moral weights'!$A$1:$ZU$1,0))   <- as written in B12  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.4
```
