# Founders Pledge with our inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="TaRL cost-effectiveness analysis using Founders Pledge calculation method with our inputs"
[3] B="Pessimistic (10%)" | C="Middle (50%)" | D="Optimistic (90%)" | E="Note:"
[4] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[5] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[6] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[7] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[8] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[9] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[10] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[11] E="These rows used by Founders Pledge to calculate rows 13 and 14. We started from information from J-PAL on row 14 directly."
[13] A="SD's/$"
    B:D  =B14/100   <- as written in B13
        values: B=0.0061, C=0.0061, D=0.0293
[14] A="SD's/$100" | E="Discussion with J-PAL on TaRL studies in India"
    B:D  entered values: B=0.61, C=0.61, D=2.93
[15] A="Income benefits"
[16] A="Annual salary increase per SD" | E="Modified using EducationReturns worksheet values (Founders Pledge range: 1% to 25%)"
    B  =EducationReturns!I6   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.2
    C  =EducationReturns!I4   <- as written in C16  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.4
    D  =EducationReturns!I3   <- as written in D16  (pattern 3 of 3 in this row)  fmt 0%
        values: D=1.8
[17] A="Proportion of increase that is additional" | E="Kept Founders Pledge values"
    B:D  entered values: B=0.5, C=0.8, D=1  fmt 0%
[18] A="Net increase per SD" | E="Calculation"
    B:D  =B16*B17   <- as written in B18  fmt 0%
        values: B=0.1, C=0.32, D=1.8
[19] A="ln(income)" | E="Calculation"
    B:D  =LN(1+B18)   <- as written in B19
        values: B=0.0953101798, C=0.2776317366, D=1.029619417
[20] A="Years till benefit" | E="Modified to same values as main calculation spreadsheet (Founders Pledge: 8 for all cases)"
    B:D  ='Main calculation'!B9   <- as written in B20  fmt 0
        values: B=8, C=5, D=3
[21] A="Duration of benefits" | E="Modified to same values as main calculation spreadsheet (Founders Pledge values: 2, 5, 20)"
    B:D  ='Main calculation'!B8   <- as written in B21  fmt 0
        values: B=20, C=30, D=40
[22] A="Discount rate" | E="Modified to same values as main calculation spreadsheet (Founders Pledge: 5% all cases)"
    B:D  ='Main calculation'!B6   <- as written in B22  fmt 0.0%
        values: B=0.06, C=0.04, D=0.025
[23] A="PV of ln(income), per SD" | E="Calculation"
    B:D  =(-PV(B22,B21,B19,0,1)) * 1/(1+B20*B22)   <- as written in B23  fmt #,##0.000000
        values: B=0.7829677493, C=4.16070827, D=24.64415092
[24] A="PV of ln(income), per $" | E="Calculation"
    B:D  =B23*B13   <- as written in B24
        values: B=0.00477610327, C=0.02538032045, D=0.7220736218
[26] A="Cost per unit of ln(income)" | E="Calculation"
    B:D  =1/B24   <- as written in B26
        values: B=209.3757072, C=39.40060576, D=1.384900334
[27] A="Cost to double income" | E="Calculation"
    B:D  =B26*LN(2)   <- as written in B27
        values: B=145.1281811, C=27.3104188, D=0.9599397618
[29] A="Ratio to GiveDirectly value" | E="GiveDirectly value of 0.00238 from GiveWell 2019 version 6 cost-effectiveness analysis. This row added to Founders Pledge analysis."
    B:D  =ROUND(B24/0.00238,0)   <- as written in B29  fmt 0
        values: B=2, C=11, D=303
```
