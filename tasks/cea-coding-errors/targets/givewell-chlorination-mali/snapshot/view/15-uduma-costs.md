# Uduma costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costs"
[2] B="Overall" | C="Mali (including large piped systems only)" [note] | D="Mali" | E="Burkina Faso" | F="Cote d'Ivoire" | G="Source and notes"
[3] A="Costs covered by GiveWell"
[4] A="Installation costs" | G="This is the cost quoted by Uduma in October 2024 to reach 100% of its expected customers with chlorination by 2028. This includes the costs of purchasing chlorination equipment, installation costs, staff costs, training and travel. It excludes the ongoing costs of operating chlorination systems over time." [note]
    B  =SUM(D4:F4)   <- as written in B4  fmt "$"#,##0
        values: B=3625244
    C:F  entered values: C=505439, D=901429, E=913027, F=1810788  fmt "$"#,##0
[5] A="Monitoring and evaluation costs (10 year program window)" | G="Rough estimate, placeholder only since we haven't received an M&E cost estimate for this work. I assume M&E costs will be sustained over a 10 year period, the same period over which we estimate benefits. This is an arbitrary time period in line with other GiveWell grants where we expect other funders to take over funding a program."
    B  =SUM(D5:F5)   <- as written in B5  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2905285.015
    C:F  =SUM(C53:C62)   <- as written in C5  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=968428.3382, D=968428.3382, E=968428.3382, F=968428.3382
[6] A="Monitoring and evaluation costs (4 year program window)" | G="Rough estimate, placeholder only since we haven't received an M&E cost estimate for this work. This calculation assumes M&E costs are only sustained over the 4 year window when installations take place."
    B  =SUM(D6:F6)   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=975000
    C:F  =SUM(C53:C56)   <- as written in C6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=325000, D=325000, E=325000, F=325000
[7] A="15% of opex costs (10 year program window)" | G="I roughly assume that GiveWell will cover approximately 15% of the operational costs of the program post-installation, in case other sources of revenue (e.g. Uptime performance-based payments) are insufficient to cover this. This is a rough guess."
    B  =SUM(D7:F7)   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2531943.093
    C:F  =SUM(C$42:C$51)*0.15   <- as written in C7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=86047.66367, D=432282.3551, E=178000.0728, F=1921660.665
[8] A="15% of opex costs (4 year program window)" | G="I roughly assume that GiveWell will cover approximately 15% of the operational costs of the program post-installation, in case other sources of revenue (e.g. Uptime performance-based payments) are insufficient to cover this. This is a rough guess."
    B  =SUM(D8:F8)   <- as written in B8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=655342.2
    C:F  =SUM(C42:C45)*0.15   <- as written in C8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=26796.6, D=115934.7, E=49437.3, F=489970.2
[9] A="Total: GiveWell costs (10 year program window)" | G="Calculation. I assume costs will be sustained over a 10 year period, the same period over which we estimate benefits. This is an arbitrary time period in line with other GiveWell grants where we expect other funders to take over funding a program."
    B  =SUM(D9:F9)   <- as written in B9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=9062472.108
    C:F  =SUM(C4, C5, C7)   <- as written in C9  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1559915.002, D=2302139.693, E=2059455.411, F=4700877.003
[10] A="Total: GiveWell costs (4 year program window)" | G="Calculation, assuming costs are only sustained over the 4 year window where installations take place."
    B  =SUM(D10:F10)   <- as written in B10  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5255586.2
    C:F  =SUM(C4, C6, C8)   <- as written in C10  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=857235.6, D=1342363.7, E=1287464.3, F=2625758.2
[11] A="Costs covered by other actors" [note]
[12] A="85% of opex costs (10 year window)" | G="Since we assume GiveWell will cover 15% of ongoing operational costs, we assume other sources of revenue are sufficient to cover the remaining 85%."
    B  =SUM(D12:F12)   <- as written in B12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=14347677.53
    C:F  =SUM(C$42:C$51)*0.85   <- as written in C12  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=487603.4275, D=2449600.012, E=1008667.079, F=10889410.44
