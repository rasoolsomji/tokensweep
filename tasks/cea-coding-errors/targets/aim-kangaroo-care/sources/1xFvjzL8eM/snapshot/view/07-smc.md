# SMC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="SMC Sheet" | B="Ajeya" | C="Andrew" | D="Chelsea" | E="Chris" | F="Elie" | G="Isabel" | H="Josh" | I="Natalie" | J="Rebecca" | K="Sophie" | L="Holden" | M="Tim" | N="Anyone"
[2] A="Total cost for all of ACCESS-SMC in 2015" [note]
    B:N  entered values: B=19441346.43, C=19441346.43, D=19441346.43, E=19441346.43, F=19441346.43, G=19441346.43, H=19441346.43, I=19441346.43, J=19441346.43, K=19441346.43, L=19441346.43, M=19441346.43, N=19441346.43  fmt "$"#,##0
[3] A="Total ACCESS-SMC target population in 2015"
    B:N  entered values: B=3423337, C=3423337, D=3423337, E=3423337, F=3423337, G=3423337, H=3423337, I=3423337, J=3423337, K=3423337, L=3423337, M=3423337, N=3423337  fmt #,##0
[4] A="Coverage rate: % of targeted children who received at least 1 cycle of treatment (in 2015)" [note]
    B:N  entered values: B=0.8695, C=0.8695, D=0.8695, E=0.8695, F=0.8695, G=0.8695, H=0.8695, I=0.8695, J=0.8695, K=0.8695, L=0.8695, M=0.8695, N=0.8695  fmt 0.00%
[5] A="Coverage rate: % of targeted children who received at least 2 cycles of treatment (in 2015)"
    B:N  =(B4+B6)/2   <- as written in B5  fmt 0.00%
        values: B=0.76415, C=0.76415, D=0.76415, E=0.76415, F=0.76415, G=0.76415, H=0.76415, I=0.76415, J=0.76415, K=0.76415, L=0.76415, M=0.76415, N=0.76415
[6] A="Coverage rate: % of targeted children who received at least 3 cycles of treatment (in 2015)"
    B:N  entered values: B=0.6588, C=0.6588, D=0.6588, E=0.6588, F=0.6588, G=0.6588, H=0.6588, I=0.6588, J=0.6588, K=0.6588, L=0.6588, M=0.6588, N=0.6588  fmt 0.00%
[7] A="Coverage rate: % of targeted children who received all 4 cycles of treatment (in 2015)"
    B:N  entered values: B=0.4628, C=0.4628, D=0.4628, E=0.4628, F=0.4628, G=0.4628, H=0.4628, I=0.4628, J=0.4628, K=0.4628, L=0.4628, M=0.4628, N=0.4628  fmt 0.00%
[8] A="% of kids who got exactly 1 round"
    B:N  =B4-B5   <- as written in B8  fmt 0.00%
        values: B=0.10535, C=0.10535, D=0.10535, E=0.10535, F=0.10535, G=0.10535, H=0.10535, I=0.10535, J=0.10535, K=0.10535, L=0.10535, M=0.10535, N=0.10535
[9] A="% of kids who got exactly 2 rounds"
    B:N  =B5-B6   <- as written in B9  fmt 0.00%
        values: B=0.10535, C=0.10535, D=0.10535, E=0.10535, F=0.10535, G=0.10535, H=0.10535, I=0.10535, J=0.10535, K=0.10535, L=0.10535, M=0.10535, N=0.10535
[10] A="% of kids who got exactly 3 rounds"
    B:N  =B6-B7   <- as written in B10  fmt 0.00%
        values: B=0.196, C=0.196, D=0.196, E=0.196, F=0.196, G=0.196, H=0.196, I=0.196, J=0.196, K=0.196, L=0.196, M=0.196, N=0.196
[11] A="% of kids who got all 4 rounds"
    B:N  =B7   <- as written in B11  fmt 0.00%
        values: B=0.4628, C=0.4628, D=0.4628, E=0.4628, F=0.4628, G=0.4628, H=0.4628, I=0.4628, J=0.4628, K=0.4628, L=0.4628, M=0.4628, N=0.4628
