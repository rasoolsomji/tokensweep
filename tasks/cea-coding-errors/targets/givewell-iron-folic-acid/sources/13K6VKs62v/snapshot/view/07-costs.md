# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Total Cost Scenarios" | G="Marginal Cost Scenarios"
[3] A="Includes total Evidence Action and Government costs required to run the program in a steady-state" | G="Includes all Evidence Action costs plus the incremental government costs required to reach the additional population as achieved by Evidence Action's presence"
[4] B="2020/21" | C="2021/22" | D="2022/23" | E="Source/Notes" | K="Source/Notes"
    H:J  entered values: H=2020, I=2021, J=2022
[5] A="Year" | G="Year"
    B:D,H:J  entered values: B=1, C=2, D=3, H=1, I=2, J=3
    E:F  EMPTY (no value, no formula)
[6] A="Rajasthan" | G="Rajasthan"
[7] A="EA TA Costs" | G="EA TA Costs"
[8] A="Global Costs" | G="Global Costs"
[9] A="Staff" | G="Staff"
    B:D  entered values: B=73523, C=73523, D=73523  fmt "$"#,##0
    H:J  =B9   <- as written in H9  fmt "$"#,##0
        values: H=73523, I=73523, J=73523
    E:F  EMPTY (no value, no formula)
[10] A="MLE" | G="MLE"
    B:D  entered values: B=9564, C=9564, D=9564  fmt "$"#,##0
    H:J  =B10   <- as written in H10  fmt "$"#,##0
        values: H=9564, I=9564, J=9564
    E:F  EMPTY (no value, no formula)
[11] A="Contracts" | G="Contracts"
    B:D  entered values: B=24472, C=24472, D=24472  fmt "$"#,##0
    H:J  =B11   <- as written in H11  fmt "$"#,##0
        values: H=24472, I=24472, J=24472
    E:F  EMPTY (no value, no formula)
[12] A="Shared Costs" | G="Shared Costs"
    B:D  entered values: B=851, C=851, D=851  fmt "$"#,##0
    H:J  =B12   <- as written in H12  fmt "$"#,##0
        values: H=851, I=851, J=851
    E:F  EMPTY (no value, no formula)
[13] A="IDC" | G="IDC"
    B:D  entered values: B=19514, C=19514, D=19514  fmt "$"#,##0
    H:J  =B13   <- as written in H13  fmt "$"#,##0
        values: H=19514, I=19514, J=19514
    E:F  EMPTY (no value, no formula)
[14] A="India Costs" | G="India Costs"
    H:J  =B14   <- as written in H14  fmt "$"#,##0
        values: H=, I=, J=
[15] A="Direct Costs" | G="Direct Costs"
    B:D  =139183+132251   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=271434, C=271434, D=271434
    H:J  =B15   <- as written in H15  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=271434, I=271434, J=271434
    E:F  EMPTY (no value, no formula)
[16] A="Tax" | G="Tax"
    B:D  entered values: B=33265, C=33265, D=33265  fmt "$"#,##0
    H:J  =B16   <- as written in H16  fmt "$"#,##0
        values: H=33265, I=33265, J=33265
    E:F  EMPTY (no value, no formula)
[17] A="IDC" | G="IDC"
    B:D  =31040+23805   <- as written in B17  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=54845, C=54845, D=54845
    H:J  =B17   <- as written in H17  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=54845, I=54845, J=54845
    E:F  EMPTY (no value, no formula)
[18] A="Total EA Costs" | G="Total EA Costs"
    B:D  =SUM(B9:B17)   <- as written in B18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=487468, C=487468, D=487468
    H:J  =B18   <- as written in H18  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=487468, I=487468, J=487468
    E:F  EMPTY (no value, no formula)
[19] A="Government Costs" | G="Government Costs" | K="Calculation"
[20] A="ASHA incentives" | G="ASHA incentives"
    B,H:J  entered values: B=890000, H=0, I=0, J=0  fmt "$"#,##0
    C  =B20   <- as written in C20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=890000
    D  =B20   <- as written in D20  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=890000
    E:F  EMPTY (no value, no formula)
[21] A="Orientation Activities" | G="Orientation Activities"
    B,H:J  entered values: B=70000, H=0, I=0, J=0  fmt "$"#,##0
    C  =B21   <- as written in C21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=70000
    D  =B21   <- as written in D21  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=70000
    E:F  EMPTY (no value, no formula)
[22] A="IEC/BCC activities" | E="Assumed to increase with scale, linearly" | G="IEC/BCC activities" | K="Assumed to increase with scale, linearly"
    B  entered values: B=140000  fmt "$"#,##0
    C  =B22+(B22*'Inputs & Assumptions'!C4)   <- as written in C22  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=159600
    D  =B22+(B22*'Inputs & Assumptions'!C5)   <- as written in D22  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=169400
    H  =(B22/Calculations!C54)*Calculations!C62   <- as written in H22  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=23821.63078
    I  =(C22/Calculations!C55)*Calculations!C63   <- as written in I22  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=39784.72287
    J  =(D22/Calculations!C56)*Calculations!C64   <- as written in J22  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=52227.92878
    F  EMPTY (no value, no formula)
