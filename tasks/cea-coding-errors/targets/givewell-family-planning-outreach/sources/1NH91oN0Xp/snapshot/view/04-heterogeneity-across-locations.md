# Heterogeneity across locations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameters to adjust across locations" | B="Low-income countries" | C="Nigeria" | D="Malawi" | E="Indonesia" | F="Burkina Faso" | G="Togo" | H="Democratic Republic of the Congo" | I="Chad" | J="Sierra Leone" | K="10% higher unintended pregnancies" | L="10% higher % of unintended pregnancies that result in abortion" | M="10% higher Maternal mortality ratio" | N="10% higher neonatal mortality" | O="10% higher under-5 mortality" | P="10% higher under-20 mortality" | Q="10% higher total fertility rate" | R="10% higher household size" | T="Notes"
[2] A="Unintended pregnancies averted per year of modern contraception use" | T="We take a weighted average of our best guess, our best guess multiplied by the ratio of the country's unintended pregnancies to the average country, and our best guess multiplied by the ratio of the country's unintended pregnancies averted estimate to the average country. Refer to "Adjusted pregnancies averted model using surveys" sheet for data"
    B  =Model!B4   <- as written in B2  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.3008880645
    C:J  =LET( data, CountryAdjustedPregnanciesAverted, country, C1, upreg, QUERY(data, "select B where A = '"&country&"'", 0), upregaverted, QUERY(data, "select Q where A = '"&country&"'", 0), avgB, QUERY(data, "select B where A = 'Average'", 0), avgQ, QUERY(data, "select Q where A = 'Average'", 0), $B$2 * (0.5 + 0.25*(upreg/avgB) + 0.25*(upregaverted/avgQ)) )   <- Google-only formula recovered from the export wrapper, as in C2; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.3212292373, D=0.293155144, E=0.2293380586, F=0.2749834759, G=0.3227973233, H=0.3825564444, I=0.2954197049, J=0.2886397218
    K  =B2*1.1   <- as written in K2  (pattern 3 of 4 in this row)  fmt 0.00
        values: K=0.3309768709
    L:R  =$B2   <- as written in L2  (pattern 4 of 4 in this row)  fmt 0.00
        values: L=0.3008880645, M=0.3008880645, N=0.3008880645, O=0.3008880645, P=0.3008880645, Q=0.3008880645, R=0.3008880645
[3] A="% of unintended pregnancies that result in abortion (unadjusted)" | T="See 'AIU 2019 data' sheet. Source: Adding It Up: Investing in Sexual and Reproductive Health 2019 data"
    B  =Model!B6   <- as written in B3  (pattern 1 of 4 in this row)  fmt 0%
        values: B=0.37
    C:J  =QUERY(AIU2019_data, "select Col"&XMATCH("upreg_abortion",AIU2019Headers)&"/Col"&XMATCH("upreg",AIU2019Headers)&" where Col"&XMATCH("country",AIU2019Headers)&" = '"&C1&"' label Col"&XMATCH("upreg_abortion",AIU2019Headers)&"/Col"&XMATCH("upreg",AIU2019Headers)&" ''")   <- Google-only formula recovered from the export wrapper, as in C3; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.4824523604, D=0.2743795699, E=0.6352520312, F=0.411063343, G=0.3402068547, H=0.2757635595, I=0.304554646, J=0.5256932012
    K,M:R  =$B3   <- as written in K3  (pattern 3 of 4 in this row)  fmt 0%
        values: K=0.37, M=0.37, N=0.37, O=0.37, P=0.37, Q=0.37, R=0.37
    L  =$B3*1.1   <- as written in L3  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.407
[4] A="% of unintended pregnancies that result in abortion" | T="Calculation. Average of sub-Saharan Africa average and the country-level"
    B:K,M:R  =average(B3,$B$3)   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.37, C=0.4262261802, D=0.3221897849, E=0.5026260156, F=0.3905316715, G=0.3551034273, H=0.3228817797, I=0.337277323, J=0.4478466006, K=0.37, M=0.37, N=0.37, O=0.37, P=0.37, Q=0.37, R=0.37
    L  =B$3*1.1   <- as written in L4  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.407
[5] A="Maternal mortality ratio (Ratio of maternal deaths to live births) (Best guess)" | T="Calculation. Average of estimate for 2021 from IHME and estimate for 2020 from WHO, UNICEF, UNFPA, World Bank Group, and UNDESA/Population Division. Trends in Maternal Mortality 2000 to 2020. Geneva, World Health Organization, 2023"
    B:J  =AVERAGE(B6:B7)   <- as written in B5  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.00347745, C=0.00672885, D=0.00308825, E=0.00158995, F=0.00238355, G=0.003076, H=0.00478125, I=0.0075767, J=0.00438135
    K:L,N:R  =$B5   <- as written in K5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.00347745, L=0.00347745, N=0.00347745, O=0.00347745, P=0.00347745, Q=0.00347745, R=0.00347745
    M  =$B5*1.1   <- as written in M5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.003825195
[6] A="Maternal mortality ratio (IHME)" | K:R="-" | T="Source: IHME GBD 2021"
    B  =286.49/100000   <- as written in B6  (pattern 1 of 9 in this row)  fmt 0.00%
        values: B=0.0028649
    C  =298.77 /100000   <- as written in C6  (pattern 2 of 9 in this row)  fmt 0.0%
        values: C=0.0029877
    D  =236.65 /100000   <- as written in D6  (pattern 3 of 9 in this row)  fmt 0.0%
        values: D=0.0023665
    E  =144.99/100000   <- as written in E6  (pattern 4 of 9 in this row)  fmt 0.0%
        values: E=0.0014499
    F  =212.71 /100000   <- as written in F6  (pattern 5 of 9 in this row)  fmt 0.0%
        values: F=0.0021271
    G  =216.2/100000   <- as written in G6  (pattern 6 of 9 in this row)  fmt 0.0%
        values: G=0.002162
    H  =409.25/100000   <- as written in H6  (pattern 7 of 9 in this row)  fmt 0.0%
        values: H=0.0040925
    I  =452.34/100000   <- as written in I6  (pattern 8 of 9 in this row)  fmt 0.0%
        values: I=0.0045234
    J  =454.27/100000   <- as written in J6  (pattern 9 of 9 in this row)  fmt 0.0%
        values: J=0.0045427
[7] A="Maternal mortality ratio (World Bank)" | K:R="-" | T="Source: World Development Indicators, WHO, UNICEF, UNFPA, World Bank Group, and UNDESA/Population Division. Trends in Maternal Mortality 2000 to 2020. Geneva, World Health Organization, 2023"
    B  =409/100000   <- as written in B7  (pattern 1 of 9 in this row)  fmt 0.00%
        values: B=0.00409
    C  =1047/100000   <- as written in C7  (pattern 2 of 9 in this row)  fmt 0.00%
        values: C=0.01047
    D  =381/100000   <- as written in D7  (pattern 3 of 9 in this row)  fmt 0.0%
        values: D=0.00381
    E  =173/100000   <- as written in E7  (pattern 4 of 9 in this row)  fmt 0.0%
        values: E=0.00173
    F  =264/100000   <- as written in F7  (pattern 5 of 9 in this row)  fmt 0.0%
        values: F=0.00264
    G  =399/100000   <- as written in G7  (pattern 6 of 9 in this row)  fmt 0.0%
        values: G=0.00399
    H  =547/100000   <- as written in H7  (pattern 7 of 9 in this row)  fmt 0.0%
        values: H=0.00547
    I  =1063/100000   <- as written in I7  (pattern 8 of 9 in this row)  fmt 0.0%
        values: I=0.01063
    J  =422/100000   <- as written in J7  (pattern 9 of 9 in this row)  fmt 0.0%
        values: J=0.00422
[8] A="Infant mortality rate (Best guess)" | T="Calculation. Average of UN IGME estimate of neonatal mortality in 2022 and IHME estimate in 2021"
    B:J  =AVERAGE(B9:B10)   <- as written in B8  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.04714965242, C=0.06470645827, D=0.0329937155, E=0.01883890296, F=0.05372313605, G=0.03964916282, H=0.04983519074, I=0.06622544795, J=0.06595
    K:M,O:R  =$B8   <- as written in K8  (pattern 2 of 3 in this row)  fmt 0.0%
        values: K=0.04714965242, L=0.04714965242, M=0.04714965242, O=0.04714965242, P=0.04714965242, Q=0.04714965242, R=0.04714965242
    N  =$B8*1.1   <- as written in N8  (pattern 3 of 3 in this row)  fmt 0.00%
        values: N=0.05186461767
