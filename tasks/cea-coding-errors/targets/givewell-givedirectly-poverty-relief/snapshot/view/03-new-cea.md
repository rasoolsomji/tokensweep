# New CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? This tab outlines our current (new) CEA of GiveDirectly"
[2] B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[3] A="Program reach"
[4] A="Arbitrary donation (nominal USD)"
    B:F  entered values: B=1000000, C=1000000, D=1000000, E=1000000, F=1000000  fmt "$"#,##0
[5] A="Total size of transfer per household (nominal USD)"
    B:F  entered values: B=865, C=1000, D=1000, E=1100, F=955  fmt "$"#,##0
[6] A="Transfers as a percentage of total cost" [note]
    B:F  entered values: B=0.84, C=0.84, D=0.75, E=0.85, F=0.71  fmt 0%
[7] A="Number of households receiving transfer"
    B:F  =(B4*B6)/B5   <- as written in B7  fmt #,##0
        values: B=971.0982659, C=840, D=750, E=772.7272727, F=743.4554974
[8] A="PPP adjustment (2017)"
    B:F  =Baseline!B22   <- as written in B8  fmt 0.0
        values: B=2.368992384, C=2.931586251, D=2.81198484, E=2.794023834, F=2.961995955
[9] A="Total size of transfer per household (PPP 2017)"
    B:F  =B8*B5   <- as written in B9  fmt "$"#,##0
        values: B=2049.178413, C=2931.586251, D=2811.98484, E=3073.426217, F=2828.706137
[10] A="Average household size"
    B:F  =Baseline!B4   <- as written in B10
        values: B=4.2, C=4.5, D=4.4, E=4.3, F=4.8
[11] A="Size of transfer per person (PPP 2017)"
    B:F  =B9/B10   <- as written in B11  fmt "$"#,##0
        values: B=487.899622, C=651.4636114, D=639.0874636, E=714.7502831, F=589.3137785
[12] A="Number of people reached"
    B:F  =B10*B7   <- as written in B12  fmt #,##0
        values: B=4078.612717, C=3780, D=3300, E=3322.727273, F=3568.586387
[13] A="Consumption gains to recipients"
[14] A="Baseline annual consumption per capita (PPP 2017)"
    B:F  =Baseline!B36   <- as written in B14  fmt "$"#,##0
        values: B=651.9660358, C=469.9848552, D=449.7814891, E=532.6413912, F=625.5532756
[15] A="Percentage of transfers invested" [note]
    B  entered values: B=0.43  fmt 0%
    C:F  =$B15   <- as written in C15  fmt 0%
        values: C=0.43, D=0.43, E=0.43, F=0.43
[16] A="Percentage of transfers consumed in year 1"
    B:F  =1-B15   <- as written in B16  fmt 0%
        values: B=0.57, C=0.57, D=0.57, E=0.57, F=0.57
[17] A="Implied increase in consumption per person in year 1"
    B:F  =B16*B11   <- as written in B17  fmt "$"#,##0
        values: B=278.1027846, C=371.3342585, D=364.2798543, E=407.4076614, F=335.9088537
[18] A="Percentage increase in consumption over baseline"
    B:F  =((B17+B14)/B14)-1   <- as written in B18  fmt 0%
        values: B=0.4265602336, C=0.7900983497, D=0.8099040603, E=0.7648817161, F=0.5369788103
[19] A="Immediate increase in ln(consumption) per person"
    B:F  =ln(1+B18)-ln(1)   <- as written in B19  fmt #,##0.00
        values: B=0.3552661155, C=0.5822705623, D=0.5932738385, E=0.5680836718, F=0.4298186781
[20] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B:F  entered values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041  fmt #,##0.00
[21] A="Units of value from year 1 consumption gains per person"
    B:F  =B19*B20   <- as written in B21  fmt 0.00
        values: B=0.5125406631, C=0.8400388527, D=0.8559132247, E=0.8195714961, F=0.6200972754
[22] A="Units of value from year 1 consumption gains given program reach"
    B:F  =B21*B12   <- as written in B22  fmt #,##0
        values: B=2090.454866, C=3175.346863, D=2824.513642, E=2723.212562, F=2212.870696
