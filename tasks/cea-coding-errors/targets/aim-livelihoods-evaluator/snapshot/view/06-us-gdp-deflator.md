# US GDP deflator

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year" | B="Quarter" | C="Value" | E="Year" | F="Average value" | G="Inflation factor" | I="Source"
[2]
    A  =year(B2)   <- as written in A2  (pattern 1 of 3 in this row)
        values: A=1947
    B  entered values: B=17168  fmt yyyy-mm-dd
    C  entered values: C=11.141  fmt #,##0.0
    E  entered values: E=1947
    F  =averageif(A:A,E2,C:C)   <- as written in F2  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=11.42525
    G  =1/(F2/F$78)   <- as written in G2  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: G=10.70138509
    D  EMPTY (no value, no formula)
[3]
    A  =year(B3)   <- as written in A3  (pattern 1 of 4 in this row)
        values: A=1947
    B  entered values: B=17258  fmt yyyy-mm-dd
    C  entered values: C=11.299  fmt #,##0.0
    E  =E2+1   <- as written in E3  (pattern 2 of 4 in this row)
        values: E=1948
    F  =averageif(A:A,E3,C:C)   <- as written in F3  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=12.065
    G  =1/(F3/F$78)   <- as written in G3  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=10.13394115
    D  EMPTY (no value, no formula)
[4]
    A  =year(B4)   <- as written in A4  (pattern 1 of 4 in this row)
        values: A=1947
    B  entered values: B=17349  fmt yyyy-mm-dd
    C  entered values: C=11.489  fmt #,##0.0
    E  =E3+1   <- as written in E4  (pattern 2 of 4 in this row)
        values: E=1949
    F  =averageif(A:A,E4,C:C)   <- as written in F4  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=12.04625
    G  =1/(F4/F$78)   <- as written in G4  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=10.14971464
    D  EMPTY (no value, no formula)
[5]
    A  =year(B5)   <- as written in A5  (pattern 1 of 4 in this row)
        values: A=1947
    B  entered values: B=17441  fmt yyyy-mm-dd
    C  entered values: C=11.772  fmt #,##0.0
    E  =E4+1   <- as written in E5  (pattern 2 of 4 in this row)
        values: E=1950
    F  =averageif(A:A,E5,C:C)   <- as written in F5  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=12.18875
    G  =1/(F5/F$78)   <- as written in G5  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=10.03105323
    D  EMPTY (no value, no formula)
[6]
    A  =year(B6)   <- as written in A6  (pattern 1 of 4 in this row)
        values: A=1948
    B  entered values: B=17533  fmt yyyy-mm-dd
    C  entered values: C=11.865  fmt #,##0.0
    E  =E5+1   <- as written in E6  (pattern 2 of 4 in this row)
        values: E=1951
    F  =averageif(A:A,E6,C:C)   <- as written in F6  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=13.05875
    G  =1/(F6/F$78)   <- as written in G6  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=9.36276443
    D  EMPTY (no value, no formula)
[7]
    A  =year(B7)   <- as written in A7  (pattern 1 of 4 in this row)
        values: A=1948
    B  entered values: B=17624  fmt yyyy-mm-dd
    C  entered values: C=11.972  fmt #,##0.0
    E  =E6+1   <- as written in E7  (pattern 2 of 4 in this row)
        values: E=1952
    F  =averageif(A:A,E7,C:C)   <- as written in F7  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=13.285
    G  =1/(F7/F$78)   <- as written in G7  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=9.203312006
    D  EMPTY (no value, no formula)
[8]
    A  =year(B8)   <- as written in A8  (pattern 1 of 4 in this row)
        values: A=1948
    B  entered values: B=17715  fmt yyyy-mm-dd
    C  entered values: C=12.193  fmt #,##0.0
    E  =E7+1   <- as written in E8  (pattern 2 of 4 in this row)
        values: E=1953
    F  =averageif(A:A,E8,C:C)   <- as written in F8  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=13.4475
    G  =1/(F8/F$78)   <- as written in G8  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=9.092098903
    D  EMPTY (no value, no formula)
[9]
    A  =year(B9)   <- as written in A9  (pattern 1 of 4 in this row)
        values: A=1948
    B  entered values: B=17807  fmt yyyy-mm-dd
    C  entered values: C=12.23  fmt #,##0.0
    E  =E8+1   <- as written in E9  (pattern 2 of 4 in this row)
        values: E=1954
    F  =averageif(A:A,E9,C:C)   <- as written in F9  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=13.57125
    G  =1/(F9/F$78)   <- as written in G9  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=9.009192226
    D  EMPTY (no value, no formula)
[10]
    A  =year(B10)   <- as written in A10  (pattern 1 of 4 in this row)
        values: A=1949
    B  entered values: B=17899  fmt yyyy-mm-dd
    C  entered values: C=12.165  fmt #,##0.0
    E  =E9+1   <- as written in E10  (pattern 2 of 4 in this row)
        values: E=1955
    F  =averageif(A:A,E10,C:C)   <- as written in F10  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=13.79925
    G  =1/(F10/F$78)   <- as written in G10  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=8.860336612
    D  EMPTY (no value, no formula)
[11]
    A  =year(B11)   <- as written in A11  (pattern 1 of 4 in this row)
        values: A=1949
    B  entered values: B=17989  fmt yyyy-mm-dd
    C  entered values: C=12.043  fmt #,##0.0
    E  =E10+1   <- as written in E11  (pattern 2 of 4 in this row)
        values: E=1956
    F  =averageif(A:A,E11,C:C)   <- as written in F11  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=14.26975
    G  =1/(F11/F$78)   <- as written in G11  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=8.568194958
    D  EMPTY (no value, no formula)
[12]
    A  =year(B12)   <- as written in A12  (pattern 1 of 4 in this row)
        values: A=1949
    B  entered values: B=18080  fmt yyyy-mm-dd
    C  entered values: C=11.988  fmt #,##0.0
    E  =E11+1   <- as written in E12  (pattern 2 of 4 in this row)
        values: E=1957
    F  =averageif(A:A,E12,C:C)   <- as written in F12  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=14.744
    G  =1/(F12/F$78)   <- as written in G12  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=8.292593597
    D  EMPTY (no value, no formula)
[13]
    A  =year(B13)   <- as written in A13  (pattern 1 of 4 in this row)
        values: A=1949
    B  entered values: B=18172  fmt yyyy-mm-dd
    C  entered values: C=11.989  fmt #,##0.0
    E  =E12+1   <- as written in E13  (pattern 2 of 4 in this row)
        values: E=1958
    F  =averageif(A:A,E13,C:C)   <- as written in F13  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=15.07825
    G  =1/(F13/F$78)   <- as written in G13  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=8.108765938
    D  EMPTY (no value, no formula)
[14]
    A  =year(B14)   <- as written in A14  (pattern 1 of 4 in this row)
        values: A=1950
    B  entered values: B=18264  fmt yyyy-mm-dd
    C  entered values: C=11.97  fmt #,##0.0
    E  =E13+1   <- as written in E14  (pattern 2 of 4 in this row)
        values: E=1959
    F  =averageif(A:A,E14,C:C)   <- as written in F14  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=15.2865
    G  =1/(F14/F$78)   <- as written in G14  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.998299153
    D  EMPTY (no value, no formula)
[15]
    A  =year(B15)   <- as written in A15  (pattern 1 of 4 in this row)
        values: A=1950
    B  entered values: B=18354  fmt yyyy-mm-dd
    C  entered values: C=12.011  fmt #,##0.0
    E  =E14+1   <- as written in E15  (pattern 2 of 4 in this row)
        values: E=1960
    F  =averageif(A:A,E15,C:C)   <- as written in F15  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=15.49525
    G  =1/(F15/F$78)   <- as written in G15  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.890547103
    D  EMPTY (no value, no formula)
[16]
    A  =year(B16)   <- as written in A16  (pattern 1 of 4 in this row)
        values: A=1950
    B  entered values: B=18445  fmt yyyy-mm-dd
    C  entered values: C=12.272  fmt #,##0.0
    E  =E15+1   <- as written in E16  (pattern 2 of 4 in this row)
        values: E=1961
    F  =averageif(A:A,E16,C:C)   <- as written in F16  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=15.65925
    G  =1/(F16/F$78)   <- as written in G16  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.807909063
    D  EMPTY (no value, no formula)
[17]
    A  =year(B17)   <- as written in A17  (pattern 1 of 4 in this row)
        values: A=1950
    B  entered values: B=18537  fmt yyyy-mm-dd
    C  entered values: C=12.502  fmt #,##0.0
    E  =E16+1   <- as written in E17  (pattern 2 of 4 in this row)
        values: E=1962
    F  =averageif(A:A,E17,C:C)   <- as written in F17  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=15.85025
    G  =1/(F17/F$78)   <- as written in G17  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.713821549
    D  EMPTY (no value, no formula)
[18]
    A  =year(B18)   <- as written in A18  (pattern 1 of 4 in this row)
        values: A=1951
    B  entered values: B=18629  fmt yyyy-mm-dd
    C  entered values: C=12.953  fmt #,##0.0
    E  =E17+1   <- as written in E18  (pattern 2 of 4 in this row)
        values: E=1963
    F  =averageif(A:A,E18,C:C)   <- as written in F18  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=16.031
    G  =1/(F18/F$78)   <- as written in G18  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.626847982
    D  EMPTY (no value, no formula)
[19]
    A  =year(B19)   <- as written in A19  (pattern 1 of 4 in this row)
        values: A=1951
    B  entered values: B=18719  fmt yyyy-mm-dd
    C  entered values: C=13.039  fmt #,##0.0
    E  =E18+1   <- as written in E19  (pattern 2 of 4 in this row)
        values: E=1964
    F  =averageif(A:A,E19,C:C)   <- as written in F19  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=16.27575
    G  =1/(F19/F$78)   <- as written in G19  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.512157658
    D  EMPTY (no value, no formula)
[20]
    A  =year(B20)   <- as written in A20  (pattern 1 of 4 in this row)
        values: A=1951
    B  entered values: B=18810  fmt yyyy-mm-dd
    C  entered values: C=13.047  fmt #,##0.0
    E  =E19+1   <- as written in E20  (pattern 2 of 4 in this row)
        values: E=1965
    F  =averageif(A:A,E20,C:C)   <- as written in F20  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=16.5725
    G  =1/(F20/F$78)   <- as written in G20  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.377643687
    D  EMPTY (no value, no formula)
[21]
    A  =year(B21)   <- as written in A21  (pattern 1 of 4 in this row)
        values: A=1951
    B  entered values: B=18902  fmt yyyy-mm-dd
    C  entered values: C=13.196  fmt #,##0.0
    E  =E20+1   <- as written in E21  (pattern 2 of 4 in this row)
        values: E=1966
    F  =averageif(A:A,E21,C:C)   <- as written in F21  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=17.03725
    G  =1/(F21/F$78)   <- as written in G21  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=7.176392904
    D  EMPTY (no value, no formula)
