# GiveWells summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Through July 2016" [note] | C="Aug 2016 - July 2017" | D="August 2017 - Feb 2018" | E="Total"
[2] A="Funds transferred to households"
    B  entered values: B=41263564  fmt "$"#,##0_);[Red]\("$"#,##0\)
    C  ='Aug 2016 - July 2017'!O18   <- as written in C2  (pattern 1 of 3 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: C=35839544
    D  =sum('Mar 2017 - Feb 2018'!H17:N17)   <- as written in D2  (pattern 2 of 3 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: D=33335962
    E  =SUM(B2:D2)   <- as written in E2  (pattern 3 of 3 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: E=110439070
[3] A="Total spending"
    B  entered values: B=50130768  fmt "$"#,##0_);[Red]\("$"#,##0\)
    C  ='Aug 2016 - July 2017'!O41-'Aug 2016 - July 2017'!O37   <- as written in C3  (pattern 1 of 3 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: C=44532105
    D  =sum('Mar 2017 - Feb 2018'!H39:N39)   <- as written in D3  (pattern 2 of 3 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: D=38402458
    E  =SUM(B3:D3)   <- as written in E3  (pattern 3 of 3 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: E=133065331
[4] A="% of total spending transferred to households"
    B:E  =B2/B3   <- as written in B4  fmt 0.0%
        values: B=0.8231185287, C=0.804802378, D=0.868068445, E=0.8299612617
[8] A="Spending breakdown: August 2016 to July 2017"
[10] A="Transfers to households"
    B  =SUMIF('Aug 2016 - July 2017'!Q$18:Q$40,'GiveWells summary'!A10,'Aug 2016 - July 2017'!O$18:O$40)   <- as written in B10  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=35839544
    C  =B10/B$16   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.804802378
[11] A="Financial fees and currency exchange"
    B  =SUMIF('Aug 2016 - July 2017'!Q$18:Q$40,'GiveWells summary'!A11,'Aug 2016 - July 2017'!O$18:O$40)   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=128667
    C  =B11/B$16   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.002889308736
[12] A="Staff salaries, travel and professional fees"
    B  =SUMIF('Aug 2016 - July 2017'!Q$18:Q$40,'GiveWells summary'!A12,'Aug 2016 - July 2017'!O$18:O$40)   <- as written in B12  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=5750884
    C  =B12/B$16   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1291401788
[13] A="Software"
    B  =SUMIF('Aug 2016 - July 2017'!Q$18:Q$40,'GiveWells summary'!A13,'Aug 2016 - July 2017'!O$18:O$40)   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=1671044
    C  =B13/B$16   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.03752447813
[14] A="Other"
    B  =SUMIF('Aug 2016 - July 2017'!Q$18:Q$40,'GiveWells summary'!A14,'Aug 2016 - July 2017'!O$18:O$40)   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=1141966
    C  =B14/B$16   <- as written in C14  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.02564365641
[16] A="Total"
    B:C  =SUM(B10:B14)   <- as written in B16  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=44532105, C=1
[20] A="Spending breakdown: August 2017 to February 2018"
[22] A="Transfers to households"
    B  =SUMIF('Mar 2017 - Feb 2018'!R$17:R$40,'GiveWells summary'!A22,'Mar 2017 - Feb 2018'!Q$17:Q$40)   <- as written in B22  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=33335962
    C  =B22/$B$28   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.868068445
[23] A="Financial fees and currency exchange"
    B  =SUMIF('Mar 2017 - Feb 2018'!R$17:R$40,'GiveWells summary'!A23,'Mar 2017 - Feb 2018'!Q$17:Q$40)   <- as written in B23  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=428348
    C  =B23/$B$28   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.01115418185
[24] A="Staff salaries, travel and professional fees"
    B  =SUMIF('Mar 2017 - Feb 2018'!R$17:R$40,'GiveWells summary'!A24,'Mar 2017 - Feb 2018'!Q$17:Q$40)   <- as written in B24  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=3427475
    C  =B24/$B$28   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.08925144844
[25] A="Software"
    B  =SUMIF('Mar 2017 - Feb 2018'!R$17:R$40,'GiveWells summary'!A25,'Mar 2017 - Feb 2018'!Q$17:Q$40)   <- as written in B25  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=598667
    C  =B25/$B$28   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.01558928858
[26] A="Other"
    B  =SUMIF('Mar 2017 - Feb 2018'!R$17:R$40,'GiveWells summary'!A26,'Mar 2017 - Feb 2018'!Q$17:Q$40)   <- as written in B26  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=612006
    C  =B26/$B$28   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.01593663614
[28] A="Total"
    B  =sum(B22:B26)   <- as written in B28  (pattern 1 of 2 in this row)  fmt "$"#,##0_);[Red]\("$"#,##0\)
        values: B=38402458
    C  =B28/$B$28   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=1
```