[12] A="Adjustment to get from coverage survey figures to actual coverage"
    B:N  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1  fmt 0.00%
[13] A="Overall adjustment for lack of adherence to treatment regimen" [note]
    B:N  entered values: B=0.88, C=0.88, D=0.88, E=0.88, F=0.88, G=0.88, H=0.88, I=0.88, J=0.88, K=0.88, L=0.88, M=0.88, N=0.88  fmt 0%
[15] A="Total person-months of coverage"
    B:N  =B3*(1*B8+2*B9+3*B10+4*B11)*B12*B13   <- as written in B15  fmt 0
        values: B=8300291.357, C=8300291.357, D=8300291.357, E=8300291.357, F=8300291.357, G=8300291.357, H=8300291.357, I=8300291.357, J=8300291.357, K=8300291.357, L=8300291.357, M=8300291.357, N=8300291.357
[16] A="Equivalent 4-cycles of person-months of coverage"
    B:N  =B15/4   <- as written in B16  fmt 0
        values: B=2075072.839, C=2075072.839, D=2075072.839, E=2075072.839, F=2075072.839, G=2075072.839, H=2075072.839, I=2075072.839, J=2075072.839, K=2075072.839, L=2075072.839, M=2075072.839, N=2075072.839
[17] A="Sanity check: Effective coverage rate for 4-cycles of person-months of coverage"
    B:N  =B16/B3   <- as written in B17  fmt 0%
        values: B=0.606155, C=0.606155, D=0.606155, E=0.606155, F=0.606155, G=0.606155, H=0.606155, I=0.606155, J=0.606155, K=0.606155, L=0.606155, M=0.606155, N=0.606155
[19] A="Cost per equivalent child treated with 4 cycles"
    B:N  =B2/B16   <- as written in B19  fmt "$"#,##0
        values: B=9.368994699, C=9.368994699, D=9.368994699, E=9.368994699, F=9.368994699, G=9.368994699, H=9.368994699, I=9.368994699, J=9.368994699, K=9.368994699, L=9.368994699, M=9.368994699, N=9.368994699
[20] A="Sanity check: Cost per child targeted (i.e., cost for 4 treatments per child if coverage and adherence were 100%)"
    B:N  =B2/B3   <- as written in B20  fmt "$"#,##0
        values: B=5.679062982, C=5.679062982, D=5.679062982, E=5.679062982, F=5.679062982, G=5.679062982, H=5.679062982, I=5.679062982, J=5.679062982, K=5.679062982, L=5.679062982, M=5.679062982, N=5.679062982
[21] A="Sanity check: overall adjustment on cost per child targeted"
    B:N  =B19/B20   <- as written in B21  fmt 0%
        values: B=1.649743053, C=1.649743053, D=1.649743053, E=1.649743053, F=1.649743053, G=1.649743053, H=1.649743053, I=1.649743053, J=1.649743053, K=1.649743053, L=1.649743053, M=1.649743053, N=1.649743053
[23] A="Hypothetical cohort"
    B:N  entered values: B=1000, C=1000, D=1000, E=1000, F=1000, G=1000, H=1000, I=1000, J=1000, K=1000, L=1000, M=1000, N=1000
[24] A="Cost to cover hypothetical cohort with 4 cycles each"
    B:N  =B23*B19   <- as written in B24  fmt "$"#,##0
        values: B=9368.994699, C=9368.994699, D=9368.994699, E=9368.994699, F=9368.994699, G=9368.994699, H=9368.994699, I=9368.994699, J=9368.994699, K=9368.994699, L=9368.994699, M=9368.994699, N=9368.994699
[26] A="2015 3- to 59-month old all-cause deaths expected in cohort, in absence of SMC" [note]
    B:N  entered values: B=15.36, C=15.36, D=15.36, E=15.36, F=15.36, G=15.36, H=15.36, I=15.36, J=15.36, K=15.36, L=15.36, M=15.36, N=15.36
[27] A="If malaria were eliminated, the fraction of all-cause mortality that would be averted in 3- to 59-month olds in ACCESS-SMC countries"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A27,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B27  fmt 0%
        values: B=0.43, C=0.52, D=0.4, E=0.4, F=0.4, G=0.4, H=0.4, I=0.4, J=0.4, K=0.4, L=0.52, M=0.4, N=
