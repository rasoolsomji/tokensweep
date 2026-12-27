# CEA (Rwanda)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  entered values: A=4
[2] A="Inputs" | B="Expected" | C="Description"
[3] A="Costs"
[4] A="Testing/pilot costs"
[5] A="Duration of testing/pilot period (in years)" | F="Suggested areas for improvement if more time:"
    B  entered values: B=1  fmt #,##0
[6] A="Fixed charity costs" | C="Best guess" | F="• Review costs, Try to get better numbers for "costs of lesson plans". For example does it make sense that at scale costs are 70% fixed costs; "Cost of lesson plans per child" could be modelled per classroom rather than per child; and "Cost of lesson plans per teacher" could look at how much training actually costs"
    B  entered values: B=125000  fmt "$"#,##0
[7] F="• Review the "Delay (years before any effect on growth in economy)" on "method 2"."
[8] A="At scale costs"
[9] A="Years delay to design program and lesson plans" | C="Best guess"
    B  entered values: B=1  fmt #,##0
[10] A="Years to reach scale" | C="Best guess"
    B  entered values: B=8  fmt #,##0
[11] A="Staff costs" | C="Costs roughly based on 4 staff members plus additional buffer. These costs will increase each year during scale up ie. Staff costs will be $225,000 in year 2, $550,000 in year 3, and so on until scale is reached in year 9."
    B  entered values: B=225000  fmt "$"#,##0
[12] A="Cost of lesson plans per child" | C="https://www.sciencedirect.com/science/article/pii/S0305750X18300287"
    B  entered values: B=0.16  fmt "$"#,##0.00
[13] A="Cost of lesson plans per teacher" | C="Assume some training and delivery costs (best guess)"
    B  entered values: B=25  fmt "$"#,##0.00
[14] A="Years until benefit starts" | C="See calculations tab"
    B  =AVERAGE(Calculations!$A$136:$A$138)   <- as written in B14  fmt #,##0
        values: B=6.666666667
[15] A="Charity years operating" | C="Best guess, note this has very little effect on the results"
    B  entered values: B=30  fmt 0
[16] A="Number of years to model impact for" | C="See calculations tab"
    B  =roundup(AVERAGE(Calculations!A128:A132),0)   <- as written in B16  fmt 0
        values: B=30
[17] A="Number of years each child needs to receive intervention to receive full benefit" | C="Duration of compulsory education in SSA (World Bank)"
    B  entered values: B=8  fmt #,##0
[19] A="Reach"
[20] A="Total number of primary schools in Rwanda" | C="https://www.mineduc.gov.rw/basic-education"
    B  entered values: B=2961  fmt #,##0
[21] A="Total number of primary school aged children in school in Rwanda" | C="Basic Education"
    B  entered values: B=2512465  fmt #,##0
[22] A="Number of children per school" | C="Calculation: Total number of children / total number of schools"
    B  =B21/B20   <- as written in B22  fmt #,##0
        values: B=848.5190814
[23] A="Student-teacher ratio" | C="Each teacher teaches 58.34 students (https://ourworldindata.org/grapher/pupil-teacher-ratio-for-primary-education-by-country?tab=table)"
    B  entered values: B=58.34  fmt #,##0.00
[24] A="Number of teachers per school" | C="Calculation: Number of children per school / student-teacher ratio"
    B  =B22/B23   <- as written in B24  fmt #,##0
        values: B=14.54437918
[25] A="% of schools reached in pilot" | C="Assume we work with 1% of schools during pilot (Bridge International did this in their pilot in Kenya)"
    B  entered values: B=0.01  fmt 0%
[26] A="% of schools reached at scale" | C="Assume we can work with 50% of schools at scale (best guess). Note: This is currently decoupled from fixed staff costs. If you decrease this, you'll presumably need to decrease staff costs too" | H="Might be lower"
    B  entered values: B=0.5  fmt 0%
