# 2019 Nigeria targets and treatm

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source:" | C="http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_target_and_treatment_figures_2019.xlsx"
[3] B="Summary"
    D,J,M,P  entered values: D=2016, J=2017, M=2018, P=2019
    E:I,K:L,N:O  EMPTY (no value, no formula)
[4] B="State" | D="Total target SAC population" | F="Total treated regardless of STH/SCH" | I="Total treatment coverage regardless of STH/SCH" | J="Total target SAC population" | K="Total treated regardless of STH/SCH" | L="Total treatment coverage regardless of STH/SCH" | M="Total target SAC population" | N="Total treated regardless of STH/SCH" | O="Total treatment coverage regardless of STH/SCH" | P="Total target SAC population" | Q="Total treated regardless of STH/SCH" | R="Total treatment coverage regardless of STH/SCH" | S="Notes"
[5] S="One round of treatment planned in CRS for 2019, the round was originally planned for July 2019 but due to drug unavailability and the end of the academic school year the round was moved to October 2019. 2019 will be the last year DtWI provides technical assistance in CRS."
    B  =B11   <- as written in B5  (pattern 1 of 10 in this row)
        values: B=Cross River
    D  =K32   <- as written in D5  (pattern 2 of 10 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=609696.2295
    F  =N32   <- as written in F5  (pattern 3 of 10 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: F=492306.5506
    I  =O32   <- as written in I5  (pattern 4 of 10 in this row)  fmt 0.0%
        values: I=0.8074620226
    J  =S32   <- as written in J5  (pattern 5 of 10 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=812427.6837
    K:L  =W32   <- as written in K5  (pattern 6 of 10 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=708601, L=0.8722019378
    M  =AB32   <- as written in M5  (pattern 7 of 10 in this row)  fmt #,##0
        values: M=644406.4927
    N:O  =AG32   <- as written in N5  (pattern 8 of 10 in this row)  fmt #,##0
        values: N=0.9010399594, O=
    P  =AO32   <- as written in P5  (pattern 9 of 10 in this row)  fmt #,##0
        values: P=660516.655
    Q:R  =AT32   <- as written in Q5  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=594529, R=0.9000969097
    C,E,G:H  EMPTY (no value, no formula)
[6]
    B  =B34   <- as written in B6  (pattern 1 of 4 in this row)
        values: B=Rivers
    J:L  =R60   <- as written in J6  (pattern 2 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=1859961.09, K=1284401, L=0.6905526179
    M:O  =AH60   <- as written in M6  (pattern 3 of 4 in this row)  fmt #,##0
        values: M=1700793, N=1363127, O=0.8014655517
    P:R  =BC60   <- as written in P6  (pattern 4 of 4 in this row)  fmt #,##0
        values: P=1672029.351, Q=1295267, R=0.7746676212
    C:I  EMPTY (no value, no formula)
[7] S="Includes one MDA conducted in March 2020 to treat 11 LGAS not covered in Nov 2019"
    B  =B62   <- as written in B7  (pattern 1 of 5 in this row)
        values: B=Oyo
    J  =S98   <- as written in J7  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=2029929.142
    K:L  =V98   <- as written in K7  (pattern 3 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=976941, L=0.4812685229
    M:O  =AB98   <- as written in M7  (pattern 4 of 5 in this row)  fmt #,##0
        values: M=901993.5334, N=748629, O=0.8299715822
    P:R  =BC98   <- as written in P7  (pattern 5 of 5 in this row)  fmt #,##0
        values: P=2080676, Q=1616023, R=0.7766817131
    C:I  EMPTY (no value, no formula)
[8]
    B  =B100   <- as written in B8  (pattern 1 of 6 in this row)
        values: B=Ogun
    J  =R123   <- as written in J8  (pattern 2 of 6 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=1369644.541
    K:L  =U123   <- as written in K8  (pattern 3 of 6 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=410030, L=0.2993696451
    M  =AB123   <- as written in M8  (pattern 4 of 6 in this row)  fmt #,##0
        values: M=262211.683
    N:O  =AE123   <- as written in N8  (pattern 5 of 6 in this row)  fmt #,##0
        values: N=166678, O=0.6356619892
    P:R  =BC123   <- as written in P8  (pattern 6 of 6 in this row)  fmt #,##0
        values: P=1235737.608, Q=902881, R=0.7306413546
    C:I  EMPTY (no value, no formula)
[9] B="Total"
    D,I:K,M:N,P:Q  =SUM(D5:D8)   <- as written in D9  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=609696.2295, I=0.8074620226, J=6071962.457, K=3379973, M=3509404.709, N=2278434.901, P=5648959.614, Q=4408700
    F  =SUM(F5:H8)   <- as written in F9  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: F=492306.5506
    L,O,R  =K9/J9   <- as written in L9  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.5566524866, O=0.6492368621, R=0.7804445953
    E,G:H  EMPTY (no value, no formula)
[11] B="Cross River" | D="Prevalence" | F="Endemicity" | I="2016 Target and Treatment:" | Q="2017 Target and Treatment:" | Z="2018 Target and Treatment:" | AL="2019 Treatment and Target"
[12] B="Country administrative structure" | I="Population" | K="MDA: June 2016" | P="Notes" | Q="Population" | T="R1: June 2017" | V="R2" | W="Combined" | Y="Notes" | Z="Population" | AC="R1: May 2018" | AE="R2: October 2018" | AF="Combined" | AK="Notes" | AL="Population" | AN="MDA: October 2019" | AT="Combined" | AV="Notes"
[13] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | H="LF" | I="TOTAL POP 2016" | J="2016 SAC Population" | K="Target: SAC POP 2016" | L="Total Treated (STH)" | M="Total Treated (SCH)" | N="Total Treated regardless of STH/SCH" | O="Treatment Coverage (%)" | P="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Q="TOTAL POP 2018" | R="2017 SAC Population" | S="Target: SAC POP 2017" | T="R1 Total Treated (STH)" | U="R1 Total Treated (SCH)" | V="R2 Total Treated (STH)" | W="Total Treated regardless of STH/SCH" | X="Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="Target: SAC POP 2018" | AC="R1 Total Treated (STH)" | AD="R1 Total Treated (SCH)" | AE="R2 Total Treated (STH)" | AF="Total Treated regardless of STH/SCH" | AG="Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | AL="TOTAL POP 2019" | AM="2019 SAC Population" | AN="No of Treatment Rounds" | AO="Target: SAC POP 2019" | AP="Total Treated (STH)" | AQ="Treatment Coverage (STH)" | AR="Total Treated (SCH)" | AS="Treatment Coverage (SCH)" | AT="Total treated regardless of STH/SCH" | AU="2019 total treatment coverage (%)" | AV="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[14] B="Cross River" | C="Abi" | P="State decided to treat for SCH due to previous prevalence data showing treatment was required" | Y="State decided to treat for SCH due to previous prevalence data showing treatment was required"
    D  entered values: D=0.1767068273  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=1, G=0  fmt 0
    I,U  entered values: I=185358.8022, U=46206  fmt #,##0
    J,R,AA,AM  =I14*0.28   <- as written in J14  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=51900.46461, R=53197.97622, AA=54527.92563, AM=55891.12377
    Q  =I14*1.025   <- as written in Q14  (pattern 2 of 7 in this row)  fmt #,##0
        values: Q=189992.7722
    S  =R14   <- as written in S14  (pattern 3 of 7 in this row)  fmt #,##0
        values: S=53197.97622
    W  =U14   <- as written in W14  (pattern 4 of 7 in this row)  fmt #,##0
        values: W=46206
    X  =W14/S14   <- as written in X14  (pattern 5 of 7 in this row)  fmt 0%
        values: X=0.8685668757
    Z  =Q14*1.025   <- as written in Z14  (pattern 6 of 7 in this row)  fmt #,##0
        values: Z=194742.5915
    AL  =Z14*1.025   <- as written in AL14  (pattern 7 of 7 in this row)  fmt #,##0
        values: AL=199611.1563
    H,K:O,T,V,AB:AK  EMPTY (no value, no formula)
[15] B="Cross River" | C="Akamkpa" | P="No treatment due to community-based LF treatment" | Y="No treatment due to community-based LF treatment" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.3436293436  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I  entered values: I=193452.7767  fmt #,##0
    J,R,AA,AM  =I15*0.28   <- as written in J15  (pattern 1 of 4 in this row)  fmt #,##0
        values: J=54166.77749, R=55520.94692, AA=56908.9706, AM=58331.69486
    Q  =I15*1.025   <- as written in Q15  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=198289.0962
    Z  =Q15*1.025   <- as written in Z15  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=203246.3236
    AL  =Z15*1.025   <- as written in AL15  (pattern 4 of 4 in this row)  fmt #,##0
        values: AL=208327.4817
    H,K:O,S:X,AB:AJ  EMPTY (no value, no formula)
[16] B="Cross River" | C="Akpabuyo"
    D  entered values: D=0.4303278689  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L,T,AN:AP,AT  entered values: I=347408.5449, L=75832, T=95677, AN=1, AO=104753.8814, AP=103712, AT=103712  fmt #,##0
    J,R,AA,AM  =I16*0.28   <- as written in J16  (pattern 1 of 11 in this row)  fmt #,##0
        values: J=97274.39256, R=99706.25238, AA=102198.9087, AM=104753.8814
    K,S,AB  =J16   <- as written in K16  (pattern 2 of 11 in this row)  fmt #,##0
        values: K=97274.39256, S=99706.25238, AB=102198.9087
    N  =L16   <- as written in N16  (pattern 3 of 11 in this row)  fmt #,##0
        values: N=75832
    O  =N16/K16   <- as written in O16  (pattern 4 of 11 in this row)  fmt 0%
        values: O=0.7795679623
    Q  =I16*1.025   <- as written in Q16  (pattern 5 of 11 in this row)  fmt #,##0
        values: Q=356093.7585
    W,AF  =T16   <- as written in W16  (pattern 6 of 11 in this row)  fmt #,##0
        values: W=95677, AF=91109
    X,AG  =W16/S16   <- as written in X16  (pattern 7 of 11 in this row)  fmt 0%
        values: X=0.9595887692, AG=0.8914870146
    Z  =Q16*1.025   <- as written in Z16  (pattern 8 of 11 in this row)  fmt #,##0
        values: Z=364996.1025
    AC  entered values: AC=91109  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z16*1.025   <- as written in AL16  (pattern 9 of 11 in this row)  fmt #,##0
        values: AL=374121.005
    AQ  =AP16/AO16   <- as written in AQ16  (pattern 10 of 11 in this row)  fmt 0%
        values: AQ=0.9900540067
    AU  =AT16/AO16   <- as written in AU16  (pattern 11 of 11 in this row)  fmt 0%
        values: AU=0.9900540067
    H,M,P,U:V,Y,AD:AE,AH:AK,AR:AS  EMPTY (no value, no formula)
[17] B="Cross River" | C="Bakasi"
    D  entered values: D=0.4475806452  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L,T,AN:AP,AT  entered values: I=41455.53796, L=11480, T=16878, AN=1, AO=12500.06245, AP=14240, AT=14240  fmt #,##0
    J,R,AA,AM  =I17*0.28   <- as written in J17  (pattern 1 of 10 in this row)  fmt #,##0
        values: J=11607.55063, R=11897.7394, AA=12195.18288, AM=12500.06245
    K,S,AB  =J17   <- as written in K17  (pattern 2 of 10 in this row)  fmt #,##0
        values: K=11607.55063, S=11897.7394, AB=12195.18288
    N,W,AF  =K17   <- as written in N17  (pattern 3 of 10 in this row)  fmt #,##0
        values: N=11607.55063, W=16878, AF=13760
    O  =N17/K17   <- as written in O17  (pattern 4 of 10 in this row)  fmt 0%
        values: O=1
    Q  =I17*1.025   <- as written in Q17  (pattern 5 of 10 in this row)  fmt #,##0
        values: Q=42491.92641
    X,AG  =W17/S17   <- as written in X17  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1.418588812, AG=1.128314363
    Z  =Q17*1.025   <- as written in Z17  (pattern 7 of 10 in this row)  fmt #,##0
        values: Z=43554.22457
    AC  entered values: AC=13760  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z17*1.025   <- as written in AL17  (pattern 8 of 10 in this row)  fmt #,##0
        values: AL=44643.08019
    AQ  =AP17/AO17   <- as written in AQ17  (pattern 9 of 10 in this row)  fmt 0%
        values: AQ=1.139194308
    AU  =AT17/AO17   <- as written in AU17  (pattern 10 of 10 in this row)  fmt 0%
        values: AU=1.139194308
    H,M,P,U:V,Y,AD:AE,AH:AK,AR:AS  EMPTY (no value, no formula)
[18] B="Cross River" | C="Bekwara"
    D  entered values: D=0.1621621622  fmt 0.0%
    E  entered values: E=0.2239382239  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U,AN:AO,AR,AT  entered values: I=135461.1066, M=29541, U=36430, AN=1, AO=40845.50282, AR=38058, AT=38058  fmt #,##0
    J,R,AA,AM  =I18*0.28   <- as written in J18  (pattern 1 of 9 in this row)  fmt #,##0
        values: J=37929.10986, R=38877.3376, AA=39849.27104, AM=40845.50282
    K,N,S,AB  =J18   <- as written in K18  (pattern 2 of 9 in this row)  fmt #,##0
        values: K=37929.10986, N=29541, S=38877.3376, AB=39849.27104
    O,AS  =N18/K18   <- as written in O18  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.7788477006, AS=0.9317549637
    Q  =I18*1.025   <- as written in Q18  (pattern 4 of 9 in this row)  fmt #,##0
        values: Q=138847.6343
    W,AF  =U18   <- as written in W18  (pattern 5 of 9 in this row)  fmt #,##0
        values: W=36430, AF=35449
    X,AG  =W18/S18   <- as written in X18  (pattern 6 of 9 in this row)  fmt 0%
        values: X=0.9370497633, AG=0.8895771258
    Z  =Q18*1.025   <- as written in Z18  (pattern 7 of 9 in this row)  fmt #,##0
        values: Z=142318.8252
    AD  entered values: AD=35449  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z18*1.025   <- as written in AL18  (pattern 8 of 9 in this row)  fmt #,##0
        values: AL=145876.7958
    AU  =AT18/AO18   <- as written in AU18  (pattern 9 of 9 in this row)  fmt 0%
        values: AU=0.9317549637
    H,L,P,T,V,Y,AC,AE,AH:AK,AP:AQ  EMPTY (no value, no formula)
[19] B="Cross River" | C="Biase" | P="State decided to treat for SCH due to previous prevalence data showing treatment was required" | Y="State decided to treat for SCH due to previous prevalence data showing treatment was required" | AV="No treatment due to community-based LF treatment"
    D  entered values: D=0.3409961686  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,M,U  entered values: I=216568.5434, M=44179, U=56885  fmt #,##0
    J,R,AA,AM  =I19*0.28   <- as written in J19  (pattern 1 of 8 in this row)  fmt #,##0
        values: J=60639.19216, R=62155.17197, AA=63709.05127, AM=65301.77755
    K,N,S  =J19   <- as written in K19  (pattern 2 of 8 in this row)  fmt #,##0
        values: K=60639.19216, N=44179, S=62155.17197
    O  =N19/K19   <- as written in O19  (pattern 3 of 8 in this row)  fmt 0%
        values: O=0.7285552202
    Q  =I19*1.025   <- as written in Q19  (pattern 4 of 8 in this row)  fmt #,##0
        values: Q=221982.757
    W  =U19   <- as written in W19  (pattern 5 of 8 in this row)  fmt #,##0
        values: W=56885
    X  =W19/S19   <- as written in X19  (pattern 6 of 8 in this row)  fmt 0%
        values: X=0.9152094379
    Z  =Q19*1.025   <- as written in Z19  (pattern 7 of 8 in this row)  fmt #,##0
        values: Z=227532.326
    AL  =Z19*1.025   <- as written in AL19  (pattern 8 of 8 in this row)  fmt #,##0
        values: AL=233220.6341
    H,L,T,V,AB:AK  EMPTY (no value, no formula)
[20] B="Cross River" | C="Boki" | Y="Requires treatment every other year for SCH" | AV="Alternate treatment rounds due to low prevalence of SCH. Skipped treatment in 2018 and missed treatment in 2019 due to insufficient drugs"
    D  entered values: D=0.171875  fmt 0.0%
    E  entered values: E=0.0234375  fmt 0%
    F:G  entered values: F=1, G=1  fmt 0
    I,U,AN  entered values: I=238276.2171, U=52274, AN=1  fmt #,##0
    J,R,AA,AM  =I20*0.28   <- as written in J20  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=66717.3408, R=68385.27432, AA=70094.90618, AM=71847.27883
    Q  =I20*1.025   <- as written in Q20  (pattern 2 of 7 in this row)  fmt #,##0
        values: Q=244233.1226
    S  =R20   <- as written in S20  (pattern 3 of 7 in this row)  fmt #,##0
        values: S=68385.27432
    W  =U20   <- as written in W20  (pattern 4 of 7 in this row)  fmt #,##0
        values: W=52274
    X  =W20/S20   <- as written in X20  (pattern 5 of 7 in this row)  fmt 0%
        values: X=0.764404333
    Z  =Q20*1.025   <- as written in Z20  (pattern 6 of 7 in this row)  fmt #,##0
        values: Z=250338.9506
    AL  =Z20*1.025   <- as written in AL20  (pattern 7 of 7 in this row)  fmt #,##0
        values: AL=256597.4244
    H,K:P,T,V,AB:AK  EMPTY (no value, no formula)
[21] B="Cross River" | C="Calabar South" | P="No treatment due to community-based LF treatment" | Y="No treatment due to community-based LF treatment" | AK="No treatment due to community-based LF treatment" | AV="No treatment due to community-based LF treatment"
    D  entered values: D=0.2339089482  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I  entered values: I=245302.6012  fmt #,##0
    J,R,AA,AM  =I21*0.28   <- as written in J21  (pattern 1 of 4 in this row)  fmt #,##0
        values: J=68684.72834, R=70401.84655, AA=72161.89271, AM=73965.94003
    Q  =I21*1.025   <- as written in Q21  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=251435.1662
    Z  =Q21*1.025   <- as written in Z21  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=257721.0454
    AL  =Z21*1.025   <- as written in AL21  (pattern 4 of 4 in this row)  fmt #,##0
        values: AL=264164.0715
    H,K:O,S:X,AB:AJ  EMPTY (no value, no formula)
[22] B="Cross River" | C="Calabar Municipal" | Y="State decided to treat for STH due to previous prevalence data showing treatment was required"
    D  entered values: D=0.2188841202  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,V,AN:AP,AT  entered values: I=229636.9266, V=45925, AN=1, AO=69242.27894, AP=32257, AT=32257  fmt #,##0
    J,R,AA,AM  =I22*0.28   <- as written in J22  (pattern 1 of 8 in this row)  fmt #,##0
        values: J=64298.33943, R=65905.79792, AA=67553.44287, AM=69242.27894
    Q  =I22*1.025   <- as written in Q22  (pattern 2 of 8 in this row)  fmt #,##0
        values: Q=235377.8497
    S,W,AB,AF  =R22   <- as written in S22  (pattern 3 of 8 in this row)  fmt #,##0
        values: S=65905.79792, W=45925, AB=67553.44287, AF=60093
    X,AG  =W22/S22   <- as written in X22  (pattern 4 of 8 in this row)  fmt 0%
        values: X=0.6968279188, AG=0.889562359
    Z  =Q22*1.025   <- as written in Z22  (pattern 5 of 8 in this row)  fmt #,##0
        values: Z=241262.296
    AE  entered values: AE=60093  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z22*1.025   <- as written in AL22  (pattern 6 of 8 in this row)  fmt #,##0
        values: AL=247293.8534
    AQ  =AP22/AO22   <- as written in AQ22  (pattern 7 of 8 in this row)  fmt 0%
        values: AQ=0.4658569951
    AU  =AT22/AO22   <- as written in AU22  (pattern 8 of 8 in this row)  fmt 0%
        values: AU=0.4658569951
    H,K:P,T:U,AC:AD,AH:AK,AR:AS  EMPTY (no value, no formula)
[23] B="Cross River" | C="Etung"
    D  entered values: D=0.2123552124  fmt 0.0%
    E  entered values: E=0.003861003861  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L,T,AN:AP,AT  entered values: I=102657.6601, L=12011, T=25283, AN=1, AO=30954.30009, AP=28770, AT=28770  fmt #,##0
    J,R,AA,AM  =I23*0.28   <- as written in J23  (pattern 1 of 11 in this row)  fmt #,##0
        values: J=28744.14483, R=29462.74845, AA=30199.31716, AM=30954.30009
    K,S,AB  =J23   <- as written in K23  (pattern 2 of 11 in this row)  fmt #,##0
        values: K=28744.14483, S=29462.74845, AB=30199.31716
    N  =L23   <- as written in N23  (pattern 3 of 11 in this row)  fmt #,##0
        values: N=12011
    O  =N23/K23   <- as written in O23  (pattern 4 of 11 in this row)  fmt 0%
        values: O=0.4178590134
    Q  =I23*1.025   <- as written in Q23  (pattern 5 of 11 in this row)  fmt #,##0
        values: Q=105224.1016
    W,AF  =T23   <- as written in W23  (pattern 6 of 11 in this row)  fmt #,##0
        values: W=25283, AF=26575
    X,AG  =W23/S23   <- as written in X23  (pattern 7 of 11 in this row)  fmt 0%
        values: X=0.8581344691, AG=0.8799867844
    Z  =Q23*1.025   <- as written in Z23  (pattern 8 of 11 in this row)  fmt #,##0
        values: Z=107854.7041
    AC  entered values: AC=26575  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z23*1.025   <- as written in AL23  (pattern 9 of 11 in this row)  fmt #,##0
        values: AL=110551.0718
    AQ  =AP23/AO23   <- as written in AQ23  (pattern 10 of 11 in this row)  fmt 0%
        values: AQ=0.92943468
    AU  =AT23/AO23   <- as written in AU23  (pattern 11 of 11 in this row)  fmt 0%
        values: AU=0.92943468
    H,M,P,U:V,Y,AD:AE,AH:AK,AR:AS  EMPTY (no value, no formula)
[24] B="Cross River" | C="Ikom"
    D  entered values: D=0.1724137931  fmt 0.0%
    E  entered values: E=0.003831417625  fmt 0%
    F:G  entered values: F=1, G=0  fmt 0
    I  entered values: I=207863.9685  fmt #,##0
    J,R,AA,AM  =I24*0.28   <- as written in J24  (pattern 1 of 4 in this row)  fmt #,##0
        values: J=58201.91119, R=59656.95897, AA=61148.38295, AM=62677.09252
    Q  =I24*1.025   <- as written in Q24  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=213060.5678
    Z  =Q24*1.025   <- as written in Z24  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=218387.0819
    AL  =Z24*1.025   <- as written in AL24  (pattern 4 of 4 in this row)  fmt #,##0
        values: AL=223846.759
    H,K:P,S:Y,AB:AK  EMPTY (no value, no formula)
[25] B="Cross River" | C="Obanliku"
    D  entered values: D=0.1967871486  fmt 0.0%
    E  entered values: E=0.2369477912  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,L:M,T:U,AN:AO,AR,AT  entered values: I=141224.0473, L=35032, M=35032, T=38937, U=38937, AN=1, AO=42583.1987, AR=35628, AT=35628  fmt #,##0
    J,R,AA,AM  =I25*0.28   <- as written in J25  (pattern 1 of 9 in this row)  fmt #,##0
        values: J=39542.73323, R=40531.30156, AA=41544.5841, AM=42583.1987
    K,S,AB  =J25   <- as written in K25  (pattern 2 of 9 in this row)  fmt #,##0
        values: K=39542.73323, S=40531.30156, AB=41544.5841
    N,W,AF  =L25   <- as written in N25  (pattern 3 of 9 in this row)  fmt #,##0
        values: N=35032, W=38937, AF=38893
    O,AS  =N25/K25   <- as written in O25  (pattern 4 of 9 in this row)  fmt 0%
        values: O=0.8859276316, AS=0.8366680072
    Q  =I25*1.025   <- as written in Q25  (pattern 5 of 9 in this row)  fmt #,##0
        values: Q=144754.6484
    X,AG  =W25/S25   <- as written in X25  (pattern 6 of 9 in this row)  fmt 0%
        values: X=0.9606649305, AG=0.9361749754
    Z  =Q25*1.025   <- as written in Z25  (pattern 7 of 9 in this row)  fmt #,##0
        values: Z=148373.5146
    AC:AD  entered values: AC=38861, AD=38893  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z25*1.025   <- as written in AL25  (pattern 8 of 9 in this row)  fmt #,##0
        values: AL=152082.8525
    AU  =AT25/AO25   <- as written in AU25  (pattern 9 of 9 in this row)  fmt 0%
        values: AU=0.8366680072
    H,P,V,Y,AE,AH:AK,AP:AQ  EMPTY (no value, no formula)
[26] B="Cross River" | C="Obubra"
    D  entered values: D=0.125  fmt 0.0%
    E  entered values: E=0.003787878788  fmt 0%
    F:G  entered values: F=1, G=0  fmt 0
    I  entered values: I=220742.8991  fmt #,##0
    J,R,AA,AM  =I26*0.28   <- as written in J26  (pattern 1 of 4 in this row)  fmt #,##0
        values: J=61808.01176, R=63353.21205, AA=64937.04235, AM=66560.46841
    Q  =I26*1.025   <- as written in Q26  (pattern 2 of 4 in this row)  fmt #,##0
        values: Q=226261.4716
    Z  =Q26*1.025   <- as written in Z26  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=231918.0084
    AL  =Z26*1.025   <- as written in AL26  (pattern 4 of 4 in this row)  fmt #,##0
        values: AL=237715.9586
    H,K:P,S:Y,AB:AK  EMPTY (no value, no formula)
[27] B="Cross River" | C="Obudu"
    D  entered values: D=0.1304347826  fmt 0.0%
    E  entered values: E=0.3280632411  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U,AN:AO,AR,AT  entered values: I=204949.216, M=49807, U=52173, AN=1, AO=61798.20902, AR=50493, AT=50493  fmt #,##0
    J,R,AA,AM  =I27*0.28   <- as written in J27  (pattern 1 of 9 in this row)  fmt #,##0
        values: J=57385.78049, R=58820.425, AA=60290.93563, AM=61798.20902
    K,N,S,AB  =J27   <- as written in K27  (pattern 2 of 9 in this row)  fmt #,##0
        values: K=57385.78049, N=49807, S=58820.425, AB=60290.93563
    O,AS  =N27/K27   <- as written in O27  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.8679327801, AS=0.8170625137
    Q  =I27*1.025   <- as written in Q27  (pattern 4 of 9 in this row)  fmt #,##0
        values: Q=210072.9464
    W,AF  =U27   <- as written in W27  (pattern 5 of 9 in this row)  fmt #,##0
        values: W=52173, AF=58283
    X,AG  =W27/S27   <- as written in X27  (pattern 6 of 9 in this row)  fmt 0%
        values: X=0.8869878108, AG=0.9666958954
    Z  =Q27*1.025   <- as written in Z27  (pattern 7 of 9 in this row)  fmt #,##0
        values: Z=215324.7701
    AD  entered values: AD=58283  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z27*1.025   <- as written in AL27  (pattern 8 of 9 in this row)  fmt #,##0
        values: AL=220707.8893
    AU  =AT27/AO27   <- as written in AU27  (pattern 9 of 9 in this row)  fmt 0%
        values: AU=0.8170625137
    H,L,P,T,V,Y,AC,AE,AH:AK,AP:AQ  EMPTY (no value, no formula)
[28] B="Cross River" | C="Odukpani"
    D  entered values: D=0.5020242915  fmt 0.0%
    E  entered values: E=0.008097165992  fmt 0%
    F:G  entered values: F=3, G=0  fmt 0
    I,L,T,V,AN:AP,AT  entered values: I=246344.59, L=68773, T=70575, V=67530, AN=2, AO=74280.13026, AP=76143, AT=76143  fmt #,##0
    J,R,AA,AM  =I28*0.28   <- as written in J28  (pattern 1 of 11 in this row)  fmt #,##0
        values: J=68976.48521, R=70700.89734, AA=72468.41977, AM=74280.13026
    K,S,AB  =J28   <- as written in K28  (pattern 2 of 11 in this row)  fmt #,##0
        values: K=68976.48521, S=70700.89734, AB=72468.41977
    N  =L28   <- as written in N28  (pattern 3 of 11 in this row)  fmt #,##0
        values: N=68773
    O  =N28/K28   <- as written in O28  (pattern 4 of 11 in this row)  fmt 0%
        values: O=0.9970499337
    Q  =I28*1.025   <- as written in Q28  (pattern 5 of 11 in this row)  fmt #,##0
        values: Q=252503.2048
    W,AF  =T28   <- as written in W28  (pattern 6 of 11 in this row)  fmt #,##0
        values: W=70575, AF=72430
    X,AG  =W28/S28   <- as written in X28  (pattern 7 of 11 in this row)  fmt 0%
        values: X=0.9982192965, AG=0.9994698412
    Z  =Q28*1.025   <- as written in Z28  (pattern 8 of 11 in this row)  fmt #,##0
        values: Z=258815.7849
    AC,AE  entered values: AC=72430, AE=51560  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z28*1.025   <- as written in AL28  (pattern 9 of 11 in this row)  fmt #,##0
        values: AL=265286.1795
    AQ  =AP28/AO28   <- as written in AQ28  (pattern 10 of 11 in this row)  fmt 0%
        values: AQ=1.025078978
    AU  =AT28/AO28   <- as written in AU28  (pattern 11 of 11 in this row)  fmt 0%
        values: AU=1.025078978
    H,M,P,U,Y,AD,AH:AK,AR:AS  EMPTY (no value, no formula)
[29] B="Cross River" | C="Ogoja"
    D  entered values: D=0.126984127  fmt 0.0%
    E  entered values: E=0.123015873  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U,AN:AO,AR,AT  entered values: I=220047.8132, M=49926, U=46569, AN=1, AO=66350.87959, AR=80903, AT=80903  fmt #,##0
    J,R,AA,AM  =I29*0.28   <- as written in J29  (pattern 1 of 9 in this row)  fmt #,##0
        values: J=61613.3877, R=63153.7224, AA=64732.56546, AM=66350.87959
    K,N,S,AB  =J29   <- as written in K29  (pattern 2 of 9 in this row)  fmt #,##0
        values: K=61613.3877, N=49926, S=63153.7224, AB=64732.56546
    O,AS  =N29/K29   <- as written in O29  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.8103109058, AS=1.219320686
    Q  =I29*1.025   <- as written in Q29  (pattern 4 of 9 in this row)  fmt #,##0
        values: Q=225549.0086
    W,AF  =U29   <- as written in W29  (pattern 5 of 9 in this row)  fmt #,##0
        values: W=46569, AF=53201
    X,AG  =W29/S29   <- as written in X29  (pattern 6 of 9 in this row)  fmt 0%
        values: X=0.7373912136, AG=0.8218583587
    Z  =Q29*1.025   <- as written in Z29  (pattern 7 of 9 in this row)  fmt #,##0
        values: Z=231187.7338
    AD  entered values: AD=53201  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z29*1.025   <- as written in AL29  (pattern 8 of 9 in this row)  fmt #,##0
        values: AL=236967.4271
    AU  =AT29/AO29   <- as written in AU29  (pattern 9 of 9 in this row)  fmt 0%
        values: AU=1.219320686
    H,L,P,T,V,Y,AC,AE,AH:AK,AP:AQ  EMPTY (no value, no formula)
[30] B="Cross River" | C="Yakur" | AK="State decided to stop treatment for SCH, due to previous prevalence data showing treatment was not required. State continued to treat for STH"
    D  entered values: D=0.3147410359  fmt 0.0%
    E  entered values: E=0.003984063745  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L:M,T:U,AN:AP,AT  entered values: I=251472.6087, L=53389, M=48714, T=55595, U=53929, AN=1, AO=75826.37853, AP=73146, AT=73146  fmt #,##0
    J,R,AA,AM  =I30*0.28   <- as written in J30  (pattern 1 of 11 in this row)  fmt #,##0
        values: J=70412.33044, R=72172.6387, AA=73976.95467, AM=75826.37853
    K,S,AB  =J30   <- as written in K30  (pattern 2 of 11 in this row)  fmt #,##0
        values: K=70412.33044, S=72172.6387, AB=73976.95467
    N  =L30   <- as written in N30  (pattern 3 of 11 in this row)  fmt #,##0
        values: N=53389
    O  =N30/K30   <- as written in O30  (pattern 4 of 11 in this row)  fmt 0%
        values: O=0.758233674
    Q  =I30*1.025   <- as written in Q30  (pattern 5 of 11 in this row)  fmt #,##0
        values: Q=257759.4239
    W,AF  =T30   <- as written in W30  (pattern 6 of 11 in this row)  fmt #,##0
        values: W=55595, AF=71172
    X,AG  =W30/S30   <- as written in X30  (pattern 7 of 11 in this row)  fmt 0%
        values: X=0.7703057696, AG=0.9620833991
    Z  =Q30*1.025   <- as written in Z30  (pattern 8 of 11 in this row)  fmt #,##0
        values: Z=264203.4095
    AC  entered values: AC=71172  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z30*1.025   <- as written in AL30  (pattern 9 of 11 in this row)  fmt #,##0
        values: AL=270808.4948
    AQ  =AP30/AO30   <- as written in AQ30  (pattern 10 of 11 in this row)  fmt 0%
        values: AQ=0.9646511071
    AU  =AT30/AO30   <- as written in AU30  (pattern 11 of 11 in this row)  fmt 0%
        values: AU=0.9646511071
    H,P,V,Y,AD:AE,AH:AJ,AR:AS  EMPTY (no value, no formula)
[31] B="Cross River" | C="Yala"
    D  entered values: D=0.1340996169  fmt 0.0%
    E  entered values: E=0.153256705  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U,AN:AO,AR,AT  entered values: I=269896.8656, M=62209, U=69194, AN=1, AO=81381.83318, AR=61179, AT=61179  fmt #,##0
    J,R,AA,AM  =I31*0.28   <- as written in J31  (pattern 1 of 9 in this row)  fmt #,##0
        values: J=75571.12235, R=77460.40041, AA=79396.91042, AM=81381.83318
    K,N,S,AB  =J31   <- as written in K31  (pattern 2 of 9 in this row)  fmt #,##0
        values: K=75571.12235, N=62209, S=77460.40041, AB=79396.91042
    O,AS  =N31/K31   <- as written in O31  (pattern 3 of 9 in this row)  fmt 0%
        values: O=0.82318481, AS=0.7517525424
    Q  =I31*1.025   <- as written in Q31  (pattern 4 of 9 in this row)  fmt #,##0
        values: Q=276644.2872
    W,AF  =U31   <- as written in W31  (pattern 5 of 9 in this row)  fmt #,##0
        values: W=69194, AF=59671
    X,AG  =W31/S31   <- as written in X31  (pattern 6 of 9 in this row)  fmt 0%
        values: X=0.8932822401, AG=0.7515531736
    Z  =Q31*1.025   <- as written in Z31  (pattern 7 of 9 in this row)  fmt #,##0
        values: Z=283560.3944
    AD  entered values: AD=59671  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AL  =Z31*1.025   <- as written in AL31  (pattern 8 of 9 in this row)  fmt #,##0
        values: AL=290649.4042
    AU  =AT31/AO31   <- as written in AU31  (pattern 9 of 9 in this row)  fmt 0%
        values: AU=0.7517525424
    H,L,P,T,V,Y,AC,AE,AH:AK,AP:AQ  EMPTY (no value, no formula)
[32] AV="One round of treatment planned in CRS for 2019, the round was originally planned for July 2019 but due to drug unavailability and the end of the academic school year the round was moved to October 2019. 2019 will be the last year DtWI provides technical assistance in CRS."
    I:N,Q,S:W,Z:AF,AL:AM,AO:AP,AR,AT  =SUM(I14:I31)   <- as written in I32  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=3698120.725, J=1035473.803, K=609696.2295, L=256517, M=319408, N=492306.5506, Q=3790573.743, S=812427.6837, T=302945, U=452597, V=113455, W=708601, Z=3885338.087, AA=1087894.664, AB=644406.4927, AC=313907, AD=245497, AE=111653, AF=580636, AL=3982471.539, AM=1115092.031, AO=660516.655, AP=328268, AR=266261, AT=594529
    O  =N32/K32   <- as written in O32  (pattern 2 of 7 in this row)  fmt 0%
        values: O=0.8074620226
    R  =Q32*0.28   <- as written in R32  (pattern 3 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: R=1061360.648
    X,AG  =W32/S32   <- as written in X32  (pattern 4 of 7 in this row)  fmt 0%
        values: X=0.8722019378, AG=0.9010399594
    AQ  =AP32/(AO16+AO17+AO22+AO23+AO28+AO30)   <- as written in AQ32  (pattern 5 of 7 in this row)  fmt 0%
        values: AQ=0.8931076587
    AS  =AR32/(AO18+AO25+AO27+AO29+AO31)   <- as written in AS32  (pattern 6 of 7 in this row)  fmt 0%
        values: AS=0.90886586
    AU  =AT32/AO32   <- as written in AU32  (pattern 7 of 7 in this row)  fmt 0%
        values: AU=0.9000969097
    P,Y,AH:AK,AN  EMPTY (no value, no formula)
[34] B="Rivers" | D="Prevalence" | F="Endemicity" | Q="2017 Target and Treatment" | Z="2018 Target and Treatment" | AL="2019 Treatment and Target"
[35] B="Country administrative structure" | Q="Population" | R="R1 MDA: June 2017" | Y="Notes" | Z="Population" | AB="R1 MDA: June 2018" | AE="R2: November 2018" | AH="Combined" | AK="Notes" | AL="Population" | AN="R1 MDA: July 2019" | AV="R2 MDA: November" | BC="Combined" | BF="Notes"
[36] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | H="LF" | Q="TOTAL POP 2017" | R="R1 Target: SAC POP 2017" | S="Total Treated (STH)" | T="2017 Total Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="R1 Target: SAC POP 2018" | AC="R1: Total treated (STH)" | AD="R1: Treatment Coverage" | AE="R2 Target: SAC POP 2018" | AF="R2: Total treated (STH)" | AG="R2: Treatment Coverage" | AH="2018 Total Target" | AI="2018 Total SAC Treated" | AJ="2018 Total Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | AL="TOTAL POP 2019" | AM="2019 SAC Population" | AN="No of Treatment Rounds" | AO="R1 Target: SAC POP 2019" | AP="R1: Total Treated (STH)" | AQ="R1: Treatment Coverage (STH)" | AR="Does not treat for SCH" | AV="R2 Target: SAC POP 2019" | AW="R2: Total Treated (STH)" | AX="R2: Treatment Coverage (STH)" | AY="Does not treat for SCH" | BC="2019 Total target" | BD="2019 Total SAC treated (STH)" | BE="2019 Total treatment coverage (STH)" | BF="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[37] B="Rivers" | C="Abua/Odual"
    D  entered values: D=0.859437751  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=0  fmt 0
    Q:S,Z,AB:AC,AE,AM:AP,AW,BD  entered values: Q=371304.7791, R=103965.3382, S=90525, Z=380587.3986, AB=106564, AC=97837, AE=106564, AM=109228.5834, AN=2, AO=109228, AP=65074, AW=93032, BD=93032  fmt #,##0
    T,AD,AG,AJ,AQ,AX,BE  =S37/R37   <- as written in T37  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.8707228929, AD=0.9181055516, AG=0.4246274539, AJ=0.9181055516, AQ=0.5957629912, AX=0.8517230014, BE=0.8517184523
    AA  =Z37*0.28   <- as written in AA37  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=106564.4716
    AF  entered values: AF=45250
    AH:AI  =AB37   <- as written in AH37  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=106564, AI=97837
    AL  =Z37*1.025   <- as written in AL37  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=390102.0836
    AV  =AO37   <- as written in AV37  (pattern 5 of 6 in this row)  fmt #,##0
        values: AV=109228
    BC  =AM37   <- as written in BC37  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=109228.5834
    I:P,U:Y,AK,AR:AU,AY:BB  EMPTY (no value, no formula)
[38] B="Rivers" | C="Ahoada East" | BF="No R1 - Community treatment for LF"
    D  entered values: D=0.6036363636  fmt 0.0%
    E  entered values: E=0.003636363636  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AB,AE,AM:AN,AV:AW,BD  entered values: Q=218786.5139, R=61260.2239, Z=224256.1768, AB=62792, AE=62792, AM=64361.52273, AN=2, AV=64361.52273, AW=50193, BD=50296  fmt #,##0
    S,AC,AF  entered values: S=60152, AC=62325, AF=51924
    T,AD,AG,AJ,AX  =S38/R38   <- as written in T38  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.9819095682, AD=0.9925627468, AG=0.8269206268, AJ=0.9925627468, AX=0.7798603555
    AA  =Z38*0.28   <- as written in AA38  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=62791.7295
    AH:AI  =AB38   <- as written in AH38  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=62792, AI=62325
    AL  =Z38*1.025   <- as written in AL38  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=229862.5812
    BC  =AM38   <- as written in BC38  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=64361.52273
    BE  =BD38/AM38   <- as written in BE38  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.7814606905
    I:P,U:Y,AK,AO:AU,AY:BB  EMPTY (no value, no formula)
[39] B="Rivers" | C="Ahoada West"
    D  entered values: D=0.4379844961  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB,AM:AP,BD  entered values: Q=327267.2146, R=91634.82009, Z=335448.895, AB=93926, AM=96273.83286, AN=1, AO=96274, AP=80551, BD=80551  fmt #,##0
    S,AC  entered values: S=87566, AC=88397
    T,AD,AJ,AQ  =S39/R39   <- as written in T39  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.9555974455, AD=0.9411345101, AJ=0.9411345101, AQ=0.8366848786
    AA  =Z39*0.28   <- as written in AA39  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=93925.6906
    AH:AI  =AB39   <- as written in AH39  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=93926, AI=88397
    AL  =Z39*1.025   <- as written in AL39  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=343835.1174
    BC  =AM39   <- as written in BC39  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=96273.83286
    BE  =BD39/AM39   <- as written in BE39  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.8366863311
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[40] B="Rivers" | C="Akuku Toro" | BF="Why as % coverage so low?"
    D  entered values: D=0.3103448276  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AB,AM:AP,BD  entered values: Q=204693.3911, R=57314.14952, Z=209810.7259, AB=58747, AM=60215.67834, AN=1, AO=60216, AP=16494, BD=16494  fmt #,##0
    S,AC  entered values: S=18805, AC=39579
    T,AD,AJ,AQ  =S40/R40   <- as written in T40  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.3281039701, AD=0.6737195091, AJ=0.6737195091, AQ=0.2739139099
    AA  =Z40*0.28   <- as written in AA40  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=58747.00326
    AH:AI  =AB40   <- as written in AH40  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=58747, AI=39579
    AL  =Z40*1.025   <- as written in AL40  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=215055.9941
    BC  =AM40   <- as written in BC40  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=60215.67834
    BE  =BD40/AM40   <- as written in BE40  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.2739153731
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[41] B="Rivers" | C="Andoni" | AK="No first round treatment due to community-based LF treatment" | BF="No R1 - Community treatment for LF"
    D  entered values: D=0.7520661157  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE,AM:AN,AV:AW,BD  entered values: Q=276862.0936, R=77521.3862, Z=283783.6459, AE=79459, AM=81445.90638, AN=2, AV=81446, AW=55940, BD=55794  fmt #,##0
    S,AF  entered values: S=75641, AF=53658
    T,AG,AJ,AX  =S41/R41   <- as written in T41  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.9757436458, AG=0.6752916598, AJ=0.6752916598, AX=0.6868354493
    AA  =Z41*0.28   <- as written in AA41  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=79459.42086
    AH:AI  =AE41   <- as written in AH41  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=79459, AI=53658
    AL  =Z41*1.025   <- as written in AL41  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=290878.2371
    BC  =AM41   <- as written in BC41  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=81445.90638
    BE  =BD41/AM41   <- as written in BE41  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.6850436379
    I:P,U:Y,AB:AD,AO:AU,AY:BB  EMPTY (no value, no formula)
[42] B="Rivers" | C="Asari-Toru"
    D  entered values: D=0.2880658436  fmt 0.0%
    E  entered values: E=0.004115226337  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AB,AM:AP,BD  entered values: Q=288790.2734, R=80861.27655, Z=296010.0302, AB=82883, AM=84954.87867, AN=1, AO=84955, AP=49879, BD=49879  fmt #,##0
    S,AC  entered values: S=11324, AC=35236
    T,AD,AJ,AQ  =S42/R42   <- as written in T42  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.1400423105, AD=0.4251293993, AJ=0.4251293993, AQ=0.5871225943
    AA  =Z42*0.28   <- as written in AA42  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=82882.80846
    AH:AI  =AB42   <- as written in AH42  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=82883, AI=35236
    AL  =Z42*1.025   <- as written in AL42  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=303410.281
    BC  =AM42   <- as written in BC42  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=84954.87867
    BE  =BD42/AM42   <- as written in BE42  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.5871234328
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[43] B="Rivers" | C="Bonny" | BF="No R1 - Community treatment for LF"
    D  entered values: D=0.526119403  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AB,AE,AM:AN,AV:AW,BD  entered values: Q=282568.3585, R=79119.14037, Z=289632.5674, AB=81097, AE=81097, AM=83124.54685, AN=2, AV=83124.54685, AW=71319, BD=71173  fmt #,##0
    S,AC,AF  entered values: S=22721, AC=51738, AF=67435
    T,AD,AG,AJ,AX  =S43/R43   <- as written in T43  (pattern 1 of 7 in this row)  fmt 0%
        values: T=0.2871745054, AD=0.6379767439, AG=0.8315350753, AJ=0.8315350753, AX=0.8579776096
    AA  =Z43*0.28   <- as written in AA43  (pattern 2 of 7 in this row)  fmt #,##0
        values: AA=81097.11888
    AH  =AB43   <- as written in AH43  (pattern 3 of 7 in this row)  fmt #,##0
        values: AH=81097
    AI  =AF43   <- as written in AI43  (pattern 4 of 7 in this row)  fmt #,##0
        values: AI=67435
    AL  =Z43*1.025   <- as written in AL43  (pattern 5 of 7 in this row)  fmt #,##0
        values: AL=296873.3816
    BC  =AM43   <- as written in BC43  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=83124.54685
    BE  =BD43/AM43   <- as written in BE43  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.856221209
    I:P,U:Y,AK,AO:AU,AY:BB  EMPTY (no value, no formula)
[44] B="Rivers" | C="Degama"
    D  entered values: D=0.3064516129  fmt 0.0%
    E  entered values: E=0.008064516129  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AB,AM:AP,BD  entered values: Q=327723.8208, R=91762.66982, Z=335916.9163, AB=94057, AM=96408.15498, AN=1, AO=96408, AP=72736, BD=72736  fmt #,##0
    S,AC  entered values: S=54780, AC=63208
    T,AD,AJ,AQ  =S44/R44   <- as written in T44  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.5969747841, AD=0.6720180316, AJ=0.6720180316, AQ=0.7544602108
    AA  =Z44*0.28   <- as written in AA44  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=94056.73656
    AH:AI  =AB44   <- as written in AH44  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=94057, AI=63208
    AL  =Z44*1.025   <- as written in AL44  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=344314.8392
    BC  =AM44   <- as written in BC44  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=96408.15498
    BE  =BD44/AM44   <- as written in BE44  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.754458998
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[45] B="Rivers" | C="Eleme"
    D  entered values: D=0.2316602317  fmt 0.0%
    E  entered values: E=0.003861003861  fmt 0%
    F:H,R,AB  entered values: F=2, G=0, H=0, R=70127.77788, AB=71881  fmt 0
    Q,Z,AM:AP,BD  entered values: Q=250456.3496, Z=256717.7583, AM=73677.99664, AN=1, AO=73678, AP=55926, BD=55926  fmt #,##0
    S,AC  entered values: S=69075, AC=70622
    T,AD,AJ,AQ  =S45/R45   <- as written in T45  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.9849877193, AD=0.9824849404, AJ=0.9824849404, AQ=0.7590596922
    AA  =Z45*0.28   <- as written in AA45  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=71880.97233
    AH:AI  =AB45   <- as written in AH45  (pattern 3 of 6 in this row)  fmt 0
        values: AH=71881, AI=70622
    AL  =Z45*1.025   <- as written in AL45  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=263135.7023
    BC  =AM45   <- as written in BC45  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=73677.99664
    BE  =BD45/AM45   <- as written in BE45  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.7590597268
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[46] B="Rivers" | C="Emohua"
    D  entered values: D=0.5428571429  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=0  fmt 0
    Q:R,Z,AB,AE,AM:AP,AV:AW,BD  entered values: Q=264911.6083, R=74175.25032, Z=271534.3985, AB=76030, AE=76030, AM=77930.37237, AN=2, AO=77931, AP=78879, AV=77930.37237, AW=74915, BD=78879  fmt #,##0
    S,AC,AF  entered values: S=41388, AC=56888, AF=66517
    T,AD,AG,AJ,AQ,AX  =S46/R46   <- as written in T46  (pattern 1 of 7 in this row)  fmt 0%
        values: T=0.5579758723, AD=0.7482309615, AG=0.8748783375, AJ=0.8748783375, AQ=1.012164607, AX=0.96130684
    AA  =Z46*0.28   <- as written in AA46  (pattern 2 of 7 in this row)  fmt #,##0
        values: AA=76029.63158
    AH  =AB46   <- as written in AH46  (pattern 3 of 7 in this row)  fmt #,##0
        values: AH=76030
    AI  =AF46   <- as written in AI46  (pattern 4 of 7 in this row)  fmt #,##0
        values: AI=66517
    AL  =Z46*1.025   <- as written in AL46  (pattern 5 of 7 in this row)  fmt #,##0
        values: AL=278322.7585
    BC  =AM46   <- as written in BC46  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=77930.37237
    BE  =BD46/AM46   <- as written in BE46  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=1.012172759
    I:P,U:Y,AK,AR:AU,AY:BB  EMPTY (no value, no formula)
[47] B="Rivers" | C="Etche" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.4324324324  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AM:AP,BD  entered values: Q=327305.2651, R=91645.47424, Z=335487.8968, AM=96285.02637, AN=1, AO=96285, AP=67696, BD=67696  fmt #,##0
    S  entered values: S=90539
    T,AQ  =S47/R47   <- as written in T47  (pattern 1 of 5 in this row)  fmt 0%
        values: T=0.9879265807, AQ=0.7030793997
    AA  =Z47*0.28   <- as written in AA47  (pattern 2 of 5 in this row)  fmt #,##0
        values: AA=93936.61109
    AL  =Z47*1.025   <- as written in AL47  (pattern 3 of 5 in this row)  fmt #,##0
        values: AL=343875.0942
    BC  =AM47   <- as written in BC47  (pattern 4 of 5 in this row)  fmt #,##0
        values: BC=96285.02637
    BE  =BD47/AM47   <- as written in BE47  (pattern 5 of 5 in this row)  fmt 0%
        values: BE=0.7030792071
    I:P,U:Y,AB:AJ,AR:BB  EMPTY (no value, no formula)
[48] B="Rivers" | C="Gokana"
    D  entered values: D=0.516  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=0  fmt 0
    Q:R,Z,AB,AE,AM:AP,AW,BD  entered values: Q=300242.1657, R=84067.8064, Z=307748.2199, AB=86170, AE=86170, AM=88323.7391, AN=2, AO=88324, AP=69419, AW=53677, BD=69419  fmt #,##0
    S,AC,AF  entered values: S=70774, AC=72926, AF=68172
    T,AD,AG,AJ,AQ,AX  =S48/R48   <- as written in T48  (pattern 1 of 7 in this row)  fmt 0%
        values: T=0.8418680471, AD=0.846303818, AG=0.7911338053, AJ=0.846303818, AQ=0.7859585164, AX=0.6077283638
    AA  =Z48*0.28   <- as written in AA48  (pattern 2 of 7 in this row)  fmt #,##0
        values: AA=86169.50156
    AH:AI  =AB48   <- as written in AH48  (pattern 3 of 7 in this row)  fmt #,##0
        values: AH=86170, AI=72926
    AL  =Z48*1.025   <- as written in AL48  (pattern 4 of 7 in this row)  fmt #,##0
        values: AL=315441.9254
    AV  =AO48   <- as written in AV48  (pattern 5 of 7 in this row)  fmt #,##0
        values: AV=88324
    BC  =AM48   <- as written in BC48  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=88323.7391
    BE  =BD48/AM48   <- as written in BE48  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.785960838
    I:P,U:Y,AK,AR:AU,AY:BB  EMPTY (no value, no formula)
[49] B="Rivers" | C="Ikwere" | BF="Community LF treatment took place in Ikwerre"
    D  entered values: D=0.3288888889  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H,R,AB  entered values: F=2, G=0, H=1, R=69702.34691, AB=71445  fmt 0
    Q,Z,AN  entered values: Q=248936.9532, Z=255160.3771, AN=1  fmt #,##0
    S,AC  entered values: S=32570, AC=42661
    T,AD,AJ  =S49/R49   <- as written in T49  (pattern 1 of 5 in this row)  fmt 0%
        values: T=0.467272645, AD=0.5971166632, AJ=0.5971166632
    AA  =Z49*0.28   <- as written in AA49  (pattern 2 of 5 in this row)  fmt #,##0
        values: AA=71444.90558
    AH:AI  =AB49   <- as written in AH49  (pattern 3 of 5 in this row)  fmt #,##0
        values: AH=71445, AI=42661
    AL  =Z49*1.025   <- as written in AL49  (pattern 4 of 5 in this row)  fmt #,##0
        values: AL=261539.3865
    BC  =AM49   <- as written in BC49  (pattern 5 of 5 in this row)  fmt #,##0
        values: BC=
    I:P,U:Y,AE:AG,AK,AM,AO:BB  EMPTY (no value, no formula)
[50] B="Rivers" | C="Khana" | AK="No first round treatment due to community-based LF treatment" | BF="No R1 - Community treatment for LF"
    D  entered values: D=0.5335968379  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE,AM:AP,BD  entered values: Q=386038.2002, R=108090.6961, Z=395689.1552, AE=110793, AM=113562.7875, AN=2, AO=113563, AP=89562, BD=89562  fmt #,##0
    S,AF  entered values: S=106207, AF=86022
    T,AG,AJ,AQ  =S50/R50   <- as written in T50  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.9825730047, AG=0.776420893, AJ=0.776420893, AQ=0.7886547555
    AA  =Z50*0.28   <- as written in AA50  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=110792.9635
    AH:AI  =AE50   <- as written in AH50  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=110793, AI=86022
    AL  =Z50*1.025   <- as written in AL50  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=405581.3841
    BC  =AM50   <- as written in BC50  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=113562.7875
    BE  =BD50/AM50   <- as written in BE50  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.7886562309
    I:P,U:Y,AB:AD,AR:BB  EMPTY (no value, no formula)
[51] B="Rivers" | C="Obio/Akpor"
    D  entered values: D=0.2357723577  fmt 0.0%
    E  entered values: E=0.00406504065  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB,AM:AP,BD  entered values: Q=609843.4456, R=170756.1648, Z=625089.5317, AB=175025, AM=179400.6956, AN=1, AO=179401, AP=171450, BD=171450  fmt #,##0
    S,AC  entered values: S=123536, AC=156011
    T,AD,AJ,AQ  =S51/R51   <- as written in T51  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.7234643632, AD=0.8913640908, AJ=0.8913640908, AQ=0.9556802916
    AA  =Z51*0.28   <- as written in AA51  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=175025.0689
    AH:AI  =AB51   <- as written in AH51  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=175025, AI=156011
    AL  =Z51*1.025   <- as written in AL51  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=640716.77
    BC  =AM51   <- as written in BC51  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=179400.6956
    BE  =BD51/AM51   <- as written in BE51  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.9556819132
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[52] B="Rivers" | C="Ogba/Egbema/Ndoni"
    D  entered values: D=0.4686192469  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB,AM:AP,BD  entered values: Q=372645.7317, R=104340.8049, Z=381961.875, AB=106949, AM=109623.0581, AN=1, AO=109623, AP=107932, BD=107932  fmt #,##0
    S,AC  entered values: S=93675, AC=98540
    T,AD,AJ,AQ  =S52/R52   <- as written in T52  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.8977791586, AD=0.9213737389, AJ=0.9213737389, AQ=0.984574405
    AA  =Z52*0.28   <- as written in AA52  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=106949.325
    AH:AI  =AB52   <- as written in AH52  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=106949, AI=98540
    AL  =Z52*1.025   <- as written in AL52  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=391510.9218
    BC  =AM52   <- as written in BC52  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=109623.0581
    BE  =BD52/AM52   <- as written in BE52  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.984573883
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[53] B="Rivers" | C="Ogu/Bolo" | AK="No treatment due to community-based LF treatment" | BF="Why as % coverage so low?"
    D  entered values: D=0.2941176471  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AM:AP,BD  entered values: Q=97990.56786, R=27437.359, Z=100440.3321, AM=28826.3753, AN=1, AO=28826, AP=6398, BD=6398  fmt #,##0
    S  entered values: S=5741
    T,AQ  =S53/R53   <- as written in T53  (pattern 1 of 5 in this row)  fmt 0%
        values: T=0.2092402552, AQ=0.2219524041
    AA  =Z53*0.28   <- as written in AA53  (pattern 2 of 5 in this row)  fmt #,##0
        values: AA=28123.29298
    AL  =Z53*1.025   <- as written in AL53  (pattern 3 of 5 in this row)  fmt #,##0
        values: AL=102951.3404
    BC  =AM53   <- as written in BC53  (pattern 4 of 5 in this row)  fmt #,##0
        values: BC=28826.3753
    BE  =BD53/AM53   <- as written in BE53  (pattern 5 of 5 in this row)  fmt 0%
        values: BE=0.2219495144
    I:P,U:Y,AB:AJ,AR:BB  EMPTY (no value, no formula)
[54] B="Rivers" | C="Okrika" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.4703557312  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AM:AP,BD  entered values: Q=291317.3523, R=81568.85864, Z=298600.2861, AM=85698.28211, AN=1, AO=85698, AP=45976, BD=45976  fmt #,##0
    S  entered values: S=30168
    T,AQ  =S54/R54   <- as written in T54  (pattern 1 of 5 in this row)  fmt 0%
        values: T=0.3698470287, AQ=0.5364885995
    AA  =Z54*0.28   <- as written in AA54  (pattern 2 of 5 in this row)  fmt #,##0
        values: AA=83608.08011
    AL  =Z54*1.025   <- as written in AL54  (pattern 3 of 5 in this row)  fmt #,##0
        values: AL=306065.2932
    BC  =AM54   <- as written in BC54  (pattern 4 of 5 in this row)  fmt #,##0
        values: BC=85698.28211
    BE  =BD54/AM54   <- as written in BE54  (pattern 5 of 5 in this row)  fmt 0%
        values: BE=0.5364868334
    I:P,U:Y,AB:AJ,AR:BB  EMPTY (no value, no formula)
[55] B="Rivers" | C="Omumma" | AK="No first round treatment due to community-based LF treatment" | BF="No R2 - Community treatment for LF"
    D  entered values: D=0.5  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE,AM:AP,BD  entered values: Q=131688.8895, R=36872.88906, Z=134981.1117, AE=37795, AM=38739.57907, AN=2, AO=38740, AP=39224, BD=39224  fmt #,##0
    S,AF  entered values: S=36278, AF=34068
    T,AG,AJ,AQ  =S55/R55   <- as written in T55  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.9838664918, AG=0.9013890726, AJ=0.9013890726, AQ=1.012493547
    AA  =Z55*0.28   <- as written in AA55  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=37794.71129
    AH:AI  =AE55   <- as written in AH55  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=37795, AI=34068
    AL  =Z55*1.025   <- as written in AL55  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=138355.6395
    BC  =AM55   <- as written in BC55  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=38739.57907
    BE  =BD55/AM55   <- as written in BE55  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=1.012504548
    I:P,U:Y,AB:AD,AR:BB  EMPTY (no value, no formula)
[56] B="Rivers" | C="Opopo/Nkoro" | AK="No first round treatment due to community-based LF treatment" | BF="No R2 - Community treatment for LF"
    D  entered values: D=0.520661157  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE,AM:AP,BD  entered values: Q=198795.5616, R=55662.75725, Z=203765.4507, AE=57054, AM=58480.68434, AN=2, AO=58480, AP=52157, BD=52157  fmt #,##0
    S,AF  entered values: S=16326, AF=45737
    T,AG,AJ,AQ  =S56/R56   <- as written in T56  (pattern 1 of 6 in this row)  fmt 0%
        values: T=0.2933020354, AG=0.8016440565, AJ=0.8016440565, AQ=0.891877565
    AA  =Z56*0.28   <- as written in AA56  (pattern 2 of 6 in this row)  fmt #,##0
        values: AA=57054.32618
    AH:AI  =AE56   <- as written in AH56  (pattern 3 of 6 in this row)  fmt #,##0
        values: AH=57054, AI=45737
    AL  =Z56*1.025   <- as written in AL56  (pattern 4 of 6 in this row)  fmt #,##0
        values: AL=208859.5869
    BC  =AM56   <- as written in BC56  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=58480.68434
    BE  =BD56/AM56   <- as written in BE56  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.8918671283
    I:P,U:Y,AB:AD,AR:BB  EMPTY (no value, no formula)
[57] B="Rivers" | C="Oyigbo" | BF="Non-endemic"
    D  entered values: D=0.17578125  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=1, G=0, H=0  fmt 0
    Q,Z,AN  entered values: Q=160975.9758, Z=165000.3752, AN=0  fmt #,##0
    AA  =Z57*0.28   <- as written in AA57  (pattern 1 of 3 in this row)  fmt #,##0
        values: AA=46200.10505
    AL  =Z57*1.025   <- as written in AL57  (pattern 2 of 3 in this row)  fmt #,##0
        values: AL=169125.3846
    BC  =AM57   <- as written in BC57  (pattern 3 of 3 in this row)  fmt #,##0
        values: BC=
    I:P,R:Y,AB:AK,AM,AO:BB  EMPTY (no value, no formula)
[58] B="Rivers" | C="Port-Harcourt" | BF="Non-endemic"
    D  entered values: D=0.1982758621  fmt 0.0%
    E  entered values: E=0.004310344828  fmt 0%
    F:H  entered values: F=1, G=0, H=0  fmt 0
    Q:R,Z,AB,AN  entered values: Q=709989.7718, R=198797.1361, Z=727739.5161, AB=203767, AN=0  fmt #,##0
    S,AC  entered values: S=132065, AC=154117
    T,AD,AJ  =S58/R58   <- as written in T58  (pattern 1 of 5 in this row)  fmt 0%
        values: T=0.6643204353, AD=0.7563393484, AJ=0.7563393484
    AA  =Z58*0.28   <- as written in AA58  (pattern 2 of 5 in this row)  fmt #,##0
        values: AA=203767.0645
    AH:AI  =AB58   <- as written in AH58  (pattern 3 of 5 in this row)  fmt #,##0
        values: AH=203767, AI=154117
    AL  =Z58*1.025   <- as written in AL58  (pattern 4 of 5 in this row)  fmt #,##0
        values: AL=745933.004
    BC  =AM58   <- as written in BC58  (pattern 5 of 5 in this row)  fmt #,##0
        values: BC=
    I:P,U:Y,AE:AG,AK,AM,AO:BB  EMPTY (no value, no formula)
[59] B="Rivers" | C="Tai"
    D  entered values: D=0.3591836735  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB,AN:AP,BC:BD  entered values: Q=154559.872, R=43276.76417, Z=158423.8688, AB=44359, AN=1, AO=45468, AP=20693, BC=45467.65035, BD=20693  fmt #,##0
    S,AC  entered values: S=14545, AC=28231
    T,AD,AJ,AQ  =S59/R59   <- as written in T59  (pattern 1 of 5 in this row)  fmt 0%
        values: T=0.3360925956, AD=0.6364210194, AJ=0.6364210194, AQ=0.4551112871
    AA,AM  =Z59*0.28   <- as written in AA59  (pattern 2 of 5 in this row)  fmt #,##0
        values: AA=44358.68327, AM=45467.65035
    AH:AI  =AB59   <- as written in AH59  (pattern 3 of 5 in this row)  fmt #,##0
        values: AH=44359, AI=28231
    AL  =Z59*1.025   <- as written in AL59  (pattern 4 of 5 in this row)  fmt #,##0
        values: AL=162384.4656
    BE  =BD59/AM59   <- as written in BE59  (pattern 5 of 5 in this row)  fmt 0%
        values: BE=0.4551147869
    I:P,U:Y,AE:AG,AK,AR:BB  EMPTY (no value, no formula)
[60] Y="Rivers treats for STH only Delay in data collection from the state government from R1 and timing aroung R2 coinciding with school-holidays, decision was made to not have R2 in 2017." | AK="Rivers treats for STH only" | BF="Rivers treats for STH only"
    Q:S,Z:AC,AE,AH:AI,AL:AP,AV:AW,BC:BD  =SUM(Q37:Q59)   <- as written in Q60  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=6803694.155, R=1859961.09, S=1284401, Z=6973786.509, AA=1952660.223, AB=1415692, AC=1118316, AE=697754, AH=1700793, AI=1363127, AL=7148131.172, AM=1672029.351, AN=30, AO=1443098, AP=1090046, AV=504414.442, AW=399076, BC=1672029.351, BD=1295267
    T,AD,AG,AJ,AQ,AX,BE  =S60/R60   <- as written in T60  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.6905526179, AD=0.7899430102, AG=0.7435041576, AJ=0.8014655517, AQ=0.7553513344, AX=0.7911668795, BE=0.7746676212
    AF  entered values: AF=518783
    U:X,AR:AU,AY:BB  EMPTY (no value, no formula)
[62] B="Oyo" | D="Prevalence" | F="Endemicity" | Q="2017 Target and Treatment: Note: Oyo 2017 round was delayed and occured in February 2018, but treatment figures are still counted for 2017 treatments" | Z="2018 Target and Treatment: Note: October 2018 MDA is the only treatment round counted under 2018 coverage" | AL="2019 Treatment and Target"
[63] B="Country administrative structure" | Q="Population" | S="MDA: February 2018" | Y="Notes" | Z="Population" | AB="MDA: October 2018" | AK="Notes" | AL="Population" | AN="R1 MDA: July 2019" | AV="R2 MDA: November 2019 & March 2020 (highlighted yellow)" | BC="Combined" | BF="Notes"
[64] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | Q="TOTAL POP 2018" | R="2018 SAC Population" | S="Target: SAC POP 2018" | T="Total Treated (STH)" | U="Total Treated (SCH)" | V="Total Treated regardless of STH/SCH" | W="Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="Target: SAC POP 2018" | AC="Total Treated (STH)" | AD="Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | AL="TOTAL POP 2019" | AM="2019 SAC Population" | AN="No of treatment rounds" | AO="R1 Target: SAC POP 2019" | AP="R1: Total treated (STH)" | AQ="R1: Treatment coverage (STH)" | AR="Did not treat for SCH" | AV="R2 Target: SAC POP 2019" | AW="R2: Total Treated (STH)" | AX="R2: Treatment coverage (STH)" | AY="R2: Total Treated (SCH)" | AZ="R2: Treatment coverage (SCH)" | BA="R2: Total Treated regardless of STH/SCH" | BB="R2: Treatment coverage regardless of STH/SCH" | BC="2019 Total target" | BD="2019 Total SAC treated reagrdless of STH/SCH" | BE="2019 Total treatment coverage regardless of STH/SCH" | BF="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[65] B="Oyo" | C="Afijo" | BF="LGA is not endemic for SCH as prevalence is at 0%"
    D:E,AQ  entered values: D=0.6349, E=0.004, AQ=0.9314421382  fmt 0%
    F:G  entered values: F=3, G=0  fmt 0
    Q,T,Z,AC,AL:AP,AV:AW,BA,BD  entered values: Q=180447.7682, T=36837, Z=180447.7682, AC=41304, AL=184958.9624, AM=51789, AN=2, AO=51789, AP=48211, AV=51789, AW=51244, BA=51244, BD=51244  fmt #,##0
    R,AA  =Q65*0.28   <- as written in R65  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=50525.3751, AA=50525.3751
    S,AB  =R65   <- as written in S65  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=50525.3751, AB=50525.3751
    V  =T65   <- as written in V65  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=36837
    W  =V65/S65   <- as written in W65  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.7290791989
    AD,AX,BE  =AC65/AB65   <- as written in AD65  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.8174902199, AX=0.9894765298, BE=0.9894765298
    BB  =BA65/AV65   <- as written in BB65  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.9894765298
    BC  =AM65   <- as written in BC65  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=51789
    H:P,U,X:Y,AE:AK,AR:AU,AY:AZ  EMPTY (no value, no formula)
[66] B="Oyo" | C="Akinyele" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.6422, E=0.0431, AQ=0.7635723961  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=284254.357, T=27774, U=27437, Z=284254.357, AC=62632, AL=291360.7159, AM=81581, AN=2, AO=81581, AP=60866, AV=81581, AW=64332, AY=65272, BA=65272, BD=65272  fmt #,##0
    R,AA  =Q66*0.28   <- as written in R66  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=79591.21996, AA=79591.21996
    S,AB  =R66   <- as written in S66  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=79591.21996, AB=79591.21996
    V  =T66   <- as written in V66  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=27774
    W,AZ  =V66/S66   <- as written in W66  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.3489580888, AZ=0.8000882558
    AD,AX,BE  =AC66/AB66   <- as written in AD66  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.7869209698, AX=0.7885659651, BE=0.8000882558
    BB  =BA66/AV66   <- as written in BB66  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.8000882558
    BC  =AM66   <- as written in BC66  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=81581
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[67] B="Oyo" | C="Atiba" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.563, E=0.0546, AQ=0.8620639279  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=228230.3233, T=28542, U=28546, Z=228230.3233, AC=53721, AL=233936.0813, AM=65502, AN=2, AO=65502, AP=56345, AV=65502, AW=61666, AY=61658, BA=61666, BD=61666  fmt #,##0
    R,AA  =Q67*0.28   <- as written in R67  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=63904.49051, AA=63904.49051
    S,V,AB  =R67   <- as written in S67  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=63904.49051, V=28546, AB=63904.49051
    W,AZ  =V67/S67   <- as written in W67  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.4466978732, AZ=0.941314769
    AD,AX,BE  =AC67/AB67   <- as written in AD67  (pattern 4 of 6 in this row)  fmt 0%
        values: AD=0.8406451498, AX=0.9414369027, BE=0.9414369027
    BB  =BA67/AV67   <- as written in BB67  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.9414369027
    BC  =AM67   <- as written in BC67  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=65502
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[68] B="Oyo" | C="Atisbo" | BF="STH not treated due to endemicity"
    D:E  entered values: D=0.1673, E=0.098  fmt 0%
    F:G  entered values: F=1, G=1  fmt 0
    Q,U,Z,AL:AN,AV,AY,BA,BD  entered values: Q=149002.9226, U=25160, Z=149002.9226, AL=152727.9957, AM=42764, AN=1, AV=42764, AY=22770, BA=22770, BD=22770  fmt #,##0
    R,AA  =Q68*0.28   <- as written in R68  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=41720.81833, AA=41720.81833
    S,V  =R68   <- as written in S68  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=41720.81833, V=25160
    W,AZ  =V68/S68   <- as written in W68  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.603056244, AZ=0.532457207
    BB  =BA68/AV68   <- as written in BB68  (pattern 4 of 6 in this row)  fmt 0%
        values: BB=0.532457207
    BC  =AM68   <- as written in BC68  (pattern 5 of 6 in this row)  fmt #,##0
        values: BC=42764
    BE  =BD68/BC68   <- as written in BE68  (pattern 6 of 6 in this row)  fmt 0%
        values: BE=0.532457207
    H:P,T,X:Y,AB:AK,AO:AU,AW:AX  EMPTY (no value, no formula)
[69] B="Oyo" | C="Egbeda" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.5064, E=0.0383, AQ=0.863571149  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=378684.3809, T=40933, U=40593, Z=378684.3809, AC=87009, AL=388151.4904, AM=108682, AN=2, AO=108682, AP=91619, AV=108682, AW=69768, AY=69655, BA=69768, BD=91619  fmt #,##0
    R,AA  =Q69*0.28   <- as written in R69  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=106031.6267, AA=106031.6267
    S,AB  =R69   <- as written in S69  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=106031.6267, AB=106031.6267
    V  =T69   <- as written in V69  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=40933
    W,AZ  =V69/S69   <- as written in W69  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.3860451951, AZ=0.6409064979
    AD,AX,BE  =AC69/AB69   <- as written in AD69  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.8205947862, AX=0.6419462284, BE=0.8430006809
    BB  =BA69/AV69   <- as written in BB69  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.6419462284
    BC  =AM69   <- as written in BC69  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=108682
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[70] B="Oyo" | C="Ibadan North" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.4039, E=0.0235  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=412605.1668, T=57396, U=53876, Z=412605.1668, AL=422920.296, AM=118418, AN=1, AV=118418, AW=97934, AY=91691, BA=97934, BD=97934  fmt #,##0
    R,AA  =Q70*0.28   <- as written in R70  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=115529.4467, AA=115529.4467
    S  =R70   <- as written in S70  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=115529.4467
    V  =T70   <- as written in V70  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=57396
    W,AZ  =V70/S70   <- as written in W70  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.4968084037, AZ=0.7742995153
    AX,BE  =AW70/AV70   <- as written in AX70  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.8270195409, BE=0.8270195409
    BB  =BA70/AV70   <- as written in BB70  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.8270195409
    BC  =AM70   <- as written in BC70  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=118418
    H:P,X:Y,AB:AJ,AO:AU  EMPTY (no value, no formula)
[71] B="Oyo" | C="Ibadan North East" | BF="LGA is not endemic for SCH as prevalence is at 0%"
    D:E  entered values: D=0.4681, E=0.0043  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    Q,T,Z,AL:AN,AV:AW,BA,BD  entered values: Q=444349.9226, T=94060, Z=444349.9226, AL=455458.6707, AM=127528, AN=1, AV=127528, AW=101756, BA=101756, BD=101756  fmt #,##0
    R,AA  =Q71*0.28   <- as written in R71  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=124417.9783, AA=124417.9783
    S  =R71   <- as written in S71  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=124417.9783
    V  =T71   <- as written in V71  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=94060
    W  =V71/S71   <- as written in W71  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.7560000673
    AX,BE  =AW71/AV71   <- as written in AX71  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.797911047, BE=0.797911047
    BB  =BA71/AV71   <- as written in BB71  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.797911047
    BC  =AM71   <- as written in BC71  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=127528
    H:P,U,X:Y,AB:AK,AO:AU,AY:AZ  EMPTY (no value, no formula)
[72] B="Oyo" | C="Ibadan North West"
    D:E  entered values: D=0.4458, E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    Q,T,Z,AL:AN,AV:AW,BA,BD  entered values: Q=205544.7386, T=41213, Z=205544.7386, AL=210683.357, AM=58991, AN=1, AV=58991, AW=47259, BA=47259, BD=47259  fmt #,##0
    R,AA  =Q72*0.28   <- as written in R72  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=57552.5268, AA=57552.5268
    S  =R72   <- as written in S72  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=57552.5268
    V  =T72   <- as written in V72  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=41213
    W  =V72/S72   <- as written in W72  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.7160936677
    AX,BE  =AW72/AV72   <- as written in AX72  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.8011222051, BE=0.8011222051
    BB  =BA72/AV72   <- as written in BB72  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.8011222051
    BC  =AM72   <- as written in BC72  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=58991
    H:P,U,X:Y,AB:AK,AO:AU,AY:AZ  EMPTY (no value, no formula)
[73] B="Oyo" | C="Ibadan South East" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)" | BF="For these two neighboring LGAs (IB. SE & IB SW), the projected SAC population does not seem to represent the current reality. The school enrollment figures support this. Also, these 2 LGAs are part of the 19 LGAs that treat just once a year because of low endemicity. Their last treatment was in Feb-2018, almost 2 years before the recent treatment due to drug availability. It was noted during the i…"
    D:E  entered values: D=0.4856, E=0.0123  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=357802.2921, T=31194, U=27462, Z=357802.2921, AL=366747.3494, AM=102689, AN=1, AV=102689, AW=35941, AY=39898, BA=39898, BD=39898  fmt #,##0
    R,AA  =Q73*0.28   <- as written in R73  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=100184.6418, AA=100184.6418
    S  =R73   <- as written in S73  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=100184.6418
    V  =T73   <- as written in V73  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=31194
    W,AZ  =V73/S73   <- as written in W73  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.3113650899, AZ=0.3885323647
    AX,BE  =AW73/AV73   <- as written in AX73  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.3499985393, BE=0.3885323647
    BB  =BA73/AV73   <- as written in BB73  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.3885323647
    BC  =AM73   <- as written in BC73  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=102689
    H:P,X:Y,AB:AJ,AO:AU  EMPTY (no value, no formula)
[74] B="Oyo" | C="Ibadan South West" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.4896, E=0.0415  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=380045.4084, T=27938, U=26799, Z=380045.4084, AL=389546.5436, AM=109073, AN=1, AV=109073, AW=46898, AY=46799, BA=46898, BD=46898  fmt #,##0
    R,AA  =Q74*0.28   <- as written in R74  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=106412.7144, AA=106412.7144
    S  =R74   <- as written in S74  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=106412.7144
    V  =T74   <- as written in V74  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=27938
    W,AZ  =V74/S74   <- as written in W74  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.2625438151, AZ=0.4290612709
    AX,BE  =AW74/AV74   <- as written in AX74  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.4299689199, BE=0.4299689199
    BB  =BA74/AV74   <- as written in BB74  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.4299689199
    BC  =AM74   <- as written in BC74  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=109073
    H:P,X:Y,AB:AJ,AO:AU  EMPTY (no value, no formula)
[75] B="Oyo" | C="Ibarapa Central" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.4453, E=0.0642  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=138495.3062, T=12444, U=12473, Z=138495.3062, AL=141957.6889, AM=39748, AN=1, AV=39748, AW=30235, AY=30219, BA=30235, BD=30235  fmt #,##0
    R,AA  =Q75*0.28   <- as written in R75  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=38778.68574, AA=38778.68574
    S,V  =R75   <- as written in S75  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=38778.68574, V=12473
    W,AZ  =V75/S75   <- as written in W75  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.3216457639, AZ=0.7602646674
    AX,BE  =AW75/AV75   <- as written in AX75  (pattern 4 of 6 in this row)  fmt 0%
        values: AX=0.7606672034, BE=0.7606672034
    BB  =BA75/AV75   <- as written in BB75  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.7606672034
    BC  =AM75   <- as written in BC75  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=39748
    H:P,X:Y,AB:AJ,AO:AU  EMPTY (no value, no formula)
[76] B="Oyo" | C="Ibarapa East" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.308, E=0.0304  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=159000.8261, U=30225, Z=159000.8261, AL=162975.8468, AM=45633, AN=1, AV=45633, AW=26939, AY=26935, BA=26939, BD=26939  fmt #,##0
    R,AA  =Q76*0.28   <- as written in R76  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=44520.23132, AA=44520.23132
    S,V  =R76   <- as written in S76  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=44520.23132, V=30225
    W,AZ  =V76/S76   <- as written in W76  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.6789048283, AZ=0.590252668
    AX,BE  =AW76/AV76   <- as written in AX76  (pattern 4 of 6 in this row)  fmt 0%
        values: AX=0.5903403239, BE=0.5903403239
    BB  =BA76/AV76   <- as written in BB76  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.5903403239
    BC  =AM76   <- as written in BC76  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=45633
    H:P,T,X:Y,AB:AJ,AO:AU  EMPTY (no value, no formula)
[77] B="Oyo" | C="Ibarapa North" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.3891, E=0.0117  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=135957.501, U=26602, Z=135957.501, AL=139356.4385, AM=39020, AN=1, AV=39020, AW=37746, AY=37765, BA=37765, BD=37765  fmt #,##0
    R,AA  =Q77*0.28   <- as written in R77  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=38068.10029, AA=38068.10029
    S,V  =R77   <- as written in S77  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=38068.10029, V=26602
    W,AZ  =V77/S77   <- as written in W77  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.6988003026, AZ=0.9678370067
    AX,BE  =AW77/AV77   <- as written in AX77  (pattern 4 of 6 in this row)  fmt 0%
        values: AX=0.9673500769, BE=0.9678370067
    BB  =BA77/AV77   <- as written in BB77  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.9678370067
    BC  =AM77   <- as written in BC77  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=39020
    H:P,T,X:Y,AB:AJ,AO:AU  EMPTY (no value, no formula)
[78] B="Oyo" | C="Ido"
    D:E  entered values: D=0.2955, E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    Q,T,Z,AL:AN,AV:AW,BA,BD  entered values: Q=138874.5649, T=30121, Z=138874.5649, AL=142346.429, AM=39857, AN=1, AV=39857, AW=37757, BA=37757, BD=37757  fmt #,##0
    R,AA  =Q78*0.28   <- as written in R78  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=38884.87817, AA=38884.87817
    S  =R78   <- as written in S78  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=38884.87817
    V  =T78   <- as written in V78  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=30121
    W  =V78/S78   <- as written in W78  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.7746198888
    AX,BE  =AW78/AV78   <- as written in AX78  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.9473116391, BE=0.9473116391
    BB  =BA78/AV78   <- as written in BB78  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.9473116391
    BC  =AM78   <- as written in BC78  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=39857
    H:P,U,X:Y,AB:AK,AO:AU,AY:AZ  EMPTY (no value, no formula)
[79] B="Oyo" | C="Irepo" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.525, E=0.095, AQ=0.8866807135  fmt 0%
    F:G,AW,AY,BA,BD  entered values: F=3, G=1, AW=45558, AY=45544, BA=45558, BD=45558  fmt 0
    Q,T:U,Z,AC,AL:AP,AV  entered values: Q=164820.1601, T=17453, U=16195, Z=164820.1601, AC=40595, AL=168940.6641, AM=47303, AN=2, AO=47303, AP=42017, AV=47303  fmt #,##0
    R,AA  =Q79*0.28   <- as written in R79  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=46149.64482, AA=46149.64482
    S,AB  =R79   <- as written in S79  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=46149.64482, AB=46149.64482
    V  =T79   <- as written in V79  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=17453
    W,AZ  =V79/S79   <- as written in W79  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.3781827589, AZ=0.9628141978
    AD,AX,BE  =AC79/AB79   <- as written in AD79  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.8796384058, AX=0.9631101621, BE=0.9631101621
    BB  =BA79/AV79   <- as written in BB79  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.9631101621
    BC  =AM79   <- as written in BC79  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=47303
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[80] B="Oyo" | C="Iseyin" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.6491, E=0.0679, AQ=0.7267889472  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=345536.9061, T=40998, U=38095, Z=345536.9061, AC=83477, AL=354175.3287, AM=99169, AN=2, AO=99169, AP=71911, AV=99169, AW=77496, AY=68055, BA=77496, BD=77496  fmt #,##0
    R,AA  =Q80*0.28   <- as written in R80  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=96750.3337, AA=96750.3337
    S,AB  =R80   <- as written in S80  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=96750.3337, AB=96750.3337
    V  =T80   <- as written in V80  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=40998
    W,AZ  =V80/S80   <- as written in W80  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.4237504764, AZ=0.6862527604
    AD,AX,BE  =AC80/AB80   <- as written in AD80  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.8628083936, AX=0.7814538818, BE=0.7814538818
    BB  =BA80/AV80   <- as written in BB80  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.7814538818
    BC  =AM80   <- as written in BC80  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=99169
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[81] B="Oyo" | C="Itesiwaju"
    D:E  entered values: D=0.4222, E=0.0852  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=173022.637, T=32869, U=32416, Z=173022.637, AL=177348.2029, AM=49657, AN=1, AV=49657, AW=38881, AY=39738, BA=39738, BD=39738  fmt #,##0
    R,AA  =Q81*0.28   <- as written in R81  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=48446.33836, AA=48446.33836
    S  =R81   <- as written in S81  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=48446.33836
    V  =T81   <- as written in V81  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=32869
    W,AZ  =V81/S81   <- as written in W81  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.6784620079, AZ=0.800249713
    AX,BE  =AW81/AV81   <- as written in AX81  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.7829913205, BE=0.800249713
    BB  =BA81/AV81   <- as written in BB81  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.800249713
    BC  =AM81   <- as written in BC81  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=49657
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[82] B="Oyo" | C="Iwajowa"
    D:E  entered values: D=0.4335, E=0.1407  fmt 0%
    F:G  entered values: F=2, G=2  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=138496.6511, T=26145, U=25138, Z=138496.6511, AL=141959.0674, AM=39749, AN=1, AV=39749, AW=38370, AY=38398, BA=38398, BD=38398  fmt #,##0
    R,AA  =Q82*0.28   <- as written in R82  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=38779.06231, AA=38779.06231
    S  =R82   <- as written in S82  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=38779.06231
    V  =T82   <- as written in V82  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=26145
    W,AZ  =V82/S82   <- as written in W82  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.6742040276, AZ=0.9660117236
    AX,BE  =AW82/AV82   <- as written in AX82  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.9653073033, BE=0.9660117236
    BB  =BA82/AV82   <- as written in BB82  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.9660117236
    BC  =AM82   <- as written in BC82  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=39749
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[83] B="Oyo" | C="Kajola" | Y="No treatment due to community-based LF treatment" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)" | BF="Community treatment for LF"
    D:E  entered values: D=0.2944, E=0.004  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,Z,AL,AN,BC  entered values: Q=270318.619, Z=270318.619, AL=277076.5845, AN=1, BC=0  fmt #,##0
    R,AA  =Q83*0.28   <- as written in R83  fmt #,##0
        values: R=75689.21332, AA=75689.21332
    H:P,S:X,AB:AJ,AM,AO:BB  EMPTY (no value, no formula)
[84] B="Oyo" | C="Lagelu" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.5685, E=0.0685, AQ=0.7560117544  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=198985.7158, T=28483, U=27036, Z=198985.7158, AC=47236, AL=203960.3587, AM=57109, AN=2, AO=57109, AP=46289, AV=57109, AW=44026, AY=43027, BA=44026, BD=46289  fmt #,##0
    R,AA  =Q84*0.28   <- as written in R84  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=55716.00042, AA=55716.00042
    S,AB  =R84   <- as written in S84  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=55716.00042, AB=55716.00042
    V  =T84   <- as written in V84  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=28483
    W,AZ  =V84/S84   <- as written in W84  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.5112175998, AZ=0.7534189007
    AD,AX,BE  =AC84/AB84   <- as written in AD84  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.8477995486, AX=0.7709117652, BE=0.8105377436
    BB  =BA84/AV84   <- as written in BB84  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.7709117652
    BC  =AM84   <- as written in BC84  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=57109
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[85] B="Oyo" | C="Ogbomosho North"
    D:E  entered values: D=0.4542, E=0.0199  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=267256.3072, T=21461, U=21461, Z=267256.3072, AL=273937.7148, AM=76703, AN=1, AV=76703, AW=57527, AY=57162, BA=57527, BD=57527  fmt #,##0
    R,AA  =Q85*0.28   <- as written in R85  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=74831.766, AA=74831.766
    S  =R85   <- as written in S85  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=74831.766
    V  =T85   <- as written in V85  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=21461
    W,AZ  =V85/S85   <- as written in W85  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.286789971, AZ=0.7452381263
    AX,BE  =AW85/AV85   <- as written in AX85  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.7499967407, BE=0.7499967407
    BB  =BA85/AV85   <- as written in BB85  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.7499967407
    BC  =AM85   <- as written in BC85  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=76703
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[86] B="Oyo" | C="Ogbomosho South"
    D:E  entered values: D=0.4576, E=0.0381  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=135584.9668, T=19271, U=19626, Z=135584.9668, AL=138974.591, AM=38913, AN=1, AV=38913, AW=26339, AY=26323, BA=26339, BD=26339  fmt #,##0
    R,AA  =Q86*0.28   <- as written in R86  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=37963.79071, AA=37963.79071
    S,V  =R86   <- as written in S86  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=37963.79071, V=19626
    W,AZ  =V86/S86   <- as written in W86  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.516966289, AZ=0.6764577391
    AX,BE  =AW86/AV86   <- as written in AX86  (pattern 4 of 6 in this row)  fmt 0%
        values: AX=0.6768689127, BE=0.6768689127
    BB  =BA86/AV86   <- as written in BB86  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.6768689127
    BC  =AM86   <- as written in BC86  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=38913
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[87] B="Oyo" | C="Ogo Oluwa" | Y="No treatment due to community-based LF treatment" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.5446, E=0.1964, AQ=0.8574350938  fmt 0%
    F:G  entered values: F=3, G=2  fmt 0
    Q,U,Z,AC,AL:AP,AV,AY,BA,BD  entered values: Q=87665.23312, U=18981, Z=87665.23312, AC=21043, AL=89856.86395, AM=25160, AN=2, AO=25160, AP=20784, AV=25160, AY=24665, BA=24665, BD=24665  fmt #,##0
    R,AA  =Q87*0.28   <- as written in R87  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=24546.26527, AA=24546.26527
    S,V,AB  =R87   <- as written in S87  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=24546.26527, V=18981, AB=24546.26527
    W,AZ  =V87/S87   <- as written in W87  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.773274459, AZ=0.9803259141
    AD,BE  =AC87/AB87   <- as written in AD87  (pattern 4 of 6 in this row)  fmt 0%
        values: AD=0.8572790918, BE=0.9803259141
    BB  =BA87/AV87   <- as written in BB87  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.9803259141
    BC  =AM87   <- as written in BC87  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=25160
    H:P,T,X,AE:AK,AR:AU,AW:AX  EMPTY (no value, no formula)
[88] B="Oyo" | C="Olorunsogo"
    D:E  entered values: D=0.444, E=0.0579  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=109956.7654, T=14113, U=13539, Z=109956.7654, AL=112705.6845, AM=31558, AN=1, AV=31558, AW=24792, AY=24747, BA=24792, BD=24792  fmt #,##0
    R,AA  =Q88*0.28   <- as written in R88  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=30787.89431, AA=30787.89431
    S  =R88   <- as written in S88  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=30787.89431
    V  =T88   <- as written in V88  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=14113
    W,AZ  =V88/S88   <- as written in W88  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.458394454, AZ=0.7841751695
    AX,BE  =AW88/AV88   <- as written in AX88  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.7856011154, BE=0.7856011154
    BB  =BA88/AV88   <- as written in BB88  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.7856011154
    BC  =AM88   <- as written in BC88  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=31558
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[89] B="Oyo" | C="Oluyole" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.5357, E=0.0317, AQ=0.9249898943  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV,AY,BA,BD  entered values: Q=272642.5869, T=36655, U=35773, Z=272642.5869, AC=68736, AL=279458.6516, AM=78248, AN=2, AO=78248, AP=74054, AV=78248, AY=77457, BA=77457, BD=77457  fmt #,##0
    R,AA  =Q89*0.28   <- as written in R89  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=76339.92433, AA=76339.92433
    S,AB  =R89   <- as written in S89  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=76339.92433, AB=76339.92433
    V  =T89   <- as written in V89  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=36655
    W,AZ  =V89/S89   <- as written in W89  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.4801550476, AZ=0.9898911154
    AD,BE  =AC89/AB89   <- as written in AD89  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.9003938713, BE=0.9898911154
    BB  =BA89/AV89   <- as written in BB89  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.9898911154
    BC  =AM89   <- as written in BC89  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=78248
    H:P,X:Y,AE:AK,AR:AU,AW:AX  EMPTY (no value, no formula)
[90] B="Oyo" | C="Ona-Ara"
    D:E,AQ  entered values: D=0.502, E=0.0558, AQ=0.8068456423  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=356474.8869, T=39773, U=39438, Z=356474.8869, AC=75211, AL=365386.759, AM=102308, AN=2, AO=102308, AP=80053, AV=102308, AW=72130, AY=77131, BA=77131, BD=80053  fmt #,##0
    R,AA  =Q90*0.28   <- as written in R90  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=99812.96832, AA=99812.96832
    S,AB  =R90   <- as written in S90  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=99812.96832, AB=99812.96832
    V  =T90   <- as written in V90  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=39773
    W,AZ  =V90/S90   <- as written in W90  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.398475275, AZ=0.7539097627
    AD,AX,BE  =AC90/AB90   <- as written in AD90  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.7535193198, AX=0.7050279548, BE=0.782470579
    BB  =BA90/AV90   <- as written in BB90  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.7539097627
    BC  =AM90   <- as written in BC90  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=102308
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[91] B="Oyo" | C="Orelope" | Y="No treatment due to community-based LF treatment" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.428, E=0.088  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=140461.5337, U=29332, Z=140461.5337, AL=143973.072, AM=40312, AN=1, AV=40312, AW=21410, AY=21654, BA=21654, BD=21654  fmt #,##0
    R,AA  =Q91*0.28   <- as written in R91  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=39329.22943, AA=39329.22943
    S,V  =R91   <- as written in S91  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=39329.22943, V=29332
    W,AZ  =V91/S91   <- as written in W91  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.7458066284, AZ=0.5371601508
    AX,BE  =AW91/AV91   <- as written in AX91  (pattern 4 of 6 in this row)  fmt 0%
        values: AX=0.5311073626, BE=0.5371601508
    BB  =BA91/AV91   <- as written in BB91  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.5371601508
    BC  =AM91   <- as written in BC91  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=40312
    H:P,T,X,AB:AJ,AO:AU  EMPTY (no value, no formula)
[92] B="Oyo" | C="Ori Ire"
    D:E  entered values: D=0.4641, E=0.038  fmt 0%
    F:G,AW,AY,BA,BD  entered values: F=2, G=1, AW=47906, AY=47820, BA=47906, BD=47906  fmt 0
    Q,T:U,Z,AL:AN,AV  entered values: Q=202577.9138, T=21315, U=21420, Z=202577.9138, AL=207642.3617, AM=58140, AN=1, AV=58140  fmt #,##0
    R,AA  =Q92*0.28   <- as written in R92  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=56721.81587, AA=56721.81587
    S,V  =R92   <- as written in S92  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=56721.81587, V=21420
    W,AZ  =V92/S92   <- as written in W92  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.3776324801, AZ=0.82249742
    AX,BE  =AW92/AV92   <- as written in AX92  (pattern 4 of 6 in this row)  fmt 0%
        values: AX=0.8239766082, BE=0.8239766082
    BB  =BA92/AV92   <- as written in BB92  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.8239766082
    BC  =AM92   <- as written in BC92  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=58140
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[93] B="Oyo" | C="Oyo East" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.5463, E=0.0185, AQ=0.8103557498  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=166559.1013, T=22667, U=21630, Z=166559.1013, AC=37042, AL=170723.0789, AM=47802, AN=2, AO=47802, AP=36901, AV=47802, AW=40973, AY=37332, BA=40973, BD=40973  fmt #,##0
    R,AA  =Q93*0.28   <- as written in R93  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=46636.54837, AA=46636.54837
    S,AB  =R93   <- as written in S93  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=46636.54837, AB=46636.54837
    V  =T93   <- as written in V93  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=22667
    W,AZ  =V93/S93   <- as written in W93  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.4860351118, AZ=0.7809715075
    AD,AX,BE  =AC93/AB93   <- as written in AD93  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.7942697582, AX=0.8571398686, BE=0.8571398686
    BB  =BA93/AV93   <- as written in BB93  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.8571398686
    BC  =AM93   <- as written in BC93  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=47802
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[94] B="Oyo" | C="Oyo West" | Y="No treatment due to community-based LF treatment" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.6768, E=0.0494, AQ=0.814855358  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,U,Z,AC,AL:AP,AV,AY,BA,BD  entered values: Q=183222.2739, U=28911, Z=183222.2739, AC=42911, AL=187802.8307, AM=52585, AN=2, AO=52585, AP=42916, AV=52585, AY=39964, BA=39964, BD=42916  fmt #,##0
    R,AA  =Q94*0.28   <- as written in R94  (pattern 1 of 6 in this row)  fmt #,##0
        values: R=51302.23668, AA=51302.23668
    S,V,AB  =R94   <- as written in S94  (pattern 2 of 6 in this row)  fmt #,##0
        values: S=51302.23668, V=28911, AB=51302.23668
    W,AZ  =V94/S94   <- as written in W94  (pattern 3 of 6 in this row)  fmt 0%
        values: W=0.563542681, AZ=0.7599885899
    AD,BE  =AC94/AB94   <- as written in AD94  (pattern 4 of 6 in this row)  fmt 0%
        values: AD=0.8364352663, BE=0.8161262718
    BB  =BA94/AV94   <- as written in BB94  (pattern 5 of 6 in this row)  fmt 0%
        values: BB=0.7599885899
    BC  =AM94   <- as written in BC94  (pattern 6 of 6 in this row)  fmt #,##0
        values: BC=52585
    H:P,T,X,AE:AK,AR:AU,AW:AX  EMPTY (no value, no formula)
[95] B="Oyo" | C="Saki East"
    D:E  entered values: D=0.4085, E=0.1064  fmt 0%
    F:G  entered values: F=2, G=2  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=148237.6809, T=21229, U=20239, Z=148237.6809, AL=151943.6229, AM=42544, AN=1, AV=42544, AW=31716, AY=31714, BA=42849, BD=31716  fmt #,##0
    R,AA  =Q95*0.28   <- as written in R95  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=41506.55064, AA=41506.55064
    S  =R95   <- as written in S95  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=41506.55064
    V  =T95   <- as written in V95  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=21229
    W,AZ  =V95/S95   <- as written in W95  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.5114614361, AZ=0.745440015
    AX,BE  =AW95/AV95   <- as written in AX95  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.7454870252, BE=0.7454870252
    BB  =BA95/AV95   <- as written in BB95  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=1.007169049
    BC  =AM95   <- as written in BC95  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=42544
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[96] B="Oyo" | C="Saki West" | BF="One of 11 LGAs targeted in March 2020"
    D:E,AQ  entered values: D=0.5292, E=0.1667, AQ=0.7752827892  fmt 0%
    F:G  entered values: F=3, G=2  fmt 0
    Q,T:U,Z,AC,AL:AP,AV:AW,AY,BA,BD  entered values: Q=373881.7829, T=32133, U=28969, Z=373881.7829, AC=87712, AL=383228.8275, AM=107304, AN=2, AO=107304, AP=83191, AV=107304, AW=67999, AY=67924, BA=83191, BD=83191  fmt #,##0
    R,AA  =Q96*0.28   <- as written in R96  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=104686.8992, AA=104686.8992
    S,AB  =R96   <- as written in S96  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=104686.8992, AB=104686.8992
    V  =T96   <- as written in V96  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=32133
    W,AZ  =V96/S96   <- as written in W96  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.306943851, AZ=0.6330052934
    AD,AX,BE  =AC96/AB96   <- as written in AD96  (pattern 5 of 7 in this row)  fmt 0%
        values: AD=0.8378507784, AX=0.6337042422, BE=0.7752833072
    BB  =BA96/AV96   <- as written in BB96  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.7752833072
    BC  =AM96   <- as written in BC96  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=107304
    H:P,X:Y,AE:AK,AR:AU  EMPTY (no value, no formula)
[97] B="Oyo" | C="Sulere"
    D:E  entered values: D=0.4816, E=0.0286  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z,AL:AN,AV:AW,AY,BA,BD  entered values: Q=191068.3553, T=14220, U=14212, Z=191068.3553, AL=195845.0641, AM=54837, AN=1, AV=54837, AW=48861, AY=50343, BA=50343, BD=50343  fmt #,##0
    R,AA  =Q97*0.28   <- as written in R97  (pattern 1 of 7 in this row)  fmt #,##0
        values: R=53499.13947, AA=53499.13947
    S  =R97   <- as written in S97  (pattern 2 of 7 in this row)  fmt #,##0
        values: S=53499.13947
    V  =T97   <- as written in V97  (pattern 3 of 7 in this row)  fmt #,##0
        values: V=14220
    W,AZ  =V97/S97   <- as written in W97  (pattern 4 of 7 in this row)  fmt 0%
        values: W=0.2657986678, AZ=0.9180480333
    AX,BE  =AW97/AV97   <- as written in AX97  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.8910224848, BE=0.9180480333
    BB  =BA97/AV97   <- as written in BB97  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.9180480333
    BC  =AM97   <- as written in BC97  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=54837
    H:P,X:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[98] Y="Y1R1 treatment was planned for November 2017, but was delayed to Feb 2018. Y1R1 is counted under 2017 treatment figures. Note: a second round in October 2018 accounts for 2018 treatment" | AK="STH treatment only across 13 LGAs"
    Q:V,Z:AC,AL:AP,AV:AW,BC:BD  =SUM(Q65:Q97)   <- as written in Q98  (pattern 1 of 6 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=7520065.556, R=2105618.356, S=2029929.142, T=817237, U=751584, V=976941, Z=7520065.556, AA=2105618.356, AB=901993.5334, AC=748629, AL=7708067.195, AM=2080676, AN=46, AO=924542, AP=755157, AV=2080676, AW=1393459, BC=2080676, BD=1616023
    W  =V98/S98   <- as written in W98  (pattern 2 of 6 in this row)  fmt 0%
        values: W=0.4812685229
    AD,AQ,BE  =AC98/AB98   <- as written in AD98  (pattern 3 of 6 in this row)  fmt 0%
        values: AD=0.8299715822, AQ=0.8167903676, BE=0.7766817131
    AX  =AW98/(SUM(AV65:AV67,AV69:AV86,AV88,AV90:AV93,AV95,AV97))   <- as written in AX98  (pattern 4 of 6 in this row)  fmt 0%
        values: AX=0.7852176388
    AY,BA  entered values: AY=1311660, BA=1570843  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AZ  =AY98/(SUM(AV66:AV70,AV73:AV77,AV79:AV82,AV84:AV97))   <- as written in AZ98  (pattern 5 of 6 in this row)  fmt 0%
        values: AZ=0.7276848796
    BB  =BA98/AV98   <- as written in BB98  (pattern 6 of 6 in this row)  fmt 0%
        values: BB=0.7549676163
    X,AE:AJ,AR:AU  EMPTY (no value, no formula)
[100] B="Ogun" | D="Prevalence" | F="Endemicity" | Q="2017 Target and Treatment" | Z="2018 Target and Treatment" | AL="2019 Treatment and Target"
[101] B="Country administrative structure" | Q="Population" | R="MDA: December 2017" | Y="Notes" | Z="Population" | AC="MDA: June 2018" | AK="Notes" | AL="Population" | AN="R1 MDA: July 2019" | AV="R2 MDA: November 2019" | BC="Combined" | BF="Notes"
[102] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | Q="TOTAL POP 2017" | R="Target: SAC POP 2017" | S="Total Treated (STH)" | T="Total Treated (SCH)" | U="Total Treated regardless of STH/SCH" | V="2017 Total Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="Target: SAC POP 2018" | AC="Total Treated (STH)" | AD="Total Treated (SCH)" | AE="Total Treated regardless of STH/SCH" | AF="2017 Total Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | AL="TOTAL POP 2019" | AM="2019 SAC Population" | AN="No of treatment rounds" | AO="R1 Target: SAC POP 2019" | AP="R1: Total treated (STH)" | AQ="R1: Treatment coverage (STH)" | AR="R1: Total treated (SCH)" | AS="R1: Treatment coverage (SCH)" | AT="R1: Total treated regardless of STH/SCH" | AU="R1: Treatment coverage regardless of STH/SCH" | AV="R2 Target: SAC POP 2019" | AW="R2: Total treated (STH)" | AX="R2: Treatment coverage (STH)" | AY="R2: Total treated (SCH)" | AZ="R2: Treatment coverage (SCH)" | BA="R2: Total treated regardless of STH/SCH" | BB="R2: Treatment coverage regardless of STH/SCH" | BC="2019 Total Target" | BD="2019 Total SAC treated regardless of STH/SCH" | BE="2019 Total treatment coverage regardless of STH/SCH" | BF="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[103] B="Ogun" | C="Abeokuta North" | Y="LF treatment was conducted by UNICEF at the community level" | BF="Unavailability of drugs for SCH for R1, treatment in R2 is based on availability of drugs"
    D:E  entered values: D=32, E=84
    F:G  entered values: F=2, G=3  fmt 0
    Q,AL:AN,AV:AW,AY,BA,BD  entered values: Q=264161.0947, AL=277534.2501, AM=77709.59004, AN=1, AV=77710, AW=46231, AY=50756, BA=50756, BD=50756  fmt #,##0
    R,T  entered values: R=73965.10652, T=14677  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T103   <- as written in U103  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=14677
    V,AZ  =U103/R103   <- as written in V103  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.1984314049, AZ=0.6531463132
    Z  =Q103*1.025   <- as written in Z103  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=270765.1221
    AA  =Z103*0.28   <- as written in AA103  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=75814.23419
    AX,BE  =AW103/AV103   <- as written in AX103  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.5949169991, BE=0.6531497589
    BB  =BA103/AM103   <- as written in BB103  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.6531497589
    BC  =AM103   <- as written in BC103  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=77709.59004
    H:P,S,W:X,AB:AK,AO:AU  EMPTY (no value, no formula)
[104] B="Ogun" | C="Abeokuta South" | Y="LF treatment was conducted by UNICEF at the community level" | BF="Unavailability of drugs for SCH for R1, treatment in R2 is based on availability of drugs"
    D:E  entered values: D=27, E=13
    F:G  entered values: F=2, G=2  fmt 0
    Q,AL:AN,AV:AW,AY,BA,BD  entered values: Q=328386.4245, AL=345010.9873, AM=96603.07644, AN=1, AV=96603, AW=76277, AY=78508, BA=78508, BD=78508  fmt #,##0
    R,T  entered values: R=91948.19887, T=21014  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T104   <- as written in U104  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=21014
    V,AZ  =U104/R104   <- as written in V104  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.2285417252, AZ=0.8126869766
    Z  =Q104*1.025   <- as written in Z104  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=336596.0852
    AA  =Z104*0.28   <- as written in AA104  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=94246.90384
    AX,BE  =AW104/AV104   <- as written in AX104  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.7895924557, BE=0.8126863335
    BB  =BA104/AM104   <- as written in BB104  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.8126863335
    BC  =AM104   <- as written in BC104  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=96603.07644
    H:P,S,W:X,AB:AK,AO:AU  EMPTY (no value, no formula)
[105] B="Ogun" | C="Ado-Odo/Ota" | Y="STH treatment only" | BF="No treatment due to community-based LF treatment"
    D:E  entered values: D=35.4, E=0
    F:G  entered values: F=2, G=0  fmt 0
    Q,AL:AN  entered values: Q=690898.911, AL=725875.6683, AM=203245.1871, AN=1  fmt #,##0
    R:S  entered values: R=193451.6951, S=120524  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S105   <- as written in U105  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=120524
    V  =U105/R105   <- as written in V105  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.6230185781
    Z  =Q105*1.025   <- as written in Z105  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=708171.3837
    AA  =Z105*0.28   <- as written in AA105  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=198287.9874
    H:P,T,W:X,AB:AK  EMPTY (no value, no formula)
[106] B="Ogun" | C="Egbado north" | BF="Unavailability of drugs for SCH for R1, treatment in R2 is based on availability of drugs"
    D:E  entered values: D=16, E=24
    F:G  entered values: F=1, G=2  fmt 0
    Q,AL:AN,AV,AY,BA,BD  entered values: Q=238571.4686, AL=250649.1492, AM=70181.76179, AN=1, AV=70182, AY=43305, BA=43305, BD=43305  fmt #,##0
    R,T  entered values: R=66800.01122, T=18284  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T106   <- as written in U106  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=18284
    V,AZ  =U106/R106   <- as written in V106  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.2737125289, AZ=0.6170385569
    Z  =Q106*1.025   <- as written in Z106  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=244535.7554
    AA  =Z106*0.28   <- as written in AA106  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=68470.0115
    BB  =BA106/AM106   <- as written in BB106  (pattern 5 of 7 in this row)  fmt 0%
        values: BB=0.6170406513
    BC  =AM106   <- as written in BC106  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=70181.76179
    BE  =BD106/BC106   <- as written in BE106  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.6170406513
    H:P,S,W:Y,AB:AK,AO:AU,AW:AX  EMPTY (no value, no formula)
[107] B="Ogun" | C="Egbado south" | BF="Unavailability of drugs for SCH for R1, treatment in R2 is based on availability of drugs"
    D:E  entered values: D=18, E=40
    F:G  entered values: F=1, G=2  fmt 0
    Q,AL:AN,AV,AY,BA,BD  entered values: Q=221545.8322, AL=232761.5899, AM=65173.24518, AN=1, AV=65173, AY=36320, BA=36320, BD=36320  fmt #,##0
    R,T  entered values: R=62032.83301, T=19492  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T107   <- as written in U107  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=19492
    V,AZ  =U107/R107   <- as written in V107  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.3142206966, AZ=0.5572859927
    Z  =Q107*1.025   <- as written in Z107  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=227084.478
    AA  =Z107*0.28   <- as written in AA107  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=63583.65383
    BB  =BA107/AM107   <- as written in BB107  (pattern 5 of 7 in this row)  fmt 0%
        values: BB=0.5572838962
    BC  =AM107   <- as written in BC107  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=65173.24518
    BE  =BD107/BC107   <- as written in BE107  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.5572838962
    H:P,S,W:Y,AB:AK,AO:AU,AW:AX  EMPTY (no value, no formula)
[108] B="Ogun" | C="Ewekoro" | Y="LF treatment was conducted by UNICEF at the community level" | BF="Targeted for SCH only, STH treatment covered through community-based LF treatment"
    D:E  entered values: D=30, E=32
    F:G  entered values: F=2, G=2  fmt 0
    Q,AL:AO,AR,AT,BD  entered values: Q=72369.4517, AL=76033.15519, AM=21289.28345, AN=1, AO=21289, AR=19631, AT=19631, BD=20934  fmt #,##0
    R,T  entered values: R=20263.44648, T=8263  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T108   <- as written in U108  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=8263
    V,AS  =U108/R108   <- as written in V108  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.4077786081, AS=0.9221194044
    Z  =Q108*1.025   <- as written in Z108  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=74178.68799
    AA  =Z108*0.28   <- as written in AA108  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=20770.03264
    AU  =AT108/AO108   <- as written in AU108  (pattern 5 of 7 in this row)  fmt 0%
        values: AU=0.9221194044
    BC  =AM108   <- as written in BC108  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=21289.28345
    BE  =BD108/BC108   <- as written in BE108  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.9833116293
    H:P,S,W:X,AB:AK,AP:AQ,AV:BB  EMPTY (no value, no formula)
[109] B="Ogun" | C="Ifo" | BF="Unavailability of drugs for SCH for R1, treatment in R2 is based on availability of drugs"
    D:E  entered values: D=7, E=2.3
    F:G  entered values: F=1, G=1  fmt 0
    Q,AL:AN,AV,AY,BA,BD  entered values: Q=688631.6252, AL=723493.6012, AM=202578.2083, AN=1, AV=202578, AY=120824, BA=120824, BD=120824  fmt #,##0
    R,T  entered values: R=192816.8551, T=45985  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T109   <- as written in U109  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=45985
    V,AZ  =U109/R109   <- as written in V109  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.2384905613, AZ=0.5964319916
    Z  =Q109*1.025   <- as written in Z109  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=705847.4159
    AA  =Z109*0.28   <- as written in AA109  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=197637.2764
    BB  =BA109/AM109   <- as written in BB109  (pattern 5 of 7 in this row)  fmt 0%
        values: BB=0.5964313782
    BC  =AM109   <- as written in BC109  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=202578.2083
    BE  =BD109/BC109   <- as written in BE109  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.5964313782
    H:P,S,W:Y,AB:AK,AO:AU,AW:AX  EMPTY (no value, no formula)
[110] B="Ogun" | C="Ijebu East" | BF="Targeted for STH and SCH treatment"
    D:E  entered values: D=78, E=40
    F:G  entered values: F=3, G=2  fmt 0
    Q,AL:AP,AR,AT,BD  entered values: Q=144586.7013, AL=151906.4031, AM=42533.79287, AN=1, AO=42534, AP=33681, AR=33549, AT=33681, BD=33720  fmt #,##0
    R:T,AC  entered values: R=40484.27638, S=7513, T=6709, AC=27737  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AE  =S110   <- as written in U110  (pattern 1 of 9 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=7513, AE=27737
    V,AS  =U110/R110   <- as written in V110  (pattern 2 of 9 in this row)  fmt 0%
        values: V=0.1855782213, AS=0.7887572295
    Z  =Q110*1.025   <- as written in Z110  (pattern 3 of 9 in this row)  fmt #,##0
        values: Z=148201.3689
    AA  =Z110*0.28   <- as written in AA110  (pattern 4 of 9 in this row)  fmt #,##0
        values: AA=41496.38329
    AB  =AA110   <- as written in AB110  (pattern 5 of 9 in this row)  fmt #,##0
        values: AB=41496.38329
    AF  =AE110/AA110   <- as written in AF110  (pattern 6 of 9 in this row)  fmt 0%
        values: AF=0.6684196984
    AQ,BE  =AP110/AO110   <- as written in AQ110  (pattern 7 of 9 in this row)  fmt 0%
        values: AQ=0.7918606291, BE=0.7927814034
    AU  =AT110/AO110   <- as written in AU110  (pattern 8 of 9 in this row)  fmt 0%
        values: AU=0.7918606291
    BC  =AM110   <- as written in BC110  (pattern 9 of 9 in this row)  fmt #,##0
        values: BC=42533.79287
    H:P,W:Y,AD,AG:AK,AV:BB  EMPTY (no value, no formula)
[111] B="Ogun" | C="Ijebu north" | BF="Targeted for STH treatment only, will target for SCH treatment in R2 of 2019"
    D:E  entered values: D=67, E=3
    F:G,AW,AY,BA  entered values: F=3, G=1, AW=56556, AY=54907, BA=56556  fmt 0
    Q,AL:AP,AT,AV,BD  entered values: Q=373073.4719, AL=391960.3164, AM=109748.8886, AN=1, AO=109749, AP=65318, AT=65318, AV=109749, BD=68581  fmt #,##0
    R:T,AC  entered values: R=104460.5721, S=11806, T=10726, AC=60511  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AE  =S111   <- as written in U111  (pattern 1 of 10 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=11806, AE=60511
    V,AZ  =U111/R111   <- as written in V111  (pattern 2 of 10 in this row)  fmt 0%
        values: V=0.1130187185, AZ=0.5002961303
    Z  =Q111*1.025   <- as written in Z111  (pattern 3 of 10 in this row)  fmt #,##0
        values: Z=382400.3087
    AA  =Z111*0.28   <- as written in AA111  (pattern 4 of 10 in this row)  fmt #,##0
        values: AA=107072.0864
    AB  =AA111   <- as written in AB111  (pattern 5 of 10 in this row)  fmt #,##0
        values: AB=107072.0864
    AF  =AE111/AA111   <- as written in AF111  (pattern 6 of 10 in this row)  fmt 0%
        values: AF=0.565142625
    AQ,AX,BE  =AP111/AO111   <- as written in AQ111  (pattern 7 of 10 in this row)  fmt 0%
        values: AQ=0.5951580424, AX=0.5153213241, BE=0.6248901549
    AU  =AT111/AO111   <- as written in AU111  (pattern 8 of 10 in this row)  fmt 0%
        values: AU=0.5951580424
    BB  =BA111/AM111   <- as written in BB111  (pattern 9 of 10 in this row)  fmt 0%
        values: BB=0.5153218472
    BC  =AM111   <- as written in BC111  (pattern 10 of 10 in this row)  fmt #,##0
        values: BC=109748.8886
    H:P,W:Y,AD,AG:AK,AR:AS  EMPTY (no value, no formula)
[112] B="Ogun" | C="Ijebu North East" | BF="Targeted for STH and SCH treatment"
    D:E  entered values: D=40, E=2
    F:G  entered values: F=2, G=1  fmt 0
    Q,AL:AP,AR,AT,BD  entered values: Q=88741.66901, AL=93234.21601, AM=26105.58048, AN=1, AO=26106, AP=19768, AR=19858, AT=19858, BD=20121  fmt #,##0
    R:T  entered values: R=24847.66732, S=5622, T=4876  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S112   <- as written in U112  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=5622
    V,AS  =U112/R112   <- as written in V112  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.2262586635, AS=0.7606680457
    Z  =Q112*1.025   <- as written in Z112  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=90960.21074
    AA  =Z112*0.28   <- as written in AA112  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=25468.85901
    AQ,BE  =AP112/AO112   <- as written in AQ112  (pattern 5 of 7 in this row)  fmt 0%
        values: AQ=0.7572205623, BE=0.7707547439
    AU  =AT112/AO112   <- as written in AU112  (pattern 6 of 7 in this row)  fmt 0%
        values: AU=0.7606680457
    BC  =AM112   <- as written in BC112  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=26105.58048
    H:P,W:Y,AB:AK,AV:BB  EMPTY (no value, no formula)
[113] B="Ogun" | C="Ijebu Ode" | BF="Targeted for SCH only, STH treatment covered through community-based LF treatment"
    D:E  entered values: D=22, E=4
    F:G  entered values: F=2, G=1  fmt 0
    Q,AL:AO,AR,AT,BD  entered values: Q=202103.3321, AL=212334.8133, AM=59453.74771, AN=1, AO=59454, AR=45708, AT=45708, BD=46620  fmt #,##0
    R:T  entered values: R=56588.93298, S=15823, T=19032  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T113   <- as written in U113  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=19032
    V,AS  =U113/R113   <- as written in V113  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.3363201778, AS=0.768796044
    Z  =Q113*1.025   <- as written in Z113  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=207155.9154
    AA  =Z113*0.28   <- as written in AA113  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=58003.65631
    AU  =AT113/AO113   <- as written in AU113  (pattern 5 of 7 in this row)  fmt 0%
        values: AU=0.768796044
    BC  =AM113   <- as written in BC113  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=59453.74771
    BE  =BD113/BC113   <- as written in BE113  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.7841389617
    H:P,W:Y,AB:AK,AP:AQ,AV:BB  EMPTY (no value, no formula)
[114] B="Ogun" | C="Ikenne" | BF="Targeted for STH and SCH treatment"
    D:E  entered values: D=23, E=32
    F:G  entered values: F=2, G=2  fmt 0
    Q,AL:AP,AR,AT,BD  entered values: Q=155790.6093, AL=163677.5089, AM=45829.70249, AN=1, AO=45830, AP=30687, AR=28753, AT=30687, BD=31545  fmt #,##0
    R:T  entered values: R=43621.37061, S=7003, T=5658  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S114   <- as written in U114  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=7003
    V,AS  =U114/R114   <- as written in V114  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.1605405768, AS=0.6273838097
    Z  =Q114*1.025   <- as written in Z114  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=159685.3745
    AA  =Z114*0.28   <- as written in AA114  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=44711.90487
    AQ,BE  =AP114/AO114   <- as written in AQ114  (pattern 5 of 7 in this row)  fmt 0%
        values: AQ=0.6695832424, BE=0.6883090721
    AU  =AT114/AO114   <- as written in AU114  (pattern 6 of 7 in this row)  fmt 0%
        values: AU=0.6695832424
    BC  =AM114   <- as written in BC114  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=45829.70249
    H:P,W:Y,AB:AK,AV:BB  EMPTY (no value, no formula)
[115] B="Ogun" | C="Imeko Afon" | BF="Targeted SCH only"
    D:E  entered values: D=10, E=18
    F:G  entered values: F=1, G=2  fmt 0
    Q,AL:AO,AR,AT,BD  entered values: Q=107875.8287, AL=113337.0426, AM=31734.37192, AN=1, AO=31734, AR=27750, AT=27750, BD=29270  fmt #,##0
    R,T  entered values: R=30205.23205, T=9469  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T115   <- as written in U115  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=9469
    V,AS  =U115/R115   <- as written in V115  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.3134887355, AS=0.874456419
    Z  =Q115*1.025   <- as written in Z115  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=110572.7245
    AA  =Z115*0.28   <- as written in AA115  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=30960.36285
    AU  =AT115/AO115   <- as written in AU115  (pattern 5 of 7 in this row)  fmt 0%
        values: AU=0.874456419
    BC  =AM115   <- as written in BC115  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=31734.37192
    BE  =BD115/BC115   <- as written in BE115  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.9223437626
    H:P,S,W:Y,AB:AK,AP:AQ,AV:BB  EMPTY (no value, no formula)
[116] B="Ogun" | C="Ipokia" | BF="Targeted for SCH only, STH treatment covered through community-based LF treatment"
    D:E  entered values: D=38, E=6
    F:G  entered values: F=2, G=1  fmt 0
    Q,AL:AO,AR,AT,BD  entered values: Q=197371.9476, AL=207363.9024, AM=58061.89268, AN=1, AO=58062, AR=52876, AT=52876, BD=55488  fmt #,##0
    R:T  entered values: R=55264.14532, S=26660, T=25733  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S116   <- as written in U116  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=26660
    V,AS  =U116/R116   <- as written in V116  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.482410428, AS=0.9106816851
    Z  =Q116*1.025   <- as written in Z116  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=202306.2463
    AA  =Z116*0.28   <- as written in AA116  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=56645.74896
    AU  =AT116/AO116   <- as written in AU116  (pattern 5 of 7 in this row)  fmt 0%
        values: AU=0.9106816851
    BC  =AM116   <- as written in BC116  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=58061.89268
    BE  =BD116/BC116   <- as written in BE116  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.9556698454
    H:P,W:Y,AB:AK,AP:AQ,AV:BB  EMPTY (no value, no formula)
[117] B="Ogun" | C="Obafemi-Owode" | Y="LF treatment was conducted by UNICEF at the community level" | BF="Targeted for STH and SCH treatment, R2 treatment (STH only) will be covered under LF community-based treatment"
    D:E  entered values: D=50, E=30
    F:G  entered values: F=3, G=2  fmt 0
    Q,AL:AP,AR,AT,BD  entered values: Q=300272.3437, AL=315473.6311, AM=88332.61672, AN=1, AO=88333, AP=77692, AR=77618, AT=77692, BD=82508  fmt #,##0
    R,T,AC  entered values: R=84076.25624, T=17218, AC=65639  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AB  =T117   <- as written in U117  (pattern 1 of 9 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=17218, AB=86178.16265
    V,AS  =U117/R117   <- as written in V117  (pattern 2 of 9 in this row)  fmt 0%
        values: V=0.2047902793, AS=0.8786976555
    Z  =Q117*1.025   <- as written in Z117  (pattern 3 of 9 in this row)  fmt #,##0
        values: Z=307779.1523
    AA  =Z117*0.28   <- as written in AA117  (pattern 4 of 9 in this row)  fmt #,##0
        values: AA=86178.16265
    AE  =AC117   <- as written in AE117  (pattern 5 of 9 in this row)  fmt #,##0
        values: AE=65639
    AF  =AE117/AA117   <- as written in AF117  (pattern 6 of 9 in this row)  fmt 0%
        values: AF=0.7616662735
    AQ,BE  =AP117/AO117   <- as written in AQ117  (pattern 7 of 9 in this row)  fmt 0%
        values: AQ=0.8795353945, BE=0.9340604079
    AU  =AT117/AO117   <- as written in AU117  (pattern 8 of 9 in this row)  fmt 0%
        values: AU=0.8795353945
    BC  =AM117   <- as written in BC117  (pattern 9 of 9 in this row)  fmt #,##0
        values: BC=88332.61672
    H:P,S,W:X,AD,AG:AK,AV:BB  EMPTY (no value, no formula)
[118] B="Ogun" | C="Odeda" | BF="Odeda LGA will be treating for SCH in the second round of deworming due to insufficient PZQ. STH treatment will therefore also be planned for second round to avoid treating seperately for STH and SCH and implementing for one disease for each round."
    D:E  entered values: D=31.3, E=67
    F:G  entered values: F=2, G=3  fmt 0
    Q,AL:AN,AV:AW,AY,BA,BD  entered values: Q=143606.5726, AL=150876.6553, AM=42245.4635, AN=1, AV=42245, AW=32646, AY=32646, BA=32646, BD=32646  fmt #,##0
    R:T  entered values: R=40209.84033, S=14742, T=14058  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S118   <- as written in U118  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=14742
    V,AZ  =U118/R118   <- as written in V118  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.3666266734, AZ=0.7727778435
    Z  =Q118*1.025   <- as written in Z118  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=147196.7369
    AA  =Z118*0.28   <- as written in AA118  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=41215.08634
    AX,BE  =AW118/AV118   <- as written in AX118  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.7727778435, BE=0.772769365
    BB  =BA118/AM118   <- as written in BB118  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.772769365
    BC  =AM118   <- as written in BC118  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=42245.4635
    H:P,W:Y,AB:AK,AO:AU  EMPTY (no value, no formula)
[119] B="Ogun" | C="Odogbolu" | Y="STH treatment only" | BF="No treatment due to community-based LF treatment"
    D:E  entered values: D=43, E=0
    F:G  entered values: F=2, G=0  fmt 0
    Q,AL:AN,AV:AW,BA,BD  entered values: Q=166796.3922, AL=175240.4596, AM=49067.32868, AN=1, AV=49067, AW=36834, BA=36834, BD=36834  fmt #,##0
    R:S  entered values: R=46702.98982, S=17578  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S119   <- as written in U119  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=17578
    V  =U119/R119   <- as written in V119  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.3763784732
    Z  =Q119*1.025   <- as written in Z119  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=170966.302
    AA  =Z119*0.28   <- as written in AA119  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=47870.56456
    AX,BE  =AW119/AV119   <- as written in AX119  (pattern 5 of 7 in this row)  fmt 0%
        values: AX=0.750687835, BE=0.7506828066
    BB  =BA119/AM119   <- as written in BB119  (pattern 6 of 7 in this row)  fmt 0%
        values: BB=0.7506828066
    BC  =AM119   <- as written in BC119  (pattern 7 of 7 in this row)  fmt #,##0
        values: BC=49067.32868
    H:P,T,W:X,AB:AK,AO:AU,AY:AZ  EMPTY (no value, no formula)
[120] B="Ogun" | C="Ogun Waterside" | BF="Targeted STH only, R2 treatment will target SCH"
    D:E  entered values: D=66, E=44
    F:G  entered values: F=3, G=2  fmt 0
    Q,AL:AP,AT,AV:AW,AY,BA,BD  entered values: Q=95697.04039, AL=100541.7031, AM=28151.67686, AN=1, AO=28152, AP=21226, AT=21226, AV=28152, AW=21463, AY=21203, BA=21463, BD=21866  fmt #,##0
    R:T,AC  entered values: R=26795.17131, S=3912, T=3109, AC=12791  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AE  =S120   <- as written in U120  (pattern 1 of 10 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=3912, AE=12791
    V,AZ  =U120/R120   <- as written in V120  (pattern 2 of 10 in this row)  fmt 0%
        values: V=0.1459964542, AZ=0.7531614095
    Z  =Q120*1.025   <- as written in Z120  (pattern 3 of 10 in this row)  fmt #,##0
        values: Z=98089.4664
    AA  =Z120*0.28   <- as written in AA120  (pattern 4 of 10 in this row)  fmt #,##0
        values: AA=27465.05059
    AB  =AA120   <- as written in AB120  (pattern 5 of 10 in this row)  fmt #,##0
        values: AB=27465.05059
    AF  =AE120/AA120   <- as written in AF120  (pattern 6 of 10 in this row)  fmt 0%
        values: AF=0.4657191494
    AQ,AX,BE  =AP120/AO120   <- as written in AQ120  (pattern 7 of 10 in this row)  fmt 0%
        values: AQ=0.753978403, AX=0.7623969878, BE=0.7767210498
    AU  =AT120/AO120   <- as written in AU120  (pattern 8 of 10 in this row)  fmt 0%
        values: AU=0.753978403
    BB  =BA120/AM120   <- as written in BB120  (pattern 9 of 10 in this row)  fmt 0%
        values: BB=0.7624057391
    BC  =AM120   <- as written in BC120  (pattern 10 of 10 in this row)  fmt #,##0
        values: BC=28151.67686
    H:P,W:Y,AD,AG:AK,AR:AS  EMPTY (no value, no formula)
[121] B="Ogun" | C="Remo north" | BF="Targeted SCH only"
    D:E  entered values: D=18, E=18
    F:G  entered values: F=1, G=2  fmt 0
    Q,AL:AO,AR,AT,BD  entered values: Q=78608.42376, AL=82587.97521, AM=23124.63306, AN=1, AO=23125, AR=22873, AT=22873, BD=22943  fmt #,##0
    R,T  entered values: R=22010.35865, T=6923  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T121   <- as written in U121  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=6923
    V,AS  =U121/R121   <- as written in V121  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.3145337207, AS=0.9891027027
    Z  =Q121*1.025   <- as written in Z121  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=80573.63435
    AA  =Z121*0.28   <- as written in AA121  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=22560.61762
    AU  =AT121/AO121   <- as written in AU121  (pattern 5 of 7 in this row)  fmt 0%
        values: AU=0.9891027027
    BC  =AM121   <- as written in BC121  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=23124.63306
    BE  =BD121/BC121   <- as written in BE121  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.9921454728
    H:P,S,W:Y,AB:AK,AP:AQ,AV:BB  EMPTY (no value, no formula)
[122] B="Ogun" | C="Shagamu" | BF="R2 treatment will target SCH only"
    D:E  entered values: D=12, E=4
    F:G  entered values: F=1, G=1  fmt 0
    Q,AL:AN,AV,AY,BA,BD  entered values: Q=332498.5041, AL=349331.2409, AM=97812.74745, AN=1, AV=97813, AY=70092, BA=70092, BD=70092  fmt #,##0
    R,T  entered values: R=93099.58116, T=14313  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T122   <- as written in U122  (pattern 1 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=14313
    V,AZ  =U122/R122   <- as written in V122  (pattern 2 of 7 in this row)  fmt 0%
        values: V=0.1537386079, AZ=0.7165918641
    Z  =Q122*1.025   <- as written in Z122  (pattern 3 of 7 in this row)  fmt #,##0
        values: Z=340810.9667
    AA  =Z122*0.28   <- as written in AA122  (pattern 4 of 7 in this row)  fmt #,##0
        values: AA=95427.07068
    BB  =BA122/AM122   <- as written in BB122  (pattern 5 of 7 in this row)  fmt 0%
        values: BB=0.7165937143
    BC  =AM122   <- as written in BC122  (pattern 6 of 7 in this row)  fmt #,##0
        values: BC=97812.74745
    BE  =BD122/BC122   <- as written in BE122  (pattern 7 of 7 in this row)  fmt 0%
        values: BE=0.7165937143
    H:P,S,W:Y,AB:AK,AO:AU,AW:AX  EMPTY (no value, no formula)
[123] AK="Unavailiability of PZQ for June 2018 round, program team decided to treat for just STH this round. The second round of 2018, which should have targeted for SCH (pending PZQ availability) and STH did not happen due to drug availability." | BF="Due to unavailability of drugs for SCH in R1, only 9 LGAs treated for SCH while the other 9 LGAs are targeted for R2. UNICEF supports LF treatment in Ogun state covering some LGAs for STH at the community-level (ie. Evidence Action does not treat for STH in that LGA when UNICEF treats for LF). If the required drugs are available for LF treatment, the LGAs targeted for STH treatment in the R2 can r…"
    Q:U,Z:AE,AN,BC:BD  =SUM(Q103:Q122)   <- as written in Q123  (pattern 1 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=4891587.645, R=1369644.541, S=231183, T=265539, U=410030, Z=5013877.336, AA=1403885.654, AB=262211.683, AC=166678, AD=0, AE=166678, AN=20, BC=1235737.608, BD=902881
    V,AF  =U123/R123   <- as written in V123  (pattern 2 of 8 in this row)  fmt 0%
        values: V=0.2993696451, AF=0.6356619892
    AL:AM,AO:AP,AR,AT,AV:AW,AY,BA  entered values: AL=5139224.269, AM=1438982.795, AO=534366, AP=258341, AR=330138, AT=433596, AV=839272, AW=270007, AY=510724, BA=549467  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    AQ  =AP123/(AO123-AO121-AO116-AO115-AO113-AO108)   <- as written in AQ123  (pattern 3 of 8 in this row)  fmt 0%
        values: AQ=0.7582608849
    AS  =AR123/(AO123-AO120-AO111)   <- as written in AS123  (pattern 4 of 8 in this row)  fmt 0%
        values: AS=0.8327040218
    AU,BB  =AT123/AO123   <- as written in AU123  (pattern 5 of 8 in this row)  fmt 0%
        values: AU=0.8114213853, BB=0.6546947831
    AX  =AW123/(AV120+AV119+AV118+AV111+AV104+AV103)   <- as written in AX123  (pattern 6 of 8 in this row)  fmt 0%
        values: AX=0.6691192141
    AZ  =AY123/(AV123-AV119)   <- as written in AZ123  (pattern 7 of 8 in this row)  fmt 0%
        values: AZ=0.6463183604
    BE  =BD123/BC123   <- as written in BE123  (pattern 8 of 8 in this row)  fmt 0%
        values: BE=0.7306413546
    W:Y,AG:AJ  EMPTY (no value, no formula)
[129] C="No treatment for this disease (either SCH or STH)"
[130] C="Second round planned for STH treatment only"
[131] C="One treatment round planned"
[132] C="LF endemic LGAs that may be treating for LF in 2020"
[134] B="STH Endemicity"
[135] B="0 - non-endemic"
[136] B="1 - low prevalence (less than 20%)"
[137] B="2 - moderate prevalence (20%-49%)"
[138] B="3 - high prevalence (50% and above)"
[139] B="4 - status unknown"
[140] B="5 - endemic, prevalence unknown"
[142] B="SCH Endemicity"
[143] B="0 - non-endemic"
[144] B="1 - low prevalence (less than 10%)"
[145] B="2 - moderate prevalence (10%-49%)"
[146] B="3 - high prevalence (50% and above)"
[147] B="4 - status unknown"
[148] B="5 - endemic, prevalence unknown"
```