[9] A="Infant mortality rate (IHME)" | K:R="-" | T="Source: IHME GBD 2021"
    B  =0.04670216199   <- as written in B9  (pattern 1 of 9 in this row)  fmt 0.00%
        values: B=0.04670216199
    C  =0.06087291654   <- as written in C9  (pattern 2 of 9 in this row)  fmt 0.00%
        values: C=0.06087291654
    D  =0.035897431   <- as written in D9  (pattern 3 of 9 in this row)  fmt 0.0%
        values: D=0.035897431
    E  =0.01954780592   <- as written in E9  (pattern 4 of 9 in this row)  fmt 0.0%
        values: E=0.01954780592
    F  =0.05737627209   <- as written in F9  (pattern 5 of 9 in this row)  fmt 0.0%
        values: F=0.05737627209
    G  =0.03720832564   <- as written in G9  (pattern 6 of 9 in this row)  fmt 0.0%
        values: G=0.03720832564
    H  =0.03953038147   <- as written in H9  (pattern 7 of 9 in this row)  fmt 0.0%
        values: H=0.03953038147
    I  =0.0683308959   <- as written in I9  (pattern 8 of 9 in this row)  fmt 0.0%
        values: I=0.0683308959
    J  =0.07   <- as written in J9  (pattern 9 of 9 in this row)  fmt 0.0%
        values: J=0.07
[10] A="Infant mortality rate (UN IGME)" | K:R="-" | T="Source: UN IGME 2022"
    B  =AVERAGE(C10:I10)   <- as written in B10  (pattern 1 of 9 in this row)  fmt 0.00%
        values: B=0.04759714286
    C  =68.54/1000   <- as written in C10  (pattern 2 of 9 in this row)  fmt 0.0%
        values: C=0.06854
    D  =30.09/1000   <- as written in D10  (pattern 3 of 9 in this row)  fmt 0.0%
        values: D=0.03009
    E  =18.13/1000   <- as written in E10  (pattern 4 of 9 in this row)  fmt 0.0%
        values: E=0.01813
    F  =50.07/1000   <- as written in F10  (pattern 5 of 9 in this row)  fmt 0.0%
        values: F=0.05007
    G  =42.09/1000   <- as written in G10  (pattern 6 of 9 in this row)  fmt 0.0%
        values: G=0.04209
    H  =60.14/1000   <- as written in H10  (pattern 7 of 9 in this row)  fmt 0.0%
        values: H=0.06014
    I  =64.12/1000   <- as written in I10  (pattern 8 of 9 in this row)  fmt 0.0%
        values: I=0.06412
    J  =61.9/1000   <- as written in J10  (pattern 9 of 9 in this row)  fmt 0.0%
        values: J=0.0619
[11] A="Under-5 mortality rate (Best guess)" | T="Average of UN IGME estimate of under-5 mortality rate in 2022 and IHME estimate in 2021"
    B:J  =AVERAGE(B12:B13)   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.06930822761, C=0.1116227043, D=0.04717830302, E=0.02282639761, F=0.0928493676, G=0.05967387354, H=0.06813905479, I=0.1153096324, J=0.1025
    K:N,P:R  =$B11   <- as written in K11  (pattern 2 of 3 in this row)  fmt 0.0%
        values: K=0.06930822761, L=0.06930822761, M=0.06930822761, N=0.06930822761, P=0.06930822761, Q=0.06930822761, R=0.06930822761
    O  =$B11*1.1   <- as written in O11  (pattern 3 of 3 in this row)  fmt 0.0%
        values: O=0.07623905037
[12] A="Under-5 mortality rate (IHME)" | K:R="-" | T="Source: IHME GBD 2021"
    B  =7361.645522/100000   <- as written in B12  (pattern 1 of 9 in this row)  fmt 0.00%
        values: B=0.07361645522
    C  =10594.54085/100000   <- as written in C12  (pattern 2 of 9 in this row)  fmt 0.0%
        values: C=0.1059454085
    D  =5425.660603/100000   <- as written in D12  (pattern 3 of 9 in this row)  fmt 0.0%
        values: D=0.05425660603
    E  =2435.279522/100000   <- as written in E12  (pattern 4 of 9 in this row)  fmt 0.0%
        values: E=0.02435279522
    F  =10689.87352/100000   <- as written in F12  (pattern 5 of 9 in this row)  fmt 0.0%
        values: F=0.1068987352
    G  =5894.774708/100000   <- as written in G12  (pattern 6 of 9 in this row)  fmt 0.0%
        values: G=0.05894774708
    H  =6067.810958/100000   <- as written in H12  (pattern 7 of 9 in this row)  fmt 0.0%
        values: H=0.06067810958
    I  =12771.92647/100000   <- as written in I12  (pattern 8 of 9 in this row)  fmt 0.0%
        values: I=0.1277192647
    J  =0.1   <- as written in J12  (pattern 9 of 9 in this row)  fmt 0.0%
        values: J=0.1
[13] A="Under-5 mortality rate (UN IGME)" | K:R="-" | T="Source: UN IGME 2022"
    B  =65/1000   <- as written in B13  (pattern 1 of 9 in this row)  fmt 0.00%
        values: B=0.065
    C  =117.3/1000   <- as written in C13  (pattern 2 of 9 in this row)  fmt 0.0%
        values: C=0.1173
    D  =40.1/1000   <- as written in D13  (pattern 3 of 9 in this row)  fmt 0.0%
        values: D=0.0401
    E  =21.3/1000   <- as written in E13  (pattern 4 of 9 in this row)  fmt 0.0%
        values: E=0.0213
    F  =78.8/1000   <- as written in F13  (pattern 5 of 9 in this row)  fmt 0.0%
        values: F=0.0788
    G  =60.4/1000   <- as written in G13  (pattern 6 of 9 in this row)  fmt 0.0%
        values: G=0.0604
    H  =75.6/1000   <- as written in H13  (pattern 7 of 9 in this row)  fmt 0.0%
        values: H=0.0756
    I  =102.9/1000   <- as written in I13  (pattern 8 of 9 in this row)  fmt 0.0%
        values: I=0.1029
    J  =105/1000   <- as written in J13  (pattern 9 of 9 in this row)  fmt 0.0%
        values: J=0.105
[14] A="Under-20 mortality rate" | T="Source: IHME GBD 2021"
    B  =20*499/100000   <- as written in B14  (pattern 1 of 11 in this row)  fmt 0.0%
        values: B=0.0998
    C  =20*(694/100000)   <- as written in C14  (pattern 2 of 11 in this row)  fmt 0.0%
        values: C=0.1388
    D  =20*(370/100000)   <- as written in D14  (pattern 3 of 11 in this row)  fmt 0.0%
        values: D=0.074
    E  =20*(161/100000)   <- as written in E14  (pattern 4 of 11 in this row)  fmt 0.0%
        values: E=0.0322
    F  =20*(779/100000)   <- as written in F14  (pattern 5 of 11 in this row)  fmt 0.0%
        values: F=0.1558
    G  =20*(406/100000)   <- as written in G14  (pattern 6 of 11 in this row)  fmt 0.0%
        values: G=0.0812
    H  =20*(425/100000)   <- as written in H14  (pattern 7 of 11 in this row)  fmt 0.0%
        values: H=0.085
    I  =20*(953/100000)   <- as written in I14  (pattern 8 of 11 in this row)  fmt 0.0%
        values: I=0.1906
    J  =20*(732/100000)   <- as written in J14  (pattern 9 of 11 in this row)  fmt 0.0%
        values: J=0.1464
    K:O,Q:R  =$B14   <- as written in K14  (pattern 10 of 11 in this row)  fmt 0.0%
        values: K=0.0998, L=0.0998, M=0.0998, N=0.0998, O=0.0998, Q=0.0998, R=0.0998
    P  =$B14*1.1   <- as written in P14  (pattern 11 of 11 in this row)  fmt 0.0%
        values: P=0.10978
[15] A="Total fertility rate" | T="Source: World Development Indicators, WHO, UNICEF, UNFPA, World Bank Group, and UNDESA/Population Division. Trends in Maternal Mortality 2000 to 2020. Geneva, World Health Organization, 2023"
    B:C,E:J  entered values: B=4.5, C=5.1, E=2.2, F=4.7, G=4.2, H=6.1, I=6.2, J=4.1
    D  entered values: D=3.8  fmt 0.0
    K:P,R  =$B15   <- as written in K15  (pattern 1 of 2 in this row)
        values: K=4.5, L=4.5, M=4.5, N=4.5, O=4.5, P=4.5, R=4.5
    Q  =$B15*1.1   <- as written in Q15  (pattern 2 of 2 in this row)  fmt 0.0
        values: Q=4.95
[16] A="Household size" | T="Refer to "Household size" sheet"
    B  ='Household size'!B20   <- as written in B16  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: B=4.65
    C  ='Household size'!B10   <- as written in C16  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: C=4.6
    D  ='Household size'!B7   <- as written in D16  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: D=4.5
    E  ='Household size'!B4   <- as written in E16  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: E=4
    F  ='Household size'!B16   <- as written in F16  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: F=5.7
    G  ='Household size'!B12   <- as written in G16  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: G=4.6
    H  ='Household size'!B18   <- as written in H16  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: H=5.3
    I  ='Household size'!B17   <- as written in I16  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: I=5.8
    J  ='Household size'!B19   <- as written in J16  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: J=5.6
    K:Q  =$B16   <- as written in K16  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: K=4.65, L=4.65, M=4.65, N=4.65, O=4.65, P=4.65, Q=4.65
    R  =$B16*1.1   <- as written in R16  (pattern 11 of 11 in this row)  fmt 0.0
        values: R=5.115
