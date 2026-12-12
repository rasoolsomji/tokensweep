# DHSMIS data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Data source: Statcompiler" [note] | D="Year of survey" | E="Mean number of household members" | F="Mean number of ITNs per household" | G="Population who slept under an ITN last night" [note] | M="Existing ITNs used last night" [note] | N="Net source: Mass distribution campaign" [note] | O="Net source: ANC visit" [note] | P="Net source: Immunization visit" [note] | Q="Summed nets from ANC & immunization visits" | R="Nets remaining from other sources" | S="ANC & EPI nets as a proportion of non-campaign nets" [note] | T="Average number of people who slept under an ITN last night per household" | U="Average ITNs used last night per household" | V="Implied number of people sleeping under each used ITN" | W="Implied adjustment for usage among age 0-4" | X="Implied adjustment for usage among age 5-14" | Y="Implied adjustment for usage among age 15-34" | Z="Implied adjustment for usage among age 35-49" | AA="Implied adjustment for usage among age 50+"
[2] A="Country" | B="In the nets CEA?" | C="Survey" | G="Total" | H="Age 0-4" | I="Age 5-14" | J="Age 15-34" | K="Age 35-49" | L="Age 50+" | M="Total"
[3] A="Angola" | B="No" | C="2015-16 DHS"
    D:F  entered values: D=2015.5, E=4.8, F=0.5
    G:P  entered values: G=17.6, H=21.7, I=13.5, J=18.6, K=20.6, L=17.1, M=71, N=55.2, O=7, P=2  fmt 0.0
    Q  =IFERROR(SUM(O3:P3),"-")   <- as written in Q3  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=9
    R  =100-SUM(N3:P3)   <- as written in R3  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=35.8
    S  =IFERROR(Q3/(100-N3),"-")   <- as written in S3  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.2008928571
    T  =E3*(G3/100)   <- as written in T3  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=0.8448
    U  =IFERROR(F3*(M3/100),"-")   <- as written in U3  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.355
    V  =IFERROR(T3/U3,"-")   <- as written in V3  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.37971831
    W:AA  =IFERROR((H3-$G3)/H3,"-")   <- as written in W3  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1889400922, X=-0.3037037037, Y=0.05376344086, Z=0.145631068, AA=-0.02923976608
[4] A="Angola" | B="No" | C="2011 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2011, E=5, F=0.5
    G:M  entered values: G=18.9, H=25.9, I=10.5, J=20.5, K=24.5, L=15.6, M=83  fmt 0.0
    Q  =IFERROR(SUM(O4:P4),"-")   <- as written in Q4  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q4/(100-N4),"-")   <- as written in S4  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E4*(G4/100)   <- as written in T4  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.945
    U  =IFERROR(F4*(M4/100),"-")   <- as written in U4  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.415
    V  =IFERROR(T4/U4,"-")   <- as written in V4  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.277108434
    W:AA  =IFERROR((H4-$G4)/H4,"-")   <- as written in W4  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2702702703, X=-0.8, Y=0.07804878049, Z=0.2285714286, AA=-0.2115384615
[5] A="Angola" | B="No" | C="2006-07 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2006.5, E=5.7, F=0.4
    G:M  entered values: G=11.9, H=17.7, I=7.4, J=11.4, K=14.9, L=11.3, M=65.7  fmt 0.0
    Q  =IFERROR(SUM(O5:P5),"-")   <- as written in Q5  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q5/(100-N5),"-")   <- as written in S5  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E5*(G5/100)   <- as written in T5  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.6783
    U  =IFERROR(F5*(M5/100),"-")   <- as written in U5  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.2628
    V  =IFERROR(T5/U5,"-")   <- as written in V5  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.581050228
    W:AA  =IFERROR((H5-$G5)/H5,"-")   <- as written in W5  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.3276836158, X=-0.6081081081, Y=-0.04385964912, Z=0.2013422819, AA=-0.05309734513
[6] A="Benin" | B="No" | C="2017-18 DHS"
    D:F  entered values: D=2017.5, E=5.2, F=2.5
    G:P  entered values: G=71.1, H=76.3, I=68.1, J=69.3, K=74.7, L=71.5, M=73.4, N=89.2, O=3.4, P=1.5  fmt 0.0
    Q  =IFERROR(SUM(O6:P6),"-")   <- as written in Q6  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=4.9
    R  =100-SUM(N6:P6)   <- as written in R6  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=5.9
    S  =IFERROR(Q6/(100-N6),"-")   <- as written in S6  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.4537037037
    T  =E6*(G6/100)   <- as written in T6  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=3.6972
    U  =IFERROR(F6*(M6/100),"-")   <- as written in U6  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.835
    V  =IFERROR(T6/U6,"-")   <- as written in V6  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.014822888
    W:AA  =IFERROR((H6-$G6)/H6,"-")   <- as written in W6  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.06815203145, X=-0.04405286344, Y=-0.02597402597, Z=0.04819277108, AA=0.005594405594
[7] A="Benin" | B="No" | C="2011-12 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2011.5, E=5, F=1.8
    G:M  entered values: G=62.7, H=69.7, I=59, J=62.4, K=66.5, L=60, M=86.7  fmt 0.0
    Q  =IFERROR(SUM(O7:P7),"-")   <- as written in Q7  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q7/(100-N7),"-")   <- as written in S7  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E7*(G7/100)   <- as written in T7  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.135
    U  =IFERROR(F7*(M7/100),"-")   <- as written in U7  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.5606
    V  =IFERROR(T7/U7,"-")   <- as written in V7  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.008842753
    W:AA  =IFERROR((H7-$G7)/H7,"-")   <- as written in W7  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1004304161, X=-0.06271186441, Y=-0.004807692308, Z=0.05714285714, AA=-0.045
[8] A="Benin" | B="No" | C="2006 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2006, E=5, F=0.4
    G:M  entered values: G=14.7, H=20.3, I=11, J=16.6, K=15.1, L=9.8, M=88.3  fmt 0.0
    Q  =IFERROR(SUM(O8:P8),"-")   <- as written in Q8  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q8/(100-N8),"-")   <- as written in S8  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E8*(G8/100)   <- as written in T8  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.735
    U  =IFERROR(F8*(M8/100),"-")   <- as written in U8  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.3532
    V  =IFERROR(T8/U8,"-")   <- as written in V8  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.080973952
    W:AA  =IFERROR((H8-$G8)/H8,"-")   <- as written in W8  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.275862069, X=-0.3363636364, Y=0.1144578313, Z=0.02649006623, AA=-0.5
[9] A="Burkina Faso" | B="No" | C="2017-18 MIS"
    D:F  entered values: D=2017.5, E=5.7, F=1.7
    G:P  entered values: G=44.1, H=54.4, I=36.2, J=44.5, K=49.9, L=42.5, M=76, N=83.4, O=7.2, P=1.4  fmt 0.0
    Q  =IFERROR(SUM(O9:P9),"-")   <- as written in Q9  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=8.6
    R  =100-SUM(N9:P9)   <- as written in R9  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=8
    S  =IFERROR(Q9/(100-N9),"-")   <- as written in S9  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.5180722892
    T  =E9*(G9/100)   <- as written in T9  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.5137
    U  =IFERROR(F9*(M9/100),"-")   <- as written in U9  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.292
    V  =IFERROR(T9/U9,"-")   <- as written in V9  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.945588235
    W:AA  =IFERROR((H9-$G9)/H9,"-")   <- as written in W9  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1893382353, X=-0.2182320442, Y=0.008988764045, Z=0.1162324649, AA=-0.03764705882
[10] A="Burkina Faso" | B="No" | C="2014 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2014, E=5.9, F=2.4
    G:M  entered values: G=67, H=75.3, I=60.6, J=64.2, K=75.4, L=70.4, M=85.2  fmt 0.0
    Q  =IFERROR(SUM(O10:P10),"-")   <- as written in Q10  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q10/(100-N10),"-")   <- as written in S10  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E10*(G10/100)   <- as written in T10  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.953
    U  =IFERROR(F10*(M10/100),"-")   <- as written in U10  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=2.0448
    V  =IFERROR(T10/U10,"-")   <- as written in V10  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.933196401
    W:AA  =IFERROR((H10-$G10)/H10,"-")   <- as written in W10  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1102257636, X=-0.1056105611, Y=-0.04361370717, Z=0.1114058355, AA=0.04829545455
[11] A="Burkina Faso" | B="No" | C="2010 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2010, E=5.7, F=1.1
    G:M  entered values: G=31.5, H=47.4, I=21.5, J=33.5, K=35.7, L=24.5, M=79.6  fmt 0.0
    Q  =IFERROR(SUM(O11:P11),"-")   <- as written in Q11  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q11/(100-N11),"-")   <- as written in S11  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E11*(G11/100)   <- as written in T11  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.7955
    U  =IFERROR(F11*(M11/100),"-")   <- as written in U11  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.8756
    V  =IFERROR(T11/U11,"-")   <- as written in V11  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.050593878
    W:AA  =IFERROR((H11-$G11)/H11,"-")   <- as written in W11  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.335443038, X=-0.4651162791, Y=0.05970149254, Z=0.1176470588, AA=-0.2857142857
[12] A="Burkina Faso" | B="No" | C="2003 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2003, E=6.5, F=0.1
    G:M  entered values: G=2, H=1.9, I=1.2, J=2.9, K=2.1, L=1.3, M=83  fmt 0.0
    Q  =IFERROR(SUM(O12:P12),"-")   <- as written in Q12  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q12/(100-N12),"-")   <- as written in S12  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E12*(G12/100)   <- as written in T12  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.13
    U  =IFERROR(F12*(M12/100),"-")   <- as written in U12  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.083
    V  =IFERROR(T12/U12,"-")   <- as written in V12  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.56626506
    W:AA  =IFERROR((H12-$G12)/H12,"-")   <- as written in W12  (pattern 6 of 6 in this row)  fmt 0%
        values: W=-0.05263157895, X=-0.6666666667, Y=0.3103448276, Z=0.04761904762, AA=-0.5384615385
[13] A="Burkina Faso" | B="No" | C="2021 DHS" | O:P="-" | R="-"
    D:F  entered values: D=2021, E=6.2, F=2.3
    G:M  entered values: G=61.3, H=67.4, I=54.8, J=59.6, K=69.9, L=65.5, M=90.7  fmt 0.0
    Q  =IFERROR(SUM(O13:P13),"-")   <- as written in Q13  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q13/(100-N13),"-")   <- as written in S13  (pattern 2 of 6 in this row)  fmt 0%
        values: S=0
    T  =E13*(G13/100)   <- as written in T13  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.8006
    U  =IFERROR(F13*(M13/100),"-")   <- as written in U13  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=2.0861
    V  =IFERROR(T13/U13,"-")   <- as written in V13  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.821868559
    W:AA  =IFERROR((H13-$G13)/H13,"-")   <- as written in W13  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.09050445104, X=-0.1186131387, Y=-0.02852348993, Z=0.1230329041, AA=0.0641221374
    N  EMPTY (no value, no formula)
[14] A="Burundi" | B="No" | C="2016-17 DHS"
    D:F  entered values: D=2016.5, E=4.8, F=0.8
    G:P  entered values: G=34.7, H=39.9, I=28.1, J=35, K=41.4, L=38, M=86.9, N=61.4, O=13.8, P=10.1  fmt 0.0
    Q  =IFERROR(SUM(O14:P14),"-")   <- as written in Q14  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=23.9
    R  =100-SUM(N14:P14)   <- as written in R14  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=14.7
    S  =IFERROR(Q14/(100-N14),"-")   <- as written in S14  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.6191709845
    T  =E14*(G14/100)   <- as written in T14  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.6656
    U  =IFERROR(F14*(M14/100),"-")   <- as written in U14  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.6952
    V  =IFERROR(T14/U14,"-")   <- as written in V14  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.395857307
    W:AA  =IFERROR((H14-$G14)/H14,"-")   <- as written in W14  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1303258145, X=-0.2348754448, Y=0.008571428571, Z=0.1618357488, AA=0.08684210526
[15] A="Burundi" | B="No" | C="2012 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2012, E=4.7, F=1.2
    G:M  entered values: G=48.6, H=53.8, I=39.9, J=49.2, K=57.7, L=53, M=81.5  fmt 0.0
    Q  =IFERROR(SUM(O15:P15),"-")   <- as written in Q15  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q15/(100-N15),"-")   <- as written in S15  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E15*(G15/100)   <- as written in T15  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.2842
    U  =IFERROR(F15*(M15/100),"-")   <- as written in U15  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.978
    V  =IFERROR(T15/U15,"-")   <- as written in V15  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.335582822
    W:AA  =IFERROR((H15-$G15)/H15,"-")   <- as written in W15  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.09665427509, X=-0.2180451128, Y=0.01219512195, Z=0.157712305, AA=0.08301886792
[16] A="Burundi" | B="No" | C="2010 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2010, E=4.8, F=1
    G:M  entered values: G=37.8, H=45, I=31.2, J=38.4, K=43.7, L=35.3, M=71.3  fmt 0.0
    Q  =IFERROR(SUM(O16:P16),"-")   <- as written in Q16  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q16/(100-N16),"-")   <- as written in S16  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E16*(G16/100)   <- as written in T16  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.8144
    U  =IFERROR(F16*(M16/100),"-")   <- as written in U16  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.713
    V  =IFERROR(T16/U16,"-")   <- as written in V16  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.544740533
    W:AA  =IFERROR((H16-$G16)/H16,"-")   <- as written in W16  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.16, X=-0.2115384615, Y=0.015625, Z=0.1350114416, AA=-0.07082152975
[17] A="Cameroon" | B="No" | C="2018 DHS"
    D:F  entered values: D=2018, E=5, F=1.8
    G:P  entered values: G=53.9, H=59.8, I=50.4, J=50.6, K=59.7, L=57, M=76.2, N=76.4, O=7.9, P=2.3  fmt 0.0
    Q  =IFERROR(SUM(O17:P17),"-")   <- as written in Q17  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=10.2
    R  =100-SUM(N17:P17)   <- as written in R17  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=13.4
    S  =IFERROR(Q17/(100-N17),"-")   <- as written in S17  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.4322033898
    T  =E17*(G17/100)   <- as written in T17  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.695
    U  =IFERROR(F17*(M17/100),"-")   <- as written in U17  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.3716
    V  =IFERROR(T17/U17,"-")   <- as written in V17  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.964858559
    W:AA  =IFERROR((H17-$G17)/H17,"-")   <- as written in W17  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.09866220736, X=-0.06944444444, Y=-0.0652173913, Z=0.09715242881, AA=0.05438596491
