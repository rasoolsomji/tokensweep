# CEA (SSA)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="A new charity introducing lesson plans into schools in an average country in SSA. The charity will do a pilot in its first year in private schools, then take the results of this pilot to governments and ask to pilot it and scale it up in government schools."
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
[20] A="Total number of schools in average country in SSA"
    B  entered values: B=12225  fmt #,##0
[21] A="Number of children out of school in SSA"
    B  entered values: B=265188  fmt #,##0
[22] A="% of children out of school in SSA"
    B  entered values: B=0.06  fmt 0%
[23] A="Total number of primary school aged children in average country in SSA" | C="I couldn't find information on the total number of primary school aged children in the average country in SSA, so instead I used the number of children out of school and as we know that 6% of primary school aged children are out of school, we can calculate the total number of primary school aged children Calculation: Number of children out of school / % of children out of school"
    B  =B21/B22   <- as written in B23  fmt #,##0.00
        values: B=4419800
[24] A="Number of children per school" | C="Calculation: Total number of children / total number of schools"
    B  =B23/B20   <- as written in B24  fmt #,##0
        values: B=361.5378323
[25] A="Student-teacher ratio" | C="Each teacher teaches 41.67 students (https://ourworldindata.org/grapher/pupil-teacher-ratio-for-primary-education-by-country?tab=table)"
    B  entered values: B=41.67  fmt #,##0.00
[26] A="Number of teachers per school" | C="Calculation: Number of children per school / student-teacher ratio"
    B  =B24/B25   <- as written in B26  fmt #,##0
        values: B=8.676213878
[27] A="% of schools reached in pilot" | C="Assume we work with 1% of schools during pilot (Bridge International did this in their pilot in Kenya)"
    B  entered values: B=0.01  fmt 0%
[28] A="% of schools reached at scale" | C="Assume we can work with 50% of schools at scale (best guess)" | G="Might be lower"
    B  entered values: B=0.5  fmt 0%
[29] A="Number of schools worked with during pilot" | C="Calculation: Number of schools * % of schools worked with"
    B  =B20*B27   <- as written in B29  fmt #,##0
        values: B=122.25
[30] A="Number of schools worked with in year 2"
    B  =$B$29+(($B$37-$B$29)/$B$10)   <- as written in B30  fmt #,##0.00
        values: B=871.03125
[31] A="Number of schools worked with in year 3"
    B  =B30+(($B$37-$B$29)/$B$10)   <- as written in B31  fmt #,##0.00
        values: B=1619.8125
[32] A="Number of schools worked with in year 4"
    B  =B31+(($B$37-$B$29)/$B$10)   <- as written in B32  fmt #,##0.00
        values: B=2368.59375
[33] A="Number of schools worked with in year 5"
    B  =B32+(($B$37-$B$29)/$B$10)   <- as written in B33  fmt #,##0.00
        values: B=3117.375
[34] A="Number of schools worked with in year 6"
    B  =B33+(($B$37-$B$29)/$B$10)   <- as written in B34  fmt #,##0.00
        values: B=3866.15625
[35] A="Number of schools worked with in year 7"
    B  =B34+(($B$37-$B$29)/$B$10)   <- as written in B35  fmt #,##0.00
        values: B=4614.9375
[36] A="Number of schools worked with in year 8"
    B  =B35+(($B$37-$B$29)/$B$10)   <- as written in B36  fmt #,##0.00
        values: B=5363.71875
[37] A="Number of schools worked with at scale" | C="Calculation: Number of schools * % of schools worked with"
    B  =B20*B28   <- as written in B37  fmt #,##0
        values: B=6112.5
[38] A="Number of children reached during pilot" | C="Calculation: Number of children per school * number of schools worked with during pilot"
    B  =B29*B24   <- as written in B38  fmt #,##0
        values: B=44198
[39] A="Number of children worked with in year 2"
    B  =B38+(($B$46-$B$38)/$B$10)   <- as written in B39  fmt #,##0
        values: B=314910.75
[40] A="Number of children worked with in year 3"
    B  =B39+(($B$46-$B$38)/$B$10)   <- as written in B40  fmt #,##0
        values: B=585623.5
