# Source 2018 costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source for this sheet: files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_financial_report_2018.xlsx"
[2] A="SMC Global Financial Report - Breakdown by Country and Activity Type"
[3] A="For the period of January to December 2018"
[7] A="LINE ITEM DESCRIPTION" | C="Budget ($)" | H="Expenditure ($)" | M="Burn rate (%)" | R="Budget Remaining ($)" | S="Total Committed" | T="Total spent / committed" | U="Burn rate"
[8] C="Above Country" | D="Nigeria" | E="Burkina Faso" | F="Chad" | G="TOTAL" | H="Above Country" | I="Nigeria" | J="Burkina Faso" | K="Chad" | L="TOTAL" | M="Above Country" | N="Nigeria" | O="Burkina Faso" | P="Chad" | Q:R="TOTAL"
[9] A="I. STAFF COSTS"
[14] A="I. TOTAL STAFF COSTS"
    C:F,H:K  entered values: C=269153.6196, D=511931.7284, E=264510.4, F=286042.9537, H=283040.56, I=709735.86, J=265254.34, K=285740.88  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C14:F14)   <- as written in G14  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=1331638.702, L=1543771.64
    M:Q  =IFERROR(H14/C14,0)   <- as written in M14  (pattern 2 of 3 in this row)  fmt 0%
        values: M=1.051594849, N=1.386387717, O=1.002812517, P=0.9989439569, Q=1.159302173
    R  =G14-L14   <- as written in R14  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-212132.9383
[16] A="OTHER DIRECT COSTS"
[17] A="II. ACTIVITY COSTS"
[18] A="ACTIVITY COSTS"
[20] B="1.1. Support NMCPs on the development of SMC implementation plans"
    C:F,H:K  entered values: C=0, D=68713.5075, E=1052.991576, F=1049.719626, H=0, I=12422.76, J=466.34, K=1292.93  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C20:F20)   <- as written in G20  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=70816.2187, L=14182.03
    M:Q  =IFERROR(H20/C20,0)   <- as written in M20  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0, N=0.1807906546, O=0.4428715391, P=1.231690794, Q=0.2002652819
    R  =G20-L20   <- as written in R20  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=56634.1887
