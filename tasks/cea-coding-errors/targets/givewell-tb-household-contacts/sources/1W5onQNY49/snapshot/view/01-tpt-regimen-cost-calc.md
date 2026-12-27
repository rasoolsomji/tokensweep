# TPT Regimen Cost Calc

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="OUTPUT: Revised TPT Regimen Cost Input for CEA"
[5] B="Weight Bands" | C="Pre-intervention pediatric TPT regimen cost per patient (included in latest CEA) ($)" | D="Current reduced regimen cost per patient ($)" | E="Location in CEA Excel"
[6] B="10-15 KG" | E="Revise value in cell C8 to $ 4.39 in Unit Cost Inputs tab"
    C:D  =C12*$F12+C13*$F13   <- as written in C6  fmt _-[$$-409]* #,##0.00_ ;_-[$$-409]* \-#,##0.00\ ;_-[$$-409]* "-"??_ ;_-@_ 
        values: C=6.672, D=4.392
[7] B="16-23 KG" | E="Revise value in cell C9 to $ 6.77 in Unit Cost Inputs tab"
    C:D  =C12*$G12+C13*$G13   <- as written in C7  fmt _-[$$-409]* #,##0.00_ ;_-[$$-409]* \-#,##0.00\ ;_-[$$-409]* "-"??_ ;_-@_ 
        values: C=10.548, D=6.768
[9] B="Input for Regimen Cost Calculation"
[11] B="Therapeutic" | C="Pre-intervention Price (included in latest CEA) ($/pill)" | D="Current Negotiated price ($/pill)" | E="% reduction (pre-intervention to current negotiated price)" | F="Number of pills per treatment course (10-15 KG)" [note] | G="Number of pills per treatment course (16-23 KG)" [note]
[12] B="Pediatric rifapentine"
    C:D  entered values: C=0.143, D=0.138  fmt _-[$$-409]* #,##0.000_ ;_-[$$-409]* \-#,##0.000\ ;_-[$$-409]* "-"??_ ;_-@_ 
    E  =-(D12-C12)/C12   <- as written in E12  (pattern 1 of 3 in this row)  fmt 0%
        values: E=0.03496503497
    F  =2*12   <- as written in F12  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=24
    G  =3*12   <- as written in G12  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=36
[13] B="Pediatric isoniazid"
    C:D  entered values: C=0.09, D=0.03  fmt _-[$$-409]* #,##0.000_ ;_-[$$-409]* \-#,##0.000\ ;_-[$$-409]* "-"??_ ;_-@_ 
    E  =-(D13-C13)/C13   <- as written in E13  (pattern 1 of 3 in this row)  fmt 0%
        values: E=0.6666666667
    F  =3*12   <- as written in F13  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=36
    G  =5*12   <- as written in G13  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=60
```
