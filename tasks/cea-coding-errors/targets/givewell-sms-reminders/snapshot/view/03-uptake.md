# Uptake

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="More details on specific studies available here: https://docs.google.com/spreadsheets/d/1Zbh4giRrgso5LkWwswv0uSDlk1oUAoQt_kraeJInxmw/edit#gid=1527158605" | P="Note: This meta-analysis was conducted using R 4.3.3 (see here for file)."
[2] B="Risk ratio as reported in Eze et al 2021" [note] | C="Weight in meta-analysis" [note] | D="Variable (note this may not align with Eze et al 2021)" | E="Control group (outcome)" | F="Control group (n)" | G="Control group (%)" | H="Intervention group (outcome)" | I="Intervention group (n)" | J="Intervention group (%)" | K="% of participants sent SMS messages who recalled receiving at least one reminder" | L="Calculated risk ratio" | M="Weight (internal meta-analysis, ex Banerjee et al 2021)" | N="Weight (internal meta-analysis, w Banerjee et al 2021)" | O="Weight (internal meta-analysis, ex Banerjee et al 2021 and Yunusa et al. 2024)"
[3] D="Immunization coverage at 14 weeks for OPV3, Penta3 and PCV3"
    A  =HYPERLINK("https://bmcpublichealth.biomedcentral.com/articles/10.1186/s12889-015-1470-6","Bangure et al. 2015")   <- as written in A3  (pattern 1 of 5 in this row)
        values: A=Bangure et al. 2015
    B  entered values: B=1.26  fmt 0.00
    C  entered values: C=0.0522  fmt 0.00%
    E  =0.75*152   <- as written in E3  (pattern 2 of 5 in this row)
        values: E=114
    F,I  entered values: F=152, I=152
    G,J  =E3/F3   <- as written in G3  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.75, J=0.95
    H  =0.95*152   <- as written in H3  (pattern 4 of 5 in this row)  fmt 0
        values: H=144.4
    L  =J3/G3   <- as written in L3  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: L=1.266666667
    M:O  entered values: M=0.06429692, N=0.06032396, O=0.06493023  fmt 0.0%
    K  EMPTY (no value, no formula)
[4] A="Dissieka et al. 2019" | D="Pentavalent-3 received"
    B  entered values: B=1.6  fmt 0.00
    C  entered values: C=0.0508  fmt 0.00%
    E:F,I  entered values: E=465, F=798, I=798
    G,J  =E4/F4   <- as written in G4  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.5827067669, J=0.7418546366
    H  entered values: H=592  fmt 0
    L  =J4/G4   <- as written in L4  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.27311828
    M:O  entered values: M=0.06552353, N=0.06155403, O=0.07519645  fmt 0.0%
    K  EMPTY (no value, no formula)
[5] D="Completing all vaccinations"
    A  =HYPERLINK("http://www.sciencedirect.com/science/article/pii/S0264410X16300615","Domek et al. 2016 (pilot)")   <- as written in A5  (pattern 1 of 3 in this row)
        values: A=Domek et al. 2016 (pilot)
    B  entered values: B=1.04  fmt 0.00
    C  entered values: C=0.0519  fmt 0.00%
    E:F,I  entered values: E=122, F=161, I=160
    G,J  =E5/F5   <- as written in G5  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.7577639752, J=0.8125
    H  entered values: H=130  fmt 0
    K  entered values: K=0.783  fmt 0%
    L  =J5/G5   <- as written in L5  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: L=1.072233607
    M:O  entered values: M=0.06342195, N=0.05944846, O=0.0589946  fmt 0.0%
[6] A="Domek et al. 2019" | D="Visit 3 was completed"
    B  entered values: B=1  fmt 0.00
    C  entered values: C=0.0615  fmt 0.00%
    E,I  entered values: E=297, I=329
    F  =297/0.892   <- as written in F6  (pattern 1 of 3 in this row)  fmt 0.00
        values: F=332.9596413
    G,J  =E6/F6   <- as written in G6  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.892, J=0.8784194529
    H  entered values: H=289  fmt 0
    L  =J6/G6   <- as written in L6  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: L=0.9847751714
    M:O  entered values: M=0.06609779, N=0.06213101, O=0.08103121  fmt 0.0%
    K  EMPTY (no value, no formula)
[7] A="Ekhaguere et al. 2019" | D="Penta3 coverage"
    B  entered values: B=1.05  fmt 0.00
    C  entered values: C=0.0587  fmt 0.00%
    E:F,I  entered values: E=244, F=300, I=300
    G,J  =E7/F7   <- as written in G7  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.8133333333, J=0.8566666667
    H  entered values: H=257  fmt 0
    K  entered values: K=0.89  fmt 0%
    L  =J7/G7   <- as written in L7  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.053278689
    M:O  entered values: M=0.06553464, N=0.06156519, O=0.07530226  fmt 0.0%