[23] A="Drug Costs" | E="Assumed to increase with scale, linearly" | G="Drug Costs" | K="Assumed to increase with scale, linearly"
    B  =(('Inputs & Assumptions'!C11*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C3))*'Inputs & Assumptions'!C108*2)+(('Inputs & Assumptions'!C12*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C3))*'Inputs & Assumptions'!C109*52)+(('Inputs & Assumptions'!C13*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C3))*'Inputs & Assumptions'!C110*52)+(('Inputs & Assumptions'!C14*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C3))*'Inputs & Assumptions'!C110*52)+(('Inputs & Assumptions'!C15*('Inputs & Assumptions'!C30+'Inputs & Assumptions'!C3))*'Inputs & Assumptions'!C110*52)   <- as written in B23  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=825678.9752
    C  =(('Inputs & Assumptions'!C11*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C4))*'Inputs & Assumptions'!C108*2)+(('Inputs & Assumptions'!C12*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C4))*'Inputs & Assumptions'!C109*52)+(('Inputs & Assumptions'!C13*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C4))*'Inputs & Assumptions'!C110*52)+(('Inputs & Assumptions'!C14*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C4))*'Inputs & Assumptions'!C110*52)+(('Inputs & Assumptions'!C15*('Inputs & Assumptions'!C30+'Inputs & Assumptions'!C4))*'Inputs & Assumptions'!C110*52)   <- as written in C23  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=988047.4811
    D  =(('Inputs & Assumptions'!C11*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C5))*'Inputs & Assumptions'!C108*2)+(('Inputs & Assumptions'!C12*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C5))*'Inputs & Assumptions'!C109*52)+(('Inputs & Assumptions'!C13*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C5))*'Inputs & Assumptions'!C110*52)+(('Inputs & Assumptions'!C14*('Inputs & Assumptions'!C29+'Inputs & Assumptions'!C5))*'Inputs & Assumptions'!C110*52)+(('Inputs & Assumptions'!C15*('Inputs & Assumptions'!C30+'Inputs & Assumptions'!C5))*'Inputs & Assumptions'!C110*52)   <- as written in D23  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=1150415.987
    H  =(B23/Calculations!C54)*Calculations!C62   <- as written in H23  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: H=140492.9978
    I  =(C23/Calculations!C55)*Calculations!C63   <- as written in I23  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: I=246298.2156
    J  =(D23/Calculations!C56)*Calculations!C64   <- as written in J23  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: J=354686.2115
    F  EMPTY (no value, no formula)
[24] A="Program Monitoring" | G="Program Monitoring"
    B,H:J  entered values: B=10000, H=0, I=0, J=0  fmt "$"#,##0
    C  =B24   <- as written in C24  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=10000
    D  =B24   <- as written in D24  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=10000
    E:F  EMPTY (no value, no formula)
[25] A="Printing" | E="Assumed to increase with scale, linearly" | G="Printing" | K="Assumed to increase with scale, linearly"
    B  entered values: B=80000  fmt "$"#,##0
    C  =B25+(B25*'Inputs & Assumptions'!C4)   <- as written in C25  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=91200
    D  =B25+(B25*'Inputs & Assumptions'!C5)   <- as written in D25  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=96800
    H  =(B25/Calculations!C54)*Calculations!C62   <- as written in H25  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=13612.36044
    I  =(C25/Calculations!C55)*Calculations!C63   <- as written in I25  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=22734.12735
    J  =(D25/Calculations!C56)*Calculations!C64   <- as written in J25  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=29844.53073
    F  EMPTY (no value, no formula)
[26] A="Total Government Costs" | G="Total Government Costs"
    B:D,H:J  =SUM(B20:B25)   <- as written in B26  fmt "$"#,##0
        values: B=2015678.975, C=2208847.481, D=2386615.987, H=177926.989, I=308817.0658, J=436758.6711
    E:F  EMPTY (no value, no formula)
[27] A="Total Costs" | G="Total Costs"
    B:D,H:J  =SUM(B18,B20:B25)   <- as written in B27  fmt "$"#,##0
        values: B=2503146.975, C=2696315.481, D=2874083.987, H=665394.989, I=796285.0658, J=924226.6711
    E:F  EMPTY (no value, no formula)
[29] A="MP" | G="MP"
[30] A="EA TA Costs" | G="EA TA Costs"
[31] A="Global Costs" | G="Global Costs"
[32] A="Staff" | G="Staff"
    B:D  entered values: B=73523, C=73523, D=73523  fmt "$"#,##0
    H:J  =B32   <- as written in H32  fmt "$"#,##0
        values: H=73523, I=73523, J=73523
    E:F  EMPTY (no value, no formula)
[33] A="MLE" | G="MLE"
    B:D  entered values: B=9564, C=9564, D=9564  fmt "$"#,##0
    H:J  =B33   <- as written in H33  fmt "$"#,##0
        values: H=9564, I=9564, J=9564
    E:F  EMPTY (no value, no formula)
