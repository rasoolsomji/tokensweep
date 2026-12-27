# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="METHOD 1 – BASED ON INCOME EFFECTS"
[2] A="Returns to education (Additional years of schooling -> Income increase)"
[3] A="Findings" | F="Source" | G="Notes"
[4] B="additional year of schooling" | C="=" | E="income increase" | F="Woodleigh Impact (informed by Psacharopoulos and Patrinos & World Bank)"
    A  entered values: A=1
    D  entered values: D=0.1  fmt 0%
[5] B="additional year of schooling" | C="=" | E="income increase" | F="EA Quebec (using Duflo, 2017)"
    A  entered values: A=1
    D  entered values: D=0.1904761905  fmt 0.00%
[6] B="additional year of schooling" | C="=" | E="income increase (World average)" | F="Psacharopoulos and Patrinos, 2018"
    A  entered values: A=1
    D  entered values: D=0.088  fmt 0.0%
[7] B="additional year of schooling" | C="=" | E="income increase (in SSA)" | F="Psacharopoulos and Patrinos, 2018"
    A  entered values: A=1
    D  entered values: D=0.105  fmt 0.0%
[8] B="additional year of schooling (Primary school)" | C="=" | E="income increase" | F="Psacharopoulos and Patrinos, 2018"
    A  entered values: A=1
    D  entered values: D=0.254  fmt 0.0%
[9] B="additional year of schooling" | C="=" | E="income increase (World average)" | F="World Bank, 2014"
    A  entered values: A=1
    D  entered values: D=0.097  fmt 0.0%
[10] B="additional year of schooling" | C="=" | E="income increase (World average)" | F="World Bank, 2014"
    A  entered values: A=1
    D  entered values: D=0.101  fmt 0.0%
[11] B="additional year of schooling" | C="=" | E="income increase (in SSA)" | F="World Bank, 2014"
    A  entered values: A=1
    D  entered values: D=0.124  fmt 0.0%
[12] B="additional year of schooling (Primary school)" | C="=" | E="income increase" | F="World Bank, 2014"
    A  entered values: A=1
    D  entered values: D=0.106  fmt 0.0%
[13] B="additional year of schooling (Primary school)" | C="=" | E="income increase" | F="World Bank, 2014"
    A  entered values: A=1
    D  entered values: D=0.115  fmt 0.0%
[14] B="additional year of schooling (Primary school)" | C="=" | E="income increase (in SSA)" | F="World Bank, 2014"
    A  entered values: A=1
    D  entered values: D=0.144  fmt 0.0%
[15] B="additional year of schooling" | C="=" | E="income increase" | F="Filmer and Schady, 2014"
    A  entered values: A=1
    D  entered values: D=0  fmt 0%
[16] C="AVERAGE"
    D  =AVERAGE(D4:D15)   <- as written in D16  fmt 0%
        values: D=0.1187063492
[18] A="Returns to education (SD increase in test scores = Additional years of schooling)"
[19] A="Findings" | F="Source" | G="Notes"
[20] B="SD increase in test scores" | C="=" | E="additional years of schooling" | F="Woodleigh Impact (using Sabbates et al., 2018)" | G="1.666666667 to 6.9 additional years of schooling"
    A  entered values: A=1
    D  =AVERAGE(1.666666667,6.9)   <- as written in D20
        values: D=4.283333334
[21] B="SD increase in test scores" | C="=" | E="additional years of schooling" | F="EA Quebec (using Duflo, 2017)" | G="8.4 to 10.5 additional years of schooling"
    A  entered values: A=1
    D  =AVERAGE(8.4,10.5)   <- as written in D21
        values: D=9.45
[22] B="SD increase in test scores" | C="=" | E="additional years of schooling" | F="EA Quebec (using World Bank, 2014 and Hanushek et al., 2016)" | G="1 to 4.5 additional years of schooling"
    A  entered values: A=1
    D  =AVERAGE(1,4.5)   <- as written in D22
        values: D=2.75
[23] C="AVERAGE"
    D  =AVERAGE(D20:D22)   <- as written in D23
        values: D=5.494444445
