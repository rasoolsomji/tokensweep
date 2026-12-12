# Rate of transfers per year

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year" | B="Committed transfers" | C="Source"
[2] C="http://www.givewell.org/files/DWDA%202009/GiveDirectly/GiveWell_GiveDirectly_financials_2016.xlsx, sheet '2015-Rate of money moved'"
    A  entered values: A=2013
    B  entered values: B=2777725  fmt "$"#,##0
[3] C="http://www.givewell.org/files/DWDA%202009/GiveDirectly/GiveWell_GiveDirectly_financials_2016.xlsx, sheet '2015-Commitments by month'"
    A  entered values: A=2014
    B  entered values: B=10145852  fmt "$"#,##0
[4] C="January to June data from http://www.givewell.org/files/DWDA%202009/GiveDirectly/GiveWell_GiveDirectly_financials_2016.xlsx, sheet '2015-Commitments by month.' July to December data from sheet '2016 May-Commitments + revenue.'"
    A  entered values: A=2015
    B  =6646752+7213533   <- as written in B4  fmt "$"#,##0
        values: B=13860285
[5] C="January to July data from http://www.givewell.org/files/DWDA%202009/GiveDirectly/GiveWell_GiveDirectly_financials_2016.xlsx, sheet '2016 - Commitments.' See formula for August to December."
    A  entered values: A=2016
    B  =12443130+SUM('Aug 2016 - July 2017'!C18:G18)   <- as written in B5  fmt "$"#,##0
        values: B=30106436
[6] C="See formula"
    A  entered values: A=2017
    B  =SUM('Aug 2016 - July 2017'!H18:N18)+sum('Mar 2017 - Feb 2018'!H17:L17)   <- as written in B6  fmt "$"#,##0
        values: B=29300242
[7] A="2018 (Jan-Feb)" | C="See formula"
    B  =sum('Mar 2017 - Feb 2018'!M17:N17)   <- as written in B7  fmt "$"#,##0
        values: B=22211959
```