[18] A="Cameroon" | B="No" | C="2022 MIS"
    D:F  entered values: D=2022, E=4.9, F=2.1
    G:P  entered values: G=53.6, H=57.5, I=53.2, J=50.3, K=58.2, L=53.3, M=63.3, N=82.1, O=5.7, P=1.3  fmt 0.0
    Q  =IFERROR(SUM(O18:P18),"-")   <- as written in Q18  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=7
    R  =100-SUM(N18:P18)   <- as written in R18  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=10.9
    S  =IFERROR(Q18/(100-N18),"-")   <- as written in S18  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3910614525
    T  =E18*(G18/100)   <- as written in T18  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.6264
    U  =IFERROR(F18*(M18/100),"-")   <- as written in U18  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.3293
    V  =IFERROR(T18/U18,"-")   <- as written in V18  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.975776725
    W:AA  =IFERROR((H18-$G18)/H18,"-")   <- as written in W18  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.06782608696, X=-0.007518796992, Y=-0.06560636183, Z=0.07903780069, AA=-0.005628517824
[19] A="Cameroon" | B="No" | C="2011 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2011, E=5, F=0.6
    G:M  entered values: G=14.8, H=21, I=10.8, J=14.8, K=18.3, L=11.4, M=61.9  fmt 0.0
    Q  =IFERROR(SUM(O19:P19),"-")   <- as written in Q19  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q19/(100-N19),"-")   <- as written in S19  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E19*(G19/100)   <- as written in T19  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.74
    U  =IFERROR(F19*(M19/100),"-")   <- as written in U19  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.3714
    V  =IFERROR(T19/U19,"-")   <- as written in V19  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.992460959
    W:AA  =IFERROR((H19-$G19)/H19,"-")   <- as written in W19  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2952380952, X=-0.3703703704, Y=0, Z=0.1912568306, AA=-0.298245614
[20] A="Cameroon" | B="No" | C="2004 DHS" | M:P="-" | R="-"
    D:F  entered values: D=2004, E=4.8, F=0
    G:L  entered values: G=0.8, H=1.1, I=0.5, J=0.9, K=1, L=0.5  fmt 0.0
    Q  =IFERROR(SUM(O20:P20),"-")   <- as written in Q20  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q20/(100-N20),"-")   <- as written in S20  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E20*(G20/100)   <- as written in T20  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.0384
    U  =IFERROR(F20*(M20/100),"-")   <- as written in U20  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=-
    V  =IFERROR(T20/U20,"-")   <- as written in V20  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H20-$G20)/H20,"-")   <- as written in W20  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2727272727, X=-0.6, Y=0.1111111111, Z=0.2, AA=-0.6
[21] A="Chad" | B="Yes" | C="2014-15 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2014.5, E=5.8, F=2
    G:M  entered values: G=33.3, H=36.4, I=28.6, J=36.5, K=35.4, L=33.2, M=48.6  fmt 0.0
    Q  =IFERROR(SUM(O21:P21),"-")   <- as written in Q21  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q21/(100-N21),"-")   <- as written in S21  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E21*(G21/100)   <- as written in T21  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.9314
    U  =IFERROR(F21*(M21/100),"-")   <- as written in U21  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.972
    V  =IFERROR(T21/U21,"-")   <- as written in V21  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.987037037
    W:AA  =IFERROR((H21-$G21)/H21,"-")   <- as written in W21  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.08516483516, X=-0.1643356643, Y=0.08767123288, Z=0.0593220339, AA=-0.003012048193
[22] A="Comoros" | B="No" | C="2012 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2012, E=5.4, F=1.2
    G:M  entered values: G=38.4, H=41.1, I=33.8, J=34.9, K=45.7, L=45.5, M=92  fmt 0.0
    Q  =IFERROR(SUM(O22:P22),"-")   <- as written in Q22  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q22/(100-N22),"-")   <- as written in S22  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E22*(G22/100)   <- as written in T22  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.0736
    U  =IFERROR(F22*(M22/100),"-")   <- as written in U22  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.104
    V  =IFERROR(T22/U22,"-")   <- as written in V22  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.87826087
    W:AA  =IFERROR((H22-$G22)/H22,"-")   <- as written in W22  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.06569343066, X=-0.1360946746, Y=-0.100286533, Z=0.1597374179, AA=0.156043956
[23] A="Congo" | B="No" | C="2011-12 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2011.5, E=4.3, F=0.5
    G:M  entered values: G=26, H=31.5, I=27.7, J=24.3, K=24.7, L=19.4, M=89.2  fmt 0.0
    Q  =IFERROR(SUM(O23:P23),"-")   <- as written in Q23  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q23/(100-N23),"-")   <- as written in S23  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E23*(G23/100)   <- as written in T23  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.118
    U  =IFERROR(F23*(M23/100),"-")   <- as written in U23  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.446
    V  =IFERROR(T23/U23,"-")   <- as written in V23  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.506726457
    W:AA  =IFERROR((H23-$G23)/H23,"-")   <- as written in W23  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1746031746, X=0.06137184116, Y=-0.06995884774, Z=-0.05263157895, AA=-0.3402061856
[24] A="Congo" | B="No" | C="2005 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2005, E=5.2, F=0.1
    G:M  entered values: G=5.5, H=6, I=5.5, J=5.1, K=6.6, L=4, M=94  fmt 0.0
    Q  =IFERROR(SUM(O24:P24),"-")   <- as written in Q24  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q24/(100-N24),"-")   <- as written in S24  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E24*(G24/100)   <- as written in T24  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.286
    U  =IFERROR(F24*(M24/100),"-")   <- as written in U24  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.094
    V  =IFERROR(T24/U24,"-")   <- as written in V24  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=3.042553191
    W:AA  =IFERROR((H24-$G24)/H24,"-")   <- as written in W24  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.08333333333, X=0, Y=-0.07843137255, Z=0.1666666667, AA=-0.375
[25] A="Cote d'Ivoire" | B="No" | C="2021 DHS"
    D:F  entered values: D=2021, E=4.4, F=1.9
    G:P  entered values: G=51.8, H=58.5, I=50.1, J=46.9, K=56.1, L=55.7, M=58.4, N=95.9, O=2.1, P=0.5  fmt 0.0
    Q  =IFERROR(SUM(O25:P25),"-")   <- as written in Q25  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=2.6
    R  =100-SUM(N25:P25)   <- as written in R25  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=1.5
    S  =IFERROR(Q25/(100-N25),"-")   <- as written in S25  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.6341463415
    T  =E25*(G25/100)   <- as written in T25  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.2792
    U  =IFERROR(F25*(M25/100),"-")   <- as written in U25  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.1096
    V  =IFERROR(T25/U25,"-")   <- as written in V25  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.05407354
    W:AA  =IFERROR((H25-$G25)/H25,"-")   <- as written in W25  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1145299145, X=-0.03393213573, Y=-0.1044776119, Z=0.07664884135, AA=0.07001795332
[26] A="Cote d'Ivoire" | B="No" | C="2011-12 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2011.5, E=5.1, F=1.4
    G:M  entered values: G=33.2, H=37.2, I=26.9, J=30.9, K=42.1, L=40.6, M=58.8  fmt 0.0
    Q  =IFERROR(SUM(O26:P26),"-")   <- as written in Q26  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q26/(100-N26),"-")   <- as written in S26  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E26*(G26/100)   <- as written in T26  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.6932
    U  =IFERROR(F26*(M26/100),"-")   <- as written in U26  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.8232
    V  =IFERROR(T26/U26,"-")   <- as written in V26  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.056851312
    W:AA  =IFERROR((H26-$G26)/H26,"-")   <- as written in W26  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1075268817, X=-0.2342007435, Y=-0.07443365696, Z=0.2114014252, AA=0.1822660099
[27] A="Cote d'Ivoire" | B="No" | C="2005 AIS" | L="-" | N:P="-" | R="-"
    D:F  entered values: D=2005, E=5.5, F=0
    G:K,M  entered values: G=1.1, H=1.3, I=0.5, J=1.5, K=1.2, M=86.7  fmt 0.0
    Q  =IFERROR(SUM(O27:P27),"-")   <- as written in Q27  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q27/(100-N27),"-")   <- as written in S27  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E27*(G27/100)   <- as written in T27  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.0605
    U  =IFERROR(F27*(M27/100),"-")   <- as written in U27  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0
    V  =IFERROR(T27/U27,"-")   <- as written in V27  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H27-$G27)/H27,"-")   <- as written in W27  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1538461538, X=-1.2, Y=0.2666666667, Z=0.08333333333, AA=-
[28] A="DRC" | B="Yes" | C="2013-14 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013.5, E=5.3, F=1.3
    G:M  entered values: G=50.2, H=55.8, I=41.6, J=50.9, K=60.7, L=53.1, M=82.8  fmt 0.0
    Q  =IFERROR(SUM(O28:P28),"-")   <- as written in Q28  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q28/(100-N28),"-")   <- as written in S28  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E28*(G28/100)   <- as written in T28  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.6606
    U  =IFERROR(F28*(M28/100),"-")   <- as written in U28  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.0764
    V  =IFERROR(T28/U28,"-")   <- as written in V28  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.471757711
    W:AA  =IFERROR((H28-$G28)/H28,"-")   <- as written in W28  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1003584229, X=-0.2067307692, Y=0.0137524558, Z=0.1729818781, AA=0.05461393597
[29] A="DRC" | B="Yes" | C="2007 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2007, E=5.4, F=0.1
    G:M  entered values: G=4.3, H=5.8, I=2.5, J=4.7, K=6.1, L=3.6, M=80.7  fmt 0.0
    Q  =IFERROR(SUM(O29:P29),"-")   <- as written in Q29  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q29/(100-N29),"-")   <- as written in S29  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E29*(G29/100)   <- as written in T29  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.2322
    U  =IFERROR(F29*(M29/100),"-")   <- as written in U29  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.0807
    V  =IFERROR(T29/U29,"-")   <- as written in V29  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.87732342
    W:AA  =IFERROR((H29-$G29)/H29,"-")   <- as written in W29  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2586206897, X=-0.72, Y=0.08510638298, Z=0.2950819672, AA=-0.1944444444
[30] A="Eswatini" | B="No" | C="2006-07 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2006.5, E=4.6, F=0.1
    G:M  entered values: G=0.3, H=0.6, I=0.1, J=0.3, K=0.5, L=0, M=15  fmt 0.0
    Q  =IFERROR(SUM(O30:P30),"-")   <- as written in Q30  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q30/(100-N30),"-")   <- as written in S30  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E30*(G30/100)   <- as written in T30  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.0138
    U  =IFERROR(F30*(M30/100),"-")   <- as written in U30  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.015
    V  =IFERROR(T30/U30,"-")   <- as written in V30  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=0.92
    W:AA  =IFERROR((H30-$G30)/H30,"-")   <- as written in W30  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.5, X=-2, Y=0, Z=0.4, AA=-
[31] A="Ethiopia" | B="No" | C="2005 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2005, E=5, F=0
    G:M  entered values: G=1.1, H=1.5, I=0.8, J=1.2, K=1.8, L=0.6, M=61.2  fmt 0.0
    Q  =IFERROR(SUM(O31:P31),"-")   <- as written in Q31  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q31/(100-N31),"-")   <- as written in S31  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E31*(G31/100)   <- as written in T31  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.055
    U  =IFERROR(F31*(M31/100),"-")   <- as written in U31  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0
    V  =IFERROR(T31/U31,"-")   <- as written in V31  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H31-$G31)/H31,"-")   <- as written in W31  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2666666667, X=-0.375, Y=0.08333333333, Z=0.3888888889, AA=-0.8333333333
[32] A="Gabon" | B="No" | C="2019-21 DHS"
    D:F  entered values: D=2020, E=3.9, F=0.4
    G:P  entered values: G=14.4, H=19, I=13.9, J=11.1, K=14.6, L=18.2, M=81.8, N=17.4, O=5.1, P=1.2  fmt 0.0
    Q  =IFERROR(SUM(O32:P32),"-")   <- as written in Q32  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=6.3
    R  =100-SUM(N32:P32)   <- as written in R32  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=76.3
    S  =IFERROR(Q32/(100-N32),"-")   <- as written in S32  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.07627118644
    T  =E32*(G32/100)   <- as written in T32  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=0.5616
    U  =IFERROR(F32*(M32/100),"-")   <- as written in U32  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.3272
    V  =IFERROR(T32/U32,"-")   <- as written in V32  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.716381418
    W:AA  =IFERROR((H32-$G32)/H32,"-")   <- as written in W32  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.2421052632, X=-0.03597122302, Y=-0.2972972973, Z=0.01369863014, AA=0.2087912088
[33] A="Gabon" | B="No" | C="2012 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2012, E=4.1, F=0.6
    G:M  entered values: G=26.7, H=38.8, I=26.5, J=22.6, K=25.9, L=24.2, M=86.6  fmt 0.0
    Q  =IFERROR(SUM(O33:P33),"-")   <- as written in Q33  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q33/(100-N33),"-")   <- as written in S33  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E33*(G33/100)   <- as written in T33  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.0947
    U  =IFERROR(F33*(M33/100),"-")   <- as written in U33  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.5196
    V  =IFERROR(T33/U33,"-")   <- as written in V33  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.106812933
    W:AA  =IFERROR((H33-$G33)/H33,"-")   <- as written in W33  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.3118556701, X=-0.007547169811, Y=-0.1814159292, Z=-0.03088803089, AA=-0.1033057851
[34] A="Gambia" | B="No" | C="2019-20 DHS"
    D:F  entered values: D=2019.5, E=8.1, F=2.8
    G:P  entered values: G=37.8, H=44, I=38.1, J=31.3, K=40.9, L=44.5, M=55, N=92.8, O=1.9, P=0.8  fmt 0.0
    Q  =IFERROR(SUM(O34:P34),"-")   <- as written in Q34  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=2.7
    R  =100-SUM(N34:P34)   <- as written in R34  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=4.5
    S  =IFERROR(Q34/(100-N34),"-")   <- as written in S34  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.375
    T  =E34*(G34/100)   <- as written in T34  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=3.0618
    U  =IFERROR(F34*(M34/100),"-")   <- as written in U34  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.54
    V  =IFERROR(T34/U34,"-")   <- as written in V34  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.988181818
    W:AA  =IFERROR((H34-$G34)/H34,"-")   <- as written in W34  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1409090909, X=0.007874015748, Y=-0.2076677316, Z=0.07579462103, AA=0.1505617978
[35] A="Gambia" | B="No" | C="2013 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013, E=8.2, F=1.9
    G:M  entered values: G=36.9, H=47, I=33.6, J=32, K=41, L=40.5, M=74.3  fmt 0.0
    Q  =IFERROR(SUM(O35:P35),"-")   <- as written in Q35  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q35/(100-N35),"-")   <- as written in S35  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E35*(G35/100)   <- as written in T35  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.0258
    U  =IFERROR(F35*(M35/100),"-")   <- as written in U35  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.4117
    V  =IFERROR(T35/U35,"-")   <- as written in V35  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.143373238
    W:AA  =IFERROR((H35-$G35)/H35,"-")   <- as written in W35  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.214893617, X=-0.09821428571, Y=-0.153125, Z=0.1, AA=0.08888888889
