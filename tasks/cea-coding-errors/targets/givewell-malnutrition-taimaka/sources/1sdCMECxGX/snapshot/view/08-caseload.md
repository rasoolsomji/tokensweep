# Caseload

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Niger caseload calculations"
[3] A="Dakoro" | H="3-years average" | I="5-years average" | J="Sources"
    C:G  entered values: C=2023, D=2024, E=2025, F=2026, G=2027
[4] A="Baseline target population, 6-59 months old, average from 2018-2022" | J="ALIMA, Niger historical and projected malnutrition caseload figures, 2022" [note]
    B  entered values: B=132686  fmt #,##0
[5] A="Growth rate, Niger, 2021" | J="World Bank Data, Population growth (annual %) - Niger"
    B  entered values: B=0.037  fmt 0.00%
[6] A="Growth rate adjustment per year" | J="Calc"
    C  =1+B5   <- as written in C6  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1.037
    D:G  =C6*(1+$B$5)   <- as written in D6  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1.075369, E=1.115157653, F=1.156418486, G=1.19920597
[7] A="Percentage of SAM cases treated by ALIMA that would be treated without ALIMA" | J="ALIMA guesses its work increases SAM caseload by 50% over a 3-year timeline. To calculate the "Percentage of SAM cases treated by ALIMA that would be treated without ALIMA," we divide 1 by 1.5 and add a 10% upward adjustment to account for our subjective guess that counterfactual coverage increases in years 4 and 5." [note]
    I  =1/1.5*1.1   <- as written in I7  fmt 0%
        values: I=0.7333333333
[8] A="Mid-upper arm circumference (MUAC) <125mm or oedema caseload, as a % of the 6-59 months old population, Niger" | J="ALIMA estimates that total malnutrition caseload in Niger of children presenting with mid-upper arm circumference (MUAC) <125mm and/or oedema is equivalent to 33-35% of children aged 6-59 months. We discount this somewhat because we have tested the assumption of 33-35%, and it implies MAM coverage >50%, which is substantially higher than what ALIMA would guess (20-35%)." [note]
    B  entered values: B=0.25  fmt 0%
[9] A="Total MUAC <125mm or oedema cases treated" | J="Calc"
    C:G  =$B$8*$B$4*C6   <- as written in C9  fmt #,##0
        values: C=34398.8455, D=35671.60278, E=36991.45209, F=38360.13581, G=39779.46084
[10] A="SAM cases (defined as MUAC<115mm or oedema) as a % of total cases treated" | J="ALIMA estimates that the ratio of SAM cases (defined as MUAC <115mm or oedema) to all cases of MUAC <125mm or oedema will be approximately 35-37% in the first year of programming, and will decline to 25% given strong MAM coverage (i.e., fewer kids developing SAM because of higher levels of MAM treatment). Based on these estimates, we assume a linear decline in the ratio from 37% in 2022 to 25% in …" [note]
    C,G  entered values: C=0.37, G=0.25  fmt 0%
    D  =$C$10-(($C$10-$G$10)/4)*1   <- as written in D10  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.34
    E  =$C$10-(($C$10-$G$10)/4)*2   <- as written in E10  (pattern 2 of 3 in this row)  fmt 0%
        values: E=0.31
    F  =$C$10-(($C$10-$G$10)/4)*3   <- as written in F10  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.28
[11] A="Total SAM (defined as MUAC<115mm or oedema) cases treated" | J="Calc"
    C:G  =C9*C10   <- as written in C11  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=12727.57284, D=12128.34495, E=11467.35015, F=10740.83803, G=9944.86521
    H  =average(C11:E11)   <- as written in H11  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=12107.75598
    I  =AVERAGE(C11:G11)   <- as written in I11  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=11401.79423