[27] A="Number of schools worked with during pilot" | C="Calculation: Number of schools * % of schools worked with"
    B  =B20*B25   <- as written in B27  fmt #,##0
        values: B=29.61
[28] A="Number of schools worked with in year 2"
    B  =$B$27+(($B$35-$B$27)/$B$10)   <- as written in B28  fmt #,##0.00
        values: B=210.97125
[29] A="Number of schools worked with in year 3"
    B  =B28+(($B$35-$B$27)/$B$10)   <- as written in B29  fmt #,##0.00
        values: B=392.3325
[30] A="Number of schools worked with in year 4"
    B  =B29+(($B$35-$B$27)/$B$10)   <- as written in B30  fmt #,##0.00
        values: B=573.69375
[31] A="Number of schools worked with in year 5"
    B  =B30+(($B$35-$B$27)/$B$10)   <- as written in B31  fmt #,##0.00
        values: B=755.055
[32] A="Number of schools worked with in year 6"
    B  =B31+(($B$35-$B$27)/$B$10)   <- as written in B32  fmt #,##0.00
        values: B=936.41625
[33] A="Number of schools worked with in year 7"
    B  =B32+(($B$35-$B$27)/$B$10)   <- as written in B33  fmt #,##0.00
        values: B=1117.7775
[34] A="Number of schools worked with in year 8"
    B  =B33+(($B$35-$B$27)/$B$10)   <- as written in B34  fmt #,##0.00
        values: B=1299.13875
[35] A="Number of schools worked with at scale" | C="Calculation: Number of schools * % of schools worked with"
    B  =B20*B26   <- as written in B35  fmt #,##0
        values: B=1480.5
[36] A="Number of children reached during pilot" | C="Calculation: Number of children per school * number of schools worked with during pilot"
    B  =B27*B22   <- as written in B36  fmt #,##0
        values: B=25124.65
[37] A="Number of children worked with in year 2"
    B  =B36+(($B$44-$B$36)/$B$10)   <- as written in B37  fmt #,##0
        values: B=179013.1313
[38] A="Number of children worked with in year 3"
    B  =B37+(($B$44-$B$36)/$B$10)   <- as written in B38  fmt #,##0
        values: B=332901.6125
[39] A="Number of children worked with in year 4"
    B  =B38+(($B$44-$B$36)/$B$10)   <- as written in B39  fmt #,##0
        values: B=486790.0938
[40] A="Number of children worked with in year 5"
    B  =B39+(($B$44-$B$36)/$B$10)   <- as written in B40  fmt #,##0
        values: B=640678.575
[41] A="Number of children worked with in year 6"
    B  =B40+(($B$44-$B$36)/$B$10)   <- as written in B41  fmt #,##0
        values: B=794567.0563
[42] A="Number of children worked with in year 7"
    B  =B41+(($B$44-$B$36)/$B$10)   <- as written in B42  fmt #,##0
        values: B=948455.5375
[43] A="Number of children worked with in year 8"
    B  =B42+(($B$44-$B$36)/$B$10)   <- as written in B43  fmt #,##0
        values: B=1102344.019
[44] A="Number of children reached at scale" | C="Calculation: Number of children per school * number of schools worked with at scale"
    B  =B22*B35   <- as written in B44  fmt #,##0
        values: B=1256232.5
[45] A="Number of teachers reached during pilot" | C="Calculation: Number of teachers per school * number of schools worked with during pilot"
    B  =B24*B27   <- as written in B45  fmt #,##0
        values: B=430.6590675
[46] A="Number of teachers reached at scale" | C="Calculation: Number of teachers per school * number of schools worked with at scale"
    B  =B24*B35   <- as written in B46  fmt #,##0
        values: B=21532.95338
[47] A="Effect of lesson plans on test scores (SDs)" | C="See data in Section 4.2 of final lesson plans report"
    B  =AVERAGE(0.38,0.3,0.5/6.9,0.3,0.54)   <- as written in B47  fmt 0.00
        values: B=0.3184927536
