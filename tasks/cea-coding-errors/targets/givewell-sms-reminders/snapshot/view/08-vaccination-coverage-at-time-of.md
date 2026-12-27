# Vaccination coverage at time of

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Overall" | C="Nigeria"
[2] A="Unadjusted vaccination coverage among 12-23-month-olds or 24-35 month-olds for Measles2) (from MICS 2021)" [note]
[3] A="BCG" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A3,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C3  fmt 0%
        values: C=0.741
[4] A="Measles1" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A4,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C4  fmt 0%
        values: C=0.603
[5] A="Measles2" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A5,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C5  fmt 0%
        values: C=0.375
[6] A="Penta1" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A6,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C6  fmt 0%
        values: C=0.703
[7] A="Penta2" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A7,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C7  fmt 0%
        values: C=0.646
[8] A="Penta3" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A8,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C8  fmt 0%
        values: C=0.566
[9] A="PCV1" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A9,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C9  fmt 0%
        values: C=0.691
[10] A="PCV2" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A10,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C10  fmt 0%
        values: C=0.626
[11] A="PCV3" | B="-"
    C  =INDEX('Aggregate coverage estimates'!$D$10:$L$10,MATCH($A11,'Aggregate coverage estimates'!$D$9:$L$9,0))   <- as written in C11  fmt 0%
        values: C=0.547
[12] A="Self-report bias adjustment for MICS 2021"
[13] A="Estimated adjustment for self-report bias, based on New Incentives' rapid coverage assessments" [note] | C="-"
    B  entered values: B=-0.03314  fmt 0%
[14] A="Proportion of positive coverage responses to MICS 2021 that were self-reported" | C="-"
    B  ='Self-report bias for MICS'!F12   <- as written in B14  fmt 0%
        values: B=0.2171755235
[15] A="Adjustment for self-report bias for MICS 2021" | C="-"
    B  =B13*B14   <- as written in B15  fmt 0%
        values: B=-0.007197196849
[16] A="Vaccination coverage among 12-23-month-olds or 24-35-month-olds for Measles2 (from MICS 2021), adjusted for self-report bias"
[17] A="BCG" | B="-"
    C  =C3*(1+$B$15)   <- as written in C17  fmt 0%
        values: C=0.7356668771
[18] A="Measles1" | B="-"
    C  =C4*(1+$B$15)   <- as written in C18  fmt 0%
        values: C=0.5986600903
[19] A="Measles2" | B="-"
    C  =C5*(1+$B$15)   <- as written in C19  fmt 0%
        values: C=0.3723010512
[20] A="Penta1" | B="-"
    C  =C6*(1+$B$15)   <- as written in C20  fmt 0%
        values: C=0.6979403706
[21] A="Penta2" | B="-"
    C  =C7*(1+$B$15)   <- as written in C21  fmt 0%
        values: C=0.6413506108
[22] A="Penta3" | B="-"
    C  =C8*(1+$B$15)   <- as written in C22  fmt 0%
        values: C=0.5619263866
[23] A="PCV1" | B="-"
    C  =C9*(1+$B$15)   <- as written in C23  fmt 0%
        values: C=0.686026737
[24] A="PCV2" | B="-"
    C  =C10*(1+$B$15)   <- as written in C24  fmt 0%
        values: C=0.6214945548
[25] A="PCV3" | B="-"
    C  =C11*(1+$B$15)   <- as written in C25  fmt 0%
        values: C=0.5430631333
[26] A="Unadjusted vaccination coverage among 12-23-month-olds or 24-35-month-olds (from MICS 2017)" [note]
[27] A="BCG" | B="-"
    C  entered values: C=0.535  fmt 0%
[28] A="Measles1" | B="-"
    C  entered values: C=0.417  fmt 0%
[29] A="Measles2" [note] | B="-"
    C  entered values: C=0  fmt 0%
[30] A="Penta1" | B="-"
    C  entered values: C=0.487  fmt 0%
[31] A="Penta2" | B="-"
    C  entered values: C=0.399  fmt 0%
