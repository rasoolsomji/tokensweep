# Results summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Summary of all results through 2021 and some results from 2022" [note]
[2] A="Percentage of all surveys finding coverage rates above 80% target"
    B  =countif('Results analysis (2013-22)'!J2:J181, ">=0.8")/count('Results analysis (2013-22)'!J2:J181)   <- as written in B2  fmt 0%
        values: B=0.6195652174
[3] A="Percentage of all surveys from door-to-door distributions finding coverage rates above 80% target"
    B  =countifs('Results analysis (2013-22)'!J2:J181, ">=0.8", 'Results analysis (2013-22)'!D2:D181,"Door-to-door")/COUNTIFS('Results analysis (2013-22)'!D2:D181, "Door-to-door",'Results analysis (2013-22)'!J2:J181,">=0")   <- as written in B3  fmt 0%
        values: B=0.696969697
[4] A="Percentage of all surveys from fixed + outreach distributions finding coverage rates above 80% target"
    B  =countifs('Results analysis (2013-22)'!J2:J181, ">=0.8", 'Results analysis (2013-22)'!D2:D181,"Fixed + outreach")/COUNTIFS('Results analysis (2013-22)'!D2:D181, "Fixed + outreach",'Results analysis (2013-22)'!J2:J181,">=0")   <- as written in B4  fmt 0%
        values: B=0.3125
[5] A="Percentage of HKI's 2021 coverage surveys of GiveWell-supported campaigns finding coverage rates above 80% target"
    B  =countifs('Results analysis (2013-22)'!J2:J181, ">=80%", 'Results analysis (2013-22)'!F2:F181,"Requested by GiveWell",'Results analysis (2013-22)'!B2:B181,"2021")/countifs('Results analysis (2013-22)'!F2:F181, "Requested by GiveWell",'Results analysis (2013-22)'!B2:B181,"2021",'Results analysis (2013-22)'!J2:J181, ">0")   <- as written in B5  fmt 0%
        values: B=0.75
[6] A="Percentage of HKI's 2018-2022 programs with surveys finding coverage rates at or above 80% target"
    B  =countif('Results analysis (2013-22)'!L2:L,">=.8")/ COUNT('Results analysis (2013-22)'!L2:L)   <- as written in B6  fmt 0%
        values: B=0.6578947368
[8] A="Simple average of coverage rates from all surveys"
    B  =average('Results analysis (2013-22)'!J2:J181)   <- as written in B8  fmt 0%
        values: B=0.7967942325
[9] A="Simple average of coverage rates from surveys of door-to-door distributions"
    B  =averageif('Results analysis (2013-22)'!D2:D181, "Door-to-door",'Results analysis (2013-22)'!J2:J181)   <- as written in B9  fmt 0%
        values: B=0.8322358998
[10] A="Simple average of coverage rates from fixed + outreach distributions"
    B  =averageif('Results analysis (2013-22)'!D2:D181, "Fixed + outreach",'Results analysis (2013-22)'!J2:J181)   <- as written in B10  fmt 0%
        values: B=0.63753125
[11] A="Simple average of coverage rates from distributions with mixed method (door-to-door, fixed+outreach, etc)"
    B  =averageif('Results analysis (2013-22)'!D2:D181, "Mixed",'Results analysis (2013-22)'!J2:J181)   <- as written in B11  fmt 0%
        values: B=0.85
[13] A="Median coverage rate from all surveys"
    B  =MEDIAN('Results analysis (2013-22)'!J2:J181)   <- as written in B13  fmt 0%
        values: B=0.8455
[14] A="Median coverage rate from HKI's coverage surveys of GiveWell-supported campaigns"
    B  =median('Results analysis (2013-22)'!J$8:J$40,'Results analysis (2013-22)'!J$44:J$57,'Results analysis (2013-22)'!J$62:J$67,'Results analysis (2013-22)'!J$74:J$92,'Results analysis (2013-22)'!J$110:J$133,'Results analysis (2013-22)'!J$136:J$150,'Results analysis (2013-22)'!J$154:J$163,'Results analysis (2013-22)'!J$169:J$176)   <- as written in B14  fmt 0%
        values: B=0.8455