[48] A="External validity adjustment" | C="Best guess"
    B  entered values: B=0.8  fmt 0%
[49] A="Effect of lesson plans on test scores (SDs) – adjusted" | C="Calculation"
    B  =B47*B48   <- as written in B49  fmt 0.000
        values: B=0.2547942029
[51] A="Total spent at testing during pilot"
    B  =B6+(B36*B12)+(B13*B45)   <- as written in B51  fmt [$$]#,##0.00
        values: B=139786.4207
[52] A="Total spent per year when at scale"
    B  =(B11*B10)+(B12*B44)+(B13*B46)   <- as written in B52  fmt [$$]#,##0.00
        values: B=2539321.034
[54] A="Probability of success following pilot" | C="This is the probability of success that we will get government buy in following our pilot in private schools. We need this government buy in to reach scale as we plan to scale by working in government schools. Note given the pilot is only a very small part of the total costs this does not affect the end result much."
    B  entered values: B=0.8  fmt 0%
[55] A="Net attendance of primary schools (Children)" | C="Note: We have removed this factor as it seems to be accounted for in the estimates above on the number of children per school."
    B  entered values: B=0.9281  fmt 0%
[56] A="Net attendance of primary schools (Teachers)" | C="8-9% teachers report absenteeism "at least once a week" (Time to Teach: Rwanda) -> Assume absent 1.5 days per week (best guess) Reported absenteeism based on findings of World Bank researchers who turned up to schools unannounced is higher than the rate self-reported by teachers (World Bank). Multiplier applied to account for this underreporting on the 8-9% number is calculated in the Calculations…"
    B  =1-((AVERAGE(0.08*1.5/5,0.09*1.5/5))*Calculations!D124)   <- as written in B56  fmt 0%
        values: B=0.754562898
[57] A="reduction in effect size due to imperfect usage of lesson plans" | C="Best guess" | H="Might be lower"
    B  entered values: B=0.8  fmt 0%
[58] A="Discount rate" | C="Held constant across CEAs (from GiveWell)"
    B  entered values: B=0.04  fmt 0%
[59] A="Discount rate (assuming income increase tracks growth)" | C="We use this reduced income rate for modelling benefits in "Method 1". The income rate we use is a combination of a pure time preference factor (to account for sonner being better) a factor that accounts for future uncertainty and a factor that accounts for future growth (as benefits to richer scoieties are less valuable). But we expect that income effects will track economic growth and go up in ti…"
    B  entered values: B=0.01  fmt 0%
[61] A="Income effects"
[62] A="Baseline per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=RW"
    B  entered values: B=822.3  fmt #,##0.00
[63] A="Total population in Rwanda" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=RW"
    B  entered values: B=13461888  fmt #,##0
[65] A="Moral weights"
[66] A="GiveWell moral weight: Doubled years of income equivalent in DALYs" | C="https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146" | D="DALY value assigned to doubling consumption for one person for one year"
    B  =1/2.3   <- as written in B66  fmt 0.000
        values: B=0.4347826087
[69] A="METHOD 1 – BASED ON INCOME EFFECTS"
[70] A="Income increase from 1 SD increase in test scores" | C="Using lower end estimate from most cited study on the income effects of improved test scores: 1 SD improvement in test scores leads to a 10-45% income increase (Hanushek et al., 2016)"
    B  entered values: B=0.1  fmt 0%
[72] A="Calculations – Net present value of economic benefits"
[73] A="Year"
    B:AM  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38