[22]
    A  =year(B22)   <- as written in A22  (pattern 1 of 4 in this row)
        values: A=1952
    B  entered values: B=18994  fmt yyyy-mm-dd
    C  entered values: C=13.19  fmt #,##0.0
    E  =E21+1   <- as written in E22  (pattern 2 of 4 in this row)
        values: E=1967
    F  =averageif(A:A,E22,C:C)   <- as written in F22  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=17.5315
    G  =1/(F22/F$78)   <- as written in G22  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=6.974075236
    D  EMPTY (no value, no formula)
[23]
    A  =year(B23)   <- as written in A23  (pattern 1 of 4 in this row)
        values: A=1952
    B  entered values: B=19085  fmt yyyy-mm-dd
    C  entered values: C=13.206  fmt #,##0.0
    E  =E22+1   <- as written in E23  (pattern 2 of 4 in this row)
        values: E=1968
    F  =averageif(A:A,E23,C:C)   <- as written in F23  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=18.27725
    G  =1/(F23/F$78)   <- as written in G23  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=6.68951839
    D  EMPTY (no value, no formula)
[24]
    A  =year(B24)   <- as written in A24  (pattern 1 of 4 in this row)
        values: A=1952
    B  entered values: B=19176  fmt yyyy-mm-dd
    C  entered values: C=13.354  fmt #,##0.0
    E  =E23+1   <- as written in E24  (pattern 2 of 4 in this row)
        values: E=1969
    F  =averageif(A:A,E24,C:C)   <- as written in F24  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=19.1755
    G  =1/(F24/F$78)   <- as written in G24  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=6.376157075
    D  EMPTY (no value, no formula)
[25]
    A  =year(B25)   <- as written in A25  (pattern 1 of 4 in this row)
        values: A=1952
    B  entered values: B=19268  fmt yyyy-mm-dd
    C  entered values: C=13.39  fmt #,##0.0
    E  =E24+1   <- as written in E25  (pattern 2 of 4 in this row)
        values: E=1970
    F  =averageif(A:A,E25,C:C)   <- as written in F25  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=20.1885
    G  =1/(F25/F$78)   <- as written in G25  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=6.056220125
    D  EMPTY (no value, no formula)
[26]
    A  =year(B26)   <- as written in A26  (pattern 1 of 4 in this row)
        values: A=1953
    B  entered values: B=19360  fmt yyyy-mm-dd
    C  entered values: C=13.393  fmt #,##0.0
    E  =E25+1   <- as written in E26  (pattern 2 of 4 in this row)
        values: E=1971
    F  =averageif(A:A,E26,C:C)   <- as written in F26  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=21.2105
    G  =1/(F26/F$78)   <- as written in G26  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=5.764409137
    D  EMPTY (no value, no formula)
[27]
    A  =year(B27)   <- as written in A27  (pattern 1 of 4 in this row)
        values: A=1953
    B  entered values: B=19450  fmt yyyy-mm-dd
    C  entered values: C=13.42  fmt #,##0.0
    E  =E26+1   <- as written in E27  (pattern 2 of 4 in this row)
        values: E=1972
    F  =averageif(A:A,E27,C:C)   <- as written in F27  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=22.12575
    G  =1/(F27/F$78)   <- as written in G27  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=5.525959572
    D  EMPTY (no value, no formula)
[28]
    A  =year(B28)   <- as written in A28  (pattern 1 of 4 in this row)
        values: A=1953
    B  entered values: B=19541  fmt yyyy-mm-dd
    C  entered values: C=13.476  fmt #,##0.0
    E  =E27+1   <- as written in E28  (pattern 2 of 4 in this row)
        values: E=1973
    F  =averageif(A:A,E28,C:C)   <- as written in F28  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=23.34025
    G  =1/(F28/F$78)   <- as written in G28  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=5.238418612
    D  EMPTY (no value, no formula)
[29]
    A  =year(B29)   <- as written in A29  (pattern 1 of 4 in this row)
        values: A=1953
    B  entered values: B=19633  fmt yyyy-mm-dd
    C  entered values: C=13.501  fmt #,##0.0
    E  =E28+1   <- as written in E29  (pattern 2 of 4 in this row)
        values: E=1974
    F  =averageif(A:A,E29,C:C)   <- as written in F29  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=25.447
    G  =1/(F29/F$78)   <- as written in G29  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=4.804731403
    D  EMPTY (no value, no formula)
[30]
    A  =year(B30)   <- as written in A30  (pattern 1 of 4 in this row)
        values: A=1954
    B  entered values: B=19725  fmt yyyy-mm-dd
    C  entered values: C=13.544  fmt #,##0.0
    E  =E29+1   <- as written in E30  (pattern 2 of 4 in this row)
        values: E=1975
    F  =averageif(A:A,E30,C:C)   <- as written in F30  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=27.7925
    G  =1/(F30/F$78)   <- as written in G30  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=4.3992444
    D  EMPTY (no value, no formula)
[31]
    A  =year(B31)   <- as written in A31  (pattern 1 of 4 in this row)
        values: A=1954
    B  entered values: B=19815  fmt yyyy-mm-dd
    C  entered values: C=13.556  fmt #,##0.0
    E  =E30+1   <- as written in E31  (pattern 2 of 4 in this row)
        values: E=1976
    F  =averageif(A:A,E31,C:C)   <- as written in F31  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=29.3265
    G  =1/(F31/F$78)   <- as written in G31  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=4.169130309
    D  EMPTY (no value, no formula)
[32]
    A  =year(B32)   <- as written in A32  (pattern 1 of 4 in this row)
        values: A=1954
    B  entered values: B=19906  fmt yyyy-mm-dd
    C  entered values: C=13.574  fmt #,##0.0
    E  =E31+1   <- as written in E32  (pattern 2 of 4 in this row)
        values: E=1977
    F  =averageif(A:A,E32,C:C)   <- as written in F32  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=31.1445
    G  =1/(F32/F$78)   <- as written in G32  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=3.925765384
    D  EMPTY (no value, no formula)
[33]
    A  =year(B33)   <- as written in A33  (pattern 1 of 4 in this row)
        values: A=1954
    B  entered values: B=19998  fmt yyyy-mm-dd
    C  entered values: C=13.611  fmt #,##0.0
    E  =E32+1   <- as written in E33  (pattern 2 of 4 in this row)
        values: E=1978
    F  =averageif(A:A,E33,C:C)   <- as written in F33  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=33.32825
    G  =1/(F33/F$78)   <- as written in G33  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=3.668539452
    D  EMPTY (no value, no formula)
[34]
    A  =year(B34)   <- as written in A34  (pattern 1 of 4 in this row)
        values: A=1955
    B  entered values: B=20090  fmt yyyy-mm-dd
    C  entered values: C=13.675  fmt #,##0.0
    E  =E33+1   <- as written in E34  (pattern 2 of 4 in this row)
        values: E=1979
    F  =averageif(A:A,E34,C:C)   <- as written in F34  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=36.10575
    G  =1/(F34/F$78)   <- as written in G34  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=3.386330432
    D  EMPTY (no value, no formula)
[35]
    A  =year(B35)   <- as written in A35  (pattern 1 of 4 in this row)
        values: A=1955
    B  entered values: B=20180  fmt yyyy-mm-dd
    C  entered values: C=13.731  fmt #,##0.0
    E  =E34+1   <- as written in E35  (pattern 2 of 4 in this row)
        values: E=1980
    F  =averageif(A:A,E35,C:C)   <- as written in F35  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=39.3725
    G  =1/(F35/F$78)   <- as written in G35  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=3.10536542
    D  EMPTY (no value, no formula)
[36]
    A  =year(B36)   <- as written in A36  (pattern 1 of 4 in this row)
        values: A=1955
    B  entered values: B=20271  fmt yyyy-mm-dd
    C  entered values: C=13.827  fmt #,##0.0
    E  =E35+1   <- as written in E36  (pattern 2 of 4 in this row)
        values: E=1981
    F  =averageif(A:A,E36,C:C)   <- as written in F36  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=43.0975
    G  =1/(F36/F$78)   <- as written in G36  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.836962701
    D  EMPTY (no value, no formula)
[37]
    A  =year(B37)   <- as written in A37  (pattern 1 of 4 in this row)
        values: A=1955
    B  entered values: B=20363  fmt yyyy-mm-dd
    C  entered values: C=13.964  fmt #,##0.0
    E  =E36+1   <- as written in E37  (pattern 2 of 4 in this row)
        values: E=1982
    F  =averageif(A:A,E37,C:C)   <- as written in F37  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=45.75925
    G  =1/(F37/F$78)   <- as written in G37  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.671940646
    D  EMPTY (no value, no formula)
[38]
    A  =year(B38)   <- as written in A38  (pattern 1 of 4 in this row)
        values: A=1956
    B  entered values: B=20455  fmt yyyy-mm-dd
    C  entered values: C=14.104  fmt #,##0.0
    E  =E37+1   <- as written in E38  (pattern 2 of 4 in this row)
        values: E=1983
    F  =averageif(A:A,E38,C:C)   <- as written in F38  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=47.541
    G  =1/(F38/F$78)   <- as written in G38  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.571801182
    D  EMPTY (no value, no formula)
[39]
    A  =year(B39)   <- as written in A39  (pattern 1 of 4 in this row)
        values: A=1956
    B  entered values: B=20546  fmt yyyy-mm-dd
    C  entered values: C=14.187  fmt #,##0.0
    E  =E38+1   <- as written in E39  (pattern 2 of 4 in this row)
        values: E=1984
    F  =averageif(A:A,E39,C:C)   <- as written in F39  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=49.2615
    G  =1/(F39/F$78)   <- as written in G39  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.481978827
    D  EMPTY (no value, no formula)
[40]
    A  =year(B40)   <- as written in A40  (pattern 1 of 4 in this row)
        values: A=1956
    B  entered values: B=20637  fmt yyyy-mm-dd
    C  entered values: C=14.365  fmt #,##0.0
    E  =E39+1   <- as written in E40  (pattern 2 of 4 in this row)
        values: E=1985
    F  =averageif(A:A,E40,C:C)   <- as written in F40  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=50.82125
    G  =1/(F40/F$78)   <- as written in G40  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.405804658
    D  EMPTY (no value, no formula)
[41]
    A  =year(B41)   <- as written in A41  (pattern 1 of 4 in this row)
        values: A=1956
    B  entered values: B=20729  fmt yyyy-mm-dd
    C  entered values: C=14.423  fmt #,##0.0
    E  =E40+1   <- as written in E41  (pattern 2 of 4 in this row)
        values: E=1986
    F  =averageif(A:A,E41,C:C)   <- as written in F41  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=51.847
    G  =1/(F41/F$78)   <- as written in G41  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.358207804
    D  EMPTY (no value, no formula)