[41] A="Number of children worked with in year 4"
    B  =B40+(($B$46-$B$38)/$B$10)   <- as written in B41  fmt #,##0
        values: B=856336.25
[42] A="Number of children worked with in year 5"
    B  =B41+(($B$46-$B$38)/$B$10)   <- as written in B42  fmt #,##0
        values: B=1127049
[43] A="Number of children worked with in year 6"
    B  =B42+(($B$46-$B$38)/$B$10)   <- as written in B43  fmt #,##0
        values: B=1397761.75
[44] A="Number of children worked with in year 7"
    B  =B43+(($B$46-$B$38)/$B$10)   <- as written in B44  fmt #,##0
        values: B=1668474.5
[45] A="Number of children worked with in year 8"
    B  =B44+(($B$46-$B$38)/$B$10)   <- as written in B45  fmt #,##0
        values: B=1939187.25
[46] A="Number of children reached at scale" | C="Calculation: Number of children per school * number of schools worked with at scale"
    B  =B24*B37   <- as written in B46  fmt #,##0
        values: B=2209900
[47] A="Number of teachers reached during pilot" | C="Calculation: Number of teachers per school * number of schools worked with during pilot"
    B  =B26*B29   <- as written in B47  fmt #,##0
        values: B=1060.667147
[48] A="Number of teachers reached at scale" | C="Calculation: Number of teachers per school * number of schools worked with at scale"
    B  =B26*B37   <- as written in B48  fmt #,##0
        values: B=53033.35733
[49] A="Effect of lesson plans on test scores (SDs)" | C="See data in Section 4.2 of final lesson plans report"
    B  =AVERAGE(0.38,0.3,0.5/6.9,0.3,0.54)   <- as written in B49  fmt 0.00
        values: B=0.3184927536
[50] A="External validity adjustment" | C="Best guess"
    B  entered values: B=0.8  fmt 0%
[51] A="Effect of lesson plans on test scores (SDs) – adjusted" | C="Calculation"
    B  =B49*B50   <- as written in B51  fmt 0.00
        values: B=0.2547942029
[53] A="Total spent at testing during pilot"
    B  =B6+(B38*B12)+(B13*B47)   <- as written in B53  fmt [$$]#,##0.00
        values: B=158588.3587
[54] A="Total spent per year when at scale"
    B  =(B11*B10)+(B12*B46)+(B13*B48)   <- as written in B54  fmt [$$]#,##0.00
        values: B=3479417.933
[56] A="Probability of success following pilot" | C="This is the probability of success that we will get government buy in following our pilot in private schools. We need this government buy in to reach scale as we plan to scale by working in government schools. Note given the pilot is only a very small part of the total costs this does not affect the end result much."
    B  entered values: B=0.8  fmt 0%
[57] A="Net attendance of primary schools (Children)" | C="Note: We have removed this factor as it seems to be accounted for in the estimates above on the number of children per school."
    B  entered values: B=0.9281  fmt 0%
[58] A="Net attendance of primary schools (Teachers)" | C="14.5-14.7% teachers report absenteeism "at least once a week" (Time to Teach: West and Central Africa). 15.5-15.7% teachers report absenteeism "at least once a week" (Time to Teach: Eastern and Southern Africa). -> Assume absent 1.5 days per week (best guess) Reported absenteeism of 21.7-56% based on findings of World Bank researchers who turned up to schools unannounced (World Bank)."
    B  =1-((AVERAGE(0.155*1.5/5,0.157*1.5/5,0.147*1.5/5,0.145*1.5/5,0.422,0.56,0.29,0.336,0.379,0.217,0.53,0.467,0.525)))   <- as written in B58  fmt 0%
        values: B=0.6994461538
[59] A="reduction in effect size due to imperfect usage of lesson plans" | C="Best guess" | G="Might be lower"
    B  entered values: B=0.8  fmt 0%
[60] A="Discount rate" | C="Held constant across CEAs (from GiveWell)"
    B  entered values: B=0.04  fmt 0%
[61] A="Discount rate (assuming income increase tracks growth)" | C="We use this reduced income rate for modelling benefits in "Method 1". The income rate we use is a combination of a pure time preference factor (to account for sonner being better) a factor that accounts for future uncertainty and a factor that accounts for future growth (as benefits to richer scoieties are less valuable). But we expect that income effects will track economic growth and go up in ti…"
    B  entered values: B=0.01  fmt 0%
