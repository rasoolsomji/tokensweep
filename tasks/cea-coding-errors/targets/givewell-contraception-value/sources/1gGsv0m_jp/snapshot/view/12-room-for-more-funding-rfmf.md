# Room for more funding (RFMF)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Budgets and Cost per child for MiracleFeet's current portfolio" | J="Threshold Analysis: Maximum cost per child at scale to meet various cost-effectiveness thresholds" [note] | O="RFMF: Countries with cost per child at or below threshold" | T="Cost-effectiveness estimates for countries that meet the cost per child threshold" [note]
[3] B="Source: MiracleFeet, Country Budgets FY23-FY27" | K="Threshold: 8x cash" | L="Threshold: 10x cash" | M="Threshold: 12x cash" | O="Country" [note] | P="Adjusted FY 2027 Budget" | Q="Cost per child (adjusted)" | R="Cost-effectiveness estimate (x cash)" | U="Somalia" | V="Madagascar" | W="Philippines" | X="Bangladesh"
[4] C="FY23 Budget (for reference)" | D="FY24 Budget" | E="FY25 Budget" | F="FY26 Budget" | G="FY27 Budget" | H="FY 2027 (Adjusted)" [note] | J="Adjusted cost per child to meet threshold (including adjustments for overhead costs and fewer children reached than targeted)" | O="Somalia" | T="Cost-effectiveness of clubfoot treatment program, after all adjustments (x cash)"
    K:M  =K12   <- as written in K4  (pattern 1 of 5 in this row)  fmt "$"#,##0
        values: K=462.6666667, L=370.6666667, M=309.3333333
    P  =H34   <- as written in P4  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: P=110716.0875
    Q  =H35   <- as written in Q4  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: Q=164.0166667
    R  =U4   <- as written in R4  (pattern 4 of 5 in this row)  fmt 0.0
        values: R=22.67839313
    U:X  =U174   <- as written in U4  (pattern 5 of 5 in this row)  fmt 0.0
        values: U=22.67839313, V=9.23111585, W=8.566916549, X=15.70806648
    N,S  EMPTY (no value, no formula)
[5] J="Cost-effectiveness of clubfoot treatment program, after all adjustments (x cash)" | O="Madagascar" | T="Full cost-effectiveness (CE) calculations"
    K:M  =K176   <- as written in K5  (pattern 1 of 4 in this row)  fmt 0.0
        values: K=7.953232522, L=9.96042859, M=11.96185685
    P  =H42   <- as written in P5  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: P=344602.025
    Q  =H43   <- as written in Q5  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: Q=399.5333333
    R  =V4   <- as written in R5  (pattern 4 of 4 in this row)  fmt 0.0
        values: R=9.23111585
    N  EMPTY (no value, no formula)