[42]
    A  =year(B42)   <- as written in A42  (pattern 1 of 4 in this row)
        values: A=1957
    B  entered values: B=20821  fmt yyyy-mm-dd
    C  entered values: C=14.621  fmt #,##0.0
    E  =E41+1   <- as written in E42  (pattern 2 of 4 in this row)
        values: E=1987
    F  =averageif(A:A,E42,C:C)   <- as written in F42  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=53.12775
    G  =1/(F42/F$78)   <- as written in G42  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.301358518
    D  EMPTY (no value, no formula)
[43]
    A  =year(B43)   <- as written in A43  (pattern 1 of 4 in this row)
        values: A=1957
    B  entered values: B=20911  fmt yyyy-mm-dd
    C  entered values: C=14.723  fmt #,##0.0
    E  =E42+1   <- as written in E43  (pattern 2 of 4 in this row)
        values: E=1988
    F  =averageif(A:A,E43,C:C)   <- as written in F43  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=55.00075
    G  =1/(F43/F$78)   <- as written in G43  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.222987868
    D  EMPTY (no value, no formula)
[44]
    A  =year(B44)   <- as written in A44  (pattern 1 of 4 in this row)
        values: A=1957
    B  entered values: B=21002  fmt yyyy-mm-dd
    C  entered values: C=14.811  fmt #,##0.0
    E  =E43+1   <- as written in E44  (pattern 2 of 4 in this row)
        values: E=1989
    F  =averageif(A:A,E44,C:C)   <- as written in F44  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=57.161
    G  =1/(F44/F$78)   <- as written in G44  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.138975875
    D  EMPTY (no value, no formula)
[45]
    A  =year(B45)   <- as written in A45  (pattern 1 of 4 in this row)
        values: A=1957
    B  entered values: B=21094  fmt yyyy-mm-dd
    C  entered values: C=14.821  fmt #,##0.0
    E  =E44+1   <- as written in E45  (pattern 2 of 4 in this row)
        values: E=1990
    F  =averageif(A:A,E45,C:C)   <- as written in F45  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=59.30525
    G  =1/(F45/F$78)   <- as written in G45  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=2.061638725
    D  EMPTY (no value, no formula)
[46]
    A  =year(B46)   <- as written in A46  (pattern 1 of 4 in this row)
        values: A=1958
    B  entered values: B=21186  fmt yyyy-mm-dd
    C  entered values: C=14.982  fmt #,##0.0
    E  =E45+1   <- as written in E46  (pattern 2 of 4 in this row)
        values: E=1991
    F  =averageif(A:A,E46,C:C)   <- as written in F46  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=61.307
    G  =1/(F46/F$78)   <- as written in G46  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.99432365
    D  EMPTY (no value, no formula)
[47]
    A  =year(B47)   <- as written in A47  (pattern 1 of 4 in this row)
        values: A=1958
    B  entered values: B=21276  fmt yyyy-mm-dd
    C  entered values: C=15.025  fmt #,##0.0
    E  =E46+1   <- as written in E47  (pattern 2 of 4 in this row)
        values: E=1992
    F  =averageif(A:A,E47,C:C)   <- as written in F47  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=62.7025
    G  =1/(F47/F$78)   <- as written in G47  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.9499382
    D  EMPTY (no value, no formula)
[48]
    A  =year(B48)   <- as written in A48  (pattern 1 of 4 in this row)
        values: A=1958
    B  entered values: B=21367  fmt yyyy-mm-dd
    C  entered values: C=15.117  fmt #,##0.0
    E  =E47+1   <- as written in E48  (pattern 2 of 4 in this row)
        values: E=1993
    F  =averageif(A:A,E48,C:C)   <- as written in F48  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=64.19
    G  =1/(F48/F$78)   <- as written in G48  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.904751519
    D  EMPTY (no value, no formula)
[49]
    A  =year(B49)   <- as written in A49  (pattern 1 of 4 in this row)
        values: A=1958
    B  entered values: B=21459  fmt yyyy-mm-dd
    C  entered values: C=15.189  fmt #,##0.0
    E  =E48+1   <- as written in E49  (pattern 2 of 4 in this row)
        values: E=1994
    F  =averageif(A:A,E49,C:C)   <- as written in F49  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=65.56
    G  =1/(F49/F$78)   <- as written in G49  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.864948139
    D  EMPTY (no value, no formula)
[50]
    A  =year(B50)   <- as written in A50  (pattern 1 of 4 in this row)
        values: A=1959
    B  entered values: B=21551  fmt yyyy-mm-dd
    C  entered values: C=15.224  fmt #,##0.0
    E  =E49+1   <- as written in E50  (pattern 2 of 4 in this row)
        values: E=1995
    F  =averageif(A:A,E50,C:C)   <- as written in F50  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=66.9365
    G  =1/(F50/F$78)   <- as written in G50  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.826596849
    D  EMPTY (no value, no formula)
[51]
    A  =year(B51)   <- as written in A51  (pattern 1 of 4 in this row)
        values: A=1959
    B  entered values: B=21641  fmt yyyy-mm-dd
    C  entered values: C=15.248  fmt #,##0.0
    E  =E50+1   <- as written in E51  (pattern 2 of 4 in this row)
        values: E=1996
    F  =averageif(A:A,E51,C:C)   <- as written in F51  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=68.16025
    G  =1/(F51/F$78)   <- as written in G51  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.793802106
    D  EMPTY (no value, no formula)
[52]
    A  =year(B52)   <- as written in A52  (pattern 1 of 4 in this row)
        values: A=1959
    B  entered values: B=21732  fmt yyyy-mm-dd
    C  entered values: C=15.307  fmt #,##0.0
    E  =E51+1   <- as written in E52  (pattern 2 of 4 in this row)
        values: E=1997
    F  =averageif(A:A,E52,C:C)   <- as written in F52  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=69.3365
    G  =1/(F52/F$78)   <- as written in G52  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.763371384
    D  EMPTY (no value, no formula)
[53]
    A  =year(B53)   <- as written in A53  (pattern 1 of 4 in this row)
        values: A=1959
    B  entered values: B=21824  fmt yyyy-mm-dd
    C  entered values: C=15.367  fmt #,##0.0
    E  =E52+1   <- as written in E53  (pattern 2 of 4 in this row)
        values: E=1998
    F  =averageif(A:A,E53,C:C)   <- as written in F53  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=70.11525
    G  =1/(F53/F$78)   <- as written in G53  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.743786124
    D  EMPTY (no value, no formula)
[54]
    A  =year(B54)   <- as written in A54  (pattern 1 of 4 in this row)
        values: A=1960
    B  entered values: B=21916  fmt yyyy-mm-dd
    C  entered values: C=15.428  fmt #,##0.0
    E  =E53+1   <- as written in E54  (pattern 2 of 4 in this row)
        values: E=1999
    F  =averageif(A:A,E54,C:C)   <- as written in F54  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=71.1065
    G  =1/(F54/F$78)   <- as written in G54  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.719477122
    D  EMPTY (no value, no formula)
[55]
    A  =year(B55)   <- as written in A55  (pattern 1 of 4 in this row)
        values: A=1960
    B  entered values: B=22007  fmt yyyy-mm-dd
    C  entered values: C=15.467  fmt #,##0.0
    E  =E54+1   <- as written in E55  (pattern 2 of 4 in this row)
        values: E=2000
    F  =averageif(A:A,E55,C:C)   <- as written in F55  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=72.718
    G  =1/(F55/F$78)   <- as written in G55  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.681371875
    D  EMPTY (no value, no formula)
[56]
    A  =year(B56)   <- as written in A56  (pattern 1 of 4 in this row)
        values: A=1960
    B  entered values: B=22098  fmt yyyy-mm-dd
    C  entered values: C=15.52  fmt #,##0.0
    E  =E55+1   <- as written in E56  (pattern 2 of 4 in this row)
        values: E=2001
    F  =averageif(A:A,E56,C:C)   <- as written in F56  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=74.3595
    G  =1/(F56/F$78)   <- as written in G56  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.644255273
    D  EMPTY (no value, no formula)
[57]
    A  =year(B57)   <- as written in A57  (pattern 1 of 4 in this row)
        values: A=1960
    B  entered values: B=22190  fmt yyyy-mm-dd
    C  entered values: C=15.566  fmt #,##0.0
    E  =E56+1   <- as written in E57  (pattern 2 of 4 in this row)
        values: E=2002
    F  =averageif(A:A,E57,C:C)   <- as written in F57  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=75.51375
    G  =1/(F57/F$78)   <- as written in G57  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.619122345
    D  EMPTY (no value, no formula)
[58]
    A  =year(B58)   <- as written in A58  (pattern 1 of 4 in this row)
        values: A=1961
    B  entered values: B=22282  fmt yyyy-mm-dd
    C  entered values: C=15.6  fmt #,##0.0
    E  =E57+1   <- as written in E58  (pattern 2 of 4 in this row)
        values: E=2003
    F  =averageif(A:A,E58,C:C)   <- as written in F58  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=76.99975
    G  =1/(F58/F$78)   <- as written in G58  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.587875285
    D  EMPTY (no value, no formula)
[59]
    A  =year(B59)   <- as written in A59  (pattern 1 of 4 in this row)
        values: A=1961
    B  entered values: B=22372  fmt yyyy-mm-dd
    C  entered values: C=15.636  fmt #,##0.0
    E  =E58+1   <- as written in E59  (pattern 2 of 4 in this row)
        values: E=2004
    F  =averageif(A:A,E59,C:C)   <- as written in F59  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=79.07
    G  =1/(F59/F$78)   <- as written in G59  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.546300746
    D  EMPTY (no value, no formula)
[60]
    A  =year(B60)   <- as written in A60  (pattern 1 of 4 in this row)
        values: A=1961
    B  entered values: B=22463  fmt yyyy-mm-dd
    C  entered values: C=15.676  fmt #,##0.0
    E  =E59+1   <- as written in E60  (pattern 2 of 4 in this row)
        values: E=2005
    F  =averageif(A:A,E60,C:C)   <- as written in F60  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=81.55125
    G  =1/(F60/F$78)   <- as written in G60  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.499253537
    D  EMPTY (no value, no formula)
[61]
    A  =year(B61)   <- as written in A61  (pattern 1 of 4 in this row)
        values: A=1961
    B  entered values: B=22555  fmt yyyy-mm-dd
    C  entered values: C=15.725  fmt #,##0.0
    E  =E60+1   <- as written in E61  (pattern 2 of 4 in this row)
        values: E=2006
    F  =averageif(A:A,E61,C:C)   <- as written in F61  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=84.069
    G  =1/(F61/F$78)   <- as written in G61  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.454352972
    D  EMPTY (no value, no formula)
[62]
    A  =year(B62)   <- as written in A62  (pattern 1 of 4 in this row)
        values: A=1962
    B  entered values: B=22647  fmt yyyy-mm-dd
    C  entered values: C=15.806  fmt #,##0.0
    E  =E61+1   <- as written in E62  (pattern 2 of 4 in this row)
        values: E=2007
    F  =averageif(A:A,E62,C:C)   <- as written in F62  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=86.3455
    G  =1/(F62/F$78)   <- as written in G62  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.416008941
    D  EMPTY (no value, no formula)