[36] A="Ghana" | B="No" | C="2022 DHS"
    D:F  entered values: D=2022, E=3.5, F=1.6
    G:P  entered values: G=39.7, H=49, I=40.7, J=33.4, K=39.4, L=41.6, M=49, N=71.3, O=7, P=2.5  fmt 0.0
    Q  =IFERROR(SUM(O36:P36),"-")   <- as written in Q36  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=9.5
    R  =100-SUM(N36:P36)   <- as written in R36  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=19.2
    S  =IFERROR(Q36/(100-N36),"-")   <- as written in S36  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.331010453
    T  =E36*(G36/100)   <- as written in T36  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.3895
    U  =IFERROR(F36*(M36/100),"-")   <- as written in U36  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.784
    V  =IFERROR(T36/U36,"-")   <- as written in V36  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.772321429
    W:AA  =IFERROR((H36-$G36)/H36,"-")   <- as written in W36  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1897959184, X=0.02457002457, Y=-0.1886227545, Z=-0.007614213198, AA=0.04567307692
[37] A="Ghana" | B="No" | C="2019 MIS"
    D:F  entered values: D=2019, E=3.8, F=1.8
    G:P  entered values: G=43.2, H=54.1, I=44.1, J=36.5, K=42.7, L=46.1, M=50.1, N=77.8, O=5.4, P=2.7  fmt 0.0
    Q  =IFERROR(SUM(O37:P37),"-")   <- as written in Q37  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=8.1
    R  =100-SUM(N37:P37)   <- as written in R37  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=14.1
    S  =IFERROR(Q37/(100-N37),"-")   <- as written in S37  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3648648649
    T  =E37*(G37/100)   <- as written in T37  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.6416
    U  =IFERROR(F37*(M37/100),"-")   <- as written in U37  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.9018
    V  =IFERROR(T37/U37,"-")   <- as written in V37  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.820359281
    W:AA  =IFERROR((H37-$G37)/H37,"-")   <- as written in W37  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.2014787431, X=0.02040816327, Y=-0.1835616438, Z=-0.01170960187, AA=0.06290672451
[38] A="Ghana" | B="No" | C="2016 MIS"
    D:F  entered values: D=2016, E=3.6, F=1.6
    G:P  entered values: G=41.7, H=52.2, I=41.8, J=36.2, K=41.9, L=41.4, M=47.7, N=85.2, O=3.8, P=1.6  fmt 0.0
    Q  =IFERROR(SUM(O38:P38),"-")   <- as written in Q38  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=5.4
    R  =100-SUM(N38:P38)   <- as written in R38  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=9.4
    S  =IFERROR(Q38/(100-N38),"-")   <- as written in S38  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3648648649
    T  =E38*(G38/100)   <- as written in T38  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.5012
    U  =IFERROR(F38*(M38/100),"-")   <- as written in U38  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.7632
    V  =IFERROR(T38/U38,"-")   <- as written in V38  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.966981132
    W:AA  =IFERROR((H38-$G38)/H38,"-")   <- as written in W38  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.2011494253, X=0.002392344498, Y=-0.1519337017, Z=0.00477326969, AA=-0.007246376812
[39] A="Ghana" | B="No" | C="2014 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2014, E=3.5, F=1.3
    G:M  entered values: G=35.7, H=46.6, I=34.4, J=30.5, K=36.8, L=36.4, M=48.6  fmt 0.0
    Q  =IFERROR(SUM(O39:P39),"-")   <- as written in Q39  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q39/(100-N39),"-")   <- as written in S39  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E39*(G39/100)   <- as written in T39  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.2495
    U  =IFERROR(F39*(M39/100),"-")   <- as written in U39  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.6318
    V  =IFERROR(T39/U39,"-")   <- as written in V39  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.977682811
    W:AA  =IFERROR((H39-$G39)/H39,"-")   <- as written in W39  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2339055794, X=-0.03779069767, Y=-0.1704918033, Z=0.02989130435, AA=0.01923076923
[40] A="Ghana" | B="No" | C="2008 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2008, E=3.7, F=0.6
    G:M  entered values: G=20.9, H=38.7, I=15.7, J=19.8, K=22.8, L=14.3, M=63.2  fmt 0.0
    Q  =IFERROR(SUM(O40:P40),"-")   <- as written in Q40  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q40/(100-N40),"-")   <- as written in S40  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E40*(G40/100)   <- as written in T40  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.7733
    U  =IFERROR(F40*(M40/100),"-")   <- as written in U40  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.3792
    V  =IFERROR(T40/U40,"-")   <- as written in V40  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.039293249
    W:AA  =IFERROR((H40-$G40)/H40,"-")   <- as written in W40  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.4599483204, X=-0.3312101911, Y=-0.05555555556, Z=0.08333333333, AA=-0.4615384615
[41] A="Ghana" | B="No" | C="2003 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2003, E=4, F=0
    G:M  entered values: G=2, H=3.9, I=1.2, J=2.1, K=2.3, L=1.2, M=79  fmt 0.0
    Q  =IFERROR(SUM(O41:P41),"-")   <- as written in Q41  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q41/(100-N41),"-")   <- as written in S41  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E41*(G41/100)   <- as written in T41  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.08
    U  =IFERROR(F41*(M41/100),"-")   <- as written in U41  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0
    V  =IFERROR(T41/U41,"-")   <- as written in V41  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H41-$G41)/H41,"-")   <- as written in W41  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.4871794872, X=-0.6666666667, Y=0.04761904762, Z=0.1304347826, AA=-0.6666666667
[42] A="Guinea" | B="Yes" | C="2021 MIS"
    D:F  entered values: D=2021, E=6.4, F=1.5
    G:P  entered values: G=33.4, H=38.2, I=26.3, J=30.2, K=41.7, L=42.3, M=72, N=83.1, O=6, P=4.3  fmt 0.0
    Q  =IFERROR(SUM(O42:P42),"-")   <- as written in Q42  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=10.3
    R  =100-SUM(N42:P42)   <- as written in R42  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=6.6
    S  =IFERROR(Q42/(100-N42),"-")   <- as written in S42  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.6094674556
    T  =E42*(G42/100)   <- as written in T42  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.1376
    U  =IFERROR(F42*(M42/100),"-")   <- as written in U42  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.08
    V  =IFERROR(T42/U42,"-")   <- as written in V42  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.979259259
    W:AA  =IFERROR((H42-$G42)/H42,"-")   <- as written in W42  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1256544503, X=-0.2699619772, Y=-0.1059602649, Z=0.1990407674, AA=0.2104018913
[43] A="Guinea" | B="Yes" | C="2018 DHS"
    D:F  entered values: D=2018, E=6.2, F=1.1
    G:P  entered values: G=22.7, H=26.6, I=18.3, J=21.8, K=27.4, L=26.1, M=64, N=90.8, O=4.1, P=1.9  fmt 0.0
    Q  =IFERROR(SUM(O43:P43),"-")   <- as written in Q43  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=6
    R  =100-SUM(N43:P43)   <- as written in R43  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=3.2
    S  =IFERROR(Q43/(100-N43),"-")   <- as written in S43  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.652173913
    T  =E43*(G43/100)   <- as written in T43  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.4074
    U  =IFERROR(F43*(M43/100),"-")   <- as written in U43  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.704
    V  =IFERROR(T43/U43,"-")   <- as written in V43  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.999147727
    W:AA  =IFERROR((H43-$G43)/H43,"-")   <- as written in W43  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1466165414, X=-0.2404371585, Y=-0.04128440367, Z=0.1715328467, AA=0.1302681992
[44] A="Guinea" | B="Yes" | C="2012 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2012, E=6.3, F=0.8
    G:M  entered values: G=18.9, H=26, I=12.5, J=18.4, K=25.8, L=20.8, M=68.7  fmt 0.0
    Q  =IFERROR(SUM(O44:P44),"-")   <- as written in Q44  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q44/(100-N44),"-")   <- as written in S44  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E44*(G44/100)   <- as written in T44  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.1907
    U  =IFERROR(F44*(M44/100),"-")   <- as written in U44  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.5496
    V  =IFERROR(T44/U44,"-")   <- as written in V44  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.166484716
    W:AA  =IFERROR((H44-$G44)/H44,"-")   <- as written in W44  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2730769231, X=-0.512, Y=-0.02717391304, Z=0.2674418605, AA=0.09134615385
[45] A="Guinea" | B="Yes" | C="2005 DHS" | L="-" | N:P="-" | R="-"
    D:F  entered values: D=2005, E=6.1, F=0
    G:K,M  entered values: G=1.1, H=1.4, I=0.7, J=1.3, K=1.2, M=76.5  fmt 0.0
    Q  =IFERROR(SUM(O45:P45),"-")   <- as written in Q45  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q45/(100-N45),"-")   <- as written in S45  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E45*(G45/100)   <- as written in T45  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.0671
    U  =IFERROR(F45*(M45/100),"-")   <- as written in U45  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0
    V  =IFERROR(T45/U45,"-")   <- as written in V45  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H45-$G45)/H45,"-")   <- as written in W45  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2142857143, X=-0.5714285714, Y=0.1538461538, Z=0.08333333333, AA=-
[46] A="Kenya" | B="No" | C="2020 MIS"
    D:F  entered values: D=2020, E=3.7, F=0.9
    G:P  entered values: G=34.9, H=42, I=31.4, J=32.8, K=37.2, L=37.1, M=80.2, N=43.1, O=12.8, P=2.8  fmt 0.0
    Q  =IFERROR(SUM(O46:P46),"-")   <- as written in Q46  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=15.6
    R  =100-SUM(N46:P46)   <- as written in R46  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=41.3
    S  =IFERROR(Q46/(100-N46),"-")   <- as written in S46  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.2741652021
    T  =E46*(G46/100)   <- as written in T46  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.2913
    U  =IFERROR(F46*(M46/100),"-")   <- as written in U46  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.7218
    V  =IFERROR(T46/U46,"-")   <- as written in V46  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.788999723
    W:AA  =IFERROR((H46-$G46)/H46,"-")   <- as written in W46  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.169047619, X=-0.1114649682, Y=-0.06402439024, Z=0.06182795699, AA=0.05929919137
[47] A="Kenya" | B="No" | C="2022 DHS"
    D:F  entered values: D=2022, E=3.7, F=1.2
    G:P  entered values: G=42.7, H=51.2, I=41.4, J=38.8, K=44.5, L=44.8, M=71.4, N=61.9, O=8.6, P=2.4  fmt 0.0
    Q  =IFERROR(SUM(O47:P47),"-")   <- as written in Q47  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=11
    R  =100-SUM(N47:P47)   <- as written in R47  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=27.1
    S  =IFERROR(Q47/(100-N47),"-")   <- as written in S47  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.2887139108
    T  =E47*(G47/100)   <- as written in T47  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.5799
    U  =IFERROR(F47*(M47/100),"-")   <- as written in U47  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.8568
    V  =IFERROR(T47/U47,"-")   <- as written in V47  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.843954248
    W:AA  =IFERROR((H47-$G47)/H47,"-")   <- as written in W47  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.166015625, X=-0.03140096618, Y=-0.1005154639, Z=0.0404494382, AA=0.046875
[48] A="Kenya" | B="No" | C="2015 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2015, E=3.6, F=1.3
    G:M  entered values: G=47.6, H=56.1, I=43.9, J=45.1, K=51, L=47.5, M=75.2  fmt 0.0
    Q  =IFERROR(SUM(O48:P48),"-")   <- as written in Q48  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q48/(100-N48),"-")   <- as written in S48  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E48*(G48/100)   <- as written in T48  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.7136
    U  =IFERROR(F48*(M48/100),"-")   <- as written in U48  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.9776
    V  =IFERROR(T48/U48,"-")   <- as written in V48  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.752864157
    W:AA  =IFERROR((H48-$G48)/H48,"-")   <- as written in W48  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1515151515, X=-0.08428246014, Y=-0.05543237251, Z=0.06666666667, AA=-0.002105263158
[49] A="Kenya" | B="No" | C="2014 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2014, E=3.9, F=1.1
    G:M  entered values: G=42.6, H=54.3, I=36.6, J=41.1, K=47.6, L=42, M=77.3  fmt 0.0
    Q  =IFERROR(SUM(O49:P49),"-")   <- as written in Q49  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q49/(100-N49),"-")   <- as written in S49  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E49*(G49/100)   <- as written in T49  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.6614
    U  =IFERROR(F49*(M49/100),"-")   <- as written in U49  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.8503
    V  =IFERROR(T49/U49,"-")   <- as written in V49  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.953898624
    W:AA  =IFERROR((H49-$G49)/H49,"-")   <- as written in W49  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2154696133, X=-0.1639344262, Y=-0.03649635036, Z=0.1050420168, AA=-0.01428571429
[50] A="Kenya" | B="No" | C="2008-09 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2008.5, E=4.2, F=1.1
    G:M  entered values: G=35.1, H=46.7, I=27.8, J=35.3, K=40.9, L=31.4, M=75.5  fmt 0.0
    Q  =IFERROR(SUM(O50:P50),"-")   <- as written in Q50  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q50/(100-N50),"-")   <- as written in S50  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E50*(G50/100)   <- as written in T50  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.4742
    U  =IFERROR(F50*(M50/100),"-")   <- as written in U50  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.8305
    V  =IFERROR(T50/U50,"-")   <- as written in V50  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.775075256
    W:AA  =IFERROR((H50-$G50)/H50,"-")   <- as written in W50  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2483940043, X=-0.2625899281, Y=0.00566572238, Z=0.141809291, AA=-0.1178343949
[51] A="Kenya" | B="No" | C="2003 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2003, E=4.3, F=0.1
    G:M  entered values: G=4.7, H=6, I=3.4, J=5.1, K=6.5, L=2.7, M=89.5  fmt 0.0
    Q  =IFERROR(SUM(O51:P51),"-")   <- as written in Q51  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q51/(100-N51),"-")   <- as written in S51  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E51*(G51/100)   <- as written in T51  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.2021
    U  =IFERROR(F51*(M51/100),"-")   <- as written in U51  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.0895
    V  =IFERROR(T51/U51,"-")   <- as written in V51  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.258100559
    W:AA  =IFERROR((H51-$G51)/H51,"-")   <- as written in W51  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2166666667, X=-0.3823529412, Y=0.07843137255, Z=0.2769230769, AA=-0.7407407407
[52] A="Liberia" | B="No" | C="2022 MIS" | P="-"
    D:F  entered values: D=2022, E=5, F=1.5
    G:O  entered values: G=43.9, H=50.3, I=39.4, J=38.3, K=50.6, L=54.1, M=65.4, N=71.8, O=4.7  fmt 0.0
    Q  =IFERROR(SUM(O52:P52),"-")   <- as written in Q52  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=4.7
    R  =100-SUM(N52:P52)   <- as written in R52  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=23.5
    S  =IFERROR(Q52/(100-N52),"-")   <- as written in S52  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.1666666667
    T  =E52*(G52/100)   <- as written in T52  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.195
    U  =IFERROR(F52*(M52/100),"-")   <- as written in U52  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.981
    V  =IFERROR(T52/U52,"-")   <- as written in V52  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.237512742
    W:AA  =IFERROR((H52-$G52)/H52,"-")   <- as written in W52  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1272365805, X=-0.114213198, Y=-0.1462140992, Z=0.1324110672, AA=0.1885397412