[13] A="85% of opex costs (4 year window)" | G="Since we assume GiveWell will cover 15% of ongoing operational costs, we assume other sources of revenue are sufficient to cover the remaining 85%."
    B  =SUM(D13:F13)   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3713605.8
    C:F  =SUM(C$42:C$45)*0.85   <- as written in C13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=151847.4, D=656963.3, E=280144.7, F=2776497.8
[14] A="Totals" [note]
[15] A="Total costs (10 year program window)" | G="Calculation"
    B  =SUM(D15:F15)   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=23410149.64
    C:F  =SUM(C9,C12)   <- as written in C15  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2047518.429, D=4751739.705, E=3068122.49, F=15590287.44
[16] A="Total costs (4 year program window)" | G="Calculation"
    B  =SUM(D16:F16)   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=8969192
    C:F  =SUM(C10,(C13))   <- as written in C16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1009083, D=1999327, E=1567609, F=5402256
[17] A="Cost per person served by the program per year (10 year program window)" | G="Calculation"
    B  =AVERAGE.WEIGHTED(D17:F17, $D$39:$F$39)   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=3.602432792
    C:F  =SUM(C15/C$39)   <- as written in C17  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.105037825, D=3.058631303, E=2.067734289, F=4.504473032
[18] A="GiveWell incurred costs per person served by the program per year (10 year program window)" | G="Calculation"
    B  =AVERAGE.WEIGHTED(D18:F18, $D$39:$F$39)   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.394563777
    C:F  =SUM(C9/C$39)   <- as written in C18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.603736521, D=1.481856534, E=1.387951942, F=1.358215733
[19] A="Leveraged costs per person served by the program per year (10 year program window)" | G="Calculation"
    B  =AVERAGE.WEIGHTED(D19:F19, $D$39:$F$39)   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.207869015
    C:F  =SUM(C12/C$39)   <- as written in C19  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.501301304, D=1.576774769, E=0.6797823465, F=3.146257299
[20] A="Cost per person served by the program per year (4 year program window)" | G="Calculation"
    B  =AVERAGE.WEIGHTED(D20:F20, $D$40:$F$40)   <- Google-only formula recovered from the export wrapper, as in B20; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=5.194913091
    C:F  =SUM(C16/C$40)   <- as written in C20  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=3.272639353, D=4.382190307, E=3.895218818, F=6.224872962
[21] A="GiveWell incurred costs per person served by the program per year (4 year program window)" | G="Calculation"
    B  =AVERAGE.WEIGHTED(D21:F21, $D$40:$F$40)   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=3.04401038
    C:F  =SUM(C10/C$40)   <- as written in C21  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=2.780170669, D=2.94223666, E=3.199110983, F=3.025589906
[22] A="Leveraged costs per person served by the program per year (4 year program window)" | G="Calculation"
    B  =AVERAGE.WEIGHTED(D22:F22, $D$40:$F$40)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.15090271
    C:F  =SUM(C13/C$40)   <- as written in C22  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4924686838, D=1.439953647, E=0.696107835, F=3.199283056
[24] A="Supplementary calculations" | B="Overall" | C="Mali (including large piped systems only)" [note] | D="Mali" | E="Burkina Faso" | F="Cote d'Ivoire" | G="Source and notes"
[25] A="Customer numbers"
[26] A="Number of devices installed" | G="Unpublished source"
    B  =SUM(D26:F26)   <- as written in B26
        values: B=924
    C:F  entered values: C=26, D=190, E=64, F=670
[27] A="Number of people served by 2028" | G="Unpublished source"
    B  =SUM(D27:F27)   <- as written in B27  fmt #,##0
        values: B=885748
    C:F  entered values: C=122748, D=202748, E=200500, F=482500  fmt #,##0
[28] A="Number of people served in 2025" | G="Unpublished source"
    B  =SUM(D28:F28)   <- as written in B28  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=129860
    C,E:F  entered values: C=58628, E=36232, F=28000  fmt #,##0
    D  =SUM(58628, 7000)   <- as written in D28  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=65628