[25] A="Returns to education (SD increase in test scores -> Income increase)"
[26] A="Findings" | F="Source" | G="Notes"
[27] B="SD increase in test scores" | C="=" | E="income increase" | F="Hanushek et al., 2013" | G="12% to 25%"
    A  entered values: A=1
    D  =AVERAGE(0.12,0.25)   <- as written in D27  fmt 0.00%
        values: D=0.185
[28] B="SD increase in test scores" | C="=" | E="income increase" | F="Hanushek et al., 2016" | G="10% to 45%"
    A  entered values: A=1
    D  =AVERAGE(0.1,0.45)   <- as written in D28  fmt 0.00%
        values: D=0.275
[29] B="SD increase in test scores" | C="=" | E="income increase" | F="Founders Pledge" | G="1 to 25%"
    A  entered values: A=1
    D  =AVERAGE(0.01,0.25)   <- as written in D29  fmt 0.00%
        values: D=0.13
[30] B="SD increase in test scores" | C="=" | E="income increase" | F="EA Quebec (using Bettinger et al., 2014 and 2017 [Unpublished; Cited by FP and GW in their reports])"
    A  entered values: A=1
    D  entered values: D=0.4  fmt 0%
[31] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D4"
    A  entered values: A=1
    D  =$D$20*D4   <- as written in D31  fmt 0.00%
        values: D=0.4283333334
[32] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D5"
    A  entered values: A=1
    D  =$D$20*D5   <- as written in D32  fmt 0.00%
        values: D=0.815873016
[33] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D6"
    A  entered values: A=1
    D  =$D$20*D6   <- as written in D33  fmt 0.00%
        values: D=0.3769333333
[34] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D7"
    A  entered values: A=1
    D  =$D$20*D7   <- as written in D34  fmt 0.00%
        values: D=0.44975
[35] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D8"
    A  entered values: A=1
    D  =$D$20*D8   <- as written in D35  fmt 0.00%
        values: D=1.087966667
[36] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D9"
    A  entered values: A=1
    D  =$D$20*D9   <- as written in D36  fmt 0.00%
        values: D=0.4154833333
[37] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D10"
    A  entered values: A=1
    D  =$D$20*D10   <- as written in D37  fmt 0.00%
        values: D=0.4326166667
[38] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D11"
    A  entered values: A=1
    D  =$D$20*D11   <- as written in D38  fmt 0.00%
        values: D=0.5311333334
[39] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D12"
    A  entered values: A=1
    D  =$D$20*D12   <- as written in D39  fmt 0.00%
        values: D=0.4540333334
[40] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D13"
    A  entered values: A=1
    D  =$D$20*D13   <- as written in D40  fmt 0.00%
        values: D=0.4925833334
[41] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D14"
    A  entered values: A=1
    D  =$D$20*D14   <- as written in D41  fmt 0.00%
        values: D=0.6168
[42] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$19*D15"
    A  entered values: A=1
    D  =$D$20*D15   <- as written in D42  fmt 0.00%
        values: D=0
[43] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D4"
    A  entered values: A=1
    D  =$D$21*D4   <- as written in D43  fmt 0.00%
        values: D=0.945
[44] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D5"
    A  entered values: A=1
    D  =$D$21*D5   <- as written in D44  fmt 0.00%
        values: D=1.8
[45] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D6"
    A  entered values: A=1
    D  =$D$21*D6   <- as written in D45  fmt 0.00%
        values: D=0.8316
[46] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D7"
    A  entered values: A=1
    D  =$D$21*D7   <- as written in D46  fmt 0.00%
        values: D=0.99225
[47] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D8"
    A  entered values: A=1
    D  =$D$21*D8   <- as written in D47  fmt 0.00%
        values: D=2.4003
[48] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D9"
    A  entered values: A=1
    D  =$D$21*D9   <- as written in D48  fmt 0.00%
        values: D=0.91665
[49] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D10"
    A  entered values: A=1
    D  =$D$21*D10   <- as written in D49  fmt 0.00%
        values: D=0.95445
[50] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D11"
    A  entered values: A=1
    D  =$D$21*D11   <- as written in D50  fmt 0.00%
        values: D=1.1718
[51] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D12"
    A  entered values: A=1
    D  =$D$21*D12   <- as written in D51  fmt 0.00%
        values: D=1.0017