[21] B="1.2. Support micro-planning for SMC delivery"
    C,E:F,H:K  entered values: C=0, E=27195.91043, F=9659.813084, H=0, I=79299.63662, J=31638.65166, K=6846.15  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    D  =117507.675684211+11829*0.0368   <- as written in D21  (pattern 1 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=117942.9829
    G,L  =SUM(C21:F21)   <- as written in G21  (pattern 2 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=154798.7064, L=117784.4383
    M:Q  =IFERROR(H21/C21,0)   <- as written in M21  (pattern 3 of 4 in this row)  fmt 0%
        values: M=0, N=0.6723556983, O=1.163360636, P=0.7087248936, Q=0.7608877427
    R  =G21-L21   <- as written in R21  (pattern 4 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=37014.26812
[22] B="1.3. Support to logistics planning"
    C,E:F,H:K  entered values: C=0, E=0, F=953.271028, H=0, I=32993.5, J=0, K=126.81  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    D  =28988.475   <- as written in D22  (pattern 1 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=28988.475
    G,L  =SUM(C22:F22)   <- as written in G22  (pattern 2 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=29941.74603, L=33120.31
    M:Q  =IFERROR(H22/C22,0)   <- as written in M22  (pattern 3 of 4 in this row)  fmt 0%
        values: M=0, N=1.138159217, O=0, P=0.1330261765, Q=1.10615827
    R  =G22-L22   <- as written in R22  (pattern 4 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-3178.563972
[23] B="1.4. Procurement of SMC commodities"
    C  =759998.77+51000*0.916   <- as written in C23  (pattern 1 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=806714.77
    D  =0   <- as written in D23  (pattern 2 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=0
    E  =16340.468626251   <- as written in E23  (pattern 3 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=16340.46863
    F  =68660.7476635514+84546*0.042   <- as written in F23  (pattern 4 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=72211.67966
    G,L  =SUM(C23:F23)   <- as written in G23  (pattern 5 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=895266.9183, L=699721.7605
    H:K  entered values: H=608581.08, I=0, J=22276.74486, K=68863.93566  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    M:Q  =IFERROR(H23/C23,0)   <- as written in M23  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.7543943692, N=0, O=1.36328678, P=0.9536398541, Q=0.7815789305
    R  =G23-L23   <- as written in R23  (pattern 7 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=195545.1578
[24] B="1.5. SMC products supply management"
    C,H:K  entered values: C=0, H=0, I=5696.45, J=120021.9041, K=0  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    D  =88170.4   <- as written in D24  (pattern 1 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=88170.4
    E  =97271.4738282094+0.0567*20870   <- as written in E24  (pattern 2 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=98454.80283
    F  =10326.9757009346   <- as written in F24  (pattern 3 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=10326.9757
    G,L  =SUM(C24:F24)   <- as written in G24  (pattern 4 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=196952.1785, L=125718.3541
    M:Q  =IFERROR(H24/C24,0)   <- as written in M24  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0, N=0.06460728317, O=1.219055858, P=0, Q=0.6383191851
    R  =G24-L24   <- as written in R24  (pattern 6 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=71233.82443
[25]
    G  =SUM(C25:F25)   <- as written in G25  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=0
[26] B="2.1 .Development of SMC training and implementation tools"
    C,H:J  entered values: C=0, H=0, I=149436.3912, J=25157.18592  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    D  =250096.46325+11829*0.0783   <- as written in D26  (pattern 1 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=251022.674
    E  =37814.4483404133   <- as written in E26  (pattern 2 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=37814.44834
    F  =6306.46728971963   <- as written in F26  (pattern 3 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=6306.46729
    G,L  =SUM(C26:F26)   <- as written in G26  (pattern 4 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=295143.5896, L=174593.5772
    M:Q  =IFERROR(H26/C26,0)   <- as written in M26  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0, N=0.5953103315, O=0.6652797285, P=0, Q=0.5915546985
    R  =G26-L26   <- as written in R26  (pattern 6 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=120550.0124
    K  EMPTY (no value, no formula)
[27] B="2.2. Training for SMC delivery"
    C,H:K  entered values: C=0, H=0, I=116413.3969, J=122931.7252, K=16937.28387  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    D  =735194.371313043+11829*0.2301   <- as written in D27  (pattern 1 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=737916.2242
    E  =126728.980668155+0.0808*20870   <- as written in E27  (pattern 2 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=128415.2767
    F  =141458.504672897+84546*0.0866   <- as written in F27  (pattern 3 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=148780.1883
    G,L  =SUM(C27:F27)   <- as written in G27  (pattern 4 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=1015111.689, L=256282.406
    M:Q  =IFERROR(H27/C27,0)   <- as written in M27  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0, N=0.1577596387, O=0.9572982931, P=0.1138409896, Q=0.2524672001
    R  =G27-L27   <- as written in R27  (pattern 6 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=758829.2832
[28] B="2.3. Community mobilization and SMC promotion"
    C,H:K  entered values: C=0, H=0, I=77862.37435, J=86812.80861, K=37801.68861  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    D  =174011.591   <- as written in D28  (pattern 1 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=174011.591
    E  =108917.128662971   <- as written in E28  (pattern 2 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=108917.1287
    F  =89996.261682243+84546*0.0551   <- as written in F28  (pattern 3 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=94654.74628
    G,L  =SUM(C28:F28)   <- as written in G28  (pattern 4 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=377583.4659, L=202476.8716
    M:Q  =IFERROR(H28/C28,0)   <- as written in M28  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0, N=0.4474551029, O=0.7970537754, P=0.3993638998, Q=0.5362440092
    R  =G28-L28   <- as written in R28  (pattern 6 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=175106.5944
[29] B="2.4. SP+AQ administration to beneficiaries"
    C,H:K  entered values: C=0, H=0, I=1797298.893, J=648138.3249, K=902769.2755  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    D  =825923.328+11829*0.2585   <- as written in D29  (pattern 1 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=828981.1245
    E  =879756.641946864+0.5607*20870   <- as written in E29  (pattern 2 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=891458.4509
    F  =1044907.19626168+84546*0.6395   <- as written in F29  (pattern 3 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=1098974.363
    G,L  =SUM(C29:F29)   <- as written in G29  (pattern 4 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=2819413.939, L=3348206.493
    M:Q  =IFERROR(H29/C29,0)   <- as written in M29  (pattern 5 of 6 in this row)  fmt 0%
        values: M=0, N=2.168081805, O=0.7270538792, P=0.8214652732, Q=1.187554068
    R  =G29-L29   <- as written in R29  (pattern 6 of 6 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-528792.5548
[31] B="3.1. Supervision and monitoring of SMC implementation"
    C  =37560+51000*0.0453   <- as written in C31  (pattern 1 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=39870.3
    D  =946121.81+11829*0.2961   <- as written in D31  (pattern 2 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=949624.3769
    E  =308397.292821657+0.1965*20870   <- as written in E31  (pattern 3 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=312498.2478
    F  =289031.775700935+84546*0.1769   <- as written in F31  (pattern 4 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=303987.9631
    G,L  =SUM(C31:F31)   <- as written in G31  (pattern 5 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=1605980.888, L=1405462.798
    H:K  entered values: H=64065.9208, I=405722.4265, J=654559.4168, K=281115.034  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    M:Q  =IFERROR(H31/C31,0)   <- as written in M31  (pattern 6 of 7 in this row)  fmt 0%
        values: M=1.606858258, N=0.427245168, O=2.094601878, P=0.9247571223, Q=0.8751429165
    R  =G31-L31   <- as written in R31  (pattern 7 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=200518.0898
[32] B="3.2. Post-implementation dissemination, surveillance and trend analysis"
    C  =22117.5+51000*0.0267   <- as written in C32  (pattern 1 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=23479.2
    D  =320401.36+11829*0.1002   <- as written in D32  (pattern 2 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=321586.6258
    E  =157001.789185687+0.1053*20870   <- as written in E32  (pattern 3 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: E=159199.4002
    F  =24463.5514018692   <- as written in F32  (pattern 4 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: F=24463.5514
    G,L  =SUM(C32:F32)   <- as written in G32  (pattern 5 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=528728.7774, L=589836.901
    H:K  entered values: H=18912.3192, I=375942.1514, J=184805.118, K=10177.31237  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    M:Q  =IFERROR(H32/C32,0)   <- as written in M32  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.805492487, N=1.169022967, O=1.160840542, P=0.4160194161, Q=1.115575558
    R  =G32-L32   <- as written in R32  (pattern 7 of 7 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-61108.12358
[33] B="3.3. Advocacy initiatives for fundraising and promoting sustainability"
    C  =10000+51000*0.0121   <- as written in C33  (pattern 1 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=10617.1
    D  =9007.38   <- as written in D33  (pattern 2 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: D=9007.38
    E:F,H:K  entered values: E=0, F=0, H=2547.59, I=3163.04, J=0, K=0  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C33:F33)   <- as written in G33  (pattern 3 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=19624.48, L=5710.63
    M:Q  =IFERROR(H33/C33,0)   <- as written in M33  (pattern 4 of 5 in this row)  fmt 0%
        values: M=0.2399515875, N=0.3511609369, O=0, P=0, Q=0.2909952264
    R  =G33-L33   <- as written in R33  (pattern 5 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=13913.85
[34]
    G  =SUM(C34:F34)   <- as written in G34  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=0
[35] B="Survey Partners excl LSHTM"
    G,L  =SUM(C35:F35)   <- as written in G35  (pattern 1 of 2 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=0, L=0
    R  =G35-L35   <- as written in R35  (pattern 2 of 2 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=0
    H:K,M:Q  EMPTY (no value, no formula)
[36]
    G  =SUM(C36:F36)   <- as written in G36  (pattern 1 of 2 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=0
    R  =G36-L36   <- as written in R36  (pattern 2 of 2 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=0
[37] A="II. TOTAL ACTIVITY COSTS"
    C:F  =SUM(C20:C33)   <- as written in C37  (pattern 1 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=880681.37, D=3575965.362, E=1781347.126, F=1771368.739
    G,L  =SUM(C37:F37)   <- as written in G37  (pattern 2 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=8009362.597, L=6973096.57
    H:K  =SUM(H20:H34)   <- as written in H37  (pattern 3 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: H=694106.91, I=3056251.02, J=1896808.22, K=1325930.42
    M:Q  =IFERROR(H37/C37,0)   <- as written in M37  (pattern 4 of 5 in this row)  fmt 0%
        values: M=0.7881476021, N=0.8546646041, O=1.064816729, P=0.748534391, Q=0.8706181654
    R  =G37-L37   <- as written in R37  (pattern 5 of 5 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=1036266.027
[39] A="III. COMMODITIES"
[40] A="Commodities (product value)"
    C:F,H:K  entered values: C=4470581, D=0, E=0, F=0, H=4803688.28, I=0, J=0, K=0  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C40:F40)   <- as written in G40  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=4470581, L=4803688.28
    M:Q  =IFERROR(H40/C40,0)   <- as written in M40  (pattern 2 of 3 in this row)  fmt 0%
        values: M=1.07451096, N=0, O=0, P=0, Q=1.07451096
    R  =G40-L40   <- as written in R40  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-333107.28
[42] A="V. INTERNATIONAL SUBCONTRACTS AND GRANTS"
[43] A="INTERNATIONAL SUBCONTRACTS"
    G  entered values: G=0  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    L  =SUM(H43:K43)   <- as written in L43  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: L=0
    Q  =L43/G43   <- as written in Q43  (pattern 2 of 3 in this row)  fmt 0%
        values: Q=#DIV/0!
    R  =G43-L43   <- as written in R43  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=0
    H:K,M:P  EMPTY (no value, no formula)
[44] A="INTERNATIONAL GRANTS"
    G  entered values: G=0  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    L  =SUM(H44:K44)   <- as written in L44  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: L=0
    Q  =L44/G44   <- as written in Q44  (pattern 2 of 3 in this row)  fmt 0%
        values: Q=#DIV/0!
    R  =G44-L44   <- as written in R44  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=0
    H:K,M:P  EMPTY (no value, no formula)
[45] A="V. TOTAL INTERNATIONAL SUBCONTRACTS AND GRANTS"
    G  =SUM(G43:G44)   <- as written in G45  (pattern 1 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=0
    L  =SUM(H45:K45)   <- as written in L45  (pattern 2 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: L=0
    Q  =IFERROR(L45/G45,0)   <- as written in Q45  (pattern 3 of 4 in this row)  fmt 0%
        values: Q=0
    R  =G45-L45   <- as written in R45  (pattern 4 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=0
    H:K,M:P  EMPTY (no value, no formula)
[46] A="TOTAL DIRECT COSTS"
    C:L  =C40+C37+C14   <- as written in C46  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=5620415.99, D=4087897.09, E=2045857.526, F=2057411.692, G=13811582.3, H=5780835.75, I=3765986.88, J=2162062.56, K=1611671.3, L=13320556.49
    M:Q  =IFERROR(H46/C46,0)   <- as written in M46  (pattern 2 of 3 in this row)  fmt 0%
        values: M=1.028542329, N=0.9212528586, O=1.05680016, P=0.7833489554, Q=0.9644482582
    R  =G46-L46   <- as written in R46  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=491025.8082
[48] A="INDIRECT COSTS"
[49] A="IV. EQUIPMENT AND IN-COUNTRY OFFICE COSTS"
[50] B="Office costs"
    C:F,H:K  entered values: C=20990.52083, D=47820, E=28770, F=29878.78111, H=13407.44, I=99182.4, J=58777.95, K=78596.75  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C50:F50)   <- as written in G50  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=127459.3019, L=249964.54
    M:Q  =IFERROR(H50/C50,0)   <- as written in M50  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0.638737843, N=2.074077792, O=2.043029197, P=2.630520626, Q=1.96113219
    R  =G50-L50   <- as written in R50  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-122505.2381
[51] B="Equipment"
    C:F,H:K  entered values: C=20000, D=8711, E=3894, F=66583, H=9190.97, I=0, J=7933.08, K=80914.02  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C51:F51)   <- as written in G51  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=99188, L=98038.07
    M:Q  =IFERROR(H51/C51,0)   <- as written in M51  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0.4595485, N=0, O=2.037257319, P=1.21523542, Q=0.9884065613
    R  =G51-L51   <- as written in R51  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=1149.93
[52] B="Vehicle costs"
    C:F,H:K  entered values: C=0, D=34857, E=11330, F=15621, H=0, I=18685.94, J=14833.89, K=23301.76  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C52:F52)   <- as written in G52  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=61808, L=56821.59
    M:Q  =IFERROR(H52/C52,0)   <- as written in M52  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0, N=0.5360742462, O=1.309257723, P=1.491694514, Q=0.9193241975
    R  =G52-L52   <- as written in R52  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=4986.41
[53] B="Non-capitalised asset costs"
    G,L  =SUM(C53:F53)   <- as written in G53  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=0, L=0
    M:Q  =IFERROR(H53/C53,0)   <- as written in M53  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0, N=0, O=0, P=0, Q=0
    R  =G53-L53   <- as written in R53  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=0
    H:K  EMPTY (no value, no formula)
[54] A="IV. TOTAL EQUIPMENT AND IN-COUNTRY OFFICE COSTS"
    C:F,H:K  =SUM(C50:C53)   <- as written in C54  (pattern 1 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=40990.52083, D=91388, E=43994, F=112082.7811, H=22598.41, I=117868.34, J=81544.92, K=182812.53
    G,L  =SUM(C54:F54)   <- as written in G54  (pattern 2 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=288455.3019, L=404824.2
    M:Q  =IFERROR(H54/C54,0)   <- as written in M54  (pattern 3 of 4 in this row)  fmt 0%
        values: M=0.5513081937, N=1.289757299, O=1.853546393, P=1.631049196, Q=1.403420902
    R  =G54-L54   <- as written in R54  (pattern 4 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-116368.8981
[56] A="VII. FEES"
[57] B="Overheads"
    C:F  entered values: C=566140.141, D=417928.509, E=208985.1743, F=202652.9531  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G,L  =SUM(C57:F57)   <- as written in G57  (pattern 1 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=1395706.777, L=1372538.069
    H:K  =(H46+H54)*0.1   <- as written in H57  (pattern 2 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: H=580343.416, I=388385.522, J=224360.748, K=179448.383
    M:Q  =IFERROR(H57/C57,0)   <- as written in M57  (pattern 3 of 4 in this row)  fmt 0%
        values: M=1.025087914, N=0.9293109075, O=1.073572557, P=0.885496018, Q=0.9834000172
    R  =G57-L57   <- as written in R57  (pattern 4 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=23168.70848
[58] A="VII. TOTAL FEES"
    C:F  entered values: C=566140.141, D=417928.509, E=208985.1743, F=216949.4474  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
    G  =SUM(C58:F58)   <- as written in G58  (pattern 1 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: G=1410003.272
    H:L  =SUM(H57)   <- as written in H58  (pattern 2 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: H=580343.416, I=388385.522, J=224360.748, K=179448.383, L=1372538.069
    M:Q  =IFERROR(H58/C58,0)   <- as written in M58  (pattern 3 of 4 in this row)  fmt 0%
        values: M=1.025087914, N=0.9293109075, O=1.073572557, P=0.8271437664, Q=0.9734289959
    R  =G58-L58   <- as written in R58  (pattern 4 of 4 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=37465.20274
[59] A="TOTAL INDIRECT COSTS"
    C:L  =C58+C54   <- as written in C59  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=607130.6619, D=509316.509, E=252979.1743, F=329032.2285, G=1698458.574, H=602941.826, I=506253.862, J=305905.668, K=362260.913, L=1777362.269
    M:Q  =IFERROR(H59/C59,0)   <- as written in M59  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0.9931006023, N=0.993986751, O=1.209212848, P=1.100989148, Q=1.046456061
    R  =G59-L59   <- as written in R59  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=-78903.69531
[61] A="TOTAL ESTIMATED COST"
    C:L  =C59+C46   <- as written in C61  (pattern 1 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: C=6227546.651, D=4597213.599, E=2298836.7, F=2386443.921, G=15510040.87, H=6383777.576, I=4272240.742, J=2467968.228, K=1973932.213, L=15097918.76
    M:Q  =IFERROR(H61/C61,0)   <- as written in M61  (pattern 2 of 3 in this row)  fmt 0%
        values: M=1.025087074, N=0.9293109075, O=1.073572659, P=0.8271437664, Q=0.9734286894
    R  =G61-L61   <- as written in R61  (pattern 3 of 3 in this row)  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
        values: R=412122.1129
[62] B="Check"
    H:K  entered values: H=0.1599999968, I=-9.255018085e-09, J=1.28056854e-09, K=9.397626854e-08  fmt _-* #,##0\ _€_-;\-* #,##0\ _€_-;_-* "-"??\ _€_-;_-@
[66] A="Information below added by GiveWell"
[68] B="Other costs (added by GiveWell)"
[69] C="Value" | D="Source"
[70] B="Funding Malaria Consortium received from DFID, used for SMC implementation in Jigawa state, Nigeria in 2018" | D="Christian Rassi, Program Director, Seasonal Malaria Chemoprevention, Malaria Consortium, email to GiveWell, June 27, 2019" [note]
    C  entered values: C=502328  fmt "$"#,##0
[71] B="Funding Malaria Consortium received from International Federation of Red Cross and Red Crescent Societies (IFRC) for Sokoto and Zamfara states, Nigeria" | D="Christian Rassi, Program Director, Seasonal Malaria Chemoprevention, Malaria Consortium, email to GiveWell, June 27, 2019" [note]
    C  entered values: C=64766  fmt "$"#,##0
[72] B="Estimate of government contributions (as a percentage of total recurrent costs)" | D="Percentage of total recurrent costs (excluding research and overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or 2018 or of "start-up costs" vs. "recurrent costs" for 2017 or 2018 as our understanding is that this data was not collected ag…"
    C  ='Source 2017 ACCESS-SMC and Give'!B23   <- as written in C72  fmt 0.0%
        values: C=0.1179251792
[73] B="Estimate of government contributions" | D="Calculation"
    C  =(L46+L54+C70+C71)/(1-C72)-(L46+L54+C70+C71)   <- as written in C73  fmt "$"#,##0
        values: C=1910770.605
[74] B="Total cost, including overheads and government contributions" | D="Calculation"
    C  =L61+C73+C70+C71   <- as written in C74  fmt "$"#,##0
        values: C=17575783.36
[77] B="Combination of costs reported by Malaria Consortium and other costs (added by GiveWell)"
[78] C="Nigeria" | D="Burkina Faso" | E="Chad"
[79] B="In-country costs covered by Malaria Consortium"
    C:E  =I46+I54   <- as written in C79  fmt "$"#,##0
        values: C=3883855.22, D=2243607.48, E=1794483.83
[80] B="Above-country costs allocation, including above-country overhead costs (weighted by in-country costs)"
    C:E  =($H$61)*(C79/sum($C$79:$E$79))   <- as written in C80  fmt "$"#,##0
        values: C=3129744.409, D=1807976.242, E=1446056.924
[81] B="Overhead costs attributed to each country"
    C:E  =I58   <- as written in C81  fmt "$"#,##0
        values: C=388385.522, D=224360.748, E=179448.383
[82] B="Total costs attributed to Malaria Consortium"
    C:E  =sum(C79:C81)   <- as written in C82  fmt "$"#,##0
        values: C=7401985.151, D=4275944.47, E=3419989.137
[83] B="Costs covered by other philanthropic actors"
    C  =C70+C71   <- as written in C83  fmt "$"#,##0
        values: C=567094
    D:E  entered values: D=0, E=0  fmt "$"#,##0
[84] B="Total government contributions (weighted by in-country costs)"
    C:E  =$C$73*(C79/sum($C$79:$E$79))   <- as written in C84  fmt "$"#,##0
        values: C=936784.4584, D=541157.3035, E=432828.8434
[85] B="Total costs"
    C:E  =sum(C82:C84)   <- as written in C85  fmt "$"#,##0
        values: C=8905863.61, D=4817101.774, E=3852817.981
[86] B="check"
    C  =C74-sum(C85:E85)   <- as written in C86  fmt "$"#,##0
        values: C=0
```