[29] A="Implied number of people served in 2026 (assuming linear growth over time)" | G="Rough calculation. We assume linear growth each year for Uduma's chlorination program for simplicity."
    B  =SUM(D29:F29)   <- as written in B29  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=381822.6667
    C:F  =SUM(C27-C28)/3+C28   <- as written in C29  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=80001.33333, D=111334.6667, E=90988, F=179500
[30] A="Implied number of people served in 2027 (assuming linear growth over time)" | G="Rough calculation. We assume linear growth each year for Uduma's chlorination program for simplicity."
    B  =SUM(D30:F30)   <- as written in B30  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=633785.3333
    C:F  =SUM(C27-C28)/3+C29   <- as written in C30  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=101374.6667, D=157041.3333, E=145744, F=331000
[31] A="Estimated number of people served in 2029" | G="Rough estimate. Assumes population growth in Uduma-served locations of 1.5% - 1.7% a year, varying by country, based on the World Bank's estimates of rural population growth in each country in 2023. We assume no further growth in Uduma's customer numbers from expansion to new areas." [note]
    B  =SUM(D31:F31)   <- as written in B31  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=899640.216
    C:D  =SUM(C27*1.017)   <- as written in C31  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=124834.716, D=206194.716
    E  =SUM(E27*1.016)   <- as written in E31  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=203708
    F  =SUM(F27*1.015)   <- as written in F31  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=489737.5
[32] A="Estimated number of people served in 2030" | G="Rough estimate. Assumes population growth in Uduma-served locations of 1.5% - 1.7% a year, varying by country, based on the World Bank's estimates of rural population growth in each country in 2023. We assume no further growth in Uduma's customer numbers from expansion to new areas." [note]
    B  =SUM(D32:F32)   <- as written in B32  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=913750.9167
    C:D  =SUM(C31*1.017)   <- as written in C32  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=126956.9062, D=209700.0262
    E  =SUM(E31*1.016)   <- as written in E32  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=206967.328
    F  =SUM(F31*1.015)   <- as written in F32  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=497083.5625
[33] A="Estimated number of people served in 2031" | G="Rough estimate. Assumes population growth in Uduma-served locations of 1.5% - 1.7% a year, varying by country, based on the World Bank's estimates of rural population growth in each country in 2023. We assume no further growth in Uduma's customer numbers from expansion to new areas." [note]
    B  =SUM(D33:F33)   <- as written in B33  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=928083.5478
    C:D  =SUM(C32*1.017)   <- as written in C33  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=129115.1736, D=213264.9266
    E  =SUM(E32*1.016)   <- as written in E33  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=210278.8052
    F  =SUM(F32*1.015)   <- as written in F33  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=504539.8159
[34] A="Estimated number of people served in 2032" | G="Rough estimate. Assumes population growth in Uduma-served locations of 1.5% - 1.7% a year, varying by country, based on the World Bank's estimates of rural population growth in each country in 2023. We assume no further growth in Uduma's customer numbers from expansion to new areas." [note]
    B  =SUM(D34:F34)   <- as written in B34  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=942641.6097
    C:D  =SUM(C33*1.017)   <- as written in C34  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=131310.1315, D=216890.4304
    E  =SUM(E33*1.016)   <- as written in E34  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=213643.2661
    F  =SUM(F33*1.015)   <- as written in F34  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=512107.9132
[35] A="Estimated number of people served in 2033" | G="Rough estimate. Assumes population growth in Uduma-served locations of 1.5% - 1.7% a year, varying by country, based on the World Bank's estimates of rural population growth in each country in 2023. We assume no further growth in Uduma's customer numbers from expansion to new areas." [note]
    B  =SUM(D35:F35)   <- as written in B35  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=957428.6579
    C:D  =SUM(C34*1.017)   <- as written in C35  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=133542.4038, D=220577.5677
    E  =SUM(E34*1.016)   <- as written in E35  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=217061.5584
    F  =SUM(F34*1.015)   <- as written in F35  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=519789.5319