[28] A="2015 3- to 59-month old malaria mortality rate (i.e., expected deaths in the specified cohort, in absence of SMC)"
    B:N  =B26*B27   <- as written in B28  fmt 0.0
        values: B=6.6048, C=7.9872, D=6.144, E=6.144, F=6.144, G=6.144, H=6.144, I=6.144, J=6.144, K=6.144, L=7.9872, M=6.144, N=0
[29] A="Fraction of annual malaria burden occurring in SMC period" [note]
    B:N  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7  fmt 0%
[30] A="2015 3- to 59-month old malaria deaths during malaria season (in the cohort)"
    B:N  =B28*B29   <- as written in B30  fmt 0.0
        values: B=4.62336, C=5.59104, D=4.3008, E=4.3008, F=4.3008, G=4.3008, H=4.3008, I=4.3008, J=4.3008, K=4.3008, L=5.59104, M=4.3008, N=0
[32] A="Relative risk for malaria outcome, intention to treat effect"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A32,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B32
        values: B=0.29, C=0.29, D=0.29, E=0.29, F=0.29, G=0.29, H=0.29, I=0.29, J=0.29, K=0.29, L=0.29, M=0.29, N=
[33] A="Ratio of the reduction in malaria mortality to the reduction in malaria incidence"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A33,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B33  fmt 0%
        values: B=1, C=0.8, D=0.8, E=0.8, F=1, G=1, H=1, I=1, J=0.9, K=0.8666666667, L=0.75, M=1, N=
[35] A="Replicability adjustment — SMC"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A35,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B35  fmt 0%
        values: B=0.9, C=0.9, D=0.9, E=0.7, F=0.9, G=0.9, H=0.9, I=0.85, J=0.85, K=0.9, L=0.8, M=0.8, N=
[36] A="External validity adjustment — SMC"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A36,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B36  fmt 0%
        values: B=0.9, C=0.9, D=1, E=0.7, F=1, G=0.9, H=0.9, I=0.85, J=0.85, K=0.9, L=0.8, M=0.85, N=
[37] A="Alternate funders adjustment — SMC"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A37,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B37  fmt 0%
        values: B=0.78, C=0.95, D=0.95, E=0.95, F=0.9, G=0.9, H=0.9, I=0.95, J=0.95, K=0.9, L=0.78, M=0.78, N=
[39] A="Deaths averted in hypothetical cohort (including replicability, external validity, and alternate funders adjustments)"
    B:N  =B30*(1-B32)*B33*B35*B36*B37   <- as written in B39  fmt 0.00
        values: B=2.073937582, C=2.443709399, D=2.088640512, E=1.137148723, F=2.47339008, G=2.226051072, H=2.226051072, I=2.095892736, J=1.886303462, K=1.929244262, L=1.486232617, M=1.619612467, N=0
[41] A="Cost per 3- to 59-month old death averted"
    B:N  =B24/B39   <- as written in B41  fmt "$"#,##0
        values: B=4517.491163, C=3833.923421, D=4485.690403, E=8239.023188, F=3787.91634, G=4208.795933, H=4208.795933, I=4470.168983, J=4966.854425, K=4856.303, L=6303.854856, M=5784.713868, N=#DIV/0!
[43] A="Value assigned to averting the death of a 3- to 59-month old child— SMC"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A43,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B43  fmt 0
        values: B=36.52783105, C=36.52783105, D=36.52783105, E=36.52783105, F=36.52783105, G=36.52783105, H=36.52783105, I=36.52783105, J=36.52783105, K=36.52783105, L=36.52783105, M=36.52783105, N=
[44] A="Units of value from under 5 deaths averted for each dollar donated"
    B:N  =B43/B41   <- as written in B44  fmt #,##0.0000
        values: B=0.008085866632, C=0.009527532776, D=0.008143190407, E=0.004433514777, F=0.009643251797, G=0.008678926618, H=0.008678926618, I=0.008171465373, J=0.007354318836, K=0.007521736402, L=0.005794522858, M=0.00631454414, N=#DIV/0!