[52] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D13"
    A  entered values: A=1
    D  =$D$21*D13   <- as written in D52  fmt 0.00%
        values: D=1.08675
[53] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D14"
    A  entered values: A=1
    D  =$D$21*D14   <- as written in D53  fmt 0.00%
        values: D=1.3608
[54] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$20*D15"
    A  entered values: A=1
    D  =$D$21*D15   <- as written in D54  fmt 0.00%
        values: D=0
[55] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D4"
    A  entered values: A=1
    D  =$D$22*D4   <- as written in D55  fmt 0.00%
        values: D=0.275
[56] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D5"
    A  entered values: A=1
    D  =$D$22*D5   <- as written in D56  fmt 0.00%
        values: D=0.5238095239
[57] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D6"
    A  entered values: A=1
    D  =$D$22*D6   <- as written in D57  fmt 0.00%
        values: D=0.242
[58] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D7"
    A  entered values: A=1
    D  =$D$22*D7   <- as written in D58  fmt 0.00%
        values: D=0.28875
[59] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D8"
    A  entered values: A=1
    D  =$D$22*D8   <- as written in D59  fmt 0.00%
        values: D=0.6985
[60] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D9"
    A  entered values: A=1
    D  =$D$22*D9   <- as written in D60  fmt 0.00%
        values: D=0.26675
[61] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D10"
    A  entered values: A=1
    D  =$D$22*D10   <- as written in D61  fmt 0.00%
        values: D=0.27775
[62] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D11"
    A  entered values: A=1
    D  =$D$22*D11   <- as written in D62  fmt 0.00%
        values: D=0.341
[63] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D12"
    A  entered values: A=1
    D  =$D$22*D12   <- as written in D63  fmt 0.00%
        values: D=0.2915
[64] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D13"
    A  entered values: A=1
    D  =$D$22*D13   <- as written in D64  fmt 0.00%
        values: D=0.31625
[65] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D14"
    A  entered values: A=1
    D  =$D$22*D14   <- as written in D65  fmt 0.00%
        values: D=0.396
[66] B="SD increase in test scores" | C="=" | E="income increase" | F="Calculation" | G="$D$21*D15"
    A  entered values: A=1
    D  =$D$22*D15   <- as written in D66  fmt 0.00%
        values: D=0
[67] C="AVERAGE"
    D  =AVERAGE(D27:D30)   <- as written in D67  fmt 0.00%
        values: D=0.2475
[68] A="METHOD 2 – BASED ON GDP EFFECTS"
[69] A="Returns to education -> GDP impacts"
[70] A="Findings" | F="Period" | G="Source" | K="Notes"
[71] B="SD increase in test scores" | C="=" | E="increase in GDP over an 80-year period (in terms of the present value of future GDP)" | G="The Knowledge Capital of Nations, Hanushek [Cited by FP, pg. 51]." | K=""This approach results in an estimate that a 25-point increase in scores on PISA, a prominent international test, for the entire population (a quarter of a standard deviation) would lead to GDP being on average 6% higher over an 80-year period, or that wages for all workers would be 12% higher." AND "Separately address objections related to causality in a number of ways, to argue that the relation…"
    A,F  entered values: A=0.25, F=80
    D  entered values: D=0.062  fmt 0.0%
[72] B="SD increase in test scores" | C="=" | E="increase in wages over an 80-year period (in terms of the present value of future GDP)" | G="The Knowledge Capital of Nations, Hanushek [Cited by FP, pg. 51]." | K=""This approach results in an estimate that a 25-point increase in scores on PISA, a prominent international test, for the entire population (a quarter of a standard deviation) would lead to GDP being on average 6% higher over an 80-year period, or that wages for all workers would be 12% higher." AND "Separately address objections related to causality in a number of ways, to argue that the relation…"
    A,F  entered values: A=0.25, F=80
    D  entered values: D=0.12  fmt 0%
[73] B="SD increase in test scores" | C="=" | E="increase in GDP over an 80-year period (in terms of the present value of future GDP)" | G="Hanushek et. al 2012"
    A,F  entered values: A=0.25, F=80
    D  entered values: D=0.043  fmt 0.0%
