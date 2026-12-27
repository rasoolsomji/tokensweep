# DSW pop served, 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Kenya" | C="Uganda" | D="Malawi"
[3] A="# dispensers 2016" | E="Dispensers for Safe Water, Memo on New Evidence and Cost-Effectiveness Estimates, 2019"
    B:D  entered values: B=18854, C=5803, D=3773
[4] A="HH per water source with dispenser, 2019" | E=""Program calcs" tab"
    B:D  ='Program_calcs, 2019'!B5   <- as written in B4
        values: B=23.06, C=44.85, D=39.43
[5] A="PPl per HH using water source with dispenser, 2019" | E=""Program calcs" tab"
    B:D  ='Program_calcs, 2019'!B3   <- as written in B5
        values: B=5.18, C=5.8, D=4.6
[6] A="PPl served by DSW, 2016 (rough)" | E="Calc"
    B:D  =product(B3:B5)   <- as written in B6  fmt #,##0
        values: B=2252125.383, C=1509534.39, D=684339.194
[8] A="Total population 2016" | E="https://data.worldbank.org/indicator/SP.POP.TOTL?end=2016&locations=KE-UG-MW&most_recent_year_desc=true&start=1960"
    B:D  entered values: B=49051531, C=39649173, D=17205253  fmt #,##0
[9] A="% population that was rural 2016" | E="https://data.worldbank.org/indicator/SP.RUR.TOTL.ZS?locations=KE-UG-MW"
    B:D  entered values: B=0.74, C=0.77, D=0.83  fmt 0%
[10] A="Total rural population 2016]" | E="Calc"
    B:D  =PRODUCT(B8:B9)   <- as written in B10  fmt #,##0
        values: B=36298132.94, C=30529863.21, D=14280359.99
[12] A="DSW served population*, as a % total rural population"
    B:D  =B6/B10   <- as written in B12  fmt 0.00%
        values: B=0.06204521282, C=0.04944451862, D=0.04792170467
[14] A="* Population using a water point with a dispenser"
```
