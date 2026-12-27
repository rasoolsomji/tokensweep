# Optionality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="8x bar for future opportunities" | C="10x bar for future opportunities" | D="12x bar for future opportunities" | E="Notes"
[2] A="Costs"
[3] A="Total grant cost (millions)" | E="Cost of program"
    B  =Costs!B1/1000000   <- as written in B3  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=4.7879852
    C:D  =B3   <- as written in C3  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: C=4.7879852, D=4.7879852
[4] A="Grant cost going toward direct benefit (millions)" | E="No difference from row 3,since we expect to learn from the program rathern than surveys/study"
    B  =B3   <- as written in B4  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: B=4.7879852
    C:D  =B4   <- as written in C4  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: C=4.7879852, D=4.7879852
[6] A="Basic parameters"
[7] A="Cost-effectiveness of counterfactual opportunity" | E="Standard assumption. This is based on forecasted funds raised."
    B:D  entered values: B=8, C=10, D=12
[8] A="Weight on different scenario" | E="Standard assumption. These are rough guesses."
    B:D  entered values: B=0.15, C=0.5, D=0.35  fmt 0%
[9] A="Units of value per dollar, GiveDirectly" [note] | E="Top charities cost-effectiveness analysis"
    B:D  entered values: B=0.00335, C=0.00335, D=0.00335  fmt #,##0.00000
[10] A="Discount rate for opportunities getting worse over time" | E="This assumes that cost effectiveness of opportunities decays over 10-year period. Using similar value to other value of information BOTECs. The value here is subjective."
    B:D  entered values: B=0.04, C=0.04, D=0.04  fmt 0%
[12] A="Optionality/value of information benefits"
[13] A="Probability that we conclude program is above bar after the grant" | E="Subjective guess."
    B:D  entered values: B=0.5, C=0.3, D=0.1  fmt 0%
[14] A="Best guess on cost-effectiveness of this reallocated funding (x cash), conditional on program being above our bar" | E="Subjective guess."
    B:D  entered values: B=9, C=11, D=13  fmt #,##0.00
[15] A="Present-discounted expected value of future grantmaking opportunities"
    B  =(B14-B$7)*B$9*10^6*(L39*M39+L46*M46+L53*M53)*B13   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=144324.7917
    C  =((C14-C$7)*C$9*10^6*(L39*M39+L46*M46+L53*M53))*C13   <- as written in C15  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=86594.875
    D  =((D14-D$7)*D$9*10^6*(L39*M39+L46*M46+L53*M53))*D13   <- as written in D15  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=28864.95833
[17] A="Direct benefits"
[18] A="Cost-effectiveness from the program itself during grant period (x cash)" | E="Based on current CEA"
    B  ='Main CEA'!B63   <- as written in B18  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=8.737793073
    C:D  =B18   <- as written in C18  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=8.737793073, D=8.737793073
[19] A="Total units of value created by direct benefits" | E="Calculation"
    B:D  =B18*B4*10^6*B9   <- as written in B19  fmt #,##0
        values: B=140152.0201, C=140152.0201, D=140152.0201
[21] A="Cost-effectiveness"
[22] A="Total units of value" | E="Calculation"
    B:D  =B19+B15   <- as written in B22  fmt #,##0
        values: B=284476.8118, C=226746.8951, D=169016.9784
[23] A="Units of value per dollar" | E="Calculation"
    B:D  =B22/(B3*10^6)   <- as written in B23  fmt #,##0.0000
        values: B=0.05941472246, C=0.04735747619, D=0.03530022993
[24] A="Total cost-effectiveness from value of information and program itself (x cash)" | E="Calculation"
    B:D  =B23/B9   <- as written in B24  fmt #,##0
        values: B=17.73573805, C=14.13656006, D=10.53738207
[25] A="Weighted cost-effectiveness from value of information and program itself (x cash)" | E="Calculation"
    B  =sumproduct(B24:D24,B8:D8)   <- as written in B25  fmt #,##0
        values: B=13.41672446
[27] A="Ad hoc adjustments"
[28] A="Risk that we learn this is above/below our bar and are wrong" | E="Subjective guess. The learning is mostly about costs, so the room for error after gathering the information is smaller than (e.g.) it would be for an impact evaluation"
    B  entered values: B=-0.05  fmt 0%
[29] A="Benefit from influencing other funders/value to broader research community"
    B  entered values: B=0  fmt 0%
[30] A="Total downside adjustment" | E="Calculation"
    B  =sum(B28:B29)   <- as written in B30  fmt 0%
        values: B=-0.05
[32] A="Cost-effectiveness (x cash)"
    B  =B25*(1+B30)   <- as written in B32  fmt 0.00
        values: B=12.74588824
