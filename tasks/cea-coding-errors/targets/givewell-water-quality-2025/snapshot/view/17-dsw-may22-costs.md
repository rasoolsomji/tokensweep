# DSW_May22 costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] C="Uganda" | D="Kenya" | E="Source"
[3] A="# maintenance years" | E=""Maintenance (KE: 27 months)(UG: 15 months)" Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022 Sheet "Total Summary", cell B10"
    C  =15/12   <- as written in C3  (pattern 1 of 2 in this row)
        values: C=1.25
    D  =27/12   <- as written in D3  (pattern 2 of 2 in this row)
        values: D=2.25
[4] A="Maintenance costs" | E="Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022"
    C:D  entered values: C=2705923, D=8640683  fmt "$"#,##0
[5] A="Exit cost" | E="Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022, sheet "Total summary", row "Transition (18 months)""
    C  entered values: C=0
    D  entered values: D=5949323  fmt "$"#,##0
[6] A="Exit phase, full scale and adherence equivalent dispenser years" [note] | E="DSW grant size, costs and RFMF_2021 (redacted), sheet "Costs", row "Exit phase, full scale and adherence equivalent dispenser years"" [note]
    C:D  entered values: C=0, D=1.25
[7] A="Dispensers maintained in 2019 footprint" | E="DSW program and M&E_ 2021 (public), sheet 'Program_key figures', row "Number of dispensers, 2019""
    C:D  entered values: C=5302, D=18003  fmt #,##0
[8] A="2019 footprint, cost per dispenser year" [note] | E="Calc"
    C:D  =((C4+C5)/(C3+C6))/C7   <- as written in C8  fmt "$"#,##0
        values: C=408.2871369, D=231.5488054
[10] A="Average number of people per household (including <5 children), 2019" | E="DSW program and M&E 2021, sheet 'Program Calcs', row "Avg. No. of PEOPLE per Household (including <5 children), 2019""
    C  entered values: C=5.8
    D  entered values: D=5.18  fmt 0.0
[11] A="Average number of households per dispenser, 2019" | E="DSW program and M&E 2021, sheet 'Program Calcs', row "Avg. No. of Housholds per Dispenser, 2019""
    C:D  entered values: C=44.85, D=23.06
[13] A="Average number of people per dispenser" | E="Calc"
    C:D  =C10*C11   <- as written in C13  fmt 0
        values: C=260.13, D=119.4508
[14] A="Average cost per person, per year" | E="Calc"
    C:D  =C8/C13   <- as written in C14  fmt "$"#,##0.00
        values: C=1.569550367, D=1.938444995
```