[63]
    A  =year(B63)   <- as written in A63  (pattern 1 of 4 in this row)
        values: A=1962
    B  entered values: B=22737  fmt yyyy-mm-dd
    C  entered values: C=15.832  fmt #,##0.0
    E  =E62+1   <- as written in E63  (pattern 2 of 4 in this row)
        values: E=2008
    F  =averageif(A:A,E63,C:C)   <- as written in F63  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=88.01625
    G  =1/(F63/F$78)   <- as written in G63  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.389129848
    D  EMPTY (no value, no formula)
[64]
    A  =year(B64)   <- as written in A64  (pattern 1 of 4 in this row)
        values: A=1962
    B  entered values: B=22828  fmt yyyy-mm-dd
    C  entered values: C=15.865  fmt #,##0.0
    E  =E63+1   <- as written in E64  (pattern 2 of 4 in this row)
        values: E=2009
    F  =averageif(A:A,E64,C:C)   <- as written in F64  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=88.55525
    G  =1/(F64/F$78)   <- as written in G64  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.380674776
    D  EMPTY (no value, no formula)
[65]
    A  =year(B65)   <- as written in A65  (pattern 1 of 4 in this row)
        values: A=1962
    B  entered values: B=22920  fmt yyyy-mm-dd
    C  entered values: C=15.898  fmt #,##0.0
    E  =E64+1   <- as written in E65  (pattern 2 of 4 in this row)
        values: E=2010
    F  =averageif(A:A,E65,C:C)   <- as written in F65  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=89.6285
    G  =1/(F65/F$78)   <- as written in G65  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.364141986
    D  EMPTY (no value, no formula)
[66]
    A  =year(B66)   <- as written in A66  (pattern 1 of 4 in this row)
        values: A=1963
    B  entered values: B=23012  fmt yyyy-mm-dd
    C  entered values: C=15.967  fmt #,##0.0
    E  =E65+1   <- as written in E66  (pattern 2 of 4 in this row)
        values: E=2011
    F  =averageif(A:A,E66,C:C)   <- as written in F66  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=91.47825
    G  =1/(F66/F$78)   <- as written in G66  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.336558144
    D  EMPTY (no value, no formula)
[67]
    A  =year(B67)   <- as written in A67  (pattern 1 of 4 in this row)
        values: A=1963
    B  entered values: B=23102  fmt yyyy-mm-dd
    C  entered values: C=15.995  fmt #,##0.0
    E  =E66+1   <- as written in E67  (pattern 2 of 4 in this row)
        values: E=2012
    F  =averageif(A:A,E67,C:C)   <- as written in F67  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=93.1835
    G  =1/(F67/F$78)   <- as written in G67  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.312099245
    D  EMPTY (no value, no formula)
[68]
    A  =year(B68)   <- as written in A68  (pattern 1 of 4 in this row)
        values: A=1963
    B  entered values: B=23193  fmt yyyy-mm-dd
    C  entered values: C=16.016  fmt #,##0.0
    E  =E67+1   <- as written in E68  (pattern 2 of 4 in this row)
        values: E=2013
    F  =averageif(A:A,E68,C:C)   <- as written in F68  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=94.76725
    G  =1/(F68/F$78)   <- as written in G68  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.290171446
    D  EMPTY (no value, no formula)
[69]
    A  =year(B69)   <- as written in A69  (pattern 1 of 4 in this row)
        values: A=1963
    B  entered values: B=23285  fmt yyyy-mm-dd
    C  entered values: C=16.146  fmt #,##0.0
    E  =E68+1   <- as written in E69  (pattern 2 of 4 in this row)
        values: E=2014
    F  =averageif(A:A,E69,C:C)   <- as written in F69  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=96.4165
    G  =1/(F69/F$78)   <- as written in G69  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.268102451
    D  EMPTY (no value, no formula)
[70]
    A  =year(B70)   <- as written in A70  (pattern 1 of 4 in this row)
        values: A=1964
    B  entered values: B=23377  fmt yyyy-mm-dd
    C  entered values: C=16.197  fmt #,##0.0
    E  =E69+1   <- as written in E70  (pattern 2 of 4 in this row)
        values: E=2015
    F  =averageif(A:A,E70,C:C)   <- as written in F70  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=97.3145
    G  =1/(F70/F$78)   <- as written in G70  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.256400639
    D  EMPTY (no value, no formula)
[71]
    A  =year(B71)   <- as written in A71  (pattern 1 of 4 in this row)
        values: A=1964
    B  entered values: B=23468  fmt yyyy-mm-dd
    C  entered values: C=16.234  fmt #,##0.0
    E  =E70+1   <- as written in E71  (pattern 2 of 4 in this row)
        values: E=2016
    F  =averageif(A:A,E71,C:C)   <- as written in F71  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=98.23775
    G  =1/(F71/F$78)   <- as written in G71  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.244592837
    D  EMPTY (no value, no formula)
[72]
    A  =year(B72)   <- as written in A72  (pattern 1 of 4 in this row)
        values: A=1964
    B  entered values: B=23559  fmt yyyy-mm-dd
    C  entered values: C=16.299  fmt #,##0.0
    E  =E71+1   <- as written in E72  (pattern 2 of 4 in this row)
        values: E=2017
    F  =averageif(A:A,E72,C:C)   <- as written in F72  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=99.995
    G  =1/(F72/F$78)   <- as written in G72  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.222721136
    D  EMPTY (no value, no formula)
[73]
    A  =year(B73)   <- as written in A73  (pattern 1 of 4 in this row)
        values: A=1964
    B  entered values: B=23651  fmt yyyy-mm-dd
    C  entered values: C=16.373  fmt #,##0.0
    E  =E72+1   <- as written in E73  (pattern 2 of 4 in this row)
        values: E=2018
    F  =averageif(A:A,E73,C:C)   <- as written in F73  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=102.28775
    G  =1/(F73/F$78)   <- as written in G73  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.195314199
    D  EMPTY (no value, no formula)
[74]
    A  =year(B74)   <- as written in A74  (pattern 1 of 4 in this row)
        values: A=1965
    B  entered values: B=23743  fmt yyyy-mm-dd
    C  entered values: C=16.455  fmt #,##0.0
    E  =E73+1   <- as written in E74  (pattern 2 of 4 in this row)
        values: E=2019
    F  =averageif(A:A,E74,C:C)   <- as written in F74  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=103.9745
    G  =1/(F74/F$78)   <- as written in G74  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.175922943
    D  EMPTY (no value, no formula)
[75]
    A  =year(B75)   <- as written in A75  (pattern 1 of 4 in this row)
        values: A=1965
    B  entered values: B=23833  fmt yyyy-mm-dd
    C  entered values: C=16.531  fmt #,##0.0
    E  =E74+1   <- as written in E75  (pattern 2 of 4 in this row)
        values: E=2020
    F  =averageif(A:A,E75,C:C)   <- as written in F75  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=105.3455
    G  =1/(F75/F$78)   <- as written in G75  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.160619106
    D  EMPTY (no value, no formula)
[76]
    A  =year(B76)   <- as written in A76  (pattern 1 of 4 in this row)
        values: A=1965
    B  entered values: B=23924  fmt yyyy-mm-dd
    C  entered values: C=16.595  fmt #,##0.0
    E  =E75+1   <- as written in E76  (pattern 2 of 4 in this row)
        values: E=2021
    F  =averageif(A:A,E76,C:C)   <- as written in F76  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=110.14225
    G  =1/(F76/F$78)   <- as written in G76  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.110073564
    D  EMPTY (no value, no formula)
[77]
    A  =year(B77)   <- as written in A77  (pattern 1 of 4 in this row)
        values: A=1965
    B  entered values: B=24016  fmt yyyy-mm-dd
    C  entered values: C=16.709  fmt #,##0.0
    E  =E76+1   <- as written in E77  (pattern 2 of 4 in this row)
        values: E=2022
    F  =averageif(A:A,E77,C:C)   <- as written in F77  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=118.016
    G  =1/(F77/F$78)   <- as written in G77  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1.036012066
    D  EMPTY (no value, no formula)
[78]
    A  =year(B78)   <- as written in A78  (pattern 1 of 4 in this row)
        values: A=1966
    B  entered values: B=24108  fmt yyyy-mm-dd
    C  entered values: C=16.816  fmt #,##0.0
    E  =E77+1   <- as written in E78  (pattern 2 of 4 in this row)
        values: E=2023
    F  =averageif(A:A,E78,C:C)   <- as written in F78  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: F=122.266
    G  =1/(F78/F$78)   <- as written in G78  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: G=1
    D  EMPTY (no value, no formula)
[79]
    A  =year(B79)   <- as written in A79  (pattern 1 of 3 in this row)
        values: A=1966
    B  entered values: B=24198  fmt yyyy-mm-dd
    C  entered values: C=16.954  fmt #,##0.0
    E  entered values: E=2024
    F  =averageif(A:A,E79,C:C)   <- as written in F79  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: F=125.22375
    G  =1/(F79/F$78)   <- as written in G79  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: G=0.9763802793
    D  EMPTY (no value, no formula)
[80]
    A  =year(B80)   <- as written in A80
        values: A=1966
    B  entered values: B=24289  fmt yyyy-mm-dd
    C  entered values: C=17.118  fmt #,##0.0
[81]
    A  =year(B81)   <- as written in A81
        values: A=1966
    B  entered values: B=24381  fmt yyyy-mm-dd
    C  entered values: C=17.261  fmt #,##0.0
[82]
    A  =year(B82)   <- as written in A82
        values: A=1967
    B  entered values: B=24473  fmt yyyy-mm-dd
    C  entered values: C=17.333  fmt #,##0.0
[83]
    A  =year(B83)   <- as written in A83
        values: A=1967
    B  entered values: B=24563  fmt yyyy-mm-dd
    C  entered values: C=17.421  fmt #,##0.0
[84]
    A  =year(B84)   <- as written in A84
        values: A=1967
    B  entered values: B=24654  fmt yyyy-mm-dd
    C  entered values: C=17.588  fmt #,##0.0
[85]
    A  =year(B85)   <- as written in A85
        values: A=1967
    B  entered values: B=24746  fmt yyyy-mm-dd
    C  entered values: C=17.784  fmt #,##0.0
[86]
    A  =year(B86)   <- as written in A86
        values: A=1968
    B  entered values: B=24838  fmt yyyy-mm-dd
    C  entered values: C=17.981  fmt #,##0.0
[87]
    A  =year(B87)   <- as written in A87
        values: A=1968
    B  entered values: B=24929  fmt yyyy-mm-dd
    C  entered values: C=18.171  fmt #,##0.0
[88]
    A  =year(B88)   <- as written in A88
        values: A=1968
    B  entered values: B=25020  fmt yyyy-mm-dd
    C  entered values: C=18.349  fmt #,##0.0