[53] A="Liberia" | B="No" | C="2019-20 DHS"
    D:F  entered values: D=2019.5, E=4.6, F=1
    G:P  entered values: G=39, H=44.3, I=34.1, J=35, K=46.3, L=46.6, M=74.7, N=80.4, O=4.4, P=1.6  fmt 0.0
    Q  =IFERROR(SUM(O53:P53),"-")   <- as written in Q53  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=6
    R  =100-SUM(N53:P53)   <- as written in R53  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=13.6
    S  =IFERROR(Q53/(100-N53),"-")   <- as written in S53  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.306122449
    T  =E53*(G53/100)   <- as written in T53  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.794
    U  =IFERROR(F53*(M53/100),"-")   <- as written in U53  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.747
    V  =IFERROR(T53/U53,"-")   <- as written in V53  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.401606426
    W:AA  =IFERROR((H53-$G53)/H53,"-")   <- as written in W53  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1196388262, X=-0.1436950147, Y=-0.1142857143, Z=0.1576673866, AA=0.1630901288
[54] A="Liberia" | B="No" | C="2016 MIS" | P="-"
    D:F  entered values: D=2016, E=5.2, F=1.2
    G:O  entered values: G=39.3, H=43.7, I=34.9, J=35.7, K=45.7, L=47.6, M=71.2, N=80.8, O=3.9  fmt 0.0
    Q  =IFERROR(SUM(O54:P54),"-")   <- as written in Q54  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=3.9
    R  =100-SUM(N54:P54)   <- as written in R54  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=15.3
    S  =IFERROR(Q54/(100-N54),"-")   <- as written in S54  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.203125
    T  =E54*(G54/100)   <- as written in T54  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.0436
    U  =IFERROR(F54*(M54/100),"-")   <- as written in U54  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.8544
    V  =IFERROR(T54/U54,"-")   <- as written in V54  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.391853933
    W:AA  =IFERROR((H54-$G54)/H54,"-")   <- as written in W54  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1006864989, X=-0.1260744986, Y=-0.1008403361, Z=0.1400437637, AA=0.1743697479
[55] A="Liberia" | B="No" | C="2013 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013, E=5, F=1
    G:M  entered values: G=31.7, H=38.1, I=24, J=30.4, K=38.6, L=39, M=67.4  fmt 0.0
    Q  =IFERROR(SUM(O55:P55),"-")   <- as written in Q55  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q55/(100-N55),"-")   <- as written in S55  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E55*(G55/100)   <- as written in T55  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.585
    U  =IFERROR(F55*(M55/100),"-")   <- as written in U55  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.674
    V  =IFERROR(T55/U55,"-")   <- as written in V55  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.351632047
    W:AA  =IFERROR((H55-$G55)/H55,"-")   <- as written in W55  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1679790026, X=-0.3208333333, Y=-0.04276315789, Z=0.1787564767, AA=0.1871794872
[56] A="Liberia" | B="No" | C="2011 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2011, E=4.5, F=0.7
    G:M  entered values: G=32.1, H=37.1, I=24.1, J=32.2, K=39.7, L=36, M=81.3  fmt 0.0
    Q  =IFERROR(SUM(O56:P56),"-")   <- as written in Q56  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q56/(100-N56),"-")   <- as written in S56  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E56*(G56/100)   <- as written in T56  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.4445
    U  =IFERROR(F56*(M56/100),"-")   <- as written in U56  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.5691
    V  =IFERROR(T56/U56,"-")   <- as written in V56  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.538218239
    W:AA  =IFERROR((H56-$G56)/H56,"-")   <- as written in W56  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1347708895, X=-0.3319502075, Y=0.003105590062, Z=0.1914357683, AA=0.1083333333
[57] A="Liberia" | B="No" | C="2009 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2009, E=5.6, F=0.7
    G:M  entered values: G=22.8, H=26.4, I=14.6, J=22.9, K=30.2, L=28.4, M=76  fmt 0.0
    Q  =IFERROR(SUM(O57:P57),"-")   <- as written in Q57  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q57/(100-N57),"-")   <- as written in S57  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E57*(G57/100)   <- as written in T57  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.2768
    U  =IFERROR(F57*(M57/100),"-")   <- as written in U57  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.532
    V  =IFERROR(T57/U57,"-")   <- as written in V57  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.4
    W:AA  =IFERROR((H57-$G57)/H57,"-")   <- as written in W57  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1363636364, X=-0.5616438356, Y=0.004366812227, Z=0.2450331126, AA=0.1971830986
[58] A="Madagascar" | B="No" | C="2021 DHS"
    D:F  entered values: D=2021, E=4.3, F=1.2
    G:P  entered values: G=48.8, H=55.6, I=45.1, J=46.7, K=51.1, L=51.8, M=77.3, N=56.9, O=4, P=1.6  fmt 0.0
    Q  =IFERROR(SUM(O58:P58),"-")   <- as written in Q58  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=5.6
    R  =100-SUM(N58:P58)   <- as written in R58  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=37.5
    S  =IFERROR(Q58/(100-N58),"-")   <- as written in S58  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.1299303944
    T  =E58*(G58/100)   <- as written in T58  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.0984
    U  =IFERROR(F58*(M58/100),"-")   <- as written in U58  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.9276
    V  =IFERROR(T58/U58,"-")   <- as written in V58  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.262181975
    W:AA  =IFERROR((H58-$G58)/H58,"-")   <- as written in W58  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1223021583, X=-0.08203991131, Y=-0.04496788009, Z=0.04500978474, AA=0.05791505792
[59] A="Madagascar" | B="No" | C="2016 MIS"
    D:F  entered values: D=2016, E=4.2, F=1.5
    G:P  entered values: G=68.2, H=73.4, I=66.1, J=66.4, K=69.5, L=69.3, M=78.7, N=72, O=0.8, P=0.5  fmt 0.0
    Q  =IFERROR(SUM(O59:P59),"-")   <- as written in Q59  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=1.3
    R  =100-SUM(N59:P59)   <- as written in R59  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=26.7
    S  =IFERROR(Q59/(100-N59),"-")   <- as written in S59  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.04642857143
    T  =E59*(G59/100)   <- as written in T59  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.8644
    U  =IFERROR(F59*(M59/100),"-")   <- as written in U59  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.1805
    V  =IFERROR(T59/U59,"-")   <- as written in V59  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.426429479
    W:AA  =IFERROR((H59-$G59)/H59,"-")   <- as written in W59  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.07084468665, X=-0.03177004539, Y=-0.02710843373, Z=0.01870503597, AA=0.01587301587
[60] A="Madagascar" | B="No" | C="2013 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2013, E=4.6, F=1.2
    G:M  entered values: G=55, H=62.3, I=51.4, J=53.3, K=58.9, L=54.3, M=83.1  fmt 0.0
    Q  =IFERROR(SUM(O60:P60),"-")   <- as written in Q60  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q60/(100-N60),"-")   <- as written in S60  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E60*(G60/100)   <- as written in T60  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.53
    U  =IFERROR(F60*(M60/100),"-")   <- as written in U60  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.9972
    V  =IFERROR(T60/U60,"-")   <- as written in V60  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.537103891
    W:AA  =IFERROR((H60-$G60)/H60,"-")   <- as written in W60  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1171749599, X=-0.07003891051, Y=-0.03189493433, Z=0.0662139219, AA=-0.01289134438
[61] A="Madagascar" | B="No" | C="2011 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2011, E=4.9, F=1.5
    G:M  entered values: G=68.4, H=76.6, I=65.7, J=66.2, K=69.3, L=66.9, M=85.8  fmt 0.0
    Q  =IFERROR(SUM(O61:P61),"-")   <- as written in Q61  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q61/(100-N61),"-")   <- as written in S61  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E61*(G61/100)   <- as written in T61  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.3516
    U  =IFERROR(F61*(M61/100),"-")   <- as written in U61  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.287
    V  =IFERROR(T61/U61,"-")   <- as written in V61  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.604195804
    W:AA  =IFERROR((H61-$G61)/H61,"-")   <- as written in W61  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1070496084, X=-0.04109589041, Y=-0.0332326284, Z=0.01298701299, AA=-0.02242152466
[62] A="Madagascar" | B="No" | C="2008-09 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2008.5, E=4.7, F=0.9
    G:M  entered values: G=36.6, H=45.8, I=28.9, J=37, K=44.5, L=35.1, M=81.4  fmt 0.0
    Q  =IFERROR(SUM(O62:P62),"-")   <- as written in Q62  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q62/(100-N62),"-")   <- as written in S62  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E62*(G62/100)   <- as written in T62  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.7202
    U  =IFERROR(F62*(M62/100),"-")   <- as written in U62  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.7326
    V  =IFERROR(T62/U62,"-")   <- as written in V62  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.348075348
    W:AA  =IFERROR((H62-$G62)/H62,"-")   <- as written in W62  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2008733624, X=-0.2664359862, Y=0.01081081081, Z=0.1775280899, AA=-0.04273504274
[63] A="Malawi" | B="No" | C="2015-16 DHS"
    D:F  entered values: D=2015.5, E=4.5, F=1
    G:P  entered values: G=33.9, H=42.7, I=25.8, J=35.4, K=40.8, L=34.7, M=73.3, N=31.8, O=16.5, P=2.7  fmt 0.0
    Q  =IFERROR(SUM(O63:P63),"-")   <- as written in Q63  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=19.2
    R  =100-SUM(N63:P63)   <- as written in R63  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=49
    S  =IFERROR(Q63/(100-N63),"-")   <- as written in S63  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.2815249267
    T  =E63*(G63/100)   <- as written in T63  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.5255
    U  =IFERROR(F63*(M63/100),"-")   <- as written in U63  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.733
    V  =IFERROR(T63/U63,"-")   <- as written in V63  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.081173261
    W:AA  =IFERROR((H63-$G63)/H63,"-")   <- as written in W63  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.206088993, X=-0.3139534884, Y=0.04237288136, Z=0.1691176471, AA=0.02305475504
[64] A="Malawi" | B="No" | C="2017 MIS"
    D:F  entered values: D=2017, E=4.5, F=1.7
    G:P  entered values: G=55.4, H=67.5, I=48, J=53.6, K=61.3, L=57.1, M=76.8, N=70.6, O=8.6, P=0.3  fmt 0.0
    Q  =IFERROR(SUM(O64:P64),"-")   <- as written in Q64  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=8.9
    R  =100-SUM(N64:P64)   <- as written in R64  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=20.5
    S  =IFERROR(Q64/(100-N64),"-")   <- as written in S64  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3027210884
    T  =E64*(G64/100)   <- as written in T64  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.493
    U  =IFERROR(F64*(M64/100),"-")   <- as written in U64  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.3056
    V  =IFERROR(T64/U64,"-")   <- as written in V64  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.909466912
    W:AA  =IFERROR((H64-$G64)/H64,"-")   <- as written in W64  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1792592593, X=-0.1541666667, Y=-0.03358208955, Z=0.09624796085, AA=0.02977232925
[65] A="Malawi" | B="No" | C="2014 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2014, E=4.1, F=1.2
    G:M  entered values: G=52.5, H=67.1, I=41.2, J=55.4, K=58, L=51.5, M=83.6  fmt 0.0
    Q  =IFERROR(SUM(O65:P65),"-")   <- as written in Q65  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q65/(100-N65),"-")   <- as written in S65  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E65*(G65/100)   <- as written in T65  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.1525
    U  =IFERROR(F65*(M65/100),"-")   <- as written in U65  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.0032
    V  =IFERROR(T65/U65,"-")   <- as written in V65  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.145633971
    W:AA  =IFERROR((H65-$G65)/H65,"-")   <- as written in W65  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.217585693, X=-0.2742718447, Y=0.0523465704, Z=0.09482758621, AA=-0.01941747573
[66] A="Malawi" | B="No" | C="2012 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2012, E=4.2, F=0.8
    G:M  entered values: G=41, H=55.9, I=30.3, J=42.2, K=47.8, L=37.7, M=89.2  fmt 0.0
    Q  =IFERROR(SUM(O66:P66),"-")   <- as written in Q66  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q66/(100-N66),"-")   <- as written in S66  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E66*(G66/100)   <- as written in T66  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.722
    U  =IFERROR(F66*(M66/100),"-")   <- as written in U66  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.7136
    V  =IFERROR(T66/U66,"-")   <- as written in V66  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.413116592
    W:AA  =IFERROR((H66-$G66)/H66,"-")   <- as written in W66  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2665474061, X=-0.3531353135, Y=0.02843601896, Z=0.1422594142, AA=-0.0875331565
[67] A="Malawi" | B="No" | C="2010 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2010, E=4.6, F=1
    G:M  entered values: G=29, H=39.4, I=21.3, J=31.4, K=35.3, L=21.8, M=65  fmt 0.0
    Q  =IFERROR(SUM(O67:P67),"-")   <- as written in Q67  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q67/(100-N67),"-")   <- as written in S67  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E67*(G67/100)   <- as written in T67  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.334
    U  =IFERROR(F67*(M67/100),"-")   <- as written in U67  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.65
    V  =IFERROR(T67/U67,"-")   <- as written in V67  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.052307692
    W:AA  =IFERROR((H67-$G67)/H67,"-")   <- as written in W67  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2639593909, X=-0.3615023474, Y=0.07643312102, Z=0.178470255, AA=-0.3302752294
[68] A="Malawi" | B="No" | C="2004 DHS" | I="-" | L:P="-" | R="-"
    D:F  entered values: D=2004, E=4.4, F=0.4
    G:H,J:K  entered values: G=11.9, H=14.8, J=15.3, K=13.4  fmt 0.0
    Q  =IFERROR(SUM(O68:P68),"-")   <- as written in Q68  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q68/(100-N68),"-")   <- as written in S68  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E68*(G68/100)   <- as written in T68  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.5236
    U  =IFERROR(F68*(M68/100),"-")   <- as written in U68  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=-
    V  =IFERROR(T68/U68,"-")   <- as written in V68  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H68-$G68)/H68,"-")   <- as written in W68  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1959459459, X=-, Y=0.2222222222, Z=0.1119402985, AA=-
[69] A="Mali" | B="No" | C="2018 DHS"
    D:F  entered values: D=2018, E=5.8, F=2.6
    G:P  entered values: G=72.9, H=79.1, I=68, J=71.8, K=78.1, L=74.8, M=88.7, N=61.5, O=8.5, P=5.4  fmt 0.0
    Q  =IFERROR(SUM(O69:P69),"-")   <- as written in Q69  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=13.9
    R  =100-SUM(N69:P69)   <- as written in R69  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=24.6
    S  =IFERROR(Q69/(100-N69),"-")   <- as written in S69  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.361038961
    T  =E69*(G69/100)   <- as written in T69  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=4.2282
    U  =IFERROR(F69*(M69/100),"-")   <- as written in U69  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=2.3062
    V  =IFERROR(T69/U69,"-")   <- as written in V69  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.833405602
    W:AA  =IFERROR((H69-$G69)/H69,"-")   <- as written in W69  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.0783817952, X=-0.07205882353, Y=-0.01532033426, Z=0.06658130602, AA=0.02540106952
