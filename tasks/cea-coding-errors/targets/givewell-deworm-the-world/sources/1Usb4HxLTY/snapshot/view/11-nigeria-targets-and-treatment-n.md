# Nigeria targets and treatment n

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:"
    B  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_target_and_treatment_figures_2018.xlsx","Deworm the World target and treatment figures 2018")   <- as written in B1
        values: B=Deworm the World target and treatment fi…
[2] B="Summary" | C="2016 Target SAC Population" | D="2016 Total Treated regardless of STH/SCH" | G="2016 Treatment Coverage (%)" | J="2017 Target SAC Population" | K="2017 Total Treated regardless of STH/SCH" | L="2017 Treatment Coverage (%)" | M="2018 Target SAC Population" | N="2018 Total Treated regardless of STH/SCH" | O="2018 Treatment Coverage (%)"
[3]
    B  =B9   <- as written in B3  (pattern 1 of 7 in this row)
        values: B=Cross River
    C,G  =K30   <- as written in C3  (pattern 2 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=609696.2295, G=0.8074620226
    D  =N30   <- as written in D3  (pattern 3 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=492306.5506
    J  =S30   <- as written in J3  (pattern 4 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=812427.6837
    K:L  =W30   <- as written in K3  (pattern 5 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=708601, L=0.8722019378
    M  =AB30   <- as written in M3  (pattern 6 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: M=644406.4927
    N:O  =AF30   <- as written in N3  (pattern 7 of 7 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: N=580636, O=0.9010399594
    E:F,H:I  EMPTY (no value, no formula)
[4]
    B  =B32   <- as written in B4  (pattern 1 of 3 in this row)
        values: B=Rivers
    J:L  =R58   <- as written in J4  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=1859961.09, K=1284401, L=0.6905526179
    M:O  =AH58   <- as written in M4  (pattern 3 of 3 in this row)  fmt #,##0
        values: M=1700793, N=1363127, O=0.8014655517
    C:I  EMPTY (no value, no formula)
[5]
    B  =B60   <- as written in B5  (pattern 1 of 4 in this row)
        values: B=Oyo
    J  =S96   <- as written in J5  (pattern 2 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=2029929.142
    K:L  =V96   <- as written in K5  (pattern 3 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=976941, L=0.4812685229
    M:O  =AB96   <- as written in M5  (pattern 4 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: M=901993.5334, N=748629, O=0.8299715822
    C:I  EMPTY (no value, no formula)
[6]
    B  =B98   <- as written in B6  (pattern 1 of 5 in this row)
        values: B=Ogun
    J  =R121   <- as written in J6  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: J=1369644.541
    K:L  =U121   <- as written in K6  (pattern 3 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=410030, L=0.2993696451
    M  =AB121   <- as written in M6  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: M=262211.683
    N:O  =AE121   <- as written in N6  (pattern 5 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: N=166678, O=0.6356619892
    C:I  EMPTY (no value, no formula)
[7] B="Total"
    C,J:K,M:N  =SUM(C3:C6)   <- as written in C7  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=609696.2295, J=6071962.457, K=3379973, M=3509404.709, N=2859070
    D,G  =SUM(D3:F6)   <- as written in D7  (pattern 2 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=492306.5506, G=0.8074620226
    L,O  =K7/J7   <- as written in L7  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.5566524866, O=0.8146880275
    E:F,H:I  EMPTY (no value, no formula)
[9] B="Cross River" | D="Prevalence" | F="Endemicity" | I="2016 Target and Treatment:" | Q="2017 Target and Treatment:" | Z="2018 Target and Treatment:"
[10] B="Country administrative structure" | I="Population" | K="MDA: June 2016" | P="Notes" | Q="Population" | T="R1: June 2017" | V="R2" | W="Combined" | Y="Notes" | Z="Population" | AC="R1: May 2018" | AE="R2: October 2018" | AF="Combined" | AK="Notes"
[11] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | H="LF" | I="TOTAL POP 2016" | J="2016 SAC Population" | K="Target: SAC POP 2016" | L="Total Treated (STH)" | M="Total Treated (SCH)" | N="Total Treated regardless of STH/SCH" | O="Treatment Coverage (%)" | P="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Q="TOTAL POP 2018" | R="2017 SAC Population" | S="Target: SAC POP 2017" | T="R1 Total Treated (STH)" | U="R1 Total Treated (SCH)" | V="R2 Total Treated (STH)" | W="Total Treated regardless of STH/SCH" | X="Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="Target: SAC POP 2018" | AC="R1 Total Treated (STH)" | AD="R1 Total Treated (SCH)" | AE="R2 Total Treated (STH)" | AF="Total Treated regardless of STH/SCH" | AG="Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[12] B="Cross River" | C="Abi" | P="State decided to treat for SCH due to previous prevalence data showing treatment was required" | Y="State decided to treat for SCH due to previous prevalence data showing treatment was required"
    D  entered values: D=0.1767068273  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=1, G=0  fmt 0
    I,U  entered values: I=185358.8022, U=46206  fmt #,##0
    J,R,AA  =I12*0.28   <- as written in J12  (pattern 1 of 6 in this row)  fmt #,##0
        values: J=51900.46461, R=53197.97622, AA=54527.92563
    Q  =I12*1.025   <- as written in Q12  (pattern 2 of 6 in this row)  fmt #,##0
        values: Q=189992.7722
    S  =R12   <- as written in S12  (pattern 3 of 6 in this row)  fmt #,##0
        values: S=53197.97622
    W  =U12   <- as written in W12  (pattern 4 of 6 in this row)  fmt #,##0
        values: W=46206
    X  =W12/S12   <- as written in X12  (pattern 5 of 6 in this row)  fmt 0%
        values: X=0.8685668757
    Z  =Q12*1.025   <- as written in Z12  (pattern 6 of 6 in this row)  fmt #,##0
        values: Z=194742.5915
    H,K:O,T,V  EMPTY (no value, no formula)
[13] B="Cross River" | C="Akamkpa" | P="No treatment due to community-based LF treatment" | Y="No treatment due to community-based LF treatment" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.3436293436  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I  entered values: I=193452.7767  fmt #,##0
    J,R,AA  =I13*0.28   <- as written in J13  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=54166.77749, R=55520.94692, AA=56908.9706
    Q  =I13*1.025   <- as written in Q13  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=198289.0962
    Z  =Q13*1.025   <- as written in Z13  (pattern 3 of 3 in this row)  fmt #,##0
        values: Z=203246.3236
    H,K:O,S:X  EMPTY (no value, no formula)
[14] B="Cross River" | C="Akpabuyo"
    D  entered values: D=0.4303278689  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L,T  entered values: I=347408.5449, L=75832, T=95677  fmt #,##0
    J,R,AA  =I14*0.28   <- as written in J14  (pattern 1 of 8 in this row)  fmt #,##0
        values: J=97274.39256, R=99706.25238, AA=102198.9087
    K,S,AB  =J14   <- as written in K14  (pattern 2 of 8 in this row)  fmt #,##0
        values: K=97274.39256, S=99706.25238, AB=102198.9087
    N  =L14   <- as written in N14  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=75832
    O  =N14/K14   <- as written in O14  (pattern 4 of 8 in this row)  fmt 0%
        values: O=0.7795679623
    Q  =I14*1.025   <- as written in Q14  (pattern 5 of 8 in this row)  fmt #,##0
        values: Q=356093.7585
    W,AF  =T14   <- as written in W14  (pattern 6 of 8 in this row)  fmt #,##0
        values: W=95677, AF=91109
    X,AG  =W14/S14   <- as written in X14  (pattern 7 of 8 in this row)  fmt 0%
        values: X=0.9595887692, AG=0.8914870146
    Z  =Q14*1.025   <- as written in Z14  (pattern 8 of 8 in this row)  fmt #,##0
        values: Z=364996.1025
    AC  entered values: AC=91109  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,M,P,U:V,Y,AD:AE  EMPTY (no value, no formula)
[15] B="Cross River" | C="Bakasi"
    D  entered values: D=0.4475806452  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L,T  entered values: I=41455.53796, L=11480, T=16878  fmt #,##0
    J,R,AA  =I15*0.28   <- as written in J15  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=11607.55063, R=11897.7394, AA=12195.18288
    K,S,AB  =J15   <- as written in K15  (pattern 2 of 7 in this row)  fmt #,##0
        values: K=11607.55063, S=11897.7394, AB=12195.18288
    N,W,AF  =K15   <- as written in N15  (pattern 3 of 7 in this row)  fmt #,##0
        values: N=11607.55063, W=16878, AF=13760
    O  =N15/K15   <- as written in O15  (pattern 4 of 7 in this row)  fmt 0%
        values: O=1
    Q  =I15*1.025   <- as written in Q15  (pattern 5 of 7 in this row)  fmt #,##0
        values: Q=42491.92641
    X,AG  =W15/S15   <- as written in X15  (pattern 6 of 7 in this row)  fmt 0%
        values: X=1.418588812, AG=1.128314363
    Z  =Q15*1.025   <- as written in Z15  (pattern 7 of 7 in this row)  fmt #,##0
        values: Z=43554.22457
    AC  entered values: AC=13760  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,M,P,U:V,Y,AD:AE  EMPTY (no value, no formula)
[16] B="Cross River" | C="Bekwara"
    D  entered values: D=0.1621621622  fmt 0.0%
    E  entered values: E=0.2239382239  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U  entered values: I=135461.1066, M=29541, U=36430  fmt #,##0
    J,R,AA  =I16*0.28   <- as written in J16  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=37929.10986, R=38877.3376, AA=39849.27104
    K,N,S,AB  =J16   <- as written in K16  (pattern 2 of 7 in this row)  fmt #,##0
        values: K=37929.10986, N=29541, S=38877.3376, AB=39849.27104
    O  =N16/K16   <- as written in O16  (pattern 3 of 7 in this row)  fmt 0%
        values: O=0.7788477006
    Q  =I16*1.025   <- as written in Q16  (pattern 4 of 7 in this row)  fmt #,##0
        values: Q=138847.6343
    W,AF  =U16   <- as written in W16  (pattern 5 of 7 in this row)  fmt #,##0
        values: W=36430, AF=35449
    X,AG  =W16/S16   <- as written in X16  (pattern 6 of 7 in this row)  fmt 0%
        values: X=0.9370497633, AG=0.8895771258
    Z  =Q16*1.025   <- as written in Z16  (pattern 7 of 7 in this row)  fmt #,##0
        values: Z=142318.8252
    AD  entered values: AD=35449  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,L,P,T,V,Y,AC,AE  EMPTY (no value, no formula)
[17] B="Cross River" | C="Biase" | P="State decided to treat for SCH due to previous prevalence data showing treatment was required" | Y="State decided to treat for SCH due to previous prevalence data showing treatment was required"
    D  entered values: D=0.3409961686  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,M,U  entered values: I=216568.5434, M=44179, U=56885  fmt #,##0
    J,R,AA  =I17*0.28   <- as written in J17  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=60639.19216, R=62155.17197, AA=63709.05127
    K,N,S  =J17   <- as written in K17  (pattern 2 of 7 in this row)  fmt #,##0
        values: K=60639.19216, N=44179, S=62155.17197
    O  =N17/K17   <- as written in O17  (pattern 3 of 7 in this row)  fmt 0%
        values: O=0.7285552202
    Q  =I17*1.025   <- as written in Q17  (pattern 4 of 7 in this row)  fmt #,##0
        values: Q=221982.757
    W  =U17   <- as written in W17  (pattern 5 of 7 in this row)  fmt #,##0
        values: W=56885
    X  =W17/S17   <- as written in X17  (pattern 6 of 7 in this row)  fmt 0%
        values: X=0.9152094379
    Z  =Q17*1.025   <- as written in Z17  (pattern 7 of 7 in this row)  fmt #,##0
        values: Z=227532.326
    H,L,T,V  EMPTY (no value, no formula)
[18] B="Cross River" | C="Boki" | Y="Requires treatment every other year for SCH"
    D  entered values: D=0.171875  fmt 0.0%
    E  entered values: E=0.0234375  fmt 0%
    F:G  entered values: F=1, G=1  fmt 0
    I,U  entered values: I=238276.2171, U=52274  fmt #,##0
    J,R,AA  =I18*0.28   <- as written in J18  (pattern 1 of 6 in this row)  fmt #,##0
        values: J=66717.3408, R=68385.27432, AA=70094.90618
    Q  =I18*1.025   <- as written in Q18  (pattern 2 of 6 in this row)  fmt #,##0
        values: Q=244233.1226
    S  =R18   <- as written in S18  (pattern 3 of 6 in this row)  fmt #,##0
        values: S=68385.27432
    W  =U18   <- as written in W18  (pattern 4 of 6 in this row)  fmt #,##0
        values: W=52274
    X  =W18/S18   <- as written in X18  (pattern 5 of 6 in this row)  fmt 0%
        values: X=0.764404333
    Z  =Q18*1.025   <- as written in Z18  (pattern 6 of 6 in this row)  fmt #,##0
        values: Z=250338.9506
    H,K:P,T,V  EMPTY (no value, no formula)
[19] B="Cross River" | C="Calabar South" | P="No treatment due to community-based LF treatment" | Y="No treatment due to community-based LF treatment" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.2339089482  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I  entered values: I=245302.6012  fmt #,##0
    J,R,AA  =I19*0.28   <- as written in J19  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=68684.72834, R=70401.84655, AA=72161.89271
    Q  =I19*1.025   <- as written in Q19  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=251435.1662
    Z  =Q19*1.025   <- as written in Z19  (pattern 3 of 3 in this row)  fmt #,##0
        values: Z=257721.0454
    H,K:O,S:X  EMPTY (no value, no formula)
[20] B="Cross River" | C="Calabar Municipal" | Y="State decided to treat for STH due to previous prevalence data showing treatment was required"
    D  entered values: D=0.2188841202  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,V  entered values: I=229636.9266, V=45925  fmt #,##0
    J,R,AA  =I20*0.28   <- as written in J20  (pattern 1 of 5 in this row)  fmt #,##0
        values: J=64298.33943, R=65905.79792, AA=67553.44287
    Q  =I20*1.025   <- as written in Q20  (pattern 2 of 5 in this row)  fmt #,##0
        values: Q=235377.8497
    S,W,AB,AF  =R20   <- as written in S20  (pattern 3 of 5 in this row)  fmt #,##0
        values: S=65905.79792, W=45925, AB=67553.44287, AF=60093
    X,AG  =W20/S20   <- as written in X20  (pattern 4 of 5 in this row)  fmt 0%
        values: X=0.6968279188, AG=0.889562359
    Z  =Q20*1.025   <- as written in Z20  (pattern 5 of 5 in this row)  fmt #,##0
        values: Z=241262.296
    AE  entered values: AE=60093  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,K:P,T:U,AC:AD  EMPTY (no value, no formula)
[21] B="Cross River" | C="Etung"
    D  entered values: D=0.2123552124  fmt 0.0%
    E  entered values: E=0.003861003861  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L,T  entered values: I=102657.6601, L=12011, T=25283  fmt #,##0
    J,R,AA  =I21*0.28   <- as written in J21  (pattern 1 of 8 in this row)  fmt #,##0
        values: J=28744.14483, R=29462.74845, AA=30199.31716
    K,S,AB  =J21   <- as written in K21  (pattern 2 of 8 in this row)  fmt #,##0
        values: K=28744.14483, S=29462.74845, AB=30199.31716
    N  =L21   <- as written in N21  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=12011
    O  =N21/K21   <- as written in O21  (pattern 4 of 8 in this row)  fmt 0%
        values: O=0.4178590134
    Q  =I21*1.025   <- as written in Q21  (pattern 5 of 8 in this row)  fmt #,##0
        values: Q=105224.1016
    W,AF  =T21   <- as written in W21  (pattern 6 of 8 in this row)  fmt #,##0
        values: W=25283, AF=26575
    X,AG  =W21/S21   <- as written in X21  (pattern 7 of 8 in this row)  fmt 0%
        values: X=0.8581344691, AG=0.8799867844
    Z  =Q21*1.025   <- as written in Z21  (pattern 8 of 8 in this row)  fmt #,##0
        values: Z=107854.7041
    AC  entered values: AC=26575  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,M,P,U:V,Y,AD:AE  EMPTY (no value, no formula)
[22] B="Cross River" | C="Ikom"
    D  entered values: D=0.1724137931  fmt 0.0%
    E  entered values: E=0.003831417625  fmt 0%
    F:G  entered values: F=1, G=0  fmt 0
    I  entered values: I=207863.9685  fmt #,##0
    J,R,AA  =I22*0.28   <- as written in J22  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=58201.91119, R=59656.95897, AA=61148.38295
    Q  =I22*1.025   <- as written in Q22  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=213060.5678
    Z  =Q22*1.025   <- as written in Z22  (pattern 3 of 3 in this row)  fmt #,##0
        values: Z=218387.0819
    H,K:P,S:Y  EMPTY (no value, no formula)
[23] B="Cross River" | C="Obanliku"
    D  entered values: D=0.1967871486  fmt 0.0%
    E  entered values: E=0.2369477912  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,L:M,T:U  entered values: I=141224.0473, L=35032, M=35032, T=38937, U=38937  fmt #,##0
    J,R,AA  =I23*0.28   <- as written in J23  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=39542.73323, R=40531.30156, AA=41544.5841
    K,S,AB  =J23   <- as written in K23  (pattern 2 of 7 in this row)  fmt #,##0
        values: K=39542.73323, S=40531.30156, AB=41544.5841
    N,W,AF  =L23   <- as written in N23  (pattern 3 of 7 in this row)  fmt #,##0
        values: N=35032, W=38937, AF=38893
    O  =N23/K23   <- as written in O23  (pattern 4 of 7 in this row)  fmt 0%
        values: O=0.8859276316
    Q  =I23*1.025   <- as written in Q23  (pattern 5 of 7 in this row)  fmt #,##0
        values: Q=144754.6484
    X,AG  =W23/S23   <- as written in X23  (pattern 6 of 7 in this row)  fmt 0%
        values: X=0.9606649305, AG=0.9361749754
    Z  =Q23*1.025   <- as written in Z23  (pattern 7 of 7 in this row)  fmt #,##0
        values: Z=148373.5146
    AC:AD  entered values: AC=38861, AD=38893  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,P,V,Y,AE  EMPTY (no value, no formula)
[24] B="Cross River" | C="Obubra"
    D  entered values: D=0.125  fmt 0.0%
    E  entered values: E=0.003787878788  fmt 0%
    F:G  entered values: F=1, G=0  fmt 0
    I  entered values: I=220742.8991  fmt #,##0
    J,R,AA  =I24*0.28   <- as written in J24  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=61808.01176, R=63353.21205, AA=64937.04235
    Q  =I24*1.025   <- as written in Q24  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=226261.4716
    Z  =Q24*1.025   <- as written in Z24  (pattern 3 of 3 in this row)  fmt #,##0
        values: Z=231918.0084
    H,K:P,S:Y  EMPTY (no value, no formula)
[25] B="Cross River" | C="Obudu"
    D  entered values: D=0.1304347826  fmt 0.0%
    E  entered values: E=0.3280632411  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U  entered values: I=204949.216, M=49807, U=52173  fmt #,##0
    J,R,AA  =I25*0.28   <- as written in J25  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=57385.78049, R=58820.425, AA=60290.93563
    K,N,S,AB  =J25   <- as written in K25  (pattern 2 of 7 in this row)  fmt #,##0
        values: K=57385.78049, N=49807, S=58820.425, AB=60290.93563
    O  =N25/K25   <- as written in O25  (pattern 3 of 7 in this row)  fmt 0%
        values: O=0.8679327801
    Q  =I25*1.025   <- as written in Q25  (pattern 4 of 7 in this row)  fmt #,##0
        values: Q=210072.9464
    W,AF  =U25   <- as written in W25  (pattern 5 of 7 in this row)  fmt #,##0
        values: W=52173, AF=58283
    X,AG  =W25/S25   <- as written in X25  (pattern 6 of 7 in this row)  fmt 0%
        values: X=0.8869878108, AG=0.9666958954
    Z  =Q25*1.025   <- as written in Z25  (pattern 7 of 7 in this row)  fmt #,##0
        values: Z=215324.7701
    AD  entered values: AD=58283  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,L,P,T,V,Y,AC,AE  EMPTY (no value, no formula)
[26] B="Cross River" | C="Odukpani"
    D  entered values: D=0.5020242915  fmt 0.0%
    E  entered values: E=0.008097165992  fmt 0%
    F:G  entered values: F=3, G=0  fmt 0
    I,L,T,V  entered values: I=246344.59, L=68773, T=70575, V=67530  fmt #,##0
    J,R,AA  =I26*0.28   <- as written in J26  (pattern 1 of 8 in this row)  fmt #,##0
        values: J=68976.48521, R=70700.89734, AA=72468.41977
    K,S,AB  =J26   <- as written in K26  (pattern 2 of 8 in this row)  fmt #,##0
        values: K=68976.48521, S=70700.89734, AB=72468.41977
    N  =L26   <- as written in N26  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=68773
    O  =N26/K26   <- as written in O26  (pattern 4 of 8 in this row)  fmt 0%
        values: O=0.9970499337
    Q  =I26*1.025   <- as written in Q26  (pattern 5 of 8 in this row)  fmt #,##0
        values: Q=252503.2048
    W,AF  =T26   <- as written in W26  (pattern 6 of 8 in this row)  fmt #,##0
        values: W=70575, AF=72430
    X,AG  =W26/S26   <- as written in X26  (pattern 7 of 8 in this row)  fmt 0%
        values: X=0.9982192965, AG=0.9994698412
    Z  =Q26*1.025   <- as written in Z26  (pattern 8 of 8 in this row)  fmt #,##0
        values: Z=258815.7849
    AC,AE  entered values: AC=72430, AE=51560  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,M,P,U,Y,AD  EMPTY (no value, no formula)
[27] B="Cross River" | C="Ogoja"
    D  entered values: D=0.126984127  fmt 0.0%
    E  entered values: E=0.123015873  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U  entered values: I=220047.8132, M=49926, U=46569  fmt #,##0
    J,R,AA  =I27*0.28   <- as written in J27  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=61613.3877, R=63153.7224, AA=64732.56546
    K,N,S,AB  =J27   <- as written in K27  (pattern 2 of 7 in this row)  fmt #,##0
        values: K=61613.3877, N=49926, S=63153.7224, AB=64732.56546
    O  =N27/K27   <- as written in O27  (pattern 3 of 7 in this row)  fmt 0%
        values: O=0.8103109058
    Q  =I27*1.025   <- as written in Q27  (pattern 4 of 7 in this row)  fmt #,##0
        values: Q=225549.0086
    W,AF  =U27   <- as written in W27  (pattern 5 of 7 in this row)  fmt #,##0
        values: W=46569, AF=53201
    X,AG  =W27/S27   <- as written in X27  (pattern 6 of 7 in this row)  fmt 0%
        values: X=0.7373912136, AG=0.8218583587
    Z  =Q27*1.025   <- as written in Z27  (pattern 7 of 7 in this row)  fmt #,##0
        values: Z=231187.7338
    AD  entered values: AD=53201  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,L,P,T,V,Y,AC,AE  EMPTY (no value, no formula)
[28] B="Cross River" | C="Yakur" | AK="State decided to stop treatment for SCH, due to previous prevalence data showing treatment was not required. State continued to treat for STH"
    D  entered values: D=0.3147410359  fmt 0.0%
    E  entered values: E=0.003984063745  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    I,L:M,T:U  entered values: I=251472.6087, L=53389, M=48714, T=55595, U=53929  fmt #,##0
    J,R,AA  =I28*0.28   <- as written in J28  (pattern 1 of 8 in this row)  fmt #,##0
        values: J=70412.33044, R=72172.6387, AA=73976.95467
    K,S,AB  =J28   <- as written in K28  (pattern 2 of 8 in this row)  fmt #,##0
        values: K=70412.33044, S=72172.6387, AB=73976.95467
    N  =L28   <- as written in N28  (pattern 3 of 8 in this row)  fmt #,##0
        values: N=53389
    O  =N28/K28   <- as written in O28  (pattern 4 of 8 in this row)  fmt 0%
        values: O=0.758233674
    Q  =I28*1.025   <- as written in Q28  (pattern 5 of 8 in this row)  fmt #,##0
        values: Q=257759.4239
    W,AF  =T28   <- as written in W28  (pattern 6 of 8 in this row)  fmt #,##0
        values: W=55595, AF=71172
    X,AG  =W28/S28   <- as written in X28  (pattern 7 of 8 in this row)  fmt 0%
        values: X=0.7703057696, AG=0.9620833991
    Z  =Q28*1.025   <- as written in Z28  (pattern 8 of 8 in this row)  fmt #,##0
        values: Z=264203.4095
    AC  entered values: AC=71172  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,P,V,Y,AD:AE  EMPTY (no value, no formula)
[29] B="Cross River" | C="Yala"
    D  entered values: D=0.1340996169  fmt 0.0%
    E  entered values: E=0.153256705  fmt 0%
    F:G  entered values: F=1, G=2  fmt 0
    I,M,U  entered values: I=269896.8656, M=62209, U=69194  fmt #,##0
    J,R,AA  =I29*0.28   <- as written in J29  (pattern 1 of 7 in this row)  fmt #,##0
        values: J=75571.12235, R=77460.40041, AA=79396.91042
    K,N,S,AB  =J29   <- as written in K29  (pattern 2 of 7 in this row)  fmt #,##0
        values: K=75571.12235, N=62209, S=77460.40041, AB=79396.91042
    O  =N29/K29   <- as written in O29  (pattern 3 of 7 in this row)  fmt 0%
        values: O=0.82318481
    Q  =I29*1.025   <- as written in Q29  (pattern 4 of 7 in this row)  fmt #,##0
        values: Q=276644.2872
    W,AF  =U29   <- as written in W29  (pattern 5 of 7 in this row)  fmt #,##0
        values: W=69194, AF=59671
    X,AG  =W29/S29   <- as written in X29  (pattern 6 of 7 in this row)  fmt 0%
        values: X=0.8932822401, AG=0.7515531736
    Z  =Q29*1.025   <- as written in Z29  (pattern 7 of 7 in this row)  fmt #,##0
        values: Z=283560.3944
    AD  entered values: AD=59671  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H,L,P,T,V,Y,AC,AE  EMPTY (no value, no formula)
[30]
    I:N,Q,S:W,Z:AF  =SUM(I12:I29)   <- as written in I30  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=3698120.725, J=1035473.803, K=609696.2295, L=256517, M=319408, N=492306.5506, Q=3790573.743, S=812427.6837, T=302945, U=452597, V=113455, W=708601, Z=3885338.087, AA=1087894.664, AB=644406.4927, AC=313907, AD=245497, AE=111653, AF=580636
    O  =N30/K30   <- as written in O30  (pattern 2 of 4 in this row)  fmt 0%
        values: O=0.8074620226
    R  =Q30*0.28   <- as written in R30  (pattern 3 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: R=1061360.648
    X,AG  =W30/S30   <- as written in X30  (pattern 4 of 4 in this row)  fmt 0%
        values: X=0.8722019378, AG=0.9010399594
    P,Y  EMPTY (no value, no formula)
[32] B="Rivers" | D="Prevalence" | F="Endemicity" | Q="2017 Target and Treatment" | Z="2018 Target and Treatment"
[33] B="Country administrative structure" | Q="Population" | R="R1 MDA: June 2017" | Y="Notes" | Z="Population" | AB="R1 MDA: June 2018" | AE="R2: November 2018" | AH="Combined" | AK="Notes"
[34] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | H="LF" | Q="TOTAL POP 2017" | R="R1 Target: SAC POP 2017" | S="Total Treated (STH)" | T="2017 Total Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="R1 Target: SAC POP 2018" | AC="R1: Total treated (STH)" | AD="R1: Treatment Coverage" | AE="R2 Target: SAC POP 2018" | AF="R2: Total treated (STH)" | AG="R2: Treatment Coverage" | AH="2018 Total Target" | AI="2018 Total SAC Treated" | AJ="2018 Total Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[35] B="Rivers" | C="Abua/Odual"
    D  entered values: D=0.859437751  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=0  fmt 0
    Q:S,Z,AB:AC,AE  entered values: Q=371304.7791, R=103965.3382, S=90525, Z=380587.3986, AB=106564, AC=97837, AE=106564  fmt #,##0
    T,AD,AG,AJ  =S35/R35   <- as written in T35  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.8707228929, AD=0.9181055516, AG=0.4246274539, AJ=0.9181055516
    AA  =Z35*0.28   <- as written in AA35  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=106564.4716
    AF  entered values: AF=45250
    AH:AI  =AB35   <- as written in AH35  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=106564, AI=97837
    I:P,U:Y  EMPTY (no value, no formula)
[36] B="Rivers" | C="Ahoada East"
    D  entered values: D=0.6036363636  fmt 0.0%
    E  entered values: E=0.003636363636  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AB,AE  entered values: Q=218786.5139, R=61260.2239, Z=224256.1768, AB=62792, AE=62792  fmt #,##0
    S,AC,AF  entered values: S=60152, AC=62325, AF=51924
    T,AD,AG,AJ  =S36/R36   <- as written in T36  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.9819095682, AD=0.9925627468, AG=0.8269206268, AJ=0.9925627468
    AA  =Z36*0.28   <- as written in AA36  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=62791.7295
    AH:AI  =AB36   <- as written in AH36  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=62792, AI=62325
    I:P,U:Y  EMPTY (no value, no formula)
[37] B="Rivers" | C="Ahoada West"
    D  entered values: D=0.4379844961  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB  entered values: Q=327267.2146, R=91634.82009, Z=335448.895, AB=93926  fmt #,##0
    S,AC  entered values: S=87566, AC=88397
    T,AD,AJ  =S37/R37   <- as written in T37  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.9555974455, AD=0.9411345101, AJ=0.9411345101
    AA  =Z37*0.28   <- as written in AA37  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=93925.6906
    AH:AI  =AB37   <- as written in AH37  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=93926, AI=88397
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[38] B="Rivers" | C="Akuku Toro"
    D  entered values: D=0.3103448276  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AB  entered values: Q=204693.3911, R=57314.14952, Z=209810.7259, AB=58747  fmt #,##0
    S,AC  entered values: S=18805, AC=39579
    T,AD,AJ  =S38/R38   <- as written in T38  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.3281039701, AD=0.6737195091, AJ=0.6737195091
    AA  =Z38*0.28   <- as written in AA38  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=58747.00326
    AH:AI  =AB38   <- as written in AH38  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=58747, AI=39579
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[39] B="Rivers" | C="Andoni" | AK="No first round treatment due to community-based LF treatment"
    D  entered values: D=0.7520661157  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE  entered values: Q=276862.0936, R=77521.3862, Z=283783.6459, AE=79459  fmt #,##0
    S,AF  entered values: S=75641, AF=53658
    T,AG,AJ  =S39/R39   <- as written in T39  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.9757436458, AG=0.6752916598, AJ=0.6752916598
    AA  =Z39*0.28   <- as written in AA39  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=79459.42086
    AH:AI  =AE39   <- as written in AH39  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=79459, AI=53658
    I:P,U:Y,AB:AD  EMPTY (no value, no formula)
[40] B="Rivers" | C="Asari-Toru"
    D  entered values: D=0.2880658436  fmt 0.0%
    E  entered values: E=0.004115226337  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AB  entered values: Q=288790.2734, R=80861.27655, Z=296010.0302, AB=82883  fmt #,##0
    S,AC  entered values: S=11324, AC=35236
    T,AD,AJ  =S40/R40   <- as written in T40  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.1400423105, AD=0.4251293993, AJ=0.4251293993
    AA  =Z40*0.28   <- as written in AA40  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=82882.80846
    AH:AI  =AB40   <- as written in AH40  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=82883, AI=35236
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[41] B="Rivers" | C="Bonny"
    D  entered values: D=0.526119403  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AB,AE  entered values: Q=282568.3585, R=79119.14037, Z=289632.5674, AB=81097, AE=81097  fmt #,##0
    S,AC,AF  entered values: S=22721, AC=51738, AF=67435
    T,AD,AG,AJ  =S41/R41   <- as written in T41  (pattern 1 of 4 in this row)  fmt 0%
        values: T=0.2871745054, AD=0.6379767439, AG=0.8315350753, AJ=0.8315350753
    AA  =Z41*0.28   <- as written in AA41  (pattern 2 of 4 in this row)  fmt #,##0
        values: AA=81097.11888
    AH  =AB41   <- as written in AH41  (pattern 3 of 4 in this row)  fmt #,##0
        values: AH=81097
    AI  =AF41   <- as written in AI41  (pattern 4 of 4 in this row)  fmt #,##0
        values: AI=67435
    I:P,U:Y  EMPTY (no value, no formula)
[42] B="Rivers" | C="Degama"
    D  entered values: D=0.3064516129  fmt 0.0%
    E  entered values: E=0.008064516129  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z,AB  entered values: Q=327723.8208, R=91762.66982, Z=335916.9163, AB=94057  fmt #,##0
    S,AC  entered values: S=54780, AC=63208
    T,AD,AJ  =S42/R42   <- as written in T42  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.5969747841, AD=0.6720180316, AJ=0.6720180316
    AA  =Z42*0.28   <- as written in AA42  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=94056.73656
    AH:AI  =AB42   <- as written in AH42  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=94057, AI=63208
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[43] B="Rivers" | C="Eleme"
    D  entered values: D=0.2316602317  fmt 0.0%
    E  entered values: E=0.003861003861  fmt 0%
    F:H,R,AB  entered values: F=2, G=0, H=0, R=70127.77788, AB=71881  fmt 0
    Q,Z  entered values: Q=250456.3496, Z=256717.7583  fmt #,##0
    S,AC  entered values: S=69075, AC=70622
    T,AD,AJ  =S43/R43   <- as written in T43  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.9849877193, AD=0.9824849404, AJ=0.9824849404
    AA  =Z43*0.28   <- as written in AA43  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=71880.97233
    AH:AI  =AB43   <- as written in AH43  (pattern 3 of 3 in this row)  fmt 0
        values: AH=71881, AI=70622
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[44] B="Rivers" | C="Emohua"
    D  entered values: D=0.5428571429  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=0  fmt 0
    Q:R,Z,AB,AE  entered values: Q=264911.6083, R=74175.25032, Z=271534.3985, AB=76030, AE=76030  fmt #,##0
    S,AC,AF  entered values: S=41388, AC=56888, AF=66517
    T,AD,AG,AJ  =S44/R44   <- as written in T44  (pattern 1 of 4 in this row)  fmt 0%
        values: T=0.5579758723, AD=0.7482309615, AG=0.8748783375, AJ=0.8748783375
    AA  =Z44*0.28   <- as written in AA44  (pattern 2 of 4 in this row)  fmt #,##0
        values: AA=76029.63158
    AH  =AB44   <- as written in AH44  (pattern 3 of 4 in this row)  fmt #,##0
        values: AH=76030
    AI  =AF44   <- as written in AI44  (pattern 4 of 4 in this row)  fmt #,##0
        values: AI=66517
    I:P,U:Y  EMPTY (no value, no formula)
[45] B="Rivers" | C="Etche" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.4324324324  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z  entered values: Q=327305.2651, R=91645.47424, Z=335487.8968  fmt #,##0
    S  entered values: S=90539
    T  =S45/R45   <- as written in T45  (pattern 1 of 2 in this row)  fmt 0%
        values: T=0.9879265807
    AA  =Z45*0.28   <- as written in AA45  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=93936.61109
    I:P,U:Y  EMPTY (no value, no formula)
[46] B="Rivers" | C="Gokana"
    D  entered values: D=0.516  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=0  fmt 0
    Q:R,Z,AB,AE  entered values: Q=300242.1657, R=84067.8064, Z=307748.2199, AB=86170, AE=86170  fmt #,##0
    S,AC,AF  entered values: S=70774, AC=72926, AF=68172
    T,AD,AG,AJ  =S46/R46   <- as written in T46  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.8418680471, AD=0.846303818, AG=0.7911338053, AJ=0.846303818
    AA  =Z46*0.28   <- as written in AA46  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=86169.50156
    AH:AI  =AB46   <- as written in AH46  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=86170, AI=72926
    I:P,U:Y  EMPTY (no value, no formula)
[47] B="Rivers" | C="Ikwere"
    D  entered values: D=0.3288888889  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H,R,AB  entered values: F=2, G=0, H=1, R=69702.34691, AB=71445  fmt 0
    Q,Z  entered values: Q=248936.9532, Z=255160.3771  fmt #,##0
    S,AC  entered values: S=32570, AC=42661
    T,AD,AJ  =S47/R47   <- as written in T47  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.467272645, AD=0.5971166632, AJ=0.5971166632
    AA  =Z47*0.28   <- as written in AA47  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=71444.90558
    AH:AI  =AB47   <- as written in AH47  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=71445, AI=42661
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[48] B="Rivers" | C="Khana" | AK="No first round treatment due to community-based LF treatment"
    D  entered values: D=0.5335968379  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE  entered values: Q=386038.2002, R=108090.6961, Z=395689.1552, AE=110793  fmt #,##0
    S,AF  entered values: S=106207, AF=86022
    T,AG,AJ  =S48/R48   <- as written in T48  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.9825730047, AG=0.776420893, AJ=0.776420893
    AA  =Z48*0.28   <- as written in AA48  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=110792.9635
    AH:AI  =AE48   <- as written in AH48  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=110793, AI=86022
    I:P,U:Y,AB:AD  EMPTY (no value, no formula)
[49] B="Rivers" | C="Obio/Akpor"
    D  entered values: D=0.2357723577  fmt 0.0%
    E  entered values: E=0.00406504065  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB  entered values: Q=609843.4456, R=170756.1648, Z=625089.5317, AB=175025  fmt #,##0
    S,AC  entered values: S=123536, AC=156011
    T,AD,AJ  =S49/R49   <- as written in T49  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.7234643632, AD=0.8913640908, AJ=0.8913640908
    AA  =Z49*0.28   <- as written in AA49  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=175025.0689
    AH:AI  =AB49   <- as written in AH49  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=175025, AI=156011
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[50] B="Rivers" | C="Ogba/Egbema/Ndoni"
    D  entered values: D=0.4686192469  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB  entered values: Q=372645.7317, R=104340.8049, Z=381961.875, AB=106949  fmt #,##0
    S,AC  entered values: S=93675, AC=98540
    T,AD,AJ  =S50/R50   <- as written in T50  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.8977791586, AD=0.9213737389, AJ=0.9213737389
    AA  =Z50*0.28   <- as written in AA50  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=106949.325
    AH:AI  =AB50   <- as written in AH50  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=106949, AI=98540
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[51] B="Rivers" | C="Ogu/Bolo" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.2941176471  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z  entered values: Q=97990.56786, R=27437.359, Z=100440.3321  fmt #,##0
    S  entered values: S=5741
    T  =S51/R51   <- as written in T51  (pattern 1 of 2 in this row)  fmt 0%
        values: T=0.2092402552
    AA  =Z51*0.28   <- as written in AA51  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=28123.29298
    I:P,U:Y  EMPTY (no value, no formula)
[52] B="Rivers" | C="Okrika" | AK="No treatment due to community-based LF treatment"
    D  entered values: D=0.4703557312  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=1  fmt 0
    Q:R,Z  entered values: Q=291317.3523, R=81568.85864, Z=298600.2861  fmt #,##0
    S  entered values: S=30168
    T  =S52/R52   <- as written in T52  (pattern 1 of 2 in this row)  fmt 0%
        values: T=0.3698470287
    AA  =Z52*0.28   <- as written in AA52  (pattern 2 of 2 in this row)  fmt #,##0
        values: AA=83608.08011
    I:P,U:Y  EMPTY (no value, no formula)
[53] B="Rivers" | C="Omumma" | AK="No first round treatment due to community-based LF treatment"
    D  entered values: D=0.5  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE  entered values: Q=131688.8895, R=36872.88906, Z=134981.1117, AE=37795  fmt #,##0
    S,AF  entered values: S=36278, AF=34068
    T,AG,AJ  =S53/R53   <- as written in T53  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.9838664918, AG=0.9013890726, AJ=0.9013890726
    AA  =Z53*0.28   <- as written in AA53  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=37794.71129
    AH:AI  =AE53   <- as written in AH53  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=37795, AI=34068
    I:P,U:Y,AB:AD  EMPTY (no value, no formula)
[54] B="Rivers" | C="Opopo/Nkoro" | AK="No first round treatment due to community-based LF treatment"
    D  entered values: D=0.520661157  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=3, G=0, H=1  fmt 0
    Q:R,Z,AE  entered values: Q=198795.5616, R=55662.75725, Z=203765.4507, AE=57054  fmt #,##0
    S,AF  entered values: S=16326, AF=45737
    T,AG,AJ  =S54/R54   <- as written in T54  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.2933020354, AG=0.8016440565, AJ=0.8016440565
    AA  =Z54*0.28   <- as written in AA54  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=57054.32618
    AH:AI  =AE54   <- as written in AH54  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=57054, AI=45737
    I:P,U:Y,AB:AD  EMPTY (no value, no formula)
[55] B="Rivers" | C="Oyigbo"
    D  entered values: D=0.17578125  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=1, G=0, H=0  fmt 0
    Q,Z  entered values: Q=160975.9758, Z=165000.3752  fmt #,##0
    AA  =Z55*0.28   <- as written in AA55  fmt #,##0
        values: AA=46200.10505
    I:P,R:Y  EMPTY (no value, no formula)
[56] B="Rivers" | C="Port-Harcourt"
    D  entered values: D=0.1982758621  fmt 0.0%
    E  entered values: E=0.004310344828  fmt 0%
    F:H  entered values: F=1, G=0, H=0  fmt 0
    Q:R,Z,AB  entered values: Q=709989.7718, R=198797.1361, Z=727739.5161, AB=203767  fmt #,##0
    S,AC  entered values: S=132065, AC=154117
    T,AD,AJ  =S56/R56   <- as written in T56  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.6643204353, AD=0.7563393484, AJ=0.7563393484
    AA  =Z56*0.28   <- as written in AA56  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=203767.0645
    AH:AI  =AB56   <- as written in AH56  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=203767, AI=154117
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[57] B="Rivers" | C="Tai"
    D  entered values: D=0.3591836735  fmt 0.0%
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=0, H=0  fmt 0
    Q:R,Z,AB  entered values: Q=154559.872, R=43276.76417, Z=158423.8688, AB=44359  fmt #,##0
    S,AC  entered values: S=14545, AC=28231
    T,AD,AJ  =S57/R57   <- as written in T57  (pattern 1 of 3 in this row)  fmt 0%
        values: T=0.3360925956, AD=0.6364210194, AJ=0.6364210194
    AA  =Z57*0.28   <- as written in AA57  (pattern 2 of 3 in this row)  fmt #,##0
        values: AA=44358.68327
    AH:AI  =AB57   <- as written in AH57  (pattern 3 of 3 in this row)  fmt #,##0
        values: AH=44359, AI=28231
    I:P,U:Y,AE:AG  EMPTY (no value, no formula)
[58] Y="Rivers treats for STH only Delay in data collection from the state government from R1 and timing aroung R2 coinciding with school-holidays, decision was made to not have R2 in 2017." | AK="Rivers treats for STH only"
    Q:S,Z:AC,AE,AH:AI  =SUM(Q35:Q57)   <- as written in Q58  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=6803694.155, R=1859961.09, S=1284401, Z=6973786.509, AA=1952660.223, AB=1415692, AC=1118316, AE=697754, AH=1700793, AI=1363127
    T,AD,AG,AJ  =S58/R58   <- as written in T58  (pattern 2 of 2 in this row)  fmt 0%
        values: T=0.6905526179, AD=0.7899430102, AG=0.7435041576, AJ=0.8014655517
    AF  entered values: AF=518783
    U:X  EMPTY (no value, no formula)
[60] B="Oyo" | D="Prevalence" | F="Endemicity" | Q="2017 Target and Treatment: Note: Oyo 2017 round was delayed and occured in February 2018, but treatment figures are still counted for 2017 treatments" | Z="2018 Target and Treatment: Note: October 2018 MDA is the only treatment round counted under 2018 coverage"
[61] B="Country administrative structure" | Q="Population" | S="MDA: February 2018" | Y="Notes" | Z="Population" | AB="MDA: October 2018" | AK="Notes"
[62] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | Q="TOTAL POP 2018" | R="2018 SAC Population" | S="Target: SAC POP 2018" | T="Total Treated (STH)" | U="Total Treated (SCH)" | V="Total Treated regardless of STH/SCH" | W="Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="Target: SAC POP 2018" | AC="Total Treated (STH)" | AD="Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[63] B="Oyo" | C="Afijo"
    D:E  entered values: D=0.6349, E=0.004  fmt 0%
    F:G  entered values: F=3, G=0  fmt 0
    Q,T,Z,AC  entered values: Q=180447.7682, T=36837, Z=180447.7682, AC=41304  fmt #,##0
    R,AA  =Q63*0.28   <- as written in R63  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=50525.3751, AA=50525.3751
    S,AB  =R63   <- as written in S63  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=50525.3751, AB=50525.3751
    V  =T63   <- as written in V63  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=36837
    W  =V63/S63   <- as written in W63  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.7290791989
    AD  =AC63/AB63   <- as written in AD63  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.8174902199
    H:P,U,X:Y  EMPTY (no value, no formula)
[64] B="Oyo" | C="Akinyele"
    D:E  entered values: D=0.6422, E=0.0431  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=284254.357, T=27774, U=27437, Z=284254.357, AC=62632  fmt #,##0
    R,AA  =Q64*0.28   <- as written in R64  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=79591.21996, AA=79591.21996
    S,AB  =R64   <- as written in S64  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=79591.21996, AB=79591.21996
    V  =T64   <- as written in V64  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=27774
    W  =V64/S64   <- as written in W64  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.3489580888
    AD  =AC64/AB64   <- as written in AD64  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.7869209698
    H:P,X:Y  EMPTY (no value, no formula)
[65] B="Oyo" | C="Atiba"
    D:E  entered values: D=0.563, E=0.0546  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=228230.3233, T=28542, U=28546, Z=228230.3233, AC=53721  fmt #,##0
    R,AA  =Q65*0.28   <- as written in R65  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=63904.49051, AA=63904.49051
    S,V,AB  =R65   <- as written in S65  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=63904.49051, V=28546, AB=63904.49051
    W  =V65/S65   <- as written in W65  (pattern 3 of 4 in this row)  fmt 0%
        values: W=0.4466978732
    AD  =AC65/AB65   <- as written in AD65  (pattern 4 of 4 in this row)  fmt 0%
        values: AD=0.8406451498
    H:P,X:Y  EMPTY (no value, no formula)
[66] B="Oyo" | C="Atisbo"
    D:E  entered values: D=0.1673, E=0.098  fmt 0%
    F:G  entered values: F=1, G=1  fmt 0
    Q,U,Z  entered values: Q=149002.9226, U=25160, Z=149002.9226  fmt #,##0
    R,AA  =Q66*0.28   <- as written in R66  (pattern 1 of 3 in this row)  fmt #,##0
        values: R=41720.81833, AA=41720.81833
    S,V  =R66   <- as written in S66  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=41720.81833, V=25160
    W  =V66/S66   <- as written in W66  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.603056244
    H:P,T,X:Y  EMPTY (no value, no formula)
[67] B="Oyo" | C="Egbeda"
    D:E  entered values: D=0.5064, E=0.0383  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=378684.3809, T=40933, U=40593, Z=378684.3809, AC=87009  fmt #,##0
    R,AA  =Q67*0.28   <- as written in R67  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=106031.6267, AA=106031.6267
    S,AB  =R67   <- as written in S67  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=106031.6267, AB=106031.6267
    V  =T67   <- as written in V67  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=40933
    W  =V67/S67   <- as written in W67  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.3860451951
    AD  =AC67/AB67   <- as written in AD67  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.8205947862
    H:P,X:Y  EMPTY (no value, no formula)
[68] B="Oyo" | C="Ibadan North" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.4039, E=0.0235  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=412605.1668, T=57396, U=53876, Z=412605.1668  fmt #,##0
    R,AA  =Q68*0.28   <- as written in R68  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=115529.4467, AA=115529.4467
    S  =R68   <- as written in S68  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=115529.4467
    V  =T68   <- as written in V68  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=57396
    W  =V68/S68   <- as written in W68  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.4968084037
    H:P,X:Y  EMPTY (no value, no formula)
[69] B="Oyo" | C="Ibadan North East"
    D:E  entered values: D=0.4681, E=0.0043  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    Q,T,Z  entered values: Q=444349.9226, T=94060, Z=444349.9226  fmt #,##0
    R,AA  =Q69*0.28   <- as written in R69  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=124417.9783, AA=124417.9783
    S  =R69   <- as written in S69  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=124417.9783
    V  =T69   <- as written in V69  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=94060
    W  =V69/S69   <- as written in W69  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.7560000673
    H:P,U,X:Y  EMPTY (no value, no formula)
[70] B="Oyo" | C="Ibadan North West"
    D:E  entered values: D=0.4458, E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    Q,T,Z  entered values: Q=205544.7386, T=41213, Z=205544.7386  fmt #,##0
    R,AA  =Q70*0.28   <- as written in R70  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=57552.5268, AA=57552.5268
    S  =R70   <- as written in S70  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=57552.5268
    V  =T70   <- as written in V70  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=41213
    W  =V70/S70   <- as written in W70  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.7160936677
    H:P,U,X:Y  EMPTY (no value, no formula)
[71] B="Oyo" | C="Ibadan South East" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.4856, E=0.0123  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=357802.2921, T=31194, U=27462, Z=357802.2921  fmt #,##0
    R,AA  =Q71*0.28   <- as written in R71  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=100184.6418, AA=100184.6418
    S  =R71   <- as written in S71  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=100184.6418
    V  =T71   <- as written in V71  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=31194
    W  =V71/S71   <- as written in W71  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.3113650899
    H:P,X:Y  EMPTY (no value, no formula)
[72] B="Oyo" | C="Ibadan South West" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.4896, E=0.0415  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=380045.4084, T=27938, U=26799, Z=380045.4084  fmt #,##0
    R,AA  =Q72*0.28   <- as written in R72  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=106412.7144, AA=106412.7144
    S  =R72   <- as written in S72  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=106412.7144
    V  =T72   <- as written in V72  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=27938
    W  =V72/S72   <- as written in W72  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.2625438151
    H:P,X:Y  EMPTY (no value, no formula)
[73] B="Oyo" | C="Ibarapa Central" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.4453, E=0.0642  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=138495.3062, T=12444, U=12473, Z=138495.3062  fmt #,##0
    R,AA  =Q73*0.28   <- as written in R73  (pattern 1 of 3 in this row)  fmt #,##0
        values: R=38778.68574, AA=38778.68574
    S,V  =R73   <- as written in S73  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=38778.68574, V=12473
    W  =V73/S73   <- as written in W73  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.3216457639
    H:P,X:Y  EMPTY (no value, no formula)
[74] B="Oyo" | C="Ibarapa East" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.308, E=0.0304  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,U,Z  entered values: Q=159000.8261, U=30225, Z=159000.8261  fmt #,##0
    R,AA  =Q74*0.28   <- as written in R74  (pattern 1 of 3 in this row)  fmt #,##0
        values: R=44520.23132, AA=44520.23132
    S,V  =R74   <- as written in S74  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=44520.23132, V=30225
    W  =V74/S74   <- as written in W74  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.6789048283
    H:P,T,X:Y  EMPTY (no value, no formula)
[75] B="Oyo" | C="Ibarapa North" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.3891, E=0.0117  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,U,Z  entered values: Q=135957.501, U=26602, Z=135957.501  fmt #,##0
    R,AA  =Q75*0.28   <- as written in R75  (pattern 1 of 3 in this row)  fmt #,##0
        values: R=38068.10029, AA=38068.10029
    S,V  =R75   <- as written in S75  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=38068.10029, V=26602
    W  =V75/S75   <- as written in W75  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.6988003026
    H:P,T,X:Y  EMPTY (no value, no formula)
[76] B="Oyo" | C="Ido"
    D:E  entered values: D=0.2955, E=0  fmt 0%
    F:G  entered values: F=2, G=0  fmt 0
    Q,T,Z  entered values: Q=138874.5649, T=30121, Z=138874.5649  fmt #,##0
    R,AA  =Q76*0.28   <- as written in R76  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=38884.87817, AA=38884.87817
    S  =R76   <- as written in S76  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=38884.87817
    V  =T76   <- as written in V76  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=30121
    W  =V76/S76   <- as written in W76  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.7746198888
    H:P,U,X:Y  EMPTY (no value, no formula)
[77] B="Oyo" | C="Irepo"
    D:E  entered values: D=0.525, E=0.095  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=164820.1601, T=17453, U=16195, Z=164820.1601, AC=40595  fmt #,##0
    R,AA  =Q77*0.28   <- as written in R77  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=46149.64482, AA=46149.64482
    S,AB  =R77   <- as written in S77  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=46149.64482, AB=46149.64482
    V  =T77   <- as written in V77  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=17453
    W  =V77/S77   <- as written in W77  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.3781827589
    AD  =AC77/AB77   <- as written in AD77  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.8796384058
    H:P,X:Y  EMPTY (no value, no formula)
[78] B="Oyo" | C="Iseyin"
    D:E  entered values: D=0.6491, E=0.0679  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=345536.9061, T=40998, U=38095, Z=345536.9061, AC=83477  fmt #,##0
    R,AA  =Q78*0.28   <- as written in R78  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=96750.3337, AA=96750.3337
    S,AB  =R78   <- as written in S78  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=96750.3337, AB=96750.3337
    V  =T78   <- as written in V78  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=40998
    W  =V78/S78   <- as written in W78  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.4237504764
    AD  =AC78/AB78   <- as written in AD78  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.8628083936
    H:P,X:Y  EMPTY (no value, no formula)
[79] B="Oyo" | C="Itesiwaju"
    D:E  entered values: D=0.4222, E=0.0852  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=173022.637, T=32869, U=32416, Z=173022.637  fmt #,##0
    R,AA  =Q79*0.28   <- as written in R79  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=48446.33836, AA=48446.33836
    S  =R79   <- as written in S79  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=48446.33836
    V  =T79   <- as written in V79  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=32869
    W  =V79/S79   <- as written in W79  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.6784620079
    H:P,X:Y  EMPTY (no value, no formula)
[80] B="Oyo" | C="Iwajowa"
    D:E  entered values: D=0.4335, E=0.1407  fmt 0%
    F:G  entered values: F=2, G=2  fmt 0
    Q,T:U,Z  entered values: Q=138496.6511, T=26145, U=25138, Z=138496.6511  fmt #,##0
    R,AA  =Q80*0.28   <- as written in R80  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=38779.06231, AA=38779.06231
    S  =R80   <- as written in S80  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=38779.06231
    V  =T80   <- as written in V80  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=26145
    W  =V80/S80   <- as written in W80  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.6742040276
    H:P,X:Y  EMPTY (no value, no formula)
[81] B="Oyo" | C="Kajola" | Y="No treatment due to community-based LF treatment" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.2944, E=0.004  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,Z  entered values: Q=270318.619, Z=270318.619  fmt #,##0
    R,AA  =Q81*0.28   <- as written in R81  fmt #,##0
        values: R=75689.21332, AA=75689.21332
    H:P,S:X  EMPTY (no value, no formula)
[82] B="Oyo" | C="Lagelu"
    D:E  entered values: D=0.5685, E=0.0685  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=198985.7158, T=28483, U=27036, Z=198985.7158, AC=47236  fmt #,##0
    R,AA  =Q82*0.28   <- as written in R82  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=55716.00042, AA=55716.00042
    S,AB  =R82   <- as written in S82  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=55716.00042, AB=55716.00042
    V  =T82   <- as written in V82  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=28483
    W  =V82/S82   <- as written in W82  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.5112175998
    AD  =AC82/AB82   <- as written in AD82  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.8477995486
    H:P,X:Y  EMPTY (no value, no formula)
[83] B="Oyo" | C="Ogbomosho North"
    D:E  entered values: D=0.4542, E=0.0199  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=267256.3072, T=21461, U=21461, Z=267256.3072  fmt #,##0
    R,AA  =Q83*0.28   <- as written in R83  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=74831.766, AA=74831.766
    S  =R83   <- as written in S83  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=74831.766
    V  =T83   <- as written in V83  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=21461
    W  =V83/S83   <- as written in W83  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.286789971
    H:P,X:Y  EMPTY (no value, no formula)
[84] B="Oyo" | C="Ogbomosho South"
    D:E  entered values: D=0.4576, E=0.0381  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=135584.9668, T=19271, U=19626, Z=135584.9668  fmt #,##0
    R,AA  =Q84*0.28   <- as written in R84  (pattern 1 of 3 in this row)  fmt #,##0
        values: R=37963.79071, AA=37963.79071
    S,V  =R84   <- as written in S84  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=37963.79071, V=19626
    W  =V84/S84   <- as written in W84  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.516966289
    H:P,X:Y  EMPTY (no value, no formula)
[85] B="Oyo" | C="Ogo Oluwa" | Y="No treatment due to community-based LF treatment"
    D:E  entered values: D=0.5446, E=0.1964  fmt 0%
    F:G  entered values: F=3, G=2  fmt 0
    Q,U,Z,AC  entered values: Q=87665.23312, U=18981, Z=87665.23312, AC=21043  fmt #,##0
    R,AA  =Q85*0.28   <- as written in R85  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=24546.26527, AA=24546.26527
    S,V,AB  =R85   <- as written in S85  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=24546.26527, V=18981, AB=24546.26527
    W  =V85/S85   <- as written in W85  (pattern 3 of 4 in this row)  fmt 0%
        values: W=0.773274459
    AD  =AC85/AB85   <- as written in AD85  (pattern 4 of 4 in this row)  fmt 0%
        values: AD=0.8572790918
    H:P,T,X  EMPTY (no value, no formula)
[86] B="Oyo" | C="Olorunsogo"
    D:E  entered values: D=0.444, E=0.0579  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=109956.7654, T=14113, U=13539, Z=109956.7654  fmt #,##0
    R,AA  =Q86*0.28   <- as written in R86  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=30787.89431, AA=30787.89431
    S  =R86   <- as written in S86  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=30787.89431
    V  =T86   <- as written in V86  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=14113
    W  =V86/S86   <- as written in W86  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.458394454
    H:P,X:Y  EMPTY (no value, no formula)
[87] B="Oyo" | C="Oluyole"
    D:E  entered values: D=0.5357, E=0.0317  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=272642.5869, T=36655, U=35773, Z=272642.5869, AC=68736  fmt #,##0
    R,AA  =Q87*0.28   <- as written in R87  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=76339.92433, AA=76339.92433
    S,AB  =R87   <- as written in S87  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=76339.92433, AB=76339.92433
    V  =T87   <- as written in V87  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=36655
    W  =V87/S87   <- as written in W87  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.4801550476
    AD  =AC87/AB87   <- as written in AD87  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.9003938713
    H:P,X:Y  EMPTY (no value, no formula)
[88] B="Oyo" | C="Ona-Ara"
    D:E  entered values: D=0.502, E=0.0558  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=356474.8869, T=39773, U=39438, Z=356474.8869, AC=75211  fmt #,##0
    R,AA  =Q88*0.28   <- as written in R88  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=99812.96832, AA=99812.96832
    S,AB  =R88   <- as written in S88  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=99812.96832, AB=99812.96832
    V  =T88   <- as written in V88  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=39773
    W  =V88/S88   <- as written in W88  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.398475275
    AD  =AC88/AB88   <- as written in AD88  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.7535193198
    H:P,X:Y  EMPTY (no value, no formula)
[89] B="Oyo" | C="Orelope" | Y="No treatment due to community-based LF treatment" | AK="not targeted in the October 2018 round because the LGA has an endemicity that does not require a second round of treatment (first round of treatment was in Feb 2018)"
    D:E  entered values: D=0.428, E=0.088  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,U,Z  entered values: Q=140461.5337, U=29332, Z=140461.5337  fmt #,##0
    R,AA  =Q89*0.28   <- as written in R89  (pattern 1 of 3 in this row)  fmt #,##0
        values: R=39329.22943, AA=39329.22943
    S,V  =R89   <- as written in S89  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=39329.22943, V=29332
    W  =V89/S89   <- as written in W89  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.7458066284
    H:P,T,X  EMPTY (no value, no formula)
[90] B="Oyo" | C="Ori Ire"
    D:E  entered values: D=0.4641, E=0.038  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=202577.9138, T=21315, U=21420, Z=202577.9138  fmt #,##0
    R,AA  =Q90*0.28   <- as written in R90  (pattern 1 of 3 in this row)  fmt #,##0
        values: R=56721.81587, AA=56721.81587
    S,V  =R90   <- as written in S90  (pattern 2 of 3 in this row)  fmt #,##0
        values: S=56721.81587, V=21420
    W  =V90/S90   <- as written in W90  (pattern 3 of 3 in this row)  fmt 0%
        values: W=0.3776324801
    H:P,X:Y  EMPTY (no value, no formula)
[91] B="Oyo" | C="Oyo East"
    D:E  entered values: D=0.5463, E=0.0185  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,T:U,Z,AC  entered values: Q=166559.1013, T=22667, U=21630, Z=166559.1013, AC=37042  fmt #,##0
    R,AA  =Q91*0.28   <- as written in R91  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=46636.54837, AA=46636.54837
    S,AB  =R91   <- as written in S91  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=46636.54837, AB=46636.54837
    V  =T91   <- as written in V91  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=22667
    W  =V91/S91   <- as written in W91  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.4860351118
    AD  =AC91/AB91   <- as written in AD91  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.7942697582
    H:P,X:Y  EMPTY (no value, no formula)
[92] B="Oyo" | C="Oyo West" | Y="No treatment due to community-based LF treatment"
    D:E  entered values: D=0.6768, E=0.0494  fmt 0%
    F:G  entered values: F=3, G=1  fmt 0
    Q,U,Z,AC  entered values: Q=183222.2739, U=28911, Z=183222.2739, AC=42911  fmt #,##0
    R,AA  =Q92*0.28   <- as written in R92  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=51302.23668, AA=51302.23668
    S,V,AB  =R92   <- as written in S92  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=51302.23668, V=28911, AB=51302.23668
    W  =V92/S92   <- as written in W92  (pattern 3 of 4 in this row)  fmt 0%
        values: W=0.563542681
    AD  =AC92/AB92   <- as written in AD92  (pattern 4 of 4 in this row)  fmt 0%
        values: AD=0.8364352663
    H:P,T,X  EMPTY (no value, no formula)
[93] B="Oyo" | C="Saki East"
    D:E  entered values: D=0.4085, E=0.1064  fmt 0%
    F:G  entered values: F=2, G=2  fmt 0
    Q,T:U,Z  entered values: Q=148237.6809, T=21229, U=20239, Z=148237.6809  fmt #,##0
    R,AA  =Q93*0.28   <- as written in R93  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=41506.55064, AA=41506.55064
    S  =R93   <- as written in S93  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=41506.55064
    V  =T93   <- as written in V93  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=21229
    W  =V93/S93   <- as written in W93  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.5114614361
    H:P,X:Y  EMPTY (no value, no formula)
[94] B="Oyo" | C="Saki West"
    D:E  entered values: D=0.5292, E=0.1667  fmt 0%
    F:G  entered values: F=3, G=2  fmt 0
    Q,T:U,Z,AC  entered values: Q=373881.7829, T=32133, U=28969, Z=373881.7829, AC=87712  fmt #,##0
    R,AA  =Q94*0.28   <- as written in R94  (pattern 1 of 5 in this row)  fmt #,##0
        values: R=104686.8992, AA=104686.8992
    S,AB  =R94   <- as written in S94  (pattern 2 of 5 in this row)  fmt #,##0
        values: S=104686.8992, AB=104686.8992
    V  =T94   <- as written in V94  (pattern 3 of 5 in this row)  fmt #,##0
        values: V=32133
    W  =V94/S94   <- as written in W94  (pattern 4 of 5 in this row)  fmt 0%
        values: W=0.306943851
    AD  =AC94/AB94   <- as written in AD94  (pattern 5 of 5 in this row)  fmt 0%
        values: AD=0.8378507784
    H:P,X:Y  EMPTY (no value, no formula)
[95] B="Oyo" | C="Sulere"
    D:E  entered values: D=0.4816, E=0.0286  fmt 0%
    F:G  entered values: F=2, G=1  fmt 0
    Q,T:U,Z  entered values: Q=191068.3553, T=14220, U=14212, Z=191068.3553  fmt #,##0
    R,AA  =Q95*0.28   <- as written in R95  (pattern 1 of 4 in this row)  fmt #,##0
        values: R=53499.13947, AA=53499.13947
    S  =R95   <- as written in S95  (pattern 2 of 4 in this row)  fmt #,##0
        values: S=53499.13947
    V  =T95   <- as written in V95  (pattern 3 of 4 in this row)  fmt #,##0
        values: V=14220
    W  =V95/S95   <- as written in W95  (pattern 4 of 4 in this row)  fmt 0%
        values: W=0.2657986678
    H:P,X:Y  EMPTY (no value, no formula)
[96] Y="Y1R1 treatment was planned for November 2017, but was delayed to Feb 2018. Y1R1 is counted under 2017 treatment figures. Note: a second round in October 2018 accounts for 2018 treatment" | AK="STH treatment only across 13 LGAs"
    Q:V,Z:AC  =SUM(Q63:Q95)   <- as written in Q96  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=7520065.556, R=2105618.356, S=2029929.142, T=817237, U=751584, V=976941, Z=7520065.556, AA=2105618.356, AB=901993.5334, AC=748629
    W  =V96/S96   <- as written in W96  (pattern 2 of 3 in this row)  fmt 0%
        values: W=0.4812685229
    AD  =AC96/AB96   <- as written in AD96  (pattern 3 of 3 in this row)  fmt 0%
        values: AD=0.8299715822
    X  EMPTY (no value, no formula)
[98] B="Ogun" | D="Prevalence" | F="Endemicity" | Q="2017 Target and Treatment" | Z="2018 Target and Treatment"
[99] B="Country administrative structure" | Q="Population" | R="MDA: December 2017" | Y="Notes" | Z="Population" | AC="MDA: June 2018" | AK="Notes"
[100] B="State" | C="District/LGA" | D="STH" | E="SCH" | F="STH" | G="SCH" | Q="TOTAL POP 2017" | R="Target: SAC POP 2017" | S="Total Treated (STH)" | T="Total Treated (SCH)" | U="Total Treated regardless of STH/SCH" | V="2017 Total Treatment Coverage (%)" | Y="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year." | Z="TOTAL POP 2018" | AA="2018 SAC Population" | AB="Target: SAC POP 2018" | AC="Total Treated (STH)" | AD="Total Treated (SCH)" | AE="Total Treated regardless of STH/SCH" | AF="2017 Total Treatment Coverage (%)" | AK="Total population is an estimated increase at 2.5% from the previous year. School-age children (SAC) population is estimated at 28% of total population of the current year."
[101] B="Ogun" | C="Abeokuta North" | Y="LF treatment was conducted by UNICEF at the community level"
    D:E  entered values: D=32, E=84
    F:G  entered values: F=2, G=3  fmt 0
    Q  entered values: Q=264161.0947  fmt #,##0
    R,T  entered values: R=73965.10652, T=14677  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T101   <- as written in U101  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=14677
    V  =U101/R101   <- as written in V101  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.1984314049
    Z  =Q101*1.025   <- as written in Z101  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=270765.1221
    AA  =Z101*0.28   <- as written in AA101  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=75814.23419
    H:P,S,W:X  EMPTY (no value, no formula)
[102] B="Ogun" | C="Abeokuta South" | Y="LF treatment was conducted by UNICEF at the community level"
    D:E  entered values: D=27, E=13
    F:G  entered values: F=2, G=2  fmt 0
    Q  entered values: Q=328386.4245  fmt #,##0
    R,T  entered values: R=91948.19887, T=21014  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T102   <- as written in U102  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=21014
    V  =U102/R102   <- as written in V102  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.2285417252
    Z  =Q102*1.025   <- as written in Z102  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=336596.0852
    AA  =Z102*0.28   <- as written in AA102  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=94246.90384
    H:P,S,W:X  EMPTY (no value, no formula)
[103] B="Ogun" | C="Ado-Odo/Ota" | Y="STH treatment only"
    D:E  entered values: D=35.4, E=0
    F:G  entered values: F=2, G=0  fmt 0
    Q  entered values: Q=690898.911  fmt #,##0
    R:S  entered values: R=193451.6951, S=120524  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S103   <- as written in U103  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=120524
    V  =U103/R103   <- as written in V103  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.6230185781
    Z  =Q103*1.025   <- as written in Z103  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=708171.3837
    AA  =Z103*0.28   <- as written in AA103  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=198287.9874
    H:P,T,W:X  EMPTY (no value, no formula)
[104] B="Ogun" | C="Egbado north"
    D:E  entered values: D=16, E=24
    F:G  entered values: F=1, G=2  fmt 0
    Q  entered values: Q=238571.4686  fmt #,##0
    R,T  entered values: R=66800.01122, T=18284  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T104   <- as written in U104  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=18284
    V  =U104/R104   <- as written in V104  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.2737125289
    Z  =Q104*1.025   <- as written in Z104  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=244535.7554
    AA  =Z104*0.28   <- as written in AA104  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=68470.0115
    H:P,S,W:Y  EMPTY (no value, no formula)
[105] B="Ogun" | C="Egbado south"
    D:E  entered values: D=18, E=40
    F:G  entered values: F=1, G=2  fmt 0
    Q  entered values: Q=221545.8322  fmt #,##0
    R,T  entered values: R=62032.83301, T=19492  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T105   <- as written in U105  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=19492
    V  =U105/R105   <- as written in V105  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.3142206966
    Z  =Q105*1.025   <- as written in Z105  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=227084.478
    AA  =Z105*0.28   <- as written in AA105  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=63583.65383
    H:P,S,W:Y  EMPTY (no value, no formula)
[106] B="Ogun" | C="Ewekoro" | Y="LF treatment was conducted by UNICEF at the community level"
    D:E  entered values: D=30, E=32
    F:G  entered values: F=2, G=2  fmt 0
    Q  entered values: Q=72369.4517  fmt #,##0
    R,T  entered values: R=20263.44648, T=8263  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T106   <- as written in U106  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=8263
    V  =U106/R106   <- as written in V106  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.4077786081
    Z  =Q106*1.025   <- as written in Z106  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=74178.68799
    AA  =Z106*0.28   <- as written in AA106  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=20770.03264
    H:P,S,W:X  EMPTY (no value, no formula)
[107] B="Ogun" | C="Ifo"
    D:E  entered values: D=7, E=2.3
    F:G  entered values: F=1, G=1  fmt 0
    Q  entered values: Q=688631.6252  fmt #,##0
    R,T  entered values: R=192816.8551, T=45985  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T107   <- as written in U107  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=45985
    V  =U107/R107   <- as written in V107  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.2384905613
    Z  =Q107*1.025   <- as written in Z107  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=705847.4159
    AA  =Z107*0.28   <- as written in AA107  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=197637.2764
    H:P,S,W:Y  EMPTY (no value, no formula)
[108] B="Ogun" | C="Ijebu East"
    D:E  entered values: D=78, E=40
    F:G  entered values: F=3, G=2  fmt 0
    Q  entered values: Q=144586.7013  fmt #,##0
    R:T,AC  entered values: R=40484.27638, S=7513, T=6709, AC=27737  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AE  =S108   <- as written in U108  (pattern 1 of 6 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=7513, AE=27737
    V  =U108/R108   <- as written in V108  (pattern 2 of 6 in this row)  fmt 0%
        values: V=0.1855782213
    Z  =Q108*1.025   <- as written in Z108  (pattern 3 of 6 in this row)  fmt #,##0
        values: Z=148201.3689
    AA  =Z108*0.28   <- as written in AA108  (pattern 4 of 6 in this row)  fmt #,##0
        values: AA=41496.38329
    AB  =AA108   <- as written in AB108  (pattern 5 of 6 in this row)  fmt #,##0
        values: AB=41496.38329
    AF  =AE108/AA108   <- as written in AF108  (pattern 6 of 6 in this row)  fmt 0%
        values: AF=0.6684196984
    H:P,W:Y,AD  EMPTY (no value, no formula)
[109] B="Ogun" | C="Ijebu north"
    D:E  entered values: D=67, E=3
    F:G  entered values: F=3, G=1  fmt 0
    Q  entered values: Q=373073.4719  fmt #,##0
    R:T,AC  entered values: R=104460.5721, S=11806, T=10726, AC=60511  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AE  =S109   <- as written in U109  (pattern 1 of 6 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=11806, AE=60511
    V  =U109/R109   <- as written in V109  (pattern 2 of 6 in this row)  fmt 0%
        values: V=0.1130187185
    Z  =Q109*1.025   <- as written in Z109  (pattern 3 of 6 in this row)  fmt #,##0
        values: Z=382400.3087
    AA  =Z109*0.28   <- as written in AA109  (pattern 4 of 6 in this row)  fmt #,##0
        values: AA=107072.0864
    AB  =AA109   <- as written in AB109  (pattern 5 of 6 in this row)  fmt #,##0
        values: AB=107072.0864
    AF  =AE109/AA109   <- as written in AF109  (pattern 6 of 6 in this row)  fmt 0%
        values: AF=0.565142625
    H:P,W:Y,AD  EMPTY (no value, no formula)
[110] B="Ogun" | C="Ijebu North East"
    D:E  entered values: D=40, E=2
    F:G  entered values: F=2, G=1  fmt 0
    Q  entered values: Q=88741.66901  fmt #,##0
    R:T  entered values: R=24847.66732, S=5622, T=4876  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S110   <- as written in U110  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=5622
    V  =U110/R110   <- as written in V110  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.2262586635
    Z  =Q110*1.025   <- as written in Z110  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=90960.21074
    AA  =Z110*0.28   <- as written in AA110  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=25468.85901
    H:P,W:Y  EMPTY (no value, no formula)
[111] B="Ogun" | C="Ijebu Ode"
    D:E  entered values: D=22, E=4
    F:G  entered values: F=2, G=1  fmt 0
    Q  entered values: Q=202103.3321  fmt #,##0
    R:T  entered values: R=56588.93298, S=15823, T=19032  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T111   <- as written in U111  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=19032
    V  =U111/R111   <- as written in V111  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.3363201778
    Z  =Q111*1.025   <- as written in Z111  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=207155.9154
    AA  =Z111*0.28   <- as written in AA111  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=58003.65631
    H:P,W:Y  EMPTY (no value, no formula)
[112] B="Ogun" | C="Ikenne"
    D:E  entered values: D=23, E=32
    F:G  entered values: F=2, G=2  fmt 0
    Q  entered values: Q=155790.6093  fmt #,##0
    R:T  entered values: R=43621.37061, S=7003, T=5658  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S112   <- as written in U112  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=7003
    V  =U112/R112   <- as written in V112  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.1605405768
    Z  =Q112*1.025   <- as written in Z112  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=159685.3745
    AA  =Z112*0.28   <- as written in AA112  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=44711.90487
    H:P,W:Y  EMPTY (no value, no formula)
[113] B="Ogun" | C="Imeko Afon"
    D:E  entered values: D=10, E=18
    F:G  entered values: F=1, G=2  fmt 0
    Q  entered values: Q=107875.8287  fmt #,##0
    R,T  entered values: R=30205.23205, T=9469  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T113   <- as written in U113  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=9469
    V  =U113/R113   <- as written in V113  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.3134887355
    Z  =Q113*1.025   <- as written in Z113  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=110572.7245
    AA  =Z113*0.28   <- as written in AA113  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=30960.36285
    H:P,S,W:Y  EMPTY (no value, no formula)
[114] B="Ogun" | C="Ipokia"
    D:E  entered values: D=38, E=6
    F:G  entered values: F=2, G=1  fmt 0
    Q  entered values: Q=197371.9476  fmt #,##0
    R:T  entered values: R=55264.14532, S=26660, T=25733  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S114   <- as written in U114  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=26660
    V  =U114/R114   <- as written in V114  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.482410428
    Z  =Q114*1.025   <- as written in Z114  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=202306.2463
    AA  =Z114*0.28   <- as written in AA114  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=56645.74896
    H:P,W:Y  EMPTY (no value, no formula)
[115] B="Ogun" | C="Obafemi-Owode" | Y="LF treatment was conducted by UNICEF at the community level"
    D:E  entered values: D=50, E=30
    F:G  entered values: F=3, G=2  fmt 0
    Q  entered values: Q=300272.3437  fmt #,##0
    R,T,AC  entered values: R=84076.25624, T=17218, AC=65639  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AB  =T115   <- as written in U115  (pattern 1 of 6 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=17218, AB=86178.16265
    V  =U115/R115   <- as written in V115  (pattern 2 of 6 in this row)  fmt 0%
        values: V=0.2047902793
    Z  =Q115*1.025   <- as written in Z115  (pattern 3 of 6 in this row)  fmt #,##0
        values: Z=307779.1523
    AA  =Z115*0.28   <- as written in AA115  (pattern 4 of 6 in this row)  fmt #,##0
        values: AA=86178.16265
    AE  =AC115   <- as written in AE115  (pattern 5 of 6 in this row)  fmt #,##0
        values: AE=65639
    AF  =AE115/AA115   <- as written in AF115  (pattern 6 of 6 in this row)  fmt 0%
        values: AF=0.7616662735
    H:P,S,W:X,AD  EMPTY (no value, no formula)
[116] B="Ogun" | C="Odeda"
    D:E  entered values: D=31.3, E=67
    F:G  entered values: F=2, G=3  fmt 0
    Q  entered values: Q=143606.5726  fmt #,##0
    R:T  entered values: R=40209.84033, S=14742, T=14058  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S116   <- as written in U116  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=14742
    V  =U116/R116   <- as written in V116  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.3666266734
    Z  =Q116*1.025   <- as written in Z116  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=147196.7369
    AA  =Z116*0.28   <- as written in AA116  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=41215.08634
    H:P,W:Y  EMPTY (no value, no formula)
[117] B="Ogun" | C="Odogbolu" | Y="STH treatment only"
    D:E  entered values: D=43, E=0
    F:G  entered values: F=2, G=0  fmt 0
    Q  entered values: Q=166796.3922  fmt #,##0
    R:S  entered values: R=46702.98982, S=17578  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =S117   <- as written in U117  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=17578
    V  =U117/R117   <- as written in V117  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.3763784732
    Z  =Q117*1.025   <- as written in Z117  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=170966.302
    AA  =Z117*0.28   <- as written in AA117  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=47870.56456
    H:P,T,W:X  EMPTY (no value, no formula)
[118] B="Ogun" | C="Ogun Waterside"
    D:E  entered values: D=66, E=44
    F:G  entered values: F=3, G=2  fmt 0
    Q  entered values: Q=95697.04039  fmt #,##0
    R:T,AC  entered values: R=26795.17131, S=3912, T=3109, AC=12791  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U,AE  =S118   <- as written in U118  (pattern 1 of 6 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=3912, AE=12791
    V  =U118/R118   <- as written in V118  (pattern 2 of 6 in this row)  fmt 0%
        values: V=0.1459964542
    Z  =Q118*1.025   <- as written in Z118  (pattern 3 of 6 in this row)  fmt #,##0
        values: Z=98089.4664
    AA  =Z118*0.28   <- as written in AA118  (pattern 4 of 6 in this row)  fmt #,##0
        values: AA=27465.05059
    AB  =AA118   <- as written in AB118  (pattern 5 of 6 in this row)  fmt #,##0
        values: AB=27465.05059
    AF  =AE118/AA118   <- as written in AF118  (pattern 6 of 6 in this row)  fmt 0%
        values: AF=0.4657191494
    H:P,W:Y,AD  EMPTY (no value, no formula)
[119] B="Ogun" | C="Remo north"
    D:E  entered values: D=18, E=18
    F:G  entered values: F=1, G=2  fmt 0
    Q  entered values: Q=78608.42376  fmt #,##0
    R,T  entered values: R=22010.35865, T=6923  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T119   <- as written in U119  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=6923
    V  =U119/R119   <- as written in V119  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.3145337207
    Z  =Q119*1.025   <- as written in Z119  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=80573.63435
    AA  =Z119*0.28   <- as written in AA119  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=22560.61762
    H:P,S,W:Y  EMPTY (no value, no formula)
[120] B="Ogun" | C="Shagamu"
    D:E  entered values: D=12, E=4
    F:G  entered values: F=1, G=1  fmt 0
    Q  entered values: Q=332498.5041  fmt #,##0
    R,T  entered values: R=93099.58116, T=14313  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    U  =T120   <- as written in U120  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: U=14313
    V  =U120/R120   <- as written in V120  (pattern 2 of 4 in this row)  fmt 0%
        values: V=0.1537386079
    Z  =Q120*1.025   <- as written in Z120  (pattern 3 of 4 in this row)  fmt #,##0
        values: Z=340810.9667
    AA  =Z120*0.28   <- as written in AA120  (pattern 4 of 4 in this row)  fmt #,##0
        values: AA=95427.07068
    H:P,S,W:Y  EMPTY (no value, no formula)
[121] AK="Unavailiability of PZQ for June 2018 round, program team decided to treat for just STH this round. The second round of 2018, which should have targeted for SCH (pending PZQ availability) and STH did not happen due to drug availability."
    Q:U,Z:AE  =SUM(Q101:Q120)   <- as written in Q121  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=4891587.645, R=1369644.541, S=231183, T=265539, U=410030, Z=5013877.336, AA=1403885.654, AB=262211.683, AC=166678, AD=0, AE=166678
    V,AF  =U121/R121   <- as written in V121  (pattern 2 of 2 in this row)  fmt 0%
        values: V=0.2993696451, AF=0.6356619892
    W:Y  EMPTY (no value, no formula)
[127] C="No treatment for this disease (either SCH or STH)"
[128] C="Second round planned for STH treatment only"
[129] C="One treatment round planned"
[130] C="LF endemic LGAs that may be treating for LF in 2020"
[132] B="STH Endemicity"
[133] B="0 - non-endemic"
[134] B="1 - low prevalence (less than 20%)"
[135] B="2 - moderate prevalence (20%-49%)"
[136] B="3 - high prevalence (50% and above)"
[137] B="4 - status unknown"
[138] B="5 - endemic, prevalence unknown"
[140] B="SCH Endemicity"
[141] B="0 - non-endemic"
[142] B="1 - low prevalence (less than 10%)"
[143] B="2 - moderate prevalence (10%-49%)"
[144] B="3 - high prevalence (50% and above)"
[145] B="4 - status unknown"
[146] B="5 - endemic, prevalence unknown"
```