[89]
    A  =year(B89)   <- as written in A89
        values: A=1968
    B  entered values: B=25112  fmt yyyy-mm-dd
    C  entered values: C=18.608  fmt #,##0.0
[90]
    A  =year(B90)   <- as written in A90
        values: A=1969
    B  entered values: B=25204  fmt yyyy-mm-dd
    C  entered values: C=18.8  fmt #,##0.0
[91]
    A  =year(B91)   <- as written in A91
        values: A=1969
    B  entered values: B=25294  fmt yyyy-mm-dd
    C  entered values: C=19.039  fmt #,##0.0
[92]
    A  =year(B92)   <- as written in A92
        values: A=1969
    B  entered values: B=25385  fmt yyyy-mm-dd
    C  entered values: C=19.307  fmt #,##0.0
[93]
    A  =year(B93)   <- as written in A93
        values: A=1969
    B  entered values: B=25477  fmt yyyy-mm-dd
    C  entered values: C=19.556  fmt #,##0.0
[94]
    A  =year(B94)   <- as written in A94
        values: A=1970
    B  entered values: B=25569  fmt yyyy-mm-dd
    C  entered values: C=19.832  fmt #,##0.0
[95]
    A  =year(B95)   <- as written in A95
        values: A=1970
    B  entered values: B=25659  fmt yyyy-mm-dd
    C  entered values: C=20.108  fmt #,##0.0
[96]
    A  =year(B96)   <- as written in A96
        values: A=1970
    B  entered values: B=25750  fmt yyyy-mm-dd
    C  entered values: C=20.273  fmt #,##0.0
[97]
    A  =year(B97)   <- as written in A97
        values: A=1970
    B  entered values: B=25842  fmt yyyy-mm-dd
    C  entered values: C=20.541  fmt #,##0.0
[98]
    A  =year(B98)   <- as written in A98
        values: A=1971
    B  entered values: B=25934  fmt yyyy-mm-dd
    C  entered values: C=20.853  fmt #,##0.0
[99]
    A  =year(B99)   <- as written in A99
        values: A=1971
    B  entered values: B=26024  fmt yyyy-mm-dd
    C  entered values: C=21.127  fmt #,##0.0
[100]
    A  =year(B100)   <- as written in A100
        values: A=1971
    B  entered values: B=26115  fmt yyyy-mm-dd
    C  entered values: C=21.342  fmt #,##0.0
[101]
    A  =year(B101)   <- as written in A101
        values: A=1971
    B  entered values: B=26207  fmt yyyy-mm-dd
    C  entered values: C=21.52  fmt #,##0.0
[102]
    A  =year(B102)   <- as written in A102
        values: A=1972
    B  entered values: B=26299  fmt yyyy-mm-dd
    C  entered values: C=21.848  fmt #,##0.0
[103]
    A  =year(B103)   <- as written in A103
        values: A=1972
    B  entered values: B=26390  fmt yyyy-mm-dd
    C  entered values: C=21.984  fmt #,##0.0
[104]
    A  =year(B104)   <- as written in A104
        values: A=1972
    B  entered values: B=26481  fmt yyyy-mm-dd
    C  entered values: C=22.194  fmt #,##0.0
[105]
    A  =year(B105)   <- as written in A105
        values: A=1972
    B  entered values: B=26573  fmt yyyy-mm-dd
    C  entered values: C=22.477  fmt #,##0.0
[106]
    A  =year(B106)   <- as written in A106
        values: A=1973
    B  entered values: B=26665  fmt yyyy-mm-dd
    C  entered values: C=22.736  fmt #,##0.0
[107]
    A  =year(B107)   <- as written in A107
        values: A=1973
    B  entered values: B=26755  fmt yyyy-mm-dd
    C  entered values: C=23.086  fmt #,##0.0
[108]
    A  =year(B108)   <- as written in A108
        values: A=1973
    B  entered values: B=26846  fmt yyyy-mm-dd
    C  entered values: C=23.535  fmt #,##0.0
[109]
    A  =year(B109)   <- as written in A109
        values: A=1973
    B  entered values: B=26938  fmt yyyy-mm-dd
    C  entered values: C=24.004  fmt #,##0.0
[110]
    A  =year(B110)   <- as written in A110
        values: A=1974
    B  entered values: B=27030  fmt yyyy-mm-dd
    C  entered values: C=24.457  fmt #,##0.0
[111]
    A  =year(B111)   <- as written in A111
        values: A=1974
    B  entered values: B=27120  fmt yyyy-mm-dd
    C  entered values: C=25.035  fmt #,##0.0
[112]
    A  =year(B112)   <- as written in A112
        values: A=1974
    B  entered values: B=27211  fmt yyyy-mm-dd
    C  entered values: C=25.769  fmt #,##0.0
[113]
    A  =year(B113)   <- as written in A113
        values: A=1974
    B  entered values: B=27303  fmt yyyy-mm-dd
    C  entered values: C=26.527  fmt #,##0.0
[114]
    A  =year(B114)   <- as written in A114
        values: A=1975
    B  entered values: B=27395  fmt yyyy-mm-dd
    C  entered values: C=27.13  fmt #,##0.0
[115]
    A  =year(B115)   <- as written in A115
        values: A=1975
    B  entered values: B=27485  fmt yyyy-mm-dd
    C  entered values: C=27.533  fmt #,##0.0
[116]
    A  =year(B116)   <- as written in A116
        values: A=1975
    B  entered values: B=27576  fmt yyyy-mm-dd
    C  entered values: C=28.019  fmt #,##0.0
[117]
    A  =year(B117)   <- as written in A117
        values: A=1975
    B  entered values: B=27668  fmt yyyy-mm-dd
    C  entered values: C=28.488  fmt #,##0.0
[118]
    A  =year(B118)   <- as written in A118
        values: A=1976
    B  entered values: B=27760  fmt yyyy-mm-dd
    C  entered values: C=28.789  fmt #,##0.0
[119]
    A  =year(B119)   <- as written in A119
        values: A=1976
    B  entered values: B=27851  fmt yyyy-mm-dd
    C  entered values: C=29.079  fmt #,##0.0
[120]
    A  =year(B120)   <- as written in A120
        values: A=1976
    B  entered values: B=27942  fmt yyyy-mm-dd
    C  entered values: C=29.455  fmt #,##0.0
[121]
    A  =year(B121)   <- as written in A121
        values: A=1976
    B  entered values: B=28034  fmt yyyy-mm-dd
    C  entered values: C=29.983  fmt #,##0.0
[122]
    A  =year(B122)   <- as written in A122
        values: A=1977
    B  entered values: B=28126  fmt yyyy-mm-dd
    C  entered values: C=30.465  fmt #,##0.0
[123]
    A  =year(B123)   <- as written in A123
        values: A=1977
    B  entered values: B=28216  fmt yyyy-mm-dd
    C  entered values: C=30.895  fmt #,##0.0
[124]
    A  =year(B124)   <- as written in A124
        values: A=1977
    B  entered values: B=28307  fmt yyyy-mm-dd
    C  entered values: C=31.271  fmt #,##0.0
[125]
    A  =year(B125)   <- as written in A125
        values: A=1977
    B  entered values: B=28399  fmt yyyy-mm-dd
    C  entered values: C=31.947  fmt #,##0.0
[126]
    A  =year(B126)   <- as written in A126
        values: A=1978
    B  entered values: B=28491  fmt yyyy-mm-dd
    C  entered values: C=32.411  fmt #,##0.0
[127]
    A  =year(B127)   <- as written in A127
        values: A=1978
    B  entered values: B=28581  fmt yyyy-mm-dd
    C  entered values: C=33.031  fmt #,##0.0
[128]
    A  =year(B128)   <- as written in A128
        values: A=1978
    B  entered values: B=28672  fmt yyyy-mm-dd
    C  entered values: C=33.592  fmt #,##0.0
[129]
    A  =year(B129)   <- as written in A129
        values: A=1978
    B  entered values: B=28764  fmt yyyy-mm-dd
    C  entered values: C=34.279  fmt #,##0.0
[130]
    A  =year(B130)   <- as written in A130
        values: A=1979
    B  entered values: B=28856  fmt yyyy-mm-dd
    C  entered values: C=34.904  fmt #,##0.0
[131]
    A  =year(B131)   <- as written in A131
        values: A=1979
    B  entered values: B=28946  fmt yyyy-mm-dd
    C  entered values: C=35.759  fmt #,##0.0
[132]
    A  =year(B132)   <- as written in A132
        values: A=1979
    B  entered values: B=29037  fmt yyyy-mm-dd
    C  entered values: C=36.541  fmt #,##0.0
[133]
    A  =year(B133)   <- as written in A133
        values: A=1979
    B  entered values: B=29129  fmt yyyy-mm-dd
    C  entered values: C=37.219  fmt #,##0.0
[134]
    A  =year(B134)   <- as written in A134
        values: A=1980
    B  entered values: B=29221  fmt yyyy-mm-dd
    C  entered values: C=38.001  fmt #,##0.0
[135]
    A  =year(B135)   <- as written in A135
        values: A=1980
    B  entered values: B=29312  fmt yyyy-mm-dd
    C  entered values: C=38.905  fmt #,##0.0
[136]
    A  =year(B136)   <- as written in A136
        values: A=1980
    B  entered values: B=29403  fmt yyyy-mm-dd
    C  entered values: C=39.774  fmt #,##0.0
[137]
    A  =year(B137)   <- as written in A137
        values: A=1980
    B  entered values: B=29495  fmt yyyy-mm-dd
    C  entered values: C=40.81  fmt #,##0.0
[138]
    A  =year(B138)   <- as written in A138
        values: A=1981
    B  entered values: B=29587  fmt yyyy-mm-dd
    C  entered values: C=41.885  fmt #,##0.0
[139]
    A  =year(B139)   <- as written in A139
        values: A=1981
    B  entered values: B=29677  fmt yyyy-mm-dd
    C  entered values: C=42.715  fmt #,##0.0
[140]
    A  =year(B140)   <- as written in A140
        values: A=1981
    B  entered values: B=29768  fmt yyyy-mm-dd
    C  entered values: C=43.519  fmt #,##0.0
[141]
    A  =year(B141)   <- as written in A141
        values: A=1981
    B  entered values: B=29860  fmt yyyy-mm-dd
    C  entered values: C=44.271  fmt #,##0.0
[142]
    A  =year(B142)   <- as written in A142
        values: A=1982
    B  entered values: B=29952  fmt yyyy-mm-dd
    C  entered values: C=44.88  fmt #,##0.0
[143]
    A  =year(B143)   <- as written in A143
        values: A=1982
    B  entered values: B=30042  fmt yyyy-mm-dd
    C  entered values: C=45.463  fmt #,##0.0
[144]
    A  =year(B144)   <- as written in A144
        values: A=1982
    B  entered values: B=30133  fmt yyyy-mm-dd
    C  entered values: C=46.108  fmt #,##0.0