[12] A="Total MAM (defined as MUAC 115 < 125mm or oedema) cases treated" | J="Calc"
    C:G  =C9-C11   <- as written in C12  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=21671.27267, D=23543.25784, E=25524.10194, F=27619.29779, G=29834.59563
    H  =average(C12:E12)   <- as written in H12  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=23579.54415
    I  =AVERAGE(C12:G12)   <- as written in I12  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=25638.50517
[13] A="Percentage of MAM cases treated by ALIMA that would be treated without ALIMA" | J="ALIMA guesses its work increases MAM caseload by 80% over a 3-year timeline. To calculate the "Percentage of SAM cases treated by ALIMA that would be treated without ALIMA," we divide 1 by 1.8 and add a 10% upward adjustment to account for our subjective guess that counterfactual coverage increases in years 4 and 5." [note]
    I  =(1/1.8)*1.1   <- as written in I13  fmt 0%
        values: I=0.6111111111
[16] H="3-years average" | I="5-years average" | J="Sources"
    C:G  entered values: C=2023, D=2024, E=2025, F=2026, G=2027
[17] A="Mirriah"
[18] A="Baseline target population, 6-59 months old, average from 2018-2022" | J="ALIMA, Niger historical and projected malnutrition caseload figures, 2022" [note]
    B  entered values: B=121344  fmt #,##0
[19] A="Growth rate, Niger, 2021" | J="World Bank Data, Population growth (annual %) - Niger"
    B  entered values: B=0.037  fmt 0.00%
[20] A="Growth rate adjustment per year" | J="Calc"
    C  =1+B19   <- as written in C20  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1.037
    D:G  =C20*(1+$B$19)   <- as written in D20  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1.075369, E=1.115157653, F=1.156418486, G=1.19920597
[21] A="Percentage of SAM cases treated by ALIMA that would be treated without ALIMA" | J="ALIMA guesses its work increases SAM caseload by 50% over a 3-year timeline. To calculate the "Percentage of SAM cases treated by ALIMA that would be treated without ALIMA," we divide 1 by 1.5 and add a 10% upward adjustment to account for our subjective guess that counterfactual coverage increases in years 4 and 5." [note]
    I  =1/1.5*1.1   <- as written in I21  fmt 0%
        values: I=0.7333333333
[22] A="MUAC <125mm or oedema cases treated" | J="Calc"
    C:G  =$B$8*C20*$B$18   <- as written in C22  fmt #,##0
        values: C=31458.432, D=32622.39398, E=33829.42256, F=35081.1112, G=36379.11231
[23] A="Total SAM (defined as MUAC<115mm or oedema) cases treated" | J="Calc"
    C:G  =C22*C10   <- as written in C23  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=11639.61984, D=11091.61395, E=10487.12099, F=9822.711135, G=9094.778078
    H  =average(C23:E23)   <- as written in H23  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=11072.78493
    I  =AVERAGE(C23:G23)   <- as written in I23  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=10427.1688
[24] A="Total MAM (defined as MUAC 115 < 125mm or oedema) cases treated" | J="Calc"
    C:G  =C22-C23   <- as written in C24  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=19818.81216, D=21530.78003, E=23342.30157, F=25258.40006, G=27284.33423
    H  =average(C24:E24)   <- as written in H24  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=21563.96459
    I  =AVERAGE(C24:G24)   <- as written in I24  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=23446.92561
[25] A="Percentage of MAM cases treated by ALIMA that would be treated without ALIMA" | J="ALIMA guesses its work increases MAM caseload by 80% over a 3-year timeline. To calculate the "Percentage of SAM cases treated by ALIMA that would be treated without ALIMA," we divide 1 by 1.8 and add a 10% upward adjustment to account for our subjective guess that counterfactual coverage increases in years 4 and 5." [note]
    I  =(1/1.8)*1.1   <- as written in I25  fmt 0%
        values: I=0.6111111111
[29] A="Nigeria, Kaita caseload calculations"
[30] H="3-years average" | I="5-years average" | J="Sources"
    C:G  entered values: C=2023, D=2024, E=2025, F=2026, G=2027