[74] A="Increased income per child (for a child that starts in year 1)"
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt [$$]#,##0.00
    J:AM  =$B$62*($B$70)*$B$49   <- as written in J74  fmt [$$]#,##0.00
        values: J=20.9517273, K=20.9517273, L=20.9517273, M=20.9517273, N=20.9517273, O=20.9517273, P=20.9517273, Q=20.9517273, R=20.9517273, S=20.9517273, T=20.9517273, U=20.9517273, V=20.9517273, W=20.9517273, X=20.9517273, Y=20.9517273, Z=20.9517273, AA=20.9517273, AB=20.9517273, AC=20.9517273, AD=20.9517273, AE=20.9517273, AF=20.9517273, AG=20.9517273, AH=20.9517273, AI=20.9517273, AJ=20.9517273, AK=20.9517273, AL=20.9517273, AM=20.9517273
[75] A="% of annual income this represents"
    B:AM  =B74/$B62   <- as written in B75  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0.02547942029, K=0.02547942029, L=0.02547942029, M=0.02547942029, N=0.02547942029, O=0.02547942029, P=0.02547942029, Q=0.02547942029, R=0.02547942029, S=0.02547942029, T=0.02547942029, U=0.02547942029, V=0.02547942029, W=0.02547942029, X=0.02547942029, Y=0.02547942029, Z=0.02547942029, AA=0.02547942029, AB=0.02547942029, AC=0.02547942029, AD=0.02547942029, AE=0.02547942029, AF=0.02547942029, AG=0.02547942029, AH=0.02547942029, AI=0.02547942029, AJ=0.02547942029, AK=0.02547942029, AL=0.02547942029, AM=0.02547942029
[77] A="Net present value of economic benefits per child per intervention"
    B  =NPV($B$59,$74:74)   <- as written in B77  fmt [$$]#,##0.00
        values: B=499.3422142
[78] A="Net present value of economic benefits per child per year of intervention"
    B  =B77/B17   <- as written in B78  fmt [$$]#,##0.00
        values: B=62.41777677
[80] A="Calculations – Per capita income increase version"
[81] A="Year"
    B:AM  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38
[82] A="Charity costs"
    B  =B51   <- as written in B82  (pattern 1 of 9 in this row)  fmt [$$]#,##0
        values: B=139786.4207
    C  =($B$11+($B$12*$B28*$B$22)+($B$13*$B28*$B$24))*$B$54   <- as written in C82  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: C=264282.5979
    D  =($B$11+($B$12*$B29*$B$22)+($B$13*$B29*$B$24))*$B$54   <- as written in D82  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: D=336736.0593
    E  =($B$11+($B$12*$B30*$B$22)+($B$13*$B30*$B$24))*$B$54   <- as written in E82  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: E=409189.5207
    F  =($B$11+($B$12*$B31*$B$22)+($B$13*$B31*$B$24))*$B$54   <- as written in F82  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: F=481642.982
    G:H  =($B$11+($B$12*$B32*$B$22)+($B$13*$B32*$B$24))*$B$54   <- as written in G82  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: G=554096.4434, H=554096.4434
    I  =($B$11+($B$12*$B33*$B$22)+($B$13*$B33*$B$24))*$B$54   <- as written in I82  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: I=626549.9048
    J  =($B$11+($B$12*$B234*$B$22)+($B$13*$B34*$B$24))*$B$54   <- as written in J82  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: J=557903.3318
    K:AE  =$B$52*$B$54   <- as written in K82  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: K=2031456.828, L=2031456.828, M=2031456.828, N=2031456.828, O=2031456.828, P=2031456.828, Q=2031456.828, R=2031456.828, S=2031456.828, T=2031456.828, U=2031456.828, V=2031456.828, W=2031456.828, X=2031456.828, Y=2031456.828, Z=2031456.828, AA=2031456.828, AB=2031456.828, AC=2031456.828, AD=2031456.828, AE=2031456.828
    AF:AL  entered values: AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0  fmt [$$]#,##0.00
