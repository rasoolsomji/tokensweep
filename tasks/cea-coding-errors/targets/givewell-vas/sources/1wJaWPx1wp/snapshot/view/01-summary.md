# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="Cost per output: "&B3&""   <- as written in A1
        values: A=Cost per output: Helen Keller Internatio…
[3] A="Organization:" | B="Helen Keller International"
[4] A="Estimated costs for years:" | B="2020-2022"
[5] A="Source data from years:" | B="2018-2019"
[7] A="Summary"
[8] B="Overall" | C="Guinea" | D="Burkina Faso" | E="Niger" | F="Mali" | G="Cote d'Ivoire" | H="Kenya" | I="DRC" | J="Nigeria" | K="Cameroon"
[9] A="Total cost per child covered per supplementation round"
    B  =sumproduct(C9:F9,$C$19:$F$19)/sum($C$19:$F$19)   <- as written in B9  (pattern 1 of 9 in this row)  fmt "$"#,##0.00
        values: B=1.100629024
    C  ='Cost per supplement Guinea 2018'!C51   <- as written in C9  (pattern 2 of 9 in this row)  fmt "$"#,##0.00
        values: C=1.383932116
    D  ='Cost per supplement Burkina Fas'!C52   <- as written in D9  (pattern 3 of 9 in this row)  fmt "$"#,##0.00
        values: D=1.421093047
    E  ='Cost per supplement Niger 2019'!C47   <- as written in E9  (pattern 4 of 9 in this row)  fmt "$"#,##0.00
        values: E=0.9991541388
    F  ='Cost per supplement Mali 2018-2'!C62   <- as written in F9  (pattern 5 of 9 in this row)  fmt "$"#,##0.00
        values: F=0.7780744449
    G  =B9   <- as written in G9  (pattern 6 of 9 in this row)  fmt "$"#,##0.00
        values: G=1.100629024
    H  =B9   <- as written in H9  (pattern 7 of 9 in this row)  fmt "$"#,##0.00
        values: H=1.100629024
    I  =$B9*(1+0.2)   <- as written in I9  (pattern 8 of 9 in this row)  fmt "$"#,##0.00
        values: I=1.320754829
    J:K  =$B9   <- as written in J9  (pattern 9 of 9 in this row)  fmt "$"#,##0.00
        values: J=1.100629024, K=1.100629024
[10] A="Percentage of costs covered by Helen Keller International"
    B  =sumproduct(C10:F10,$C$19:$F$19)/sum($C$19:$F$19)   <- as written in B10  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.4096277525
    C  ='Cost per supplement Guinea 2018'!C54   <- as written in C10  (pattern 2 of 6 in this row)  fmt #%
        values: C=0.4629153297
    D  ='Cost per supplement Burkina Fas'!C55   <- as written in D10  (pattern 3 of 6 in this row)  fmt #%
        values: D=0.5124843142
    E  ='Cost per supplement Niger 2019'!C50   <- as written in E10  (pattern 4 of 6 in this row)  fmt #%
        values: E=0.1825549584
    F  ='Cost per supplement Mali 2018-2'!C65   <- as written in F10  (pattern 5 of 6 in this row)  fmt #%
        values: F=0.4583374697
    G:K  =$B$10   <- as written in G10  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.4096277525, H=0.4096277525, I=0.4096277525, J=0.4096277525, K=0.4096277525
[11] A="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)"
    B  =sumproduct(C11:F11,$C$19:$F$19)/sum($C$19:$F$19)   <- as written in B11  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.05893638054
    C  ='Cost per supplement Guinea 2018'!C55   <- as written in C11  (pattern 2 of 6 in this row)  fmt #%
        values: C=0.0438413769
    D  ='Cost per supplement Burkina Fas'!C56   <- as written in D11  (pattern 3 of 6 in this row)  fmt #%
        values: D=0.042694945
    E  ='Cost per supplement Niger 2019'!C51   <- as written in E11  (pattern 4 of 6 in this row)  fmt #%
        values: E=0.06072485429
    F  ='Cost per supplement Mali 2018-2'!C66   <- as written in F11  (pattern 5 of 6 in this row)  fmt #%
        values: F=0.07797902873
    G:K  =$B$11   <- as written in G11  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.05893638054, H=0.05893638054, I=0.05893638054, J=0.05893638054, K=0.05893638054