[34] A="Contracts" | G="Contracts"
    B:D  entered values: B=24472, C=24472, D=24472  fmt "$"#,##0
    H:J  =B34   <- as written in H34  fmt "$"#,##0
        values: H=24472, I=24472, J=24472
    E:F  EMPTY (no value, no formula)
[35] A="Shared Costs" | G="Shared Costs"
    B:D  entered values: B=851, C=851, D=851  fmt "$"#,##0
    H:J  =B35   <- as written in H35  fmt "$"#,##0
        values: H=851, I=851, J=851
    E:F  EMPTY (no value, no formula)
[36] A="IDC" | G="IDC"
    B:D  entered values: B=19514, C=19514, D=19514  fmt "$"#,##0
    H:J  =B36   <- as written in H36  fmt "$"#,##0
        values: H=19514, I=19514, J=19514
    E:F  EMPTY (no value, no formula)
[37] A="India Costs" | G="India Costs"
    H:J  =B37   <- as written in H37  fmt "$"#,##0
        values: H=, I=, J=
[38] A="Direct Costs" | G="Direct Costs"
    B:D  =108116+161259   <- as written in B38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=269375, C=269375, D=269375
    H:J  =B38   <- as written in H38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=269375, I=269375, J=269375
    E:F  EMPTY (no value, no formula)
[39] A="Tax" | G="Tax"
    B:D  entered values: B=25840, C=25840, D=25840  fmt "$"#,##0
    H:J  =B39   <- as written in H39  fmt "$"#,##0
        values: H=25840, I=25840, J=25840
    E:F  EMPTY (no value, no formula)
[40] A="IDC" | G="IDC"
    B:D  =24112+29027   <- as written in B40  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=53139, C=53139, D=53139
    H:J  =B40   <- as written in H40  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=53139, I=53139, J=53139
    E:F  EMPTY (no value, no formula)
[41] A="Total EA Costs" | G="Total EA Costs"
    B:D  =SUM(B32:B40)   <- as written in B41  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=476278, C=476278, D=476278
    H:J  =B41   <- as written in H41  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=476278, I=476278, J=476278
    E:F  EMPTY (no value, no formula)
[42] A="Government Costs" | G="Government Costs" | K="Calculation"
[43] A="ASHA incentives" | G="ASHA incentives"
    B  entered values: B=750000  fmt "$"#,##0
    C  =B43   <- as written in C43  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=750000
    D  =B43   <- as written in D43  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=750000
    H:J  entered values: H=0, I=0, J=0  fmt "$"#,##0.00
    E:F  EMPTY (no value, no formula)
[44] A="Orientation Activities" | G="Orientation Activities"
    B  entered values: B=340000  fmt "$"#,##0
    C  =B44   <- as written in C44  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=340000
    D  =B44   <- as written in D44  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=340000
    H:J  entered values: H=0, I=0, J=0  fmt "$"#,##0.00
    E:F  EMPTY (no value, no formula)
[45] A="IEC/BCC activities" | E="Assumed to increase with scale, linearly" | G="IEC/BCC activities" | K="Assumed to increase with scale, linearly"
    B  entered values: B=70000  fmt "$"#,##0
    C  =B45+(B45*'Inputs & Assumptions'!D4)   <- as written in C45  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=79800
    D  =B45+(B45*'Inputs & Assumptions'!D5)   <- as written in D45  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=84700
    H  =(B45/Calculations!D54)*Calculations!D62   <- as written in H45  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=12670.5465
    I  =(C45/Calculations!D55)*Calculations!D63   <- as written in I45  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=20966.72678
    J  =(D45/Calculations!D56)*Calculations!D64   <- as written in J45  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=27336.91562
    F  EMPTY (no value, no formula)
[46] A="Drug Costs" | E="Assumed to increase with scale, linearly" | G="Drug Costs" | K="Assumed to increase with scale, linearly"
    B  =(('Inputs & Assumptions'!D11*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D3))*'Inputs & Assumptions'!D108*2)+(('Inputs & Assumptions'!D12*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D3))*'Inputs & Assumptions'!D109*52)+(('Inputs & Assumptions'!D13*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D3))*'Inputs & Assumptions'!D110*52)+(('Inputs & Assumptions'!D14*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D3))*'Inputs & Assumptions'!D110*52)+(('Inputs & Assumptions'!D15*('Inputs & Assumptions'!D30+'Inputs & Assumptions'!D3))*'Inputs & Assumptions'!D110*52)   <- as written in B46  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=1283183.999
    C  =(('Inputs & Assumptions'!D11*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D4))*'Inputs & Assumptions'!D108*2)+(('Inputs & Assumptions'!D12*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D4))*'Inputs & Assumptions'!D109*52)+(('Inputs & Assumptions'!D13*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D4))*'Inputs & Assumptions'!D110*52)+(('Inputs & Assumptions'!D14*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D4))*'Inputs & Assumptions'!D110*52)+(('Inputs & Assumptions'!D15*('Inputs & Assumptions'!D30+'Inputs & Assumptions'!D4))*'Inputs & Assumptions'!D110*52)   <- as written in C46  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=1523557.004
    D  =(('Inputs & Assumptions'!D11*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D5))*'Inputs & Assumptions'!D108*2)+(('Inputs & Assumptions'!D12*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D5))*'Inputs & Assumptions'!D109*52)+(('Inputs & Assumptions'!D13*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D5))*'Inputs & Assumptions'!D110*52)+(('Inputs & Assumptions'!D14*('Inputs & Assumptions'!D29+'Inputs & Assumptions'!D5))*'Inputs & Assumptions'!D110*52)+(('Inputs & Assumptions'!D15*('Inputs & Assumptions'!D30+'Inputs & Assumptions'!D5))*'Inputs & Assumptions'!D110*52)   <- as written in D46  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=1763930.008
    H  =(B46/Calculations!D54)*Calculations!D62   <- as written in H46  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: H=232266.3218
    I  =(C46/Calculations!D55)*Calculations!D63   <- as written in I46  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: I=400300.7948
    J  =(D46/Calculations!D56)*Calculations!D64   <- as written in J46  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: J=569308.2149
    F  EMPTY (no value, no formula)
