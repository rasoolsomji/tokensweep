# 24 to 36 mos reference data com

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Correcting for less data at later monitoring points for reference LLIN (Vestergaard's PermaNet 2.0)"
[3] B="% surviving" | C="% too torn" | D="% serviceable"
[4] A="All studies"
[5] A="Average 6 mos post-distribution (2 studies)"
    B  ='PermaNet 2.0 Field Study Data I'!M12   <- as written in B5  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.9013888889
    C  ='PermaNet 2.0 Field Study Data I'!M27   <- as written in C5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.007875
    D  =B5-(B5*C5)   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.8942904514
[6] A="Average 12 mos post-distribution (8 studies)"
    B  ='PermaNet 2.0 Field Study Data I'!M13   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.8362478689
    C  ='PermaNet 2.0 Field Study Data I'!M30   <- as written in C6  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.07590325599
    D  =B6-(B6*C6)   <- as written in D6  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.7727739328
[7] A="Average 18 mos post-distribution (1 study)"
    B  ='PermaNet 2.0 Field Study Data I'!M14   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.7217217217
    C  ='PermaNet 2.0 Field Study Data I'!M33   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.187
    D  =B7-(B7*C7)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.5867597598
[8] A="Average 24 mos post-distribution (up to 9 studies)"
    B  ='PermaNet 2.0 Field Study Data I'!M15   <- as written in B8  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.6868125035
    C  ='PermaNet 2.0 Field Study Data I'!M36   <- as written in C8  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.2231547619
    D  =B8-(B8*C8)   <- as written in D8  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.5335470228
[9] A="Average 30 mos post-distribution (2 studies)"
    B  ='PermaNet 2.0 Field Study Data I'!M16   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.5366626627
    C  ='PermaNet 2.0 Field Study Data I'!M39   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.3225
    D  =B9-(B9*C9)   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.363588954
[10] A="Average 36 mos post-distribution (up to 5 studies)"
    B  ='PermaNet 2.0 Field Study Data I'!M17   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.6205
    C  ='PermaNet 2.0 Field Study Data I'!M42   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.24275
    D  =B10-(B10*C10)   <- as written in D10  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.469873625
[12] A="Restricted to studies with results at 36 months"
[13] A="Average 6 mos post-distribution, 36-month studies" | B:D="n/a"
[14] A="Average 12 mos post-distribution, 36-month studies"
    B:C  entered values: B=0.8642, C=0.039  fmt 0.00%
    D  =B14-(B14*C14)   <- as written in D14  fmt 0.00%
        values: D=0.8304962
[15] A="Average 18 mos post-distribution, 36-month studies" | B:D="n/a"
[16] A="Average 24 mos post-distribution, 36-month studies"
    B:C  entered values: B=0.754, C=0.114375  fmt 0.00%
    D  =B16-(B16*C16)   <- as written in D16  fmt 0.00%
        values: D=0.66776125
[17] A="Average 30 mos post-distribution, 36-month studies" | B:D="n/a"
[19] A="Restricted to studies that drop out after 24 months"
[20] A="Average 24 mos post-distribution, studies that drop out after 24 months"
    B:C  entered values: B=0.6028281329, C=0.3315277778  fmt 0.00%
    D  =B20-(B20*C20)   <- as written in D20  fmt 0.00%
        values: D=0.4029738616
[22] A="24 mos post-distribution difference, non-36-month vs. 36-month studies"
    B:D  =(B20-B16)/B20   <- as written in B22  fmt 0%
        values: B=-0.2507710886, C=0.6550062841, D=-0.6570832841
[23] A="24 mos post-distribution difference, overall vs. 36-month studies"
    B:D  =(B8-B16)/B8   <- as written in B23  fmt 0%
        values: B=-0.09782509222, C=0.4874633236, D=-0.2515508876
[24] A="Change between 24 and 36 mos, 36-month studies"
    B:D  =(B10-B16)/B16   <- as written in B24  fmt 0%
        values: B=-0.1770557029, C=1.122404372, D=-0.2963448763
[26] A="Adjusted 36-month results"
[27] A="Number of studies at 24 months"
    B:C  entered values: B=9, C=8
[28] A="Number of studies at 36 months"
    B:C  entered values: B=5, C=4
[29] A="Weight on non-36 month studies"
    B:C  =(B27-B28)/B27   <- as written in B29  fmt 0.00%
        values: B=0.4444444444, C=0.5
[30] A="Projected results at 36 months for studies that drop out after 24 months"
    B:C  =B20*(1+B24)   <- as written in B30  fmt 0.0%
        values: B=0.4960939741, C=0.7036360049
[32] A="Projected smoothed overall results at 36 months post-distribution"
    B:C  =B29*B30+(1-B29)*B10   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5652084329, C=0.4731930025
    D  =B32-(B32*C32)   <- as written in D32  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.2977557575
```