[17] A="Orange highlights signals that this parameter was adjusted relative to "Model""
[18]
    A  =Model!A3   <- as written in A18
        values: A=Unintended pregnancies averted
[19] T="Source: Calculated above"
    A:B  =Model!A4   <- as written in A19  (pattern 1 of 2 in this row)
        values: A=Unintended pregnancies averted per year …, B=0.3008880645
    C:R  =C2   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.3212292373, D=0.293155144, E=0.2293380586, F=0.2749834759, G=0.3227973233, H=0.3825564444, I=0.2954197049, J=0.2886397218, K=0.3309768709, L=0.3008880645, M=0.3008880645, N=0.3008880645, O=0.3008880645, P=0.3008880645, Q=0.3008880645, R=0.3008880645
[20]
    A:B  =Model!A5   <- as written in A20
        values: A=Breakdown of unintended pregnancies:, B=
[21] T="Source: Calculated above"
    A:B  =Model!A6   <- as written in A21  (pattern 1 of 2 in this row)
        values: A=% of unintended pregnancies that result …, B=0.37
    C:R  =C4   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4262261802, D=0.3221897849, E=0.5026260156, F=0.3905316715, G=0.3551034273, H=0.3228817797, I=0.337277323, J=0.4478466006, K=0.37, L=0.407, M=0.37, N=0.37, O=0.37, P=0.37, Q=0.37, R=0.37
[22] T="Orange highlights signals that this parameter was adjusted relative to "Model" sheet"
    A:B  =Model!A7   <- as written in A22  (pattern 1 of 2 in this row)
        values: A=% of unintended pregnancies that result …, B=0.14
    C:R  =$B$22   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.14, D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14, P=0.14, Q=0.14, R=0.14
[23] T="Calculated"
    A:B  =Model!A8   <- as written in A23  (pattern 1 of 2 in this row)
        values: A=% of unintended pregnancies that result …, B=0.49
    C:R  =1-C22-C21   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4337738198, D=0.5378102151, E=0.3573739844, F=0.4694683285, G=0.5048965727, H=0.5371182203, I=0.522722677, J=0.4121533994, K=0.49, L=0.453, M=0.49, N=0.49, O=0.49, P=0.49, Q=0.49, R=0.49
[24] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A9   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=of those, % that are unwanted, B=0.3333333333
    C:R  =$B$24   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3333333333, D=0.3333333333, E=0.3333333333, F=0.3333333333, G=0.3333333333, H=0.3333333333, I=0.3333333333, J=0.3333333333, K=0.3333333333, L=0.3333333333, M=0.3333333333, N=0.3333333333, O=0.3333333333, P=0.3333333333, Q=0.3333333333, R=0.3333333333
[25] T="Calculated"
    A:B  =Model!A10   <- as written in A25  (pattern 1 of 2 in this row)
        values: A=Number of abortions averted per year of …, B=0.1113285839
    C:R  =C21*C19   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.1369163108, D=0.0944515928, E=0.1152712746, F=0.1073897565, G=0.1146264358, H=0.1235205056, I=0.09963836722, J=0.1292663182, K=0.1224614423, L=0.1224614423, M=0.1113285839, N=0.1113285839, O=0.1113285839, P=0.1113285839, Q=0.1113285839, R=0.1113285839
[26] T="Calculated"
    A:B  =Model!A11   <- as written in A26  (pattern 1 of 2 in this row)
        values: A=Number of miscarriages averted per year …, B=0.04212432903
    C:R  =C22*C19   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.04497209322, D=0.04104172016, E=0.0321073282, F=0.03849768663, G=0.04519162527, H=0.05355790221, I=0.04135875868, J=0.04040956105, K=0.04633676193, L=0.04212432903, M=0.04212432903, N=0.04212432903, O=0.04212432903, P=0.04212432903, Q=0.04212432903, R=0.04212432903
[27] T="Calculated"
    A:B  =Model!A12   <- as written in A27  (pattern 1 of 2 in this row)
        values: A=Number of mistimed births averted per ye…, B=0.09829010107
    C:R  =C19*C23*(1-C24)   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.09289388887, D=0.1051078874, E=0.05463963718, F=0.08606402187, G=0.1086528415, H=0.1369853577, I=0.102948386, J=0.07930922837, K=0.1081191112, L=0.09086819548, M=0.09829010107, N=0.09829010107, O=0.09829010107, P=0.09829010107, Q=0.09829010107, R=0.09829010107
[28] T="Calculated"
    A:B  =Model!A13   <- as written in A28  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…, B=0.04914505053
    C:R  =C19*C23*C24   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.04644694443, D=0.05255394368, E=0.02731981859, F=0.04303201094, G=0.05432642074, H=0.06849267885, I=0.05147419299, J=0.03965461418, K=0.05405955559, L=0.04543409774, M=0.04914505053, N=0.04914505053, O=0.04914505053, P=0.04914505053, Q=0.04914505053, R=0.04914505053
[30]
    A:B  =Model!A15   <- as written in A30
        values: A=More resources for existing children due…, B=
[31]
    A:B  =Model!A16   <- as written in A31  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…, B=0.04914505053
    C,F:R  =C28   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.04644694443, F=0.04303201094, G=0.05432642074, H=0.06849267885, I=0.05147419299, J=0.03965461418, K=0.05405955559, L=0.04543409774, M=0.04914505053, N=0.04914505053, O=0.04914505053, P=0.04914505053, Q=0.04914505053, R=0.04914505053
    D:E  EMPTY (no value, no formula)
[32]
    A:B  =Model!A17   <- as written in A32  (pattern 1 of 4 in this row)
        values: A=Effect of averting an unwanted birth on …, B=0.534
    C,G:J,L:R  =B32   <- as written in C32  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.534, G=0.534, H=0.534, I=0.534, J=0.534, L=0.534, M=0.534, N=0.534, O=0.534, P=0.534, Q=0.534, R=0.534
    F  =C32   <- as written in F32  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.534
    K  =I32   <- as written in K32  (pattern 4 of 4 in this row)  fmt 0.00
        values: K=0.534
    D:E  EMPTY (no value, no formula)
[33]
    A:B  =Model!A18   <- as written in A33  (pattern 1 of 4 in this row)
        values: A=Effect of years of schooling on income, B=0.04824031141
    C,G:J,L:R  =B33   <- as written in C33  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.04824031141, G=0.04824031141, H=0.04824031141, I=0.04824031141, J=0.04824031141, L=0.04824031141, M=0.04824031141, N=0.04824031141, O=0.04824031141, P=0.04824031141, Q=0.04824031141, R=0.04824031141
    F  =C33   <- as written in F33  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.04824031141
    K  =I33   <- as written in K33  (pattern 4 of 4 in this row)  fmt 0.0%
        values: K=0.04824031141
    D:E  EMPTY (no value, no formula)
[34]
    A:B  =Model!A20   <- as written in A34  (pattern 1 of 4 in this row)
        values: A=Duration of benefit, B=40
    C,G:J,L:R  =B34   <- as written in C34  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=40, G=40, H=40, I=40, J=40, L=40, M=40, N=40, O=40, P=40, Q=40, R=40
    F  =C34   <- as written in F34  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: F=40
    K  =I34   <- as written in K34  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: K=40
    D:E  EMPTY (no value, no formula)
[35]
    A:B  =Model!A21   <- as written in A35  (pattern 1 of 4 in this row)
        values: A=Average number of years between interven…, B=13
    C,G:J,L:R  =B35   <- as written in C35  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=13, G=13, H=13, I=13, J=13, L=13, M=13, N=13, O=13, P=13, Q=13, R=13
    F  =C35   <- as written in F35  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: F=13
    K  =I35   <- as written in K35  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: K=13
    D:E  EMPTY (no value, no formula)
[36]
    A:B  =Model!A22   <- as written in A36  (pattern 1 of 4 in this row)
        values: A=Discount rate, B=0.04
    C,G:J,L:R  =B36   <- as written in C36  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.04, G=0.04, H=0.04, I=0.04, J=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04
    F  =C36   <- as written in F36  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: F=0.04
    K  =I36   <- as written in K36  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: K=0.04
    D:E  EMPTY (no value, no formula)
[37]
    A:B  =Model!A23   <- as written in A37  (pattern 1 of 4 in this row)
        values: A=Benefit on one year's income (discounted…, B=0.01547098442
    C,G:J,L:R  =B37   <- as written in C37  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.01547098442, G=0.01547098442, H=0.01547098442, I=0.01547098442, J=0.01547098442, L=0.01547098442, M=0.01547098442, N=0.01547098442, O=0.01547098442, P=0.01547098442, Q=0.01547098442, R=0.01547098442
    F  =C37   <- as written in F37  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: F=0.01547098442
    K  =I37   <- as written in K37  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: K=0.01547098442
    D:E  EMPTY (no value, no formula)