[47] A="Program Monitoring" | G="Program Monitoring"
    B  entered values: B=0  fmt "$"#,##0
    C  =B47   <- as written in C47  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=0
    D  =B47   <- as written in D47  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=0
    H  =B47/(SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$3)+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$3)))*((SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$3))+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$3))-((SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$7)+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$7)))))   <- as written in H47  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=0
    I  =C47/(SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$4)+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$4)))*((SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$4))+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$4))-((SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$8)+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$8)))))   <- as written in I47  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=0
    J  =D47/(SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$5)+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$5)))*((SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$5))+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$5))-((SUM('Inputs & Assumptions'!$D$11:$D$14)*('Inputs & Assumptions'!$D$29+'Inputs & Assumptions'!$D$9)+('Inputs & Assumptions'!$D$15*('Inputs & Assumptions'!$D$30+'Inputs & Assumptions'!$D$9)))))   <- as written in J47  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=0
    E:F  EMPTY (no value, no formula)
[48] A="Printing" | E="Assumed to increase with scale, linearly" | G="Printing" | K="Assumed to increase with scale, linearly"
    B  entered values: B=40000  fmt "$"#,##0
    C  =B48+(B48*'Inputs & Assumptions'!D4)   <- as written in C48  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=45600
    D  =B48+(B48*'Inputs & Assumptions'!D5)   <- as written in D48  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=48400
    H  =(B48/(Calculations!C54)*Calculations!C62)   <- as written in H48  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=6806.180222
    I  =(C48/Calculations!D55)*Calculations!D63   <- as written in I48  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=11980.98673
    J  =(D48/Calculations!D56)*Calculations!D64   <- as written in J48  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=15621.09464
    F  EMPTY (no value, no formula)
[49] A="Total Government Costs" | G="Total Government Costs"
    B:D,H:J  =SUM(B43:B48)   <- as written in B49  fmt "$"#,##0
        values: B=2483183.999, C=2738957.004, D=2987030.008, H=251743.0485, I=433248.5083, J=612266.2252
    E:F  EMPTY (no value, no formula)
[50] A="Total Costs" | G="Total Costs"
    B:D,H:J  =SUM(B41,B43:B48)   <- as written in B50  fmt "$"#,##0
        values: B=2959461.999, C=3215235.004, D=3463308.008, H=728021.0485, I=909526.5083, J=1088544.225
    E:F  EMPTY (no value, no formula)
[52] A="Jharkhand" | G="Jharkhand"
[53] A="EA TA Costs" | G="EA TA Costs"
[54] A="Global Costs" | G="Global Costs"
[55] A="Staff" | G="Staff"
    B:D  entered values: B=73523, C=73523, D=73523  fmt "$"#,##0
    H:J  =B55   <- as written in H55  fmt #,##0
        values: H=73523, I=73523, J=73523
    E:F  EMPTY (no value, no formula)
[56] A="MLE" | G="MLE"
    B:D  entered values: B=9564, C=9564, D=9564  fmt "$"#,##0
    H:J  =B56   <- as written in H56  fmt #,##0
        values: H=9564, I=9564, J=9564
    E:F  EMPTY (no value, no formula)
[57] A="Contracts" | G="Contracts"
    B:D  entered values: B=24472, C=24472, D=24472  fmt "$"#,##0
    H:J  =B57   <- as written in H57  fmt #,##0
        values: H=24472, I=24472, J=24472
    E:F  EMPTY (no value, no formula)
[58] A="Shared Costs" | G="Shared Costs"
    B:D  entered values: B=851, C=851, D=851  fmt "$"#,##0
    H:J  =B58   <- as written in H58  fmt #,##0
        values: H=851, I=851, J=851
    E:F  EMPTY (no value, no formula)
[59] A="IDC" | G="IDC"
    B:D  entered values: B=19514, C=19514, D=19514  fmt "$"#,##0
    H:J  =B59   <- as written in H59  fmt #,##0
        values: H=19514, I=19514, J=19514
    E:F  EMPTY (no value, no formula)