[63] A="Income effects"
[64] A="Per capita income" | C="https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=RW"
    B  entered values: B=1645.5  fmt #,##0.00
[65] A="Total population in average country in SSA" | C="See calculations tab"
    B  =Calculations!B190   <- as written in B65  fmt #,##0
        values: B=24607557.06
[67] A="Moral weights"
[68] A="GiveWell moral weight: Doubled years of income equivalent in DALYs" | C="https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146" | D="Value assigned to doubling consumption for one person for one year"
    B  =1/2.3   <- as written in B68  fmt 0.000
        values: B=0.4347826087
[71] A="METHOD 1 – BASED ON INCOME EFFECTS"
[72] A="Income increase from 1 SD increase in test scores" | C="Using lower end estimate from most cited study on the income effects of improved test scores: 1 SD improvement in test scores leads to a 10-45% income increase (Hanushek et al., 2016)"
    B  entered values: B=0.1  fmt 0%
[74] A="Calculations – Net present value of economic benefits"
[75] A="Year"
    B:AM  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38
[76] A="Increased income per child"
    B:I  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt [$$]#,##0.00
    J:AM  =$B$64*($B$72)*$B$51   <- as written in J76  fmt [$$]#,##0.00
        values: J=41.92638609, K=41.92638609, L=41.92638609, M=41.92638609, N=41.92638609, O=41.92638609, P=41.92638609, Q=41.92638609, R=41.92638609, S=41.92638609, T=41.92638609, U=41.92638609, V=41.92638609, W=41.92638609, X=41.92638609, Y=41.92638609, Z=41.92638609, AA=41.92638609, AB=41.92638609, AC=41.92638609, AD=41.92638609, AE=41.92638609, AF=41.92638609, AG=41.92638609, AH=41.92638609, AI=41.92638609, AJ=41.92638609, AK=41.92638609, AL=41.92638609, AM=41.92638609
[77] A="% of annual income this represents"
    B:AM  =B76/$B64   <- as written in B77  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0.02547942029, K=0.02547942029, L=0.02547942029, M=0.02547942029, N=0.02547942029, O=0.02547942029, P=0.02547942029, Q=0.02547942029, R=0.02547942029, S=0.02547942029, T=0.02547942029, U=0.02547942029, V=0.02547942029, W=0.02547942029, X=0.02547942029, Y=0.02547942029, Z=0.02547942029, AA=0.02547942029, AB=0.02547942029, AC=0.02547942029, AD=0.02547942029, AE=0.02547942029, AF=0.02547942029, AG=0.02547942029, AH=0.02547942029, AI=0.02547942029, AJ=0.02547942029, AK=0.02547942029, AL=0.02547942029, AM=0.02547942029
[79] A="Net present value of economic benefits per child per intervention"
    B  =NPV($B$61,$76:76)   <- as written in B79  fmt [$$]#,##0.00
        values: B=999.2309539
[80] A="Net present value of economic benefits per child per year of intervention"
    B  =B79/B17   <- as written in B80  fmt [$$]#,##0.00
        values: B=124.9038692
[82] A="Calculations – Per capita income increase version"
[83] A="Year"
    B:AM  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38