[8] D="DPT3 coverage"
    A  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pubmed/26902809","Eze et al. 2015")   <- as written in A8  (pattern 1 of 3 in this row)
        values: A=Eze et al. 2015
    B  entered values: B=1.19  fmt 0.00
    C  entered values: C=0.0521  fmt 0.00%
    E:F,I  entered values: E=273, F=453, I=452
    G,J  =E8/F8   <- as written in G8  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.6026490066, J=0.6902654867
    H  entered values: H=312  fmt 0
    K  entered values: K=0.93  fmt 0%
    L  =J8/G8   <- as written in L8  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: L=1.145385588
    M:O  entered values: M=0.06438789, N=0.06041508, O=0.06560624  fmt 0.0%
[9] A="Gibson et al. 2017" | D="full vaccination coverage (12 months)"
    B  entered values: B=1.05  fmt 0.00
    C  entered values: C=0.049  fmt 0.00%
    E:F,I  entered values: E=296, F=360, I=388
    G,J  =E9/F9   <- as written in G9  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.8222222222, J=0.8556701031
    H  entered values: H=332  fmt 0
    L  =J9/G9   <- as written in L9  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.040679855
    M:O  entered values: M=0.06583406, N=0.06186595, O=0.07825573  fmt 0.0%
    K  EMPTY (no value, no formula)
[10] D="14 weeks pentavalent vaccine"
    A  =HYPERLINK("http://bmcpublichealth.biomedcentral.com/articles/10.1186/s12889-016-2823-5","Haji et al. 2016")   <- as written in A10  (pattern 1 of 3 in this row)
        values: A=Haji et al. 2016
    B  entered values: B=1.16  fmt 0.00
    C  entered values: C=0.063  fmt 0.00%
    E:F,I  entered values: E=309, F=372, I=372
    G,J  =E10/F10   <- as written in G10  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.8306451613, J=0.9650537634
    H  entered values: H=359  fmt 0
    L  =J10/G10   <- as written in L10  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: L=1.161812298
    M:O  entered values: M=0.06624466, N=0.06227868, O=0.0826536  fmt 0.0%
    K  EMPTY (no value, no formula)
[11] A="Kawakatsu et al. 2020" | D="Cumulative number of returns by 3 months after original appointment dates"
    B  entered values: B=1.07  fmt 0.00
    C  entered values: C=0.0657  fmt 0.00%
    E:F,I  entered values: E=2148, F=3444, I=4893
    G,J  =E11/F11   <- as written in G11  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.6236933798, J=0.6703453914
    H  entered values: H=3280  fmt 0
    L  =J11/G11   <- as written in L11  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.074799594
    M:O  entered values: M=0.06663876, N=0.06267517, O=0.08730604  fmt 0.0%
    K  EMPTY (no value, no formula)
[12] A="Kazi et al. 2018" | D="Vaccination at 14 weeks, Penta3 (ITT)"
    B  entered values: B=1.21  fmt 0.00
    C  entered values: C=0.0138  fmt 0.00%
    E:F,I  entered values: E=39, F=150, I=150
    G,J  =E12/F12   <- as written in G12  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.26, J=0.3133333333
    H  entered values: H=47  fmt 0
    K  entered values: K=0.7345  fmt 0%
    L  =J12/G12   <- as written in L12  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.205128205
    M:O  entered values: M=0.04338568, N=0.03983055, O=0.0143807  fmt 0.0%
[13] D="Vaccination completeness for fourth session"
    A  =HYPERLINK("https://www.researchgate.net/publication/283266699_Positive_impact_on_the_expanded_program_on_immunization_when_sending_call-back_SMS_through_a_computerized_immunization_register_Bobo_Dioulasso_Burkina_Faso","Schlumberger et al. 2015")   <- as written in A13  (pattern 1 of 5 in this row)  fmt @
        values: A=Schlumberger et al. 2015
    B  entered values: B=1.39  fmt 0.00
    C  entered values: C=0.0391  fmt 0.00%
    E  entered values: E=126
    F  =E13/0.423   <- as written in F13  (pattern 2 of 5 in this row)  fmt 0.00
        values: F=297.8723404
    G,J  =E13/F13   <- as written in G13  (pattern 3 of 5 in this row)  fmt 0%
        values: G=0.423, J=0.603
    H  entered values: H=165  fmt 0
    I  =H13/0.603   <- as written in I13  (pattern 4 of 5 in this row)  fmt 0.0
        values: I=273.6318408
    L  =J13/G13   <- as written in L13  (pattern 5 of 5 in this row)  fmt #,##0.00
        values: L=1.425531915
    M:O  entered values: M=0.06014519, N=0.05618392, O=0.0431883  fmt 0.0%
    K  EMPTY (no value, no formula)