[60] A="India Costs" | G="India Costs"
    H:J  =B60   <- as written in H60  fmt #,##0
        values: H=, I=, J=
[61] A="Direct Costs" | G="Direct Costs"
    B:D  entered values: B=181815, C=181815, D=181815  fmt "$"#,##0
    H:J  =B61   <- as written in H61  fmt #,##0
        values: H=181815, I=181815, J=181815
    E:F  EMPTY (no value, no formula)
[62] A="Tax" | G="Tax"
    B:D  entered values: B=43454, C=43454, D=43454  fmt "$"#,##0
    H:J  =B62   <- as written in H62  fmt #,##0
        values: H=43454, I=43454, J=43454
    E:F  EMPTY (no value, no formula)
[63] A="IDC" | G="IDC"
    B:D  entered values: B=40548, C=40548, D=40548  fmt "$"#,##0
    H:J  =B63   <- as written in H63  fmt #,##0
        values: H=40548, I=40548, J=40548
    E:F  EMPTY (no value, no formula)
[64] A="Total EA Costs" | G="Total EA Costs"
    B:D  =SUM(B55:B63)   <- as written in B64  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=393741, C=393741, D=393741
    H:J  =B64   <- as written in H64  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=393741, I=393741, J=393741
    E:F  EMPTY (no value, no formula)
[65] A="Government Costs" | G="Government Costs" | K="Calculation"
[66] A="ASHA incentives" | G="ASHA incentives"
    B,H:J  entered values: B=170000, H=0, I=0, J=0  fmt "$"#,##0
    C  =B66   <- as written in C66  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=170000
    D  =B66   <- as written in D66  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=170000
    E:F  EMPTY (no value, no formula)
[67] A="Orientation Activities" | G="Orientation Activities"
    B  entered values: B=0  fmt "$"#,##0
    C  =B67   <- as written in C67  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=0
    D  =B67   <- as written in D67  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=0
    H  =B67/(SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$3)+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$3)))*((SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$3))+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$3))-((SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$7)+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$7)))))   <- as written in H67  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=0
    I  =C67/(SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$4)+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$4)))*((SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$4))+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$4))-((SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$8)+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$8)))))   <- as written in I67  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=0
    J  =D67/(SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$5)+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$5)))*((SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$5))+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$5))-((SUM('Inputs & Assumptions'!$E$11:$E$14)*('Inputs & Assumptions'!$E$29+'Inputs & Assumptions'!$E$9)+('Inputs & Assumptions'!$E$15*('Inputs & Assumptions'!$E$30+'Inputs & Assumptions'!$E$9)))))   <- as written in J67  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=0
    E:F  EMPTY (no value, no formula)
[68] A="IEC/BCC activities" | E="Assumed to increase with scale, linearly" | G="IEC/BCC activities" | K="Assumed to increase with scale, linearly"
    B  entered values: B=50000  fmt "$"#,##0
    C  =B68+(B68*'Inputs & Assumptions'!E4)   <- as written in C68  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=57000
    D  =B68+(B68*'Inputs & Assumptions'!E5)   <- as written in D68  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=60500
    H  =(B68/Calculations!E54)*Calculations!E62   <- as written in H68  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=19140.18817
    I  =(C68/Calculations!E55)*Calculations!E63   <- as written in I68  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=27050.40101
    J  =(D68/Calculations!E56)*Calculations!E64   <- as written in J68  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=31855.78292
    F  EMPTY (no value, no formula)
[69] A="Drug Costs" | E="Assumed to increase with scale, linearly" | G="Drug Costs" | K="Assumed to increase with scale, linearly"
    B  =(('Inputs & Assumptions'!E11*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E3))*'Inputs & Assumptions'!E108*2)+(('Inputs & Assumptions'!E12*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E3))*'Inputs & Assumptions'!E109*52)+(('Inputs & Assumptions'!E13*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E3))*'Inputs & Assumptions'!E110*52)+(('Inputs & Assumptions'!E14*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E3))*'Inputs & Assumptions'!E110*52)+(('Inputs & Assumptions'!E15*('Inputs & Assumptions'!E30+'Inputs & Assumptions'!E3))*'Inputs & Assumptions'!E110*52)   <- as written in B69  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=552493.4961
    C  =(('Inputs & Assumptions'!E11*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E4))*'Inputs & Assumptions'!E108*2)+(('Inputs & Assumptions'!E12*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E4))*'Inputs & Assumptions'!E109*52)+(('Inputs & Assumptions'!E13*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E4))*'Inputs & Assumptions'!E110*52)+(('Inputs & Assumptions'!E14*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E4))*'Inputs & Assumptions'!E110*52)+(('Inputs & Assumptions'!E15*('Inputs & Assumptions'!E30+'Inputs & Assumptions'!E4))*'Inputs & Assumptions'!E110*52)   <- as written in C69  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=728193.2513
    D  =(('Inputs & Assumptions'!E11*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E5))*'Inputs & Assumptions'!E108*2)+(('Inputs & Assumptions'!E12*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E5))*'Inputs & Assumptions'!E109*52)+(('Inputs & Assumptions'!E13*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E5))*'Inputs & Assumptions'!E110*52)+(('Inputs & Assumptions'!E14*('Inputs & Assumptions'!E29+'Inputs & Assumptions'!E5))*'Inputs & Assumptions'!E110*52)+(('Inputs & Assumptions'!E15*('Inputs & Assumptions'!E30+'Inputs & Assumptions'!E5))*'Inputs & Assumptions'!E110*52)   <- as written in D69  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=903893.0065
    H  =(B69/Calculations!E54)*Calculations!E62   <- as written in H69  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: H=211496.5896
    I  =(C69/Calculations!E55)*Calculations!E63   <- as written in I69  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: I=345577.5344
    J  =(D69/Calculations!E56)*Calculations!E64   <- as written in J69  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: J=475937.5108
    F  EMPTY (no value, no formula)
