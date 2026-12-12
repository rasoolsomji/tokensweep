# Past spending by category, Jan-

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium spending of GiveWell-directed funds on SMC in the period January to December 2019"
[3] A="Category" | B="Expenditure (USD)"
[4] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Above-country" | F="Total" | G="Percentage of total spending"
[5] A="SPAQ" | E="-"
    B:D  ='Source Past spending by categor'!C$10   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1640610, C=1298503, D=4056099
    F  =sum(B5:E5)   <- as written in F5  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=6995212
    G  =F5/F20   <- as written in G5  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3149673675
[6] A="Freight" | B:D="-"
    E  ='Source Past spending by categor'!F$11   <- as written in E6  (pattern 1 of 3 in this row)  fmt #,##0
        values: E=691105
    F  =sum(B6:E6)   <- as written in F6  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=691105
    G  =F6/F20   <- as written in G6  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.03111778779
[7] A="Procurement and management"
    B:E  ='Source Past spending by categor'!C$12   <- as written in B7  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=131634, C=163027, D=146662, E=11747
    F  =sum(B7:E7)   <- as written in F7  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=453070
    G  =F7/F20   <- as written in G7  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02039999148
[8] A="Total commodities costs"
    B:E  =sum(B5:B7)   <- as written in B8  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1772244, C=1461530, D=4202761, E=702852
    F  =sum(B8:E8)   <- as written in F8  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=8139387
    G  =F8/F20   <- as written in G8  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3664851468
[9] A="Planning" | E="-"
    B:D  ='Source Past spending by categor'!C$17+'Source Past spending by categor'!C$18   <- as written in B9  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=48989, C=7128, D=147204
    F  =sum(B9:E9)   <- as written in F9  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=203321
    G  =F9/F20   <- as written in G9  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.009154759017
[10] A="Training" | E="-"
    B:D  ='Source Past spending by categor'!C$19+'Source Past spending by categor'!C$20   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=317051, C=132939, D=864692
    F  =sum(B10:E10)   <- as written in F10  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=1314682
    G  =F10/F20   <- as written in G10  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.05919505066
[11] A="SPAQ administration" | E="-"
    B:D  ='Source Past spending by categor'!C$21   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1397004, C=1331093, D=1990146
    F  =sum(B11:E11)   <- as written in F11  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=4718243
    G  =F11/F20   <- as written in G11  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2124442515
[12] A="Monitoring and evaluation"
    B:E  ='Source Past spending by categor'!C$22+'Source Past spending by categor'!C$23   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=656187, C=334130, D=787719, E=31415
    F  =sum(B12:E12)   <- as written in F12  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=1809451
    G  =F12/F20   <- as written in G12  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.08147258699
[13] A="Community engagement" | E="-"
    B:D  ='Source Past spending by categor'!C$24   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=141266, C=108408, D=243361
    F  =sum(B13:E13)   <- as written in F13  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=493035
    G  =F13/F20   <- as written in G13  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.02219946101
[14] A="Total SMC implementation costs"
    B:E  =SUM(B9:B13)   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2560497, C=1913698, D=4033122, E=31415
    F  =sum(B14:E14)   <- as written in F14  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=8538732
    G  =F14/F20   <- as written in G14  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.3844661091
[15] A="Staff"
    B:E  ='Source Past spending by categor'!C$8   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357772, C=428590, D=1425936, E=342003
    F  =sum(B15:E15)   <- as written in F15  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=2554301
    G  =F15/F20   <- as written in G15  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1150103045
[16] A="Travel"
    B:E  ='Source Past spending by categor'!C$15   <- as written in B16  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5125, C=1307, D=23479, E=74813
    F  =sum(B16:E16)   <- as written in F16  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=104724
    G  =F16/F20   <- as written in G16  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.004715317077
[17] A="Research"
    B:E  ='Source Past spending by categor'!C$29   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=57345, C=10851, D=59048, E=60757
    F  =sum(B17:E17)   <- as written in F17  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=188001
    G  =F17/F20   <- as written in G17  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.008464958612
[18] A="Communications and advocacy"
    B:E  ='Source Past spending by categor'!C$33   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6532, C=15216, D=9288, E=8376
    F  =sum(B18:E18)   <- as written in F18  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=39412
    G  =F18/F20   <- as written in G18  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.001774570076
[19] A="Overheads"
    B:E  ='Source Past spending by categor'!C$37   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=658556, C=560269, D=1245321, E=180620
    F  =sum(B19:E19)   <- as written in F19  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=2644766
    G  =F19/F20   <- as written in G19  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1190835939
[20] A="Grand total"
    B:G  =B8+SUM(B14:B19)   <- as written in B20  fmt #,##0
        values: B=5418071, C=4391461, D=10998955, E=1400836, F=22209323, G=1
[21] A="Percentage of total spending"
    B  =B20/F20   <- as written in B21  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2439548022
    C  =C20/F20   <- as written in C21  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1977305206
    D  =D20/F20   <- as written in D21  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.4952404447
    E  =E20/F20   <- as written in E21  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.06307423238
    F  =sum(B21:E21)   <- as written in F21  (pattern 5 of 5 in this row)  fmt 0%
        values: F=1
[22] A="Percentage of total spending, with above-country spending allocated proportionally" | E="-"
    B:D  =B21/sum($B21:$D21)   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.260377941, C=0.2110418215, D=0.5285802375
    F  =sum(B22:E22)   <- as written in F22  (pattern 2 of 2 in this row)  fmt 0%
        values: F=1
[24] A="Difference in sums"
    B:F  =abs(B20-'Source Past spending by categor'!C39)   <- as written in B24  fmt "$"#,##0
        values: B=2, C=1, D=0, E=1, F=0
```