[34] B="2025-6" | C="2026-7" | D="2027-8" | E="2028-9" | F="2029-30" | G="2030-1" | H="2031-2" | I="2032-3" | J="2033-4" | K="2034-5" | L="Total over 10 years" | M="Probability scenario"
[35] B="Yr 1" | C="Yr 2" | D="Yr 3" | E="Yr 4" | F="Yr 5" | G="Yr 6" | H="Yr 7" | I="Yr 8" | J="Yr 9" | K="Yr 10"
[36] A="Best guess" [note]
[37] A="Taimaka estimated budget"
    B  entered values: B=0
    C  =(6.6-Costs!B1/1000000)/3   <- as written in C37  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: C=0.6040049333
    D  =($F$37-$C$37)/3*1+$C$37   <- as written in D37  (pattern 2 of 9 in this row)  fmt 0.0
        values: D=2.702288596
    E  =($F$37-$C$37)/3*2+$C$37   <- as written in E37  (pattern 3 of 9 in this row)  fmt 0.0
        values: E=4.800572258
    F  =110000* 'Treatment change'!B5*'Main CEA'!B57/1000000*0.7   <- as written in F37  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: F=6.898855921
    G  =($K$37-$F$37)/5*1+$F$37   <- as written in G37  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: G=10.59915137
    H  =($K$37-$F$37)/5*2+$F$37   <- as written in H37  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: H=14.29944682
    I  =($K$37-$F$37)/5*3+$F$37   <- as written in I37  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: I=17.99974227
    J  =($K$37-$F$37)/5* 4+$F$37   <- as written in J37  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: J=21.70003771
    K  =405000* 'Treatment change'!B5*'Main CEA'!B57/1000000*0.7   <- as written in K37  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: K=25.40033316
[38] A="Discount"
    B  entered values: B=1  fmt 0%
    C:K  =B38*(1-$B$10)   <- as written in C38  fmt 0%
        values: C=0.96, D=0.9216, E=0.884736, F=0.84934656, G=0.8153726976, H=0.7827577897, I=0.7514474781, J=0.721389579, K=0.6925339958
[39] A="Present-discounted expected value of budget"
    B:K  =B37*B38   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0, C=0.579844736, D=2.49042917, E=4.247239097, F=5.859519544, G=8.642258644, H=11.19300338, I=13.52586093, J=15.65418107, K=17.59059422
    L  =SUM(B39:K39)   <- as written in L39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: L=79.7829308
    M  entered values: M=0.7  fmt 0%
[41] B="2025-6" | C="2026-7" | D="2027-8" | E="2028-9" | F="2029-30" | G="2030-1" | H="2031-2" | I="2032-3" | J="2033-4" | K="2034-5"
[42] B="Yr 1" | C="Yr 2" | D="Yr 3" | E="Yr 4" | F="Yr 5" | G="Yr 6" | H="Yr 7" | I="Yr 8" | J="Yr 9" | K="Yr 10"
[43] A="Pessimistic scenario" [note]
[44] A="Taimaka estimated budget"
    B:K  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0
[45] A="Discount"
    B  entered values: B=1  fmt 0%
    C:K  =B45*(1-$B$10)   <- as written in C45  fmt 0%
        values: C=0.96, D=0.9216, E=0.884736, F=0.84934656, G=0.8153726976, H=0.7827577897, I=0.7514474781, J=0.721389579, K=0.6925339958
[46] A="Present-discounted expected value of budget"
    B:K  =B44*B45   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0
    L  =SUM(B46:K46)   <- as written in L46  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: L=0
    M  entered values: M=0.15  fmt 0%
[48] B="2025-6" | C="2026-7" | D="2027-8" | E="2028-9" | F="2029-30" | G="2030-1" | H="2031-2" | I="2032-3" | J="2033-4" | K="2034-5"
[49] B="Yr 1" | C="Yr 2" | D="Yr 3" | E="Yr 4" | F="Yr 5" | G="Yr 6" | H="Yr 7" | I="Yr 8" | J="Yr 9" | K="Yr 10"
[50] A="Optimistic scenario" [note]
[51] A="Taimaka estimated budget"
    B  entered values: B=0
    C  =C37   <- as written in C51  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: C=0.6040049333
    D  =($F$51-$C$51)/3*1+$C$51   <- as written in D51  (pattern 2 of 9 in this row)  fmt 0.0
        values: D=4.583794756
    E  =($F$51-$C$51)/3*2+$C$51   <- as written in E51  (pattern 3 of 9 in this row)  fmt 0.0
        values: E=8.563584579
    F  =140000* 'Treatment change'!B5*'Main CEA'!B57/1000000   <- as written in F51  (pattern 4 of 9 in this row)  fmt 0.0
        values: F=12.5433744
    G  =($K$51-$F$51)/5*1+$F$51   <- as written in G51  (pattern 5 of 9 in this row)  fmt 0.0
        values: G=24.54917561
    H  =($K$51-$F$51)/5*2+$F$51   <- as written in H51  (pattern 6 of 9 in this row)  fmt 0.0
        values: H=36.55497683
    I  =($K$51-$F$51)/5*3+$F$51   <- as written in I51  (pattern 7 of 9 in this row)  fmt 0.0
        values: I=48.56077804
    J  =($K$51-$F$51)/5*4+$F$51   <- as written in J51  (pattern 8 of 9 in this row)  fmt 0.0
        values: J=60.56657925
    K  =810000* 'Treatment change'!B5*'Main CEA'!B57/1000000   <- as written in K51  (pattern 9 of 9 in this row)  fmt "$"#,##0.0
        values: K=72.57238046
[52] A="Discount"
    B  entered values: B=1  fmt 0%
    C:K  =B52*(1-$B$10)   <- as written in C52  fmt 0%
        values: C=0.96, D=0.9216, E=0.884736, F=0.84934656, G=0.8153726976, H=0.7827577897, I=0.7514474781, J=0.721389579, K=0.6925339958
[53] A="Present-discounted expected value of budget"
    B:K  =B51*B52   <- as written in B53  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0, C=0.579844736, D=4.224425247, E=7.576511566, F=10.6536719, G=20.01672754, H=28.61369286, I=36.49087419, J=43.69209911, K=50.25884063
    L  =SUM(B53:K53)   <- as written in L53  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: L=202.1066878
    M  entered values: M=0.15  fmt 0%
```