[70] A="Program Monitoring" | G="Program Monitoring"
    B,H:J  entered values: B=20000, H=0, I=0, J=0  fmt "$"#,##0
    C  =B70   <- as written in C70  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=20000
    D  =B70   <- as written in D70  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=20000
    E:F  EMPTY (no value, no formula)
[71] A="Printing" | E="Assumed to increase with scale, linearly" | G="Printing" | K="Assumed to increase with scale, linearly"
    B  entered values: B=170000  fmt "$"#,##0
    C  =B71+(B71*'Inputs & Assumptions'!E4)   <- as written in C71  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=193800
    D  =B71+(B71*'Inputs & Assumptions'!E5)   <- as written in D71  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=205700
    H  =(B71/Calculations!E54)*Calculations!E62   <- as written in H71  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=65076.63979
    I  =(C71/Calculations!E55)*Calculations!E63   <- as written in I71  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=91971.36343
    J  =(D71/Calculations!E56)*Calculations!E64   <- as written in J71  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=108309.6619
    F  EMPTY (no value, no formula)
[72] A="Total Government Costs" | G="Total Government Costs"
    B:D,H:J  =SUM(B66:B71)   <- as written in B72  fmt "$"#,##0
        values: B=962493.4961, C=1168993.251, D=1360093.007, H=295713.4176, I=464599.2988, J=616102.9556
    E:F  EMPTY (no value, no formula)
[73] A="Total Costs" | G="Total Costs"
    B:D,H:J  =SUM(B64,B66:B71)   <- as written in B73  fmt "$"#,##0
        values: B=1356234.496, C=1562734.251, D=1753834.007, H=689454.4176, I=858340.2988, J=1009843.956
    E:F  EMPTY (no value, no formula)
[75] A="Haryana" | G="Haryana"
[76] A="EA TA Costs" | G="EA TA Costs"
[77] A="Global Costs" | G="Global Costs"
[78] A="Staff" | G="Staff"
    B:D  entered values: B=73523, C=73523, D=73523  fmt "$"#,##0
    H:J  =B78   <- as written in H78  fmt #,##0
        values: H=73523, I=73523, J=73523
    E:F  EMPTY (no value, no formula)
[79] A="MLE" | G="MLE"
    B:D  entered values: B=9564, C=9564, D=9564  fmt "$"#,##0
    H:J  =B79   <- as written in H79  fmt #,##0
        values: H=9564, I=9564, J=9564
    E:F  EMPTY (no value, no formula)
[80] A="Contracts" | G="Contracts"
    B:D  entered values: B=24472, C=24472, D=24472  fmt "$"#,##0
    H:J  =B80   <- as written in H80  fmt #,##0
        values: H=24472, I=24472, J=24472
    E:F  EMPTY (no value, no formula)
[81] A="Shared Costs" | G="Shared Costs"
    B:D  entered values: B=851, C=851, D=851  fmt "$"#,##0
    H:J  =B81   <- as written in H81  fmt #,##0
        values: H=851, I=851, J=851
    E:F  EMPTY (no value, no formula)
[82] A="IDC" | G="IDC"
    B:D  entered values: B=19514, C=19514, D=19514  fmt "$"#,##0
    H:J  =B82   <- as written in H82  fmt #,##0
        values: H=19514, I=19514, J=19514
    E:F  EMPTY (no value, no formula)
[83] A="India Costs" | G="India Costs"
    H:J  =B83   <- as written in H83  fmt #,##0
        values: H=, I=, J=
[84] A="Direct Costs" | G="Direct Costs"
    B:D  entered values: B=100839, C=100839, D=100839  fmt "$"#,##0
    H:J  =B84   <- as written in H84  fmt #,##0
        values: H=100839, I=100839, J=100839
    E:F  EMPTY (no value, no formula)
[85] A="Tax" | G="Tax"
    B:D  entered values: B=57678, C=57678, D=57678  fmt "$"#,##0
    H:J  =B85   <- as written in H85  fmt #,##0
        values: H=57678, I=57678, J=57678
    E:F  EMPTY (no value, no formula)
