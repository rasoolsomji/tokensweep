# Effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effects"
[2] A="Estimate" | B="Description" | C="Source" | D="Unit" | E="Average / Overall"
    F:O  =Reach!F2   <- as written in F2
        values: F=Ghana, G=Nigeria, H=Pakistan, I=Ethiopia, J=India, K=Chad, L=Guinea-Bissau, M=Sierra Leone, N=Angola, O=Côte d'Ivoire
[3] A="TOTALS"
[4] B="= Impact per year * reach per year" | C="Calculation"
    A  ="Total net "&'Assumptions & Guidance'!B32&" per year"   <- as written in A4  (pattern 1 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: A=Total net DALY per year
    D  ='Assumptions & Guidance'!B32   <- as written in D4  (pattern 2 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: D=DALY
    F:O  =F5*Reach!F4*(1-'Tractability & Counterfactuals'!F10)   <- as written in F4  (pattern 3 of 3 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=39412.07318, G=159137.8963, H=234199.0321, I=123251.4633, J=255900.1052, K=20142.29829, L=3422.264751, M=15339.58759, N=52454.45187, O=60288.22694
    E  EMPTY (no value, no formula)
[5] B="= Sum off all Benefits - Disbenefits" | C="Calculation"
    A  ="Total net "&'Assumptions & Guidance'!B32&" per "&'Assumptions & Guidance'!B31   <- as written in A5  (pattern 1 of 3 in this row)
        values: A=Total net DALY per Person
    D  ='Assumptions & Guidance'!B32   <- as written in D5  (pattern 2 of 3 in this row)
        values: D=DALY
    F:O  =F42   <- as written in F5  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: F=0.09611348721, G=0.1389254433, H=0.1351122946, I=0.1268630282, J=0.06121325968, K=0.1525710799, L=0.1495698402, M=0.1222052206, N=0.1084699777, O=0.1230899575
    E  EMPTY (no value, no formula)
[7] A="MORTALITY EFFECTS"
[8] A="Neonatal mortality (first week of life)"
[9] A="DALYs averted per neonatal deaths per 1 birth due to intervention" | C="Calculation"
    F:O  =F18*'Assumptions & Guidance'!$B$52   <- as written in F9  fmt 0.0000
        values: F=0.07006172087, G=0.1112504664, H=0.1241138969, I=0.09036921186, J=0.05709157355, K=0.1036199108, L=0.1078114967, M=0.0965657069, N=0.08454081141, O=0.09311436409
[10] A="Neonatal mortality rates (NMR)" | C="OWID" | D="Percent"
    F:O  =INDEX('Data - Neonatal Mortality'!$D:$D,MATCH(1,('Data - Neonatal Mortality'!$A:$A=F2)*('Data - Neonatal Mortality'!$C:$C=MAXIFS('Data - Neonatal Mortality'!$C:$C,'Data - Neonatal Mortality'!$A:$A,F2)),0))/100   <- as written in F10  fmt 0.0%
        values: F=0.021222675, G=0.033699322, H=0.037595835, I=0.027374098, J=0.017293836, K=0.03138792, L=0.03265761, M=0.029251103, N=0.025608594, O=0.028205643
[11] A="Discount for the NMR expected in the subset of general population that has facility birth" | B="Expecting that NMR is 30% better in groups that attend health care facilities" | C="Naive Estimate" | D="Percent"
    E  entered values: E=-0.3  fmt 0%
[12] A="Discounted NMR rate in the subset of general population that has facility birth" | C="Calculation"
    F:O  =F10*(1+$E$11)   <- as written in F12  fmt 0.0%
        values: F=0.0148558725, G=0.0235895254, H=0.0263170845, I=0.0191618686, J=0.0121056852, K=0.021971544, L=0.022860327, M=0.0204757721, N=0.0179260158, O=0.0197439501
[13] A="Percent of neonatal deaths that occur within the first week" | C="#14 BEMONC CEA - SDG+ 2023" | D="Percent"
    E  entered values: E=0.8  fmt 0%
[14] A="Effect size" | C="Facility-based MNH BOTEC (public)" | D="Percent"
    E  entered values: E=0.33  fmt 0%
[15] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" [note] | B="Use this document as guidance in cases where your effect-size estimates come from the published literature" | C="Facility-based MNH BOTEC (public)" | D="% adjustment"
    E  entered values: E=-0.2  fmt 0%
[16] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Facility-based MNH BOTEC (public)" | D="% adjustment"
    E  entered values: E=-0.23  fmt 0%
[17] A="Adjusted effect size" | B="=Effect size * (1+Internal validity adjustment) * (1+External validity adjustment)" | C="#14 BEMONC CEA - SDG+ 2023" | D="Percent"
    E  =E14*(1+E15)*(1+E16)   <- as written in E17  fmt 0%
        values: E=0.20328
[18] A="Number of neonatal deaths averted per births due to intervention" | B="This is the number of deaths averted by this programme" | C="Calculation"
    F:O  =F12*$E$17*$E$13   <- as written in F18  fmt 0.0000
        values: F=0.002415921409, G=0.003836222979, H=0.00427978955, I=0.003116179719, J=0.00196867495, K=0.003573100371, L=0.003717637818, M=0.003329851962, N=0.002915200393, O=0.003210840141
[20] A="Maternal Mortality"
[21] A="Number of DALYs from maternal dealths averted per birth reached"
    F:O  =F25*average('Assumptions & Guidance'!$B$54:$B$55)   <- as written in F21  fmt #,##0.0000
        values: F=0.009694785621, G=0.03027350445, H=0.005696506589, I=0.007471288193, J=0.002941082491, K=0.02723607512, L=0.01820178711, M=0.01289770504, N=0.009146964682, O=0.01304140143
[22] A="Neonatal Mortality Ratio" | B="Mortality rate, neonatal (per 1,000 live births)" | C="#14 BEMONC CEA - SDG+ 2023" | D="Deaths per 1K"
    F:O  =INDEX('Data - Neonatal Mortality Ratio'!$BG6:$BQ1000,MATCH(F2,'Data - Neonatal Mortality Ratio'!$A6:$A1000,0),MATCH(MAX(IF('Data - Neonatal Mortality Ratio'!$BG5:$BQ5<>"",'Data - Neonatal Mortality Ratio'!$BG5:$BQ5)),'Data - Neonatal Mortality Ratio'!$BG5:$BQ5,0))   <- as written in F22
        values: F=18.1, G=39, H=36.1, I=25.2, J=16.7, K=30.4, L=32, M=28.3, N=18.1, O=27.4
[23] A="Maternal mortality ratio (MMR)" | B="The number of women per 100K who die during pregnancy" | C="#14 BEMONC CEA - SDG+ 2023" | D="Deaths per 100K"
    F:O  =INDEX('Data - Maternal Mortality'!$X:$X,MATCH(1,('Data - Maternal Mortality'!$H:$H=F2)*('Data - Maternal Mortality'!$J:$J=MAXIFS('Data - Maternal Mortality'!$J:$J,'Data - Maternal Mortality'!$H:$H,F2)),0))   <- as written in F23
        values: F=234.3, G=992.8, H=155, I=194.9, J=80.48, K=747.5, L=505.4, M=353.6, N=183.2, O=359
[24] A="Ratio of Maternal Mortality to Neonatal Mortality" | B="This is answering "For each newborn death, how many maternal deaths are there?". One issue here that I'm already thinking about is that this isn't really that accurate, because the maternal mortality decrease is probably not the same exact percent as it is in the neonatal mortality. Because of that, I think we just need to do slightly different math on this, but I think generally the ballpark will…" | C="Calculation" | D="%"
    F:O  =F23/(F22*100)   <- as written in F24  fmt 0%
        values: F=0.1294475138, G=0.2545641026, H=0.04293628809, I=0.07734126984, J=0.04819161677, K=0.2458881579, L=0.1579375, M=0.1249469965, N=0.1012154696, O=0.1310218978
[25] A="Number of maternal deaths averted per birth reached"
    F:O  =F18*F24   <- as written in F25  fmt #,##0.0000
        values: F=0.00031273502, G=0.0009765646598, H=0.0001837582771, I=0.0002410092965, J=9.487362873e-05, K=0.0008785830683, L=0.0005871544229, M=0.0004160550013, N=0.0002950633768, O=0.0004206903688
[27] A="Stillbirths (baby dies before or during birth (no signs of life at delivery))"
[28] A="Number of DALYs averted due to stillbirths per birth reached" | C="Calculation"
    F:O  =F37*'Assumptions & Guidance'!$B$52*$E38   <- as written in F28  fmt #,##0.00
        values: F=0.03509792804, G=0.04321702683, H=0.04985992535, I=0.05375925764, J=0.02136783038, K=0.05146457725, L=0.05272083479, M=0.03657032297, N=0.03593251255, O=0.04093521911
[29] A="Stillbirth rate" | C="https://ourworldindata.org/grapher/stillbirth-rate?tab=line&country=~NGA" | D="Count"
    F:O  =INDEX('Data - Stillbirths'!$D:$D,MATCH(1,('Data - Stillbirths'!$A:$A=F2)*('Data - Stillbirths'!$C:$C=MAXIFS('Data - Stillbirths'!$C:$C,'Data - Stillbirths'!$A:$A,F2)),0))/100   <- as written in F29  fmt 0.0%
        values: F=0.019396654, G=0.023883624, H=0.027554781, I=0.029709723, J=0.0118088, K=0.028441582, L=0.029135845, M=0.020210364, N=0.019857882, O=0.022622597
[30] A="Discount for the NMR expected in the subset of general population that has facility birth" | B="Expecting that stillbirth rates is 30% better in groups that attend health care facilities" | C="Naive Estimate" | D="Percent"
    E  entered values: E=-0.3  fmt 0%
[31] A="Discounted Stillbirth rate in the subset of general population that has facility birth"
    F:O  =F29*(1+$E$30)   <- as written in F31  fmt 0.0%
        values: F=0.0135776578, G=0.0167185368, H=0.0192883467, I=0.0207968061, J=0.00826616, K=0.0199091074, L=0.0203950915, M=0.0141472548, N=0.0139005174, O=0.0158358179
[32] A="Reduction in number of stillbirths as a result of program" | C="Facility-based MNH BOTEC (public)" | D="% reduction"
    E  entered values: E=0.35  fmt 0%
[33] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" [note] | B="Use this document as guidance in cases where your effect-size estimates come from the published literature" | C="Facility-based MNH BOTEC (public)" | D="% adjustment"
    E  entered values: E=-0.25  fmt 0%
[34] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" [note] | C="Facility-based MNH BOTEC (public)" | D="% adjustment"
    E  entered values: E=-0.23  fmt 0%
[35] A="Reduction in number of stillbirths as a result of program (discounted)" | C="Calculation"
    E  =E32*(1+E33)*(1+E34)   <- as written in E35  fmt 0%
        values: E=0.202125
[36] A="Fresh stillbirths as a percent of all stillbirths" | B="This is the share of stillbirths that happen during labor, not before it. This affects the total pool size that this intervention might affect." | C="#14 BEMONC CEA - SDG+ 2023" | D="% reduction"
    E  entered values: E=0.49  fmt 0%
[37] A="Number of stillbirths averted per birth reached" | C="Calculation"
    F:O  =F31*$E$35*$E$36   <- as written in F37  fmt #,##0.000
        values: F=0.001344748201, G=0.001655824783, H=0.001910341968, I=0.002059741672, J=0.0008186908191, K=0.001971822883, L=0.002019955356, M=0.001401161799, N=0.001376724619, O=0.0015683992
[38] A="Moral value given to fresh stillbirths compared with neonatal deaths" | B="Many moral frameworks assign lower moral (or DALY) values to stillbirths compared with neonatal deaths. For example, GiveWell assigns 33 vs 84 moral points -- a 60% discount (though in their CEA for facility-based MNH, they don't discount fresh stillbirths at all.) We've chosen to only apply a 10% discount, as we are already only looking at >fresh< stillbirths, i.e., those happening around birth, …"
    E  entered values: E=0.9  fmt 0%
[41] A="Timing of effect"
[42] B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation"
    A  ="Value of impact in year of intervention (discounted), per "&'Assumptions & Guidance'!B31   <- as written in A42  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    D  ='Assumptions & Guidance'!B32   <- as written in D42  (pattern 2 of 3 in this row)
        values: D=DALY
    F:O  =FV(-'Assumptions & Guidance'!$B$35,$E$44,-F43)*((1-'Assumptions & Guidance'!$B$35)^F46)   <- as written in F42  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: F=0.09611348721, G=0.1389254433, H=0.1351122946, I=0.1268630282, J=0.06121325968, K=0.1525710799, L=0.1495698402, M=0.1222052206, N=0.1084699777, O=0.1230899575
    E  EMPTY (no value, no formula)
[43] A="Total DALYs averted due to death per birth reached" | C="Calculation"
    F:O  =F28+F21+F9   <- as written in F43  fmt #,##0.00
        values: F=0.1148544345, G=0.1847409977, H=0.1796703289, I=0.1515997577, J=0.08140048642, K=0.1823205631, L=0.1787341186, M=0.1460337349, N=0.1296202886, O=0.1470909846
[44] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | B="Relevant Study 1: "After training, healthcare providers retain knowledge and skills for up to 12 months" (Ameh 2018 - Retention of knowledge and skills after Emergency Obstetric Care training: A multicountry longitudinal study)" | C="Ameh 2018" | D="Years"
    E  entered values: E=1
[45] A="Delay on impact starting from intervention date [Suggest: 0]" | B="Roughly estimate that the effects of training can be implemented immediately." | C="Subjective Estimation"
[46] A="Number of years to reach at-scale delivery/policy implementation" | B="From tractability & counterfactuals tab" | C="Subjective Estimation" | D="Years"
    F:O  ='Tractability & Counterfactuals'!F9   <- as written in F46  fmt #,##0.0
        values: F=5, G=8, H=8, I=5, J=8, K=5, L=5, M=5, N=5, O=5
```