[32] A="Penta3" | B="-"
    C  entered values: C=0.333  fmt 0%
[33] A="PCV1" | B:C="-"
[34] A="PCV2" | B:C="-"
[35] A="PCV3" | B:C="-"
[36] A="Self-report bias adjustment for MICS 2017"
[37] A="Estimated adjustment for self-report bias, based on New Incentives' rapid coverage assessments" [note] | C="-"
    B  entered values: B=-0.03314  fmt 0%
[38] A="Proportion of positive coverage responses to MICS 2017 that were self-reported" | C="-"
    B  ='Self-report bias for MICS'!F24   <- as written in B38  fmt 0%
        values: B=0.4415068089
[39] A="Adjustment for self-report bias for MICS 2017" | C="-"
    B  =B37*B38   <- as written in B39  fmt 0%
        values: B=-0.01463153565
[40] A="Vaccination coverage among 12-23-month-olds (from MICS 2017), adjusted for self-report bias"
[41] A="BCG" | B="-"
    C  =C27*(1+$B$39)   <- as written in C41  fmt 0%
        values: C=0.5271721284
[42] A="Measles1" | B="-"
    C  =C28*(1+$B$39)   <- as written in C42  fmt 0%
        values: C=0.4108986496
[43] A="Measles2" | B="-"
    C  =C29*(1+$B$39)   <- as written in C43  fmt 0%
        values: C=0
[44] A="Penta1" | B="-"
    C  =C30*(1+$B$39)   <- as written in C44  fmt 0%
        values: C=0.4798744421
[45] A="Penta2" | B="-"
    C  =C31*(1+$B$39)   <- as written in C45  fmt 0%
        values: C=0.3931620173
[46] A="Penta3" | B="-"
    C  =C32*(1+$B$39)   <- as written in C46  fmt 0%
        values: C=0.3281276986
[47] A="PCV1" | B:C="-"
[48] A="PCV2" | B:C="-"
[49] A="PCV3" | B:C="-"
[50] A="Ratio of MICS 2017 coverage to MICS 2021 coverage"
[51] A="BCG" | B="-"
    C  =C41/C17   <- as written in C51  fmt 0%
        values: C=0.7165908169
[52] A="Measles1" | B="-"
    C  =C42/C18   <- as written in C52  fmt 0%
        values: C=0.6863638587
[53] A="Measles2" | B="-"
    C  =C43/C19   <- as written in C53  fmt 0%
        values: C=0
[54] A="Penta1" | B="-"
    C  =C44/C20   <- as written in C54  fmt 0%
        values: C=0.6875579381
[55] A="Penta2" | B="-"
    C  =C45/C21   <- as written in C55  fmt 0%
        values: C=0.6130219737
[56] A="Penta3" | B="-"
    C  =C46/C22   <- as written in C56  fmt 0%
        values: C=0.5839336014
[57] A="Average across vaccines" | B="-"
    C  =AVERAGE(C51:C56)   <- as written in C57  fmt 0%
        values: C=0.5479113648
[58] A="Extrapolated vaccination coverage for PCV in 2017"
[59] A="PCV1" | B="-"
    C  =C23*C$57   <- as written in C59  fmt 0%
        values: C=0.3758818457
[60] A="PCV2" | B="-"
    C  =C24*C$57   <- as written in C60  fmt 0%
        values: C=0.3405239297
[61] A="PCV3" | B="-"
    C  =C25*C$57   <- as written in C61  fmt 0%
        values: C=0.2975504625
[62] A="Estimated average vaccination coverage among 12-23-month-old children (from MICS 2017 and MICS 2021)"
[63] A="BCG" | B="-"
    C  =AVERAGE(C41,C17)   <- as written in C63  fmt 0%
        values: C=0.6314195028
[64] A="Measles1" | B="-"
    C  =AVERAGE(C42,C18)   <- as written in C64  fmt 0%
        values: C=0.50477937
[65] A="Measles2" | B="-"
    C  =AVERAGE(C43,C19)   <- as written in C65  fmt 0%
        values: C=0.1861505256