[84] A="Charity costs"
    B  =B53   <- as written in B84  (pattern 1 of 10 in this row)  fmt [$$]#,##0
        values: B=158588.3587
    C  =($B$11+($B$12*$B29*$B$24)+($B$13*$B29))*B56   <- as written in C84  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: C=188102.344
    D  =(($B$11*(D83-1))+($B$12*$B30*$B$24)+($B$13*$B3))*B56   <- as written in D84  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: D=400308.576
    E  =(($B$11*(E83-1))+($B$12*$B31*$B$24)+($B$13*$B31))*B56   <- as written in E84  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: E=647356.058
    F  =(($B$11*(F83-1))+($B$12*$B32*$B$24)+($B$13*$B32))*B56   <- as written in F84  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: F=876982.915
    G  =(($B$11*(G83-1))+($B$12*$B33*$B$24)+($B$13*$B33))*B56   <- as written in G84  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: G=1106609.772
    H  =(($B$11*(H83-1))+($B$12*$B34*$B$24)+($B$13*$B34))*B56   <- as written in H84  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: H=1336236.629
    I  =(($B$11*(I83-1))+($B$12*$B35*$B$24)+($B$13*$B35))*$B$56   <- as written in I84  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: I=1565863.486
    J  =(($B$11*(J83-1))+($B$12*$B36*$B$24)+($B$13*$B36))*$B$56   <- as written in J84  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: J=1795490.343
    K:AE  =$B$54*$B$56   <- as written in K84  (pattern 10 of 10 in this row)  fmt [$$]#,##0
        values: K=2783534.347, L=2783534.347, M=2783534.347, N=2783534.347, O=2783534.347, P=2783534.347, Q=2783534.347, R=2783534.347, S=2783534.347, T=2783534.347, U=2783534.347, V=2783534.347, W=2783534.347, X=2783534.347, Y=2783534.347, Z=2783534.347, AA=2783534.347, AB=2783534.347, AC=2783534.347, AD=2783534.347, AE=2783534.347
    AF:AL  entered values: AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0  fmt [$$]#,##0.00
[85] A="Number of children reach in each year"
    B  entered values: B=0  fmt #,##0
    C  =($B$38*$B$56*$B$58*$B$59)   <- as written in C85  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=19785.03751
    D  =($B$39*$B$56*$B$58*$B$59)   <- as written in D85  (pattern 2 of 9 in this row)  fmt #,##0
        values: D=140968.3923
    E  =($B$40*$B$56*$B$58*$B$59)   <- as written in E85  (pattern 3 of 9 in this row)  fmt #,##0
        values: E=262151.747
    F  =($B$41*$B$56*$B$58*$B$59)   <- as written in F85  (pattern 4 of 9 in this row)  fmt #,##0
        values: F=383335.1017
    G  =($B$42*$B$56*$B$58*$B$59)   <- as written in G85  (pattern 5 of 9 in this row)  fmt #,##0
        values: G=504518.4565
    H  =($B$43*$B$56*$B$58*$B$59)   <- as written in H85  (pattern 6 of 9 in this row)  fmt #,##0
        values: H=625701.8112
    I  =($B$44*$B$56*$B$58*$B$59)   <- as written in I85  (pattern 7 of 9 in this row)  fmt #,##0
        values: I=746885.166
    J  =($B$45*$B$56*$B$58*$B$59)   <- as written in J85  (pattern 8 of 9 in this row)  fmt #,##0
        values: J=868068.5207
    K:AL  =($B$46*$B$56*$B$58*$B$59)   <- as written in K85  (pattern 9 of 9 in this row)  fmt #,##0
        values: K=989251.8754, L=989251.8754, M=989251.8754, N=989251.8754, O=989251.8754, P=989251.8754, Q=989251.8754, R=989251.8754, S=989251.8754, T=989251.8754, U=989251.8754, V=989251.8754, W=989251.8754, X=989251.8754, Y=989251.8754, Z=989251.8754, AA=989251.8754, AB=989251.8754, AC=989251.8754, AD=989251.8754, AE=989251.8754, AF=989251.8754, AG=989251.8754, AH=989251.8754, AI=989251.8754, AJ=989251.8754, AK=989251.8754, AL=989251.8754
[86] A="Economic benefit"
    B:AL  =B85*$B$80   <- as written in B86  fmt [$$]#,##0
        values: B=0, C=2471227.738, D=17607497.63, E=32743767.53, F=47880037.42, G=63016307.32, H=78152577.21, I=93288847.11, J=108425117, K=123561386.9, L=123561386.9, M=123561386.9, N=123561386.9, O=123561386.9, P=123561386.9, Q=123561386.9, R=123561386.9, S=123561386.9, T=123561386.9, U=123561386.9, V=123561386.9, W=123561386.9, X=123561386.9, Y=123561386.9, Z=123561386.9, AA=123561386.9, AB=123561386.9, AC=123561386.9, AD=123561386.9, AE=123561386.9, AF=123561386.9, AG=123561386.9, AH=123561386.9, AI=123561386.9, AJ=123561386.9, AK=123561386.9, AL=123561386.9