[46] A="Value of development benefits from 4-months of SMC coverage relative to a year of deworming in Baird"
    B:N  =index(Parameters!$A$1:$AAS$87,match($A46,Parameters!$A$1:$A$87,0),match(B$1,Parameters!$A$1:$AAS$1,0))   <- as written in B46  fmt 0%
        values: B=0.04166666667, C=0.1666666667, D=0.4166666667, E=0.05, F=0.2, G=0.08333333333, H=0.06666666667, I=0.2, J=0.05, K=0.05, L=0.5, M=0.05, N=
[47] A="Adjusted long term benefits per year of deworming in terms of ln(consumption) — before adjusting for alternate funders"
    B:N  =index(Deworming!$A$1:$ZW$108,match($A47,Deworming!$A$1:$A$108,0),match(B$1,Deworming!$A$1:$ZW$1,0))   <- as written in B47  fmt #,##0.00
        values: B=0.1692660903, C=0.08715736819, D=0.159711807, E=0.1805443079, F=0.1552399765, G=0.2423264081, H=0.08824370188, I=0.1081752851, J=0.08307267381, K=0.01853213175, L=0.2081423205, M=0.2026798695, N=#DIV/0!
[48] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:N  =index('Moral weights'!$A$1:$ZY$88,match($A48,'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY1,0))   <- as written in B48  fmt #,##0.00
        values: B=0.5770780164, C=0.5770780164, D=0.5770780164, E=0.5770780164, F=0.5770780164, G=0.5770780164, H=0.5770780164, I=0.5770780164, J=0.5770780164, K=0.5770780164, L=0.5770780164, M=0.5770780164, N=
[49] A="Units of value from developmental benefits per dollar donated"
    B:N  =(B37*B47*B46*B48)/B19   <- as written in B49  fmt #,##0.0000
        values: B=0.0003388401467, C=0.0008499981877, D=0.003893954962, E=0.0005282249946, F=0.001721145598, G=0.001119447022, H=0.0003261193036, I=0.001265969337, J=0.0002430487186, K=5.136643554e-05, L=0.004999960071, M=0.0004868741984, N=#DIV/0!
[51] A="Total units of value per $10,000 donated"
    B:N  =iferror(if(B49+B44>0,(B49+B44)*10000,"n/a"), "n/a")   <- as written in B51  fmt #,##0.00
        values: B=84.24706779, C=103.7753096, D=120.3714537, E=49.61739772, F=113.643974, G=97.9837364, H=90.05045921, I=94.3743471, J=75.97367555, K=75.73102838, L=107.9448293, M=68.01418338, N=n/a
[53] A="Outcome metric (select below)"
[54] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
    B:N  =iferror((index('Moral weights'!$A$1:$ZY$88,match(CONCATENATE("Value assigned to ",mid($A54, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(B$1,'Moral weights'!$A$1:$ZY$1,0))/B51)*10000," ")   <- as written in B54  fmt "$"#,##0
        values: B=4335.798505, C=3519.896128, D=3034.5925, E=7361.899804, F=3214.233873, G=3727.948371, H=4056.373657, I=3870.525432, J=4807.958914, K=4823.363929, L=3383.935228, M=5370.619661, N=
[56] A="Contribution of each outcome to overall cost-effectiveness"
[57] A="Percent of SMC's cost-effectiveness coming from development effects"
    B:N  =iferror(B49/(B49+B44), " ")   <- as written in B57  fmt 0%
        values: B=0.04021981484, C=0.08190755495, D=0.3234948854, E=0.1064596329, F=0.1514506698, G=0.1142482481, H=0.03621517385, I=0.1341433743, J=0.03199117548, K=0.006782746338, L=0.4631958848, M=0.07158421585, N=
[58] A="Percent of SMC's cost-effectiveness coming from mortality reduction"
    B:N  =iferror(B44/(B44+B49), " ")   <- as written in B58  fmt 0%
        values: B=0.9597801852, C=0.918092445, D=0.6765051146, E=0.8935403671, F=0.8485493302, G=0.8857517519, H=0.9637848262, I=0.8658566257, J=0.9680088245, K=0.9932172537, L=0.5368041152, M=0.9284157841, N=
```