[66] A="Penta1" | B="-"
    C  =AVERAGE(C44,C20)   <- as written in C66  fmt 0%
        values: C=0.5889074064
[67] A="Penta2" | B="-"
    C  =AVERAGE(C45,C21)   <- as written in C67  fmt 0%
        values: C=0.5172563141
[68] A="Penta3" | B="-"
    C  =AVERAGE(C46,C22)   <- as written in C68  fmt 0%
        values: C=0.4450270426
[69] A="PCV1" | B="-"
    C  =AVERAGE(C23,C59)   <- as written in C69  fmt 0%
        values: C=0.5309542914
[70] A="PCV2" | B="-"
    C  =AVERAGE(C24,C60)   <- as written in C70  fmt 0%
        values: C=0.4810092422
[71] A="PCV3" | B="-"
    C  =AVERAGE(C25,C61)   <- as written in C71  fmt 0%
        values: C=0.4203067979
[72] A="Rota1" [note]
    C  entered values: C=0  fmt 0%
[73] A="Rota2" [note]
    C  entered values: C=0  fmt 0%
[74] A="Vaccine efficacy (VE)"
[75] A="PCV vaccine (3 doses)"
    C  ='Vaccine efficacy data'!B15   <- as written in C75
        values: C=0.58
[76] A="DTP vaccine (3 doses)"
    C  ='Vaccine efficacy data'!B16   <- as written in C76
        values: C=0.84
[77] A="HiB vaccine (3 doses)"
    C  ='Vaccine efficacy data'!B17   <- as written in C77
        values: C=0.82
[78] A="Measles vaccine (2 doses)"
    C  ='Vaccine efficacy data'!B18   <- as written in C78
        values: C=0.9
[79] A="BCG vaccine" [note]
    C  ='Vaccine efficacy data'!B19   <- as written in C79
        values: C=
[80] A="Rotavirus vaccine"
    C  ='Vaccine efficacy data'!B20   <- as written in C80
        values: C=0.46
[81] A="Relative risk (RR, equals 1 - VE)"
[82] A="PCV vaccine (3 doses)"
    C  ='Vaccine efficacy data'!B22   <- as written in C82
        values: C=0.42
[83] A="DTP vaccine (3 doses)"
    C  ='Vaccine efficacy data'!B23   <- as written in C83
        values: C=0.16
[84] A="HiB vaccine (3 doses)"
    C  ='Vaccine efficacy data'!B24   <- as written in C84
        values: C=0.18
[85] A="Measles vaccine (2 doses)"
    C  ='Vaccine efficacy data'!B25   <- as written in C85
        values: C=0.1
[86] A="BCG vaccine" [note]
    C  ='Vaccine efficacy data'!B26   <- as written in C86
        values: C=
[87] A="Rotavirus vaccine"
    C  ='Vaccine efficacy data'!B27   <- as written in C87
        values: C=0.54
[88] A="Percent of all under 5 vaccine-preventable deaths from diseases targeted by vaccine"
[89] A="PCV vaccine (3 doses)" | B="-"
    C  ='Vaccine efficacy data'!B50   <- as written in C89  fmt 0%
        values: C=0.4599598503
[90] A="DTP vaccine (3 doses)" | B="-"
    C  ='Vaccine efficacy data'!B51   <- as written in C90  fmt 0%
        values: C=0.1379861057
[91] A="HiB vaccine (3 doses)" | B="-"
    C  ='Vaccine efficacy data'!B52   <- as written in C91  fmt 0%
        values: C=0.03580347646
[92] A="Measles vaccine (2 doses)" | B="-"
    C  ='Vaccine efficacy data'!B53   <- as written in C92  fmt 0%
        values: C=0.06031382843
[93] A="BCG vaccine" [note] | B="-"
    C  ='Vaccine efficacy data'!B54   <- as written in C93  fmt 0%
        values: C=0
[94] A="Rotavirus vaccine" | B="-"
    C  ='Vaccine efficacy data'!B55   <- as written in C94  fmt 0%
        values: C=0.3059367392
