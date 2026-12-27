# CMAM (RCT)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Community-based management of acute malnutrition (RCT data)" | B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone"
[2] A="Mortality reduction from CMAM"
[3] A="Annual percent mortality of children with SAM; no intervention" [note]
    B:L  entered values: B=0.207, C=0.207, D=0.207, E=0.207, F=0.207, G=0.207, H=0.207, I=0.207, J=0.207, K=0.207, L=0.207  fmt 0.0%
[4] A="Percent reduction in mortality in controlled trials of CMAM for SAM" [note]
    B:L  entered values: B=0.22, C=0.22, D=0.22, E=0.22, F=0.22, G=0.22, H=0.22, I=0.22, J=0.22, K=0.22, L=0.22  fmt 0%
[5] A="Percent of children treated with CMAM whose death is averted"
    B:L  =B3*B4   <- as written in B5  fmt 0%
        values: B=0.04554, C=0.04554, D=0.04554, E=0.04554, F=0.04554, G=0.04554, H=0.04554, I=0.04554, J=0.04554, K=0.04554, L=0.04554
[6] A="Adjustment for the fact that control groups in RCTs received substantial nutrition" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A6,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B6
        values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2
[7] A="Replicability adjustment for RCT evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A7,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B7
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[8] A="External validity adjustment for RCT evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A8,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B8
        values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[9] A="Adjusted percent of children treated with CMAM whose death is averted"
    B:L  =B5*B6*B7*B8   <- as written in B9  fmt 0.00%
        values: B=0.072864, C=0.072864, D=0.072864, E=0.072864, F=0.072864, G=0.072864, H=0.072864, I=0.072864, J=0.072864, K=0.072864, L=0.072864
[10] A="Units of value for treating one child with CMAM (mortality)"
    B:L  ='Moral weights'!B9*B9   <- as written in B10
        values: B=0.582912, C=2.91456, D=5.82912, E=3.6432, F=1.09296, G=0.72864, H=2.623104, I=2.22380928, J=0.72864, K=3.6432, L=0.01040914286
[12] A="Adult consumption benefits of CMAM"
[13] A="Weight-for-height z-score gain with treatment" [note]
    B:L  entered values: B=1.06, C=1.06, D=1.06, E=1.06, F=1.06, G=1.06, H=1.06, I=1.06, J=1.06, K=1.06, L=1.06
[14] A="Replicability adjustment for RCT evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A14,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B14
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[15] A="External validity adjustment for RCT evidence" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A15,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B15
        values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[16] A="Likelihood of timely weight-for-height regain in the absence of treatment" [note]
    B:L  =index(Parameters!$A$1:$AAR$81,match($A16,Parameters!$A$1:$A$81,0),match(B$1,Parameters!$A$1:$AAR$1,0))   <- as written in B16
        values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
[17] A="Adjusted weight-for-height z-score gain with treatment vs. no treatment" [note]
    B:L  =B13*B14*B15*B16   <- as written in B17
        values: B=0.424, C=0.424, D=0.424, E=0.424, F=0.424, G=0.424, H=0.424, I=0.424, J=0.424, K=0.424, L=0.424
[18] A="Gain in adult earnings per 1 z-score gain in 0-2 year growth (%)" [note]
    B:L  entered values: B=0.0364, C=0.0364, D=0.0364, E=0.0364, F=0.0364, G=0.0364, H=0.0364, I=0.0364, J=0.0364, K=0.0364, L=0.0364  fmt 0.00%
[19] A="Percent gain in adult earnings due to CMAM intervention"
    B  =B17*B18   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0154336
    C:L  =C13*C18   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.038584, D=0.038584, E=0.038584, F=0.038584, G=0.038584, H=0.038584, I=0.038584, J=0.038584, K=0.038584, L=0.038584
[20] A="Median annual consumption in target population" [note]
    B  =Consumption!C42   <- as written in B20  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: B=1208.2
    C  =Consumption!C42   <- as written in C20  (pattern 2 of 11 in this row)  fmt "$"#,##0.00
        values: C=1208.2
    D  =Consumption!C42   <- as written in D20  (pattern 3 of 11 in this row)  fmt "$"#,##0.00
        values: D=1208.2
    E  =Consumption!C42   <- as written in E20  (pattern 4 of 11 in this row)  fmt "$"#,##0.00
        values: E=1208.2
    F  =Consumption!C42   <- as written in F20  (pattern 5 of 11 in this row)  fmt "$"#,##0.00
        values: F=1208.2
    G  =Consumption!C42   <- as written in G20  (pattern 6 of 11 in this row)  fmt "$"#,##0.00
        values: G=1208.2
    H  =Consumption!C42   <- as written in H20  (pattern 7 of 11 in this row)  fmt "$"#,##0.00
        values: H=1208.2
    I  =Consumption!C42   <- as written in I20  (pattern 8 of 11 in this row)  fmt "$"#,##0.00
        values: I=1208.2
    J  =Consumption!C42   <- as written in J20  (pattern 9 of 11 in this row)  fmt "$"#,##0.00
        values: J=1208.2
    K  =Consumption!C42   <- as written in K20  (pattern 10 of 11 in this row)  fmt "$"#,##0.00
        values: K=1208.2
    L  =Consumption!C42   <- as written in L20  (pattern 11 of 11 in this row)  fmt "$"#,##0.00
        values: L=1208.2