[23] A="Value of year 2-10 consumption returns as % of year 1 consumption returns"
    B  =Consumption!B23   <- as written in B23  (pattern 1 of 5 in this row)  fmt 0%
        values: B=1.230452749
    C  =Consumption!B37   <- as written in C23  (pattern 2 of 5 in this row)  fmt 0%
        values: C=1.360583116
    D  =Consumption!B50   <- as written in D23  (pattern 3 of 5 in this row)  fmt 0%
        values: D=1.397676087
    E  =Consumption!B63   <- as written in E23  (pattern 4 of 5 in this row)  fmt 0%
        values: E=1.340476633
    F  =Consumption!B76   <- as written in F23  (pattern 5 of 5 in this row)  fmt 0%
        values: F=1.268022573
[24] A="Units of value from year 1-10 consumption gains"
    B:F  =B22+(B22*B23)   <- as written in B24  fmt #,##0
        values: B=4662.660804, C=7495.670194, D=6772.268817, E=6373.615367, F=5018.840689
[25] A="Distributional adjustment (accounting for consumption gains accruing to richer recipients)" [note]
    B:F  entered values: B=0.9, C=0.9, D=0.9, E=0.9, F=0.9  fmt 0%
[26] A="Units of value from year 1-10 consumption gains post adjustments"
    B:F  =B24*B25   <- as written in B26  fmt #,##0
        values: B=4196.394723, C=6746.103174, D=6095.041935, E=5736.253831, F=4516.95662
[27] A="Units of value from recipient consumption gains per $ donated"
    B:F  =B26/B4   <- as written in B27  fmt #,##0.000
        values: B=0.004196394723, C=0.006746103174, D=0.006095041935, E=0.005736253831, F=0.00451695662
[28] A="Previous GiveDirectly cost-effectiveness estimate (units of value per $)" [note]
    B:F  entered values: B=0.003355, C=0.003355, D=0.003355, E=0.003355, F=0.003355  fmt #,##0.000
[29] A="Initial CE from recipient consumption gains (x previous benchmark)"
    B:F  =B27/B28   <- as written in B29  fmt #,##0.0
        values: B=1.250788293, C=2.010761006, D=1.816704005, E=1.709762692, F=1.346335803
[30] A="Spillovers to non-recipients/general equilibrium effects"
[31] A="Egger et al. economic multiplier" [note]
    B:F  entered values: B=2.5, C=2.5, D=2.5, E=2.5, F=2.5
[32] A="Double-counting adjustment (stripping out recipient consumption gains)"
    B:F  =GE!$B$7   <- as written in B32  fmt 0%
        values: B=0.7032, C=0.7032, D=0.7032, E=0.7032, F=0.7032
[33] A="IV adjustment (regressing Egger et al. towards prior)" [note]
    B:F  entered values: B=0.6, C=0.6, D=0.6, E=0.6, F=0.6  fmt 0%
[34] A="EV adjustment (generalizing the multiplier to current program conditions)" [note]
    B:F  entered values: B=0.8, C=0.7, D=0.7, E=0.75, F=0.75  fmt 0%
[35] A="Distributional adjustment (accounting for consumption spillovers accruing to richer non-recipients)" [note]
    B:F  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8  fmt 0%
[36] A="Spillover/general equilibrium benefits (as % of recipient consumption benefits), post adjustments"
    B:F  =B31*B35*B32*B33*B34   <- as written in B36  fmt 0%
        values: B=0.675072, C=0.590688, D=0.590688, E=0.63288, F=0.63288
[37] A="Units of value from non-recipient spillovers"
    B:F  =B26*B36   <- as written in B37  fmt #,##0
        values: B=2832.868579, C=3984.842192, D=3600.268131, E=3630.360324, F=2858.691506
[38] A="Units of value from consumption gains and non-recipient spillovers"
    B:F  =B26+B37   <- as written in B38  fmt #,##0
        values: B=7029.263302, C=10730.94537, D=9695.310066, E=9366.614155, F=7375.648126
[39] A="Initial CE from consumption gains and spillovers (x previous benchmark)"
    B:F  =(B38/B4)/B28   <- as written in B39  fmt #,##0.0
        values: B=2.095160448, C=3.198493403, D=2.88980926, E=2.791837304, F=2.198404807
[40] A="Mortality benefits"
[41] A="Share of children under 5 in targeted population"
    B:F  =Equivalence!B20/Equivalence!B41   <- as written in B41  fmt 0%
        values: B=0.1287912678, C=0.1512502679, D=0.1613260862, E=0.137321374, F=0.1665377343
