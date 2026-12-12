# Child mortality meta-analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study name" [note] | B="Country" [note] | C="Year" [note] | D="Age of trial participants" | E="Weight in all-cause child mortality meta-analysis" [note] | F="Number of all-cause mortalities for age group, country, and year" | G="Number of malaria mortalities for age group, country, and year" | H="Malaria mortalities as a percentage of all-cause mortalities"
[2] A="Nevill 1996" | B="Kenya" | D="1-59 months" [note]
    C  entered values: C=1995
    E  entered values: E=0.0644  fmt 0.00%
    F  =index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B2&C2&"28 to 364 days (post neonatal)",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0)) + index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B2&C2&"1 to 4",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for c…   <- as written in F2  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=72707.11689
    G  =index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B2&C2&"28 to 364 days (post neonatal)",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0)) + index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B2&C2&"1 to 4",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child m…   <- as written in G2  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=9738.777892
    H  =G2/F2   <- as written in H2  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.133945318
[3] A="Binka 1996" | B="Ghana" | D="Under 10 years" [note]
    C  entered values: C=1995
    E  entered values: E=0.1457  fmt 0.00%
    F  =index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B3&C3&"0 to 9",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0))   <- as written in F3  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=71944.25995
    G  =index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B3&C3&"0 to 9",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0))   <- as written in G3  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=11485.01471
    H  =G3/F3   <- as written in H3  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1596376795
[4] A="Phillips-Howard 2003" | B="Kenya" | D="1-59 months" [note]
    C  entered values: C=1998
    E  entered values: E=0.6573  fmt 0.00%
    F  =index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B4&C4&"28 to 364 days (post neonatal)",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0)) + index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B4&C4&"1 to 4",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for c…   <- as written in F4  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=71716.83226
    G  =index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B4&C4&"28 to 364 days (post neonatal)",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0)) + index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B4&C4&"1 to 4",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child m…   <- as written in G4  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=9872.670767
    H  =G4/F4   <- as written in H4  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1376618355
[5] A="Halbluetzel 1996" | B="Burkina Faso" | D="1-59 months" [note]
    C  entered values: C=1996
    E  entered values: E=0.1319  fmt 0.00%
    F  =index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B5&C5&"28 to 364 days (post neonatal)",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0)) + index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B5&C5&"1 to 4",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for c…   <- as written in F5  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=80220.73983
    G  =index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B5&C5&"28 to 364 days (post neonatal)",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0)) + index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B5&C5&"1 to 4",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child m…   <- as written in G5  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=15709.05905
    H  =G5/F5   <- as written in H5  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1958229141
[6] A="Smithuis 2013" | B="Myanmar" | D="Under 10 years" [note]
    C  entered values: C=1999
    E  entered values: E=0.0007  fmt 0.00%
    F  =index('GBD data for child mortality me'!$A$1:$L$121,match("All causes"&B6&C6&"0 to 9",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0))   <- as written in F6  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=150673.4059
    G  =index('GBD data for child mortality me'!$A$1:$L$121,match("Malaria"&B6&C6&"0 to 9",'GBD data for child mortality me'!$A$1:$A$121&'GBD data for child mortality me'!$D$1:$D$121&'GBD data for child mortality me'!$H$1:$H$121&'GBD data for child mortality me'!$C$1:$C$121,0),match("Value",'GBD data for child mortality me'!$A$1:$L$1,0))   <- as written in G6  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=1319.966571
    H  =G6/F6   <- as written in H6  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.008760448225
[8] A="Weighted average"
    H  =AVERAGE.WEIGHTED(H2:H6,$E2:$E6)   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  fmt 0%
        values: H=0.1482055876
[9] J="Current CEA"
[10] G="Reduction in malaria"
    H:J  entered values: H=0.45, I=0.75, J=0.45  fmt 0%
[11] G="Share of deaths due to malaria"
    H:I  =$H$8   <- as written in H11  fmt 0%
        values: H=0.1482055876, I=0.1482055876
    J  entered values: J=0.25  fmt 0%
[12] G="Indirect deaths"
    H:J  entered values: H=1.5, I=0.5, J=0.5
[13] G="Share of deaths due to malaria w/ indirects"
    H:J  =H11*(1+H12)   <- as written in H13  fmt 0%
        values: H=0.3705139689, I=0.2223083813, J=0.375
[14] G="Decline in ACM"
    H:J  =H10*H13   <- as written in H14  fmt 0%
        values: H=0.166731286, I=0.166731286, J=0.16875
```
