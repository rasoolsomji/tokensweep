# Summary (1)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year" | B="Average Monthly Expenditure" | C="Average Cost per Disbursement" | D="Average Cost per Disbursement (excl. Cash Transfers)" | E="Average Monthly Cost per Disbursement" | F="Average Monthly Cost per Disbursement (excl. Cash Transfers)"
[2]
    A  entered values: A=2017
    B  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A2,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,">0")   <- as written in B2  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: B=#N/A
    C  =SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A2)/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A2)   <- as written in C2  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: C=#N/A
    D  =(SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A2)-SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$10:$10,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A2))/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A2)   <- as written in D2  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: D=#N/A
    E  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A2,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,">0")   <- as written in E2  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: E=#N/A
    F  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A2,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,">0")   <- as written in F2  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: F=#N/A
[3]
    A  entered values: A=2018
    B  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A3,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,">0")   <- as written in B3  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: B=#N/A
    C  =SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A3)/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A3)   <- as written in C3  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: C=#N/A
    D  =(SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A3)-SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$10:$10,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A3))/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A3)   <- as written in D3  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: D=#N/A
    E  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A3,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,">0")   <- as written in E3  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: E=#N/A
    F  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A3,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,">0")   <- as written in F3  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: F=#N/A
[4]
    A  entered values: A=2019
    B  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A4,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,">0")   <- as written in B4  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: B=#N/A
    C  =SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A4)/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A4)   <- as written in C4  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: C=#N/A
    D  =(SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A4)-SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$10:$10,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A4))/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A4)   <- as written in D4  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: D=#N/A
    E  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A4,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,">0")   <- as written in E4  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: E=#N/A
    F  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A4,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,">0")   <- as written in F4  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: F=#N/A
[5]
    A  entered values: A=2020
    B  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A5,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,">0")   <- as written in B5  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: B=#N/A
    C  =SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A5)/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A5)   <- as written in C5  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: C=#N/A
    D  =(SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$88:$88,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A5)-SUMIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$10:$10,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A5))/SUMIFS('Spotlight Data Sheet Summary'!$J:$J,YEAR('Spotlight Data Sheet Summary'!$I:$I),$A5)   <- as written in D5  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: D=#N/A
    E  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A5,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$3:$3,">0")   <- as written in E5  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: E=#N/A
    F  =AVERAGEIFS('Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,YEAR('Source: NI Nov 2017 - Dec 2022 monthly reports'!$1:$1),$A5,'Source: NI Nov 2017 - Dec 2022 monthly reports'!$4:$4,">0")   <- as written in F5  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: F=#N/A
```