[74] B="SD increase in test scores" | C="=" | E="increase in GDP over 40 years" | G="Calculation using above data in line below assuming no diminishing marginal return"
    A,F  entered values: A=0.25, F=40
    D  =D75*D23/4   <- as written in D74  fmt 0.00%
        values: D=0.005082361111
[75] B="additional year of schooling" | C="=" | E="increase in GDP over 40 years" | G="Hanushek et. al 2008"
    A,F  entered values: A=1, F=40
    D  entered values: D=0.0037  fmt 0.00%
[77] A="Effect of this intervention on test scores" | G="From CEA tab"
    D  ='CEA (Rwanda)'!B49   <- as written in D77  fmt 0.00
        values: D=0.2547942029
[78] A="Assume diminishing marginal returns and decrease additional effect by:" | G="Assumption"
    D  entered values: D=0.5  fmt 0%
[80] B="SD increase in test scores" | C="=" | E="increase in GDP over an 80-year period (in terms of the present value of future GDP)" | G="Calculation"
    A  =D$77   <- as written in A80  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =D71+D71*D$78*(A80-A71)/A71   <- as written in D80  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.06259448116
    F  entered values: F=80
[81] B="SD increase in test scores" | C="=" | E="increase in wages over an 80-year period (in terms of the present value of future GDP)" | G="Calculation"
    A  =D$77   <- as written in A81  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =D72+D72*D$78*(A81-A72)/A72   <- as written in D81  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.1211506087
    F  entered values: F=80
[82] B="SD increase in test scores" | C="=" | E="increase in GDP over an 80-year period (in terms of the present value of future GDP)" | G="Calculation"
    A  =D$77   <- as written in A82  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =D73+D73*D$78*(A82-A73)/A73   <- as written in D82  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.04341230145
    F  entered values: F=80
[83] B="SD increase in test scores" | C="=" | E="increase in GDP over 40 years" | G="Calculation"
    A  =D$77   <- as written in A83  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =D74+D74*D$78*(A83-A74)/A74   <- as written in D83  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.005131092852
    F  entered values: F=40
[86] A="Number of years delay before intervention has an effect:" | G="From CEA tab but divided by 2 and rounded up as will start having an effect even before 7 years"
    D  =ROUNDUP('CEA (Rwanda)'!B14/2,0)   <- as written in D86
        values: D=4
[88] B="SD increase in test scores" | C="=" | E="per year economic growth after delay" | G="Calculation"
    A  =A80   <- as written in A88  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =(1+D80)^(1/(F71-D$86))-1   <- as written in D88  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: D=0.0007991815612
[89] B="SD increase in test scores" | C="=" | E="per year economic growth after delay" | G="Calculation"
    A  =A81   <- as written in A89  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =(1+D81)^(1/(F72-D$86))-1   <- as written in D89  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: D=0.001505810058
[90] B="SD increase in test scores" | C="=" | E="per year economic growth after delay" | G="Calculation"
    A  =A82   <- as written in A90  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =(1+D82)^(1/(F73-D$86))-1   <- as written in D90  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: D=0.000559319536
[91] B="SD increase in test scores" | C="=" | E="per year economic growth after delay" | G="Calculation"
    A  =A83   <- as written in A91  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=0.2547942029
    D  =(1+D83)^(1/(F74-D$86))-1   <- as written in D91  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: D=0.0001421760409
[93] C="AVERAGE"
    D  =AVERAGE(D88:D91)   <- as written in D93  fmt 0.0000%
        values: D=0.0007516217989
[95] A="Number of papers showing a positive effect on cross country models"
    D  entered values: D=8
[96] A="Number of papers showing a null effect on cross country models"
    D  entered values: D=4
[98] C="AVERAGE (ADJUSTED)"
    D  =D93*(D95/(D95+D96))   <- as written in D98  fmt 0.0000%
        values: D=0.0005010811993