[95] A="Percent of all under 5 vaccine-preventable deaths from diseases targeted by vaccine adjusted for efficacy"
[96] A="PCV vaccine (3 doses)"
    C  =C89*C75   <- as written in C96  fmt 0.000
        values: C=0.2667767131
[97] A="DTP vaccine (3 doses)"
    C  =C90*C76   <- as written in C97  fmt 0.000
        values: C=0.1159083287
[98] A="HiB vaccine (3 doses)"
    C  =C91*C77   <- as written in C98  fmt 0.000
        values: C=0.0293588507
[99] A="Measles vaccine (2 doses)"
    C  =C92*C78   <- as written in C99  fmt 0.000
        values: C=0.05428244559
[100] A="BCG vaccine" [note]
    C  =C93*C79   <- as written in C100  fmt 0.000
        values: C=0
[101] A="Rotavirus vaccine"
    C  =C94*C80   <- as written in C101  fmt 0.000
        values: C=0.1407309
[102] A="Percent of all under 5 vaccine-preventable deaths from diseases targeted by vaccine adjusted for efficacy, weighted out of 100%"
[103] A="PCV vaccine (3 doses)"
    C  =C96/SUM($C$96:$C$101)   <- as written in C103  fmt 0.000
        values: C=0.4394589115
[104] A="DTP vaccine (3 doses)"
    C  =C97/SUM($C$96:$C$101)   <- as written in C104  fmt 0.000
        values: C=0.1909347611
[105] A="HiB vaccine (3 doses)"
    C  =C98/SUM($C$96:$C$101)   <- as written in C105  fmt 0.000
        values: C=0.04836257415
[106] A="Measles vaccine (2 doses)"
    C  =C99/SUM($C$96:$C$101)   <- as written in C106  fmt 0.000
        values: C=0.08941899078
[107] A="BCG vaccine" [note]
    C  =C100/SUM($C$96:$C$101)   <- as written in C107  fmt 0.000
        values: C=0
[108] A="Rotavirus vaccine"
    C  =C101/SUM($C$96:$C$101)   <- as written in C108  fmt 0.000
        values: C=0.2318247624
[109] A="Percent contribution to under 5 mortality reduction"
[110] A="BCG" [note]
    C  =C107   <- as written in C110  fmt 0.000
        values: C=0
[111] A="Measles1"
    C  =C106*'Adjustment for vaccines with mu'!$D$18   <- as written in C111  fmt 0.000
        values: C=0.08445126907
[112] A="Measles2"
    C  =C106*'Adjustment for vaccines with mu'!$E$18   <- as written in C112  fmt 0.000
        values: C=0.00496772171
[113] A="DTP1"
    C  =C104*'Adjustment for vaccines with mu'!$D$15   <- as written in C113  fmt 0.000
        values: C=0.06682716638
[114] A="DTP2"
    C  =C104*'Adjustment for vaccines with mu'!$E$15   <- as written in C114  fmt 0.000
        values: C=0.1050141186
[115] A="DTP3"
    C  =C104*'Adjustment for vaccines with mu'!$F$15   <- as written in C115  fmt 0.000
        values: C=0.01909347611
[116] A="HiB1"
    C  =C105*'Adjustment for vaccines with mu'!$D$15   <- as written in C116  fmt 0.000
        values: C=0.01692690095
[117] A="HiB2"
    C  =C105*'Adjustment for vaccines with mu'!$E$15   <- as written in C117  fmt 0.000
        values: C=0.02659941578
[118] A="HiB3"
    C  =C105*'Adjustment for vaccines with mu'!$F$15   <- as written in C118  fmt 0.000
        values: C=0.004836257415
[119] A="PCV1"
    C  =C103*'Adjustment for vaccines with mu'!$D$16   <- as written in C119  fmt 0.000
        values: C=0.153810619
[120] A="PCV2"
    C  =C103*'Adjustment for vaccines with mu'!$E$16   <- as written in C120  fmt 0.000
        values: C=0.2417024013