[86] A="IDC" | G="IDC"
    B:D  entered values: B=28533, C=28533, D=28533  fmt "$"#,##0
    H:J  =B86   <- as written in H86  fmt #,##0
        values: H=28533, I=28533, J=28533
    E:F  EMPTY (no value, no formula)
[87] A="Total EA Costs" | G="Total EA Costs"
    B:D  =SUM(B78:B86)   <- as written in B87  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=314974, C=314974, D=314974
    H:J  =B87   <- as written in H87  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=314974, I=314974, J=314974
    E:F  EMPTY (no value, no formula)
[88] A="Government Costs" | G="Government Costs" | K="Calculation"
[89] A="ASHA incentives" | G="ASHA incentives"
    B,H:J  entered values: B=150000, H=0, I=0, J=0  fmt "$"#,##0
    C  =B89   <- as written in C89  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=150000
    D  =B89   <- as written in D89  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=150000
    E:F  EMPTY (no value, no formula)
[90] A="Orientation Activities" | G="Orientation Activities"
    B,H:J  entered values: B=50000, H=0, I=0, J=0  fmt "$"#,##0
    C  =B90   <- as written in C90  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=50000
    D  =B90   <- as written in D90  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=50000
    E:F  EMPTY (no value, no formula)
[91] A="IEC/BCC activities" | E="Assumed to increase with scale, linearly" | G="IEC/BCC activities" | K="Assumed to increase with scale, linearly"
    B  entered values: B=80000  fmt "$"#,##0
    C  =B91+(B91*'Inputs & Assumptions'!F4)   <- as written in C91  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=91200
    D  =B91+(B91*'Inputs & Assumptions'!F5)   <- as written in D91  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=96800
    H  =(B91/Calculations!F54)*Calculations!F62   <- as written in H91  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=12374.10141
    I  =(C91/Calculations!F55)*Calculations!F63   <- as written in I91  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=20943.12518
    J  =(D91/Calculations!F56)*Calculations!F64   <- as written in J91  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=27771.11578
    F  EMPTY (no value, no formula)
[92] A="Drug Costs" | E="Assumed to increase with scale, linearly" | G="Drug Costs" | K="Assumed to increase with scale, linearly"
    B  =(('Inputs & Assumptions'!F11*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F3))*'Inputs & Assumptions'!F108*2)+(('Inputs & Assumptions'!F12*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F3))*'Inputs & Assumptions'!F109*52)+(('Inputs & Assumptions'!F13*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F3))*'Inputs & Assumptions'!F110*52)+(('Inputs & Assumptions'!F14*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F3))*'Inputs & Assumptions'!F110*52)+(('Inputs & Assumptions'!F15*('Inputs & Assumptions'!F30+'Inputs & Assumptions'!F3))*'Inputs & Assumptions'!F110*52)   <- as written in B92  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: B=296391.2718
    C  =(('Inputs & Assumptions'!F11*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F4))*'Inputs & Assumptions'!F108*2)+(('Inputs & Assumptions'!F12*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F4))*'Inputs & Assumptions'!F109*52)+(('Inputs & Assumptions'!F13*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F4))*'Inputs & Assumptions'!F110*52)+(('Inputs & Assumptions'!F14*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F4))*'Inputs & Assumptions'!F110*52)+(('Inputs & Assumptions'!F15*('Inputs & Assumptions'!F30+'Inputs & Assumptions'!F4))*'Inputs & Assumptions'!F110*52)   <- as written in C92  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: C=350656.6573
    D  =(('Inputs & Assumptions'!F11*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F5))*'Inputs & Assumptions'!F108*2)+(('Inputs & Assumptions'!F12*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F5))*'Inputs & Assumptions'!F109*52)+(('Inputs & Assumptions'!F13*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F5))*'Inputs & Assumptions'!F110*52)+(('Inputs & Assumptions'!F14*('Inputs & Assumptions'!F29+'Inputs & Assumptions'!F5))*'Inputs & Assumptions'!F110*52)+(('Inputs & Assumptions'!F15*('Inputs & Assumptions'!F30+'Inputs & Assumptions'!F5))*'Inputs & Assumptions'!F110*52)   <- as written in D92  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: D=404922.0428
    H  =(B92/Calculations!F54)*Calculations!F62   <- as written in H92  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: H=45844.69568
    I  =(C92/Calculations!F55)*Calculations!F63   <- as written in I92  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: I=80524.63012
    J  =(D92/Calculations!F56)*Calculations!F64   <- as written in J92  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: J=116168.77
    F  EMPTY (no value, no formula)