[101] A="OLD NOTES TO BE IGNORED"
[103] A="Findings" | F="Source" | G="Notes"
[104] B="SD increase in test scores" | C="=" | E="increase in GDP over an 80-year period (in terms of the present value of future GDP)" | F="The Knowledge Capital of Nations, Hanushek [Cited by FP, pg. 51]." | I=""This approach results in an estimate that a 25-point increase in scores on PISA, a prominent international test, for the entire population (a quarter of a standard deviation) would lead to GDP being on average 6% higher over an 80-year period, or that wages for all workers would be 12% higher." AND "Separately address objections related to causality in a number of ways, to argue that the relation…"
    A  entered values: A=0.25
    D  entered values: D=0.062  fmt 0.0%
[105] B="SD increase in test scores" | C="=" | E="increase in GDP annually" | F="Calculation" | G="I get a 0.25 increase gives" | K="Over a 40 year working life this would be a total salary increase of" | M="But most of it would be towards the end of their life under this kind of formula" | N="Discounting we get"
    A  entered values: A=1
    D,H  =(1+0.062)^(1/80)-1   <- as written in D105  (pattern 1 of 3 in this row)  fmt 0.0000%
        values: D=0.000752206801, H=0.000752206801
    L  =(-PV(-$H105,40,1)+1)/40-1   <- as written in L105  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.0405839502
    O  =(-PV(0.04-$H105,40,1)+1)/(-PV(0.04,40,1)+1)-1   <- as written in O105  (pattern 3 of 3 in this row)  fmt 0.00%
        values: O=0.01074904924
    I:J  EMPTY (no value, no formula)
[106] B="SD increase in test scores" | C="=" | E="increase in GDP over an 80-year period (in terms of the present value of future GDP)" | F="Hanushek et. al 2012" | I="Asume 12% after 80 years" | K="Over a 40 year working life this would be a total salary increase of" | M="But most of it would be towards the end of their life under this kind of formula"
    A  entered values: A=0.25
    D  entered values: D=0.043  fmt 0.0%
    H  =(1+0.12)^(1/80)-1   <- as written in H106  (pattern 1 of 3 in this row)  fmt 0.0000%
        values: H=0.00141761243
    L  =(-PV(-$H106,40,1)+1)/40-1   <- as written in L106  (pattern 2 of 3 in this row)  fmt 0.00%
        values: L=0.05464671749
    O  =(-PV(0.04-$H106,40,1)+1)/(-PV(0.04,40,1)+1)-1   <- as written in O106  (pattern 3 of 3 in this row)  fmt 0.00%
        values: O=0.0204158849
    G,J,N  EMPTY (no value, no formula)
[107] B="SD increase in test scores" | C="=" | E="increase in GDP annually" | F="Calculation" | G="I get a 0.25 increase gives" | K="Over a 40 year working life this would be" | M="But most of it would be towards the end of their life under this kind of formula" | N="Discounting we get"
    A  entered values: A=1
    D  =(D106/80)*4   <- as written in D107  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.00215
    H  =(1+D106)^(1/80)-1   <- as written in H107  (pattern 2 of 4 in this row)  fmt 0.0000%
        values: H=0.0005264032018
    L  =(-PV(-H107,40,1)+1)/40-1   <- as written in L107  (pattern 3 of 4 in this row)  fmt 0.00%
        values: L=0.03587124556
    O  =(-PV(0.04-$H107,40,1)+1)/(-PV(0.04,40,1)+1)-1   <- as written in O107  (pattern 4 of 4 in this row)  fmt 0.00%
        values: O=0.007502547593
    I:J  EMPTY (no value, no formula)
[108] B="additional year of schooling" | C="=" | E="increase in GDP over 40 years" | F="Hanushek et. al 2008" | G="I get an effect of" | I="so 0.25 increase in scores is" | K="Over a 40 year working life this would be" | M="But most of it would be towards the end of their life under this kind of formula" | N="Discounting we get"
    A  entered values: A=1
    D  entered values: D=0.0037  fmt 0.00%
    H  =(1+D108)^(1/40)-1   <- as written in H108  (pattern 1 of 4 in this row)  fmt 0.0000%
        values: H=9.233355842e-05
    J  =H108*D23/4   <- as written in J108  (pattern 2 of 4 in this row)  fmt 0.0000%
        values: J=0.0001268304018
    L  =(-PV(J108,40,1)+1)/40-1   <- as written in L108  (pattern 3 of 4 in this row)  fmt 0.00%
        values: L=0.02240458714
    O  =(-PV(0.04-$H108,40,1)+1)/(-PV(0.04,40,1)+1)-1   <- as written in O108  (pattern 4 of 4 in this row)  fmt 0.00%
        values: O=0.001309358908