[121] A="PCV3"
    C  =C103*'Adjustment for vaccines with mu'!$F$16   <- as written in C121  fmt 0.000
        values: C=0.04394589115
[122] A="Rota1"
    C  =C108*'Adjustment for vaccines with mu'!$D$17   <- as written in C122  fmt 0.000
        values: C=0.1970510481
[123] A="Rota2"
    C  =C108*'Adjustment for vaccines with mu'!$E$17   <- as written in C123  fmt 0.000
        values: C=0.03477371437
[125] A="Percent contribution to under 5 mortality reduction, with Penta aggregated"
[126] A="BCG" [note]
    C  =C110   <- as written in C126  fmt 0.000
        values: C=0
[127] A="Measles1"
    C  =C111   <- as written in C127  fmt 0.000
        values: C=0.08445126907
[128] A="Measles2"
    C  =C112   <- as written in C128  fmt 0.000
        values: C=0.00496772171
[129] A="Penta1"
    C  =C113+C116   <- as written in C129  fmt 0.000
        values: C=0.08375406734
[130] A="Penta2"
    C  =C114+C117   <- as written in C130  fmt 0.000
        values: C=0.1316135344
[131] A="Penta3"
    C  =C115+C118   <- as written in C131  fmt 0.000
        values: C=0.02392973352
[132] A="PCV1"
    C  =C119   <- as written in C132  fmt 0.000
        values: C=0.153810619
[133] A="PCV2"
    C  =C120   <- as written in C133  fmt 0.000
        values: C=0.2417024013
[134] A="PCV3"
    C  =C121   <- as written in C134  fmt 0.000
        values: C=0.04394589115
[135] A="Rota1"
    C  =C122   <- as written in C135  fmt 0.000
        values: C=0.1970510481
[136] A="Rota2"
    C  =C123   <- as written in C136  fmt 0.000
        values: C=0.03477371437
[138] A="Estimated coverage based on MICS data, with adjustments for vaccines with multiple doses"
[139] A="PCV vaccine (3 doses)" | B="-"
    C  =(C69*'Adjustment for vaccines with mu'!$D$16)+(C70*'Adjustment for vaccines with mu'!$E$16)+(C71*'Adjustment for vaccines with mu'!$F$16)   <- as written in C139  fmt 0%
        values: C=0.492419765
[140] A="DTP vaccine (3 doses)" [note] | B="-"
    C  =(C66*'Adjustment for vaccines with mu'!$D$15)+(C67*'Adjustment for vaccines with mu'!$E$15)+(C68*'Adjustment for vaccines with mu'!$F$15)   <- as written in C140  fmt 0%
        values: C=0.5351112692
[141] A="HiB vaccine (3 doses)" [note] | B="-"
    C  =(C66*'Adjustment for vaccines with mu'!$D$15)+(C67*'Adjustment for vaccines with mu'!$E$15)+(C68*'Adjustment for vaccines with mu'!$F$15)   <- as written in C141  fmt 0%
        values: C=0.5351112692
[142] A="Measles vaccine (2 doses)" | B="-"
    C  =C64*'Adjustment for vaccines with mu'!$D$18+C65*'Adjustment for vaccines with mu'!$E$18   <- as written in C142  fmt 0%
        values: C=0.4870777675
[143] A="BCG vaccine" | B="-"
    C  =C63   <- as written in C143  fmt 0%
        values: C=0.6314195028
[144] A="Rotavirus vaccine" [note] | B="-"
    C  entered values: C=0  fmt 0%
[145] A="Estimated effective coverage rate"
[146] A="Aggregated baseline coverage at time of IHME data, weighted by each dose's contribution to under 5 mortality reduction" | B="-"
    C  =SUMPRODUCT(C63:C73,C126:C136)   <- as written in C146  fmt 0.0%
        values: C=0.3880029571
[147] A="Check"
    C  =SUMPRODUCT(C139:C144,C103:C108)   <- as written in C147  fmt 0%
        values: C=0.3880029571
```
