# Mortalities by age group, SSA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Sub-saharan Africa" | B="Measles" | C="Diarrheal diseases" | D="Communicable, maternal, neonatal, and nutritional diseases" | E="Maternal and neonatal disorders" | F="Nutritional deficiencies" | G="All infectious diseases"
[2] A="Number of under-5 deaths (per year)"
    B:F  =index('IHME data'!$A$1:$J$49,match("Under 5"&B1&"Number",'IHME data'!$D$1:$D$49&'IHME data'!$E$1:$E$49&'IHME data'!$F$1:$F$49,0),match("val",'IHME data'!$A$1:$J$1,0))   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=54731.60247, C=356230.3568, D=2316904.486, E=761683.7814, F=68922.14199
    G  =D2-sum(E2:F2)   <- as written in G2  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=1486298.563
[3] A="Number of "Early neonatal" (0-6 days) deaths (per year)"
    B:F  =index('IHME data'!$A$1:$J$49,match("Early neonatal"&B1&"Number",'IHME data'!$D$1:$D$49&'IHME data'!$E$1:$E$49&'IHME data'!$F$1:$F$49,0),match("val",'IHME data'!$A$1:$J$1,0))   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=213.1905408, C=7777.223996, D=752122.7272, E=644105.4187, F=0
    G  =D3-sum(E3:F3)   <- as written in G3  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=108017.3085
[4] A="Number of "Late neonatal" (7-27 days) deaths (per year)"
    B:F  =index('IHME data'!$A$1:$J$49,match("Late neonatal"&B1&"Number",'IHME data'!$D$1:$D$49&'IHME data'!$E$1:$E$49&'IHME data'!$F$1:$F$49,0),match("val",'IHME data'!$A$1:$J$1,0))   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=43.47452123, C=16848.96626, D=181614.9788, E=94112.16154, F=0
    G  =D4-sum(E4:F4)   <- as written in G4  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=87502.81728
[5] A="Number of "Post neonatal" (28-364 days) deaths (per year)"
    B:F  =index('IHME data'!$A$1:$J$49,match("Post neonatal"&B1&"Number",'IHME data'!$D$1:$D$49&'IHME data'!$E$1:$E$49&'IHME data'!$F$1:$F$49,0),match("val",'IHME data'!$A$1:$J$1,0))   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=14678.58882, C=166105.6672, D=630710.1845, E=20931.89795, F=28997.11839
    G  =D5-sum(E5:F5)   <- as written in G5  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=580781.1681
[6] A="Mortality rate in each month of life for 1-5 month olds compared to 6-11 month olds" [note]
    B:G  entered values: B=1, C=1, D=1, E=1, F=1, G=1  fmt 0.0
[7] A="Number of annual deaths in post-neonatal period in each monthly age bracket" [note]
    B:F  =B5/11   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1334.417165, C=15100.5152, D=57337.2895, E=1902.899814, F=2636.101672
    G  =D7-sum(E7:F7)   <- as written in G7  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=52798.28801
[8] A="Number of deaths in 1-5 month olds (per year)" [note]
    B:F  =5*B6*B7   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6672.085826, C=75502.576, D=286686.4475, E=9514.499068, F=13180.50836
    G  =D8-sum(E8:F8)   <- as written in G8  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=263991.4401
[9] A="Number of deaths in 6-11 month olds (per year)"
    B:G  =B5-B8   <- as written in B9  fmt #,##0
        values: B=8006.502991, C=90603.0912, D=344023.737, E=11417.39888, F=15816.61003, G=316789.7281
[10] A="Number of deaths in 12-59 month olds (per year)"
    B:G  =B2-sum(B3:B5)   <- as written in B10  fmt #,##0
        values: B=39796.34859, C=165498.4993, D=752456.5956, E=2534.303139, F=39925.0236, G=709997.2688
[11] A="Number of remaining deaths in 6-59 months olds (per year)" [note]
    B:F  =B2-sum(B3:B4,B8)   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=47802.85158, C=256101.5905, D=1096480.333, E=13951.70202, F=55741.63363
    G  =D11-sum(E11:F11)   <- as written in G11  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=1026786.997
```