[31] A="SAM (defined as MUAC<115mm or oedema) cases treated, mid-2021 to mid-2022" | J="ALIMA, Nigeria historical and projected malnutrition caseload figures, 2022" [note]
    B  entered values: B=26258  fmt #,##0
[32] A="Baseline target population, 6-59 months old, 2022" | J="ALIMA, Nigeria historical and projected malnutrition caseload figures, 2022" [note]
    B  entered values: B=72072  fmt #,##0
[33] A="Growth rate, Nigeria, 2021" | J="World Bank Data, Population growth (annual %) - Nigeria"
    B  entered values: B=0.025  fmt 0.00%
[34] A="Growth rate adjustment per year" | J="Calc"
    C  =1+B33   <- as written in C34  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=1.025
    D:G  =C34*(1+$B$33)   <- as written in D34  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1.050625, E=1.076890625, F=1.103812891, G=1.131408213
[35] A="SAM coverage with ALIMA, before adjustment for SAM caseload decreasing due to increased MAM coverage" | J="We use ALIMA estimate for coverage in years 1-3. We assume SAM and MAM coverage with ALIMA keeps growing in years 4 and 5, up to a cap of 75%, based on a subjective guess." [note]
    B:E  entered values: B=0.6, C=0.65, D=0.65, E=0.7  fmt 0%
    F  =E35+(E35-D35)   <- as written in F35  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.75
    G  =F35   <- as written in G35  (pattern 2 of 4 in this row)  fmt 0%
        values: G=0.75
    H  =average(C35:E35)   <- as written in H35  (pattern 3 of 4 in this row)  fmt 0%
        values: H=0.6666666667
    I  =average(C35:G35)   <- as written in I35  (pattern 4 of 4 in this row)  fmt 0%
        values: I=0.7
[36] A="SAM coverage without ALIMA" | J="ALIMA guesses 10% of the SAM coverage it's able to achieve in the first 3 years would be achieved without its support. We assume coverage without ALIMA would go up by 5 percentage points per year in years 4 and 5, based on a subjective guess." [note]
    C:E  =C35/10   <- as written in C36  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=0.065, D=0.065, E=0.07
    F:G  =E36+0.05   <- as written in F36  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.12, G=0.17
[37] A="Percentage of SAM cases treated by ALIMA (before adjustment for SAM caseload decreasing due to increased MAM coverage) that would be treated without ALIMA" | J="Calc"
    C:G  =C36/C35   <- as written in C37  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1, D=0.1, E=0.1, F=0.16, G=0.2266666667
    H  =average(C37:E37)   <- as written in H37  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.1
    I  =average(C37:G37)   <- as written in I37  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1373333333
[38] A="MAM coverage with ALIMA, before adjustment for capacity constraints" | J="We use ALIMA estimate for coverage in years 1-3. We assume SAM and MAM coverage with ALIMA keeps growing in years 4 and 5, up to 75%, based on a subjective guess." [note]
    B:E,G  entered values: B=0.5, C=0.5, D=0.55, E=0.55, G=0.65  fmt 0%
    F  =E38+(E38-C38)   <- as written in F38  fmt 0%
        values: F=0.6
[39] A="MAM coverage without ALIMA" | J="ALIMA guesses no MAM cases would be treated in the first 3 years without its support. We believe this to be intuitively unlikely, so we set coverage to 1% for the first 3 years. We assume coverage without ALIMA would increase by 5 percentage points per year in years 4 and 5, based on a subjective guess." [note]
    C:E  entered values: C=0.01, D=0.01, E=0.01  fmt 0%
    F:G  =E39+0.05   <- as written in F39  fmt 0%
        values: F=0.06, G=0.11
[40] A="Percentage of MAM cases treated by ALIMA (after adjustment for capacity constraints) that would be treated without ALIMA" | J="Calc"
    C:G  =C39/C46   <- as written in C40  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.03931882515, D=0.03317391212, E=0.02836100971, F=0.1481687595, G=0.2399106905
    H  =average(C40:E40)   <- as written in H40  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.03361791566
    I  =average(C40:G40)   <- as written in I40  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.0977866394