[70] A="Mali" | B="No" | C="2021 MIS"
    D:F  entered values: D=2021, E=9.5, F=3.8
    G:P  entered values: G=67.7, H=73.4, I=62.4, J=64.2, K=74.1, L=75.1, M=90.6, N=65.9, O=6.3, P=3.8  fmt 0.0
    Q  =IFERROR(SUM(O70:P70),"-")   <- as written in Q70  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=10.1
    R  =100-SUM(N70:P70)   <- as written in R70  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=24
    S  =IFERROR(Q70/(100-N70),"-")   <- as written in S70  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.2961876833
    T  =E70*(G70/100)   <- as written in T70  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=6.4315
    U  =IFERROR(F70*(M70/100),"-")   <- as written in U70  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=3.4428
    V  =IFERROR(T70/U70,"-")   <- as written in V70  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.868101545
    W:AA  =IFERROR((H70-$G70)/H70,"-")   <- as written in W70  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.07765667575, X=-0.08493589744, Y=-0.05451713396, Z=0.08636977058, AA=0.09853528628
[71] A="Mali" | B="No" | C="2015 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2015, E=9, F=3.4
    G:M  entered values: G=63.9, H=71.2, I=56, J=61.5, K=71.9, L=69.6, M=90.7  fmt 0.0
    Q  =IFERROR(SUM(O71:P71),"-")   <- as written in Q71  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q71/(100-N71),"-")   <- as written in S71  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E71*(G71/100)   <- as written in T71  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=5.751
    U  =IFERROR(F71*(M71/100),"-")   <- as written in U71  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=3.0838
    V  =IFERROR(T71/U71,"-")   <- as written in V71  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.864906933
    W:AA  =IFERROR((H71-$G71)/H71,"-")   <- as written in W71  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1025280899, X=-0.1410714286, Y=-0.03902439024, Z=0.1112656467, AA=0.08189655172
[72] A="Mali" | B="No" | C="2012-13 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2012.5, E=5.7, F=2.1
    G:M  entered values: G=60.5, H=69, I=52.7, J=61.3, K=67.8, L=60.6, M=88.7  fmt 0.0
    Q  =IFERROR(SUM(O72:P72),"-")   <- as written in Q72  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q72/(100-N72),"-")   <- as written in S72  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E72*(G72/100)   <- as written in T72  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.4485
    U  =IFERROR(F72*(M72/100),"-")   <- as written in U72  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.8627
    V  =IFERROR(T72/U72,"-")   <- as written in V72  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.851344822
    W:AA  =IFERROR((H72-$G72)/H72,"-")   <- as written in W72  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1231884058, X=-0.1480075901, Y=0.01305057096, Z=0.1076696165, AA=0.001650165017
[73] A="Mali" | B="No" | C="2006 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2006, E=5.7, F=0.9
    G:M  entered values: G=21.4, H=27.1, I=15.4, J=21.3, K=27, L=23, M=72.7  fmt 0.0
    Q  =IFERROR(SUM(O73:P73),"-")   <- as written in Q73  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q73/(100-N73),"-")   <- as written in S73  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E73*(G73/100)   <- as written in T73  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.2198
    U  =IFERROR(F73*(M73/100),"-")   <- as written in U73  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.6543
    V  =IFERROR(T73/U73,"-")   <- as written in V73  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.864282439
    W:AA  =IFERROR((H73-$G73)/H73,"-")   <- as written in W73  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2103321033, X=-0.3896103896, Y=-0.004694835681, Z=0.2074074074, AA=0.06956521739
[74] A="Mauritania" | B="No" | C="2019-21 DHS"
    D:F  entered values: D=2020, E=6.2, F=0.6
    G:P  entered values: G=10.9, H=11.9, I=10, J=10, K=12.4, L=12.2, M=42, N=47.1, O=1.7, P=1  fmt 0.0
    Q  =IFERROR(SUM(O74:P74),"-")   <- as written in Q74  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=2.7
    R  =100-SUM(N74:P74)   <- as written in R74  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=50.2
    S  =IFERROR(Q74/(100-N74),"-")   <- as written in S74  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.05103969754
    T  =E74*(G74/100)   <- as written in T74  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=0.6758
    U  =IFERROR(F74*(M74/100),"-")   <- as written in U74  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.252
    V  =IFERROR(T74/U74,"-")   <- as written in V74  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.681746032
    W:AA  =IFERROR((H74-$G74)/H74,"-")   <- as written in W74  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.08403361345, X=-0.09, Y=-0.09, Z=0.1209677419, AA=0.106557377
[75] A="Mozambique" | B="No" | C="2018 MIS"
    D:F  entered values: D=2018, E=4.5, F=1.8
    G:P  entered values: G=68.4, H=72.7, I=65.8, J=66.3, K=74, L=68.6, M=85.4, N=87.3, O=4.4, P=0.1  fmt 0.0
    Q  =IFERROR(SUM(O75:P75),"-")   <- as written in Q75  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=4.5
    R  =100-SUM(N75:P75)   <- as written in R75  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=8.2
    S  =IFERROR(Q75/(100-N75),"-")   <- as written in S75  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3543307087
    T  =E75*(G75/100)   <- as written in T75  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=3.078
    U  =IFERROR(F75*(M75/100),"-")   <- as written in U75  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.5372
    V  =IFERROR(T75/U75,"-")   <- as written in V75  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.00234192
    W:AA  =IFERROR((H75-$G75)/H75,"-")   <- as written in W75  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.05914718019, X=-0.03951367781, Y=-0.03167420814, Z=0.07567567568, AA=0.002915451895
[76] A="Mozambique" | B="No" | C="2015 AIS" | N:P="-" | R="-"
    D:F  entered values: D=2015, E=4.5, F=1.5
    G:M  entered values: G=45.4, H=47.9, I=40.4, J=47.4, K=50.3, L=46.6, M=70.9  fmt 0.0
    Q  =IFERROR(SUM(O76:P76),"-")   <- as written in Q76  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q76/(100-N76),"-")   <- as written in S76  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E76*(G76/100)   <- as written in T76  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.043
    U  =IFERROR(F76*(M76/100),"-")   <- as written in U76  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.0635
    V  =IFERROR(T76/U76,"-")   <- as written in V76  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.921015515
    W:AA  =IFERROR((H76-$G76)/H76,"-")   <- as written in W76  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.05219206681, X=-0.1237623762, Y=0.04219409283, Z=0.09741550696, AA=0.02575107296
[77] A="Mozambique" | B="No" | C="2011 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2011, E=4.4, F=0.9
    G:M  entered values: G=29.5, H=35.7, I=23.3, J=32.3, K=34.6, L=23.6, M=68.3  fmt 0.0
    Q  =IFERROR(SUM(O77:P77),"-")   <- as written in Q77  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q77/(100-N77),"-")   <- as written in S77  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E77*(G77/100)   <- as written in T77  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.298
    U  =IFERROR(F77*(M77/100),"-")   <- as written in U77  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.6147
    V  =IFERROR(T77/U77,"-")   <- as written in V77  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.111599154
    W:AA  =IFERROR((H77-$G77)/H77,"-")   <- as written in W77  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1736694678, X=-0.2660944206, Y=0.0866873065, Z=0.1473988439, AA=-0.25
[78] A="Namibia" | B="No" | C="2013 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013, E=4.2, F=0.5
    G:M  entered values: G=3.9, H=5.6, I=3.1, J=3.5, K=3.9, L=4.9, M=21.1  fmt 0.0
    Q  =IFERROR(SUM(O78:P78),"-")   <- as written in Q78  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q78/(100-N78),"-")   <- as written in S78  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E78*(G78/100)   <- as written in T78  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.1638
    U  =IFERROR(F78*(M78/100),"-")   <- as written in U78  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.1055
    V  =IFERROR(T78/U78,"-")   <- as written in V78  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.552606635
    W:AA  =IFERROR((H78-$G78)/H78,"-")   <- as written in W78  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.3035714286, X=-0.2580645161, Y=-0.1142857143, Z=0, AA=0.2040816327
[79] A="Namibia" | B="No" | C="2006-07 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2006.5, E=4.5, F=0.3
    G:M  entered values: G=5.5, H=10.5, I=4.2, J=4.9, K=6.1, L=3.5, M=42.8  fmt 0.0
    Q  =IFERROR(SUM(O79:P79),"-")   <- as written in Q79  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q79/(100-N79),"-")   <- as written in S79  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E79*(G79/100)   <- as written in T79  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.2475
    U  =IFERROR(F79*(M79/100),"-")   <- as written in U79  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.1284
    V  =IFERROR(T79/U79,"-")   <- as written in V79  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.927570093
    W:AA  =IFERROR((H79-$G79)/H79,"-")   <- as written in W79  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.4761904762, X=-0.3095238095, Y=-0.1224489796, Z=0.09836065574, AA=-0.5714285714
[80] A="Niger" | B="No" | C="2021 MIS"
    D:F  entered values: D=2021, E=6.4, F=3
    G:P  entered values: G=78.2, H=85.7, I=76.1, J=72.7, K=82, L=82.5, M=81.1, N=79.5, O=6.3, P=1.1  fmt 0.0
    Q  =IFERROR(SUM(O80:P80),"-")   <- as written in Q80  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=7.4
    R  =100-SUM(N80:P80)   <- as written in R80  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=13.1
    S  =IFERROR(Q80/(100-N80),"-")   <- as written in S80  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3609756098
    T  =E80*(G80/100)   <- as written in T80  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=5.0048
    U  =IFERROR(F80*(M80/100),"-")   <- as written in U80  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=2.433
    V  =IFERROR(T80/U80,"-")   <- as written in V80  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.057048911
    W:AA  =IFERROR((H80-$G80)/H80,"-")   <- as written in W80  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.08751458576, X=-0.02759526938, Y=-0.07565337001, Z=0.04634146341, AA=0.05212121212
[81] A="Niger" | B="No" | C="2012 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2012, E=5.9, F=1.1
    G:M  entered values: G=13.8, H=20.1, I=10.2, J=15.1, K=14.6, L=9.4, M=30.8  fmt 0.0
    Q  =IFERROR(SUM(O81:P81),"-")   <- as written in Q81  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q81/(100-N81),"-")   <- as written in S81  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E81*(G81/100)   <- as written in T81  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.8142
    U  =IFERROR(F81*(M81/100),"-")   <- as written in U81  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.3388
    V  =IFERROR(T81/U81,"-")   <- as written in V81  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.403187721
    W:AA  =IFERROR((H81-$G81)/H81,"-")   <- as written in W81  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.3134328358, X=-0.3529411765, Y=0.08609271523, Z=0.05479452055, AA=-0.4680851064
[82] A="Niger" | B="No" | C="2006 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2006, E=6.1, F=0.6
    G:M  entered values: G=4.4, H=7.4, I=4.6, J=5.5, K=5.3, L=2, M=20.8  fmt 0.0
    Q  =IFERROR(SUM(O82:P82),"-")   <- as written in Q82  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q82/(100-N82),"-")   <- as written in S82  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E82*(G82/100)   <- as written in T82  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.2684
    U  =IFERROR(F82*(M82/100),"-")   <- as written in U82  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.1248
    V  =IFERROR(T82/U82,"-")   <- as written in V82  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.150641026
    W:AA  =IFERROR((H82-$G82)/H82,"-")   <- as written in W82  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.4054054054, X=0.04347826087, Y=0.2, Z=0.1698113208, AA=-1.2
[83] A="Nigeria" | B="Yes" | C="2018 DHS"
    D:F  entered values: D=2018, E=4.7, F=1.3
    G:P  entered values: G=43.2, H=52.2, I=39.6, J=41.9, K=42.9, L=42.4, M=80.6, N=72.3, O=3.8, P=7  fmt 0.0
    Q  =IFERROR(SUM(O83:P83),"-")   <- as written in Q83  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=10.8
    R  =100-SUM(N83:P83)   <- as written in R83  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=16.9
    S  =IFERROR(Q83/(100-N83),"-")   <- as written in S83  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3898916968
    T  =E83*(G83/100)   <- as written in T83  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.0304
    U  =IFERROR(F83*(M83/100),"-")   <- as written in U83  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.0478
    V  =IFERROR(T83/U83,"-")   <- as written in V83  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.937774384
    W:AA  =IFERROR((H83-$G83)/H83,"-")   <- as written in W83  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1724137931, X=-0.09090909091, Y=-0.03102625298, Z=-0.006993006993, AA=-0.01886792453
[84] A="Nigeria" | B="Yes" | C="2021 MIS"
    D:F  entered values: D=2021, E=5.3, F=1.3
    G:P  entered values: G=36.4, H=41.2, I=35, J=35, K=37.3, L=36.1, M=75.1, N=75.9, O=4.6, P=3.1  fmt 0.0
    Q  =IFERROR(SUM(O84:P84),"-")   <- as written in Q84  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=7.7
    R  =100-SUM(N84:P84)   <- as written in R84  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=16.4
    S  =IFERROR(Q84/(100-N84),"-")   <- as written in S84  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3195020747
    T  =E84*(G84/100)   <- as written in T84  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=1.9292
    U  =IFERROR(F84*(M84/100),"-")   <- as written in U84  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.9763
    V  =IFERROR(T84/U84,"-")   <- as written in V84  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.976031957
    W:AA  =IFERROR((H84-$G84)/H84,"-")   <- as written in W84  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1165048544, X=-0.04, Y=-0.04, Z=0.02412868633, AA=-0.008310249307
[85] A="Nigeria" | B="Yes" | C="2015 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2015, E=4.9, F=1.6
    G:M  entered values: G=37.3, H=43.6, I=35.6, J=36.4, K=35.1, L=37, M=60.8  fmt 0.0
    Q  =IFERROR(SUM(O85:P85),"-")   <- as written in Q85  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q85/(100-N85),"-")   <- as written in S85  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E85*(G85/100)   <- as written in T85  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.8277
    U  =IFERROR(F85*(M85/100),"-")   <- as written in U85  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.9728
    V  =IFERROR(T85/U85,"-")   <- as written in V85  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.878803454
    W:AA  =IFERROR((H85-$G85)/H85,"-")   <- as written in W85  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1444954128, X=-0.04775280899, Y=-0.02472527473, Z=-0.06267806268, AA=-0.008108108108
[86] A="Nigeria" | B="Yes" | C="2013 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013, E=4.6, F=1
    G:M  entered values: G=12.9, H=16.6, I=9.8, J=12.2, K=14.7, L=15.1, M=34.7  fmt 0.0
    Q  =IFERROR(SUM(O86:P86),"-")   <- as written in Q86  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q86/(100-N86),"-")   <- as written in S86  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E86*(G86/100)   <- as written in T86  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.5934
    U  =IFERROR(F86*(M86/100),"-")   <- as written in U86  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.347
    V  =IFERROR(T86/U86,"-")   <- as written in V86  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.710086455
    W:AA  =IFERROR((H86-$G86)/H86,"-")   <- as written in W86  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2228915663, X=-0.3163265306, Y=-0.05737704918, Z=0.1224489796, AA=0.1456953642