[109] B="SD increase in test scores" | C="=" | E="increase in GDP annually" | F="Calculation"
    A  entered values: A=1
    D  =D108*D20   <- as written in D109  fmt 0.00%
        values: D=0.01584833333
[110] B="point increase in education capital" | C="=" | E="decrease in GDP per worker"
    A,D  entered values: A=1, D=-0.049
[112]
    H  =AVERAGE(H104:H109)   <- as written in H112  fmt 0.00%
        values: H=0.0006971389979
[113] A="OTHER"
[114] A="Teacher attendance"
[115] A="Country" | B="Reported by teachers" | C="Reported by World Bank" | D="Difference"
[116] A="Kenya"
    B  =0.09*1.5/5   <- as written in B116  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.027
    C  entered values: C=0.422  fmt 0.00%
    D  =C116/B116   <- as written in D116  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=15.62962963
[117] A="Mozambique"
    B  =AVERAGE(0.11*1.5/5,0.09*1.5/5)   <- as written in B117  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.03
    C  entered values: C=0.56  fmt 0.00%
    D  =C117/B117   <- as written in D117  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=18.66666667
[118] A="Senegal"
    B  =AVERAGE(0.145*1.5/5,0.147*1.5/5)   <- as written in B118  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0438
    C  entered values: C=0.29  fmt 0.00%
    D  =C118/B118   <- as written in D118  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=6.621004566
[119] A="Togo"
    B  =AVERAGE(0.145*1.5/5,0.147*1.5/5)   <- as written in B119  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0438
    C  entered values: C=0.336  fmt 0.00%
    D  =C119/B119   <- as written in D119  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=7.671232877
[120] A="Madagascar"
    B  =AVERAGE(0.155*1.5/5,0.157*1.5/5)   <- as written in B120  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0468
    C  entered values: C=0.379  fmt 0.00%
    D  =C120/B120   <- as written in D120  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=8.098290598
[121] A="Nigeria"
    B  =AVERAGE(0.148*1.5/5,0.19*1.5/5)   <- as written in B121  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0507
    C  entered values: C=0.217  fmt 0.00%
    D  =C121/B121   <- as written in D121  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=4.280078895
[122] A="Tanzania"
    B  =AVERAGE(0.144*1.5/5,0.467*1.5/5)   <- as written in B122  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.09165
    C  entered values: C=0.467  fmt 0.00%
    D  =C122/B122   <- as written in D122  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=5.095471904
[123] A="Uganda"
    B  =AVERAGE(0.13*1.5/5,0.19*1.5/5)   <- as written in B123  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.048
    C  entered values: C=0.525  fmt 0.00%
    D  =C123/B123   <- as written in D123  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=10.9375
[124] C="AVG"
    D  =AVERAGE(D116:D123)   <- as written in D124  fmt #,##0.00
        values: D=9.624984392
[126] A="Number of years to model impacts for"
[127] A="Number of years" | B="Source" | C="Notes"
[128] B="Woodleigh Impact"
    A  entered values: A=25
[129] B="Founders Pledge" | C="2 to 20"
    A  =AVERAGE(2,20)   <- as written in A129
        values: A=11
[130] B="EA Quebec" | C="20 to 40"
    A  =AVERAGE(20,40)   <- as written in A130
        values: A=30
[131] B="GiveWell" | C="20 to 40"
    A  =AVERAGE(20,40)   <- as written in A131
        values: A=30
[132] B="Previous CE CEAs"
    A  entered values: A=50
[134] A="Delay before impacts start"
[135] A="Number of years" | B="Source" | C="Notes"
[136] B="World Bank" | C="Duration of compulsory education in SSA"
    A  entered values: A=8
[137] B="Founders Pledge"
    A  entered values: A=8
[138] B="EA Quebec" | C="3 to 5"
    A  =AVERAGE(3,5)   <- as written in A138
        values: A=4