[12] A="Percentage of total costs covered by other philanthropic actors"
    B  =sumproduct(C12:F12,$C$19:$F$19)/sum($C$19:$F$19)   <- as written in B12  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.2084139473
    C  ='Cost per supplement Guinea 2018'!C56   <- as written in C12  (pattern 2 of 6 in this row)  fmt #%
        values: C=0.1932432934
    D  ='Cost per supplement Burkina Fas'!C57   <- as written in D12  (pattern 3 of 6 in this row)  fmt #%
        values: D=0.0107316266
    E  ='Cost per supplement Niger 2019'!C52   <- as written in E12  (pattern 4 of 6 in this row)  fmt #%
        values: E=0.4567201873
    F  ='Cost per supplement Mali 2018-2'!C67   <- as written in F12  (pattern 5 of 6 in this row)  fmt #%
        values: F=0.1636835015
    G:K  =$B$12   <- as written in G12  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.2084139473, H=0.2084139473, I=0.2084139473, J=0.2084139473, K=0.2084139473
[13] A="Government financial costs as a percentage of total costs"
    B  =sumproduct(C13:F13,$C$19:$F$19)/sum($C$19:$F$19)   <- as written in B13  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.02302191966
    C  ='Cost per supplement Guinea 2018'!C57   <- as written in C13  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0
    D  ='Cost per supplement Burkina Fas'!C58   <- as written in D13  (pattern 3 of 6 in this row)  fmt #%
        values: D=0.1340891142
    E  ='Cost per supplement Niger 2019'!C53   <- as written in E13  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0
    F  ='Cost per supplement Mali 2018-2'!C68   <- as written in F13  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0
    G:K  =$B$13   <- as written in G13  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.02302191966, H=0.02302191966, I=0.02302191966, J=0.02302191966, K=0.02302191966
[14] A="In-kind government costs as a percentage of total costs"
    B  =sumproduct(C14:F14,$C$19:$F$19)/sum($C$19:$F$19)   <- as written in B14  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.3
    C  ='Cost per supplement Guinea 2018'!C58   <- as written in C14  (pattern 2 of 6 in this row)  fmt #%
        values: C=0.3
    D  ='Cost per supplement Burkina Fas'!C59   <- as written in D14  (pattern 3 of 6 in this row)  fmt #%
        values: D=0.3
    E  ='Cost per supplement Niger 2019'!C54   <- as written in E14  (pattern 4 of 6 in this row)  fmt #%
        values: E=0.3
    F  ='Cost per supplement Mali 2018-2'!C69   <- as written in F14  (pattern 5 of 6 in this row)  fmt #%
        values: F=0.3
    G:K  =$B$14   <- as written in G14  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.3, H=0.3, I=0.3, J=0.3, K=0.3
[16] A="Outputs"
[17] B="Overall" | C="Guinea" | D="Burkina Faso" | E="Niger" | F="Mali"
[18] A="Total estimated supplements delivered, 2018-19"
    B  =sum(C18:F18)   <- as written in B18  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=14939702.15
    C  ='Cost per supplement Guinea 2018'!C29   <- as written in C18  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=3083500.751
    D  ='Cost per supplement Burkina Fas'!C28   <- as written in D18  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=1759566.474
    E  =sum('Cost per supplement Niger 2019'!C38:C39)   <- as written in E18  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=6181147.968
    F  ='Cost per supplement Mali 2018-2'!C55   <- as written in F18  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=3915486.954
[19] A="Number of supplements effectively covered by Helen Keller International, 2018-19"
    B  =sum(C19:F19)   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5252163.578
    C:F  =C10*C18   <- as written in C19  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1427399.767, D=901750.2176, E=1128399.21, F=1794614.383
[22] A="Explanatory notes"
```