[14] A="Seth et al. 2018" | D="Median immunization coverage (note, using approximations since value not discrete)"
    B  entered values: B=1.02  fmt 0.00
    C  entered values: C=0.0562  fmt 0.00%
    E  =182*0.417   <- as written in E14  (pattern 1 of 3 in this row)  fmt 0.0
        values: E=75.894
    F,I  entered values: F=182, I=188
    G,J  =E14/F14   <- as written in G14  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.417, J=0.401
    H  =188*0.401   <- as written in H14  (pattern 3 of 3 in this row)  fmt 0
        values: H=75.388
    L  entered values: L=1.02  fmt #,##0.00
    M:O  entered values: M=0.06496106, N=0.06098958, O=0.07016153  fmt 0.0%
    K  EMPTY (no value, no formula)
[15] A="Chandir et al. 2022" | D="Full vaccination (12 months)"
    E:F,I  entered values: E=887, F=1599, I=1600
    G,J  =E15/F15   <- as written in G15  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.5547217011, J=0.58375
    H  entered values: H=934  fmt 0
    K  entered values: K=0.839  fmt 0%
    L  =J15/G15   <- as written in L15  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.052329481
    M:O  entered values: M=0.06592593, N=0.06195826, O=0.07920319  fmt 0.0%
[16] A="Mekennon et al. 2021" | D="Full vaccination"
    E:F,I  entered values: E=151, F=213, I=213
    G,J  =E16/F16   <- as written in G16  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.7089201878, J=0.8262910798
    H  entered values: H=176  fmt 0
    L  =J16/G16   <- as written in L16  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.165562914
    M:O  entered values: M=0.06392433, N=0.05995095, O=0.06228276  fmt 0.0%
    K  EMPTY (no value, no formula)
[17] A="Kagucia et al. 2021" | D="First-dose measles-containing vaccine (MCV1), (12 months, ITT)"
    E:F,I  entered values: E=125, F=160, I=146
    G,J  =E17/F17   <- as written in G17  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.78125, J=0.8424657534
    H  entered values: H=123  fmt 0
    K  entered values: K=0.74  fmt 0%
    L  =J17/G17   <- as written in L17  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=1.078356164
    M:O  entered values: M=0.06380998, N=0.05983653, O=0.06150717  fmt 0.0%
[18] A="Yunusa et al. 2024" | D="Full immunization for vaccines scheduled at 14 weeks after birth (includes dose 3 of penta, PCV and oral polio vaccines)"
    E:F,H:I  entered values: E=44, F=261, H=169, I=275
    G,J  =E18/F18   <- as written in G18  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.1685823755, J=0.6145454545
    L  =J18/G18   <- as written in L18  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: L=3.645371901
    M:N  entered values: M=0.04986762, N=0.0460882  fmt 0.0%
    K  EMPTY (no value, no formula)
[19] A="Banerjee et al. 2021" | D="Full vaccination"
    G,K  entered values: G=0.41, K=0.5  fmt 0%
    J  entered values: J=0.412  fmt 0.00%
    L  =J19/G19   <- as written in L19  fmt #,##0.00
        values: L=1.004878049
    N  entered values: N=0.06290447  fmt 0.0%
    H:I,M  EMPTY (no value, no formula)
[21] A="Effect size of SMS Reminders" | J="Weighted average rate of messages received (excluding Banerjee et al. 2021)"
    K  =SUMPRODUCT(K3:K18,M3:M18)/SUMIFS(M3:M18,K3:K18,"<>")   <- as written in K21  fmt 0%
        values: K=0.824807537
[22] A="Effect size according to internal meta-analysis" [note] | J="Weighted average rate of messages received (including Banerjee et al. 2021)"
    B  entered values: B=1.1938  fmt 0.00
    K  =SUMPRODUCT(K3:K19,N3:N19)/SUMIFS(N3:N19,K3:K19,"<>")   <- as written in K22  fmt 0%
        values: K=0.7747021999
[23] A="Weighted baseline coverage"
    B  =AVERAGE.WEIGHTED(G3:G18,$M$3:$M$18)   <- Google-only formula recovered from the export wrapper, as in B23; the stored result is all the export keeps  fmt 0%
        values: B=0.6402013853
[24] A="Baseline non-vaccination rate"
    B  =1-B23   <- as written in B24  fmt 0%
        values: B=0.3597986147
[26] A="Percentage point increase"
    B  =(B23*B22)-B23   <- as written in B26  fmt 0.000
        values: B=0.1240710285
[27] A="Estimated reduction in non-vaccination rate"
    B  =B26/B24   <- as written in B27  fmt 0%
        values: B=0.3448346475
[28] A="IV adjustments" [note]
    B  entered values: B=-0.45  fmt 0%
[29] A="EV adjustments" [note]
    B  entered values: B=-0.2  fmt 0%
[30] A="Estimated reduction in non-vaccination rate, after IV/EV adjustments"
    B  =B27*(1+B28)*(1+B29)   <- as written in B30  fmt 0%
        values: B=0.1517272449
```