[38] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A24   <- as written in A38  (pattern 1 of 2 in this row)
        values: A=Present value of income per affected chi…, B=0.3184622443
    C:R  =$B$38   <- as written in C38  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.3184622443, D=0.3184622443, E=0.3184622443, F=0.3184622443, G=0.3184622443, H=0.3184622443, I=0.3184622443, J=0.3184622443, K=0.3184622443, L=0.3184622443, M=0.3184622443, N=0.3184622443, O=0.3184622443, P=0.3184622443, Q=0.3184622443, R=0.3184622443
[39] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A25   <- as written in A39  (pattern 1 of 2 in this row)
        values: A=Multiplier for resource sharing within h…, B=2
    C:R  =$B$39   <- as written in C39  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2, O=2, P=2, Q=2, R=2
[40] T="Source: GiveWell's moral weights"
    A:B  =Model!A26   <- as written in A40  (pattern 1 of 2 in this row)
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041
    C:R  =$B$40   <- as written in C40  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041
[41] T="Calculated. Use the total fertility rate subtracting projective lifetime averted births and accounting for percentage who pass away before age 20 (i.e. when they can begin working). Formula: (TFR - unwanted births averted*lifetime years when want to avoid pregnancy)*(1-under 20 mortality)"
    A  =Model!A30   <- as written in A41  (pattern 1 of 2 in this row)
        values: A=Number of children surviving to adulthoo…
    B:R  =(B15-(B28*'Pregnancies averted'!$C$15))*(1-B14)   <- as written in B41  (pattern 2 of 2 in this row)  fmt 0.0
        values: B=3.335377522, C=3.745177538, D=2.731716541, E=1.701530245, F=3.380194537, G=3.051657, H=4.56789269, I=4.344439308, J=2.952299711, K=3.263825274, L=3.38940677, M=3.335377522, N=3.335377522, O=3.335377522, P=3.298400108, Q=3.740467522, R=3.335377522
[42] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A31   <- as written in A42  (pattern 1 of 2 in this row)
        values: A=Additional benefits for existing childre…, B=0.25
    C:R  =$B$42   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25
[43] T="Calculated"
    A  =Model!A32   <- as written in A43  (pattern 1 of 2 in this row)
        values: A=Units of value from more resources for e…
    B:R  =B28*B41*B38*B39*B40*(1+B42)   <- as written in B43  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.1882770056, C=0.1998030243, D=0.1648972613, E=0.05339369586, F=0.1670728327, G=0.1904229592, H=0.3593623249, I=0.256859587, J=0.1344703923, K=0.2026617886, L=0.1768797434, M=0.1882770056, N=0.1882770056, O=0.1882770056, P=0.1861896866, Q=0.2111437221, R=0.1882770056
[45]
    A:B  =Model!A34   <- as written in A45
        values: A=Increases in household income through in…, B=
[46] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A35   <- as written in A46  (pattern 1 of 2 in this row)  fmt 0.0%
        values: A=Percentage annual increase in income per…, B=0.001677507064
    C:R  =$B$46   <- as written in C46  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.001677507064, D=0.001677507064, E=0.001677507064, F=0.001677507064, G=0.001677507064, H=0.001677507064, I=0.001677507064, J=0.001677507064, K=0.001677507064, L=0.001677507064, M=0.001677507064, N=0.001677507064, O=0.001677507064, P=0.001677507064, Q=0.001677507064, R=0.001677507064
[47] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A36   <- as written in A47  (pattern 1 of 2 in this row)  fmt 0%
        values: A=Share of household income from user of c…, B=0.5
    C:R  =$B$47   <- as written in C47  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5, R=0.5
[48] T="Calculated. Formula: Household size-unwanted births averted*lifetime years when want to avoid pregnancy"
    A  =Model!A37   <- as written in A48  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Household size with contraception
    B:R  =B16-(B28*'Pregnancies averted'!$C$15)   <- as written in B48  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: B=3.855151657, C=3.848789524, D=3.650017863, E=3.558142431, F=5.004021011, G=3.721350674, H=4.192232449, I=4.96748123, J=4.958645397, K=3.775666823, L=3.915170818, M=3.855151657, N=3.855151657, O=3.855151657, P=3.855151657, Q=3.855151657, R=4.320151657
[49] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A38   <- as written in A49  (pattern 1 of 2 in this row)
        values: A=Duration of benefits, B=15
    C:R  =$B$49   <- as written in C49  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=15, D=15, E=15, F=15, G=15, H=15, I=15, J=15, K=15, L=15, M=15, N=15, O=15, P=15, Q=15, R=15
