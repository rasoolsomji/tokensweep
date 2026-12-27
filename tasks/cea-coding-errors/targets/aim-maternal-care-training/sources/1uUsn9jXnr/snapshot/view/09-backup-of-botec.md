# Backup of BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Initial scale up (23 high burden districts)" | C="Scale up across Uganda" | D="Optimistic - Larger mortality reduction" | E="Pessimistic - Lower births reached, lower mortality effect" | F="Notes"
[2] A="Cost per patient"
[3] A="Annual cost"
    B  =20089571/(36/12)   <- as written in B3  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=6696523.667
    C  =(20089571+77164355+9944604)/(3+5+3)   <- as written in C3  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=9745320.909
    D  =50000000/5   <- as written in D3  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=10000000
    E  entered values: E=10000000  fmt "$"#,##0
[4] A="Annual crude birth rate in Uganda" | F="2019 rate: https://data.worldbank.org/indicator/SP.DYN.CBRT.IN?locations=UG"
    B:E  =37.377/1000   <- as written in B4
        values: B=0.037377, C=0.037377, D=0.037377, E=0.037377
[5] A="Total population Uganda"
    B:E  entered values: B=44270000, C=44270000, D=44270000, E=44270000  fmt #,##0
[6] A="Annual live births, Uganda" | F="Birthing numbers from Save. " For all 146 districts: 1,413,872. For the 23 high burden districts we would plan our initial scale up in: 369,128""
    B:C,E  entered values: B=369128, C=1413872, E=700000  fmt #,##0
    D  =D4*D5   <- as written in D6  fmt #,##0
        values: D=1654679.79
[7] A="Baseline stillbirths rate per births (overall)" | F="Stillbirths are defined as occurring at or beyond 28 weeks of gestational age. “For international comparison, UN IGME stillbirth estimates refer to “late gestation fetal deaths” as deaths occurring at or after 28 weeks of gestation, which is in-line with the International Classification of Diseases.” (A Neglected Tragedy: The global burden of stillbirths, Report of the UN Inter-agency Group for Ch…"
    B:C,E  =17.8/1000   <- as written in B7  (pattern 1 of 2 in this row)
        values: B=0.0178, C=0.0178, E=0.0178
    D  ='M&E'!B2   <- as written in D7  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=#REF!
[8] A="Annual stillbirths covered"
    B:E  =(B6/(1-B7))-B6   <- as written in B8  fmt #,##0
        values: B=6689.552433, C=25623.0112, D=#REF!, E=12685.80737
[9] A="Fresh stillbirth as percent of all stillbirths" | F="Intrapartum share of stillbirths in sub-saharan Africa: 49% (see Figure 5). (A Neglected Tragedy: The global burden of stillbirths, Report of the UN Inter-agency Group for Child Mortality Estimation, 2020, 18), M&E figures provided by Save indicate a very high baseline fresh stillbirth rate."
    B:C,E  =0.49   <- as written in B9
        values: B=0.49, C=0.49, E=0.49
    D  entered values: D=1
[10] A="Annual fresh stillbirths covered"
    B:E  =B9*B8   <- as written in B10  fmt #,##0
        values: B=3277.880692, C=12555.27549, D=#REF!, E=6216.045612
[11] A="Cost per fresh stillbirth or newborn targeted"
    B:E  =B3/sum(B6,B10)   <- as written in B11  fmt "$"#,##0
        values: B=17.98178819, C=6.831978802, D=#REF!, E=14.1599728
[13] A="Number of pregnancies that result in live birth or fresh stillbirth in cohort" | F="Arbitrary"
    B:E  entered values: B=100000, C=100000, D=100000, E=100000  fmt #,##0
[14] A="Percentage of deliveries that happen in facility" | F="Based on endline M&E"
    B:E  entered values: B=1, C=1, D=0.75, E=0.75  fmt 0%
[15] A="Deliveries in facilities"
    B:E  =B13*B14   <- as written in B15  fmt #,##0
        values: B=100000, C=100000, D=75000, E=75000
