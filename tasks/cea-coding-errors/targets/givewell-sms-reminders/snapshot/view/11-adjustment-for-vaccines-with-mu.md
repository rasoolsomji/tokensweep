# Adjustment for vaccines with mu

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Note: Many of the vaccines in Nigeria's routine schedule are administered in multiple doses. This tab provides our rough estimates of how much protection against infection each dose of those vaccines provides. These estimates are based on a quick literature review."
[4] B="Relative efficacy at each dose"
[5] D="Doses"
[6]
    D:F  entered values: D=1, E=2, F=3
[7] C="Penta"
    D:F  entered values: D=0.35, E=0.9, F=1  fmt 0%
[8] C="PCV"
    D:F  entered values: D=0.35, E=0.9, F=1  fmt 0%
[9] C="Rota"
    D:E  entered values: D=0.85, E=1  fmt 0%
[10] C="Measles"
    D  =D26/E26   <- as written in D10  fmt 0%
        values: D=0.9444444444
    E  entered values: E=1  fmt 0%
[12] B="Marginal efficacy at each dose"
[13] D="Doses"
[14]
    D:F  entered values: D=1, E=2, F=3
[15] C="Penta"
    D  =D7   <- as written in D15  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.35
    E:F  =E7-D7   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.55, F=0.1
[16] C="PCV"
    D  =D8   <- as written in D16  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.35
    E:F  =E8-D8   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.55, F=0.1
[17] C="Rota"
    D  =D9   <- as written in D17  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.85
    E  =E9-D9   <- as written in E17  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.15
[18] C="Measles"
    D  =D10   <- as written in D18  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.9444444444
    E  =E10-D10   <- as written in E18  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05555555556
[20] B="Absolute efficacy at each dose"
[21] D="Doses"
[22] G="Overall efficacy"
    D:F  entered values: D=1, E=2, F=3
[23] C="Penta"
    D  =F23*D7   <- as written in D23  (pattern 1 of 4 in this row)  fmt 0%
        values: D=0.2905
    E  =E7*F23   <- as written in E23  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.747
    F  =$G$23   <- as written in F23  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.83
    G  =AVERAGE('Vaccine efficacy data'!B16,'Vaccine efficacy data'!B17 )   <- as written in G23  (pattern 4 of 4 in this row)  fmt 0.00
        values: G=0.83
[24] C="PCV"
    D  =D8*F24   <- as written in D24  (pattern 1 of 4 in this row)  fmt 0%
        values: D=0.203
    E  =E8*F24   <- as written in E24  (pattern 2 of 4 in this row)  fmt 0%
        values: E=0.522
    F  =$G$24   <- as written in F24  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.58
    G  ='Vaccine efficacy data'!B15   <- as written in G24  (pattern 4 of 4 in this row)  fmt 0.00
        values: G=0.58
[25] C="Rota"
    D  =E25*D9   <- as written in D25  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.391
    E  =$G$25   <- as written in E25  (pattern 2 of 3 in this row)  fmt 0%
        values: E=0.46
    G  ='Vaccine efficacy data'!B20   <- as written in G25  (pattern 3 of 3 in this row)  fmt 0.00
        values: G=0.46
    F  EMPTY (no value, no formula)
[26] C="Measles"
    D:E  entered values: D=0.85, E=0.9  fmt 0%
    G  ='Vaccine efficacy data'!B18   <- as written in G26
        values: G=0.9
    F  EMPTY (no value, no formula)
```