[88] A="Outputs – Per capita income increase version"
[89] A="Total discounted costs"
    B  =NPV($B$60,84:84)   <- as written in B89  fmt [$$]#,##0
        values: B=33688567.87
[90] A="Total discounted benefit"
    B  =SUM(B86:AL86)   <- as written in B90  fmt [$$]#,##0
        values: B=3903304212
[91] A="Benefit-cost ratio"
    B  =B90/B89   <- as written in B91  fmt #,##0.00
        values: B=115.8643557
[93] A="METHOD 2 – BASED ON ECONOMIC GROWTH"
[95] A="Effect size (accouning for all the factors that reduce the effect)" | C="Calculation"
    B  =($B$56*$B$58*$B$59)   <- as written in B95  fmt 0%
        values: B=0.4476455385
[96] A="Total income of whole population" | C="Calculation"
    B  =B65*B64   <- as written in B96  fmt [$$]#,##0
        values: B=4.049173515e+10
[97] A="Delay (years before any effect on growth in economy)" | C="From CEA tab but divided by 2 and rounded up as will start having an effect even before 7 years"
    B  =ROUNDUP(B14/2,0)   <- as written in B97
        values: B=4
[98] A="Economic growth per year assuming 100% of population affected" | C="See calculations tab"
    B  =Calculations!D98   <- as written in B98  fmt 0.0000%
        values: B=0.0005010811993
[100] A="Calculations – Economic growth version"
[101] A="Year"
    B:AL  entered values: B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37
[102] A="% of schools reached"
    B  entered values: B=0  fmt 0.00%
    C  =$B29/$B$20   <- as written in C102  (pattern 1 of 10 in this row)  fmt 0.00%
        values: C=0.01
    D  =$B30/$B$20   <- as written in D102  (pattern 2 of 10 in this row)  fmt 0.00%
        values: D=0.07125
    E  =$B31/$B$20   <- as written in E102  (pattern 3 of 10 in this row)  fmt 0.00%
        values: E=0.1325
    F  =$B32/$B$20   <- as written in F102  (pattern 4 of 10 in this row)  fmt 0.00%
        values: F=0.19375
    G  =$B33/$B$20   <- as written in G102  (pattern 5 of 10 in this row)  fmt 0.00%
        values: G=0.255
    H  =$B34/$B$20   <- as written in H102  (pattern 6 of 10 in this row)  fmt 0.00%
        values: H=0.31625
    I  =$B35/$B$20   <- as written in I102  (pattern 7 of 10 in this row)  fmt 0.00%
        values: I=0.3775
    J  =$B36/$B$20   <- as written in J102  (pattern 8 of 10 in this row)  fmt 0.00%
        values: J=0.43875
    K  =$B37/$B$20   <- as written in K102  (pattern 9 of 10 in this row)  fmt 0.00%
        values: K=0.5
    L:AL  =$B$28   <- as written in L102  (pattern 10 of 10 in this row)  fmt 0.00%
        values: L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5, V=0.5, W=0.5, X=0.5, Y=0.5, Z=0.5, AA=0.5, AB=0.5, AC=0.5, AD=0.5, AE=0.5, AF=0.5, AG=0.5, AH=0.5, AI=0.5, AJ=0.5, AK=0.5, AL=0.5