[93] A="Program Monitoring" | G="Program Monitoring"
    B,H  entered values: B=0, H=0  fmt "$"#,##0
    C  =B93   <- as written in C93  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: C=0
    D  =B93   <- as written in D93  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: D=0
    I  =C93/(SUM('Inputs & Assumptions'!$F$11:$F$14)*('Inputs & Assumptions'!$F$29+'Inputs & Assumptions'!$F$4)+('Inputs & Assumptions'!$F$15*('Inputs & Assumptions'!$F$30+'Inputs & Assumptions'!$F$4)))*((SUM('Inputs & Assumptions'!$F$11:$F$14)*('Inputs & Assumptions'!$F$29+'Inputs & Assumptions'!$F$4))+('Inputs & Assumptions'!$F$15*('Inputs & Assumptions'!$F$30+'Inputs & Assumptions'!$F$4))-((SUM('Inputs & Assumptions'!$F$11:$F$14)*('Inputs & Assumptions'!$F$29+'Inputs & Assumptions'!$F$8)+('Inputs & Assumptions'!$F$15*('Inputs & Assumptions'!$F$30+'Inputs & Assumptions'!$F$8)))))   <- as written in I93  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: I=0
    J  =D93/(SUM('Inputs & Assumptions'!$F$11:$F$14)*('Inputs & Assumptions'!$F$29+'Inputs & Assumptions'!$F$5)+('Inputs & Assumptions'!$F$15*('Inputs & Assumptions'!$F$30+'Inputs & Assumptions'!$F$5)))*((SUM('Inputs & Assumptions'!$F$11:$F$14)*('Inputs & Assumptions'!$F$29+'Inputs & Assumptions'!$F$5))+('Inputs & Assumptions'!$F$15*('Inputs & Assumptions'!$F$30+'Inputs & Assumptions'!$F$5))-((SUM('Inputs & Assumptions'!$F$11:$F$14)*('Inputs & Assumptions'!$F$29+'Inputs & Assumptions'!$F$9)+('Inputs & Assumptions'!$F$15*('Inputs & Assumptions'!$F$30+'Inputs & Assumptions'!$F$9)))))   <- as written in J93  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: J=0
    E:F  EMPTY (no value, no formula)
[94] A="Printing" | E="Assumed to increase with scale, linearly" | G="Printing" | K="Assumed to increase with scale, linearly"
    B  entered values: B=60000  fmt "$"#,##0
    C  =B94+(B94*'Inputs & Assumptions'!F4)   <- as written in C94  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: C=68400
    D  =B94+(B94*'Inputs & Assumptions'!F5)   <- as written in D94  (pattern 2 of 5 in this row)  fmt "$"#,##0
        values: D=72600
    H  =(B94/Calculations!F54)*Calculations!F62   <- as written in H94  (pattern 3 of 5 in this row)  fmt "$"#,##0
        values: H=9280.576056
    I  =(C94/Calculations!F55)*Calculations!F63   <- as written in I94  (pattern 4 of 5 in this row)  fmt "$"#,##0
        values: I=15707.34388
    J  =(D94/Calculations!F56)*Calculations!F64   <- as written in J94  (pattern 5 of 5 in this row)  fmt "$"#,##0
        values: J=20828.33684
    F  EMPTY (no value, no formula)
[95] A="Total Government Costs" | G="Total Government Costs"
    B:D,H:J  =SUM(B89:B94)   <- as written in B95  fmt "$"#,##0
        values: B=636391.2718, C=710256.6573, D=774322.0428, H=67499.37314, I=117175.0992, J=164768.2226
    E:F  EMPTY (no value, no formula)
[96] A="Total Costs" | G="Total Costs"
    B:D,H:J  =SUM(B87,B89:B94)   <- as written in B96  fmt "$"#,##0
        values: B=951365.2718, C=1025230.657, D=1089296.043, H=382473.3731, I=432149.0992, J=479742.2226
    E:F  EMPTY (no value, no formula)
[98] A="Uttarakhand" | G="Uttarakhand"
[99] A="EA TA Costs" | G="EA TA Costs"
[100] A="Global Costs" | G="Global Costs"
[101] A="Staff" | G="Staff"
[102] A="MLE" | G="MLE"
[103] A="Contracts" | G="Contracts"
[104] A="Shared Costs" | G="Shared Costs"
[105] A="IDC" | G="IDC"
[106] A="India Costs" | G="India Costs"
[107] A="Direct Costs" | G="Direct Costs"
[108] A="Tax" | G="Tax"
[109] A="IDC" | G="IDC"
[110] A="Total EA Costs" | G="Total EA Costs"
[111] A="Government Costs" | G="Government Costs"
[112] A="ASHA incentives" | G="ASHA incentives"
[113] A="Orientation Activities" | G="Orientation Activities"
[114] A="IEC/BCC activities" | G="IEC/BCC activities"
[115] A="Drug Costs" | G="Drug Costs"
[116] A="Program Monitoring" | G="Program Monitoring"
[117] A="Printing" | G="Printing"
[118] A="Total Government Costs" | G="Total Government Costs"
[119] A="Total Costs" | G="Total Costs"
    B:D,H:J  =SUM(B110,B112:B117)   <- as written in B119  fmt "$"#,##0
        values: B=0, C=0, D=0, H=0, I=0, J=0
    E:F  EMPTY (no value, no formula)
[123] A="Notes: Evidence Action's TA costs are based on Evidence Action's budget pre-COVID 19 implications. This model is meant to represent the cost-effectiveness of a fully-functioning IFA program in the absence of COVID disruptions. Since we are using rough budgeted costs that will eventually be replaced with actuals as the program gains more programmatic data over time, we have not incorporated smaller…"
```