[41] A="Total SAM cases treated, before adjustment for SAM caseload decreasing due to increased MAM coverage" | J="Calc"
    C:G  =$B$31*C34*(C35/$B$35)   <- as written in C41  fmt #,##0
        values: C=29157.32083, D=29886.25385, E=32989.82637, F=36229.8986, G=37135.64607
[42] A="Total SAM cases treated, after adjustment for SAM caseload decreasing due to increased MAM coverage" | J="Calc. We benchmark on Niger to estimate the effect treating MAM would have on SAM caseload (i.e., fewer kids developing SAM because of higher levels of MAM treatment)."
    C  =C41   <- as written in C42  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=29157.32083
    D:G  =C42*(D11/C11)   <- as written in D42  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=27784.56265, E=26270.30398, F=24605.95311, G=22782.47623
    H  =average(C42:E42)   <- as written in H42  (pattern 3 of 4 in this row)  fmt #,##0
        values: H=27737.39582
    I  =AVERAGE(C42:G42)   <- as written in I42  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=26120.12336
[43] A="Total MAM cases treated, before adjustment for capacity constraints" | J="Calc. We only have historical MAM caseload data from ALIMA for an 8-week period in 2022, which we’d expect is insufficient to make forward-looking projections on the total number of MAM cases we expect ALIMA to treat through 2026. Instead, we calculate these projections based on ALIMA’s target population and our best guess prevalence rate. In order to translate point-in-time prevalence to cases ov…" [note]
    C:G  =$B$32*('Untreated mortality'!$D$156)*(3.6+1)*C34*C38   <- as written in C43  fmt #,##0
        values: C=28544.83632, D=32184.30295, E=32988.91052, F=36887.59995, G=40960.60578
[44] A="Maximum number of malnutrition cases ALIMA could treat given capacity constraints" | J="ALIMA told us it might limit MAM treatment to MUAC <120mm due to capacity constraints. We use ALIMA's upper bound for total MAM cases treated if treatment is limited to MUAC <120mm and assume the same rate of growth in year 4 and 5 as ALIMA projects for year 3." [note]
    C:E  entered values: C=43677, D=45424, E=47419  fmt #,##0
    F:G  =E44/D44*E44   <- as written in F44  fmt #,##0
        values: F=49501.61943, G=51675.70649
[45] A="Total MAM cases treated, after adjustment for capacity constraints" | J="Calc"
    C:G  =if((C44-C42)>C43,C43,(C44-C42))   <- as written in C45  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=14519.67917, D=17639.43735, E=21148.69602, F=24895.66632, G=28893.23026
    H  =average(C45:E45)   <- as written in H45  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=17769.27085
    I  =AVERAGE(C45:G45)   <- as written in I45  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=21419.34182
[46] A="MAM coverage with ALIMA, after adjustment for capacity constraints" | J="Calc. We re-calculate MAM coverage here after factoring in reductions in MAM caseload due to capacity constraints. We divide total MAM cases treated after capacity constraint adjustments by total number of MAM cases. The latter is calculated based on ALIMA’s target population and our best guess prevalence rate. In order to translate point-in-time prevalence to cases over a year, we also incorporat…" [note]
    C:G  =C45/($B$32*('Untreated mortality'!$D$156)*(3.6+1)*C34)   <- as written in C46  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.2543310987, D=0.301441686, E=0.3525967552, F=0.4049436616, G=0.4585039531
    H  =average(C46:E46)   <- as written in H46  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.3027898466
    I  =average(C46:G46)   <- as written in I46  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3543634309
[48] A="Coverage implied by projected ALIMA caseload in Dakoro and Mirriah"
[49] B="MAM" | C="SAM"
[50] A="Annual number of cases treated, average over five-year period"
    B  =I12+I24   <- as written in B50  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=49085.43078
    C  =I11+I23   <- as written in C50  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=21828.96303