[87] A="Nigeria" | B="Yes" | C="2010 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2010, E=5.2, F=0.8
    G:M  entered values: G=22.9, H=28.9, I=18.3, J=22, K=27.6, L=20.7, M=78.3  fmt 0.0
    Q  =IFERROR(SUM(O87:P87),"-")   <- as written in Q87  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q87/(100-N87),"-")   <- as written in S87  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E87*(G87/100)   <- as written in T87  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.1908
    U  =IFERROR(F87*(M87/100),"-")   <- as written in U87  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.6264
    V  =IFERROR(T87/U87,"-")   <- as written in V87  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.901021711
    W:AA  =IFERROR((H87-$G87)/H87,"-")   <- as written in W87  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2076124567, X=-0.2513661202, Y=-0.04090909091, Z=0.1702898551, AA=-0.1062801932
[88] A="Nigeria" | B="Yes" | C="2008 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2008, E=4.4, F=0.1
    G:M  entered values: G=3.2, H=5.5, I=2.3, J=3.1, K=3.7, L=2.1, M=68  fmt 0.0
    Q  =IFERROR(SUM(O88:P88),"-")   <- as written in Q88  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q88/(100-N88),"-")   <- as written in S88  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E88*(G88/100)   <- as written in T88  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.1408
    U  =IFERROR(F88*(M88/100),"-")   <- as written in U88  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.068
    V  =IFERROR(T88/U88,"-")   <- as written in V88  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.070588235
    W:AA  =IFERROR((H88-$G88)/H88,"-")   <- as written in W88  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.4181818182, X=-0.3913043478, Y=-0.03225806452, Z=0.1351351351, AA=-0.5238095238
[89] A="Nigeria" | B="Yes" | C="2003 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2003, E=5, F=0
    G:M  entered values: G=1.2, H=1.2, I=0.9, J=1.2, K=1.3, L=1.7, M=49.8  fmt 0.0
    Q  =IFERROR(SUM(O89:P89),"-")   <- as written in Q89  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q89/(100-N89),"-")   <- as written in S89  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E89*(G89/100)   <- as written in T89  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.06
    U  =IFERROR(F89*(M89/100),"-")   <- as written in U89  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0
    V  =IFERROR(T89/U89,"-")   <- as written in V89  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H89-$G89)/H89,"-")   <- as written in W89  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0, X=-0.3333333333, Y=0, Z=0.07692307692, AA=0.2941176471
[90] A="Rwanda" | B="No" | C="2019-20 DHS"
    D:F  entered values: D=2019.5, E=4.3, F=1.3
    G:P  entered values: G=47.7, H=55.6, I=38.3, J=44.8, K=58.7, L=53.2, M=78, N=77.6, O=6.7, P=7.7  fmt 0.0
    Q  =IFERROR(SUM(O90:P90),"-")   <- as written in Q90  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=14.4
    R  =100-SUM(N90:P90)   <- as written in R90  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=8
    S  =IFERROR(Q90/(100-N90),"-")   <- as written in S90  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.6428571429
    T  =E90*(G90/100)   <- as written in T90  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.0511
    U  =IFERROR(F90*(M90/100),"-")   <- as written in U90  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.014
    V  =IFERROR(T90/U90,"-")   <- as written in V90  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.022781065
    W:AA  =IFERROR((H90-$G90)/H90,"-")   <- as written in W90  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1420863309, X=-0.2454308094, Y=-0.06473214286, Z=0.1873935264, AA=0.1033834586
[91] A="Rwanda" | B="No" | C="2017 MIS"
    D:F  entered values: D=2017, E=4, F=1.8
    G:P  entered values: G=63.9, H=68, I=57, J=62, K=72.3, L=70.2, M=71, N=90.8, O=2.1, P=4.1  fmt 0.0
    Q  =IFERROR(SUM(O91:P91),"-")   <- as written in Q91  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=6.2
    R  =100-SUM(N91:P91)   <- as written in R91  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=3
    S  =IFERROR(Q91/(100-N91),"-")   <- as written in S91  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.6739130435
    T  =E91*(G91/100)   <- as written in T91  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.556
    U  =IFERROR(F91*(M91/100),"-")   <- as written in U91  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.278
    V  =IFERROR(T91/U91,"-")   <- as written in V91  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2
    W:AA  =IFERROR((H91-$G91)/H91,"-")   <- as written in W91  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.06029411765, X=-0.1210526316, Y=-0.03064516129, Z=0.1161825726, AA=0.08974358974
[92] A="Rwanda" | B="No" | C="2014-15 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2014.5, E=4.3, F=1.6
    G:M  entered values: G=61.4, H=67.7, I=51.3, J=61.4, K=72.1, L=67.5, M=77.4  fmt 0.0
    Q  =IFERROR(SUM(O92:P92),"-")   <- as written in Q92  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q92/(100-N92),"-")   <- as written in S92  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E92*(G92/100)   <- as written in T92  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.6402
    U  =IFERROR(F92*(M92/100),"-")   <- as written in U92  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.2384
    V  =IFERROR(T92/U92,"-")   <- as written in V92  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.131944444
    W:AA  =IFERROR((H92-$G92)/H92,"-")   <- as written in W92  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.09305760709, X=-0.1968810916, Y=0, Z=0.1484049931, AA=0.09037037037
[93] A="Rwanda" | B="No" | C="2013 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2013, E=4.3, F=1.6
    G:M  entered values: G=60.9, H=74.1, I=50.1, J=59.5, K=73.1, L=61.1, M=72.2  fmt 0.0
    Q  =IFERROR(SUM(O93:P93),"-")   <- as written in Q93  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q93/(100-N93),"-")   <- as written in S93  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E93*(G93/100)   <- as written in T93  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.6187
    U  =IFERROR(F93*(M93/100),"-")   <- as written in U93  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.1552
    V  =IFERROR(T93/U93,"-")   <- as written in V93  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.266880194
    W:AA  =IFERROR((H93-$G93)/H93,"-")   <- as written in W93  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1781376518, X=-0.2155688623, Y=-0.02352941176, Z=0.1668946648, AA=0.003273322422
[94] A="Rwanda" | B="No" | C="2010 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2010, E=4.4, F=1.6
    G:M  entered values: G=57.7, H=69.6, I=47.9, J=56.8, K=69.7, L=55.9, M=68.5  fmt 0.0
    Q  =IFERROR(SUM(O94:P94),"-")   <- as written in Q94  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q94/(100-N94),"-")   <- as written in S94  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E94*(G94/100)   <- as written in T94  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.5388
    U  =IFERROR(F94*(M94/100),"-")   <- as written in U94  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.096
    V  =IFERROR(T94/U94,"-")   <- as written in V94  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.316423358
    W:AA  =IFERROR((H94-$G94)/H94,"-")   <- as written in W94  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1709770115, X=-0.2045929019, Y=-0.01584507042, Z=0.1721664275, AA=-0.03220035778
[95] A="Rwanda" | B="No" | C="2007-08 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2007.5, E=4.3, F=0.9
    G:M  entered values: G=39.7, H=56.5, I=29, J=39.1, K=52.4, L=29.4, M=82  fmt 0.0
    Q  =IFERROR(SUM(O95:P95),"-")   <- as written in Q95  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q95/(100-N95),"-")   <- as written in S95  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E95*(G95/100)   <- as written in T95  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.7071
    U  =IFERROR(F95*(M95/100),"-")   <- as written in U95  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.738
    V  =IFERROR(T95/U95,"-")   <- as written in V95  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.313143631
    W:AA  =IFERROR((H95-$G95)/H95,"-")   <- as written in W95  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2973451327, X=-0.3689655172, Y=-0.01534526854, Z=0.2423664122, AA=-0.3503401361
[96] A="Rwanda" | B="No" | C="2005 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2005, E=4.6, F=0.2
    G:M  entered values: G=8.7, H=12.6, I=5, J=9.6, K=12.3, L=5.3, M=82.4  fmt 0.0
    Q  =IFERROR(SUM(O96:P96),"-")   <- as written in Q96  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q96/(100-N96),"-")   <- as written in S96  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E96*(G96/100)   <- as written in T96  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.4002
    U  =IFERROR(F96*(M96/100),"-")   <- as written in U96  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.1648
    V  =IFERROR(T96/U96,"-")   <- as written in V96  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.428398058
    W:AA  =IFERROR((H96-$G96)/H96,"-")   <- as written in W96  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.3095238095, X=-0.74, Y=0.09375, Z=0.2926829268, AA=-0.641509434
[97] A="Sao Tome and Principe" | B="No" | C="2008-09 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2008.5, E=3.8, F=1.1
    G:M  entered values: G=45.9, H=56, I=42.9, J=45.3, K=50.9, L=37, M=82  fmt 0.0
    Q  =IFERROR(SUM(O97:P97),"-")   <- as written in Q97  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q97/(100-N97),"-")   <- as written in S97  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E97*(G97/100)   <- as written in T97  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.7442
    U  =IFERROR(F97*(M97/100),"-")   <- as written in U97  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.902
    V  =IFERROR(T97/U97,"-")   <- as written in V97  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.933702882
    W:AA  =IFERROR((H97-$G97)/H97,"-")   <- as written in W97  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1803571429, X=-0.06993006993, Y=-0.01324503311, Z=0.09823182711, AA=-0.2405405405
[98] A="Senegal" | B="No" | C="2020-21 MIS"
    D:F  entered values: D=2020.5, E=9.3, F=3
    G:P  entered values: G=46.4, H=46.5, I=42.8, J=44.3, K=51.9, L=54.7, M=81.4, N=71.9, O=0.9, P=15.7  fmt 0.0
    Q  =IFERROR(SUM(O98:P98),"-")   <- as written in Q98  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=16.6
    R  =100-SUM(N98:P98)   <- as written in R98  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=11.5
    S  =IFERROR(Q98/(100-N98),"-")   <- as written in S98  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.590747331
    T  =E98*(G98/100)   <- as written in T98  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=4.3152
    U  =IFERROR(F98*(M98/100),"-")   <- as written in U98  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=2.442
    V  =IFERROR(T98/U98,"-")   <- as written in V98  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.767076167
    W:AA  =IFERROR((H98-$G98)/H98,"-")   <- as written in W98  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.002150537634, X=-0.08411214953, Y=-0.04740406321, Z=0.105973025, AA=0.1517367459
[99] A="Senegal" | B="No" | C="2018 DHS"
    D:F  entered values: D=2018, E=8.7, F=3.2
    G:P  entered values: G=51.6, H=56.4, I=50.9, J=48.7, K=52.9, L=53.2, M=74.5, N=76.3, O=3, P=0.1  fmt 0.0
    Q  =IFERROR(SUM(O99:P99),"-")   <- as written in Q99  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=3.1
    R  =100-SUM(N99:P99)   <- as written in R99  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=20.6
    S  =IFERROR(Q99/(100-N99),"-")   <- as written in S99  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.1308016878
    T  =E99*(G99/100)   <- as written in T99  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=4.4892
    U  =IFERROR(F99*(M99/100),"-")   <- as written in U99  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=2.384
    V  =IFERROR(T99/U99,"-")   <- as written in V99  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.883053691
    W:AA  =IFERROR((H99-$G99)/H99,"-")   <- as written in W99  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.08510638298, X=-0.0137524558, Y=-0.05954825462, Z=0.02457466919, AA=0.03007518797
[100] A="Senegal" | B="No" | C="2019 DHS"
    D:F  entered values: D=2019, E=8.2, F=4.1
    G:P  entered values: G=62.5, H=65.4, I=62.7, J=59.6, K=62.2, L=65.6, M=68.2, N=86.9, O=1.3, P=0.1  fmt 0.0
    Q  =IFERROR(SUM(O100:P100),"-")   <- as written in Q100  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=1.4
    R  =100-SUM(N100:P100)   <- as written in R100  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=11.7
    S  =IFERROR(Q100/(100-N100),"-")   <- as written in S100  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.106870229
    T  =E100*(G100/100)   <- as written in T100  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=5.125
    U  =IFERROR(F100*(M100/100),"-")   <- as written in U100  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=2.7962
    V  =IFERROR(T100/U100,"-")   <- as written in V100  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.832844575
    W:AA  =IFERROR((H100-$G100)/H100,"-")   <- as written in W100  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.04434250765, X=0.003189792663, Y=-0.04865771812, Z=-0.004823151125, AA=0.04725609756
[101] A="Senegal" | B="No" | C="2017 DHS"
    D:F  entered values: D=2017, E=8.7, F=3.9
    G:P  entered values: G=56.9, H=60.7, I=56.6, J=53.8, K=56.6, L=61, M=68.6, N=90.6, O=1.5, P=0.2  fmt 0.0
    Q  =IFERROR(SUM(O101:P101),"-")   <- as written in Q101  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=1.7
    R  =100-SUM(N101:P101)   <- as written in R101  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=7.7
    S  =IFERROR(Q101/(100-N101),"-")   <- as written in S101  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.1808510638
    T  =E101*(G101/100)   <- as written in T101  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=4.9503
    U  =IFERROR(F101*(M101/100),"-")   <- as written in U101  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=2.6754
    V  =IFERROR(T101/U101,"-")   <- as written in V101  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.850302758
    W:AA  =IFERROR((H101-$G101)/H101,"-")   <- as written in W101  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.0626029654, X=-0.005300353357, Y=-0.05762081784, Z=-0.005300353357, AA=0.06721311475
[102] A="Senegal" | B="No" | C="2016 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2016, E=8.3, F=4.2
    G:M  entered values: G=63.1, H=66.6, I=63.6, J=60.8, K=63.5, L=62.6, M=68.2  fmt 0.0
    Q  =IFERROR(SUM(O102:P102),"-")   <- as written in Q102  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q102/(100-N102),"-")   <- as written in S102  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E102*(G102/100)   <- as written in T102  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=5.2373
    U  =IFERROR(F102*(M102/100),"-")   <- as written in U102  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=2.8644
    V  =IFERROR(T102/U102,"-")   <- as written in V102  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.828410836
    W:AA  =IFERROR((H102-$G102)/H102,"-")   <- as written in W102  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.05255255255, X=0.00786163522, Y=-0.03782894737, Z=0.006299212598, AA=-0.007987220447
[103] A="Senegal" | B="No" | C="2015 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2015, E=8.3, F=3.2
    G:M  entered values: G=51, H=55.4, I=50.2, J=48.3, K=50.9, L=53.7, M=70  fmt 0.0
    Q  =IFERROR(SUM(O103:P103),"-")   <- as written in Q103  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q103/(100-N103),"-")   <- as written in S103  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E103*(G103/100)   <- as written in T103  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=4.233
    U  =IFERROR(F103*(M103/100),"-")   <- as written in U103  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=2.24
    V  =IFERROR(T103/U103,"-")   <- as written in V103  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.889732143
    W:AA  =IFERROR((H103-$G103)/H103,"-")   <- as written in W103  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.07942238267, X=-0.01593625498, Y=-0.05590062112, Z=-0.001964636542, AA=0.05027932961