[16] A="Deliveries outside facility"
    B:E  =B13*(1-B14)   <- as written in B16  fmt #,##0
        values: B=0, C=0, D=25000, E=25000
[17] A="Cost to cover cohort"
    B:E  =B11*B13   <- as written in B17  fmt "$"#,##0
        values: B=1798178.819, C=683197.8802, D=#REF!, E=1415997.28
[19] A="Early neonatal mortality reduction"
[20] A="Baseline neonatal mortality rate (NMR) per 1000" | F="https://data.unicef.org/resources/data_explorer/unicef_f/?ag=UNICEF&df=GLOBAL_DATAFLOW&ver=1.0&dq=UGA.CME_MRM0.&startPeriod=1970&endPeriod=2021"
    B:E  entered values: B=19.234, C=19.234, D=19.234, E=19.234  fmt #,##0.0
[21] A="Ratio of baseline NMR among facility births to NMR among home births" | F="Guess"
    B:E  entered values: B=0.6, C=0.6, D=0.6, E=0.6  fmt #,##0.0
[22] A="Percentage of all births in Uganda that happen in facilities"
    B:E  entered values: B=0.734, C=0.734, D=0.734, E=0.734  fmt 0.00%
[23] A="Baseline NMR per 1000 facility births"
    B:E  =B20*B21/(B21*B22+(1-B22))   <- as written in B23  fmt #,##0.00
        values: B=16.33691959, C=16.33691959, D=16.33691959, E=16.33691959
[25] A="Relative risk effect size on pre-discharge mortality rate" | F="Weighted average effect size from 3 randomized trials - Ghana, Mexico and Guatemala Evidence review spreadsheet"
    B:C  entered values: B=0.49, C=0.49
    D  =0.335   <- as written in D25  (pattern 1 of 2 in this row)
        values: D=0.335
    E  =average(0.75,0.85)   <- as written in E25  (pattern 2 of 2 in this row)
        values: E=0.8
[26] A="% mortality reduction"
    B:E  =1-B25   <- as written in B26  fmt 0%
        values: B=0.51, C=0.51, D=0.665, E=0.2
[27] A="IV adjustment" | F="See IV/EV adjustments in Evidence Review spreadsheet"
    B:E  entered values: B=0.75, C=0.75, D=0.9, E=0.75
[28] A="EV adjustment" | F="See IV/EV adjustments in Evidence Review spreadsheet"
    B:E  entered values: B=0.68, C=0.68, D=0.9, E=0.68
[29] A="Adjusted pre-discharge mortality averted"
    B:E  =B26*B27*B28   <- as written in B29  fmt 0.0%
        values: B=0.2601, C=0.2601, D=0.53865, E=0.102
[30] A="% of neonatal deaths that occur that are early" | F="Assumption: 24-hour reduction applies proportionally to early neonatal deaths - Early neonatal mortality: Uganda 2019 33,674.57, neonatal Uganda 2019 40,778.17 http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/c554293ad2c41b63cba8e5f27df89f37"
    B:E  =(33674.57/40778.17)   <- as written in B30  fmt 0.0%
        values: B=0.8257989508, C=0.8257989508, D=0.8257989508, E=0.8257989508
[31] A="% neonatal mortality reduction, adjusted"
    B:E  =B29*B30   <- as written in B31  fmt 0.0%
        values: B=0.2147903071, C=0.2147903071, D=0.4448166048, E=0.08423149298
[32] A="Early neonatal deaths averted in cohort"
    B:E  =B15*(B23/1000)*B31   <- as written in B32  fmt 0.0
        values: B=350.9011976, C=350.9011976, D=545.019983, E=103.2062346
[33] A="Moral weight for neonatal death"
    B:E  entered values: B=83.6, C=83.6, D=83.6, E=83.6
[34] A="Value from early neonatal deaths averted in cohort"
    B:E  =B32*B33   <- as written in B34  fmt #,##0.0
        values: B=29335.34012, C=29335.34012, D=45563.67058, E=8628.041212