[83] A="Number of children reach in each year"
    B  entered values: B=0  fmt #,##0
    C  =($B$36*$B$54*$B$56*$B$57)   <- as written in C83  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=12133.20238
    D  =($B$37*$B$54*$B$56*$B$57)   <- as written in D83  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=86449.06694
    E  =($B$38*$B$54*$B$56*$B$57)   <- as written in E83  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=160764.9315
    F  =($B$39*$B$54*$B$56*$B$57)   <- as written in F83  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=235080.7961
    G  =($B$40*$B$54*$B$56*$B$57)   <- as written in G83  (pattern 5 of 9 in this row)  fmt #,##0
        values: G=309396.6606
    H  =($B$41*$B$54*$B$56*$B$57)   <- as written in H83  (pattern 6 of 9 in this row)  fmt #,##0
        values: H=383712.5252
    I  =($B$42*$B$54*$B$56*$B$57)   <- as written in I83  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=458028.3898
    J  =($B$43*$B$54*$B$56*$B$57)   <- as written in J83  (pattern 8 of 9 in this row)  fmt #,##0
        values: J=532344.2543
    K:AL  =($B$44*$B$54*$B$56*$B$57)   <- as written in K83  (pattern 9 of 9 in this row)  fmt #,##0
        values: K=606660.1189, L=606660.1189, M=606660.1189, N=606660.1189, O=606660.1189, P=606660.1189, Q=606660.1189, R=606660.1189, S=606660.1189, T=606660.1189, U=606660.1189, V=606660.1189, W=606660.1189, X=606660.1189, Y=606660.1189, Z=606660.1189, AA=606660.1189, AB=606660.1189, AC=606660.1189, AD=606660.1189, AE=606660.1189, AF=606660.1189, AG=606660.1189, AH=606660.1189, AI=606660.1189, AJ=606660.1189, AK=606660.1189, AL=606660.1189
[84] A="Economic benefit"
    B:AL  =B83*$B$78   <- as written in B84  fmt [$$]#,##0
        values: B=0, C=757327.5175, D=5395958.562, E=10034589.61, F=14673220.65, G=19311851.7, H=23950482.74, I=28589113.79, J=33227744.83, K=37866375.88, L=37866375.88, M=37866375.88, N=37866375.88, O=37866375.88, P=37866375.88, Q=37866375.88, R=37866375.88, S=37866375.88, T=37866375.88, U=37866375.88, V=37866375.88, W=37866375.88, X=37866375.88, Y=37866375.88, Z=37866375.88, AA=37866375.88, AB=37866375.88, AC=37866375.88, AD=37866375.88, AE=37866375.88, AF=37866375.88, AG=37866375.88, AH=37866375.88, AI=37866375.88, AJ=37866375.88, AK=37866375.88, AL=37866375.88
[86] A="Outputs – Per capita income increase version"
[87] A="Total discounted costs"
    B  =NPV($B$58,82:82)   <- as written in B87  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=23155995.14
    D  =B87/B44   <- as written in D87  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: D=18.43288972
[88] A="Total discounted benefit"
    B  =SUM(B84:AL84)   <- as written in B88  fmt [$$]#,##0
        values: B=1196198814
[89] A="Benefit-cost ratio"
    B  =B88/B87   <- as written in B89  fmt #,##0.00
        values: B=51.65827712
[91] A="METHOD 2 – BASED ON ECONOMIC GROWTH"
[93] A="Effect size (accounting for all the factors that reduce the effect)" | C="Calculation"
    B  =($B$54*$B$56*$B$57)   <- as written in B93  fmt 0%
        values: B=0.4829202547
[94] A="Total income of whole population" | C="Calculation"
    B  =B63*B62   <- as written in B94  fmt [$$]#,##0
        values: B=1.10697105e+10
[95] A="Delay (years before any effect on growth in economy)" | C="From CEA tab but divided by 2 and rounded up as will start having an effect even before 7 years"
    B  =ROUNDUP(B14/2,0)   <- as written in B95
        values: B=4
[96] A="Economic growth per year assuming 100% of population affected" | C="See calculations tab"
    B  =Calculations!D98   <- as written in B96  fmt 0.0000%
        values: B=0.0005010811993
[98] A="Calculations – Economic growth version"
[99] A="Year"
    B:AL  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37