[104] A="Senegal" | B="No" | C="2014 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2014, E=8.6, F=2.9
    G:M  entered values: G=40.4, H=43.2, I=40.5, J=37.6, K=40.3, L=43.5, M=62.8  fmt 0.0
    Q  =IFERROR(SUM(O104:P104),"-")   <- as written in Q104  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q104/(100-N104),"-")   <- as written in S104  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E104*(G104/100)   <- as written in T104  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.4744
    U  =IFERROR(F104*(M104/100),"-")   <- as written in U104  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.8212
    V  =IFERROR(T104/U104,"-")   <- as written in V104  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.90775313
    W:AA  =IFERROR((H104-$G104)/H104,"-")   <- as written in W104  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.06481481481, X=0.002469135802, Y=-0.07446808511, Z=-0.002481389578, AA=0.07126436782
[105] A="Senegal" | B="No" | C="2012-13 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2012.5, E=9, F=2.8
    G:M  entered values: G=40.8, H=45.8, I=39.5, J=37.3, K=42, L=44.6, M=65.6  fmt 0.0
    Q  =IFERROR(SUM(O105:P105),"-")   <- as written in Q105  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q105/(100-N105),"-")   <- as written in S105  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E105*(G105/100)   <- as written in T105  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.672
    U  =IFERROR(F105*(M105/100),"-")   <- as written in U105  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.8368
    V  =IFERROR(T105/U105,"-")   <- as written in V105  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.99912892
    W:AA  =IFERROR((H105-$G105)/H105,"-")   <- as written in W105  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1091703057, X=-0.03291139241, Y=-0.09383378016, Z=0.02857142857, AA=0.08520179372
[106] A="Senegal" | B="No" | C="2010-11 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2010.5, E=9.3, F=1.9
    G:M  entered values: G=28.9, H=34.5, I=27.4, J=26.3, K=30.8, L=30.5, M=69.7  fmt 0.0
    Q  =IFERROR(SUM(O106:P106),"-")   <- as written in Q106  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q106/(100-N106),"-")   <- as written in S106  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E106*(G106/100)   <- as written in T106  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.6877
    U  =IFERROR(F106*(M106/100),"-")   <- as written in U106  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.3243
    V  =IFERROR(T106/U106,"-")   <- as written in V106  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.029525032
    W:AA  =IFERROR((H106-$G106)/H106,"-")   <- as written in W106  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1623188406, X=-0.05474452555, Y=-0.09885931559, Z=0.06168831169, AA=0.05245901639
[107] A="Senegal" | B="No" | C="2008-09 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2008.5, E=9.2, F=1.7
    G:M  entered values: G=23, H=29.2, I=19.9, J=20.5, K=24.8, L=26.6, M=64.3  fmt 0.0
    Q  =IFERROR(SUM(O107:P107),"-")   <- as written in Q107  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q107/(100-N107),"-")   <- as written in S107  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E107*(G107/100)   <- as written in T107  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.116
    U  =IFERROR(F107*(M107/100),"-")   <- as written in U107  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.0931
    V  =IFERROR(T107/U107,"-")   <- as written in V107  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.935778977
    W:AA  =IFERROR((H107-$G107)/H107,"-")   <- as written in W107  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2123287671, X=-0.1557788945, Y=-0.1219512195, Z=0.07258064516, AA=0.1353383459
[108] A="Senegal" | B="No" | C="2006 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2006, E=9.4, F=0.8
    G:M  entered values: G=12.2, H=16.4, I=10.5, J=10.6, K=13.6, L=13.2, M=66.1  fmt 0.0
    Q  =IFERROR(SUM(O108:P108),"-")   <- as written in Q108  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q108/(100-N108),"-")   <- as written in S108  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E108*(G108/100)   <- as written in T108  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.1468
    U  =IFERROR(F108*(M108/100),"-")   <- as written in U108  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.5288
    V  =IFERROR(T108/U108,"-")   <- as written in V108  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.168683812
    W:AA  =IFERROR((H108-$G108)/H108,"-")   <- as written in W108  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.256097561, X=-0.1619047619, Y=-0.1509433962, Z=0.1029411765, AA=0.07575757576
[109] A="Senegal" | B="No" | C="2005 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2005, E=8.7, F=0.4
    G:M  entered values: G=5.8, H=7.2, I=4.7, J=5.2, K=6.8, L=7.3, M=55.5  fmt 0.0
    Q  =IFERROR(SUM(O109:P109),"-")   <- as written in Q109  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q109/(100-N109),"-")   <- as written in S109  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E109*(G109/100)   <- as written in T109  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.5046
    U  =IFERROR(F109*(M109/100),"-")   <- as written in U109  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.222
    V  =IFERROR(T109/U109,"-")   <- as written in V109  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.272972973
    W:AA  =IFERROR((H109-$G109)/H109,"-")   <- as written in W109  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1944444444, X=-0.2340425532, Y=-0.1153846154, Z=0.1470588235, AA=0.2054794521
[110] A="Sierra Leone" | B="No" | C="2016 MIS"
    D:F  entered values: D=2016, E=5.9, F=1.2
    G:P  entered values: G=38.6, H=44.1, I=31.8, J=35.5, K=47, L=44.4, M=89, N=72.9, O=10.6, P=4.7  fmt 0.0
    Q  =IFERROR(SUM(O110:P110),"-")   <- as written in Q110  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=15.3
    R  =100-SUM(N110:P110)   <- as written in R110  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=11.8
    S  =IFERROR(Q110/(100-N110),"-")   <- as written in S110  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.5645756458
    T  =E110*(G110/100)   <- as written in T110  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.2774
    U  =IFERROR(F110*(M110/100),"-")   <- as written in U110  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.068
    V  =IFERROR(T110/U110,"-")   <- as written in V110  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.132397004
    W:AA  =IFERROR((H110-$G110)/H110,"-")   <- as written in W110  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1247165533, X=-0.213836478, Y=-0.08732394366, Z=0.1787234043, AA=0.1306306306
[111] A="Sierra Leone" | B="No" | C="2019 DHS"
    D:F  entered values: D=2019, E=5.3, F=1.3
    G:P  entered values: G=50.6, H=59.1, I=43.1, J=46.3, K=60.7, L=57.9, M=89.5, N=83.1, O=8, P=3.4  fmt 0.0
    Q  =IFERROR(SUM(O111:P111),"-")   <- as written in Q111  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=11.4
    R  =100-SUM(N111:P111)   <- as written in R111  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=5.5
    S  =IFERROR(Q111/(100-N111),"-")   <- as written in S111  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.674556213
    T  =E111*(G111/100)   <- as written in T111  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.6818
    U  =IFERROR(F111*(M111/100),"-")   <- as written in U111  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.1635
    V  =IFERROR(T111/U111,"-")   <- as written in V111  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.304941985
    W:AA  =IFERROR((H111-$G111)/H111,"-")   <- as written in W111  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1438240271, X=-0.1740139211, Y=-0.09287257019, Z=0.1663920923, AA=0.1260794473
[112] A="Sierra Leone" | B="No" | C="2013 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013, E=5.9, F=1.2
    G:M  entered values: G=41.8, H=49, I=31.2, J=38.3, K=54.8, L=51.3, M=91.9  fmt 0.0
    Q  =IFERROR(SUM(O112:P112),"-")   <- as written in Q112  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q112/(100-N112),"-")   <- as written in S112  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E112*(G112/100)   <- as written in T112  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.4662
    U  =IFERROR(F112*(M112/100),"-")   <- as written in U112  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.1028
    V  =IFERROR(T112/U112,"-")   <- as written in V112  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.236307581
    W:AA  =IFERROR((H112-$G112)/H112,"-")   <- as written in W112  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1469387755, X=-0.3397435897, Y=-0.09138381201, Z=0.2372262774, AA=0.1851851852
[113] A="Sierra Leone" | B="No" | C="2008 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2008, E=5.9, F=0.6
    G:M  entered values: G=19.2, H=25.8, I=11.8, J=20.3, K=28.2, L=19.6, M=88.7  fmt 0.0
    Q  =IFERROR(SUM(O113:P113),"-")   <- as written in Q113  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q113/(100-N113),"-")   <- as written in S113  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E113*(G113/100)   <- as written in T113  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.1328
    U  =IFERROR(F113*(M113/100),"-")   <- as written in U113  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.5322
    V  =IFERROR(T113/U113,"-")   <- as written in V113  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.128523112
    W:AA  =IFERROR((H113-$G113)/H113,"-")   <- as written in W113  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2558139535, X=-0.6271186441, Y=0.05418719212, Z=0.3191489362, AA=0.02040816327
[114] A="Tanzania" | B="No" | C="2022 DHS"
    D:F  entered values: D=2022, E=4.5, F=1.4
    G:P  entered values: G=53.4, H=58.9, I=52.1, J=51.8, K=55.4, L=50.5, M=81.7, N=43.1, O=13.8, P=6.5  fmt 0.0
    Q  =IFERROR(SUM(O114:P114),"-")   <- as written in Q114  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=20.3
    R  =100-SUM(N114:P114)   <- as written in R114  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=36.6
    S  =IFERROR(Q114/(100-N114),"-")   <- as written in S114  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3567662566
    T  =E114*(G114/100)   <- as written in T114  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.403
    U  =IFERROR(F114*(M114/100),"-")   <- as written in U114  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.1438
    V  =IFERROR(T114/U114,"-")   <- as written in V114  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.100891764
    W:AA  =IFERROR((H114-$G114)/H114,"-")   <- as written in W114  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.09337860781, X=-0.02495201536, Y=-0.03088803089, Z=0.03610108303, AA=-0.05742574257
[115] A="Tanzania" | B="No" | C="2017 MIS"
    D:F  entered values: D=2017, E=4.7, F=1.8
    G:P  entered values: G=52.2, H=54.6, I=49.7, J=51.6, K=56.5, L=51.6, M=66.7, N=57.5, O=3.4, P=1.3  fmt 0.0
    Q  =IFERROR(SUM(O115:P115),"-")   <- as written in Q115  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=4.7
    R  =100-SUM(N115:P115)   <- as written in R115  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=37.8
    S  =IFERROR(Q115/(100-N115),"-")   <- as written in S115  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.1105882353
    T  =E115*(G115/100)   <- as written in T115  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.4534
    U  =IFERROR(F115*(M115/100),"-")   <- as written in U115  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.2006
    V  =IFERROR(T115/U115,"-")   <- as written in V115  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.043478261
    W:AA  =IFERROR((H115-$G115)/H115,"-")   <- as written in W115  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.04395604396, X=-0.05030181087, Y=-0.01162790698, Z=0.07610619469, AA=-0.01162790698
[116] A="Tanzania" | B="No" | C="2015-16 DHS"
    D:F  entered values: D=2015.5, E=4.9, F=1.6
    G:P  entered values: G=49, H=54.4, I=46.7, J=49.2, K=50.4, L=44.8, M=69.4, N=60.3, O=4.5, P=1.3  fmt 0.0
    Q  =IFERROR(SUM(O116:P116),"-")   <- as written in Q116  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=5.8
    R  =100-SUM(N116:P116)   <- as written in R116  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=33.9
    S  =IFERROR(Q116/(100-N116),"-")   <- as written in S116  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.1460957179
    T  =E116*(G116/100)   <- as written in T116  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.401
    U  =IFERROR(F116*(M116/100),"-")   <- as written in U116  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.1104
    V  =IFERROR(T116/U116,"-")   <- as written in V116  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.162283862
    W:AA  =IFERROR((H116-$G116)/H116,"-")   <- as written in W116  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.09926470588, X=-0.04925053533, Y=0.00406504065, Z=0.02777777778, AA=-0.09375
[117] A="Tanzania" | B="No" | C="2011-12 AIS" | N:P="-" | R="-"
    D:F  entered values: D=2011.5, E=5.1, F=2.3
    G:M  entered values: G=68.4, H=72, I=66.1, J=66.5, K=74, L=67.2, M=75.1  fmt 0.0
    Q  =IFERROR(SUM(O117:P117),"-")   <- as written in Q117  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q117/(100-N117),"-")   <- as written in S117  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E117*(G117/100)   <- as written in T117  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.4884
    U  =IFERROR(F117*(M117/100),"-")   <- as written in U117  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.7273
    V  =IFERROR(T117/U117,"-")   <- as written in V117  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.019568112
    W:AA  =IFERROR((H117-$G117)/H117,"-")   <- as written in W117  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.05, X=-0.03479576399, Y=-0.02857142857, Z=0.07567567568, AA=-0.01785714286
[118] A="Tanzania" | B="No" | C="2010 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2010, E=5, F=1.2
    G:M  entered values: G=45.2, H=63.6, I=40.4, J=43.6, K=48.7, L=29.8, M=81.9  fmt 0.0
    Q  =IFERROR(SUM(O118:P118),"-")   <- as written in Q118  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q118/(100-N118),"-")   <- as written in S118  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E118*(G118/100)   <- as written in T118  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=2.26
    U  =IFERROR(F118*(M118/100),"-")   <- as written in U118  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.9828
    V  =IFERROR(T118/U118,"-")   <- as written in V118  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.2995523
    W:AA  =IFERROR((H118-$G118)/H118,"-")   <- as written in W118  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2893081761, X=-0.1188118812, Y=-0.03669724771, Z=0.07186858316, AA=-0.5167785235
[119] A="Tanzania" | B="No" | C="2007-08 AIS" | N:P="-" | R="-"
    D:F  entered values: D=2007.5, E=5, F=0.7
    G:M  entered values: G=20.4, H=25.7, I=16.5, J=22.6, K=22.7, L=13.5, M=70.7  fmt 0.0
    Q  =IFERROR(SUM(O119:P119),"-")   <- as written in Q119  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q119/(100-N119),"-")   <- as written in S119  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E119*(G119/100)   <- as written in T119  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.02
    U  =IFERROR(F119*(M119/100),"-")   <- as written in U119  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.4949
    V  =IFERROR(T119/U119,"-")   <- as written in V119  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.061022429
    W:AA  =IFERROR((H119-$G119)/H119,"-")   <- as written in W119  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2062256809, X=-0.2363636364, Y=0.09734513274, Z=0.1013215859, AA=-0.5111111111
[120] A="Tanzania" | B="No" | C="2004-05 DHS" | L:P="-" | R="-"
    D:F  entered values: D=2004.5, E=4.9, F=0.4
    G:K  entered values: G=14.9, H=16, I=14.5, J=19.5, K=14.4  fmt 0.0
    Q  =IFERROR(SUM(O120:P120),"-")   <- as written in Q120  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q120/(100-N120),"-")   <- as written in S120  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E120*(G120/100)   <- as written in T120  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.7301
    U  =IFERROR(F120*(M120/100),"-")   <- as written in U120  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=-
    V  =IFERROR(T120/U120,"-")   <- as written in V120  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H120-$G120)/H120,"-")   <- as written in W120  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.06875, X=-0.0275862069, Y=0.2358974359, Z=-0.03472222222, AA=-