[21] A="Absolute annual gain in adult earnings due to CMAM intervention"
    B:L  =B20*B19   <- as written in B21  fmt "$"#,##0.00
        values: B=18.64687552, C=46.6171888, D=46.6171888, E=46.6171888, F=46.6171888, G=46.6171888, H=46.6171888, I=46.6171888, J=46.6171888, K=46.6171888, L=46.6171888
[22] A="Annual increase in ln(consumption) for CMAM intervention"
    B:L  =ln(B20+B21)-ln(B20)   <- as written in B22  fmt 0.000
        values: B=0.01531571339, C=0.03785824696, D=0.03785824696, E=0.03785824696, F=0.03785824696, G=0.03785824696, H=0.03785824696, I=0.03785824696, J=0.03785824696, K=0.03785824696, L=0.03785824696
[23] A="Present value of all gains in ln(consumption) for CMAM intervention"
    B:L  =pv(Parameters!B3,Parameters!B7+Parameters!B8,-B22)-pv(Parameters!B3,Parameters!B8,-B22)   <- as written in B23  fmt #,##0.00
        values: B=0.1019259442, C=0.2519463161, D=0.3761730272, E=0.4327134683, F=0.578534107, G=0.578534107, H=0.3761730272, I=0.2519463161, J=0.4327134683, K=0.4327134683, L=0.2519463161
[24] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:L  ='Moral weights'!B3/ln(2)   <- as written in B24  fmt 0.00
        values: B=0.3847186776, C=0.7213475204, D=1.442695041, E=0.7213475204, F=0.3333333334, G=0.480898347, H=1.442695041, I=0.7213475204, J=0.4328085123, K=1.442695041, L=0.02623081893
[25] A="Units of value for treating one child with CMAM (consumption)"
    B:L  =B23*B24   <- as written in B25  fmt 0.000
        values: B=0.03921281447, C=0.1817408504, D=0.5427029609, E=0.3121367874, F=0.1928447023, G=0.2782160957, H=0.5427029609, I=0.1817408504, J=0.1872820725, K=0.6242735748, L=0.006608758197
[27] A="Intervention cost"
[28] A="Cost of CMAM in USD" [note]
    B:L  entered values: B=185, C=185, D=185, E=185, F=185, G=185, H=185, I=185, J=185, K=185, L=185  fmt "$"#,##0
[30] A="Results"
[31] A="Units of value per dollar donated"
    B:L  =(B10+B25)/B28   <- as written in B31  fmt #,##0.00
        values: B=0.003362836835, C=0.01673676135, D=0.03444228627, E=0.02138019885, F=0.006950295688, G=0.005442465382, H=0.01711247006, I=0.01300297368, J=0.004950930121, K=0.02306742473, L=9.198865435e-05
[32] A="Total units of value per $10,000 donated"
    B:L  =B31*10000   <- as written in B32  fmt #,##0.00
        values: B=33.62836835, C=167.3676135, D=344.4228627, E=213.8019885, F=69.50295688, G=54.42465382, H=171.1247006, I=130.0297368, J=49.50930121, K=230.6742473, L=0.9198865435
[34] A="Outcome metric (select below)"
[35] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:M  =iferror((index('Moral weights'!$A$1:$ZX$70,match(CONCATENATE("Value assigned to ",mid($A35, 30,1000)),'Moral weights'!$A$1:$A$70,0),match(B$1,'Moral weights'!$A$1:$ZX$1,0))/B32)*10000," ")   <- as written in B35  fmt "$"#,##0
        values: B=2378.943848, C=2389.948638, D=2322.726179, E=2338.612487, F=2158.181561, G=1837.402592, H=2103.729028, I=2347.155409, J=2019.822489, K=2167.558823, L=1552.986549, M=
[37] A="Contribution of each outcome to overall cost-effectiveness"
[38] A="Percent of CMAM's cost-effectiveness coming from averting mortality"
    B:L  =B10/(B10+B25)   <- as written in B38  fmt 0%
        values: B=0.936969538, C=0.9413038787, D=0.9148276774, E=0.9210846499, F=0.8500202231, G=0.7236783917, H=0.8285735777, I=0.9244493606, J=0.7955261937, K=0.8537135465, L=0.6116584427
[39] A="Percent of CMAM's cost-effectiveness coming from increasing adult consumption"
    B:L  =1-B38   <- as written in B39  fmt 0%
        values: B=0.06303046199, C=0.05869612134, D=0.08517232261, E=0.07891535012, F=0.1499797769, G=0.2763216083, H=0.1714264223, I=0.07555063938, J=0.2044738063, K=0.1462864535, L=0.3883415573
```
