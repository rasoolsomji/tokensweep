# Sheet10

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium spending of GiveWell-directed funds on SMC in the period January to December 2018"
[3] A="Category" | B="Expenditure (USD)"
[4] B="Nigeria" | C="Burkina Faso" | D="Chad" | E="Above-country" | F="Total" | G="Percentage of total spending"
[5] A="Planning and procurement"
    B  =SUMIF(Sheet13!W19:Sheet13!W32, "Planning and procurement", Sheet13!I19:Sheet13!I32)   <- as written in B5  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=130412.3466
    C  =SUMIF(Sheet13!W19:Sheet13!W32, "Planning and procurement", Sheet13!J19:Sheet13!J32)   <- as written in C5  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=174403.6406
    D  =SUMIF(Sheet13!W19:Sheet13!W32, "Planning and procurement", Sheet13!K19:Sheet13!K32)   <- as written in D5  (pattern 3 of 6 in this row)  fmt #,##0
        values: D=77129.82566
    E  =SUMIF(Sheet13!W19:Sheet13!W32, "Planning and procurement", Sheet13!H19:Sheet13!H32)   <- as written in E5  (pattern 4 of 6 in this row)  fmt #,##0
        values: E=608581.08
    F  =sum(B5:E5)   <- as written in F5  (pattern 5 of 6 in this row)  fmt #,##0
        values: F=990526.8929
    G  =F5/F15   <- as written in G5  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.0656068501
[6] A="SMC implementation"
    B  =SUMIF(Sheet13!W19:Sheet13!W32, "SMC implementation", Sheet13!I19:Sheet13!I32)   <- as written in B6  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=2141011.056
    C  =SUMIF(Sheet13!W19:Sheet13!W32, "SMC implementation", Sheet13!J19:Sheet13!J32)   <- as written in C6  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=883040.0446
    D  =SUMIF(Sheet13!W19:Sheet13!W32, "SMC implementation", Sheet13!K19:Sheet13!K32)   <- as written in D6  (pattern 3 of 6 in this row)  fmt #,##0
        values: D=957508.248
    E  =SUMIF(Sheet13!W19:Sheet13!W32, "SMC implementation", Sheet13!H19:Sheet13!H32)   <- as written in E6  (pattern 4 of 6 in this row)  fmt #,##0
        values: E=0
    F  =sum(B6:E6)   <- as written in F6  (pattern 5 of 6 in this row)  fmt #,##0
        values: F=3981559.348
    G  =F6/F15   <- as written in G6  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.2637157751
[7] A="Monitoring, evaluation, and advocacy"
    B  =SUMIF(Sheet13!W19:Sheet13!W32, "Monitoring, evaluation, and advocacy", Sheet13!I19:Sheet13!I32)   <- as written in B7  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=784827.6178
    C  =SUMIF(Sheet13!W19:Sheet13!W32, "Monitoring, evaluation, and advocacy", Sheet13!J19:Sheet13!J32)   <- as written in C7  (pattern 2 of 6 in this row)  fmt #,##0
        values: C=839364.5348
    D  =SUMIF(Sheet13!W19:Sheet13!W32, "Monitoring, evaluation, and advocacy", Sheet13!K19:Sheet13!K32)   <- as written in D7  (pattern 3 of 6 in this row)  fmt #,##0
        values: D=291292.3463
    E  =SUMIF(Sheet13!W19:Sheet13!W32, "Monitoring, evaluation, and advocacy", Sheet13!H19:Sheet13!H32)   <- as written in E7  (pattern 4 of 6 in this row)  fmt #,##0
        values: E=85525.83
    F  =sum(B7:E7)   <- as written in F7  (pattern 5 of 6 in this row)  fmt #,##0
        values: F=2001010.329
    G  =F7/F15   <- as written in G7  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.1325355078
