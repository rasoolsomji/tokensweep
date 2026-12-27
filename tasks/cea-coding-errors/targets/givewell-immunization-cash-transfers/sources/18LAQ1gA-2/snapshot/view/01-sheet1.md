# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Number of children enrolled in ZM-EIR as a proportion of Government of Sindh's EPI estimated annual live birth cohort*, by enrollment year (Oct 1, 2017-Jun 26, 2021)"
[3] A="Enrollment year" | B="Num of enrollments" | C="Govt. of Sindh's EPI Estimated annual live birth cohort" | D="% of EPI estimated annual live birth target achieved"
[4] C:D="-"
    A  entered values: A=2017
    B  entered values: B=58062  fmt #,##0
[5]
    A  entered values: A=2018
    B:C  entered values: B=1124480, C=1417672  fmt #,##0
    D  =B5/C5   <- as written in D5  fmt 0.0%
        values: D=0.7931877049
[6]
    A  entered values: A=2019
    B:C  entered values: B=1296414, C=1576946  fmt #,##0
    D  =B6/C6   <- as written in D6  fmt 0.0%
        values: D=0.8221042445
[7]
    A  entered values: A=2020
    B:C  entered values: B=1763421, C=1725479  fmt #,##0
    D  =B7/C7   <- as written in D7  fmt 0.0%
        values: D=1.021989256
[8]
    A  entered values: A=2021
    B:C  entered values: B=646037, C=1852565  fmt #,##0
    D  =B8/C8   <- as written in D8  fmt 0.0%
        values: D=0.3487256857
[9] A="Total"
    B:C  =SUM(B4:B8)   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4888414, C=6572662
    D  =B9/C9   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.7437494884
[11] A="*Calculated as 3.5% of the total population (source: EPI Targets)"
[12] A="2018 and 2019 do not include Districts Khairpur and Dadu as these districts were added on ZM-EIR in 2020."
[13] A="2020 estimates include Khairpur from March and Dadu from July as per ZM-EIR rollout."
[14] A="2021 estimate is as of Jun 26, 2021. The enrollment number is lower due to: a) vaccinator union went on strike from Feb 26 to May 3, 2021; and b) 1,302 vaccinators were laid off after Sindh High Court's declaration of these recruitments as illegal in February 2021."
```