[145]
    A  =year(B145)   <- as written in A145
        values: A=1982
    B  entered values: B=30225  fmt yyyy-mm-dd
    C  entered values: C=46.586  fmt #,##0.0
[146]
    A  =year(B146)   <- as written in A146
        values: A=1983
    B  entered values: B=30317  fmt yyyy-mm-dd
    C  entered values: C=46.938  fmt #,##0.0
[147]
    A  =year(B147)   <- as written in A147
        values: A=1983
    B  entered values: B=30407  fmt yyyy-mm-dd
    C  entered values: C=47.286  fmt #,##0.0
[148]
    A  =year(B148)   <- as written in A148
        values: A=1983
    B  entered values: B=30498  fmt yyyy-mm-dd
    C  entered values: C=47.789  fmt #,##0.0
[149]
    A  =year(B149)   <- as written in A149
        values: A=1983
    B  entered values: B=30590  fmt yyyy-mm-dd
    C  entered values: C=48.151  fmt #,##0.0
[150]
    A  =year(B150)   <- as written in A150
        values: A=1984
    B  entered values: B=30682  fmt yyyy-mm-dd
    C  entered values: C=48.639  fmt #,##0.0
[151]
    A  =year(B151)   <- as written in A151
        values: A=1984
    B  entered values: B=30773  fmt yyyy-mm-dd
    C  entered values: C=49.055  fmt #,##0.0
[152]
    A  =year(B152)   <- as written in A152
        values: A=1984
    B  entered values: B=30864  fmt yyyy-mm-dd
    C  entered values: C=49.491  fmt #,##0.0
[153]
    A  =year(B153)   <- as written in A153
        values: A=1984
    B  entered values: B=30956  fmt yyyy-mm-dd
    C  entered values: C=49.861  fmt #,##0.0
[154]
    A  =year(B154)   <- as written in A154
        values: A=1985
    B  entered values: B=31048  fmt yyyy-mm-dd
    C  entered values: C=50.354  fmt #,##0.0
[155]
    A  =year(B155)   <- as written in A155
        values: A=1985
    B  entered values: B=31138  fmt yyyy-mm-dd
    C  entered values: C=50.678  fmt #,##0.0
[156]
    A  =year(B156)   <- as written in A156
        values: A=1985
    B  entered values: B=31229  fmt yyyy-mm-dd
    C  entered values: C=50.984  fmt #,##0.0
[157]
    A  =year(B157)   <- as written in A157
        values: A=1985
    B  entered values: B=31321  fmt yyyy-mm-dd
    C  entered values: C=51.269  fmt #,##0.0
[158]
    A  =year(B158)   <- as written in A158
        values: A=1986
    B  entered values: B=31413  fmt yyyy-mm-dd
    C  entered values: C=51.524  fmt #,##0.0
[159]
    A  =year(B159)   <- as written in A159
        values: A=1986
    B  entered values: B=31503  fmt yyyy-mm-dd
    C  entered values: C=51.719  fmt #,##0.0
[160]
    A  =year(B160)   <- as written in A160
        values: A=1986
    B  entered values: B=31594  fmt yyyy-mm-dd
    C  entered values: C=51.931  fmt #,##0.0
[161]
    A  =year(B161)   <- as written in A161
        values: A=1986
    B  entered values: B=31686  fmt yyyy-mm-dd
    C  entered values: C=52.214  fmt #,##0.0
[162]
    A  =year(B162)   <- as written in A162
        values: A=1987
    B  entered values: B=31778  fmt yyyy-mm-dd
    C  entered values: C=52.548  fmt #,##0.0
[163]
    A  =year(B163)   <- as written in A163
        values: A=1987
    B  entered values: B=31868  fmt yyyy-mm-dd
    C  entered values: C=52.912  fmt #,##0.0
[164]
    A  =year(B164)   <- as written in A164
        values: A=1987
    B  entered values: B=31959  fmt yyyy-mm-dd
    C  entered values: C=53.313  fmt #,##0.0
[165]
    A  =year(B165)   <- as written in A165
        values: A=1987
    B  entered values: B=32051  fmt yyyy-mm-dd
    C  entered values: C=53.738  fmt #,##0.0
[166]
    A  =year(B166)   <- as written in A166
        values: A=1988
    B  entered values: B=32143  fmt yyyy-mm-dd
    C  entered values: C=54.159  fmt #,##0.0
[167]
    A  =year(B167)   <- as written in A167
        values: A=1988
    B  entered values: B=32234  fmt yyyy-mm-dd
    C  entered values: C=54.686  fmt #,##0.0
[168]
    A  =year(B168)   <- as written in A168
        values: A=1988
    B  entered values: B=32325  fmt yyyy-mm-dd
    C  entered values: C=55.34  fmt #,##0.0
[169]
    A  =year(B169)   <- as written in A169
        values: A=1988
    B  entered values: B=32417  fmt yyyy-mm-dd
    C  entered values: C=55.818  fmt #,##0.0
[170]
    A  =year(B170)   <- as written in A170
        values: A=1989
    B  entered values: B=32509  fmt yyyy-mm-dd
    C  entered values: C=56.4  fmt #,##0.0
[171]
    A  =year(B171)   <- as written in A171
        values: A=1989
    B  entered values: B=32599  fmt yyyy-mm-dd
    C  entered values: C=57.001  fmt #,##0.0
[172]
    A  =year(B172)   <- as written in A172
        values: A=1989
    B  entered values: B=32690  fmt yyyy-mm-dd
    C  entered values: C=57.417  fmt #,##0.0
[173]
    A  =year(B173)   <- as written in A173
        values: A=1989
    B  entered values: B=32782  fmt yyyy-mm-dd
    C  entered values: C=57.826  fmt #,##0.0
[174]
    A  =year(B174)   <- as written in A174
        values: A=1990
    B  entered values: B=32874  fmt yyyy-mm-dd
    C  entered values: C=58.45  fmt #,##0.0
[175]
    A  =year(B175)   <- as written in A175
        values: A=1990
    B  entered values: B=32964  fmt yyyy-mm-dd
    C  entered values: C=59.105  fmt #,##0.0
[176]
    A  =year(B176)   <- as written in A176
        values: A=1990
    B  entered values: B=33055  fmt yyyy-mm-dd
    C  entered values: C=59.611  fmt #,##0.0
[177]
    A  =year(B177)   <- as written in A177
        values: A=1990
    B  entered values: B=33147  fmt yyyy-mm-dd
    C  entered values: C=60.055  fmt #,##0.0
[178]
    A  =year(B178)   <- as written in A178
        values: A=1991
    B  entered values: B=33239  fmt yyyy-mm-dd
    C  entered values: C=60.643  fmt #,##0.0
[179]
    A  =year(B179)   <- as written in A179
        values: A=1991
    B  entered values: B=33329  fmt yyyy-mm-dd
    C  entered values: C=61.088  fmt #,##0.0
[180]
    A  =year(B180)   <- as written in A180
        values: A=1991
    B  entered values: B=33420  fmt yyyy-mm-dd
    C  entered values: C=61.566  fmt #,##0.0
[181]
    A  =year(B181)   <- as written in A181
        values: A=1991
    B  entered values: B=33512  fmt yyyy-mm-dd
    C  entered values: C=61.931  fmt #,##0.0
[182]
    A  =year(B182)   <- as written in A182
        values: A=1992
    B  entered values: B=33604  fmt yyyy-mm-dd
    C  entered values: C=62.161  fmt #,##0.0
[183]
    A  =year(B183)   <- as written in A183
        values: A=1992
    B  entered values: B=33695  fmt yyyy-mm-dd
    C  entered values: C=62.535  fmt #,##0.0
[184]
    A  =year(B184)   <- as written in A184
        values: A=1992
    B  entered values: B=33786  fmt yyyy-mm-dd
    C  entered values: C=62.841  fmt #,##0.0
[185]
    A  =year(B185)   <- as written in A185
        values: A=1992
    B  entered values: B=33878  fmt yyyy-mm-dd
    C  entered values: C=63.273  fmt #,##0.0
[186]
    A  =year(B186)   <- as written in A186
        values: A=1993
    B  entered values: B=33970  fmt yyyy-mm-dd
    C  entered values: C=63.628  fmt #,##0.0
[187]
    A  =year(B187)   <- as written in A187
        values: A=1993
    B  entered values: B=34060  fmt yyyy-mm-dd
    C  entered values: C=64.007  fmt #,##0.0
[188]
    A  =year(B188)   <- as written in A188
        values: A=1993
    B  entered values: B=34151  fmt yyyy-mm-dd
    C  entered values: C=64.387  fmt #,##0.0
[189]
    A  =year(B189)   <- as written in A189
        values: A=1993
    B  entered values: B=34243  fmt yyyy-mm-dd
    C  entered values: C=64.738  fmt #,##0.0
[190]
    A  =year(B190)   <- as written in A190
        values: A=1994
    B  entered values: B=34335  fmt yyyy-mm-dd
    C  entered values: C=65.048  fmt #,##0.0
[191]
    A  =year(B191)   <- as written in A191
        values: A=1994
    B  entered values: B=34425  fmt yyyy-mm-dd
    C  entered values: C=65.362  fmt #,##0.0
[192]
    A  =year(B192)   <- as written in A192
        values: A=1994
    B  entered values: B=34516  fmt yyyy-mm-dd
    C  entered values: C=65.737  fmt #,##0.0
[193]
    A  =year(B193)   <- as written in A193
        values: A=1994
    B  entered values: B=34608  fmt yyyy-mm-dd
    C  entered values: C=66.093  fmt #,##0.0
[194]
    A  =year(B194)   <- as written in A194
        values: A=1995
    B  entered values: B=34700  fmt yyyy-mm-dd
    C  entered values: C=66.452  fmt #,##0.0
[195]
    A  =year(B195)   <- as written in A195
        values: A=1995
    B  entered values: B=34790  fmt yyyy-mm-dd
    C  entered values: C=66.771  fmt #,##0.0
[196]
    A  =year(B196)   <- as written in A196
        values: A=1995
    B  entered values: B=34881  fmt yyyy-mm-dd
    C  entered values: C=67.1  fmt #,##0.0
[197]
    A  =year(B197)   <- as written in A197
        values: A=1995
    B  entered values: B=34973  fmt yyyy-mm-dd
    C  entered values: C=67.423  fmt #,##0.0
[198]
    A  =year(B198)   <- as written in A198
        values: A=1996
    B  entered values: B=35065  fmt yyyy-mm-dd
    C  entered values: C=67.747  fmt #,##0.0
[199]
    A  =year(B199)   <- as written in A199
        values: A=1996
    B  entered values: B=35156  fmt yyyy-mm-dd
    C  entered values: C=68.028  fmt #,##0.0
[200]
    A  =year(B200)   <- as written in A200
        values: A=1996
    B  entered values: B=35247  fmt yyyy-mm-dd
    C  entered values: C=68.251  fmt #,##0.0