[8] A="Total activity costs"
    B:E  =sum(B5:B7)   <- as written in B8  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3056251.02, C=1896808.22, D=1325930.42, E=694106.91
    F  =sum(B8:E8)   <- as written in F8  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=6973096.57
    G  =F8/F15   <- as written in G8  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.461858133
[9] A="Commodities"
    B:D  =Sheet13!I39   <- as written in B9  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0, C=0, D=0
    E  =Sheet13!H39   <- as written in E9  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=4803688.28
    F  =sum(B9:E9)   <- as written in F9  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=4803688.28
    G  =F9/F15   <- as written in G9  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.318168905
[10] A="Staff costs"
    B:D  =Sheet13!I13   <- as written in B10  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=709735.86, C=265254.34, D=285740.88
    E  =Sheet13!H13   <- as written in E10  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=283040.56
    F  =sum(B10:E10)   <- as written in F10  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=1543771.64
    G  =F10/F15   <- as written in G10  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.1022506257
[11] A="Total direct costs"
    B:E  =sum(B8:B10)   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3765986.88, C=2162062.56, D=1611671.3, E=5780835.75
    F  =sum(B11:E11)   <- as written in F11  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=13320556.49
    G  =F11/F15   <- as written in G11  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.8822776637
[12] A="Equipment and in-country office costs"
    B:D  =sum(Sheet13!I49:Sheet13!I52)   <- as written in B12  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=117868.34, C=81544.92, D=182812.53
    E  =sum(Sheet13!H49:Sheet13!H52)   <- as written in E12  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=22598.41
    F  =sum(B12:E12)   <- as written in F12  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=404824.2
    G  =F12/F15   <- as written in G12  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.02681324535
[13] A="Overheads"
    B:D  =Sheet13!I57   <- as written in B13  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=388385.522, C=224360.748, D=179448.383
    E  =Sheet13!H57   <- as written in E13  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=580343.416
    F  =sum(B13:E13)   <- as written in F13  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=1372538.069
    G  =F13/F15   <- as written in G13  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.09090909091
[14] A="Total indirect costs"
    B:E  =sum(B12:B13)   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=506253.862, C=305905.668, D=362260.913, E=602941.826
    F  =sum(B14:E14)   <- as written in F14  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=1777362.269
    G  =F14/F15   <- as written in G14  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1177223363
[15] A="Grand total"
    B:E  =B11+B14   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4272240.742, C=2467968.228, D=1973932.213, E=6383777.576
    F  =sum(B15:E15)   <- as written in F15  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=15097918.76
    G  =sum(G5:G7,G9:G10,G12:G13)   <- as written in G15  (pattern 3 of 3 in this row)  fmt 0%
        values: G=1
[16] A="Percentage of total spending"
    B  =B15/F15   <- as written in B16  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2829688522
    C  =C15/F15   <- as written in C16  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1634641349
    D  =D15/F15   <- as written in D16  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.1307420079
    E  =E15/F15   <- as written in E16  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.4228250051
    F  =sum(B16:E16)   <- as written in F16  (pattern 5 of 5 in this row)  fmt 0%
        values: F=1
[17] A="Percentage of total spending, with above-country spending allocated proportionally" | E="-"
    B:D  =B16/sum($B16:$D16)   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4902652657, C=0.2832141661, D=0.2265205683
    F  =sum(B17:E17)   <- as written in F17  (pattern 2 of 2 in this row)  fmt 0%
        values: F=1
[19] A="Check on total"
    B:D  =if(B15=Sheet13!I60,TRUE,FALSE)   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0%
        values: B=TRUE, C=TRUE, D=TRUE
    E  =if(E15=Sheet13!H60,TRUE,FALSE)   <- as written in E19  (pattern 2 of 3 in this row)  fmt 0%
        values: E=TRUE
    F  =if(F15=Sheet13!L60,TRUE,FALSE)   <- as written in F19  (pattern 3 of 3 in this row)  fmt 0%
        values: F=TRUE
```
