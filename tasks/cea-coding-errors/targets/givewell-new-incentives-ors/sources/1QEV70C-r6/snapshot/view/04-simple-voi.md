# Simple VOI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Simple VOI"
[2] B="Counterfactual world is 8x funding bar" | C="Counterfactual world is 10x funding bar" | D="Counterfactual world is 12x funding bar" | E="Notes"
[3] A="Grant size" | E="From "VOI" tab"
    B:D  =VOI!$B$3*1000000   <- as written in B3  fmt "$"#,##0
        values: B=6593815, C=6593815, D=6593815
[4] A="Baseline parameters"
[5] A="Cost-effectiveness of counterfactual opportunity"
    B:D  entered values: B=8, C=10, D=12  fmt #,##0
[6] A="Discount rate" | E="From "VOI" tab"
    B:D  =VOI!B$11   <- as written in B6  fmt 0%
        values: B=0.04, C=0.04, D=0.04
[7] A="Probability that we fund this program in the absence of study" | E="From "VOI" tab"
    B:D  =VOI!B14   <- as written in B7  fmt 0%
        values: B=0.5, C=0.328, D=0.204
[8] A="Assuming we fund program in future, how long would we fund for (years)" | E="Assumption. We've typically assumed this in CEAs, but we haven't explored this in depth at all."
    B:D  =VOI!B15   <- as written in B8  fmt #,##0
        values: B=10, C=10, D=10
[9] A="Assuming we fund this program in future, how much would fund per year?" | E="From "VOI" tab"
    B:D  =VOI!$B$27*1000000   <- as written in B9  fmt "$"#,##0
        values: B=27981395.51, C=27981395.51, D=27981395.51
[10] A="Scenario 1: We update our view and direct funding to this program"
[11] A="Probability of scenario 1" | E="From "VOI" tab"
    B:D  =VOI!B39   <- as written in B11  fmt 0%
        values: B=0.28125, C=0.247968, D=0.182682
[12] A="Change in funding to program per year if we update" | E="Calc"
    B:D  =(1-B7)*B9   <- as written in B12  fmt "$"#,##0
        values: B=13990697.76, C=18803497.78, D=22273190.83
[13] A="Adjusted best guess on CE of this reallocated funding (x cash)" | E="From "VOI" tab"
    B:D  =VOI!B$47   <- as written in B13  fmt #,##0
        values: B=10.64309347, C=11.93385342, D=13.0897077
[14] A="Expected value of increase in units of value from trial" [note] | E="Calc"
    B:D  =PV(B6,B8,-((B13-B5)*0.00335*B12*B11))   <- as written in B14  fmt #,##0
        values: B=282590.8243, C=245003.0341, D=120476.3618
[15] A="Scenario 2: We update our view and redirect funding away from this program"
[16] A="Probability of scenario 2" | E="From "VOI" tab"
    B:D  =VOI!B40   <- as written in B16  fmt 0%
        values: B=0.16875, C=0.174168, D=0.136782
[17] A="Change in funding to program per year if we update" | E="Calc"
    B:D  =B7*B9   <- as written in B17  fmt "$"#,##0
        values: B=13990697.76, C=9177897.728, D=5708204.684
[18] A="Adjusted best guess on CE of this reallocated funding (x cash)" | E="From "VOI" tab"
    B:D  =VOI!B$55   <- as written in B18  fmt #,##0
        values: B=4.948628762, C=6.458033386, D=7.433587122
[19] A="Expected value of increase in units of value from trial" [note] | E="Calc"
    B:D  =PV(B6,B8,-((B5-B18)*0.00335*B17*B16))   <- as written in B19  fmt #,##0
        values: B=195745.5205, C=153840.1413, D=96876.24381
[20] A="Scenario 3: We make no change to our funding"
[21] A="Probability of scenario 3" | E="From "VOI" tab"
    B:D  =VOI!B41   <- as written in B21  fmt 0%
        values: B=0.55, C=0.577864, D=0.680536
[22] A="Expected value of increase in units of value from trial"
    B:D  entered values: B=0, C=0, D=0  fmt #,##0
[23] A="Total benefits"
[24] A="From learning value" | E="Calc"
    B:D  =B14+B19+B22   <- as written in B24  fmt #,##0
        values: B=478336.3448, C=398843.1754, D=217352.6056
[25] A="From direct benefits of program" | E="From "CEA" tab"
    B:D  =CEA!$B$156   <- as written in B25  fmt #,##0
        values: B=231645.2586, C=231645.2586, D=231645.2586
[26] A="Ad hoc adjustments" | E="From "VOI" tab"
    B:D  =VOI!$B$87   <- as written in B26  fmt 0%
        values: B=-0.1, C=-0.1, D=-0.1
[27] A="Cost-effectiveness"
[28] A="Cost-effectiveness of each counterfactual world" [note] | E="Calc"
    B:D  =(SUM(B24:B25)*(1+B26))/B3/0.00335   <- as written in B28  fmt #,##0
        values: B=28.92730935, C=25.68845993, D=18.29385445
[29] A="Weight on each counterfactual funding bar" | E="From "VOI" tab"
    B:D  =VOI!B9   <- as written in B29  fmt 0%
        values: B=0.15, C=0.5, D=0.35
[30] A="Overall cost-effectiveness" | E="Calc"
    B  =AVERAGE.WEIGHTED(B28:D28,B29:D29)   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  fmt #,##0
        values: B=23.58617543
```