[201]
    A  =year(B201)   <- as written in A201
        values: A=1996
    B  entered values: B=35339  fmt yyyy-mm-dd
    C  entered values: C=68.615  fmt #,##0.0
[202]
    A  =year(B202)   <- as written in A202
        values: A=1997
    B  entered values: B=35431  fmt yyyy-mm-dd
    C  entered values: C=69.025  fmt #,##0.0
[203]
    A  =year(B203)   <- as written in A203
        values: A=1997
    B  entered values: B=35521  fmt yyyy-mm-dd
    C  entered values: C=69.162  fmt #,##0.0
[204]
    A  =year(B204)   <- as written in A204
        values: A=1997
    B  entered values: B=35612  fmt yyyy-mm-dd
    C  entered values: C=69.464  fmt #,##0.0
[205]
    A  =year(B205)   <- as written in A205
        values: A=1997
    B  entered values: B=35704  fmt yyyy-mm-dd
    C  entered values: C=69.695  fmt #,##0.0
[206]
    A  =year(B206)   <- as written in A206
        values: A=1998
    B  entered values: B=35796  fmt yyyy-mm-dd
    C  entered values: C=69.794  fmt #,##0.0
[207]
    A  =year(B207)   <- as written in A207
        values: A=1998
    B  entered values: B=35886  fmt yyyy-mm-dd
    C  entered values: C=69.959  fmt #,##0.0
[208]
    A  =year(B208)   <- as written in A208
        values: A=1998
    B  entered values: B=35977  fmt yyyy-mm-dd
    C  entered values: C=70.255  fmt #,##0.0
[209]
    A  =year(B209)   <- as written in A209
        values: A=1998
    B  entered values: B=36069  fmt yyyy-mm-dd
    C  entered values: C=70.453  fmt #,##0.0
[210]
    A  =year(B210)   <- as written in A210
        values: A=1999
    B  entered values: B=36161  fmt yyyy-mm-dd
    C  entered values: C=70.682  fmt #,##0.0
[211]
    A  =year(B211)   <- as written in A211
        values: A=1999
    B  entered values: B=36251  fmt yyyy-mm-dd
    C  entered values: C=70.949  fmt #,##0.0
[212]
    A  =year(B212)   <- as written in A212
        values: A=1999
    B  entered values: B=36342  fmt yyyy-mm-dd
    C  entered values: C=71.2  fmt #,##0.0
[213]
    A  =year(B213)   <- as written in A213
        values: A=1999
    B  entered values: B=36434  fmt yyyy-mm-dd
    C  entered values: C=71.595  fmt #,##0.0
[214]
    A  =year(B214)   <- as written in A214
        values: A=2000
    B  entered values: B=36526  fmt yyyy-mm-dd
    C  entered values: C=72.071  fmt #,##0.0
[215]
    A  =year(B215)   <- as written in A215
        values: A=2000
    B  entered values: B=36617  fmt yyyy-mm-dd
    C  entered values: C=72.52  fmt #,##0.0
[216]
    A  =year(B216)   <- as written in A216
        values: A=2000
    B  entered values: B=36708  fmt yyyy-mm-dd
    C  entered values: C=72.944  fmt #,##0.0
[217]
    A  =year(B217)   <- as written in A217
        values: A=2000
    B  entered values: B=36800  fmt yyyy-mm-dd
    C  entered values: C=73.337  fmt #,##0.0
[218]
    A  =year(B218)   <- as written in A218
        values: A=2001
    B  entered values: B=36892  fmt yyyy-mm-dd
    C  entered values: C=73.822  fmt #,##0.0
[219]
    A  =year(B219)   <- as written in A219
        values: A=2001
    B  entered values: B=36982  fmt yyyy-mm-dd
    C  entered values: C=74.266  fmt #,##0.0
[220]
    A  =year(B220)   <- as written in A220
        values: A=2001
    B  entered values: B=37073  fmt yyyy-mm-dd
    C  entered values: C=74.558  fmt #,##0.0
[221]
    A  =year(B221)   <- as written in A221
        values: A=2001
    B  entered values: B=37165  fmt yyyy-mm-dd
    C  entered values: C=74.792  fmt #,##0.0
[222]
    A  =year(B222)   <- as written in A222
        values: A=2002
    B  entered values: B=37257  fmt yyyy-mm-dd
    C  entered values: C=75.027  fmt #,##0.0
[223]
    A  =year(B223)   <- as written in A223
        values: A=2002
    B  entered values: B=37347  fmt yyyy-mm-dd
    C  entered values: C=75.289  fmt #,##0.0
[224]
    A  =year(B224)   <- as written in A224
        values: A=2002
    B  entered values: B=37438  fmt yyyy-mm-dd
    C  entered values: C=75.65  fmt #,##0.0
[225]
    A  =year(B225)   <- as written in A225
        values: A=2002
    B  entered values: B=37530  fmt yyyy-mm-dd
    C  entered values: C=76.089  fmt #,##0.0
[226]
    A  =year(B226)   <- as written in A226
        values: A=2003
    B  entered values: B=37622  fmt yyyy-mm-dd
    C  entered values: C=76.461  fmt #,##0.0
[227]
    A  =year(B227)   <- as written in A227
        values: A=2003
    B  entered values: B=37712  fmt yyyy-mm-dd
    C  entered values: C=76.73  fmt #,##0.0
[228]
    A  =year(B228)   <- as written in A228
        values: A=2003
    B  entered values: B=37803  fmt yyyy-mm-dd
    C  entered values: C=77.169  fmt #,##0.0
[229]
    A  =year(B229)   <- as written in A229
        values: A=2003
    B  entered values: B=37895  fmt yyyy-mm-dd
    C  entered values: C=77.639  fmt #,##0.0
[230]
    A  =year(B230)   <- as written in A230
        values: A=2004
    B  entered values: B=37987  fmt yyyy-mm-dd
    C  entered values: C=78.193  fmt #,##0.0
[231]
    A  =year(B231)   <- as written in A231
        values: A=2004
    B  entered values: B=38078  fmt yyyy-mm-dd
    C  entered values: C=78.824  fmt #,##0.0
[232]
    A  =year(B232)   <- as written in A232
        values: A=2004
    B  entered values: B=38169  fmt yyyy-mm-dd
    C  entered values: C=79.324  fmt #,##0.0
[233]
    A  =year(B233)   <- as written in A233
        values: A=2004
    B  entered values: B=38261  fmt yyyy-mm-dd
    C  entered values: C=79.939  fmt #,##0.0
[234]
    A  =year(B234)   <- as written in A234
        values: A=2005
    B  entered values: B=38353  fmt yyyy-mm-dd
    C  entered values: C=80.578  fmt #,##0.0
[235]
    A  =year(B235)   <- as written in A235
        values: A=2005
    B  entered values: B=38443  fmt yyyy-mm-dd
    C  entered values: C=81.158  fmt #,##0.0
[236]
    A  =year(B236)   <- as written in A236
        values: A=2005
    B  entered values: B=38534  fmt yyyy-mm-dd
    C  entered values: C=81.898  fmt #,##0.0
[237]
    A  =year(B237)   <- as written in A237
        values: A=2005
    B  entered values: B=38626  fmt yyyy-mm-dd
    C  entered values: C=82.571  fmt #,##0.0
[238]
    A  =year(B238)   <- as written in A238
        values: A=2006
    B  entered values: B=38718  fmt yyyy-mm-dd
    C  entered values: C=83.156  fmt #,##0.0
[239]
    A  =year(B239)   <- as written in A239
        values: A=2006
    B  entered values: B=38808  fmt yyyy-mm-dd
    C  entered values: C=83.882  fmt #,##0.0
[240]
    A  =year(B240)   <- as written in A240
        values: A=2006
    B  entered values: B=38899  fmt yyyy-mm-dd
    C  entered values: C=84.468  fmt #,##0.0
[241]
    A  =year(B241)   <- as written in A241
        values: A=2006
    B  entered values: B=38991  fmt yyyy-mm-dd
    C  entered values: C=84.77  fmt #,##0.0
[242]
    A  =year(B242)   <- as written in A242
        values: A=2007
    B  entered values: B=39083  fmt yyyy-mm-dd
    C  entered values: C=85.576  fmt #,##0.0
[243]
    A  =year(B243)   <- as written in A243
        values: A=2007
    B  entered values: B=39173  fmt yyyy-mm-dd
    C  entered values: C=86.171  fmt #,##0.0
[244]
    A  =year(B244)   <- as written in A244
        values: A=2007
    B  entered values: B=39264  fmt yyyy-mm-dd
    C  entered values: C=86.642  fmt #,##0.0
[245]
    A  =year(B245)   <- as written in A245
        values: A=2007
    B  entered values: B=39356  fmt yyyy-mm-dd
    C  entered values: C=86.993  fmt #,##0.0
[246]
    A  =year(B246)   <- as written in A246
        values: A=2008
    B  entered values: B=39448  fmt yyyy-mm-dd
    C  entered values: C=87.315  fmt #,##0.0
[247]
    A  =year(B247)   <- as written in A247
        values: A=2008
    B  entered values: B=39539  fmt yyyy-mm-dd
    C  entered values: C=87.738  fmt #,##0.0
[248]
    A  =year(B248)   <- as written in A248
        values: A=2008
    B  entered values: B=39630  fmt yyyy-mm-dd
    C  entered values: C=88.399  fmt #,##0.0
[249]
    A  =year(B249)   <- as written in A249
        values: A=2008
    B  entered values: B=39722  fmt yyyy-mm-dd
    C  entered values: C=88.613  fmt #,##0.0
[250]
    A  =year(B250)   <- as written in A250
        values: A=2009
    B  entered values: B=39814  fmt yyyy-mm-dd
    C  entered values: C=88.543  fmt #,##0.0
[251]
    A  =year(B251)   <- as written in A251
        values: A=2009
    B  entered values: B=39904  fmt yyyy-mm-dd
    C  entered values: C=88.396  fmt #,##0.0
[252]
    A  =year(B252)   <- as written in A252
        values: A=2009
    B  entered values: B=39995  fmt yyyy-mm-dd
    C  entered values: C=88.501  fmt #,##0.0
[253]
    A  =year(B253)   <- as written in A253
        values: A=2009
    B  entered values: B=40087  fmt yyyy-mm-dd
    C  entered values: C=88.781  fmt #,##0.0
[254]
    A  =year(B254)   <- as written in A254
        values: A=2010
    B  entered values: B=40179  fmt yyyy-mm-dd
    C  entered values: C=89.036  fmt #,##0.0
[255]
    A  =year(B255)   <- as written in A255
        values: A=2010
    B  entered values: B=40269  fmt yyyy-mm-dd
    C  entered values: C=89.471  fmt #,##0.0
[256]
    A  =year(B256)   <- as written in A256
        values: A=2010
    B  entered values: B=40360  fmt yyyy-mm-dd
    C  entered values: C=89.743  fmt #,##0.0
[257]
    A  =year(B257)   <- as written in A257
        values: A=2010
    B  entered values: B=40452  fmt yyyy-mm-dd
    C  entered values: C=90.264  fmt #,##0.0
