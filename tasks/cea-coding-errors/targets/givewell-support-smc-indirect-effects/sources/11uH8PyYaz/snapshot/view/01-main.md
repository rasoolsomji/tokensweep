# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Total view of ACCESS-SMC in 2015" | C="Total view of ACCESS-SMC in 2016" | D="Total view of ACCESS-SMC in 2015-2016" | E="Notes" | F="-"
[2] A="Total cost for all of ACCESS-SMC" | E="See "2015 ACCESS-SMC costs" and "2016 ACCESS-SMC costs" sheets" | F="-"
    B  ='2015 ACCESS-SMC costs'!I24   <- as written in B2  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=18573988.92
    C  ='2016 ACCESS-SMC costs'!I24   <- as written in C2  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=26363762.42
    D  =sum(B2:C2)   <- as written in D2  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=44937751.33
[3] A="Total ACCESS-SMC target population" | E="See "Coverage" sheet" | F="-"
    B  =sum(Coverage!F7:F13)   <- as written in B3  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3423337
    C  ='2016 ACCESS-SMC costs'!I27   <- as written in C3  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6965402
    D  =sum(B3:C3)   <- as written in D3  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10388739
[4] A="Coverage rate: % of targeted children who received at least 1 cycle of treatment" | E="See "Coverage" sheet" | F="-"
    B  =Coverage!B15   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.8694524839
    C  =Coverage!O30   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.9266812286
    D  =sumproduct(B4:C4,B$3:C$3)/sum(B$3:C$3)   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.9078229938
[5] A="Coverage rate: % of targeted children who received at least 2 cycles of treatment" | E="See "Coverage" sheet" | F="-"
    B  =(B4+B6)/2   <- as written in B5  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.7641292049
    C  =sum(Coverage!D30:F30)   <- as written in C5  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.8352475943
    D  =sumproduct(B5:C5,B$3:C$3)/sum(B$3:C$3)   <- as written in D5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.8118123907
[6] A="Coverage rate: % of targeted children who received at least 3 cycles of treatment" | E="See "Coverage" sheet" | F="-"
    B  =Coverage!C15   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.6588059259
    C  =Coverage!P30   <- as written in C6  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.7008920838
    D  =sumproduct(B6:C6,B$3:C$3)/sum(B$3:C$3)   <- as written in D6  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.6870236921
[7] A="Coverage rate: % of targeted children who received all 4 cycles of treatment" | E="See "Coverage" sheet" | F="-"
    B  =Coverage!D15   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4627982845
    C  =Coverage!Q30   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.5309695606
    D  =sumproduct(B7:C7,B$3:C$3)/sum(B$3:C$3)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.508505501
[8] A="% of kids who got exactly 1 cycle" | E="Calculation"
    B  =B4-B5   <- as written in B8  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.105323279
    C  =Coverage!C30   <- as written in C8  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09143363434
    D  =sumproduct(B8:C8,B$3:C$3)/sum(B$3:C$3)   <- as written in D8  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09601060316
    F  entered values: F=1
[9] A="% of kids who got exactly 2 cycles" | E="Calculation"
    B  =B5-B6   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.105323279
    C  =Coverage!D30   <- as written in C9  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1343555105
    D  =sumproduct(B9:C9,B$3:C$3)/sum(B$3:C$3)   <- as written in D9  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1247886986
    F  entered values: F=2
[10] A="% of kids who got exactly 3 cycles" | E="Calculation"
    B  =B6-B7   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1960076414
    C  =Coverage!E30   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1699225232
    D  =sumproduct(B10:C10,B$3:C$3)/sum(B$3:C$3)   <- as written in D10  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1785181911
    F  entered values: F=3
[11] A="% of kids who got all 4 cycles" | E="Calculation"
    B  =B7   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4627982845
    C  =Coverage!F30   <- as written in C11  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.5309695606
    D  =sumproduct(B11:C11,B$3:C$3)/sum(B$3:C$3)   <- as written in D11  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.508505501
    F  entered values: F=4
[12] A="Adjustment to get from coverage survey figures to actual coverage (surveys may overestimate coverage due to unreliability of SMC cards and recall; they may underestimate coverage because treatment may have been given to some children who were 5 years old or older (which would have some effect though less than for <5 year olds) and some children who migrated or who were outside of the specified cat…" | E="Arbitrary assumption, based on one's view of how reliable the coverage surveys are and one's prior about whether kids are likely to be reached with treatments. For methodology of coverage surveys, see http://www.givewell.org/node/2770#Coveragesurveys . See sheet "Coverage" for other comparisons." | F="-"
    B:C  entered values: B=1, C=1  fmt 0%
    D  =sumproduct(B12:C12,B$3:C$3)/sum(B$3:C$3)   <- as written in D12  fmt 0%
        values: D=1
[13] A="Overall adjustment for lack of adherence to treatment regimen" | E="See sheet "Adherence" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third treatments are supposed to be given by a child's caretaker. It's possible that the first dose of SMC may not always be directly observed." | F="-"
    B  =Adherence!H23   <- as written in B13  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.8751699534
    C  =Adherence!H23   <- as written in C13  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.8751699534
    D  =sumproduct(B13:C13,B$3:C$3)/sum(B$3:C$3)   <- as written in D13  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.8751699534
[14] F="-"
[15] A="Total person-months of coverage" | E="Calculation" | F="-"
    B:C  =B3*SUMPRODUCT(B8:B11, $F8:$F11)*B12*B13   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8254541.591, C=18249878.87
    D  =sum(B15:C15)   <- as written in D15  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=26504420.46
[16] A="Equivalent 4-cycles of person-months of coverage" | E="Calculation" | F="-"
    B:C  =B15/4   <- as written in B16  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2063635.398, C=4562469.719
    D  =sum(B16:C16)   <- as written in D16  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=6626105.116
[17] A="Sanity check: Effective coverage rate for 4-cycles of person-months of coverage" | E="Calculation" | F="-"
    B:D  =B16/B3   <- as written in B17  fmt 0%
        values: B=0.6028139788, C=0.6550188659, D=0.6378161119
[18] F="-"
[19] A="Cost per equivalent child treated with 4 cycles" | E="Calculation" | F="-"
    B:C  =B2/B16   <- as written in B19  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=9.000615583, C=5.778397237
    D  =sumproduct(B19:C19,B$3:C$3)/sum(B$3:C$3)   <- as written in D19  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=6.840194948
[20] A="Sanity check: Cost per child targeted (i.e., cost for 4 treatments per child if coverage and adherence were 100%)" | E="Calculation" | F="-"
    B:D  =B2/B3   <- as written in B20  fmt "$"#,##0.00
        values: B=5.425696891, C=3.784959205, D=4.325621361
[21] A="Sanity check: overall adjustment on cost per child targeted" | E="Calculation" | F="-"
    B:D  =B19/B20   <- as written in B21  fmt 0%
        values: B=1.658886547, C=1.526673585, D=1.581320781
```
