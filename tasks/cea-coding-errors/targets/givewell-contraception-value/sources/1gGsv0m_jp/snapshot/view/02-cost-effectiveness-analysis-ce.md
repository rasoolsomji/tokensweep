# Cost-effectiveness analysis (CE

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Whole 5-year Grant Period" | F="Best guess cost-effectiveness (CE) at scale" [note] | J="Optimistic CE at scale -MiracleFeet targets for cases treated are achieved -Initial correction rates are higher than GiveWell's estimate (per MiracleFeet M&E)" [note] | M="Pessimistic CE at scale -50% of MiracleFeet targets for cases treated are achieved -Higher relapse rates" [note]
[2] B="Philippines" | C="Chad" | D="Cote d'Ivoire" | E="Total - 3 countries" | F="Philippines" | G="Chad" | H="Cote d'Ivoire" | I="3 countries at scale" | J="Philippines" | K="Chad" | L="Cote d'Ivoire" | M="Philippines" | N="Chad" | O="Cote d'Ivoire" | P="Source" | Q="Notes" | R="Two country (Philippines and Cote d'Ivoire)"
[3] A="Grant amount, including overhead costs but excluding enhanced M&E"
    B  ='Children treated by country'!Y6   <- as written in B3  (pattern 1 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=2352110.52
    C  ='Children treated by country'!Y8   <- as written in C3  (pattern 2 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=1300663.968
    D  ='Children treated by country'!Y10   <- as written in D3  (pattern 3 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=1557806.5
    E  ='Children treated by country'!Y15   <- as written in E3  (pattern 4 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=5210580.988
    F  ='Children treated by country'!F6   <- as written in F3  (pattern 5 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=541258.92
    G  ='Children treated by country'!F12   <- as written in G3  (pattern 6 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=301666.292
    H  ='Children treated by country'!F18   <- as written in H3  (pattern 7 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=362545.56
    I  =suM('Children treated by country'!F6,'Children treated by country'!F12,'Children treated by country'!F18)   <- as written in I3  (pattern 8 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: I=1205470.772
    J  ='Children treated by country'!$E$6   <- as written in J3  (pattern 9 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: J=541258.92
    K  ='Children treated by country'!$E$12   <- as written in K3  (pattern 10 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: K=301666.292
    L  ='Children treated by country'!$E$18   <- as written in L3  (pattern 11 of 14 in this row)  fmt "$"#,##0
        values: L=362545.56
    M  ='Children treated by country'!E6   <- as written in M3  (pattern 12 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: M=541258.92
    N  ='Children treated by country'!E12   <- as written in N3  (pattern 13 of 14 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: N=301666.292
    O  ='Children treated by country'!E18   <- as written in O3  (pattern 14 of 14 in this row)  fmt "$"#,##0
        values: O=362545.56
[4] A="Targeted number of infant clubfoot cases treated" | P="See sheet "Children treated by country""
    B  ='Children treated by country'!$G$4   <- as written in B4  (pattern 1 of 11 in this row)  fmt #,##0
        values: B=7402
    C  ='Children treated by country'!$G$10   <- as written in C4  (pattern 2 of 11 in this row)  fmt #,##0
        values: C=2365.8
    D  ='Children treated by country'!$G$16   <- as written in D4  (pattern 3 of 11 in this row)  fmt #,##0
        values: D=3278.95
    E  ='Children treated by country'!$G$22   <- as written in E4  (pattern 4 of 11 in this row)  fmt #,##0
        values: E=13046.75
    F  ='Children treated by country'!$F$4   <- as written in F4  (pattern 5 of 11 in this row)  fmt #,##0
        values: F=1900
    G  ='Children treated by country'!$F$10   <- as written in G4  (pattern 6 of 11 in this row)  fmt #,##0
        values: G=649.9
    H  ='Children treated by country'!$F$16   <- as written in H4  (pattern 7 of 11 in this row)  fmt #,##0
        values: H=882.7
    I  =sum(F4:H4)   <- as written in I4  (pattern 8 of 11 in this row)  fmt #,##0
        values: I=3432.6
    J,M  ='Children treated by country'!$E$4   <- as written in J4  (pattern 9 of 11 in this row)  fmt #,##0
        values: J=1900, M=1900
    K,N  ='Children treated by country'!$E$10   <- as written in K4  (pattern 10 of 11 in this row)  fmt #,##0
        values: K=649.9, N=649.9
    L,O  ='Children treated by country'!$E$16   <- as written in L4  (pattern 11 of 11 in this row)  fmt 0
        values: L=882.7, O=882.7
[5] A="Adjustment for optimism in targets" [note] | P="Subjective guess"
    B:O  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=1, K=1, L=1, M=0.5, N=0.5, O=0.5  fmt 0%
[6] A="Adjusted number of infant clubfoot cases treated" | P="Calculation"
    B:O  =product(B4:B5)   <- as written in B6  fmt #,##0
        values: B=5551.5, C=1774.35, D=2459.2125, E=9785.0625, F=1425, G=487.425, H=662.025, I=2574.45, J=1900, K=649.9, L=882.7, M=950, N=324.95, O=441.35
[7] A="Intuition check: Average cost per infant treated" | P="Calculation"
    B:O  =B3/B6   <- as written in B7  fmt "$"#,##0
        values: B=423.6891867, C=733.0368687, D=633.4574584, E=532.503598, F=379.8308211, G=618.8978653, H=547.6312224, I=468.2440024, J=284.8731158, K=464.173399, L=410.7234168, M=569.7462316, N=928.346798, O=821.4468336
[9] A="Government costs"
[10] A="Government costs as a portion of NGO costs" | P="Assumption" | Q="We assume government costs include the cost of healthcare workers' time and the use of government health facilities."
    B:O  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2  fmt 0%
[11] A="Government costs per infant treated" | P="Calculation"
    B:O  =B7*B10   <- as written in B11  fmt "$"#,##0
        values: B=84.73783734, C=146.6073737, D=126.6914917, E=106.5007196, F=75.96616421, G=123.7795731, H=109.5262445, I=93.64880048, J=56.97462316, K=92.8346798, L=82.14468336, M=113.9492463, N=185.6693596, O=164.2893667
[12] A="Total NGO costs" | P="Calculation"
    B:O  =B3   <- as written in B12  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5, E=5210580.988, F=541258.92, G=301666.292, H=362545.56, I=1205470.772, J=541258.92, K=301666.292, L=362545.56, M=541258.92, N=301666.292, O=362545.56
[13] A="Total Government costs" | P="Calculation"
    B:O  =B11*B6   <- as written in B13  fmt "$"#,##0
        values: B=470422.104, C=260132.7936, D=311561.3, E=1042116.198, F=108251.784, G=60333.2584, H=72509.112, I=241094.1544, J=108251.784, K=60333.2584, L=72509.112, M=108251.784, N=60333.2584, O=72509.112
[14] A="Total costs to treat clubfoot cases" | P="Calculation"
    B:O  =sum(B12:B13)   <- as written in B14  fmt "$"#,##0
        values: B=2822532.624, C=1560796.762, D=1869367.8, E=6252697.186, F=649510.704, G=361999.5504, H=435054.672, I=1446564.926, J=649510.704, K=361999.5504, L=435054.672, M=649510.704, N=361999.5504, O=435054.672
[16] A="Prevalence of bilateral clubfoot among treated cases" [note] | P="A few descriptive studies indicated the prevalence of bilateral clubfoot among clubfoot cases is about 50%. We did not investigate this further." [note]
    B:O  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5  fmt 0%
[17] A="Percent of treated children who would have counterfactually been treated without NGO support" [note] | P="Subjective guess" | Q="Assumes that clubfoot treatment is relatively rare without NGO intervention. MiracleFeet reports that there are some limited options for clubfoot treatment in the Philippines (among families that can afford private hospitals) but no apparent routes to treatment in Cote d’Ivoire and Chad. MiracleFeet proposal." [note]
    B:D,F:H,J:O  entered values: B=0.15, C=0, D=0, F=0.15, G=0, H=0, J=0.05, K=0, L=0, M=0.25, N=0, O=0  fmt 0%
    E,I  =AVERAGE.WEIGHTED(B17:D17,B6:D6)   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  fmt 0%
        values: E=0.08510165367, I=0.08302744275
[18] A="Marginal number of bilateral cases treated as a result of NGO support" | P="Calculation"
    B:O  =B6*B16*(1-B17)   <- as written in B18  fmt #,##0
        values: B=2359.3875, C=887.175, D=1229.60625, E=4476.16875, F=605.625, G=243.7125, H=331.0125, I=1180.35, J=902.5, K=324.95, L=441.35, M=356.25, N=162.475, O=220.675
[19] A="Marginal number of unilateral cases treated as a result of NGO support" | P="Calculation"
    B:O  =B6*(1-B16)*(1-B17)   <- as written in B19  fmt #,##0
        values: B=2359.3875, C=887.175, D=1229.60625, E=4476.16875, F=605.625, G=243.7125, H=331.0125, I=1180.35, J=902.5, K=324.95, L=441.35, M=356.25, N=162.475, O=220.675
[21] A="Counterfactual burden of disability"
[22] A="Bilateral clubfoot disability weight" [note] | P="Assumption" | Q="Based on disability weights in the Global Burden of Disease Study 2019."
    B:O  entered values: B=0.237, C=0.237, D=0.237, E=0.237, F=0.237, G=0.237, H=0.237, I=0.237, J=0.237, K=0.237, L=0.237, M=0.237, N=0.237, O=0.237
[23] A="Unilateral clubfoot disability weight as percent of bilateral" | P="Assumption" | Q="We use a value greater than 50% to account for potential non-linearities in "disfigurement." This is based on our intuition that mobility impairment might be substantially lower with unilateral clubfoot but that burden due to “disfigurement” might be similar across the conditions."
    B:O  entered values: B=0.75, C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75  fmt 0%
[24] A="Unilateral clubfoot disability weight" | P="Calculation"
    B:O  =B23*B22   <- as written in B24  fmt 0.000
        values: B=0.17775, C=0.17775, D=0.17775, E=0.17775, F=0.17775, G=0.17775, H=0.17775, I=0.17775, J=0.17775, K=0.17775, L=0.17775, M=0.17775, N=0.17775, O=0.17775
[25] A="Intuition check: Disability weight of severe osteoarthritis of the hip" [note] | P="Global Burden of Disease Study 2019"
    B:O  entered values: B=0.165, C=0.165, D=0.165, E=0.165, F=0.165, G=0.165, H=0.165, I=0.165, J=0.165, K=0.165, L=0.165, M=0.165, N=0.165, O=0.165
[26] A="Life expectancy at birth, low SDI countries, 2019" [note] | P="Institute for Health Metrics and Evaluation, "GBD Compare."" | Q="We're assuming that clubfoot patients have normal life expectancy, but we have not investigated this assumption."
    B:O  entered values: B=66, C=66, D=66, E=66, F=66, G=66, H=66, I=66, J=66, K=66, L=66, M=66, N=66, O=66
[27] A="Expected years of clubfoot disability averted per successful treatment" | P="Calculation" | Q="Assumes clubfoot treatment begins soon after birth and takes roughly 4 years to complete." [note]
    B:O  =B26-4   <- as written in B27
        values: B=62, C=62, D=62, E=62, F=62, G=62, H=62, I=62, J=62, K=62, L=62, M=62, N=62, O=62
[29] A="Adjustments for partial efficacy and relapse"
[30] A=""Initial correction" rates in programmatic settings" [note] | P="Assumption" | Q="In a shallow literature review, we identified four systematic reviews that reported initial correction rates around or higher than 90%. We guess that we would see worse outcomes in programmatic settings compared to those in the literature. We use initial correction data provided by MiracleFeet on its Philippines and global programs to determine our assumptions here (see "Initial correction" tab)." [note]
    B:D,F:H  ='Initial Correction'!$B$14   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.7804166667, C=0.7804166667, D=0.7804166667, F=0.7804166667, G=0.7804166667, H=0.7804166667
    J:L  ='Initial Correction'!$B$12   <- as written in J30  (pattern 2 of 3 in this row)  fmt 0%
        values: J=0.86375, K=0.86375, L=0.86375
    M:O  ='Initial Correction'!$B$11   <- as written in M30  (pattern 3 of 3 in this row)  fmt 0%
        values: M=0.73875, N=0.73875, O=0.73875
    E,I  EMPTY (no value, no formula)
[31] A="Percent of treated patients experiencing relapse" | P="Assumption" | Q="A 2021 systematic review of long-term outcomes following Ponseti treatment found that 47% of patients experienced relapse." [note]
    B:D,F:H,J:O  entered values: B=0.47, C=0.47, D=0.47, F=0.47, G=0.47, H=0.47, J=0.47, K=0.47, L=0.47, M=0.55, N=0.55, O=0.55  fmt 0%
    E,I  EMPTY (no value, no formula)
[32] A="Years after completion of treatment at which patients experience relapse" | P="Subjective guess" | Q="This is roughly based on the midpoint of the length of follow-up period in Rastogi and Agarwal 2021." [note]
    B:D,F:H,J:O  =14.5/2   <- as written in B32
        values: B=7.25, C=7.25, D=7.25, F=7.25, G=7.25, H=7.25, J=7.25, K=7.25, L=7.25, M=7.25, N=7.25, O=7.25
    E,I  EMPTY (no value, no formula)
[33] A="Years lived post-relapse" | P="Calculation"
    B:D,F:H,J:O  =B27-B32   <- as written in B33  fmt 0
        values: B=54.75, C=54.75, D=54.75, F=54.75, G=54.75, H=54.75, J=54.75, K=54.75, L=54.75, M=54.75, N=54.75, O=54.75
    E,I  EMPTY (no value, no formula)
[34] A="Percent of disability-adjusted life years (DALYs) averted for relapsed foot without further intervention" | P="Subjective guess" | Q="This is roughly based on the intuition that treated feet are a bit better off even with relapse than they would be with no treatment."
    B:D,F:H,J:O  entered values: B=0.05, C=0.05, D=0.05, F=0.05, G=0.05, H=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05  fmt 0%
    E,I  EMPTY (no value, no formula)
[36] A="Disability-adjusted life years (DALYs) averted"
[37] A="DALYs averted by treating one bilateral case of clubfoot, without relapse" | P="Calculation"
    B:D,F:H,J:O  =B27*B22*B30   <- as written in B37  fmt 0.0
        values: B=11.4674425, C=11.4674425, D=11.4674425, F=11.4674425, G=11.4674425, H=11.4674425, J=12.6919425, K=12.6919425, L=12.6919425, M=10.8551925, N=10.8551925, O=10.8551925
    E,I  EMPTY (no value, no formula)
[38] A="DALYs averted by treating one unilateral case of clubfoot, without relapse" | P="Calculation"
    B:D,F:H,J:O  =B27*B24*B30   <- as written in B38  fmt 0.0
        values: B=8.600581875, C=8.600581875, D=8.600581875, F=8.600581875, G=8.600581875, H=8.600581875, J=9.518956875, K=9.518956875, L=9.518956875, M=8.141394375, N=8.141394375, O=8.141394375
    E,I  EMPTY (no value, no formula)
[39] A="DALYs averted by treating one bilateral case of clubfoot, with relapse" | P="Calculation"
    B:D,F:H,J:O  =B22*B30*(B32+B34*B33)   <- as written in B39  fmt 0.0
        values: B=1.847275516, C=1.847275516, D=1.847275516, F=1.847275516, G=1.847275516, H=1.847275516, J=2.044528641, K=2.044528641, L=2.044528641, M=1.748648953, N=1.748648953, O=1.748648953
    E,I  EMPTY (no value, no formula)
[40] A="DALYs averted by treating one unilateral case of clubfoot, with relapse" | P="Calculation"
    B:D,F:H,J:O  =B24*B30*(B32+B33*B34)   <- as written in B40  fmt 0.0
        values: B=1.385456637, C=1.385456637, D=1.385456637, F=1.385456637, G=1.385456637, H=1.385456637, J=1.53339648, K=1.53339648, L=1.53339648, M=1.311486715, N=1.311486715, O=1.311486715
    E,I  EMPTY (no value, no formula)
[42] A="Total DALYs averted by treating bilateral cases without relapse" | P="Calculation"
    B:D,F:H,J:O  =B37*B18*(1-B$31)   <- as written in B42  fmt #,##0
        values: B=14339.75446, C=5392.022999, D=7473.232654, F=3680.834028, G=1481.222313, H=2011.80941, J=6070.873396, K=2185.850759, L=2968.842076, M=1740.223048, N=793.6638306, O=1077.961322
    E,I  EMPTY (no value, no formula)
[43] A="Total DALYs averted by treating unilateral cases without relapse" | P="Calculation"
    B:D,F:H,J:O  =B38*B19*(1-B$31)   <- as written in B43  fmt #,##0
        values: B=10754.81585, C=4044.017249, D=5604.92449, F=2760.625521, G=1110.916734, H=1508.857057, J=4553.155047, K=1639.388069, L=2226.631557, M=1305.167286, N=595.247873, O=808.4709917
    E,I  EMPTY (no value, no formula)
[44] A="Total DALYs averted by treating bilateral cases with relapse" | P="Calculation"
    B:D,F:H,J:O  =B39*B18*B$31   <- as written in B44  fmt #,##0
        values: B=2048.466217, C=770.2626281, D=1067.568114, F=525.8154301, G=211.595943, H=287.3915047, J=867.2379361, K=312.2537034, L=424.1057763, M=342.6259043, N=156.2614563, O=212.2357093
    E,I  EMPTY (no value, no formula)
[45] A="Total DALYs averted by treating unilateral cases with relapse" | P="Calculation"
    B:D,F:H,J:O  =B40*B19*B$31   <- as written in B45  fmt #,##0
        values: B=1536.349663, C=577.6969711, D=800.6760856, F=394.3615725, G=158.6969573, H=215.5436285, J=650.4284521, K=234.1902776, L=318.0793322, M=256.9694282, N=117.1960922, O=159.1767819
    E,I  EMPTY (no value, no formula)
[47] A="Total DALYs averted with grant" | P="Calculation"
    B:D,F:H,J:O  =SUM(B42:B45)   <- as written in B47  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=28679.38619, C=10783.99985, D=14946.40134, F=7361.636552, G=2962.431947, H=4023.6016, J=12141.69483, K=4371.68281, L=5937.658741, M=3644.985666, N=1662.369252, O=2257.844805
    E,I  =SUM(B47:D47)   <- as written in E47  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=54409.78738, I=14347.6701
[48] A="Value of averting one year of life lived with disease/disability (YLD)" | P="GiveWell 2020 moral weights"
    B:O  entered values: B=2.3, C=2.3, D=2.3, E=2.3, F=2.3, G=2.3, H=2.3, I=2.3, J=2.3, K=2.3, L=2.3, M=2.3, N=2.3, O=2.3
[49] A="Total units of value from DALYs averted with grant" | P="Calculation"
    B:D,F:H,J:O  =B47*B48   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=65962.58823, C=24803.19965, D=34376.72309, F=16931.76407, G=6813.593479, H=9254.28368, J=27925.89811, K=10054.87046, L=13656.6151, M=8383.467031, N=3823.44928, O=5193.043052
    E,I  =SUM(B49:D49)   <- as written in E49  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=125142.511, I=32999.64123
[50] A="Income effects from treatment" [note]
[51] A="Increase in adult income from treating bilateral clubfoot case without relapse" | P="Guess" | Q="Physical disability is associated with poverty in low- and middle-income countries (LMICs) but we are uncertain of the magnitude of the expected effects." [note]
    B:D,F:H,J:O  entered values: B=0.25, C=0.25, D=0.25, F=0.25, G=0.25, H=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25  fmt 0%
    E,I  EMPTY (no value, no formula)
[52] A="Increase in adult income from treating unilateral clubfoot case without relapse" | P="Guess" | Q="Physical disability is associated with poverty in low- and middle-income countries (LMICs). We assume income effects from treatment of unilateral cases are smaller than those of bilateral, but we are highly uncertain about the magnitude of effects." [note]
    B:D,F:H,J:O  entered values: B=0.15, C=0.15, D=0.15, F=0.15, G=0.15, H=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15  fmt 0%
    E,I  EMPTY (no value, no formula)
[53] A="Treatment effect of treating bilateral case on ln(income)" | P="Calculation"
    B:D,F:H,J:O  =ln(1+B51)-ln(1)   <- as written in B53  fmt #,##0.000
        values: B=0.2231435513, C=0.2231435513, D=0.2231435513, F=0.2231435513, G=0.2231435513, H=0.2231435513, J=0.2231435513, K=0.2231435513, L=0.2231435513, M=0.2231435513, N=0.2231435513, O=0.2231435513
    E,I  EMPTY (no value, no formula)
[54] A="Treatment effect of treating unilateral case on ln(income)" | P="Calculation"
    B:D,F:H,J:O  =ln(1+B52)-ln(1)   <- as written in B54  fmt #,##0.000
        values: B=0.1397619424, C=0.1397619424, D=0.1397619424, F=0.1397619424, G=0.1397619424, H=0.1397619424, J=0.1397619424, K=0.1397619424, L=0.1397619424, M=0.1397619424, N=0.1397619424, O=0.1397619424
    E,I  EMPTY (no value, no formula)
[55] A="Discount rate" | P="Top charities cost-effectiveness analysis"
    B:D,F:H,J:O  entered values: B=0.04, C=0.04, D=0.04, F=0.04, G=0.04, H=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04  fmt 0%
    E,I  EMPTY (no value, no formula)
[56] A="Average number of years between treatment and the beginning of long-term benefits" [note] | P="Assumption"
    B:D,F:H,J:O  =16-1   <- as written in B56  fmt #,##0
        values: B=15, C=15, D=15, F=15, G=15, H=15, J=15, K=15, L=15, M=15, N=15, O=15
    E,I  EMPTY (no value, no formula)
[57] A="Benefit on one year's income for bilateral treatment (discounted back because of delay between treatment and working for income)" | P="Calculation"
    B:D,F:H,J:O  =B53/(1+B55)^B56   <- as written in B57  fmt 0.000
        values: B=0.1239036931, C=0.1239036931, D=0.1239036931, F=0.1239036931, G=0.1239036931, H=0.1239036931, J=0.1239036931, K=0.1239036931, L=0.1239036931, M=0.1239036931, N=0.1239036931, O=0.1239036931
    E,I  EMPTY (no value, no formula)
[58] A="Benefit on one year's income for unilateral treatment (discounted back because of delay between treatment and working for income)" | P="Calculation"
    B:D,F:H,J:O  =B54/(1+B55)^B56   <- as written in B58  fmt 0.000
        values: B=0.07760484543, C=0.07760484543, D=0.07760484543, F=0.07760484543, G=0.07760484543, H=0.07760484543, J=0.07760484543, K=0.07760484543, L=0.07760484543, M=0.07760484543, N=0.07760484543, O=0.07760484543
    E,I  EMPTY (no value, no formula)
[59] A="Duration of long-term income benefits of treatment (in years)" [note] | P="Calculation"
    B:D,F:H,J:O  =B26-16   <- as written in B59  fmt #,##0
        values: B=50, C=50, D=50, F=50, G=50, H=50, J=50, K=50, L=50, M=50, N=50, O=50
    E,I  EMPTY (no value, no formula)
[61] A="Present value of lifetime benefits from bilateral treatment (in terms of increases in ln(income))" | P="Calculation"
    B:D,F:H,J:O  =pv(B55,B59,-B57,,1)   <- as written in B61  fmt 0.000
        values: B=2.768190889, C=2.768190889, D=2.768190889, F=2.768190889, G=2.768190889, H=2.768190889, J=2.768190889, K=2.768190889, L=2.768190889, M=2.768190889, N=2.768190889, O=2.768190889
    E,I  EMPTY (no value, no formula)
[62] A="Present value of lifetime benefits from unilateral treatment (in terms of increases in ln(income))" | P="Calculation"
    B:D,F:H,J:O  =pv(B55,B59,-B58,,1)   <- as written in B62  fmt 0.00
        values: B=1.733806481, C=1.733806481, D=1.733806481, F=1.733806481, G=1.733806481, H=1.733806481, J=1.733806481, K=1.733806481, L=1.733806481, M=1.733806481, N=1.733806481, O=1.733806481
    E,I  EMPTY (no value, no formula)
[63] A="Multiplier for resource sharing within households" [note] | P="Top charities cost-effectiveness anaylsis, "Deworm the World" sheet"
    B:D,F:H,J:O  entered values: B=2, C=2, D=2, F=2, G=2, H=2, J=2, K=2, L=2, M=2, N=2, O=2  fmt #,##0
    E,I  EMPTY (no value, no formula)
[64] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | P="Top charities cost-effectiveness analysis"
    B:D,F:H,J:O  entered values: B=1.44, C=1.44, D=1.44, F=1.44, G=1.44, H=1.44, J=1.44, K=1.44, L=1.44, M=1.44, N=1.44, O=1.44
    E,I  EMPTY (no value, no formula)
[66] A="Units of value from increased consumption from treating bilateral cases without relapse" | P="Calculation"
    B:D,F:H,J:O  =B64*B63*B61*B18*(1-B31)   <- as written in B66  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=9969.277076, C=3748.63959, D=5195.537147, F=2558.987631, G=1029.774651, H=1398.649153, J=3813.393332, K=1373.032868, L=1864.865537, M=1278.073734, N=582.8913119, O=791.6881997
    E,I  =SUM(B66:D66)   <- as written in E66  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=18913.45381, I=4987.411435
[67] A="Units of value from increased consumption from treating unilateral cases without relapse" | P="Calculation"
    B:D,F:H,J:O  =B64*B63*B62*B19*(1-B31)   <- as written in B67  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6244.077053, C=2347.892857, D=3254.13107, F=1602.77579, G=644.9807964, H=876.0186936, J=2388.450197, K=859.9743952, L=1168.024925, M=800.4984524, N=365.0834696, O=495.8596379
    E,I  =SUM(B67:D67)   <- as written in E67  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=11846.10098, I=3123.77528
[68] A="Total units of value from increased consumption from treating clubfoot cases without relapse" | P="Calculation"
    B:O  =sum(B66:B67)   <- as written in B68  fmt #,##0
        values: B=16213.35413, C=6096.532447, D=8449.668217, E=30759.55479, F=4161.763421, G=1674.755447, H=2274.667846, I=8111.186715, J=6201.84353, K=2233.007263, L=3032.890462, M=2078.572186, N=947.9747815, O=1287.547838
[70] A="Initial cost-effectiveness estimate"
[71] A="Total units of value generated from clubfoot treatment funded by grant" | P="Calculation"
    B:O  =sum(B49,B68)   <- as written in B71  fmt #,##0
        values: B=82175.94236, C=30899.7321, D=42826.39131, E=155902.0658, F=21093.52749, G=8488.348926, H=11528.95153, I=41110.82794, J=34127.74164, K=12287.87773, L=16689.50557, M=10462.03922, N=4771.424061, O=6480.590889
[72] A="Units of value generated per dollar spent" | P="Calculation"
    B:O  =B71/B14   <- as written in B72  fmt #,##0.000
        values: B=0.02911425776, C=0.01979740915, D=0.02290955868, E=0.02493357045, F=0.03247602751, G=0.02344850682, H=0.02650000625, I=0.02841962168, J=0.05254377092, K=0.03394445576, L=0.03836185804, M=0.01610757013, N=0.01318074582, O=0.01489603792
[73] A="Units of value generated per dollar spent by GiveDirectly's cash transfer program" | P="Top charities cost-effectiveness analysis"
    B:O  entered values: B=0.00335, C=0.00335, D=0.00335, E=0.00335, F=0.00335, G=0.00335, H=0.00335, I=0.00335, J=0.00335, K=0.00335, L=0.00335, M=0.00335, N=0.00335, O=0.00335  fmt 0.00000
[74] A="Cost-effectiveness in multiples of GiveDirectly's cash transfers (x cash)" | P="Calculation"
    B:O  =B72/B73   <- as written in B74  fmt 0
        values: B=8.690823213, C=5.909674374, D=6.838674233, E=7.44285685, F=9.69433657, G=6.999554274, H=7.910449626, I=8.483469158, J=15.68470774, K=10.13267336, L=11.45130091, M=4.808229891, N=3.934550992, O=4.446578482
[76] A="Supplemental charity-level adjustments"
[78] A="Risk of wastage"
[79] A="Ineffective training" [note] | P="Subjective guess"
    B:O  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02  fmt 0%
[80] A="Travel subsidies don't reach recipients or are taken back from them inappropriately" [note] | P="Subjective guess"
    B:O  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02  fmt 0%
[81] A="Total adjustment for risk of wastage"
    B:O  =SUM(B79:B80)   <- as written in B81  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04
[83] A="Quality of monitoring and evaluation"
[84] A="Misappropriation without monitoring results" [note] | P="Subjective guess"
    B:O  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02  fmt 0%
[85] A="False monitoring results" [note] | P="Subjective guess"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[86] A="Total adjustment for quality of monitoring and evaluation"
    B:O  =sum(B83:B85)   <- as written in B86  fmt 0%
        values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02
[88] A="Confidence in funds being used for intended purpose" [note]
[89] A="Change of priorities" [note] | P="Subjective guess"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[90] A="Non-funding bottlenecks" [note] | P="Subjective guess"
    B:O  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
[91] A="Total adjustment for confidence in funds being used for intended purpose"
    B:O  =sum(B89:B90)   <- as written in B91  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0
[93] A="Total supplemental charity-level adjustment factor" | P="Calculation"
    B:O  =1-sum(B81,B86,B91)   <- as written in B93  fmt 0%
        values: B=0.94, C=0.94, D=0.94, E=0.94, F=0.94, G=0.94, H=0.94, I=0.94, J=0.94, K=0.94, L=0.94, M=0.94, N=0.94, O=0.94
[95] A="Results after supplemental charity-level adjustments"
[97] A="Total units of value generated from clubfoot treatment funded by grant" | P="Calculation"
    B:D,F:H,J:O  =B71*B93   <- as written in B97  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=77245.38582, C=29045.74817, D=40256.80783, F=19827.91584, G=7979.047991, H=10837.21443, J=32080.07714, K=11550.60506, L=15688.13523, M=9834.316864, N=4485.138618, O=6091.755436
    E,I  =SUM(B97:D97)   <- as written in E97  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=146547.9418, I=38644.17827
[98] A="Units of value generated per dollar spent" | P="Calculation"
    B:O  =B97/B14   <- as written in B98  fmt #,##0.00
        values: B=0.0273674023, C=0.01860956461, D=0.02153498516, E=0.02343755622, F=0.03052746586, G=0.02204159641, H=0.02491000587, I=0.02671444438, J=0.04939114467, K=0.03190778842, L=0.03606014656, M=0.01514111593, N=0.01238990107, O=0.01400227564
[99] A="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental charity-level adjustments (x cash)" | P="Calculation"
    B:O  =B98/B73   <- as written in B99  fmt 0.0
        values: B=8.16937382, C=5.555093912, D=6.428353779, E=6.996285439, F=9.112676375, G=6.579581018, H=7.435822649, I=7.974461008, J=14.74362527, K=9.524712961, L=10.76422285, M=4.519736097, N=3.698477932, O=4.179783773
[101] A="Supplemental intervention-level adjustments — Clubfoot treatment"
[102] A="Outcomes included in our core model (above)"
[103] A="Morbidity averted"
[104] A="Developmental effects"
[106] A="Supplemental intervention-level adjustments"
[107] A="Treatment of walking age children" [note] | P="See "Treatment of neglected cases" sheet"
    B:E  ='Treatment of neglected cases'!$B$8   <- as written in B107  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09346388947, C=0.09346388947, D=0.09346388947, E=0.09346388947
    F:O  ='Treatment of neglected cases'!$B$17   <- as written in F107  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.0343529686, G=0.0343529686, H=0.0343529686, I=0.0343529686, J=0.0343529686, K=0.0343529686, L=0.0343529686, M=0.0343529686, N=0.0343529686, O=0.0343529686
[108] A="Risk of skin sores from casting or infections following surgery" [note] | P="Subjective guess"
    B:O  entered values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03  fmt 0%
[109] A="Total supplemental intervention-level adjustment factor" | P="Calculation"
    B:O  =1+sum(B106:B108)   <- as written in B109  fmt 0%
        values: B=1.063463889, C=1.063463889, D=1.063463889, E=1.063463889, F=1.004352969, G=1.004352969, H=1.004352969, I=1.004352969, J=1.004352969, K=1.004352969, L=1.004352969, M=1.004352969, N=1.004352969, O=1.004352969
[111] A="Results after supplemental intervention-level adjustments"
[113] A="Total units of value generated from clubfoot treatment funded by grant" | P="Calculation"
    B:D,F:H,J:O  =B97*B109   <- as written in B113  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=82147.67844, C=30889.10432, D=42811.66143, F=19914.22614, G=8013.780536, H=10884.38849, J=32219.72071, K=11600.88448, L=15756.42519, M=9877.125337, N=4504.662285, O=6118.272656
    E,I  =SUM(B113:D113)   <- as written in E113  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=155848.4442, I=38812.39516
[114] A="Units of value generated per dollar spent" | P="Calculation"
    B:O  =B113/B14   <- as written in B114  fmt #,##0.00
        values: B=0.02910424409, C=0.01979059996, D=0.02290167908, E=0.0249249947, F=0.03066035096, G=0.02213754279, H=0.02501843835, I=0.02683073152, J=0.04960614277, K=0.03204668202, L=0.03621711524, M=0.01520702473, N=0.01244383392, O=0.01406322711
[115] A="Cost-effectiveness in multiples of GiveDirectly cash transfers, after supplemental intervention-level adjustments (x cash)" | P="Calculation"
    B:O  =B114/B73   <- as written in B115  fmt #,##0.0
        values: B=8.687834057, C=5.907641778, D=6.836322113, E=7.440296925, F=9.152343569, G=6.608221727, H=7.468190551, I=8.009173587, J=14.80780381, K=9.566173737, L=10.81107918, M=4.539410367, N=3.71457729, O=4.197978241
[117] A="Leverage/Funging adjustment" [note]
[119] A="Total expenditure attributable to different actors:"
[120] A="NGO"
    B:O  =B12   <- as written in B120  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5, E=5210580.988, F=541258.92, G=301666.292, H=362545.56, I=1205470.772, J=541258.92, K=301666.292, L=362545.56, M=541258.92, N=301666.292, O=362545.56
[121] A="Government costs"
    B:O  =B13   <- as written in B121  fmt "$"#,##0
        values: B=470422.104, C=260132.7936, D=311561.3, E=1042116.198, F=108251.784, G=60333.2584, H=72509.112, I=241094.1544, J=108251.784, K=60333.2584, L=72509.112, M=108251.784, N=60333.2584, O=72509.112
[122] A="Total expenditure"
    B:O  =sum(B120:B121)   <- as written in B122  fmt "$"#,##0
        values: B=2822532.624, C=1560796.762, D=1869367.8, E=6252697.186, F=649510.704, G=361999.5504, H=435054.672, I=1446564.926, J=649510.704, K=361999.5504, L=435054.672, M=649510.704, N=361999.5504, O=435054.672
[124] A="Upstream / downstream expenditure"
[125] A="Expenditure causally upstream of our donation" [note]
    B:D,F:H,J:O  =B120   <- as written in B125  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5, F=541258.92, G=301666.292, H=362545.56, J=541258.92, K=301666.292, L=362545.56, M=541258.92, N=301666.292, O=362545.56
    E,I  EMPTY (no value, no formula)
[126] A="Expenditure causally downstream of our donation" [note]
    B:D,F:H,J:O  =B121   <- as written in B126  fmt "$"#,##0
        values: B=470422.104, C=260132.7936, D=311561.3, F=108251.784, G=60333.2584, H=72509.112, J=108251.784, K=60333.2584, L=72509.112, M=108251.784, N=60333.2584, O=72509.112
    E,I  EMPTY (no value, no formula)
[128] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[129] A="Units of value per government health dollar spent" | P="Top charities cost-effectiveness analysis"
    B:D,F:H,J:O  =0.0056   <- as written in B129  fmt 0.000
        values: B=0.0056, C=0.0056, D=0.0056, F=0.0056, G=0.0056, H=0.0056, J=0.0056, K=0.0056, L=0.0056, M=0.0056, N=0.0056, O=0.0056
    E,I  EMPTY (no value, no formula)
[130] A="Units of value per NGO dollar spent on overall portfolio of clubfoot treatment"
    B:D,F:H,J:O  =B73*'Intraorg funging - Whole portfo'!$C$5   <- as written in B130  fmt 0.000
        values: B=0.02430564239, C=0.02430564239, D=0.02430564239, F=0.02430564239, G=0.02430564239, H=0.02430564239, J=0.02430564239, K=0.02430564239, L=0.02430564239, M=0.02430564239, N=0.02430564239, O=0.02430564239
    E,I  EMPTY (no value, no formula)
[132] A="Probability of scenarios in absence of philanthropic spending"
[133] A="Scenario 1: Government costs would replace philanthropic costs" | P="Subjective guess" | Q="We think it is unlikely in any of these countries that government costs would replace philanthropic costs in the absence of philanthropic spending (though we think it is slightly more likely in the Philippines where are a MiracleFeet program currently exists)."
    B:D,F:H,J:O  entered values: B=0.1, C=0.05, D=0.05, F=0.1, G=0.05, H=0.05, J=0.1, K=0.05, L=0.05, M=0.1, N=0.05, O=0.05  fmt 0%
    E,I  EMPTY (no value, no formula)
[134] A="Scenario 2: NGO would fund country program from unrestricted funds" | P="Subjective guess" | Q="MiracleFeet has told us that without GiveWell support, it would maintain the Philippines program at its current lower level of funding"
    B:D,F:H,J:O  entered values: B=0.9, C=0.15, D=0.15, F=0.9, G=0.15, H=0.15, J=0.9, K=0.15, L=0.15, M=0.9, N=0.15, O=0.15  fmt 0%
    E,I  EMPTY (no value, no formula)
[135] A="Scenario 3: Clubfoot cases would go untreated"
    B:D,F:H,J:O  =1-sum(B133:B134)   <- as written in B135  fmt 0%
        values: B=0, C=0.8, D=0.8, F=0, G=0.8, H=0.8, J=0, K=0.8, L=0.8, M=0, N=0.8, O=0.8
    E,I  EMPTY (no value, no formula)
[137] A="What fraction of the clubfoot treatment program would still happen in absence of philanthropic spending?"
[138] A="Scenario 1: Government costs would replace philanthropic costs"
    B:D,F:H,J:O  =1   <- as written in B138  fmt 0%
        values: B=1, C=1, D=1, F=1, G=1, H=1, J=1, K=1, L=1, M=1, N=1, O=1
    E,I  EMPTY (no value, no formula)
[139] A="Scenario 2: NGO would fund country program from unrestricted funds" | P="Subjective guess." | Q="Based on conversations with MiracleFeet, we assume that the clubfoot treatment program in the Philippines would be maintained at its FY2023 level absent this grant (thus the grant-funded expansion of the program would not occur in the counterfactual). Since the funding for the Chad and Cote d'Ivoire programs would be used to establish new programs rather than to expand current programs, we assume …"
    B,F,J,M  ='Intraorg funging adjustment - P'!$H$5   <- as written in B139  fmt 0%
        values: B=0.5369921988, F=0.5369921988, J=0.5369921988, M=0.5369921988
    C:D,G:H,K:L,N:O  entered values: C=0.8, D=0.8, G=0.8, H=0.8, K=0.8, L=0.8, N=0.8, O=0.8  fmt 0%
    E,I  EMPTY (no value, no formula)
[140] A="Scenario 3: Clubfoot cases would go untreated"
    B:D,F:H,J:O  entered values: B=0, C=0, D=0, F=0, G=0, H=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt 0%
    E,I  EMPTY (no value, no formula)
[142] A="Expected change in amount of funding spent on treating clubfoot in the specified countries by non-philanthropic actors in absence of philanthropic spending (USD)"
[143] A="Scenario 1: Government costs would replace philanthropic costs"
[144] A="In-kind government contributions"
    B:D,F:H,J:O  =sum(B120)   <- as written in B144  fmt "$"#,##0
        values: B=2352110.52, C=1300663.968, D=1557806.5, F=541258.92, G=301666.292, H=362545.56, J=541258.92, K=301666.292, L=362545.56, M=541258.92, N=301666.292, O=362545.56
    E,I  EMPTY (no value, no formula)
[145] A="NGO unrestricted funding"
    B:D,F:H,J:O  entered values: B=0, C=0, D=0, F=0, G=0, H=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt #,##0
    E,I  EMPTY (no value, no formula)
[146] A="Scenario 2: NGO would fund country program from unrestricted funds"
[147] A="In-kind government contributions"
    B:D,F:H,J:O  =(1-B139)*-B126   <- as written in B147  fmt "$"#,##0
        values: B=-217809.104, C=-52026.55872, D=-62312.26, F=-50121.42048, G=-12066.65168, H=-14501.8224, J=-50121.42048, K=-12066.65168, L=-14501.8224, M=-50121.42048, N=-12066.65168, O=-14501.8224
    E,I  EMPTY (no value, no formula)
[148] A="NGO unrestricted funding"
    B:D,F:H,J:O  =B139*B120   <- as written in B148  fmt "$"#,##0
        values: B=1263065, C=1040531.174, D=1246245.2, F=290651.8176, G=241333.0336, H=290036.448, J=290651.8176, K=241333.0336, L=290036.448, M=290651.8176, N=241333.0336, O=290036.448
    E,I  EMPTY (no value, no formula)
[149] A="Scenario 3: Clubfoot cases would go untreated"
[150] A="In-kind government contributions"
    B:D,F:H,J:O  =-B121   <- as written in B150  fmt "$"#,##0
        values: B=-470422.104, C=-260132.7936, D=-311561.3, F=-108251.784, G=-60333.2584, H=-72509.112, J=-108251.784, K=-60333.2584, L=-72509.112, M=-108251.784, N=-60333.2584, O=-72509.112
    E,I  EMPTY (no value, no formula)
[151] A="NGO unrestricted funding"
    B:D,F:H,J:O  entered values: B=0, C=0, D=0, F=0, G=0, H=0, J=0, K=0, L=0, M=0, N=0, O=0  fmt #,##0
    E,I  EMPTY (no value, no formula)
[153] A="Units of value generated by changes in amount of funding spent on specified country clubfoot treatment by non-philanthropic actors in absence of philanthropic spending"
[154] A="Scenario 1: Government costs would replace philanthropic costs"
[155] A="In-kind government contributions"
    B:D,F:H,J:O  =B144*B114   <- as written in B155  fmt #,##0
        values: B=68456.3987, C=25740.92027, D=35676.38453, F=16595.18845, G=6678.150447, H=9070.323741, J=26849.76726, K=9667.403736, L=13130.35433, M=8230.937781, N=3753.885238, O=5098.560547
    E,I  EMPTY (no value, no formula)
[156] A="NGO unrestricted funding"
    B:D,F:H,J:O  =B145*B114   <- as written in B156  fmt #,##0
        values: B=0, C=0, D=0, F=0, G=0, H=0, J=0, K=0, L=0, M=0, N=0, O=0
    E,I  EMPTY (no value, no formula)
[157] A="Scenario 2: NGO would fund country program from unrestricted funds"
[158] A="In-kind government contributions"
    B:D,F:H,J:O  =B147*B114   <- as written in B158  fmt #,##0
        values: B=-6339.169328, C=-1029.636811, D=-1427.055381, F=-1536.740343, G=-267.1260179, H=-362.8129496, J=-2486.33034, K=-386.6961494, L=-525.2141731, M=-762.1976807, N=-150.1554095, O=-203.9424219
    E,I  EMPTY (no value, no formula)
[159] A="NGO unrestricted funding" [note]
    B:D,F:H,J:O  =B148*B114*'Intraorg funging adjustment - P'!$B$11   <- as written in B159  fmt #,##0
        values: B=26096.08219, C=14618.65251, D=20261.15084, F=6326.207774, G=3792.621235, H=5151.172125, J=10235.32857, K=5490.262758, L=7456.924045, M=3137.693961, N=2131.887411, O=2895.548573
    E,I  EMPTY (no value, no formula)
[160] A="Scenario 3: Clubfoot cases would go untreated"
[161] A="In-kind government contributions"
    B:D,F:H,J:O  =B150*B114   <- as written in B161  fmt #,##0
        values: B=-13691.27974, C=-5148.184054, D=-7135.276905, F=-3319.037689, G=-1335.630089, H=-1814.064748, J=-5369.953452, K=-1933.480747, L=-2626.070865, M=-1646.187556, N=-750.7770475, O=-1019.712109
    E,I  EMPTY (no value, no formula)
[162] A="NGO unrestricted funding"
    B:D,F:H,J:O  =B151*B114   <- as written in B162  fmt #,##0
        values: B=0, C=0, D=0, F=0, G=0, H=0, J=0, K=0, L=0, M=0, N=0, O=0
    E,I  EMPTY (no value, no formula)
[164] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[165] A="Scenario 1: Government costs would replace philanthropic costs"
[166] A="In-kind government contributions"
    B:D,F:H,J:O  =-B144*B129   <- as written in B166  fmt #,##0
        values: B=-13171.81891, C=-7283.718221, D=-8723.7164, F=-3031.049952, G=-1689.331235, H=-2030.255136, J=-3031.049952, K=-1689.331235, L=-2030.255136, M=-3031.049952, N=-1689.331235, O=-2030.255136
    E,I  EMPTY (no value, no formula)
[167] A="NGO unrestricted funding"
    B:D,F:H,J:O  =B145*B130   <- as written in B167  fmt #,##0
        values: B=0, C=0, D=0, F=0, G=0, H=0, J=0, K=0, L=0, M=0, N=0, O=0
    E,I  EMPTY (no value, no formula)
[168] A="Scenario 2: NGO would fund country program from unrestricted funds"
[169] A="In-kind government contributions"
    B:D,F:H,J:O  =-B147*B129   <- as written in B169  fmt #,##0
        values: B=1219.730982, C=291.3487288, D=348.948656, F=280.6799547, G=67.57324941, H=81.21020544, J=280.6799547, K=67.57324941, L=81.21020544, M=280.6799547, N=67.57324941, O=81.21020544
    E,I  EMPTY (no value, no formula)
[170] A="NGO unrestricted funding"
    B:D,F:H,J:O  =-B148*B130   <- as written in B170  fmt #,##0
        values: B=-30699.6062, C=-25290.77862, D=-30290.79016, F=-7064.479137, G=-5865.754411, H=-7049.522185, J=-7064.479137, K=-5865.754411, L=-7049.522185, M=-7064.479137, N=-5865.754411, O=-7049.522185
    E,I  EMPTY (no value, no formula)
[171] A="Scenario 3: Clubfoot cases would go untreated"
[172] A="In-kind government contributions"
    B:D,F:H,J:O  =-B150*B129   <- as written in B172  fmt #,##0
        values: B=2634.363782, C=1456.743644, D=1744.74328, F=606.2099904, G=337.866247, H=406.0510272, J=606.2099904, K=337.866247, L=406.0510272, M=606.2099904, N=337.866247, O=406.0510272
    E,I  EMPTY (no value, no formula)
[173] A="NGO unrestricted funding"
    B:D,F:H,J:O  =B162*B130   <- as written in B173  fmt #,##0
        values: B=0, C=0, D=0, F=0, G=0, H=0, J=0, K=0, L=0, M=0, N=0, O=0
    E,I  EMPTY (no value, no formula)
[175] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[176] A="Scenario 1: Government costs would replace philanthropic costs"
    B,F  =sum(B155:B156,B166:B167)   <- as written in B176  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=55284.57979, F=13564.13849
    C:D,G:H,J:O  =sum(C155,C166)   <- as written in C176  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=18457.20205, D=26952.66813, G=4988.819211, H=7040.068605, J=23818.71731, K=7978.0725, L=11100.09919, M=5199.887829, N=2064.554002, O=3068.305411
    E,I  EMPTY (no value, no formula)
[177] A="Scenario 2: NGO would fund country program from unrestricted funds"
    B:D,F:H,J:O  =sum(B158:B159,B169:B170)   <- as written in B177  fmt #,##0
        values: B=-9722.962357, C=-11410.41419, D=-11107.74604, F=-1994.331751, G=-2272.685945, H=-2179.952804, J=965.199044, K=-694.6145527, L=-36.60210728, M=-4408.302902, N=-3816.44916, O=-4276.705828
    E,I  EMPTY (no value, no formula)
[178] A="Scenario 3: Clubfoot cases would go untreated"
    B,F  =sum(B161:B162,B172:B173)   <- as written in B178  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-11056.91596, F=-2712.827699
    C:D,G:H,J:O  =sum(C161,C172)   <- as written in C178  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-3691.44041, D=-5390.533625, G=-997.7638423, H=-1408.013721, J=-4763.743462, K=-1595.6145, L=-2220.019838, M=-1039.977566, N=-412.9108005, O=-613.6610821
    E,I  EMPTY (no value, no formula)
[180] A="Net units of value created by philanthropic spending"
[181] A="Scenario 1: Government costs would replace philanthropic costs"
    B:D,F:H,J:O  =B120*B114-B176   <- as written in B181  fmt #,##0
        values: B=13171.81891, C=7283.718221, D=8723.7164, F=3031.049952, G=1689.331235, H=2030.255136, J=3031.049952, K=1689.331235, L=2030.255136, M=3031.049952, N=1689.331235, O=2030.255136
    E,I  EMPTY (no value, no formula)
[182] A="Scenario 2: NGO would fund country program from unrestricted funds"
    B:D,F:H,J:O  =B120*B114-B177   <- as written in B182  fmt #,##0
        values: B=78179.36106, C=37151.33446, D=46784.13057, F=18589.5202, G=8950.836391, H=11250.27654, J=25884.56822, K=10362.01829, L=13166.95643, M=12639.24068, N=7570.334398, O=9375.266375
    E,I  EMPTY (no value, no formula)
[183] A="Scenario 3: Clubfoot cases would go untreated"
    B:D,F:H,J:O  =B120*B114-B178   <- as written in B183  fmt #,##0
        values: B=79513.31466, C=29432.36068, D=41066.91815, F=19308.01614, G=7675.914289, H=10478.33746, J=31613.51072, K=11263.01824, L=15350.37417, M=9270.915346, N=4166.796038, O=5712.221629
    E,I  EMPTY (no value, no formula)
[184] A="Overall"
    B:D,F:H,J:O  =SUMPRODUCT(B181:B183,B133:B135)   <- as written in B184  fmt #,##0
        values: B=71678.60685, C=29482.77462, D=40307.33993, F=17033.67317, G=7567.823452, H=10171.72421, J=23599.21639, K=10649.18389, L=14356.85555, M=11678.42161, N=4553.453552, O=6077.580016
    E,I  EMPTY (no value, no formula)
[186] A="Results after leverage / funging adjustment"
[188] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging"
    B:D,F:H,J:O  =B184   <- as written in B188  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=71678.60685, C=29482.77462, D=40307.33993, F=17033.67317, G=7567.823452, H=10171.72421, J=23599.21639, K=10649.18389, L=14356.85555, M=11678.42161, N=4553.453552, O=6077.580016
    E,I  =sum(B188:D188)   <- as written in E188  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=141468.7214, I=34773.22083
    R  =sum(B188,D188)   <- as written in R188  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=111985.9468
    P:Q  EMPTY (no value, no formula)
[189] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:O  =B188/sum(B120)   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.03047416617, C=0.02266748011, D=0.02587442017, E=0.02715027781, F=0.03147047105, G=0.02508673873, H=0.02805640264, I=0.02884617499, J=0.04360060503, K=0.03530120592, L=0.03960014172, M=0.02157640489, N=0.01509433991, O=0.01676363108
    R  =R188/sum(B120,D120)   <- as written in R189  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: R=0.02864151495
    P:Q  EMPTY (no value, no formula)
[191] A="Cost-effectiveness in multiples of GiveDirectly cash transfers, after all adjustments (x cash)"
    B:O  =B189/B73   <- as written in B191  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=9.096766022, C=6.766411972, D=7.723707514, E=8.104560541, F=9.394170463, G=7.488578726, H=8.375045565, I=8.610798504, J=13.01510598, K=10.53767341, L=11.82093783, M=6.440717878, N=4.505773109, O=5.004068978
    R  =R189/0.00335   <- as written in R191  (pattern 2 of 2 in this row)  fmt 0.0
        values: R=8.549705955
    P:Q  EMPTY (no value, no formula)
[192] A="% change in cost-effectiveness from leverage and funging"
    B:O  =(B191-B115)/B115   <- as written in B192  fmt 0%
        values: B=0.04706949538, C=0.1453659898, D=0.1298045041, E=0.08927918111, F=0.02642240117, G=0.1332214678, H=0.1214290138, I=0.07511697813, J=-0.1210643965, K=0.1015557211, L=0.09340960621, M=0.4188445984, N=0.2129975382, O=0.1920187983
[194] A="Intuition check: DALYs averted per child treated"
    B:O  =B47/B6   <- as written in B194  fmt 0
        values: B=5.166060738, C=6.077718515, D=6.077718515, E=5.560494619, F=5.166060738, G=6.077718515, H=6.077718515, I=5.573101089, J=6.390365701, K=6.726700738, L=6.726700738, M=3.836827017, N=5.115769356, O=5.115769356
[195] A="Intuition check: Portion of value from averted morbidity"
    B:O  =B49/B71   <- as written in B195  fmt 0%
        values: B=0.8026995047, C=0.8026995047, D=0.8026995047, E=0.8026995047, F=0.8026995047, G=0.8026995047, H=0.8026995047, I=0.8026995047, J=0.8182755954, K=0.8182755954, L=0.8182755954, M=0.8013224628, N=0.8013224628, O=0.8013224628
[196] A="Intutition check: Portion of value from increased consumption"
    B:O  =B68/B71   <- as written in B196  fmt 0%
        values: B=0.1973004953, C=0.1973004953, D=0.1973004953, E=0.1973004953, F=0.1973004953, G=0.1973004953, H=0.1973004953, I=0.1973004953, J=0.1817244046, K=0.1817244046, L=0.1817244046, M=0.1986775372, N=0.1986775372, O=0.1986775372
```