[36] A="Estimated number of people served in 2034" | G="Rough estimate. Assumes population growth in Uduma-served locations of 1.5% - 1.7% a year, varying by country, based on the World Bank's estimates of rural population growth in each country in 2023. We assume no further growth in Uduma's customer numbers from expansion to new areas." [note]
    B  =SUM(D36:F36)   <- as written in B36  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=972448.3045
    C:D  =SUM(C35*1.017)   <- as written in C36  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=135812.6246, D=224327.3863
    E  =SUM(E35*1.016)   <- as written in E36  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=220534.5433
    F  =SUM(F35*1.015)   <- as written in F36  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=527586.3749
[37] A="Total number of person-years of ILC coverage over 10 year timespan" | G="Calculation"
    B  =SUM(D37:F37)   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=7645209.253
    C:F  =SUM(C27:C36)   <- as written in C37  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1144323.956, D=1827707.053, E=1745657.501, F=4071844.698
[38] A="Adjustment to account for customer number overreporting" | G="This is a rough adjustment to account for our best guess that Uduma is more likely to overestimate the number of people reached by its water points than underestimate them. One factor informing this estimate is that Uduma's estimate of customers per handpump (400 on average) is significantly higher than Evidence Action's estimates of households served by each of the dispensers in its Dispensers fo…" [note]
    B  entered values: B=-0.15  fmt 0%
[39] A="Total adjusted number of person-years of ILC coverage over 10 year timespan" | G="Calculation"
    B  =SUM(D39:F39)   <- as written in B39  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6498427.865
    C:F  =sum(C37*(1+$B$38))   <- as written in C39  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=972675.3623, D=1553550.995, E=1483808.876, F=3461067.994
[40] A="Total adjusted number of person-years of ILC coverage over 4 year timespan" | G="Calculation"
    B  =SUM(D40:F40)   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1726533.6
    C:F  =SUM(C27:C30)*(1+$B$38)   <- as written in C40  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=308339.2, D=456239.2, E=402444.4, F=867850
[41] A="Opex costs"
[42] A="2025 opex costs" | G="Unpublished source" [note]
    B  =SUM(D42:F42)   <- as written in B42  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=240097
    C,E:F  entered values: C=27931, E=31585, F=149836  fmt "$"#,##0
    D  =SUM(27931, 30745)   <- as written in D42  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=58676
[43] A="2028 opex costs" | G="Unpublished source"
    B  =SUM(D43:F43)   <- as written in B43  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=1944377
    C,E  entered values: C=61391, E=133206  fmt "$"#,##0
    D  =SUM(61391, 266382)   <- as written in D43  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=327773
    F  =SUM(144905, 1338493)   <- as written in F43  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=1483398
[44] A="Implied opex costs in 2026 (assuming linear growth over time)" | G="Rough calculation. We assume linear cost growth each year for Uduma's chlorination program for simplicity."
    B  =SUM(D44:F44)   <- as written in B44  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=808190.3333
    C:F  =SUM(C43-C42)/3+C42   <- as written in C44  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=39084.33333, D=148375, E=65458.66667, F=594356.6667
[45] A="Implied opex costs in 2027 (assuming linear growth over time)" | G="Rough calculation. We assume linear cost growth each year for Uduma's chlorination program for simplicity."
    B  =SUM(D45:F45)   <- as written in B45  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1376283.667
    C:F  =SUM(C43-C42)/3+C44   <- as written in C45  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=50237.66667, D=238074, E=99332.33333, F=1038877.333
[46] A="Estimated opex costs in 2029" | G="Rough estimate. In line with Uduma's estimates, we assume 2% inflation per year." [note]
    B  =SUM(D46:F46)   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1983264.54
    C:F  =SUM(C43*1.02)   <- as written in C46  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=62618.82, D=334328.46, E=135870.12, F=1513065.96
[47] A="Estimated opex costs in 2030" | G="Rough estimate. In line with Uduma's estimates, we assume 2% inflation per year." [note]
    B  =SUM(D47:F47)   <- as written in B47  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2022929.831
    C:F  =(C46*1.02)   <- as written in C47  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=63871.1964, D=341015.0292, E=138587.5224, F=1543327.279
[48] A="Estimated opex costs in 2031" | G="Rough estimate. In line with Uduma's estimates, we assume 2% inflation per year." [note]
    B  =SUM(D48:F48)   <- as written in B48  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2063388.427
    C:F  =C47*1.02   <- as written in C48  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=65148.62033, D=347835.3298, E=141359.2728, F=1574193.825