[36] A="Fresh stillbirths reduction"
[37] A="Relative risk effect size on fresh stillbirths" | F="Effect size from 1 RCT. See Evidence review spreadsheet"
    B:E  entered values: B=0.56, C=0.56, D=0.56, E=0.56
[38] A="% mortality reduction" | F="Average effect (months 1-6 and 7-12) from Gomez et al."
    B:E  =1-B37   <- as written in B38  fmt 0%
        values: B=0.44, C=0.44, D=0.44, E=0.44
[39] A="Plausibility check - reductions in fresh stillbirths from Save the Children's M&E"
    B:E  =('M&E'!$B2-'M&E'!$D2)/'M&E'!$B2   <- as written in B39
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
[40] A="IV adjustment" | F="See IV/EV adjustments in Evidence Review spreadsheet"
    B:E  entered values: B=0.75, C=0.75, D=0.9, E=0.75
[41] A="EV adjustment" | F="See IV/EV adjustments in Evidence Review spreadsheet"
    B:E  entered values: B=0.68, C=0.68, D=0.68, E=0.68
[42] A="% mortality reduction, adjusted"
    B:E  =product(B38,B40:B41)   <- as written in B42  fmt 0.0%
        values: B=0.2244, C=0.2244, D=0.26928, E=0.2244
[43] A="Stillbirths averted in cohort"
    B:E  =B15*(B7*B9)*B42   <- as written in B43  fmt 0
        values: B=195.72168, C=195.72168, D=#REF!, E=146.79126
[44] A="Moral weight for stillbirth" | F="Fresh stillbirth - very similar to neonate"
    B:E  entered values: B=83, C=83, D=83, E=83
[45] A="Value from stillbirths averted in cohort"
    B:E  =B43*B44   <- as written in B45  fmt #,##0
        values: B=16244.89944, C=16244.89944, D=#REF!, E=12183.67458
[47] A="Maternal mortality reduction"
[48] A="Maternal mortality ratio per 100,000 live births"
    B:E  entered values: B=375, C=375, D=375, E=375
[49] A="% maternal mortality reduction" | F="Using effect size from Cochrane review of community-based packages of maternal/neonatal care for now; may be different for facility-based care."
    B:E  entered values: B=0.2, C=0.2, D=0.2, E=0.2  fmt 0%
[50] A="IV adjustment"
    B:E  entered values: B=0.75, C=0.75, D=0.75, E=0.75
[51] A="EV adjustment"
    B:E  entered values: B=0.68, C=0.68, D=0.68, E=0.68
[52] A="% maternal mortality reduction, adjusted"
    B:E  =B49*B50*B51   <- as written in B52  fmt 0.00%
        values: B=0.102, C=0.102, D=0.102, E=0.102
[53] A="Maternal deaths averted in cohort"
    B:E  =B15*(B48/100000)*B52   <- as written in B53  fmt #,##0
        values: B=38.25, C=38.25, D=28.6875, E=28.6875
[54] A="Moral weight for maternal death" | F="Maternal death moral weight"
    B:E  entered values: B=125, C=125, D=125, E=125
[55] A="Value from maternal deaths averted in cohort"
    B:E  =B53*B54   <- as written in B55  fmt #,##0
        values: B=4781.25, C=4781.25, D=3585.9375, E=3585.9375
[57] A="Excluded effects"
[58] A="Child disability and developmental effects" | F="This section based on PLA - to be updated"
    B:E  entered values: B=0.1, C=0.1, D=0.1, E=0.1  fmt 0%
[59] A="Infant morbidity"
    B:E  entered values: B=0.03, C=0.03, D=0.03, E=0.03  fmt 0%
[60] A="Maternal morbidity"
    B:E  entered values: B=0.03, C=0.03, D=0.03, E=0.03  fmt 0%
[61] A="Cost savings from treatment averted"
    B:E  entered values: B=0.06, C=0.06, D=0.06, E=0.06  fmt 0%
[63] A="Downside adjustments"
    B:E  entered values: B=-0.11, C=-0.11, D=-0.11, E=-0.11  fmt 0%