[258]
    A  =year(B258)   <- as written in A258
        values: A=2011
    B  entered values: B=40544  fmt yyyy-mm-dd
    C  entered values: C=90.726  fmt #,##0.0
[259]
    A  =year(B259)   <- as written in A259
        values: A=2011
    B  entered values: B=40634  fmt yyyy-mm-dd
    C  entered values: C=91.326  fmt #,##0.0
[260]
    A  =year(B260)   <- as written in A260
        values: A=2011
    B  entered values: B=40725  fmt yyyy-mm-dd
    C  entered values: C=91.876  fmt #,##0.0
[261]
    A  =year(B261)   <- as written in A261
        values: A=2011
    B  entered values: B=40817  fmt yyyy-mm-dd
    C  entered values: C=91.985  fmt #,##0.0
[262]
    A  =year(B262)   <- as written in A262
        values: A=2012
    B  entered values: B=40909  fmt yyyy-mm-dd
    C  entered values: C=92.525  fmt #,##0.0
[263]
    A  =year(B263)   <- as written in A263
        values: A=2012
    B  entered values: B=41000  fmt yyyy-mm-dd
    C  entered values: C=92.907  fmt #,##0.0
[264]
    A  =year(B264)   <- as written in A264
        values: A=2012
    B  entered values: B=41091  fmt yyyy-mm-dd
    C  entered values: C=93.417  fmt #,##0.0
[265]
    A  =year(B265)   <- as written in A265
        values: A=2012
    B  entered values: B=41183  fmt yyyy-mm-dd
    C  entered values: C=93.885  fmt #,##0.0
[266]
    A  =year(B266)   <- as written in A266
        values: A=2013
    B  entered values: B=41275  fmt yyyy-mm-dd
    C  entered values: C=94.258  fmt #,##0.0
[267]
    A  =year(B267)   <- as written in A267
        values: A=2013
    B  entered values: B=41365  fmt yyyy-mm-dd
    C  entered values: C=94.461  fmt #,##0.0
[268]
    A  =year(B268)   <- as written in A268
        values: A=2013
    B  entered values: B=41456  fmt yyyy-mm-dd
    C  entered values: C=94.924  fmt #,##0.0
[269]
    A  =year(B269)   <- as written in A269
        values: A=2013
    B  entered values: B=41548  fmt yyyy-mm-dd
    C  entered values: C=95.426  fmt #,##0.0
[270]
    A  =year(B270)   <- as written in A270
        values: A=2014
    B  entered values: B=41640  fmt yyyy-mm-dd
    C  entered values: C=95.788  fmt #,##0.0
[271]
    A  =year(B271)   <- as written in A271
        values: A=2014
    B  entered values: B=41730  fmt yyyy-mm-dd
    C  entered values: C=96.33  fmt #,##0.0
[272]
    A  =year(B272)   <- as written in A272
        values: A=2014
    B  entered values: B=41821  fmt yyyy-mm-dd
    C  entered values: C=96.726  fmt #,##0.0
[273]
    A  =year(B273)   <- as written in A273
        values: A=2014
    B  entered values: B=41913  fmt yyyy-mm-dd
    C  entered values: C=96.822  fmt #,##0.0
[274]
    A  =year(B274)   <- as written in A274
        values: A=2015
    B  entered values: B=42005  fmt yyyy-mm-dd
    C  entered values: C=96.769  fmt #,##0.0
[275]
    A  =year(B275)   <- as written in A275
        values: A=2015
    B  entered values: B=42095  fmt yyyy-mm-dd
    C  entered values: C=97.325  fmt #,##0.0
[276]
    A  =year(B276)   <- as written in A276
        values: A=2015
    B  entered values: B=42186  fmt yyyy-mm-dd
    C  entered values: C=97.583  fmt #,##0.0
[277]
    A  =year(B277)   <- as written in A277
        values: A=2015
    B  entered values: B=42278  fmt yyyy-mm-dd
    C  entered values: C=97.581  fmt #,##0.0
[278]
    A  =year(B278)   <- as written in A278
        values: A=2016
    B  entered values: B=42370  fmt yyyy-mm-dd
    C  entered values: C=97.496  fmt #,##0.0
[279]
    A  =year(B279)   <- as written in A279
        values: A=2016
    B  entered values: B=42461  fmt yyyy-mm-dd
    C  entered values: C=98.159  fmt #,##0.0
[280]
    A  =year(B280)   <- as written in A280
        values: A=2016
    B  entered values: B=42552  fmt yyyy-mm-dd
    C  entered values: C=98.41  fmt #,##0.0
[281]
    A  =year(B281)   <- as written in A281
        values: A=2016
    B  entered values: B=42644  fmt yyyy-mm-dd
    C  entered values: C=98.886  fmt #,##0.0
[282]
    A  =year(B282)   <- as written in A282
        values: A=2017
    B  entered values: B=42736  fmt yyyy-mm-dd
    C  entered values: C=99.39  fmt #,##0.0
[283]
    A  =year(B283)   <- as written in A283
        values: A=2017
    B  entered values: B=42826  fmt yyyy-mm-dd
    C  entered values: C=99.65  fmt #,##0.0
[284]
    A  =year(B284)   <- as written in A284
        values: A=2017
    B  entered values: B=42917  fmt yyyy-mm-dd
    C  entered values: C=100.162  fmt #,##0.0
[285]
    A  =year(B285)   <- as written in A285
        values: A=2017
    B  entered values: B=43009  fmt yyyy-mm-dd
    C  entered values: C=100.778  fmt #,##0.0
[286]
    A  =year(B286)   <- as written in A286
        values: A=2018
    B  entered values: B=43101  fmt yyyy-mm-dd
    C  entered values: C=101.419  fmt #,##0.0
[287]
    A  =year(B287)   <- as written in A287
        values: A=2018
    B  entered values: B=43191  fmt yyyy-mm-dd
    C  entered values: C=102.136  fmt #,##0.0
[288]
    A  =year(B288)   <- as written in A288
        values: A=2018
    B  entered values: B=43282  fmt yyyy-mm-dd
    C  entered values: C=102.577  fmt #,##0.0
[289]
    A  =year(B289)   <- as written in A289
        values: A=2018
    B  entered values: B=43374  fmt yyyy-mm-dd
    C  entered values: C=103.019  fmt #,##0.0
[290]
    A  =year(B290)   <- as written in A290
        values: A=2019
    B  entered values: B=43466  fmt yyyy-mm-dd
    C  entered values: C=103.328  fmt #,##0.0
[291]
    A  =year(B291)   <- as written in A291
        values: A=2019
    B  entered values: B=43556  fmt yyyy-mm-dd
    C  entered values: C=103.862  fmt #,##0.0
[292]
    A  =year(B292)   <- as written in A292
        values: A=2019
    B  entered values: B=43647  fmt yyyy-mm-dd
    C  entered values: C=104.192  fmt #,##0.0
[293]
    A  =year(B293)   <- as written in A293
        values: A=2019
    B  entered values: B=43739  fmt yyyy-mm-dd
    C  entered values: C=104.516  fmt #,##0.0
[294]
    A  =year(B294)   <- as written in A294
        values: A=2020
    B  entered values: B=43831  fmt yyyy-mm-dd
    C  entered values: C=104.999  fmt #,##0.0
[295]
    A  =year(B295)   <- as written in A295
        values: A=2020
    B  entered values: B=43922  fmt yyyy-mm-dd
    C  entered values: C=104.612  fmt #,##0.0
[296]
    A  =year(B296)   <- as written in A296
        values: A=2020
    B  entered values: B=44013  fmt yyyy-mm-dd
    C  entered values: C=105.527  fmt #,##0.0
[297]
    A  =year(B297)   <- as written in A297
        values: A=2020
    B  entered values: B=44105  fmt yyyy-mm-dd
    C  entered values: C=106.244  fmt #,##0.0
[298]
    A  =year(B298)   <- as written in A298
        values: A=2021
    B  entered values: B=44197  fmt yyyy-mm-dd
    C  entered values: C=107.59  fmt #,##0.0
[299]
    A  =year(B299)   <- as written in A299
        values: A=2021
    B  entered values: B=44287  fmt yyyy-mm-dd
    C  entered values: C=109.256  fmt #,##0.0
[300]
    A  =year(B300)   <- as written in A300
        values: A=2021
    B  entered values: B=44378  fmt yyyy-mm-dd
    C  entered values: C=110.897  fmt #,##0.0
[301]
    A  =year(B301)   <- as written in A301
        values: A=2021
    B  entered values: B=44470  fmt yyyy-mm-dd
    C  entered values: C=112.826  fmt #,##0.0
[302]
    A  =year(B302)   <- as written in A302
        values: A=2022
    B  entered values: B=44562  fmt yyyy-mm-dd
    C  entered values: C=115.119  fmt #,##0.0
[303]
    A  =year(B303)   <- as written in A303
        values: A=2022
    B  entered values: B=44652  fmt yyyy-mm-dd
    C  entered values: C=117.731  fmt #,##0.0
[304]
    A  =year(B304)   <- as written in A304
        values: A=2022
    B  entered values: B=44743  fmt yyyy-mm-dd
    C  entered values: C=119.057  fmt #,##0.0
[305]
    A  =year(B305)   <- as written in A305
        values: A=2022
    B  entered values: B=44835  fmt yyyy-mm-dd
    C  entered values: C=120.157  fmt #,##0.0
[306]
    A  =year(B306)   <- as written in A306
        values: A=2023
    B  entered values: B=44927  fmt yyyy-mm-dd
    C  entered values: C=121.251  fmt #,##0.0
[307]
    A  =year(B307)   <- as written in A307
        values: A=2023
    B  entered values: B=45017  fmt yyyy-mm-dd
    C  entered values: C=121.804  fmt #,##0.0
[308]
    A  =year(B308)   <- as written in A308
        values: A=2023
    B  entered values: B=45108  fmt yyyy-mm-dd
    C  entered values: C=122.768  fmt #,##0.0
[309]
    A  =year(B309)   <- as written in A309
        values: A=2023
    B  entered values: B=45200  fmt yyyy-mm-dd
    C  entered values: C=123.241  fmt #,##0.0
[310]
    A  =year(B310)   <- as written in A310
        values: A=2024
    B  entered values: B=45292  fmt yyyy-mm-dd
    C  entered values: C=124.163  fmt #,##0.0
[311]
    A  =year(B311)   <- as written in A311
        values: A=2024
    B  entered values: B=45383  fmt yyyy-mm-dd
    C  entered values: C=124.943  fmt #,##0.0
[312]
    A  entered values: A=2024
    B  entered values: B=45474  fmt yyyy-mm-dd
    C  entered values: C=125.532  fmt #,##0.0
[313]
    A  entered values: A=2024
    B  entered values: B=45566  fmt yyyy-mm-dd
    C  entered values: C=126.257  fmt #,##0.0
```