[121] A="Togo" | B="Yes" | C="2017 MIS"
    D:F  entered values: D=2017, E=4.4, F=2.9
    G:P  entered values: G=62.5, H=69.7, I=62.8, J=58.1, K=61.4, L=64, M=52.3, N=68.1, O=0.8, P=0.3  fmt 0.0
    Q  =IFERROR(SUM(O121:P121),"-")   <- as written in Q121  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=1.1
    R  =100-SUM(N121:P121)   <- as written in R121  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=30.8
    S  =IFERROR(Q121/(100-N121),"-")   <- as written in S121  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.03448275862
    T  =E121*(G121/100)   <- as written in T121  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.75
    U  =IFERROR(F121*(M121/100),"-")   <- as written in U121  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.5167
    V  =IFERROR(T121/U121,"-")   <- as written in V121  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.813146964
    W:AA  =IFERROR((H121-$G121)/H121,"-")   <- as written in W121  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1032998565, X=0.004777070064, Y=-0.07573149742, Z=-0.01791530945, AA=0.0234375
[122] A="Togo" | B="Yes" | C="2013-14 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013.5, E=4.5, F=1.3
    G:M  entered values: G=33.6, H=42.8, I=30.3, J=31.1, K=36.3, L=33.6, M=61.2  fmt 0.0
    Q  =IFERROR(SUM(O122:P122),"-")   <- as written in Q122  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q122/(100-N122),"-")   <- as written in S122  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E122*(G122/100)   <- as written in T122  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.512
    U  =IFERROR(F122*(M122/100),"-")   <- as written in U122  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.7956
    V  =IFERROR(T122/U122,"-")   <- as written in V122  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.900452489
    W:AA  =IFERROR((H122-$G122)/H122,"-")   <- as written in W122  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.214953271, X=-0.1089108911, Y=-0.08038585209, Z=0.07438016529, AA=0
[123] A="Uganda" | B="Yes" | C="2016 DHS"
    D:F  entered values: D=2016, E=4.5, F=1.9
    G:P  entered values: G=55, H=62, I=47.1, J=55.5, K=62.7, L=57.9, M=74, N=74.2, O=6.5, P=2.6  fmt 0.0
    Q  =IFERROR(SUM(O123:P123),"-")   <- as written in Q123  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=9.1
    R  =100-SUM(N123:P123)   <- as written in R123  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=16.7
    S  =IFERROR(Q123/(100-N123),"-")   <- as written in S123  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.3527131783
    T  =E123*(G123/100)   <- as written in T123  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.475
    U  =IFERROR(F123*(M123/100),"-")   <- as written in U123  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.406
    V  =IFERROR(T123/U123,"-")   <- as written in V123  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.760312945
    W:AA  =IFERROR((H123-$G123)/H123,"-")   <- as written in W123  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1129032258, X=-0.1677282378, Y=0.009009009009, Z=0.1228070175, AA=0.05008635579
[124] A="Uganda" | B="Yes" | C="2018-19 MIS"
    D:F  entered values: D=2018.5, E=4.8, F=2.2
    G:P  entered values: G=59.2, H=60.3, I=53, J=58.8, K=69.2, L=67.5, M=74.3, N=90.5, O=3.6, P=0.6  fmt 0.0
    Q  =IFERROR(SUM(O124:P124),"-")   <- as written in Q124  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=4.2
    R  =100-SUM(N124:P124)   <- as written in R124  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=5.3
    S  =IFERROR(Q124/(100-N124),"-")   <- as written in S124  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.4421052632
    T  =E124*(G124/100)   <- as written in T124  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.8416
    U  =IFERROR(F124*(M124/100),"-")   <- as written in U124  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.6346
    V  =IFERROR(T124/U124,"-")   <- as written in V124  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=1.73840695
    W:AA  =IFERROR((H124-$G124)/H124,"-")   <- as written in W124  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.01824212272, X=-0.1169811321, Y=-0.006802721088, Z=0.1445086705, AA=0.122962963
[125] A="Uganda" | B="Yes" | C="2014-15 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2014.5, E=4.9, F=2.5
    G:M  entered values: G=68.6, H=74.3, I=62.4, J=66.5, K=77.9, L=74.1, M=74.4  fmt 0.0
    Q  =IFERROR(SUM(O125:P125),"-")   <- as written in Q125  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q125/(100-N125),"-")   <- as written in S125  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E125*(G125/100)   <- as written in T125  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=3.3614
    U  =IFERROR(F125*(M125/100),"-")   <- as written in U125  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=1.86
    V  =IFERROR(T125/U125,"-")   <- as written in V125  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.807204301
    W:AA  =IFERROR((H125-$G125)/H125,"-")   <- as written in W125  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.07671601615, X=-0.09935897436, Y=-0.03157894737, Z=0.1193838254, AA=0.07422402159
[126] A="Uganda" | B="Yes" | C="2011 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2011, E=4.9, F=1.3
    G:M  entered values: G=35, H=42.8, I=29, J=35.3, K=41.7, L=31.5, M=73.6  fmt 0.0
    Q  =IFERROR(SUM(O126:P126),"-")   <- as written in Q126  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q126/(100-N126),"-")   <- as written in S126  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E126*(G126/100)   <- as written in T126  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.715
    U  =IFERROR(F126*(M126/100),"-")   <- as written in U126  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.9568
    V  =IFERROR(T126/U126,"-")   <- as written in V126  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.79243311
    W:AA  =IFERROR((H126-$G126)/H126,"-")   <- as written in W126  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1822429907, X=-0.2068965517, Y=0.008498583569, Z=0.1606714628, AA=-0.1111111111
[127] A="Uganda" | B="Yes" | C="2009 MIS" | N:P="-" | R="-"
    D:F  entered values: D=2009, E=4.7, F=0.8
    G:M  entered values: G=25.6, H=32.8, I=17.6, J=26.9, K=33.7, L=26.2, M=77.8  fmt 0.0
    Q  =IFERROR(SUM(O127:P127),"-")   <- as written in Q127  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q127/(100-N127),"-")   <- as written in S127  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E127*(G127/100)   <- as written in T127  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.2032
    U  =IFERROR(F127*(M127/100),"-")   <- as written in U127  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.6224
    V  =IFERROR(T127/U127,"-")   <- as written in V127  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.933161954
    W:AA  =IFERROR((H127-$G127)/H127,"-")   <- as written in W127  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2195121951, X=-0.4545454545, Y=0.04832713755, Z=0.2403560831, AA=0.02290076336
[128] A="Uganda" | B="Yes" | C="2006 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2006, E=5, F=0.2
    G:M  entered values: G=7.4, H=9.7, I=4.4, J=9, K=9.7, L=6, M=80  fmt 0.0
    Q  =IFERROR(SUM(O128:P128),"-")   <- as written in Q128  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q128/(100-N128),"-")   <- as written in S128  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E128*(G128/100)   <- as written in T128  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.37
    U  =IFERROR(F128*(M128/100),"-")   <- as written in U128  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.16
    V  =IFERROR(T128/U128,"-")   <- as written in V128  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.3125
    W:AA  =IFERROR((H128-$G128)/H128,"-")   <- as written in W128  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2371134021, X=-0.6818181818, Y=0.1777777778, Z=0.2371134021, AA=-0.2333333333
[129] A="Zambia" | B="No" | C="2018 DHS" | O="-"
    D:F  entered values: D=2018, E=5, F=1.7
    G:N,P  entered values: G=46.4, H=51.6, I=39.2, J=44.2, K=56.5, L=57.4, M=64.2, N=89.7, P=1.5  fmt 0.0
    Q  =IFERROR(SUM(O129:P129),"-")   <- as written in Q129  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=1.5
    R  =100-SUM(N129:P129)   <- as written in R129  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=8.8
    S  =IFERROR(Q129/(100-N129),"-")   <- as written in S129  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.145631068
    T  =E129*(G129/100)   <- as written in T129  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=2.32
    U  =IFERROR(F129*(M129/100),"-")   <- as written in U129  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=1.0914
    V  =IFERROR(T129/U129,"-")   <- as written in V129  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.125710097
    W:AA  =IFERROR((H129-$G129)/H129,"-")   <- as written in W129  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.1007751938, X=-0.1836734694, Y=-0.04977375566, Z=0.1787610619, AA=0.1916376307
[130] A="Zambia" | B="No" | C="2013-14 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2013.5, E=5.1, F=1.3
    G:M  entered values: G=34.9, H=40.6, I=26.7, J=34.6, K=44.4, L=42.6, M=63.6  fmt 0.0
    Q  =IFERROR(SUM(O130:P130),"-")   <- as written in Q130  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q130/(100-N130),"-")   <- as written in S130  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E130*(G130/100)   <- as written in T130  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.7799
    U  =IFERROR(F130*(M130/100),"-")   <- as written in U130  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.8268
    V  =IFERROR(T130/U130,"-")   <- as written in V130  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.15275762
    W:AA  =IFERROR((H130-$G130)/H130,"-")   <- as written in W130  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1403940887, X=-0.3071161049, Y=-0.008670520231, Z=0.213963964, AA=0.1807511737
[131] A="Zambia" | B="No" | C="2007 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2007, E=4.9, F=0.9
    G:M  entered values: G=23, H=28.5, I=15.4, J=24.1, K=30.1, L=26.3, M=60.8  fmt 0.0
    Q  =IFERROR(SUM(O131:P131),"-")   <- as written in Q131  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q131/(100-N131),"-")   <- as written in S131  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E131*(G131/100)   <- as written in T131  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=1.127
    U  =IFERROR(F131*(M131/100),"-")   <- as written in U131  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.5472
    V  =IFERROR(T131/U131,"-")   <- as written in V131  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.059576023
    W:AA  =IFERROR((H131-$G131)/H131,"-")   <- as written in W131  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1929824561, X=-0.4935064935, Y=0.04564315353, Z=0.2358803987, AA=0.1254752852
[132] A="Zambia" | B="No" | C="2001-02 DHS" | M:P="-" | R="-"
    D:F  entered values: D=2001.5, E=5.2, F=0.2
    G:L  entered values: G=6.1, H=7.3, I=3.7, J=6.5, K=8.9, L=7  fmt 0.0
    Q  =IFERROR(SUM(O132:P132),"-")   <- as written in Q132  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q132/(100-N132),"-")   <- as written in S132  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E132*(G132/100)   <- as written in T132  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.3172
    U  =IFERROR(F132*(M132/100),"-")   <- as written in U132  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=-
    V  =IFERROR(T132/U132,"-")   <- as written in V132  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=-
    W:AA  =IFERROR((H132-$G132)/H132,"-")   <- as written in W132  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1643835616, X=-0.6486486486, Y=0.06153846154, Z=0.3146067416, AA=0.1285714286
[133] A="Zimbabwe" | B="No" | C="2015 DHS"
    D:F  entered values: D=2015, E=4.1, F=0.9
    G:P  entered values: G=8.5, H=9, I=6.8, J=7.5, K=12, L=11.1, M=18.8, N=22.3, O=4.5, P=7.2  fmt 0.0
    Q  =IFERROR(SUM(O133:P133),"-")   <- as written in Q133  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: Q=11.7
    R  =100-SUM(N133:P133)   <- as written in R133  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: R=66
    S  =IFERROR(Q133/(100-N133),"-")   <- as written in S133  (pattern 3 of 7 in this row)  fmt 0%
        values: S=0.1505791506
    T  =E133*(G133/100)   <- as written in T133  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: T=0.3485
    U  =IFERROR(F133*(M133/100),"-")   <- as written in U133  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: U=0.1692
    V  =IFERROR(T133/U133,"-")   <- as written in V133  (pattern 6 of 7 in this row)  fmt #,##0.00
        values: V=2.059692671
    W:AA  =IFERROR((H133-$G133)/H133,"-")   <- as written in W133  (pattern 7 of 7 in this row)  fmt 0%
        values: W=0.05555555556, X=-0.25, Y=-0.1333333333, Z=0.2916666667, AA=0.2342342342
[134] A="Zimbabwe" | B="No" | C="2010-11 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2010.5, E=4.1, F=0.5
    G:M  entered values: G=8.7, H=9.7, I=6.3, J=8.6, K=11.7, L=10.2, M=38  fmt 0.0
    Q  =IFERROR(SUM(O134:P134),"-")   <- as written in Q134  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q134/(100-N134),"-")   <- as written in S134  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E134*(G134/100)   <- as written in T134  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.3567
    U  =IFERROR(F134*(M134/100),"-")   <- as written in U134  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.19
    V  =IFERROR(T134/U134,"-")   <- as written in V134  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=1.877368421
    W:AA  =IFERROR((H134-$G134)/H134,"-")   <- as written in W134  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.1030927835, X=-0.380952381, Y=-0.01162790698, Z=0.2564102564, AA=0.1470588235
[135] A="Zimbabwe" | B="No" | C="2005-06 DHS" | N:P="-" | R="-"
    D:F  entered values: D=2005.5, E=4.5, F=0.1
    G:M  entered values: G=2.4, H=3.1, I=2.5, J=2.7, K=3.9, L=3.3, M=48.1  fmt 0.0
    Q  =IFERROR(SUM(O135:P135),"-")   <- as written in Q135  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: Q=0
    S  =IFERROR(Q135/(100-N135),"-")   <- as written in S135  (pattern 2 of 6 in this row)  fmt 0%
        values: S=-
    T  =E135*(G135/100)   <- as written in T135  (pattern 3 of 6 in this row)  fmt #,##0.00
        values: T=0.108
    U  =IFERROR(F135*(M135/100),"-")   <- as written in U135  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: U=0.0481
    V  =IFERROR(T135/U135,"-")   <- as written in V135  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: V=2.245322245
    W:AA  =IFERROR((H135-$G135)/H135,"-")   <- as written in W135  (pattern 6 of 6 in this row)  fmt 0%
        values: W=0.2258064516, X=0.04, Y=0.1111111111, Z=0.3846153846, AA=0.2727272727
[136] A="Overall average" | C="-"
    D:AA  =AVERAGE(D3:D135)   <- as written in D136  fmt 0.0
        values: D=2012.913534, E=5.32556391, F=1.306766917, G=35.2406015, H=41.17218045, I=31.35454545, J=34.12330827, K=39.3887218, L=37.09767442, M=70.8751938, N=71.23043478, O=5.588888889, P=2.836363636, Q=2.829323308, R=20.58913043, S=0.3289234549, T=1.900798496, U=0.9635705426, V=2.074380826, W=0.1694503051, X=-0.2298404179, Y=-0.0193037321, Z=0.1217200419, AA=-0.04345784734
[137] A="CEA country average" | C="-"
    D  =AVERAGE(D21,D25:D26,D42:D45,D83:D89,D121:D122,D123:D128)   <- as written in D137  (pattern 1 of 2 in this row)  fmt 0.0
        values: D=2013.477273
    E:AA  =AVERAGE(FILTER(E3:E135,$B3:$B135="Yes"))   <- Google-only formula recovered from the export wrapper, as in E137; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=5.15, F=1.181818182, G=30.35909091, H=35.17272727, I=26.3, J=29.85454545, K=34.25, L=33.0952381, M=68.55454545, N=79.27142857, O=4.2, P=2.828571429, Q=2.236363636, R=13.7, S=0.4000480486, T=1.528522727, U=0.7933227273, V=2.000646739, W=0.1659482072, X=-0.2721522148, Y=-0.0005102090224, Z=0.1267861213, AA=0.0006084694871
```