[100] A="% of schools reached"
    B  entered values: B=0  fmt 0.00%
    C  =$B27/$B$20   <- as written in C100  (pattern 1 of 10 in this row)  fmt 0.00%
        values: C=0.01
    D  =$B28/$B$20   <- as written in D100  (pattern 2 of 10 in this row)  fmt 0.00%
        values: D=0.07125
    E  =$B29/$B$20   <- as written in E100  (pattern 3 of 10 in this row)  fmt 0.00%
        values: E=0.1325
    F  =$B30/$B$20   <- as written in F100  (pattern 4 of 10 in this row)  fmt 0.00%
        values: F=0.19375
    G  =$B31/$B$20   <- as written in G100  (pattern 5 of 10 in this row)  fmt 0.00%
        values: G=0.255
    H  =$B32/$B$20   <- as written in H100  (pattern 6 of 10 in this row)  fmt 0.00%
        values: H=0.31625
    I  =$B33/$B$20   <- as written in I100  (pattern 7 of 10 in this row)  fmt 0.00%
        values: I=0.3775
    J  =$B34/$B$20   <- as written in J100  (pattern 8 of 10 in this row)  fmt 0.00%
        values: J=0.43875
    K  =$B35/$B$20   <- as written in K100  (pattern 9 of 10 in this row)  fmt 0.00%
        values: K=0.5
    L:AL  =$B$26   <- as written in L100  (pattern 10 of 10 in this row)  fmt 0.00%
        values: L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5, V=0.5, W=0.5, X=0.5, Y=0.5, Z=0.5, AA=0.5, AB=0.5, AC=0.5, AD=0.5, AE=0.5, AF=0.5, AG=0.5, AH=0.5, AI=0.5, AJ=0.5, AK=0.5, AL=0.5