[42] A="Number of under-5 children reached"
    B:F  =B41*B12   <- as written in B42  fmt 0
        values: B=525.2897026, C=571.7260128, D=532.3760843, E=456.2814746, F=594.3042916
[43] A="Average under-5 mortality rate in each country (2023)"
    B:F  =INDEX(UNICEF!$R$12:$R$211,MATCH(B$2,UNICEF!$B$12:$B$211,0))/1000   <- as written in B43  fmt 0.0%
        values: B=0.0410984, C=0.0400934, D=0.0662141, E=0.0380244, F=0.0405296
[44] A="Under-5 mortality rate in Egger et al. preliminary results (2015-2017)" [note]
    B:F  =57/1000   <- as written in B44  fmt 0.0%
        values: B=0.057, C=0.057, D=0.057, E=0.057, F=0.057
[45] A="Under-5 mortality rate in UNICEF data (2016)" [note]
    B:F  =INDEX(UNICEF!$K$12:$K$211,MATCH($B$2,UNICEF!$B$12:$B$211,0))/1000   <- as written in B45  fmt 0.0%
        values: B=0.0462512, C=0.0462512, D=0.0462512, E=0.0462512, F=0.0462512
[46] A="Adjustment for GiveDirectly's under-5 population being at higher risk"
    B:F  =B44/B45   <- as written in B46  fmt 0%
        values: B=1.232400457, C=1.232400457, D=1.232400457, E=1.232400457, F=1.232400457
[47] A="Under-5 morality rate in GiveDirectly target population (2023)"
    B:F  =B43*B46   <- as written in B47  fmt 0.0%
        values: B=0.05064968693, C=0.04941112447, D=0.08160228708, E=0.04686128792, F=0.04994869755
[48] A="% reduction in under 5 mortality due to transfer, unadjusted" [note]
    B:F  entered values: B=0.45, C=0.45, D=0.45, E=0.45, F=0.45  fmt 0%
[49] A="Internal validity adjustment" [note]
    B:F  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5  fmt 0%
[50] A="% reduction in under 5 mortality among recipient households, adjusted"
    B:F  =B48*B49   <- as written in B50  fmt 0%
        values: B=0.225, C=0.225, D=0.225, E=0.225, F=0.225
[51] A="Under-5 deaths averted among recipient households"
    B:F  =B42*B47*B50   <- as written in B51  fmt 0.0
        values: B=5.986295771, C=6.356165666, D=9.774698865, E=4.81093595, F=6.679063195
[52] A="Value assigned to averting an under-5 death" [note]
    B:F  entered values: B=116, C=116, D=116, E=116, F=116
[53] A="Units of value from child mortality benefits"
    B:F  =B51*B52   <- as written in B53  fmt 0
        values: B=694.4103094, C=737.3152172, D=1133.865068, E=558.0685702, F=774.7713306
[54] A="Adult mortality benefits (as % of child mortality benefits)" [note]
    B:F  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5  fmt 0%
[55] A="Units of value from child and adult mortality benefits"
    B:F  =B53+(B53*B54)   <- as written in B55  fmt #,##0
        values: B=1041.615464, C=1105.972826, D=1700.797602, E=837.1028552, F=1162.156996
[56] A="Units of value from consumption and mortality benefits"
    B:F  =B55+B38   <- as written in B56  fmt #,##0
        values: B=8070.878766, C=11836.91819, D=11396.10767, E=10203.71701, F=8537.805122
[57] A="Initial CE from consumption and child mortality (x previous benchmark)"
    B:F  =(B56/B4)/B28   <- as written in B57  fmt #,##0.0
        values: B=2.405627054, C=3.528142531, D=3.396753403, E=3.041346352, F=2.544800334
[58] A="Supplementary adjustments" [note]
[59] A="Reduced morbidity"
    B:F  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1  fmt 0%
[60] A="Developmental effects"
    B:F  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05  fmt 0%
[61] A="Leverage & funging"
    B:F  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02  fmt 0%
[62] A="Risk of wastage/fraud"
    B:F  entered values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02  fmt 0%
[63] A="Within-org fungibility"
    B:F  entered values: B=-0.05, C=-0.05, D=-0.05, E=-0.05, F=-0.05  fmt 0%
[64] A="Psychological spillovers"
    B:F  entered values: B=-0.02, C=-0.02, D=-0.02, E=-0.02, F=-0.02  fmt 0%