[140] A="Population"
[141] A="Country" | B="Population"
[142] A="Angola"
    B  entered values: B=34503774  fmt #,##0
[143] A="Benin"
    B  entered values: B=12996895  fmt #,##0
[144] A="Botswana"
    B  entered values: B=2588423  fmt #,##0
[145] A="Burkina Faso"
    B  entered values: B=22100683  fmt #,##0
[146] A="Burundi"
    B  entered values: B=12551213  fmt #,##0
[147] A="Cabo Verde"
    B  entered values: B=587925  fmt #,##0
[148] A="Cameroon"
    B  entered values: B=27198628  fmt #,##0
[149] A="Central African Republic"
    B  entered values: B=5457154  fmt #,##0
[150] A="Chad"
    B  entered values: B=17179740  fmt #,##0
[151] A="Comoros"
    B  entered values: B=821625  fmt #,##0
[152] A="Congo, Dem. Rep."
    B  entered values: B=95894118  fmt #,##0
[153] A="Congo, Rep."
    B  entered values: B=5835806  fmt #,##0
[154] A="Cote d'Ivoire"
    B  entered values: B=27478249  fmt #,##0
[155] A="Equatorial Guinea"
    B  entered values: B=1634466  fmt #,##0
[156] A="Eritrea"
    B  entered values: B=3620312  fmt #,##0
[157] A="Eswatini"
    B  entered values: B=1192271  fmt #,##0
[158] A="Ethiopia"
    B  entered values: B=120283026  fmt #,##0
[159] A="Gabon"
    B  entered values: B=2341179  fmt #,##0
[160] A="Gambia, The"
    B  entered values: B=2639916  fmt #,##0
[161] A="Ghana"
    B  entered values: B=32833031  fmt #,##0
[162] A="Guinea"
    B  entered values: B=13531906  fmt #,##0
[163] A="Guinea-Bissau"
    B  entered values: B=2060721  fmt #,##0
[164] A="Kenya"
    B  entered values: B=53005614  fmt #,##0
[165] A="Lesotho"
    B  entered values: B=2281454  fmt #,##0
[166] A="Liberia"
    B  entered values: B=5193416  fmt #,##0
[167] A="Madagascar"
    B  entered values: B=28915653  fmt #,##0
[168] A="Malawi"
    B  entered values: B=19889742  fmt #,##0
[169] A="Mali"
    B  entered values: B=21904983  fmt #,##0
[170] A="Mauritania"
    B  entered values: B=4614974  fmt #,##0
[171] A="Mauritius"
    B  entered values: B=1266060  fmt #,##0
[172] A="Mozambique"
    B  entered values: B=32077072  fmt #,##0
[173] A="Namibia"
    B  entered values: B=2530151  fmt #,##0
[174] A="Niger"
    B  entered values: B=25252722  fmt #,##0
[175] A="Nigeria"
    B  entered values: B=213401323  fmt #,##0
[176] A="Rwanda"
    B  entered values: B=13461888  fmt #,##0
[177] A="Sao Tome and Principe"
    B  entered values: B=223107  fmt #,##0
[178] A="Senegal"
    B  entered values: B=16876720  fmt #,##0
[179] A="Seychelles"
    B  entered values: B=99258  fmt #,##0
[180] A="Sierra Leone"
    B  entered values: B=8420641  fmt #,##0
[181] A="Somalia"
    B  entered values: B=17065581  fmt #,##0
[182] A="South Africa"
    B  entered values: B=59392255  fmt #,##0
[183] A="South Sudan"
    B  entered values: B=10748272  fmt #,##0
[184] A="Sudan"
    B  entered values: B=45657202  fmt #,##0
[185] A="Tanzania"
    B  entered values: B=63588334  fmt #,##0
[186] A="Togo"
    B  entered values: B=8644829  fmt #,##0
[187] A="Uganda"
    B  entered values: B=45853778  fmt #,##0
[188] A="Zambia"
    B  entered values: B=19473125  fmt #,##0
[189] A="Zimbabwe"
    B  entered values: B=15993524  fmt #,##0
[190] A="AVG"
    B  =AVERAGE(B142:B189)   <- as written in B190  fmt #,##0
        values: B=24607557.06
```