[51] A="Out of catchment (OOC) caseload adjustment" [note]
    B:C  entered values: B=0.2, C=0.2  fmt 0%
[52] A="Annual number of cases treated, average over five-year period, adjusted for OOC"
    B:C  =B50*(1-B51)   <- as written in B52  fmt #,##0
        values: B=39268.34463, C=17463.17043
[53] A="Best guess of 2022 prevalence rate"
    B  ='Untreated mortality'!F144   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.079
    C  ='Untreated mortality'!F143   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.028
[54] A="Incidence Correction Factor (ICF)" [note]
    B  =average(6,2.8)   <- as written in B54  (pattern 1 of 2 in this row)
        values: B=4.4
    C  =9-1   <- as written in C54  (pattern 2 of 2 in this row)
        values: C=8
[55] A="Target population, 6-59 months old, 2025" [note]
    B  =B4*E6+B18*E20   <- as written in B55  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=283283.4986
    C  =B55   <- as written in C55  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=283283.4986
[56] A="Implied coverage with ALIMA, average over five-year period"
    B:C  =B52/(B55*B53*(B54+1))   <- as written in B56  fmt 0%
        values: B=0.3249379717, C=0.2446252453
[57] A="Percentage point increase in coverage due to ALIMA, average over five-year period"
    B  =(1-average(I13,I25))*B56   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1263647668
    C  =(1-average(I7,I21))*C56   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.06523339876
[60] A="Percentage point increase in coverage due to ALIMA, average over five-year period, Nigeria"
[61] B="MAM" | C="SAM"
[62] A="Percentage point increase in coverage due to ALIMA, average over five-year period"
    B  =average(C46:G46)*(1-I40)   <- as written in B62  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3197114219
    C  =average(C35:G35)*(1-I37)   <- as written in C62  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6038666667
[64] A="SAM and MAM caseload, GiveWell calculations vs. ALIMA estimates"
[65] A="ALIMA caseload estimates, 2023-2025"
[66] B="MAM (defined as MUAC 115 < 125mm or oedema)" | C="SAM (defined as MUAC<115mm or oedema)"
[67] A="Dakoro and Mirriah" [note]
    B  =average((10039+11663+20384+17144+11058+13856+24088+20786+16290+15079+24435+24119),(9114+8330+18506+12246+12092+8926+21192+14889+15024+11343+22535+17015))+(677+400+700+420+720+440)   <- as written in B67  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=193433.5
    C  =average((14896+12896+11000+14531 +12000+11000), (14682+10377+12961+9000+11480+7500))+(677+400+700+420+720+440)   <- as written in C67  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=74518.5
[68] A="Kaita (assuming capacity constraints for total number of malnutrition cases ALIMA could treat)" [note]
    B  =(AVERAGE(43677+45424+47419,35986+37426+41728)-C68)   <- as written in B68  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=50086.2
    C  =average(21486+22345+25027,21486+22345+25027)*1.1   <- as written in C68  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=75743.8
[70] A="GiveWell calculations as a % of ALIMA estimates" | B="MAM" | C="SAM" | D="GAM"
[71] A="Dakoro and Mirriah"
    B  =sum(H12,H24)*3/B67   <- as written in B71  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.7001399768
    C  =sum(H11,H23)*3/C67   <- as written in C71  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.9332128628
    D  =AVERAGE.WEIGHTED(B71,'Treatment change'!B3,C71,'Treatment change'!B4)   <- Google-only formula recovered from the export wrapper, as in D71; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.7718847826
[72] A="Kaita"
    B  =H45*3/B68   <- as written in B72  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1.064321361
    C  =H42*3/C68   <- as written in C72  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1.098600644
    D  =AVERAGE.WEIGHTED(B72,'Treatment change'!C3,C72,'Treatment change'!C4)   <- Google-only formula recovered from the export wrapper, as in D72; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=1.083155799
```