[15] A="Median coverage rate from HKI's 2021 coverage surveys of GiveWell-supported campaigns"
    B  =MEDIAN('Results analysis (2013-22)'!J$21:J$40,'Results analysis (2013-22)'!J$44:J$50,'Results analysis (2013-22)'!J$57,'Results analysis (2013-22)'!J$62:J$67,'Results analysis (2013-22)'!J$89:J$92,'Results analysis (2013-22)'!J$112:J$133,'Results analysis (2013-22)'!J$145:J$150,'Results analysis (2013-22)'!J$158:J$163,'Results analysis (2013-22)'!J$170:J$176)   <- as written in B15  fmt 0%
        values: B=0.848
[16] A="Minimum coverage rate from HKI's 2021 coverage surveys of GiveWell-supported campaigns"
    B  =MIN('Results analysis (2013-22)'!J$21:J$40,'Results analysis (2013-22)'!J$44:J$50,'Results analysis (2013-22)'!J$57,'Results analysis (2013-22)'!J$62:J$67,'Results analysis (2013-22)'!J$89:J$92,'Results analysis (2013-22)'!J$112:J$133,'Results analysis (2013-22)'!J$145:J$150,'Results analysis (2013-22)'!J$158:J$163,'Results analysis (2013-22)'!J$170:J$176)   <- as written in B16  fmt 0%
        values: B=0.647
[17] A="Maximum coverage rate from HKI's 2021 coverage surveys of GiveWell-supported campaigns"
    B  =MAX('Results analysis (2013-22)'!J$21:J$40,'Results analysis (2013-22)'!J$44:J$50,'Results analysis (2013-22)'!J$57,'Results analysis (2013-22)'!J$62:J$67,'Results analysis (2013-22)'!J$89:J$92,'Results analysis (2013-22)'!J$112:J$133,'Results analysis (2013-22)'!J$145:J$150,'Results analysis (2013-22)'!J$158:J$163,'Results analysis (2013-22)'!J$170:J$176)   <- as written in B17  fmt 0%
        values: B=0.899
[18] A="Mean program-level coverage rate from HKI's 2018-2022 coverage surveys of GiveWell-supported campaigns"
    B  =AVERAGE('Results analysis (2013-22)'!L2:L)   <- as written in B18  fmt 0%
        values: B=0.8144618543
[19] A="Median program-level coverage rate from HKI's 2018-2022 coverage surveys of GiveWell-supported campaigns"
    B  =MEDIAN('Results analysis (2013-22)'!L2:L)   <- as written in B19  fmt 0%
        values: B=0.848
[20] A="Minimum program-level coverage rate from HKI's 2018-2022 coverage surveys of GiveWell-supported campaigns"
    B  =MIN('Results analysis (2013-22)'!L2:L)   <- as written in B20  fmt 0%
        values: B=0.61
[21] A="Maximum program-level coverage rate from HKI's 2018-2022 coverage surveys of GiveWell-supported campaigns"
    B  =MAX('Results analysis (2013-22)'!L2:L)   <- as written in B21  fmt 0%
        values: B=0.936
[23] A="Median adjustment factor, based on all coverage survey results"
    B  =median('Results analysis (2013-22)'!K2:K181)   <- as written in B23  fmt #,##0.00
        values: B=0.8273584906
[24] A="Median adjustment factor, based on 2021 coverage survey results"
    B  =MEDIAN('Results analysis (2013-22)'!K$21:K$40,'Results analysis (2013-22)'!K$44:K$50,'Results analysis (2013-22)'!K$56:K$57,'Results analysis (2013-22)'!K$62:K$67,'Results analysis (2013-22)'!K$89:K$92,'Results analysis (2013-22)'!K$112:K$133,'Results analysis (2013-22)'!K$145:K$150,'Results analysis (2013-22)'!K$158:K$163,'Results analysis (2013-22)'!K$170:K$176)   <- as written in B24  fmt #,##0.00
        values: B=0.8707070707
[26]
    A:B  ='Results analysis (2013-22)'!A189   <- as written in A26
        values: A=Percentage of total supplements monitore…, B=0.6636197597
```