[65] A="Total adjustment for excluded effects and downside adjustment"
    B:E  =(1+sum(B58:B61)+B63)   <- as written in B65  fmt 0%
        values: B=1.11, C=1.11, D=1.11, E=1.11
[67] A="Impact"
[68] A="Total stillbirths averted"
    B:E  =B43   <- as written in B68  fmt 0.0
        values: B=195.72168, C=195.72168, D=#REF!, E=146.79126
[69] A="Total neonatal deaths averted"
    B:E  =B32   <- as written in B69  fmt 0.0
        values: B=350.9011976, C=350.9011976, D=545.019983, E=103.2062346
[70] A="Total maternal deaths averted"
    B:E  =B53   <- as written in B70  fmt #,##0
        values: B=38.25, C=38.25, D=28.6875, E=28.6875
[71] A="Cost per death averted (stillbirths + neonatal deaths)"
    B:E  =B17/(B68+B69+B70)   <- as written in B71  fmt "$"#,##0
        values: B=3074.478041, C=1168.113459, D=#REF!, E=5080.995776
[73] A="Leverage/funging"
[74] A="Cost to government" | F="Guess"
    B:E  =B3*0.4   <- as written in B74  fmt "$"#,##0
        values: B=2678609.467, C=3898128.364, D=4000000, E=4000000
[75] A="Government spending per cohort"
    B:E  =(B74/B3)*B17   <- as written in B75  fmt "$"#,##0
        values: B=719271.5275, C=273279.1521, D=#REF!, E=566398.9122
[76] A="Counterfactual value of spending to government" | F="Counterfactual value of government healthcare spending https://docs.google.com/spreadsheets/d/1bmmBhyVDeUJPKc6PRj1WztoCu_717yZYwbaB7RUo-2g/edit#gid=1158468609&range=B16"
    B:E  entered values: B=0.005639073842, C=0.005639073842, D=0.005639073842, E=0.005639073842  fmt 0.000
[77] A="Total counterfactual value of government spending"
    B:E  =B75*B76   <- as written in B77  fmt #,##0
        values: B=4056.025256, C=1541.041318, D=#REF!, E=3193.96529
[79] A="Total value per cohort"
    B:E  =(B34+B45+B55)*B65   <- as written in B79  fmt #,##0
        values: B=55901.25341, C=55901.25341, D=#REF!, E=27081.39515
[80] A="Total cost per cohort (with government spending)"
    B:E  =B75+B17   <- as written in B80  fmt "$"#,##0
        values: B=2517450.346, C=956477.0323, D=#REF!, E=1982396.193
[81] A="Units of value per dollar, before L/F"
    B:E  =B79/B80   <- as written in B81  fmt "$"#,##0.0000
        values: B=0.02220550387, C=0.05844495113, D=#REF!, E=0.01366093985
[82] A="Total value after accounting for counterfactual value of government"
    B:E  =B79-B77   <- as written in B82  fmt #,##0
        values: B=51845.22816, C=54360.21209, D=#REF!, E=23887.42986
[83] A="Units of value per dollar spent by Save"
    B:E  =B82/B17   <- as written in B83  fmt #,##0.000
        values: B=0.02883207588, C=0.07956730205, D=#REF!, E=0.01686968626
[85] A="x cash"
    B:E  =B83/0.00335   <- as written in B85  fmt 0.00
        values: B=8.606589816, C=23.75143345, D=#REF!, E=5.035727241
[87] A="Rough percentage of value coming from:"
[88] A="Reduction in neonatal deaths"
    B  =B34/(B34+B45+B55)   <- as written in B88  fmt 0.00%
        values: B=0.5824954817
[89] A="Reduction in stillbirths"
    B  =B45/(B34+B45+B55)   <- as written in B89  fmt 0.00%
        values: B=0.3225659047
[90] A="Reduction in maternal deaths"
    B  =B55/(B34+B45+B55)   <- as written in B90  fmt 0.00%
        values: B=0.09493861364
```