[49] A="Estimated opex costs in 2032" | G="Rough estimate. In line with Uduma's estimates, we assume 2% inflation per year." [note]
    B  =SUM(D49:F49)   <- as written in B49  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2104656.196
    C:F  =(C48*1.02)   <- as written in C49  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=66451.59273, D=354792.0364, E=144186.4583, F=1605677.701
[50] A="Estimated opex costs in 2033" | G="Rough estimate. In line with Uduma's estimates, we assume 2% inflation per year." [note]
    B  =SUM(D50:F50)   <- as written in B50  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2146749.32
    C:F  =C49*1.02   <- as written in C50  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=67780.62459, D=361887.8771, E=147070.1875, F=1637791.255
[51] A="Estimated opex costs in 2034" | G="Rough estimate. In line with Uduma's estimates, we assume 2% inflation per year." [note]
    B  =SUM(D51:F51)   <- as written in B51  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2189684.306
    C:F  =(C50*1.02)   <- as written in C51  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=69136.23708, D=369125.6346, E=150011.5912, F=1670547.08
[52] A="M&E costs"
[53] A="2025 M&E costs" | G="Rough guess"
    B  =SUM(D53:F53)   <- as written in B53  fmt "$"#,##0
        values: B=180000
    C:F  entered values: C=60000, D=60000, E=60000, F=60000  fmt "$"#,##0
[54] A="2026 M&E costs" | G="Rough guess"
    B  =SUM(D54:F54)   <- as written in B54  fmt "$"#,##0
        values: B=225000
    C:F  entered values: C=75000, D=75000, E=75000, F=75000  fmt "$"#,##0
[55] A="2027 M&E costs" | G="Rough guess"
    B  =SUM(D55:F55)   <- as written in B55  fmt "$"#,##0
        values: B=270000
    C:F  entered values: C=90000, D=90000, E=90000, F=90000  fmt "$"#,##0
[56] A="2028 M&E costs" | G="Rough guess"
    B  =SUM(D56:F56)   <- as written in B56  fmt "$"#,##0
        values: B=300000
    C:F  entered values: C=100000, D=100000, E=100000, F=100000  fmt "$"#,##0
[57] A="2029 M&E costs" | G="Rough guess. Assumes 2% inflation per year"
    B  =SUM(D57:F57)   <- as written in B57  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=306000
    C:F  =SUM(C56*1.02)   <- as written in C57  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=102000, D=102000, E=102000, F=102000
[58] A="2030 M&E costs" | G="Rough guess. Assumes 2% inflation per year"
    B  =SUM(D58:F58)   <- as written in B58  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=312120
    C:F  =SUM(C57*1.02)   <- as written in C58  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=104040, D=104040, E=104040, F=104040
[59] A="2031 M&E costs" | G="Rough guess. Assumes 2% inflation per year"
    B  =SUM(D59:F59)   <- as written in B59  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=318362.4
    C:F  =SUM(C58*1.02)   <- as written in C59  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=106120.8, D=106120.8, E=106120.8, F=106120.8
[60] A="2032 M&E costs" | G="Rough guess. Assumes 2% inflation per year"
    B  =SUM(D60:F60)   <- as written in B60  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=324729.648
    C:F  =SUM(C59*1.02)   <- as written in C60  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=108243.216, D=108243.216, E=108243.216, F=108243.216
[61] A="2033 M&E costs" | G="Rough guess. Assumes 2% inflation per year"
    B  =SUM(D61:F61)   <- as written in B61  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=331224.241
    C:F  =SUM(C60*1.02)   <- as written in C61  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=110408.0803, D=110408.0803, E=110408.0803, F=110408.0803
[62] A="2034 M&E costs" | G="Rough guess. Assumes 2% inflation per year"
    B  =SUM(D62:F62)   <- as written in B62  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=337848.7258
    C:F  =SUM(C61*1.02)   <- as written in C62  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=112616.2419, D=112616.2419, E=112616.2419, F=112616.2419
```