[65] A="Total adjustment factor"
    B:F  =1+SUM(B59:B64)   <- as written in B65  fmt 0%
        values: B=1.08, C=1.08, D=1.08, E=1.08, F=1.08
[66] A="Disaggregated cost-effectiveness estimate (x cash)"
    B:F  =B57*B65   <- as written in B66  fmt 0.0
        values: B=2.598077218, C=3.810393934, D=3.668493676, E=3.28465406, F=2.748384361
[67] A="Estimate of where marginal $ goes" [note]
    B  =Flex!C8   <- as written in B67  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.1624627722
    C  =Flex!C5   <- as written in C67  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.3325307982
    D  =Flex!C13   <- as written in D67  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.02189139438
    E  =Flex!C4   <- as written in E67  (pattern 4 of 5 in this row)  fmt 0%
        values: E=0.30206188
    F  =Flex!C7   <- as written in F67  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.1810531552
[68] A="Aggregated cost-effectiveness estimate (x cash)"
    B  =AVERAGE.WEIGHTED(B66,B67,C66,C67,D66,D67,E66,E67,F66,F67)   <- Google-only formula recovered from the export wrapper, as in B68; the stored result is all the export keeps  fmt 0.0
        values: B=3.259245046
[69] A="Cost per life saved"
    B:F  =B4/(B51*(1+B54))   <- as written in B69  fmt "$"#,##0
        values: B=111365.4741, C=104885.0363, D=68203.29464, E=138573.1745, F=99814.3972
[71] A="Breakdown of bottom-line"
[72] A="In units of value"
[73] A="Consumption benefits to recipients"
    B:F  =B26   <- as written in B73  fmt #,##0
        values: B=4196.394723, C=6746.103174, D=6095.041935, E=5736.253831, F=4516.95662
[74] A="Spillover benefits to non-recipients"
    B:F  =B73*B36   <- as written in B74  fmt #,##0
        values: B=2832.868579, C=3984.842192, D=3600.268131, E=3630.360324, F=2858.691506
[75] A="Mortality benefits"
    B:F  =B55   <- as written in B75  fmt #,##0
        values: B=1041.615464, C=1105.972826, D=1700.797602, E=837.1028552, F=1162.156996
[76] A="Additional benefits and downsides"
    B:F  =SUM(B73:B75)*B65-SUM(B73:B75)   <- as written in B76  fmt 0
        values: B=645.6703013, C=946.9534554, D=911.6886135, E=816.2973608, F=683.0244098
[77] A="Total units of value"
    B:F  =SUM(B73:B76)   <- as written in B77  fmt #,##0
        values: B=8716.549067, C=12783.87165, D=12307.79628, E=11020.01437, F=9220.829532
[78] A="Units of value per $"
    B:F  =B77/B4   <- as written in B78  fmt #,##0.000
        values: B=0.008716549067, C=0.01278387165, D=0.01230779628, E=0.01102001437, F=0.009220829532
[79] A="In percentages" | B="Kenya" | C="Malawi" | D="Mozambique" | E="Rwanda" | F="Uganda"
[80] A="Consumption benefits to recipients"
    B:F  =B73/SUM(B$73:B$76)   <- as written in B80  fmt 0%
        values: B=0.4814284519, C=0.5277042324, D=0.4952179737, E=0.5205305218, F=0.4898644536
[81] A="Spillover benefits to non-recipients"
    B:F  =B74/SUM(B$73:B$76)   <- as written in B81  fmt 0%
        values: B=0.3249988679, C=0.3117085576, D=0.2925193144, E=0.3294333566, F=0.3100254154
[82] A="Mortality benefits"
    B:F  =B75/SUM(B$73:B$76)   <- as written in B82  fmt 0%
        values: B=0.1194986062, C=0.08651313595, D=0.1381886378, E=0.07596204751, F=0.1260360569
[83] A="Additional benefits and downsides"
    B:F  =B76/SUM(B$73:B$76)   <- as written in B83  fmt 0%
        values: B=0.07407407407, C=0.07407407407, D=0.07407407407, E=0.07407407407, F=0.07407407407
[85]
    B:F  =(B73+B74)/B73   <- as written in B85  fmt 0.0
        values: B=1.675072, C=1.590688, D=1.590688, E=1.63288, F=1.63288
[86]
    B:F  =B75/(B74+B73)   <- as written in B86  fmt 0%
        values: B=0.1481827354, C=0.1030638763, D=0.1754247766, E=0.08937091263, F=0.1575667624
```