[50] T="Source: GiveWell's moral weights"
    A:B  =Model!A39   <- as written in A50  (pattern 1 of 2 in this row)
        values: A=Units of value per increase in ln(consum…, B=1.44
    C:R  =$B$50   <- as written in C50  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.44, D=1.44, E=1.44, F=1.44, G=1.44, H=1.44, I=1.44, J=1.44, K=1.44, L=1.44, M=1.44, N=1.44, O=1.44, P=1.44, Q=1.44, R=1.44
[51] T="Source: GiveWell's moral weights"
    A:B  =Model!A40   <- as written in A51  (pattern 1 of 2 in this row)  fmt 0%
        values: A=Discount rate, B=0.04
    C:R  =$B$51   <- as written in C51  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04
[52] T="Calculated. Multiply benefits for low-income countries by ratio of target country's averted pregnancies per year of use and low-income countries averted pregnancies per year of use."
    A:B  =Model!A41   <- as written in A52  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value from increases in income …, B=0.05172685967
    C:R  =pv(C51,C49,-ln(1+C46)*C47*C48*C50)*(C19/$B$19)   <- as written in C52  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.05513265582, D=0.04771579833, E=0.03638891829, F=0.06136142083, G=0.05356735553, H=0.07151720986, I=0.06544031482, J=0.06382470772, K=0.05572640088, L=0.0525321724, M=0.05172685967, N=0.05172685967, O=0.05172685967, P=0.05172685967, Q=0.05172685967, R=0.05796604087
[54]
    A  =Model!A43   <- as written in A54
        values: A=Reduction in maternal mortality due to f…
[55] T="See above"
    A:B  =Model!A47   <- as written in A55  (pattern 1 of 2 in this row)
        values: A=Maternal mortality ratio (Ratio of mater…, B=0.00347745
    C:R  =C5   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.00672885, D=0.00308825, E=0.00158995, F=0.00238355, G=0.003076, H=0.00478125, I=0.0075767, J=0.00438135, K=0.00347745, L=0.00347745, M=0.003825195, N=0.00347745, O=0.00347745, P=0.00347745, Q=0.00347745, R=0.00347745
[56] T="Calculated. Assumes that differences in deaths per pregnancy outcome is proportional to difference in MMR between this column and "low-income countries" column" | X:Y="Assume that differences in deaths per pregnancy outcome is proportional to difference in MMR between this column and "low-income countries" column"
    A:B  =Model!A48   <- as written in A56  (pattern 1 of 2 in this row)
        values: A=Maternal deaths per birth, B=0.0030949305
    C:R  =$B56*(C$55/$B$55)   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.0059886765, D=0.0027485425, E=0.0014150555, F=0.0021213595, G=0.00273764, H=0.0042553125, I=0.006743263, J=0.0038994015, K=0.0030949305, L=0.0030949305, M=0.00340442355, N=0.0030949305, O=0.0030949305, P=0.0030949305, Q=0.0030949305, R=0.0030949305
[57] T="Calculated. Assume that differences in deaths per pregnancy outcome is proportional to difference in MMR between this column and "low-income countries" column" | W:Y="Assume that differences in deaths per pregnancy outcome is proportional to difference in MMR between this column and "low-income countries" column"
    A:B  =Model!A49   <- as written in A57  (pattern 1 of 2 in this row)
        values: A=Maternal deaths per abortion, B=0.001139507676
    C:R  =$B57*(C$55/$B$55)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.002204942193, D=0.001011972733, E=0.0005210025248, F=0.0007810532206, G=0.001007958594, H=0.001566743182, I=0.002482769792, J=0.001435702011, K=0.001139507676, L=0.001139507676, M=0.001253458444, N=0.001139507676, O=0.001139507676, P=0.001139507676, Q=0.001139507676, R=0.001139507676
[58] T="Calculated. Assumes that differences in deaths per pregnancy outcome is proportional to difference in MMR between this column and "low-income countries" column" | W:Y="Assume that differences in deaths per pregnancy outcome is proportional to difference in MMR between this column and "low-income countries" column"
    A:B  =Model!A50   <- as written in A58  (pattern 1 of 2 in this row)
        values: A=Maternal deaths per miscarriage, B=0.000704058291
    C:R  =$B58*(C$55/$B$55)   <- as written in C58  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.001362349604, D=0.0006252593185, E=0.0003219075701, F=0.0004825829672, G=0.000622779135, H=0.0009680307995, I=0.001534008671, J=0.0008870654626, K=0.000704058291, L=0.000704058291, M=0.0007744641201, N=0.000704058291, O=0.000704058291, P=0.000704058291, Q=0.000704058291, R=0.000704058291
[59] T="Calculated. Assumes that differences in deaths per pregnancy outcome is proportional to difference in MMR between this column and "low-income countries" column"
    A:B  =Model!A51   <- as written in A59  (pattern 1 of 2 in this row)
        values: A=Maternal deaths averted per year of mode…, B=0.0003086182748
    C:R  =C28*C56+C57*C25+C58*C26   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0.0000
        values: C=0.0006413159886, D=0.0002656909023, E=0.0001090512767, F=0.0001937418082, G=0.0002924092849, H=0.0005368283614, I=0.0006579278437, J=0.000376063101, K=0.0003394801023, L=0.0003098191114, M=0.0003394801023, N=0.0003086182748, O=0.0003086182748, P=0.0003086182748, Q=0.0003086182748, R=0.0003086182748
[60] T="Source: GiveWell's Facility-based MNH BOTEC"
    A:B  =Model!A52   <- as written in A60  (pattern 1 of 4 in this row)
        values: A=Units of value per maternal death averte…, B=125
    C:E,G:J,L:R  =B60   <- as written in C60  (pattern 2 of 4 in this row)  fmt 0
        values: C=125, D=125, E=125, G=125, H=125, I=125, J=125, L=125, M=125, N=125, O=125, P=125, Q=125, R=125
    F  =C60   <- as written in F60  (pattern 3 of 4 in this row)  fmt 0
        values: F=125
    K  =I60   <- as written in K60  (pattern 4 of 4 in this row)  fmt 0
        values: K=125
[61] T="Calculated"
    A:B  =Model!A53   <- as written in A61  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value from less maternal mortal…, B=0.03857728435
    C:R  =C60*C59   <- as written in C61  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.08016449857, D=0.03321136278, E=0.01363140958, F=0.02421772603, G=0.03655116061, H=0.06710354517, I=0.08224098046, J=0.04700788762, K=0.04243501279, L=0.03872738893, M=0.04243501279, N=0.03857728435, O=0.03857728435, P=0.03857728435, Q=0.03857728435, R=0.03857728435
[63]
    A  =Model!A57   <- as written in A63  (pattern 1 of 2 in this row)
        values: A=Maternal deaths per birth
    B  =Model!B55   <- as written in B63  (pattern 2 of 2 in this row)
        values: B=
[64] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A58   <- as written in A64  (pattern 1 of 4 in this row)
        values: A=Reduction in maternal mortality due to i…, B=0.2699351842
    C:E,G:J,L:R  =B64   <- as written in C64  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2699351842, D=0.2699351842, E=0.2699351842, G=0.2699351842, H=0.2699351842, I=0.2699351842, J=0.2699351842, L=0.2699351842, M=0.2699351842, N=0.2699351842, O=0.2699351842, P=0.2699351842, Q=0.2699351842, R=0.2699351842
    F  =C64   <- as written in F64  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.2699351842
    K  =I64   <- as written in K64  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.2699351842
[65] T="Calculated"
    A:B  =Model!A59   <- as written in A65  (pattern 1 of 2 in this row)
        values: A=Maternal deaths averted per year of mode…, B=8.21145615e-05
    C:R  =C64*C27*C56   <- as written in C65  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.0001501680335, D=7.798251892e-05, E=2.087088072e-05, F=4.928280361e-05, G=8.029285891e-05, H=0.0001573494042, I=0.0001873911757, J=8.347975665e-05, K=9.032601765e-05, L=7.59140742e-05, M=9.032601765e-05, N=8.21145615e-05, O=8.21145615e-05, P=8.21145615e-05, Q=8.21145615e-05, R=8.21145615e-05
[66] T="Source: GiveWell's Facility-based MNH BOTEC"
    A:B  =Model!A60   <- as written in A66  (pattern 1 of 4 in this row)
        values: A=Units of value per maternal death averte…, B=125
    C:E,G:J,L:R  =B66   <- as written in C66  (pattern 2 of 4 in this row)
        values: C=125, D=125, E=125, G=125, H=125, I=125, J=125, L=125, M=125, N=125, O=125, P=125, Q=125, R=125
    F  =C66   <- as written in F66  (pattern 3 of 4 in this row)
        values: F=125
    K  =I66   <- as written in K66  (pattern 4 of 4 in this row)
        values: K=125
[67] T="Calculated"
    A:B  =Model!A61   <- as written in A67  (pattern 1 of 2 in this row)  fmt 0.000
        values: A=Units of value from less maternal mortal…, B=0.01026432019
    C:R  =C66*C65   <- as written in C67  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.01877100419, D=0.009747814865, E=0.00260886009, F=0.006160350451, G=0.01003660736, H=0.01966867552, I=0.02342389696, J=0.01043496958, K=0.01129075221, L=0.009489259276, M=0.01129075221, N=0.01026432019, O=0.01026432019, P=0.01026432019, Q=0.01026432019, R=0.01026432019
[69]
    A:B  =Model!A63   <- as written in A69
        values: A=Reduction in maternal morbidity due to f…, B=
[70] T="Source: GiveWell's moral weights"
    A:B  =Model!A64   <- as written in A70  (pattern 1 of 4 in this row)
        values: A=Units of value per DALY, B=2.3
    C:E,G:J,L:R  =B70   <- as written in C70  (pattern 2 of 4 in this row)
        values: C=2.3, D=2.3, E=2.3, G=2.3, H=2.3, I=2.3, J=2.3, L=2.3, M=2.3, N=2.3, O=2.3, P=2.3, Q=2.3, R=2.3
    F  =C70   <- as written in F70  (pattern 3 of 4 in this row)
        values: F=2.3
    K  =I70   <- as written in K70  (pattern 4 of 4 in this row)
        values: K=2.3
[71] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A  =Model!A65   <- as written in A71  (pattern 1 of 5 in this row)
        values: A=Number of unwanted births averted per ye…
    B  =Model!B66   <- as written in B71  (pattern 2 of 5 in this row)  fmt 0.00
        values: B=0.1055095911
    C:E,G:J,L:R  =B71   <- as written in C71  (pattern 3 of 5 in this row)  fmt 0.00
        values: C=0.1055095911, D=0.1055095911, E=0.1055095911, G=0.1055095911, H=0.1055095911, I=0.1055095911, J=0.1055095911, L=0.1055095911, M=0.1055095911, N=0.1055095911, O=0.1055095911, P=0.1055095911, Q=0.1055095911, R=0.1055095911
    F  =C71   <- as written in F71  (pattern 4 of 5 in this row)  fmt 0.00
        values: F=0.1055095911
    K  =I71   <- as written in K71  (pattern 5 of 5 in this row)  fmt 0.00
        values: K=0.1055095911
[72] T="Calculated"
    A:B  =Model!A67   <- as written in A72  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…, B=0.01192613062
    C:R  =C71*C28*C70   <- as written in C72  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.01127137566, D=0.01275337375, E=0.006629756641, F=0.01044266672, G=0.0131835044, H=0.01662125943, I=0.01249134842, J=0.00962306689, K=0.01311874369, L=0.01102558607, M=0.01192613062, N=0.01192613062, O=0.01192613062, P=0.01192613062, Q=0.01192613062, R=0.01192613062
[73] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A69   <- as written in A73  (pattern 1 of 4 in this row)
        values: A=DALY loss from mistimed births, B=0.01899172639
    C:E,G:J,L:R  =B73   <- as written in C73  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: C=0.01899172639, D=0.01899172639, E=0.01899172639, G=0.01899172639, H=0.01899172639, I=0.01899172639, J=0.01899172639, L=0.01899172639, M=0.01899172639, N=0.01899172639, O=0.01899172639, P=0.01899172639, Q=0.01899172639, R=0.01899172639
    F  =C73   <- as written in F73  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: F=0.01899172639
    K  =I73   <- as written in K73  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: K=0.01899172639
[74] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A70   <- as written in A74  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…, B=0.004293407025
    C:R  =C27*C73*C70   <- as written in C74  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.004057695238, D=0.004591214548, E=0.002386712391, F=0.003759360018, G=0.004746061585, H=0.005983653396, I=0.004496885431, J=0.00346430408, K=0.004722747727, L=0.003969210984, M=0.004293407025, N=0.004293407025, O=0.004293407025, P=0.004293407025, Q=0.004293407025, R=0.004293407025
[75] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A72   <- as written in A75  (pattern 1 of 4 in this row)
        values: A=DALY loss per abortion, B=0.05445
    C:E,G:J,L:R  =B75   <- as written in C75  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.05445, D=0.05445, E=0.05445, G=0.05445, H=0.05445, I=0.05445, J=0.05445, L=0.05445, M=0.05445, N=0.05445, O=0.05445, P=0.05445, Q=0.05445, R=0.05445
    F  =C75   <- as written in F75  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.05445
    K  =I75   <- as written in K75  (pattern 4 of 4 in this row)  fmt 0.00
        values: K=0.05445
[76] T="Calculated"
    A:B  =Model!A73   <- as written in A76  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…, B=0.0139422352
    C:R  =C25*C75*C70   <- as written in C76  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.01714671418, D=0.01182864522, E=0.01443599808, F=0.01344895616, G=0.01435524169, H=0.01546909052, I=0.01247821092, J=0.01618866736, K=0.01533645872, L=0.01533645872, M=0.0139422352, N=0.0139422352, O=0.0139422352, P=0.0139422352, Q=0.0139422352, R=0.0139422352
[77] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A75   <- as written in A77  (pattern 1 of 4 in this row)
        values: A=DALY loss per miscarriage, B=0.0363
    C:E,G:J,L:R  =B77   <- as written in C77  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.0363, D=0.0363, E=0.0363, G=0.0363, H=0.0363, I=0.0363, J=0.0363, L=0.0363, M=0.0363, N=0.0363, O=0.0363, P=0.0363, Q=0.0363, R=0.0363
    F  =C77   <- as written in F77  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.0363
    K  =I77   <- as written in K77  (pattern 4 of 4 in this row)  fmt 0.00
        values: K=0.0363
[78] T="Calculated"
    A:B  =Model!A76   <- as written in A78  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…, B=0.003516960231
    C:R  =C26*C77*C70   <- as written in C78  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003754720063, D=0.003426573216, E=0.002680640832, F=0.003214171857, G=0.003773048793, H=0.004471549256, I=0.003453042762, J=0.003373794252, K=0.003868656254, L=0.003516960231, M=0.003516960231, N=0.003516960231, O=0.003516960231, P=0.003516960231, Q=0.003516960231, R=0.003516960231
[79] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A77   <- as written in A79  (pattern 1 of 3 in this row)
        values: A=Additional morbidity benefits, B=0.3
    C:J,L:R  =B79   <- as written in C79  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3
    K  =I79   <- as written in K79  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.3
[80] T="Calculated"
    A  =Model!A78   <- as written in A80  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value from lower morbidity due …
    B:R  =(B76+B78+B74+B72)*(1+B79)   <- as written in B80  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.043782353, C=0.04709965669, D=0.04237974875, E=0.03397304032, F=0.04012470117, G=0.04687521342, H=0.05530921839, I=0.04279533379, J=0.04244478236, K=0.0481605883, L=0.0440026808, M=0.043782353, N=0.043782353, O=0.043782353, P=0.043782353, Q=0.043782353, R=0.043782353
[82]
    A:B  =Model!A80   <- as written in A82
        values: A=Reduction in child mortality due to fewe…, B=
[83] T="See above"
    A:B  =Model!A82   <- as written in A83  (pattern 1 of 2 in this row)
        values: A=Infant mortality rate, B=0.04714965242
    C:R  =C8   <- as written in C83  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.06470645827, D=0.0329937155, E=0.01883890296, F=0.05372313605, G=0.03964916282, H=0.04983519074, I=0.06622544795, J=0.06595, K=0.04714965242, L=0.04714965242, M=0.04714965242, N=0.05186461767, O=0.04714965242, P=0.04714965242, Q=0.04714965242, R=0.04714965242
[84] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A83   <- as written in A84  (pattern 1 of 3 in this row)
        values: A=Reduction in infant mortality due to imp…, B=0.1138664309
    C:J,L:R  =B84   <- as written in C84  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1138664309, D=0.1138664309, E=0.1138664309, F=0.1138664309, G=0.1138664309, H=0.1138664309, I=0.1138664309, J=0.1138664309, L=0.1138664309, M=0.1138664309, N=0.1138664309, O=0.1138664309, P=0.1138664309, Q=0.1138664309, R=0.1138664309
    K  =I84   <- as written in K84  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.1138664309
[85] T="Calculated"
    A:B  =Model!A84   <- as written in A85  (pattern 1 of 2 in this row)
        values: A=Infant deaths averted due to fewer misti…, B=0.0005276962226
    C:R  =C27*C84*C83   <- as written in C85  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.0006844322764, D=0.0003948773654, E=0.0001172085044, F=0.0005264761499, G=0.0004905359243, H=0.0007773309881, I=0.0007763188919, J=0.0005955719462, K=0.0005804658449, L=0.0004878497732, M=0.0005276962226, N=0.0005804658449, O=0.0005276962226, P=0.0005276962226, Q=0.0005276962226, R=0.0005276962226
[86] T="Source: GiveWell's moral weights"
    A:B  =Model!A85   <- as written in A86  (pattern 1 of 4 in this row)
        values: A=Units of value per infant death, B=84
    C:E,G:J,L:R  =B86   <- as written in C86  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=84, D=84, E=84, G=84, H=84, I=84, J=84, L=84, M=84, N=84, O=84, P=84, Q=84, R=84
    F  =C86   <- as written in F86  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=84
    K  =I86   <- as written in K86  (pattern 4 of 4 in this row)  fmt #,##0
        values: K=84
[87] T="See above"
    A:B  =Model!A86   <- as written in A87  (pattern 1 of 2 in this row)
        values: A=Under-5 mortality rate, B=0.06930822761
    C:R  =C11   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1116227043, D=0.04717830302, E=0.02282639761, F=0.0928493676, G=0.05967387354, H=0.06813905479, I=0.1153096324, J=0.1025, K=0.06930822761, L=0.06930822761, M=0.06930822761, N=0.06930822761, O=0.07623905037, P=0.06930822761, Q=0.06930822761, R=0.06930822761
[88] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A87   <- as written in A88  (pattern 1 of 4 in this row)
        values: A=Reduction in under-5 mortality due to im…, B=0.1128099174
    C:E,G:J,L:R  =B88   <- as written in C88  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.1128099174, D=0.1128099174, E=0.1128099174, G=0.1128099174, H=0.1128099174, I=0.1128099174, J=0.1128099174, L=0.1128099174, M=0.1128099174, N=0.1128099174, O=0.1128099174, P=0.1128099174, Q=0.1128099174, R=0.1128099174
    F  =C88   <- as written in F88  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.1128099174
    K  =I88   <- as written in K88  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.1128099174
[89] T="Calculated"
    A:B  =Model!A88   <- as written in A89  (pattern 1 of 2 in this row)
        values: A=Under-5 deaths averted due to fewer mist…, B=0.0002408002097
    C:R  =C88*C87*C27-C85   <- as written in C89  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.0004853013243, D=0.0001645257794, E=2.349096706e-05, F=0.000374986772, G=0.0002408937892, H=0.0002756427362, I=0.0005628409292, J=0.0003214819723, K=0.0002648802306, L=0.0002226173367, M=0.0002408002097, N=0.0001880305874, O=0.0003176498529, P=0.0002408002097, Q=0.0002408002097, R=0.0002408002097
[90] T="Source: GiveWell's moral weights"
    A:B  =Model!A89   <- as written in A90  (pattern 1 of 3 in this row)
        values: A=Units of value per under-5 death, B=116
    C:J,L:R  =B90   <- as written in C90  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=116, D=116, E=116, F=116, G=116, H=116, I=116, J=116, L=116, M=116, N=116, O=116, P=116, Q=116, R=116
    K  =I90   <- as written in K90  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=116
[91] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A90   <- as written in A91  (pattern 1 of 4 in this row)
        values: A=Additional benefits from long-term incom…, B=0.25
    C:E,G:J,L:R  =B91   <- as written in C91  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.25, D=0.25, E=0.25, G=0.25, H=0.25, I=0.25, J=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25
    F  =C91   <- as written in F91  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.25
    K  =I91   <- as written in K91  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.25
[92] T="Calculated"
    A:B  =Model!A91   <- as written in A92  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value from fewer child deaths d…, B=0.09032413378
    C:R  =(1+C91)*(C85*C86+C89*C90)   <- as written in C92  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.1422340811, D=0.06531836138, E=0.01571308318, F=0.1096530777, G=0.08643587148, H=0.1215879505, I=0.1631254184, J=0.1091499403, K=0.09935654716, L=0.08350374, M=0.09032413378, N=0.08821334889, O=0.101467332, P=0.09032413378, Q=0.09032413378, R=0.09032413378
[94]
    A:B  =Model!A93   <- as written in A94
        values: A=Reduction in child morbidity due to fewe…, B=
[95] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A94   <- as written in A95  (pattern 1 of 4 in this row)  fmt 0%
        values: A=Additional benefit from reduced child mo…, B=0.07
    C:E,G:J,L:R  =B95   <- as written in C95  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.07, D=0.07, E=0.07, G=0.07, H=0.07, I=0.07, J=0.07, L=0.07, M=0.07, N=0.07, O=0.07, P=0.07, Q=0.07, R=0.07
    F  =C95   <- as written in F95  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.07
    K  =I95   <- as written in K95  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.07
[96] T="Calculated"
    A:B  =Model!A95   <- as written in A96  (pattern 1 of 2 in this row)  fmt 0.000
        values: A=Units of value from lower child morbidit…, B=0.006322689365
    C:R  =C92*(C95)   <- as written in C96  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.009956385674, D=0.004572285296, E=0.001099915823, F=0.007675715438, G=0.006050511004, H=0.008511156535, I=0.01141877929, J=0.007640495823, K=0.006954958301, L=0.0058452618, M=0.006322689365, N=0.006174934422, O=0.007102713243, P=0.006322689365, Q=0.006322689365, R=0.006322689365
[98]
    A:B  =Model!A97   <- as written in A98
        values: A=Reduction in healthcare spending due to …, B=
[99] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A99   <- as written in A99  (pattern 1 of 4 in this row)  fmt 0%
        values: A=Additional benefit from medical costs av…, B=0.2
    C:E,G:J,L:R  =B99   <- as written in C99  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2, D=0.2, E=0.2, G=0.2, H=0.2, I=0.2, J=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2
    F  =C99   <- as written in F99  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.2
    K  =I99   <- as written in K99  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.2
[100] T="Calculated"
    A:B  =Model!A100   <- as written in A100  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value from medical costs averte…, B=0.03785415614
    C:R  =sum(C61,C67,C80,C92,C96)*C99   <- as written in C100  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.05964512523, D=0.03104591461, E=0.0134052618, F=0.03756631415, G=0.03718987278, H=0.05443610922, I=0.06460088178, J=0.04333561514, K=0.04163957175, L=0.03631366616, M=0.03883098823, N=0.03740244817, O=0.04023880057, P=0.03785415614, Q=0.03785415614, R=0.03785415614
[102]
    A  =Model!A102   <- as written in A102
        values: A=Improvements in subjective well-being no…
[103] T="Source: Refer to 'Model' sheet. We assume that this does not vary by country"
    A:B  =Model!A103   <- as written in A103  (pattern 1 of 4 in this row)  fmt 0.00
        values: A=DALY improvement per year of modern cont…, B=0.1
    C:E,G:J,L:R  =B103   <- as written in C103  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.1, D=0.1, E=0.1, G=0.1, H=0.1, I=0.1, J=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1
    F  =C103   <- as written in F103  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.1
    K  =I103   <- as written in K103  (pattern 4 of 4 in this row)  fmt 0.00
        values: K=0.1
[104] T="Source: GiveWell's moral weights"
    A:B  =Model!A104   <- as written in A104  (pattern 1 of 4 in this row)
        values: A=Units of value per DALY, B=2.3
    C:E,G:J,L:R  =B104   <- as written in C104  (pattern 2 of 4 in this row)
        values: C=2.3, D=2.3, E=2.3, G=2.3, H=2.3, I=2.3, J=2.3, L=2.3, M=2.3, N=2.3, O=2.3, P=2.3, Q=2.3, R=2.3
    F  =C104   <- as written in F104  (pattern 3 of 4 in this row)
        values: F=2.3
    K  =I104   <- as written in K104  (pattern 4 of 4 in this row)
        values: K=2.3
[105] T="Calculated. Multiply benefits for low-income countries by ratio of target country's averted pregnancies per year of use and low-income countries averted pregnancies per year of use."
    A:B  =Model!A105   <- as written in A105  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value from improvements in subj…, B=0.23
    C:R  =C103*C104*(C19/$B$19)   <- as written in C105  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.2455488712, D=0.2240889257, E=0.1753068988, F=0.2101984323, G=0.2467475222, H=0.2924276254, I=0.2258199648, J=0.2206373195, K=0.253, L=0.23, M=0.23, N=0.23, O=0.23, P=0.23, Q=0.23, R=0.23
[107] H="DRC"
    B:G,I:R  =B1   <- as written in B107
        values: B=Low-income countries, C=Nigeria, D=Malawi, E=Indonesia, F=Burkina Faso, G=Togo, I=Chad, J=Sierra Leone, K=10% higher unintended pregnancies, L=10% higher % of unintended pregnancies t…, M=10% higher Maternal mortality ratio, N=10% higher neonatal mortality, O=10% higher under-5 mortality, P=10% higher under-20 mortality, Q=10% higher total fertility rate, R=10% higher household size
[108] A="Units of value per year of modern contraception"
    B  =Model!B106   <- as written in B108  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.699701628
    C:R  =sum(C43,C52,C61,C67, C80,C92,C96,C100, C105)   <- as written in C108  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.8583553027, D=0.622977473, E=0.3455210838, F=0.6640305708, G=0.7138770735, H=1.049923815, I=0.9357251572, J=0.6789461103, K=0.76122562, L=0.6772939128, M=0.7029897946, N=0.6944185543, O=0.7114366686, P=0.6950414831, Q=0.7199955186, R=0.7033679833
[110] A="Breakdown of benefits (units of value coming from each benefit):" | K="Differences between best-guess and alternative scenario estimates"
[111] A="Health effects to women and newborns"
    B  =Model!B111   <- as written in B111  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.2271249368
    C:J  =sum(C61,C67,C80,C92,C96,C100)   <- as written in C111  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.3578707514, D=0.1862754877, E=0.0804315708, F=0.2253978849, G=0.2231392367, H=0.3266166553, I=0.3876052907, J=0.2600136909
    K:R  =sum(K61,K67,K80,K92,K96,K100)-$B111   <- as written in K111  (pattern 3 of 3 in this row)  fmt 0.000
        values: K=0.02271249368, L=-0.009242939854, M=0.005860992545, N=-0.002710247799, O=0.01430786658, P=0, Q=0, R=0
[112] A="Increased resources for existing children"
    B  =Model!B113   <- as written in B112  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.1908498315
    C:J  =sum(C43)   <- as written in C112  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.1998030243, D=0.1648972613, E=0.05339369586, F=0.1670728327, G=0.1904229592, H=0.3593623249, I=0.256859587, J=0.1344703923
    K:R  =sum(K43)-$B112   <- as written in K112  (pattern 3 of 3 in this row)  fmt 0.000
        values: K=0.0118119571, L=-0.01397008811, M=-0.002572825924, N=-0.002572825924, O=-0.002572825924, P=-0.004660144871, Q=0.02029389057, R=-0.002572825924
[113] A="Economic benefits for women"
    B  =Model!B112   <- as written in B113  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.05172685967
    C:J  =C52   <- as written in C113  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.05513265582, D=0.04771579833, E=0.03638891829, F=0.06136142083, G=0.05356735553, H=0.07151720986, I=0.06544031482, J=0.06382470772
    K:R  =K52-$B113   <- as written in K113  (pattern 3 of 3 in this row)  fmt 0.000
        values: K=0.003999541209, L=0.0008053127281, M=0, N=0, O=0, P=0, Q=0, R=0.006239181202
[114] A="Subjective well-being benefits for women"
    B  =Model!B114   <- as written in B114  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.23
    C:J  =C105   <- as written in C114  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.2455488712, D=0.2240889257, E=0.1753068988, F=0.2101984323, G=0.2467475222, H=0.2924276254, I=0.2258199648, J=0.2206373195
    K:R  =K105-$B114   <- as written in K114  (pattern 3 of 3 in this row)  fmt 0.000
        values: K=0.023, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[116] A="Units of value per unintended pregnancy averted"
    B:R  =B108/B2   <- as written in B116  fmt 0.00
        values: B=2.325454913, C=2.672095821, D=2.125077747, E=1.50660159, F=2.414801721, G=2.211533436, H=2.744493867, I=3.167443274, J=2.352226873, K=2.299935998, L=2.250982982, M=2.336383119, N=2.307896644, O=2.364456263, P=2.309966945, Q=2.392901559, R=2.337640027
[117]
    J  =J113/J108   <- as written in J117  fmt 0%
        values: J=0.09400555765
[118] A="Parameters to adjust across locations" | B="Effect of increasing parameter by 10% on units of value per year of modern contraception"
[119] A="Unintended pregnancies averted per year of modern contraception use"
    B  =K108-$B108   <- as written in B119  fmt 0.00
        values: B=0.06152399199
[120] A="% of unintended pregnancies that result in abortion"
    B  =L108-$B108   <- as written in B120  fmt 0.00
        values: B=-0.02240771523
[121] A="Maternal mortality ratio (Ratio of maternal deaths to live births)"
    B  =M108-$B108   <- as written in B121  fmt 0.000
        values: B=0.003288166621
[122] A="Neonatal mortality rate"
    B  =M108-$B108   <- as written in B122  fmt 0.000
        values: B=0.003288166621
[123] A="Under-5 mortality rate"
    B  =O108-$B108   <- as written in B123  fmt 0.00
        values: B=0.01173504065
[124] A="Under-20 mortality rate"
    B  =P108-$B108   <- as written in B124  fmt 0.000
        values: B=-0.004660144871
[125] A="Total fertility rate"
    B  =Q108-$B108   <- as written in B125  fmt 0.00
        values: B=0.02029389057
[126] A="Household size"
    B  =R108-$B108   <- as written in B126  fmt 0.000
        values: B=0.003666355277
[128] A="Driver of differences between low-income countries estimate and DRC estimate" | B="Units of value" | C="%"
[129] A="Unintended pregnancies averted per year of modern contraception use"
    B  =(B119*(($H2/$B2-1)/0.1))   <- as written in B129  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.1669911619
    C  =B129/$B$138   <- as written in C129  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4768149132
[130]
    A  =A120   <- as written in A130  (pattern 1 of 3 in this row)
        values: A=% of unintended pregnancies that result …
    B  =B120*(($H4/$B4-1)/0.1)   <- as written in B130  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.02853545032
    C  =B130/$B$138   <- as written in C130  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.08147813401
[131]
    A  =A121   <- as written in A131  (pattern 1 of 3 in this row)
        values: A=Maternal mortality ratio (Ratio of mater…
    B  =B121*(($H5/$B5-1)/0.1)   <- as written in B131  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.01232832
    C  =B131/$B$138   <- as written in C131  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.03520142483
[132]
    A  =A122   <- as written in A132  (pattern 1 of 3 in this row)
        values: A=Neonatal mortality rate
    B  =B122*(($H8/$B8-1)/0.1)   <- as written in B132  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.00187286586
    C  =B132/$B$138   <- as written in C132  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.005347650512
[133]
    A  =A123   <- as written in A133  (pattern 1 of 3 in this row)
        values: A=Under-5 mortality rate
    B  =B123*(($H11/$B11-1)/0.1)   <- as written in B133  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.001979604882
    C  =B133/$B$138   <- as written in C133  (pattern 3 of 3 in this row)  fmt 0%
        values: C=-0.005652425667
[134]
    A  =A124   <- as written in A134  (pattern 1 of 3 in this row)
        values: A=Under-20 mortality rate
    B  =B124*(($H14/$B14-1)/0.1)   <- as written in B134  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.006910836081
    C  =B134/$B$138   <- as written in C134  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.01973271919
[135]
    A  =A125   <- as written in A135  (pattern 1 of 3 in this row)
        values: A=Total fertility rate
    B  =B125*(($H15/$B15-1)/0.1)   <- as written in B135  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.07215605535
    C  =B135/$B$138   <- as written in C135  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.2060293663
[136]
    A  =A126   <- as written in A136  (pattern 1 of 3 in this row)
        values: A=Household size
    B  =B126*(($H16/$B16-1)/0.1)   <- as written in B136  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.005125012753
    C  =B136/$B$138   <- as written in C136  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.01463360386
[137] A="Interactions"
    B  =H108-B108- sum(B129:B136)   <- as written in B137  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.05828209006
    C  =B137/$B$138   <- as written in C137  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1664146138
[138] A="Total"
    B:C  =sum(B129:B137)   <- as written in B138  fmt 0.00
        values: B=0.3502221875, C=1
[139] A="Driver of differences between low-income countries esitmate and Indonesia estimate" | B="Units of value" | C="%"
[140]
    A  =A129   <- as written in A140  (pattern 1 of 3 in this row)
        values: A=Unintended pregnancies averted per year …
    B  =(B119*(($E2/$B2-1)/0.1))   <- as written in B140  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.1463016487
    C  =B140/$B$149   <- as written in C140  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.4130708224
[141]
    A  =A130   <- as written in A141  (pattern 1 of 3 in this row)
        values: A=% of unintended pregnancies that result …
    B  =(B120*(($E4/$B4-1)/0.1))   <- as written in B141  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.08032016188
    C  =B141/$B$149   <- as written in C141  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.2267774534
[142]
    A  =A131   <- as written in A142  (pattern 1 of 3 in this row)
        values: A=Maternal mortality ratio (Ratio of mater…
    B  =(B121*(($E5/$B5-1)/0.1))   <- as written in B142  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.0178476024
    C  =B142/$B$149   <- as written in C142  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.05039125579
[143]
    A  =A132   <- as written in A143  (pattern 1 of 3 in this row)
        values: A=Neonatal mortality rate
    B  =(B122*(($E8/$B8-1)/0.1))   <- as written in B143  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.01974361562
    C  =B143/$B$149   <- as written in C143  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.05574449511
[144]
    A  =A133   <- as written in A144  (pattern 1 of 3 in this row)
        values: A=Under-5 mortality rate
    B  =(B123*(($E11/$B11-1)/0.1))   <- as written in B144  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.07870150247
    C  =B144/$B$149   <- as written in C144  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.2222073001
[145]
    A  =A134   <- as written in A145  (pattern 1 of 3 in this row)
        values: A=Under-20 mortality rate
    B  =(B124*(($E14/$B14-1)/0.1))   <- as written in B145  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.03156571075
    C  =B145/$B$149   <- as written in C145  (pattern 3 of 3 in this row)  fmt 0%
        values: C=-0.08912322052
[146]
    A  =A135   <- as written in A146  (pattern 1 of 3 in this row)
        values: A=Total fertility rate
    B  =(B125*(($E15/$B15-1)/0.1))   <- as written in B146  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.1037243296
    C  =B146/$B$149   <- as written in C146  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.29285722
[147]
    A  =A136   <- as written in A147  (pattern 1 of 3 in this row)
        values: A=Household size
    B  =(B126*(($E16/$B16-1)/0.1))   <- as written in B147  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=-0.005125012753
    C  =B147/$B$149   <- as written in C147  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.01447005725
[148]
    A  =A137   <- as written in A148  (pattern 1 of 3 in this row)
        values: A=Interactions
    B  =E108-B108-sum(B140:B147)   <- as written in B148  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.06601761841
    C  =B148/$B$149   <- as written in C148  (pattern 3 of 3 in this row)  fmt 0%
        values: C=-0.1863953836
[149] A="Total"
    B  =sum(B140:B148)   <- as written in B149  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=-0.3541805442
    C  =B149/$B$149   <- as written in C149  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
[151] A="Cost-effectiveness of modern contraception (in terms of our benchmark)"
[152] A="Value generated per dollar donated, our benchmark"
    B:R  entered values: B=0.00333, C=0.00333, D=0.00333, E=0.00333, F=0.00333, G=0.00333, H=0.00333, I=0.00333, J=0.00333, K=0.00333, L=0.00333, M=0.00333, N=0.00333, O=0.00333, P=0.00333, Q=0.00333, R=0.00333  fmt 0.00000
[153] B="Low-income countries" | C="Nigeria" | D="Malawi" | E="Indonesia" | F="Burkina Faso" | G="Togo" | H="DRC" | I="Chad" | J="Sierra Leone" | K="10% higher unintended pregnancies" | L="10% higher % of unintended pregnancies that result in abortion" | M="10% higher Maternal mortality ratio" | N="10% higher neonatal mortality" | O="10% higher under-5 mortality" | P="10% higher under-20 mortality" | Q="10% higher total fertility rate" | R="10% higher household size"
[154] A="If 1 year of modern contraception costs $30 (x benchmark)"
    B:R  =B108/30/B152   <- as written in B154  fmt 0.0
        values: B=7.0040203, C=8.592145172, D=6.236010741, E=3.458669507, F=6.646952661, G=7.145916652, H=10.5097479, I=9.366618191, J=6.796257361, K=7.619876076, L=6.779718846, M=7.036934881, N=6.951136679, O=7.121488175, P=6.957372203, Q=7.207162348, R=7.040720553
[155] A="If 1 year of modern contraception costs $60 (x benchmark)"
    B:R  =B108/60/B152   <- as written in B155  fmt 0.0
        values: B=3.50201015, C=4.296072586, D=3.11800537, E=1.729334754, F=3.32347633, G=3.572958326, H=5.254873951, I=4.683309095, J=3.39812868, K=3.809938038, L=3.389859423, M=3.51846744, N=3.47556834, O=3.560744087, P=3.478686102, Q=3.603581174, R=3.520360277
[156] B:R="cost per year of modern contraception"
[157] A="10x benchmark"
    B:R  =B108/(10*B152)   <- as written in B157  fmt "$"#,##0
        values: B=21.0120609, C=25.77643552, D=18.70803222, E=10.37600852, F=19.94085798, G=21.43774996, H=31.52924371, I=28.09985457, J=20.38877208, K=22.85962823, L=20.33915654, M=21.11080464, N=20.85341004, O=21.36446452, P=20.87211661, Q=21.62148704, R=21.12216166
[158] A="6x benchmark"
    B:J  =B108/(6*B152)   <- as written in B158  fmt "$"#,##0
        values: B=35.0201015, C=42.96072586, D=31.1800537, E=17.29334754, F=33.2347633, G=35.72958326, H=52.54873951, I=46.83309095, J=33.9812868
```