[101] A="Total income of country (ignore growth not caused by intervention)"
    B:D  =IFERROR(A101*(1+$B96*#REF!),$B$94)   <- as written in B101  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=1.10697105e+10, C=1.10697105e+10, D=1.10697105e+10
    E  =IFERROR(D101*(1+$B96*A100),$B$94)   <- as written in E101  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: E=1.10697105e+10
    F:AL  =IFERROR(E101*(1+$B96*$B93*B100),$B$94)   <- as written in F101  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: F=1.10697105e+10, G=1.106973729e+10, H=1.106992814e+10, I=1.107028308e+10, J=1.10708021e+10, K=1.107148522e+10, L=1.107233249e+10, M=1.107334393e+10, N=1.107451958e+10, O=1.10758595e+10, P=1.107719958e+10, Q=1.107853983e+10, R=1.107988023e+10, S=1.10812208e+10, T=1.108256153e+10, U=1.108390242e+10, V=1.108524347e+10, W=1.108658469e+10, X=1.108792607e+10, Y=1.108926761e+10, Z=1.109060931e+10, AA=1.109195118e+10, AB=1.10932932e+10, AC=1.10946354e+10, AD=1.109597775e+10, AE=1.109732026e+10, AF=1.109866294e+10, AG=1.110000578e+10, AH=1.110134878e+10, AI=1.110269195e+10, AJ=1.110403527e+10, AK=1.110537876e+10, AL=1.110672242e+10
[102] A="Economic effect of the intervention"
    F:AL  =F101-$B94   <- as written in F102  fmt [$$]#,##0
        values: F=0, G=26786.73569, H=217642.6893, I=572573.9155, J=1091593.764, K=1774722.882, L=2621989.212, M=3633427.999, N=4809081.787, O=6149000.428, P=7489081.187, Q=8829324.084, R=10169729.14, S=11510296.37, T=12851025.8, U=14191917.44, V=15532971.32, W=16874187.46, X=18215565.87, Y=19557106.58, Z=20898809.6, AA=22240674.96, AB=23582702.66, AC=24924892.75, AD=26267245.22, AE=27609760.11, AF=28952437.43, AG=30295277.2, AH=31638279.45, AI=32981444.19, AJ=34324771.43, AK=35668261.21, AL=37011913.54
[104] A="Outputs – Economic growth version"
[105] A="Total discounted costs"
    B  =B87   <- as written in B105  fmt [$$]#,##0
        values: B=23155995.14
[106] A="Total discounted benefit"
    B  =NPV($B$58,102:102)   <- as written in B106  fmt [$$]#,##0
        values: B=215515221.1
[107] A="Benefit-cost ratio"
    B  =B106/B105   <- as written in B107  fmt #,##0.00
        values: B=9.307102538
[109] A="Outputs – Combined"
[110] A="WEIGHTINGS" | B="Vicky" | C="Sam" | D="Average" | F="↓ Play around with weightings here"
[111] A="Income model"
    B:C,F  entered values: B=0.4, C=0.35, F=0.2  fmt 0%
    D  =AVERAGE(B111:C111)   <- as written in D111  fmt 0.00%
        values: D=0.375
    E  EMPTY (no value, no formula)
[112] A="GDP model" | H="Note: The income model has much more evidence behind it. The GDP model suggests much smaller effects. We end up weighting the GDP model more, in large part to make our overall estimate very conservative, and still show that it passes our bar compared to other charities. I expect other models would not be as conservative."
    B:C,F  entered values: B=0.6, C=0.65, F=0.8  fmt 0%
    D  =AVERAGE(B112:C112)   <- as written in D112  fmt 0.00%
        values: D=0.625
    E  EMPTY (no value, no formula)
[114] A="Comparison: GDP model is ___% of income model"
    B  =B107/B89   <- as written in B114  fmt 0.00%
        values: B=0.1801667236
[116] A="Total discounted costs"
    B  =B87   <- as written in B116  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: B=23155995.14
    F  =B116   <- as written in F116  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: F=23155995.14
[117] A="Weighted average economic benefits"
    B  =(B88*D$111)+(B106*D$112)   <- as written in B117  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: B=583271568.4
    F  =(B88*F$111)+(B106*F$112)   <- as written in F117  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: F=411651939.7
[118] A="Weighted average benefit-cost ratio"
    B,F  =B117/B116   <- as written in B118  fmt #,##0.00
        values: B=25.18879301, F=17.77733746
[120] A="Per person % increase in income per year that effect lasts"
    B  =B70*B49*(B118/B89)   <- as written in B120  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.0124238724
    F  =B70*B49*(F118/B89)   <- as written in F120  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.008768318997
[121] A="Per person average $ increase in income per year that effect lasts"
    B  =B120*B62   <- as written in B121  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=10.21615028
    F  =F120*B62   <- as written in F121  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: F=7.210188711
[122] A="Number of person years of increased income across affected population"
    B,F  =B117/B121   <- as written in B122  fmt #,##0
        values: B=57093088.15, F=57093088.15
[123]
    A  =CONCATENATE("GiveWell moral weight for a ",ROUND(100*B120,2),"% increase in income")   <- as written in A123  (pattern 1 of 3 in this row)
        values: A=GiveWell moral weight for a 1.24% increa…
    B  =B66*(ln(1+B120)/ln(2))   <- as written in B123  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: B=0.007744969969
    F  =B66*(ln(1+F120)/ln(2))   <- as written in F123  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: F=0.005476031629
    C:E  EMPTY (no value, no formula)
[124] A="DALY equivalent of increase in income"
    B,F  =B123*B122   <- as written in B124  fmt 0
        values: B=442184.2531, F=312643.5565
[125] A="$/DALY equivalent"
    B,F  =B116/B124   <- as written in B125  fmt [$$]#,##0
        values: B=52.36729932, F=74.06516033
[126] A="DALYs/$1000"
    B  =B124/(B116/1000)   <- as written in B126  fmt #,##0.00
        values: B=19.09588642
```