[103] A="Total income of country (ignore growth not caused by intervention)"
    B:D  =IFERROR(A103*(1+$B98*#REF!),$B$96)   <- as written in B103  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=4.049173515e+10, C=4.049173515e+10, D=4.049173515e+10
    E  =IFERROR(D103*(1+$B98*A102),$B$96)   <- as written in E103  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: E=4.049173515e+10
    F:AL  =IFERROR(E103*(1+$B98*$B95*B102),$B$96)   <- as written in F103  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: F=4.049173515e+10, G=4.049182597e+10, H=4.049247311e+10, I=4.049367657e+10, J=4.04954364e+10, K=4.049775267e+10, L=4.050062546e+10, M=4.050405488e+10, N=4.050804107e+10, O=4.051258418e+10, P=4.051712781e+10, Q=4.052167194e+10, R=4.052621658e+10, S=4.053076174e+10, T=4.05353074e+10, U=4.053985357e+10, V=4.054440025e+10, W=4.054894744e+10, X=4.055349514e+10, Y=4.055804336e+10, Z=4.056259208e+10, AA=4.056714131e+10, AB=4.057169105e+10, AC=4.05762413e+10, AD=4.058079207e+10, AE=4.058534334e+10, AF=4.058989512e+10, AG=4.059444742e+10, AH=4.059900022e+10, AI=4.060355354e+10, AJ=4.060810736e+10, AK=4.06126617e+10, AL=4.061721655e+10
[104] A="Economic effect of the intervention"
    F:AL  =F103-$B96   <- as written in F104  fmt [$$]#,##0
        values: F=0, G=90825.7005, H=737960.2681, I=1941422.732, J=3701255.053, K=6017522.121, L=8890311.764, M=12319734.75, N=16305924.8, O=20849038.59, P=25392661.91, Q=29936794.81, R=34481437.34, S=39026589.58, T=43572251.57, U=48118423.37, V=52665105.04, W=57212296.63, X=61759998.21, Y=66308209.83, Z=70856931.54, AA=75406163.41, AB=79955905.49, AC=84506157.84, AD=89056920.52, AE=93608193.58, AF=98159977.08, AG=102712271.1, AH=107265075.6, AI=111818390.8, AJ=116372216.6, AK=120926553.2, AL=125481400.5
[106] A="Outputs – Economic growth version"
[107] A="Total discounted costs"
    B  =B89   <- as written in B107  fmt [$$]#,##0
        values: B=33688567.87
[108] A="Total discounted benefit"
    B  =NPV($B$60,104:104)   <- as written in B108  fmt [$$]#,##0
        values: B=730695735.3
[109] A="Benefit-cost ratio"
    B  =B108/B107   <- as written in B109  fmt #,##0.00
        values: B=21.68972389
[111] A="Outputs – Combined"
[112] A="WEIGHTINGS" | B="Vicky" | C="Sam" | D="Average"
[113] A="Income model" | F="Note: The income model has much more evidence behind it. The GDP model suggests much smaller effects. We end up weighting the GDP model more, in large part to make our overall estimate very conservative, and still show that it passes our bar compared to other charities. I expect other models would not be as conservative."
    B:C  ='CEA (Rwanda)'!B111   <- as written in B113  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4, C=0.35
    D  =AVERAGE(B113:C113)   <- as written in D113  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.375
[114] A="GDP model"
    B:C  ='CEA (Rwanda)'!B112   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6, C=0.65
    D  =AVERAGE(B114:C114)   <- as written in D114  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.625
[116] A="Total discounted costs"
    B  =B89   <- as written in B116  fmt [$$]#,##0
        values: B=33688567.87
[117] A="Weighted average economic benefits"
    B  =(B90*D$113)+(B108*D$114)   <- as written in B117  fmt [$$]#,##0.00
        values: B=1920423914
[118] A="Weighted average benefit-cost ratio"
    B  =B117/B116   <- as written in B118  fmt #,##0.00
        values: B=57.00521083
[120] A="Per person % increase in income per year that effect lasts"
    B  =B72*B51*(B118/B91)   <- as written in B120  fmt 0.00%
        values: B=0.01253586331
[121] A="Per person average $ increase in income per year that effect lasts"
    B  =B120*B64   <- as written in B121  fmt #,##0.000
        values: B=20.62776307
[122] A="Number of person years of increased income across affected population"
    B  =B117/B121   <- as written in B122  fmt #,##0
        values: B=93098990.31
[123]
    A  =CONCATENATE("GiveWell moral weight for a ",ROUND(100*B120,2),"% increase in income")   <- as written in A123  (pattern 1 of 2 in this row)
        values: A=GiveWell moral weight for a 1.25% increa…
    B  =B68*(ln(1+B120)/ln(2))   <- as written in B123  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: B=0.007814351366
[124] A="DALY equivalent of increase in income"
    B  =B123*B122   <- as written in B124  fmt 0
        values: B=727508.2221
[125] A="$/DALY equivalent"
    B  =B116/B124   <- as written in B125  fmt [$$]#,##0
        values: B=46.30678643
[126] A="DALYs/$1000"
    B  =B124/(B116/1000)   <- as written in B126  fmt #,##0.00
        values: B=21.59510683
```