[6] B="Total Brazil Budget" | J="Full cost-effectiveness (CE) calculations" | O="Philippines" | T="Grant amount, including overhead costs but excluding enhanced M&E" [note]
    C:G  entered values: C=46387.44, D=71759.72, E=81091.55, F=93178.02, G=104194.09  fmt "$"#,##0.00
    H  =G6*1.25   <- as written in H6  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: H=130242.6125
    P  =H64   <- as written in P6  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: P=668751.7
    Q  =H65   <- as written in Q6  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: Q=430.0333333
    R  =W4   <- as written in R6  (pattern 4 of 5 in this row)  fmt 0.0
        values: R=8.566916549
    U:X  =1000000   <- as written in U6  (pattern 5 of 5 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: U=1000000, V=1000000, W=1000000, X=1000000
    I,K:N,S  EMPTY (no value, no formula)
[7] B="Total Brazil Cost per Child" | J="Cost per child with overhead / optimism adjustment" [note] | O="Bangladesh" | T="Targeted number of infant clubfoot cases treated"
    C:G  entered values: C=927.75, D=956.8, E=579.23, F=465.89, G=400.75  fmt "$"#,##0.00
    H  =G7*(1.25/0.75)   <- as written in H7  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: H=667.9166667
    K:M  entered values: K=347, L=278, M=232  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    P  =H66   <- as written in P7  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: P=403880.825
    Q  =H67   <- as written in Q7  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: Q=236.1833333
    R  =X4   <- as written in R7  (pattern 4 of 5 in this row)  fmt 0.0
        values: R=15.70806648
    U:X  =U9*(1+U8)   <- as written in U7  (pattern 5 of 5 in this row)  fmt #,##0
        values: U=10669.64739, V=4380.110128, W=4069.45198, X=7409.498271
    I,N,S  EMPTY (no value, no formula)
[8] B="Total Ecuador Budget" | J="Grant amount, including overhead costs but excluding enhanced M&E" [note] | T="Adjustment for optimism in targets" [note]
    C:G  entered values: C=96370.44, D=105017.47, E=111849.3, F=117435.77, G=121951.84  fmt "$"#,##0.00
    H  =G8*1.25   <- as written in H8  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=152439.8
    K:M  =1000000   <- as written in K8  (pattern 2 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: K=1000000, L=1000000, M=1000000
    U:X  entered values: U=0.75, V=0.75, W=0.75, X=0.75  fmt 0%
    I,N:S  EMPTY (no value, no formula)
[9] B="Total Ecuador Cost per Child" | J="Targeted number of infant clubfoot cases treated" | P="CE bar: 8x cash" | Q="CE bar: 10x cash" | R="CE bar: 12x cash" | T="Number of infant clubfoot cases treated"
    C:G  entered values: C=566.88, D=552.72, E=486.3, F=451.68, G=406.51  fmt "$"#,##0.00
    H  =G9*(1.25/0.75)   <- as written in H9  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=677.5166667
    K:M  =K8/K7   <- as written in K9  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=2881.84438, L=3597.122302, M=4310.344828
    U:X  =U6/U10   <- as written in U9  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=6096.941368, V=2502.920073, W=2325.401132, X=4233.999012
    I,N:O,S  EMPTY (no value, no formula)
[10] B="Total Nicaragua Budget" | J="Adjustment for optimism in targets" [note] | O="Adjusted total FY 2027 budget for portfolio above given CE bar" [note] | T="Intuition check: Average cost per infant treated (adjusted)"
    C:G  entered values: C=100637.44, D=104517.47, E=101849.3, F=102935.77, G=104951.84  fmt "$"#,##0.00
    H  =G10*1.25   <- as written in H10  (pattern 1 of 8 in this row)  fmt "$"#,##0.00
        values: H=131189.8
    K:M  entered values: K=0.75, L=0.75, M=0.75  fmt 0%
    P  =sum(P4:P7)   <- as written in P10  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: P=1527950.638
    Q  =sum(P5:P6)/2+P7+P4   <- as written in Q10  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: Q=1021273.775
    R  =sum(P4,P7)   <- as written in R10  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: R=514596.9125
    U  =Q4   <- as written in U10  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: U=164.0166667
    V  =Q5   <- as written in V10  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: V=399.5333333
    W  =Q6   <- as written in W10  (pattern 7 of 8 in this row)  fmt "$"#,##0
        values: W=430.0333333
    X  =Q7   <- as written in X10  (pattern 8 of 8 in this row)  fmt "$"#,##0
        values: X=236.1833333
    I,N,S  EMPTY (no value, no formula)
[11] B="Total Nicaragua Cost per Child" | J="Number of infant clubfoot cases treated" | O="Cost-effectiveness of portfolio above given CE bar (x cash)"
    C:G  entered values: C=694.05, D=696.78, E=679, F=686.24, G=699.68  fmt "$"#,##0.00
    H  =G11*(1.25/0.75)   <- as written in H11  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: H=1166.133333
    K:M  =K9*K10   <- as written in K11  (pattern 2 of 5 in this row)  fmt #,##0
        values: K=2161.383285, L=2697.841727, M=3232.758621
    P  =AVERAGE.WEIGHTED(R4:R7,P4:P7)   <- Google-only formula recovered from the export wrapper, as in P11; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0.0
        values: P=11.62684879
    Q  =R11*(R10/Q10)+AVERAGE.WEIGHTED(R5:R6,P5:P6)*((Q10-R10)/Q10)   <- Google-only formula recovered from the export wrapper, as in Q11; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0.0
        values: Q=13.03289161
    R  =R4*(P4/R10)+R7*(P7/R10)   <- as written in R11  (pattern 5 of 5 in this row)  fmt 0.0
        values: R=17.20773986
    I,N  EMPTY (no value, no formula)
[12] B="Total Paraguay Budget" | J="Intuition check: Average cost per infant treated (adjusted)" | T="Government costs"
    C:G  entered values: C=91539.44, D=99302.47, E=97634.3, F=84220.77, G=86236.84  fmt "$"#,##0.00
    H  =G12*1.25   <- as written in H12  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=107796.05
    K:M  =K8/K11   <- as written in K12  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=462.6666667, L=370.6666667, M=309.3333333
    I  EMPTY (no value, no formula)
[13] B="Total Paraguay Cost per Child" | T="Government costs as a portion of NGO costs" [note]
    C:G  entered values: C=435.9, D=441.34, E=424.5, F=484.03, G=495.61  fmt "$"#,##0.00
    H  =G13*(1.25/0.75)   <- as written in H13  fmt "$"#,##0.00
        values: H=826.0166667
    U:X  entered values: U=0.2, V=0.2, W=0.2, X=0.2  fmt 0%
    I:S  EMPTY (no value, no formula)
[14] B="Total Bolivia Budget" | J="Government costs" | T="Government costs per child treated (USD)"
    C:G  entered values: C=52137.44, D=69948.47, E=77280.3, F=87366.77, G=92382.84  fmt "$"#,##0.00
    H  =G14*1.25   <- as written in H14  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=115478.55
    U:X  =U10*U13   <- as written in U14  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: U=32.80333333, V=79.90666667, W=86.00666667, X=47.23666667
    I,K:S  EMPTY (no value, no formula)
[15] B="Total Bolivia Cost per Child" | J="Government costs as a portion of NGO costs" [note] | T="Total NGO costs (USD)"
    C:G  entered values: C=1042.75, D=1076.13, E=702.55, F=546.04, G=486.23  fmt "$"#,##0.00
    H  =G15*(1.25/0.75)   <- as written in H15  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=810.3833333
    K:M  entered values: K=0.2, L=0.2, M=0.2  fmt 0%
    U:X  =U6   <- as written in U15  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: U=1000000, V=1000000, W=1000000, X=1000000
    I,N:S  EMPTY (no value, no formula)
[16] B="Total Guatemala Budget" | J="Government costs per child treated (USD)" | T="Total Government costs (USD)"
    C:G  entered values: C=83137.44, D=105923.97, E=113255.8, F=117342.27, G=124358.34  fmt "$"#,##0.00
    H  =G16*1.25   <- as written in H16  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=155447.925
    K:M  =K12*K15   <- as written in K16  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=92.53333333, L=74.13333333, M=61.86666667
    U:X  =U14*U9   <- as written in U16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: U=200000, V=200000, W=200000, X=200000
    I,N:S  EMPTY (no value, no formula)
[17] B="Total Guatemala Cost per Child" | J="Total NGO costs (USD)" | T="Total costs to treat clubfoot cases (USD)"
    C:G  entered values: C=554.25, D=481.47, E=427.38, F=419.08, G=388.62  fmt "$"#,##0.00
    H  =G17*(1.25/0.75)   <- as written in H17  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=647.7
    K:M  =K8   <- as written in K17  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=1000000, L=1000000, M=1000000
    U:X  =sum(U15:U16)   <- as written in U17  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: U=1200000, V=1200000, W=1200000, X=1200000
    I,N:S  EMPTY (no value, no formula)
[18] B="Total Peru Budget" | J="Total Government costs (USD)"
    C:G  entered values: C=73844.44, D=94513.22, E=116845.05, F=127931.52, G=132947.59  fmt "$"#,##0.00
    H  =G18*1.25   <- as written in H18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=166184.4875
    K:M  =K16*K11   <- as written in K18  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=200000, L=200000, M=200000
    I  EMPTY (no value, no formula)
[19] B="Total Peru Cost per Child" | J="Total costs to treat clubfoot cases (USD)" | T="Prevalence of bilateral clubfoot among treated cases" [note]
    C:G  entered values: C=868.76, D=630.09, E=467.38, F=365.52, G=349.86  fmt "$"#,##0.00
    H  =G19*(1.25/0.75)   <- as written in H19  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=583.1
    K:M  =sum(K17:K18)   <- as written in K19  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=1200000, L=1200000, M=1200000
    U:X  entered values: U=0.5, V=0.5, W=0.5, X=0.5  fmt 0%
    I,N:S  EMPTY (no value, no formula)
[20] B="Total Colombia Budget" | C:D="$ -" | T="Percent of treated children who would have counterfactually been treated without NGO support" [note]
    E:G  entered values: E=63918.5, F=80004.97, G=84021.04  fmt "$"#,##0.00
    H  =G20*1.25   <- as written in H20  fmt "$"#,##0.00
        values: H=105026.3
    U:X  entered values: U=0.2, V=0.2, W=0.2, X=0.2  fmt 0%
    I:S  EMPTY (no value, no formula)
[21] B="Total Colombia Cost per Child" | C:D="$ -" | J="Prevalence of bilateral clubfoot among treated cases" [note] | T="Marginal number of bilateral cases treated as a result of NGO support"
    E:G  entered values: E=1065.31, F=727.32, G=600.15  fmt "$"#,##0.00
    H  =G21*(1.25/0.75)   <- as written in H21  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1000.25
    K:M  entered values: K=0.5, L=0.5, M=0.5  fmt 0%
    U:X  =U9*U19*(1-U20)   <- as written in U21  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=2438.776547, V=1001.168029, W=930.1604527, X=1693.599605
    I,N:S  EMPTY (no value, no formula)
[22] B="Total Guyana Budget" | J="Percent of treated children who would have counterfactually been treated without NGO support" [note] | T="Marginal number of unilateral cases treated as a result of NGO support"
    C:G  entered values: C=53137.44, D=55945.15, E=53776.98, F=54863.45, G=56879.52  fmt "$"#,##0.00
    H  =G22*1.25   <- as written in H22  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=71099.4
    K:M  entered values: K=0.2, L=0.2, M=0.2  fmt 0%
    U:X  =U9*(1-U19)*(1-U20)   <- as written in U22  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=2438.776547, V=1001.168029, W=930.1604527, X=1693.599605
    I,N:S  EMPTY (no value, no formula)
[23] B="Total Guyana Cost per Child" | J="Marginal number of bilateral cases treated as a result of NGO support"
    C:G  entered values: C=2125.5, D=1864.84, E=1680.53, F=1613.63, G=1496.83  fmt "$"#,##0.00
    H  =G23*(1.25/0.75)   <- as written in H23  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=2494.716667
    K:M  =K11*K21*(1-K22)   <- as written in K23  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=864.5533141, L=1079.136691, M=1293.103448
    I  EMPTY (no value, no formula)
[24] B="Total Mexico Budget" | J="Marginal number of unilateral cases treated as a result of NGO support" | T="Counterfactual burden of disability"
    C:G  entered values: C=75137.44, D=81517.47, E=89849.3, F=115935.77, G=124951.84  fmt "$"#,##0.00
    H  =G24*1.25   <- as written in H24  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=156189.8
    K:M  =K11*(1-K21)*(1-K22)   <- as written in K24  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=864.5533141, L=1079.136691, M=1293.103448
    I  EMPTY (no value, no formula)
[25] B="Total Mexico Cost per Child" | T="Bilateral clubfoot disability weight" [note]
    C:G  entered values: C=683.07, D=543.45, E=408.41, F=340.99, G=328.82  fmt "$"#,##0.00
    H  =G25*(1.25/0.75)   <- as written in H25  fmt "$"#,##0.00
        values: H=548.0333333
    U:X  entered values: U=0.237, V=0.237, W=0.237, X=0.237
    I:S  EMPTY (no value, no formula)
[26] B="Total Uganda Budget" | J="Counterfactual burden of disability" | T="Unilateral clubfoot disability weight as percent of bilateral"
    C:G  entered values: C=356166.58, D=379898.07, E=398912.36, F=435451.98, G=472943.87  fmt "$"#,##0.00
    H  =G26*1.25   <- as written in H26  fmt "$"#,##0.00
        values: H=591179.8375
    U:X  entered values: U=0.75, V=0.75, W=0.75, X=0.75  fmt 0%
    I,K:S  EMPTY (no value, no formula)
[27] B="Total Uganda Cost per Child" | J="Bilateral clubfoot disability weight" [note] | T="Unilateral clubfoot disability weight"
    C:G  entered values: C=352.64, D=337.99, E=325.91, F=311.04, G=315.3  fmt "$"#,##0.00
    H  =G27*(1.25/0.75)   <- as written in H27  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=525.5
    K:M  entered values: K=0.237, L=0.237, M=0.237
    U:X  =U26*U25   <- as written in U27  (pattern 2 of 2 in this row)  fmt 0.000
        values: U=0.17775, V=0.17775, W=0.17775, X=0.17775
    I,N:S  EMPTY (no value, no formula)
[28] B="Total Zimbabwe Budget" | J="Unilateral clubfoot disability weight as percent of bilateral" | T="Intuition check: Disability weight of severe osteoarthritis of the hip" [note]
    C:G  entered values: C=232166.58, D=241898.07, E=244912.36, F=251451.98, G=260943.87  fmt "$"#,##0.00
    H  =G28*1.25   <- as written in H28  fmt "$"#,##0.00
        values: H=326179.8375
    K:M  entered values: K=0.75, L=0.75, M=0.75  fmt 0%
    U:X  entered values: U=0.165, V=0.165, W=0.165, X=0.165
    I,N:S  EMPTY (no value, no formula)
[29] B="Total Zimbabwe Cost per Child" | J="Unilateral clubfoot disability weight" | T="Life expectancy at birth, low SDI countries, 2019" [note]
    C:G  entered values: C=566.26, D=498.76, E=480.22, F=478.96, G=487.75  fmt "$"#,##0.00
    H  =G29*(1.25/0.75)   <- as written in H29  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=812.9166667
    K:M  =K28*K27   <- as written in K29  (pattern 2 of 2 in this row)  fmt 0.000
        values: K=0.17775, L=0.17775, M=0.17775
    U:X  entered values: U=66, V=66, W=66, X=66
    I,N:S  EMPTY (no value, no formula)
[30] B="Total Tanzania Budget" | J="Intuition check: Disability weight of severe osteoarthritis of the hip" [note] | T="Expected years of clubfoot disability averted per successful treatment" [note]
    C:G  entered values: C=597166.58, D=659898.07, E=693912.36, F=705451.98, G=752943.87  fmt "$"#,##0.00
    H  =G30*1.25   <- as written in H30  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=941179.8375
    K:M  entered values: K=0.165, L=0.165, M=0.165
    U:X  =U29-4   <- as written in U30  (pattern 2 of 2 in this row)
        values: U=62, V=62, W=62, X=62
    I,N:S  EMPTY (no value, no formula)
[31] B="Total Tanzania Cost per Child" | J="Life expectancy at birth, low SDI countries, 2019" [note]
    C:G  entered values: C=277.75, D=275.53, E=283.81, F=282.18, G=289.59  fmt "$"#,##0.00
    H  =G31*(1.25/0.75)   <- as written in H31  fmt "$"#,##0.00
        values: H=482.65
    K:M  entered values: K=66, L=66, M=66
    I  EMPTY (no value, no formula)
[32] B="Total South Sudan Budget" | J="Expected years of clubfoot disability averted per successful treatment" [note] | T="Adjustments for partial efficacy and relapse"
    C:G  entered values: C=102372.08, D=134898.07, E=158912.36, F=171451.98, G=202943.87  fmt "$"#,##0.00
    H  =G32*1.25   <- as written in H32  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=253679.8375
    K:M  =K31-4   <- as written in K32  (pattern 2 of 2 in this row)
        values: K=62, L=62, M=62
    I  EMPTY (no value, no formula)
[33] B="Total South Sudan Cost per Child" | T=""Initial correction" rates in programmatic settings" [note]
    C:G  entered values: C=890.19, D=793.52, E=739.13, F=685.81, G=676.48  fmt "$"#,##0.00
    H  =G33*(1.25/0.75)   <- as written in H33  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1127.466667
    U:X  ='Initial Correction'!$B$14   <- as written in U33  (pattern 2 of 2 in this row)  fmt 0%
        values: U=0.7804166667, V=0.7804166667, W=0.7804166667, X=0.7804166667
    I:S  EMPTY (no value, no formula)
[34] B="Total Somalia Budget" | J="Adjustments for partial efficacy and relapse" | T="Percent of treated patients experiencing relapse"
    C:G  entered values: C=58166.58, D=61027.07, E=67541.36, F=76080.98, G=88572.87  fmt "$"#,##0.00
    H  =G34*1.25   <- as written in H34  fmt "$"#,##0.00
        values: H=110716.0875
    U:X  entered values: U=0.47, V=0.47, W=0.47, X=0.47  fmt 0%
    I,K:S  EMPTY (no value, no formula)
[35] B="Total Somalia Cost per Child" | J=""Initial correction" rates in programmatic settings" [note] | T="Years after completion of treatment at which patients experience relapse" [note]
    C:G  entered values: C=290.83, D=277.4, E=135.08, F=108.69, G=98.41  fmt "$"#,##0.00
    H  =G35*(1.25/0.75)   <- as written in H35  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=164.0166667
    K:M  ='Initial Correction'!$B$14   <- as written in K35  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.7804166667, L=0.7804166667, M=0.7804166667
    U:X  =14.5/2   <- as written in U35  (pattern 3 of 3 in this row)
        values: U=7.25, V=7.25, W=7.25, X=7.25
    I,N:S  EMPTY (no value, no formula)
[36] B="Total Senegal Budget" | J="Percent of treated patients experiencing relapse" | T="Years lived post-relapse"
    C:G  entered values: C=123221.14, D=141326.88, E=182235.23, F=226480.16, G=239723.11  fmt "$"#,##0.00
    H  =G36*1.25   <- as written in H36  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=299653.8875
    K:M  entered values: K=0.47, L=0.47, M=0.47  fmt 0%
    U:X  =U30-U35   <- as written in U36  (pattern 2 of 2 in this row)  fmt 0
        values: U=54.75, V=54.75, W=54.75, X=54.75
    I,N:S  EMPTY (no value, no formula)
[37] B="Total Senegal Cost per Child" | J="Years after completion of treatment at which patients experience relapse" [note] | T="Percent of disability-adjusted life years (DALYs) averted for relapsed foot without further intervention" [note]
    C:G  entered values: C=631.9, D=538.39, E=462.82, F=431.39, G=421.49  fmt "$"#,##0.00
    H  =G37*(1.25/0.75)   <- as written in H37  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=702.4833333
    K:M  =14.5/2   <- as written in K37  (pattern 2 of 2 in this row)
        values: K=7.25, L=7.25, M=7.25
    U:X  entered values: U=0.05, V=0.05, W=0.05, X=0.05  fmt 0%
    I,N:S  EMPTY (no value, no formula)
[38] B="Total Cote d'Ivoire Budget" | C="$ -" | J="Years lived post-relapse"
    D:G  entered values: D=181078.12, E=240304.18, F=284309.12, G=307241.76  fmt "$"#,##0.00
    H  =G38*1.25   <- as written in H38  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=384052.2
    K:M  =K32-K37   <- as written in K38  (pattern 2 of 2 in this row)  fmt 0
        values: K=54.75, L=54.75, M=54.75
    I  EMPTY (no value, no formula)
[39] B="Total Cote d'Ivoire Cost per Child" | C="$ -" | J="Percent of disability-adjusted life years (DALYs) averted for relapsed foot without further intervention" [note] | T="Disability-adjusted life years (DALYs) averted"
    D:G  entered values: D=409.68, E=362.45, F=351, G=347.56  fmt "$"#,##0.00
    H  =G39*(1.25/0.75)   <- as written in H39  fmt "$"#,##0.00
        values: H=579.2666667
    K:M  entered values: K=0.05, L=0.05, M=0.05  fmt 0%
    I  EMPTY (no value, no formula)
[40] B="Total Gambia Budget" | T="DALYs averted by treating one bilateral case of clubfoot, without relapse"
    C:G  entered values: C=83922.14, D=83913.3, E=85204.18, F=87209.12, G=98141.76  fmt "$"#,##0.00
    H  =G40*1.25   <- as written in H40  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=122677.2
    U:X  =U30*U25*U33   <- as written in U40  (pattern 2 of 2 in this row)  fmt 0.0
        values: U=11.4674425, V=11.4674425, W=11.4674425, X=11.4674425
    I:S  EMPTY (no value, no formula)
[41] B="Total Gambia Cost per Child" | J="Disability-adjusted life years (DALYs) averted" | T="DALYs averted by treating one unilateral case of clubfoot, without relapse"
    C:G  entered values: C=987.32, D=839.13, E=740.91, F=714.83, G=654.28  fmt "$"#,##0.00
    H  =G41*(1.25/0.75)   <- as written in H41  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1090.466667
    U:X  =U30*U27*U33   <- as written in U41  (pattern 2 of 2 in this row)  fmt 0.0
        values: U=8.600581875, V=8.600581875, W=8.600581875, X=8.600581875
    I,K:S  EMPTY (no value, no formula)
[42] B="Total Madagascar Budget" | J="DALYs averted by treating one bilateral case of clubfoot, without relapse" | T="DALYs averted by treating one bilateral case of clubfoot, with relapse"
    C:G  entered values: C=207034.36, D=250952.5, E=256827.6, F=264792.85, G=275681.62  fmt "$"#,##0.00
    H  =G42*1.25   <- as written in H42  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=344602.025
    K:M  =K32*K27*K35   <- as written in K42  (pattern 2 of 3 in this row)  fmt 0.0
        values: K=11.4674425, L=11.4674425, M=11.4674425
    U:X  =U25*U33*(U35+U37*U36)   <- as written in U42  (pattern 3 of 3 in this row)  fmt 0.0
        values: U=1.847275516, V=1.847275516, W=1.847275516, X=1.847275516
    I,N:S  EMPTY (no value, no formula)
[43] B="Total Madagascar Cost per Child" | J="DALYs averted by treating one unilateral case of clubfoot, without relapse" | T="DALYs averted by treating one unilateral case of clubfoot, with relapse"
    C:G  entered values: C=300.05, D=295.24, E=277.65, F=264.79, G=239.72  fmt "$"#,##0.00
    H  =G43*(1.25/0.75)   <- as written in H43  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=399.5333333
    K:M  =K32*K29*K35   <- as written in K43  (pattern 2 of 3 in this row)  fmt 0.0
        values: K=8.600581875, L=8.600581875, M=8.600581875
    U:X  =U27*U33*(U35+U36*U37)   <- as written in U43  (pattern 3 of 3 in this row)  fmt 0.0
        values: U=1.385456637, V=1.385456637, W=1.385456637, X=1.385456637
    I,N:S  EMPTY (no value, no formula)
[44] B="Total Congo Budget" | J="DALYs averted by treating one bilateral case of clubfoot, with relapse"
    C:G  entered values: C=100526.36, D=101292.18, E=107473.6, F=113438.85, G=120327.62  fmt "$"#,##0.00
    H  =G44*1.25   <- as written in H44  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=150409.525
    K:M  =K27*K35*(K37+K39*K38)   <- as written in K44  (pattern 2 of 2 in this row)  fmt 0.0
        values: K=1.847275516, L=1.847275516, M=1.847275516
    I  EMPTY (no value, no formula)
[45] B="Total Congo Cost per Child" | J="DALYs averted by treating one unilateral case of clubfoot, with relapse" | T="Total DALYs averted by treating bilateral cases without relapse"
    C:G  entered values: C=670.18, D=595.84, E=537.37, F=504.17, G=437.55  fmt "$"#,##0.00
    H  =G45*(1.25/0.75)   <- as written in H45  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=729.25
    K:M  =K29*K35*(K37+K38*K39)   <- as written in K45  (pattern 2 of 3 in this row)  fmt 0.0
        values: K=1.385456637, L=1.385456637, M=1.385456637
    U:X  =U40*U21*(1-U$34)   <- as written in U45  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=14822.26081, V=6084.843509, W=5653.277599, X=10293.26573
    I,N:S  EMPTY (no value, no formula)
[46] B="Total Liberia Budget" | T="Total DALYs averted by treating unilateral cases without relapse"
    C:G  entered values: C=182781.36, D=190749.5, E=191424.6, F=178589.85, G=174278.62  fmt "$"#,##0.00
    H  =G46*1.25   <- as written in H46  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=217848.275
    U:X  =U41*U22*(1-U$34)   <- as written in U46  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=11116.69561, V=4563.632632, W=4239.958199, X=7719.949294
    I:S  EMPTY (no value, no formula)
[47] B="Total Liberia Cost per Child" | J="Total DALYs averted by treating bilateral cases without relapse" | T="Total DALYs averted by treating bilateral cases with relapse"
    C:G  entered values: C=487.42, D=476.87, E=445.17, F=476.24, G=464.74  fmt "$"#,##0.00
    H  =G47*(1.25/0.75)   <- as written in H47  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=774.5666667
    K:M  =K42*K23*(1-K$36)   <- as written in K47  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=5254.534171, L=6558.717113, M=7859.152403
    U:X  =U42*U21*U$34   <- as written in U47  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=2117.393336, V=869.2335982, W=807.583436, X=1470.416189
    I,N:S  EMPTY (no value, no formula)
[48] B="Total Mali Budget" | J="Total DALYs averted by treating unilateral cases without relapse" | T="Total DALYs averted by treating unilateral cases with relapse"
    C:G  entered values: C=110849.36, D=122749.5, E=133624.6, F=144589.85, G=156478.62  fmt "$"#,##0.00
    H  =G48*1.25   <- as written in H48  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=195598.275
    K:M  =K43*K24*(1-K$36)   <- as written in K48  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=3940.900629, L=4919.037835, M=5894.364302
    U:X  =U43*U22*U$34   <- as written in U48  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=1588.045002, V=651.9251987, W=605.687577, X=1102.812142
    I,N:S  EMPTY (no value, no formula)
[49] B="Total Mali Cost per Child" | J="Total DALYs averted by treating bilateral cases with relapse"
    C:G  entered values: C=382.24, D=361.03, E=318.15, F=304.4, G=298.05  fmt "$"#,##0.00
    H  =G49*(1.25/0.75)   <- as written in H49  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=496.75
    K:M  =K44*K23*K$36   <- as written in K49  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=750.6220395, L=936.9275097, M=1122.697619
    I  EMPTY (no value, no formula)
[50] B="Total Guinea Budget" | J="Total DALYs averted by treating unilateral cases with relapse" | T="Total DALYs averted with $1,000,000 grant"
    C:G  entered values: C=85640.36, D=101696.08, E=142050.6, F=189600.85, G=220629.9  fmt "$"#,##0.00
    H  =G50*1.25   <- as written in H50  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=275787.375
    K:M  =K45*K24*K$36   <- as written in K50  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=562.9665296, L=702.6956323, M=842.0232146
    U:X  =SUM(U45:U48)   <- as written in U50  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=29644.39475, V=12169.63494, W=11306.50681, X=20586.44335
    I,N:S  EMPTY (no value, no formula)
[51] B="Total Guinea Cost per Child" | T="Value of averting one year of life lived with disease/disability (YLD)" [note]
    C:G  entered values: C=856.4, D=677.97, E=568.2, F=541.72, G=551.57  fmt "$"#,##0.00
    H  =G51*(1.25/0.75)   <- as written in H51  fmt "$"#,##0.00
        values: H=919.2833333
    U:X  entered values: U=2.3, V=2.3, W=2.3, X=2.3
    I:S  EMPTY (no value, no formula)
[52] B="Total Nigeria Budget" | J="Total DALYs averted with $1,000,000 grant" | T="Total units of value from DALYs averted with $1,000,000 grant"
    C:G  entered values: C=319429.36, D=415962.42, E=558539.6, F=667690.85, G=839972.56  fmt "$"#,##0.00
    H  =G52*1.25   <- as written in H52  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=1049965.7
    K:M  =SUM(K47:K50)   <- as written in K52  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=10509.02337, L=13117.37809, M=15718.23754
    U:X  =U50*U51   <- as written in U52  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=68182.10792, V=27990.16036, W=26004.96566, X=47348.81971
    I,N:S  EMPTY (no value, no formula)
[53] B="Total Nigeria Cost per Child" | J="Value of averting one year of life lived with disease/disability (YLD)" [note] | T="Income effects from treatment" [note]
    C:G  entered values: C=354.92, D=361.71, E=360.35, F=370.94, G=381.81  fmt "$"#,##0.00
    H  =G53*(1.25/0.75)   <- as written in H53  fmt "$"#,##0.00
        values: H=636.35
    K:M  entered values: K=2.3, L=2.3, M=2.3
    I  EMPTY (no value, no formula)
[54] B="Total Benin Budget" | C="$ -" | J="Total units of value from DALYs averted with $1,000,000 grant" | T="Increase in adult income from treating bilateral clubfoot case without relapse" [note]
    D:G  entered values: D=49549.5, E=54924.6, F=67789.85, G=86583.62  fmt "$"#,##0.00
    H  =G54*1.25   <- as written in H54  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=108229.525
    K:M  =K52*K53   <- as written in K54  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=24170.75375, L=30169.96961, M=36151.94634
    U:X  entered values: U=0.25, V=0.25, W=0.25, X=0.25  fmt 0%
    I,N:S  EMPTY (no value, no formula)
[55] B="Total Benin Cost per Child" | C="$ -" | J="Income effects from treatment" [note] | T="Increase in adult income from treating unilateral clubfoot case without relapse" [note]
    D:G  entered values: D=1651.65, E=1098.49, F=847.37, G=721.53  fmt "$"#,##0.00
    H  =G55*(1.25/0.75)   <- as written in H55  fmt "$"#,##0.00
        values: H=1202.55
    U:X  entered values: U=0.15, V=0.15, W=0.15, X=0.15  fmt 0%
    I,K:S  EMPTY (no value, no formula)
[56] B="Total Sierra Leone Budget" | J="Increase in adult income from treating bilateral clubfoot case without relapse" [note] | T="Treatment effect of treating bilateral case on ln(income)"
    C:G  entered values: C=129250.36, D=133542.74, E=144932.6, F=151897.85, G=160786.62  fmt "$"#,##0.00
    H  =G56*1.25   <- as written in H56  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=200983.275
    K:M  entered values: K=0.25, L=0.25, M=0.25  fmt 0%
    U:X  =ln(1+U54)-ln(1)   <- as written in U56  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: U=0.2231435513, V=0.2231435513, W=0.2231435513, X=0.2231435513
    I,N:S  EMPTY (no value, no formula)
[57] B="Total Sierra Leone Cost per Child" | J="Increase in adult income from treating unilateral clubfoot case without relapse" [note] | T="Treatment effect of treating unilateral case on ln(income)"
    C:G  entered values: C=538.54, D=494.6, E=483.11, F=446.76, G=392.16  fmt "$"#,##0.00
    H  =G57*(1.25/0.75)   <- as written in H57  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=653.6
    K:M  entered values: K=0.15, L=0.15, M=0.15  fmt 0%
    U:X  =ln(1+U55)-ln(1)   <- as written in U57  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: U=0.1397619424, V=0.1397619424, W=0.1397619424, X=0.1397619424
    I,N:S  EMPTY (no value, no formula)
[58] B="Total Guinea-Bissau Budget" | J="Treatment effect of treating bilateral case on ln(income)" | T="Discount rate" [note]
    C:G  entered values: C=59109.36, D=64714.75, E=68589.85, F=70555.1, G=73443.87  fmt "$"#,##0.00
    H  =G58*1.25   <- as written in H58  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=91804.8375
    K:M  =ln(1+K56)-ln(1)   <- as written in K58  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: K=0.2231435513, L=0.2231435513, M=0.2231435513
    U:X  entered values: U=0.04, V=0.04, W=0.04, X=0.04  fmt 0%
    I,N:S  EMPTY (no value, no formula)
[59] B="Total Guinea-Bissau Cost per Child" | J="Treatment effect of treating unilateral case on ln(income)" | T="Average number of years between treatment and the beginning of long-term benefits" [note]
    C:G  entered values: C=788.12, D=647.15, E=548.72, F=542.73, G=544.03  fmt "$"#,##0.00
    H  =G59*(1.25/0.75)   <- as written in H59  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=906.7166667
    K:M  =ln(1+K57)-ln(1)   <- as written in K59  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: K=0.1397619424, L=0.1397619424, M=0.1397619424
    U:X  =16-1   <- as written in U59  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=15, V=15, W=15, X=15
    I,N:S  EMPTY (no value, no formula)
[60] B="Total Togo Budget" | C="$ -" | J="Discount rate" [note] | T="Benefit on one year's income for bilateral treatment (discounted back because of delay between treatment and working for income)"
    D:G  entered values: D=54549.5, E=62624.6, F=71464.85, G=92371.75  fmt "$"#,##0.00
    H  =G60*1.25   <- as written in H60  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=115464.6875
    K:M  entered values: K=0.04, L=0.04, M=0.04  fmt 0%
    U:X  =U56/(1+U58)^U59   <- as written in U60  (pattern 2 of 2 in this row)  fmt 0.000
        values: U=0.1239036931, V=0.1239036931, W=0.1239036931, X=0.1239036931
    I,N:S  EMPTY (no value, no formula)
[61] B="Total Togo Cost per Child" | C="$ -" | J="Average number of years between treatment and the beginning of long-term benefits" [note] | T="Benefit on one year's income for unilateral treatment (discounted back because of delay between treatment and working for income)"
    D:G  entered values: D=1090.99, E=782.81, F=714.65, G=615.81  fmt "$"#,##0.00
    H  =G61*(1.25/0.75)   <- as written in H61  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=1026.35
    K:M  =16-1   <- as written in K61  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=15, L=15, M=15
    U:X  =U57/(1+U58)^U59   <- as written in U61  (pattern 3 of 3 in this row)  fmt 0.000
        values: U=0.07760484543, V=0.07760484543, W=0.07760484543, X=0.07760484543
    I,N:S  EMPTY (no value, no formula)
[62] B="Total Mauritania Budget" | C:D="$ -" | J="Benefit on one year's income for bilateral treatment (discounted back because of delay between treatment and working for income)" | T="Duration of long-term income benefits of treatment (in years)" [note]
    E:G  entered values: E=60914.2, F=76887.8, G=81071.12  fmt "$"#,##0.00
    H  =G62*1.25   <- as written in H62  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=101338.9
    K:M  =K58/(1+K60)^K61   <- as written in K62  (pattern 2 of 3 in this row)  fmt 0.000
        values: K=0.1239036931, L=0.1239036931, M=0.1239036931
    U:X  =U29-16   <- as written in U62  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=50, V=50, W=50, X=50
    I,N:S  EMPTY (no value, no formula)
[63] B="Total Mauritania Cost per Child" | C:D="$ -" | J="Benefit on one year's income for unilateral treatment (discounted back because of delay between treatment and working for income)"
    E:G  entered values: E=1015.24, F=768.88, G=675.59  fmt "$"#,##0.00
    H  =G63*(1.25/0.75)   <- as written in H63  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1125.983333
    K:M  =K59/(1+K60)^K61   <- as written in K63  (pattern 2 of 2 in this row)  fmt 0.000
        values: K=0.07760484543, L=0.07760484543, M=0.07760484543
    I  EMPTY (no value, no formula)
[64] B="Total Philippines Budget" | J="Duration of long-term income benefits of treatment (in years)" [note] | T="Present value of lifetime benefits from bilateral treatment (in terms of increases in ln(income))"
    C:G  entered values: C=252612.68, D=323540.87, E=387459.9, F=498618.62, G=535001.36  fmt "$"#,##0.00
    H  =G64*1.25   <- as written in H64  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=668751.7
    K:M  =K31-16   <- as written in K64  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=50, L=50, M=50
    U:X  =pv(U58,U62,-U60,,1)   <- as written in U64  (pattern 3 of 3 in this row)  fmt 0.000
        values: U=2.768190889, V=2.768190889, W=2.768190889, X=2.768190889
    I,N:S  EMPTY (no value, no formula)
[65] B="Total Philippines Cost per Child" | T="Present value of lifetime benefits from unilateral treatment (in terms of increases in ln(income))"
    C:G  entered values: C=315.77, D=289.65, E=269.82, F=260.51, G=258.02  fmt "$"#,##0.00
    H  =G65*(1.25/0.75)   <- as written in H65  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=430.0333333
    U:X  =pv(U58,U62,-U61,,1)   <- as written in U65  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: U=1.733806481, V=1.733806481, W=1.733806481, X=1.733806481
    I:S  EMPTY (no value, no formula)
[66] B="Total Bangladesh Budget" | J="Present value of lifetime benefits from bilateral treatment (in terms of increases in ln(income))" | T="Multiplier for resource sharing within households" [note]
    C:G  entered values: C=278359.84, D=290132.89, E=298896.9, F=309892.84, G=323104.66  fmt "$"#,##0.00
    H  =G66*1.25   <- as written in H66  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=403880.825
    K:M  =pv(K60,K64,-K62,,1)   <- as written in K66  (pattern 2 of 2 in this row)  fmt 0.000
        values: K=2.768190889, L=2.768190889, M=2.768190889
    U:X  entered values: U=2, V=2, W=2, X=2  fmt #,##0
    I,N:S  EMPTY (no value, no formula)
[67] B="Total Bangladesh Cost per Child" | J="Present value of lifetime benefits from unilateral treatment (in terms of increases in ln(income))" | T="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    C:G  entered values: C=168.7, D=170.67, E=166.05, F=163.1, G=141.71  fmt "$"#,##0.00
    H  =G67*(1.25/0.75)   <- as written in H67  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=236.1833333
    K:M  =pv(K60,K64,-K63,,1)   <- as written in K67  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: K=1.733806481, L=1.733806481, M=1.733806481
    U:X  entered values: U=1.44, V=1.44, W=1.44, X=1.44
    I,N:S  EMPTY (no value, no formula)
[68] B="Total Nepal Budget" | J="Multiplier for resource sharing within households" [note]
    C:G  entered values: C=257978.13, D=272730.74, E=273486.66, F=283104.77, G=305229.3  fmt "$"#,##0.00
    H  =G68*1.25   <- as written in H68  fmt "$"#,##0.00
        values: H=381536.625
    K:M  entered values: K=2, L=2, M=2  fmt #,##0
    I  EMPTY (no value, no formula)
[69] B="Total Nepal Cost per Child" | J="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note] | T="Units of value from increased consumption from treating bilateral cases without relapse"
    C:G  entered values: C=526.49, D=524.48, E=520.93, F=514.74, G=512.99  fmt "$"#,##0.00
    H  =G69*(1.25/0.75)   <- as written in H69  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=854.9833333
    K:M  entered values: K=1.44, L=1.44, M=1.44
    U:X  =U67*U66*U64*U21*(1-U34)   <- as written in U69  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=10304.7249, V=4230.301926, W=3930.268885, X=7156.079159
    I,N:S  EMPTY (no value, no formula)
[70] B="Total Indonesia Budget" | T="Units of value from increased consumption from treating unilateral cases without relapse"
    C:G  entered values: C=178246.13, D=265223.74, E=305486.66, F=394720.44, G=486844.96  fmt "$"#,##0.00
    H  =G70*1.25   <- as written in H70  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=608556.2
    U:X  =U67*U66*U65*U22*(1-U34)   <- as written in U70  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=6454.178754, V=2649.573382, W=2461.653093, X=4482.08123
    I:S  EMPTY (no value, no formula)
[71] B="Total Indonesia Cost per Child" | J="Units of value from increased consumption from treating bilateral cases without relapse" | T="Total units of value from increased consumption from treating clubfoot cases without relapse"
    C:G  entered values: C=594.15, D=663.06, E=436.41, F=394.72, G=374.5  fmt "$"#,##0.00
    H  =G71*(1.25/0.75)   <- as written in H71  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=624.1666667
    K:M  =K69*K68*K66*K23*(1-K36)   <- as written in K71  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=3653.054674, L=4559.748101, M=5463.836086
    U:X  =sum(U69:U70)   <- as written in U71  (pattern 3 of 3 in this row)  fmt #,##0
        values: U=16758.90366, V=6879.875308, W=6391.921978, X=11638.16039
    I,N:S  EMPTY (no value, no formula)
[72] B="Total Myanmar Budget" | J="Units of value from increased consumption from treating unilateral cases without relapse"
    C:G  entered values: C=46478.13, D=59730.74, E=83486.66, F=103104.77, G=120829.3  fmt "$"#,##0.00
    H  =G72*1.25   <- as written in H72  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=151036.625
    K:M  =K69*K68*K67*K24*(1-K36)   <- as written in K72  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=2288.024968, L=2855.916057, M=3422.175276
    I  EMPTY (no value, no formula)
[73] B="Total Myanmar Cost per Child" | J="Total units of value from increased consumption from treating clubfoot cases without relapse" | T="Initial cost-effectiveness estimate"
    C:G  entered values: C=3098.54, D=1991.02, E=1043.58, F=859.21, G=839.09  fmt "$"#,##0.00
    H  =G73*(1.25/0.75)   <- as written in H73  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1398.483333
    K:M  =sum(K71:K72)   <- as written in K73  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=5941.079642, L=7415.664158, M=8886.011362
    I  EMPTY (no value, no formula)
[74] B="Total Cambodia Budget" | T="Total units of value generated from clubfoot treatment funded by $1,000,000 grant"
    C:G  entered values: C=114723.13, D=119730.74, E=128008.66, F=132626.77, G=144751.3  fmt "$"#,##0.00
    H  =G74*1.25   <- as written in H74  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=180939.125
    U:X  =sum(U52,U71)   <- as written in U74  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=84941.01158, V=34870.03566, W=32396.88764, X=58986.9801
    I:S  EMPTY (no value, no formula)
[75] B="Total Cambodia Cost per Child" | J="Initial cost-effectiveness estimate" | T="Units of value generated per dollar spent"
    C:G  entered values: C=441.24, D=435.38, E=441.41, F=427.83, G=417.15  fmt "$"#,##0.00
    H  =G75*(1.25/0.75)   <- as written in H75  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=695.25
    U:X  =U74/U17   <- as written in U75  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: U=0.07078417632, V=0.02905836305, W=0.02699740637, X=0.04915581675
    I,K:S  EMPTY (no value, no formula)
[76] B="Total Sri Lanka Budget" | J="Total units of value generated from clubfoot treatment funded by $1,000,000 grant" | T="Units of value generated per dollar spent by GiveDirectly's cash transfer program" [note]
    C:G  entered values: C=127478.13, D=138238.07, E=138993.99, F=140612.11, G=142736.63  fmt "$"#,##0.00
    H  =G76*1.25   <- as written in H76  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=178420.7875
    K:M  =sum(K54,K73)   <- as written in K76  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=30111.83339, L=37585.63377, M=45037.9577
    U:X  entered values: U=0.00335, V=0.00335, W=0.00335, X=0.00335  fmt 0.00000
    I,N:S  EMPTY (no value, no formula)
[77] B="Total Sri Lanka Cost per Child" | J="Units of value generated per dollar spent" | T="Cost-effectiveness in multiples of GiveDirectly's cash transfers (x cash)"
    C:G  entered values: C=404.69, D=425.35, E=421.19, F=419.74, G=426.08  fmt "$"#,##0.00
    H  =G77*(1.25/0.75)   <- as written in H77  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=710.1333333
    K:M  =K76/K19   <- as written in K77  (pattern 2 of 3 in this row)  fmt #,##0.000
        values: K=0.02509319449, L=0.03132136147, M=0.03753163142
    U:X  =U75/U76   <- as written in U77  (pattern 3 of 3 in this row)  fmt 0
        values: U=21.12960487, V=8.674138225, W=8.058927274, X=14.67337813
    I,N:S  EMPTY (no value, no formula)
[78] B="Total Thailand Budget" | C:E="$ -" | J="Units of value generated per dollar spent by GiveDirectly's cash transfer program" [note]
    F:G  entered values: F=68995.77, G=81120.3  fmt "$"#,##0.00
    H  =G78*1.25   <- as written in H78  fmt "$"#,##0.00
        values: H=101400.375
    K:M  entered values: K=0.00335, L=0.00335, M=0.00335  fmt 0.00000
    I  EMPTY (no value, no formula)
[79] B="Total Thailand Cost per Child" | C:E="$ -" | J="Cost-effectiveness in multiples of GiveDirectly's cash transfers (x cash)" | T="Supplemental charity-level adjustments"
    F:G  entered values: F=1379.92, G=1158.86  fmt "$"#,##0.00
    H  =G79*(1.25/0.75)   <- as written in H79  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1931.433333
    K:M  =K77/K78   <- as written in K79  (pattern 2 of 2 in this row)  fmt 0
        values: K=7.490505819, L=9.349660141, M=11.20347207
    I  EMPTY (no value, no formula)
[80] B="Total Malaysia Budget" | C="$ -"
    D:G  entered values: D=81334.54, E=92826.33, F=104111.1, G=121402.3  fmt "$"#,##0.00
    H  =G80*1.25   <- as written in H80  fmt "$"#,##0.00
        values: H=151752.875
[81] B="Total Malaysia Cost per Child" | C="$ -" | J="Supplemental charity-level adjustments" | T="Risk of wastage"
    D:G  entered values: D=903.72, E=773.55, F=694.07, G=809.35  fmt "$"#,##0.00
    H  =G81*(1.25/0.75)   <- as written in H81  fmt "$"#,##0.00
        values: H=1348.916667
[82] B="Total Laos Budget" | C="$ -" | T="Ineffective training" [note]
    D:G  entered values: D=65265.34, E=78162.43, F=97780.54, G=113771.74  fmt "$"#,##0.00
    H  =G82*1.25   <- as written in H82  fmt "$"#,##0.00
        values: H=142214.675
    U:X  entered values: U=0.02, V=0.02, W=0.02, X=0.02  fmt 0%
    I:S  EMPTY (no value, no formula)
[83] B="Total Laos Cost per Child" | C="$ -" | J="Risk of wastage" | T="Travel subsidies don't reach recipients or are taken back from them inappropriately" [note]
    D:G  entered values: D=2175.51, E=1563.25, F=1222.26, G=1422.15  fmt "$"#,##0.00
    H  =G83*(1.25/0.75)   <- as written in H83  fmt "$"#,##0.00
        values: H=2370.25
    U:X  entered values: U=0.02, V=0.02, W=0.02, X=0.02  fmt 0%
    I,K:S  EMPTY (no value, no formula)
[84] B="Total Morocco Budget" | J="Ineffective training" [note] | T="Total adjustment for risk of wastage"
    C:G  entered values: C=137387.35, D=158885.62, E=174749.83, F=178076.48, G=200414.15  fmt "$"#,##0.00
    H  =G84*1.25   <- as written in H84  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=250517.6875
    K:M  entered values: K=0.02, L=0.02, M=0.02  fmt 0%
    U:X  =SUM(U82:U83)   <- as written in U84  (pattern 2 of 2 in this row)  fmt 0%
        values: U=0.04, V=0.04, W=0.04, X=0.04
    I,N:S  EMPTY (no value, no formula)
[85] B="Total Morocco Cost per Child" | J="Travel subsidies don't reach recipients or are taken back from them inappropriately" [note]
    C:G  entered values: C=343.47, D=331.01, E=317.73, F=296.79, G=286.31  fmt "$"#,##0.00
    H  =G85*(1.25/0.75)   <- as written in H85  fmt "$"#,##0.00
        values: H=477.1833333
    K:M  entered values: K=0.02, L=0.02, M=0.02  fmt 0%
    I  EMPTY (no value, no formula)
[86] B="Total Chad Budget" | J="Total adjustment for risk of wastage" | T="Quality of monitoring and evaluation"
    C:G  entered values: C=74454.99, D=163807.29, E=187309.03, F=239842.71, G=255648.91  fmt "$"#,##0.00
    H  =G86*1.25   <- as written in H86  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=319561.1375
    K:M  =SUM(K84:K85)   <- as written in K86  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.04, L=0.04, M=0.04
    I  EMPTY (no value, no formula)
[87] B="Total Chad Cost per Child" | T="Misappropriation without monitoring results" [note]
    C:G  entered values: C=992.73, D=507.14, E=434.59, F=405.14, G=395.74  fmt "$"#,##0.00
    H  =G87*(1.25/0.75)   <- as written in H87  fmt "$"#,##0.00
        values: H=659.5666667
    U:X  entered values: U=0.02, V=0.02, W=0.02, X=0.02  fmt 0%
    I:S  EMPTY (no value, no formula)
[88] B="Total Pakistan Budget" | J="Quality of monitoring and evaluation" | T="False monitoring results" [note]
    C:G  entered values: C=159291.86, D=261375.72, E=514083.13, F=654764.15, G=750550.92  fmt "$"#,##0.00
    H  =G88*1.25   <- as written in H88  fmt "$"#,##0.00
        values: H=938188.65
    U:X  entered values: U=0, V=0, W=0, X=0  fmt 0%
    I,K:S  EMPTY (no value, no formula)
[89] B="Total Pakistan Cost per Child" | J="Misappropriation without monitoring results" [note] | T="Total adjustment for quality of monitoring and evaluation"
    C:G  entered values: C=530.97, D=402.12, E=395.45, F=385.16, G=375.28  fmt "$"#,##0.00
    H  =G89*(1.25/0.75)   <- as written in H89  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=625.4666667
    K:M  entered values: K=0.02, L=0.02, M=0.02  fmt 0%
    U:X  =sum(U86:U88)   <- as written in U89  (pattern 2 of 2 in this row)  fmt 0%
        values: U=0.02, V=0.02, W=0.02, X=0.02
    I,N:S  EMPTY (no value, no formula)
[90] B="Total Egypt Budget" | J="False monitoring results" [note]
    C:G  entered values: C=78573.86, D=169899.47, E=267543.13, F=379997.9, G=473034.67  fmt "$"#,##0.00
    H  =G90*1.25   <- as written in H90  fmt "$"#,##0.00
        values: H=591293.3375
    K:M  entered values: K=0, L=0, M=0  fmt 0%
    I  EMPTY (no value, no formula)
[91] B="Total Egypt Cost per Child" | J="Total adjustment for quality of monitoring and evaluation" | T="Confidence in funds being used for intended purpose"
    C:G  entered values: C=785.74, D=485.43, E=356.72, F=330.43, G=315.36  fmt "$"#,##0.00
    H  =G91*(1.25/0.75)   <- as written in H91  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=525.6
    K:M  =sum(K88:K90)   <- as written in K91  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.02, L=0.02, M=0.02
    I  EMPTY (no value, no formula)
[92] B="Total Turkey Budget" | C:D="$ -" | T="Change of priorities" [note]
    E:G  entered values: E=66379.63, F=174474.15, G=205010.92  fmt "$"#,##0.00
    H  =G92*1.25   <- as written in H92  fmt "$"#,##0.00
        values: H=256263.65
    U:X  entered values: U=0, V=0, W=0, X=0  fmt 0%
    I:S  EMPTY (no value, no formula)
[93] B="Total Turkey Cost per Child" | C:D="$ -" | J="Confidence in funds being used for intended purpose" | T="Non-funding bottlenecks" [note]
    E:G  entered values: E=885.06, F=536.84, G=390.5  fmt "$"#,##0.00
    H  =G93*(1.25/0.75)   <- as written in H93  fmt "$"#,##0.00
        values: H=650.8333333
    U:X  entered values: U=0, V=0, W=0, X=0  fmt 0%
    I,K:S  EMPTY (no value, no formula)
[94] B="Total Tunisia Budget" | J="Change of priorities" [note] | T="Total adjustment for confidence in funds being used for intended purpose"
    C:G  entered values: C=71073.86, D=76046.34, E=71293.13, F=76894.77, G=83181.54  fmt "$"#,##0.00
    H  =G94*1.25   <- as written in H94  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=103976.925
    K:M  entered values: K=0, L=0, M=0  fmt 0%
    U:X  =sum(U92:U93)   <- as written in U94  (pattern 2 of 2 in this row)  fmt 0%
        values: U=0, V=0, W=0, X=0
    I,N:S  EMPTY (no value, no formula)
[95] B="Total Tunisia Cost per Child" | J="Non-funding bottlenecks" [note]
    C:G  entered values: C=947.65, D=760.46, E=570.35, F=512.63, G=475.32  fmt "$"#,##0.00
    H  =G95*(1.25/0.75)   <- as written in H95  fmt "$"#,##0.00
        values: H=792.2
    K:M  entered values: K=0, L=0, M=0  fmt 0%
    I  EMPTY (no value, no formula)
[96] B="Total Algeria Budget" | C:D="$ -" | J="Total adjustment for confidence in funds being used for intended purpose" | T="Total supplemental charity-level adjustment factor"
    E:G  entered values: E=127318.13, F=181056.91, G=223010.92  fmt "$"#,##0.00
    H  =G96*1.25   <- as written in H96  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=278763.65
    K:M  =sum(K94:K95)   <- as written in K96  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0, L=0, M=0
    U:X  =1-sum(U84,U89,U94)   <- as written in U96  (pattern 3 of 3 in this row)  fmt 0%
        values: U=0.94, V=0.94, W=0.94, X=0.94
    I,N:S  EMPTY (no value, no formula)
[97] B="Total Algeria Cost per Child" | C:D="$ -"
    E:G  entered values: E=509.27, F=452.64, G=371.68  fmt "$"#,##0.00
    H  =G97*(1.25/0.75)   <- as written in H97  fmt "$"#,##0.00
        values: H=619.4666667
[98] B="Total Jordan Budget" | C:D="$ -" | J="Total supplemental charity-level adjustment factor" | T="Results after supplemental charity-level adjustments"
    E:G  entered values: E=70129.63, F=79224.15, G=95010.92  fmt "$"#,##0.00
    H  =G98*1.25   <- as written in H98  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=118763.65
    K:M  =1-sum(K86,K91,K96)   <- as written in K98  (pattern 2 of 2 in this row)  fmt 0%
        values: K=0.94, L=0.94, M=0.94
    I  EMPTY (no value, no formula)
[99] B="Total Jordan Cost per Child" | C:D="$ -"
    E:G  entered values: E=935.06, F=792.24, G=633.41  fmt "$"#,##0.00
    H  =G99*(1.25/0.75)   <- as written in H99  fmt "$"#,##0.00
        values: H=1055.683333
[100] B="Total Uzbekistan Budget" | C:E="$ -" | J="Results after supplemental charity-level adjustments" | T="Total units of value generated from clubfoot treatment funded by $1,000,000 grant"
    F:G  entered values: F=123449.26, G=184788.86  fmt "$"#,##0.00
    H  =G100*1.25   <- as written in H100  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=230986.075
    U:X  =U74*U96   <- as written in U100  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=79844.55088, V=32777.83352, W=30453.07438, X=55447.76129
    I,K:S  EMPTY (no value, no formula)
[101] B="Total Uzbekistan Cost per Child" | C:E="$ -" | T="Units of value generated per dollar spent"
    F:G  entered values: F=617.25, G=527.97  fmt "$"#,##0.00
    H  =G101*(1.25/0.75)   <- as written in H101  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=879.95
    U:X  =U100/U17   <- as written in U101  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: U=0.06653712574, V=0.02731486127, W=0.02537756199, X=0.04620646774
    I:S  EMPTY (no value, no formula)
[102] B="Total Lebanon Budget" | C:F="$ -" | J="Total units of value generated from clubfoot treatment funded by $1,000,000 grant" | T="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental charity-level adjustments (x cash)"
    G  entered values: G=73391.9  fmt "$"#,##0.00
    H  =G102*1.25   <- as written in H102  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: H=91739.875
    K:M  =K76*K98   <- as written in K102  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=28305.12339, L=35330.49574, M=42335.68024
    U:X  =U101/U76   <- as written in U102  (pattern 3 of 3 in this row)  fmt 0.0
        values: U=19.86182858, V=8.153689932, W=7.575391638, X=13.79297545
    I,N:S  EMPTY (no value, no formula)
[103] B="Total Lebanon Cost per Child" | C:F="$ -" | J="Units of value generated per dollar spent"
    G  entered values: G=978.56  fmt "$"#,##0.00
    H  =G103*(1.25/0.75)   <- as written in H103  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=1630.933333
    K:M  =K102/K19   <- as written in K103  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: K=0.02358760282, L=0.02944207978, M=0.03527973353
    I  EMPTY (no value, no formula)
[104] J="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental charity-level adjustments (x cash)" | T="Supplemental intervention-level adjustments — Clubfoot treatment"
    K:M  =K103/K78   <- as written in K104  fmt 0.0
        values: K=7.04107547, L=8.788680532, M=10.53126374
[105] T="Outcomes included in our core model (above)"
[106] J="Supplemental intervention-level adjustments — Clubfoot treatment" | T="Morbidity averted"
[107] J="Outcomes included in our core model (above)" | T="Developmental effects"
[108] J="Morbidity averted"
[109] J="Developmental effects" | T="Supplemental intervention-level adjustments"
[110] T="Treatment of walking age children" [note]
    U:X  ='Treatment of neglected cases'!$B$8   <- as written in U110  fmt 0%
        values: U=0.09346388947, V=0.09346388947, W=0.09346388947, X=0.09346388947
[111] J="Supplemental intervention-level adjustments" | T="Risk of skin sores from casting or infections following surgery" [note]
    U:X  entered values: U=-0.03, V=-0.03, W=-0.03, X=-0.03  fmt 0%
[112] J="Treatment of walking age children" [note] | T="Total supplemental intervention-level adjustment factor"
    K:M  ='Treatment of neglected cases'!$B$8   <- as written in K112  (pattern 1 of 2 in this row)  fmt 0%
        values: K=0.09346388947, L=0.09346388947, M=0.09346388947
    U:X  =1+sum(U109:U111)   <- as written in U112  (pattern 2 of 2 in this row)  fmt 0%
        values: U=1.063463889, V=1.063463889, W=1.063463889, X=1.063463889
    N:S  EMPTY (no value, no formula)
[113] J="Risk of skin sores from casting or infections following surgery" [note]
    K:M  entered values: K=-0.03, L=-0.03, M=-0.03  fmt 0%
[114] J="Total supplemental intervention-level adjustment factor" | T="Results after supplemental intervention-level adjustments"
    K:M  =1+sum(K111:K113)   <- as written in K114  fmt 0%
        values: K=1.063463889, L=1.063463889, M=1.063463889
[116] J="Results after supplemental intervention-level adjustments" | T="Total units of value generated from clubfoot treatment funded by $1,000,000 grant"
    U:X  =U100*U112   <- as written in U116  fmt #,##0
        values: U=84911.79664, V=34858.04233, W=32385.74493, X=58966.69189
[117] T="Units of value generated per dollar spent"
    U:X  =U116/U17   <- as written in U117  fmt #,##0.00
        values: U=0.07075983053, V=0.02904836861, W=0.02698812078, X=0.0491389099
[118] J="Total units of value generated from clubfoot treatment funded by $1,000,000 grant" | T="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental intervention-level adjustments"
    K:M  =K102*K114   <- as written in K118  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=30101.47661, L=37572.70642, M=45022.46717
    U:X  =U117/U76   <- as written in U118  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: U=21.12233747, V=8.671154808, W=8.056155455, X=14.66833131
    N:S  EMPTY (no value, no formula)
[119] J="Units of value generated per dollar spent"
    K:M  =K118/K19   <- as written in K119  fmt #,##0.00
        values: K=0.02508456384, L=0.03131058868, M=0.03751872264
[120] J="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental intervention-level adjustments" | T="Leverage/Funging adjustment" [note]
    K:M  =K119/K78   <- as written in K120  fmt #,##0.0
        values: K=7.487929505, L=9.346444382, M=11.1996187
[122] J="Leverage/Funging adjustment" [note] | T="Total expenditure attributable to different actors:"
[123] T="NGO"
    U:X  =U15   <- as written in U123  fmt "$"#,##0
        values: U=1000000, V=1000000, W=1000000, X=1000000
[124] J="Total expenditure attributable to different actors:" | T="Government costs"
    U:X  =U16   <- as written in U124  fmt "$"#,##0
        values: U=200000, V=200000, W=200000, X=200000
[125] J="NGO" | T="Total expenditure"
    K:M  =K17   <- as written in K125  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: K=1000000, L=1000000, M=1000000
    U:X  =sum(U123:U124)   <- as written in U125  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: U=1200000, V=1200000, W=1200000, X=1200000
    N:S  EMPTY (no value, no formula)
[126] J="Government costs"
    K:M  =K18   <- as written in K126  fmt "$"#,##0
        values: K=200000, L=200000, M=200000
[127] J="Total expenditure" | T="Upstream / downstream expenditure"
    K:M  =sum(K125:K126)   <- as written in K127  fmt "$"#,##0
        values: K=1200000, L=1200000, M=1200000
[128] T="Expenditure causally upstream of our donation" [note]
    U:X  =U123   <- as written in U128  fmt "$"#,##0
        values: U=1000000, V=1000000, W=1000000, X=1000000
[129] J="Upstream / downstream expenditure" | T="Expenditure causally downstream of our donation" [note]
    U:X  =U124   <- as written in U129  fmt "$"#,##0
        values: U=200000, V=200000, W=200000, X=200000
[130] J="Expenditure causally upstream of our donation" [note]
    K:M  =K125   <- as written in K130  fmt "$"#,##0
        values: K=1000000, L=1000000, M=1000000
[131] J="Expenditure causally downstream of our donation" [note] | T="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
    K:M  =K126   <- as written in K131  fmt "$"#,##0
        values: K=200000, L=200000, M=200000
[132] T="Units of value per government health dollar spent" [note]
    U:X  =0.0056   <- as written in U132  fmt 0.000
        values: U=0.0056, V=0.0056, W=0.0056, X=0.0056
[133] J="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[134] J="Units of value per government health dollar spent" [note] | T="Probability of scenarios in absence of philanthropic spending"
    K:M  =0.0056   <- as written in K134  fmt 0.000
        values: K=0.0056, L=0.0056, M=0.0056
[135] T="Scenario 1: Government costs would replace philanthropic costs"
    U:X  entered values: U=0.1, V=0.1, W=0.1, X=0.1  fmt 0%
[136] J="Probability of scenarios in absence of philanthropic spending" | T="Scenario 3: Clubfoot cases would go untreated"
    U:X  =1-sum(U135)   <- as written in U136  fmt 0%
        values: U=0.9, V=0.9, W=0.9, X=0.9
[137] J="Scenario 1: Government costs would replace philanthropic costs"
    K:M  entered values: K=0.1, L=0.1, M=0.1  fmt 0%
[138] J="Scenario 3: Clubfoot cases would go untreated" | T="What fraction of the clubfoot treatment program would still happen in absence of philanthropic spending?"
    K:M  =1-sum(K137)   <- as written in K138  fmt 0%
        values: K=0.9, L=0.9, M=0.9
[139] T="Scenario 1: Government costs would replace philanthropic costs"
    U:X  =1   <- as written in U139  fmt 0%
        values: U=1, V=1, W=1, X=1
[140] J="What fraction of the clubfoot treatment program would still happen in absence of philanthropic spending?" | T="Scenario 3: Clubfoot cases would go untreated"
    U:X  entered values: U=0, V=0, W=0, X=0  fmt 0%
[141] J="Scenario 1: Government costs would replace philanthropic costs"
    K:M  =1   <- as written in K141  fmt 0%
        values: K=1, L=1, M=1
[142] J="Scenario 3: Clubfoot cases would go untreated" | T="Expected change in amount of funding spent on treating clubfoot in the specified countries by non-philanthropic actors in absence of philanthropic spending (USD)"
    K:M  entered values: K=0, L=0, M=0  fmt 0%
[143] T="Scenario 1: Government costs would replace philanthropic costs"
[144] J="Expected change in amount of funding spent on treating clubfoot in the specified countries by non-philanthropic actors in absence of philanthropic spending (USD)" | T="In-kind government contributions"
    U:X  =sum(U123)   <- as written in U144  fmt "$"#,##0
        values: U=1000000, V=1000000, W=1000000, X=1000000
[145] J="Scenario 1: Government costs would replace philanthropic costs" | T="Scenario 3: Clubfoot cases would go untreated"
[146] J="In-kind government contributions" | T="In-kind government contributions"
    K:M  =sum(K125)   <- as written in K146  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: K=1000000, L=1000000, M=1000000
    U:X  =-U124   <- as written in U146  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: U=-200000, V=-200000, W=-200000, X=-200000
    N:S  EMPTY (no value, no formula)
[147] J="Scenario 3: Clubfoot cases would go untreated"
[148] J="In-kind government contributions" | T="Units of value generated by changes in amount of funding spent on specified country clubfoot treatment by non-philanthropic actors in absence of philanthropic spending"
    K:M  =-K126   <- as written in K148  fmt "$"#,##0
        values: K=-200000, L=-200000, M=-200000
[149] T="Scenario 1: Government costs would replace philanthropic costs"
[150] J="Units of value generated by changes in amount of funding spent on specified country clubfoot treatment by non-philanthropic actors in absence of philanthropic spending" | T="In-kind government contributions"
    U:X  =U144*U117   <- as written in U150  fmt #,##0
        values: U=70759.83053, V=29048.36861, W=26988.12078, X=49138.9099
[151] J="Scenario 1: Government costs would replace philanthropic costs" | T="Scenario 3: Clubfoot cases would go untreated"
[152] J="In-kind government contributions" | T="In-kind government contributions"
    K:M  =K146*K119   <- as written in K152  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=25084.56384, L=31310.58868, M=37518.72264
    U:X  =U146*U117   <- as written in U152  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=-14151.96611, V=-5809.673721, W=-5397.624155, X=-9827.781981
    N:S  EMPTY (no value, no formula)
[153] J="Scenario 3: Clubfoot cases would go untreated"
[154] J="In-kind government contributions" | T="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
    K:M  =K148*K119   <- as written in K154  fmt #,##0
        values: K=-5016.912768, L=-6262.117736, M=-7503.744529
[155] T="Scenario 1: Government costs would replace philanthropic costs"
[156] J="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending" | T="In-kind government contributions"
    U:X  =-U144*U132   <- as written in U156  fmt #,##0
        values: U=-5600, V=-5600, W=-5600, X=-5600
[157] J="Scenario 1: Government costs would replace philanthropic costs" | T="Scenario 3: Clubfoot cases would go untreated"
[158] J="In-kind government contributions" | T="In-kind government contributions"
    K:M  =-K146*K134   <- as written in K158  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=-5600, L=-5600, M=-5600
    U:X  =-U146*U132   <- as written in U158  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=1120, V=1120, W=1120, X=1120
    N:S  EMPTY (no value, no formula)
[159] J="Scenario 3: Clubfoot cases would go untreated"
[160] J="In-kind government contributions" | T="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
    K:M  =-K148*K134   <- as written in K160  fmt #,##0
        values: K=1120, L=1120, M=1120
[161] T="Scenario 1: Government costs would replace philanthropic costs"
    U:X  =sum(U150,U156)   <- as written in U161  fmt #,##0
        values: U=65159.83053, V=23448.36861, W=21388.12078, X=43538.9099
[162] J="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending" | T="Scenario 3: Clubfoot cases would go untreated"
    U:X  =sum(U152,U158)   <- as written in U162  fmt #,##0
        values: U=-13031.96611, V=-4689.673721, W=-4277.624155, X=-8707.781981
[163] J="Scenario 1: Government costs would replace philanthropic costs"
    K:M  =sum(K152,K158)   <- as written in K163  fmt #,##0
        values: K=19484.56384, L=25710.58868, M=31918.72264
[164] J="Scenario 3: Clubfoot cases would go untreated" | T="Net units of value created by philanthropic spending"
    K:M  =sum(K154,K160)   <- as written in K164  fmt #,##0
        values: K=-3896.912768, L=-5142.117736, M=-6383.744529
[165] T="Scenario 1: Government costs would replace philanthropic costs"
    U:X  =U123*U117-U161   <- as written in U165  fmt #,##0
        values: U=5600, V=5600, W=5600, X=5600
[166] J="Net units of value created by philanthropic spending" | T="Scenario 3: Clubfoot cases would go untreated"
    U:X  =U123*U117-U162   <- as written in U166  fmt #,##0
        values: U=83791.79664, V=33738.04233, W=31265.74493, X=57846.69189
[167] J="Scenario 1: Government costs would replace philanthropic costs" | T="Overall"
    K:M  =K125*K119-K163   <- as written in K167  (pattern 1 of 2 in this row)  fmt #,##0
        values: K=5600, L=5600, M=5600
    U:X  =SUMPRODUCT(U165:U166,U135:U136)   <- as written in U167  (pattern 2 of 2 in this row)  fmt #,##0
        values: U=75972.61697, V=30924.2381, W=28699.17044, X=52622.0227
    N:S  EMPTY (no value, no formula)
[168] J="Scenario 3: Clubfoot cases would go untreated"
    K:M  =K125*K119-K164   <- as written in K168  fmt #,##0
        values: K=28981.47661, L=36452.70642, M=43902.46717
[169] J="Overall" | T="Results after leverage / funging adjustment"
    K:M  =SUMPRODUCT(K167:K168,K137:K138)   <- as written in K169  fmt #,##0
        values: K=26643.32895, L=33367.43577, M=40072.22045
[171] J="Results after leverage / funging adjustment" | T="Total units of value generated by philanthropic spending, after accounting for leverage/funging"
    U:X  =U167   <- as written in U171  fmt #,##0
        values: U=75972.61697, V=30924.2381, W=28699.17044, X=52622.0227
[172] T="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    U:X  =U171/sum(U123)   <- as written in U172  fmt #,##0.00
        values: U=0.07597261697, V=0.0309242381, W=0.02869917044, X=0.0526220227
[173] J="Total units of value generated by philanthropic spending, after accounting for leverage/funging"
    K:M  =K169   <- as written in K173  fmt #,##0
        values: K=26643.32895, L=33367.43577, M=40072.22045
[174] J="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging" | T="Cost-effectiveness in multiples of GiveDirectly cash transfers, after all adjustments (x cash)"
    K:M  =K173/sum(K125)   <- as written in K174  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: K=0.02664332895, L=0.03336743577, M=0.04007222045
    U:X  =U172/U76   <- as written in U174  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: U=22.67839313, V=9.23111585, W=8.566916549, X=15.70806648
    N:S  EMPTY (no value, no formula)
[175] T="% change in cost-effectiveness from leverage and funging"
    U:X  =(U174-U118)/U118   <- as written in U175  fmt 0%
        values: U=0.07366872424, V=0.06457744715, W=0.06340010393, X=0.07088298864
[176] J="Cost-effectiveness in multiples of GiveDirectly cash transfers, after all adjustments (x cash)"
    K:M  =K174/K78   <- as written in K176  fmt #,##0.0
        values: K=7.953232522, L=9.96042859, M=11.96185685
[177] J="% change in cost-effectiveness from leverage and funging" | T="Intuition check: DALYs averted per child treated"
    K:M  =(K176-K120)/K120   <- as written in K177  (pattern 1 of 2 in this row)  fmt 0%
        values: K=0.06214041102, L=0.06569174139, M=0.06805929497
    U:X  =U50/U9   <- as written in U177  (pattern 2 of 2 in this row)  fmt 0
        values: U=4.862174812, V=4.862174812, W=4.862174812, X=4.862174812
    N:S  EMPTY (no value, no formula)
[178] T="Intuition check: Portion of value from averted morbidity"
    U:X  =U52/U74   <- as written in U178  fmt 0%
        values: U=0.8026995047, V=0.8026995047, W=0.8026995047, X=0.8026995047
[179] J="Intuition check: DALYs averted per child treated" | T="Intutition check: Portion of value from increased consumption"
    K:M  =K52/K11   <- as written in K179  (pattern 1 of 2 in this row)  fmt 0
        values: K=4.862174812, L=4.862174812, M=4.862174812
    U:X  =U71/U74   <- as written in U179  (pattern 2 of 2 in this row)  fmt 0%
        values: U=0.1973004953, V=0.1973004953, W=0.1973004953, X=0.1973004953
    N:S  EMPTY (no value, no formula)
[180] J="Intuition check: Portion of value from averted morbidity"
    K:M  =K54/K76   <- as written in K180  fmt 0%
        values: K=0.8026995047, L=0.8026995047, M=0.8026995047
[181] J="Intutition check: Portion of value from increased consumption"
    K:M  =K73/K76   <- as written in K181  fmt 0%
        values: K=0.1973004953, L=0.1973004953, M=0.1973004953
```
