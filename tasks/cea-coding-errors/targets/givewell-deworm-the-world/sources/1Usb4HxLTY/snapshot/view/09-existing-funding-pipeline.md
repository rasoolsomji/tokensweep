# Existing Funding Pipeline

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="From GiveWell's room for more funding analysis for Deworm the World [2019]:" | H="https://docs.google.com/spreadsheets/d/1iBilfyOvTpGlh3WX8a-0y0X9Fgzk5czXo0vawYr2k2k/edit#gid=1876876710"
[2] C="Deworm the World Commitments for Current Year (2019) and Out Years"
[4] G="Total"
    L,R,X  entered values: L=2019, R=2020, X=2021
    M:Q,S:W  EMPTY (no value, no formula)
[5] C="Total"
    G:I,L:O,R:U,X:AA  =SUBTOTAL(9,G8:G28)   <- as written in G5  (pattern 1 of 3 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=37008815.43, H=35283017.04, I=1725798.392, L=17326511.13, M=1787608.476, N=12484857.37, O=6629262.232, R=13694514.98, S=1090443.446, T=13853225.3, U=931733.1196, X=2878028, Y=231709.4041, Z=8944934.364, AA=-5835196.96
    J  =G5/H5   <- as written in J5  (pattern 2 of 3 in this row)  fmt 0%
        values: J=1.048913005
    P,V,AB  =IFERROR(SUM(L5:M5)/N5, "--")   <- as written in P5  (pattern 3 of 3 in this row)  fmt 0%
        values: P=1.530984218, V=1.067257487, AB=0.3476534626
    K,Q,W  EMPTY (no value, no formula)
[7] B="Restriction (G for general support and R for restricted)" | C="Location" | D="Funder" | E="Program" | G="Earmark" | H="Budget" | I="Variance" | J="% Funded" | L="Flex Funding" | M="Restricted Funding" | N="Budget" | O="Variance" | P="% Funded" | R="Flex Funding" | S="Restricted Funding" | T="Budget" | U="Variance" | V="% Funded" | X="Flex Funding" | Y="Restricted Funding" | Z="Budget" | AA="Variance" | AB="% Funded"
[8] B="G" | C="Global Global" | D="GW/END Fund/ Epic" | E="Global Global"
    G  =L8+M8+R8+S8+X8+Y8   <- as written in G8  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=598654.3653
    H:I  =N8+T8+Z8   <- as written in H8  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=572069.9517, I=26584.41357
    J  =IFERROR(G8/H8, "--")   <- as written in J8  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.046470564
    L:N,R:T,X:Z  entered values: L=243662.3668, M=0, N=217077.9532, R=187105.7044, S=0, T=187105.7044, X=167886.294, Y=0, Z=167886.294  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L8:M8)-N8   <- as written in O8  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=26584.41357, U=0, AA=0
    P,V,AB  =IFERROR(SUM(L8:M8)/N8, "--")   <- as written in P8  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.122464825, V=1, AB=1
    K,Q,W  EMPTY (no value, no formula)
[9] B="G" | C="Global Global" | D="END Fund Rajasthan/GW" | E="Global Global"
    G  =L9+M9+R9+S9+X9+Y9   <- as written in G9  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=64264.44728
    H:I  =N9+T9+Z9   <- as written in H9  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=83758.79824, I=-19494.35097
    J  =IFERROR(G9/H9, "--")   <- as written in J9  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.7672560808
    L:N,R:T,X:Z  entered values: L=0, M=36135.7964, N=27501.49649, R=0, S=13721.29311, T=27442.58622, X=0, Y=14407.35777, Z=28814.71553  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L9:M9)-N9   <- as written in O9  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=8634.299907, U=-13721.29311, AA=-14407.35777
    P,V,AB  =IFERROR(SUM(L9:M9)/N9, "--")   <- as written in P9  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.313957457, V=0.5, AB=0.5
    K,Q,W  EMPTY (no value, no formula)
[10] B="G" | C="Global Global" | D="GW" | E="Global Global"
    G  =L10+M10+R10+S10+X10+Y10   <- as written in G10  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=3225989.918
    H:I  =N10+T10+Z10   <- as written in H10  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=2510844.729, I=715145.1891
    J  =IFERROR(G10/H10, "--")   <- as written in J10  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.284822546
    L:N,R:T,X:Z  entered values: L=1667472.29, M=0, N=1053343.155, R=1558517.629, S=0, T=1457501.574, X=0, Y=0, Z=0  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L10:M10)-N10   <- as written in O10  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=614129.1343, U=101016.0548, AA=0
    P,V,AB  =IFERROR(SUM(L10:M10)/N10, "--")   <- as written in P10  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.583028552, V=1.069307681, AB=--
    K,Q,W  EMPTY (no value, no formula)
[11] B="G" | C="Global Global" [note] | D="GW/DtWI Aldo" | E="Global Global"
    G  =L11+M11+R11+S11+X11+Y11   <- as written in G11  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=19530.79646
    H:I  =N11+T11+Z11   <- as written in H11  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=16842.10577, I=2688.690691
    J  =IFERROR(G11/H11, "--")   <- as written in J11  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.159641005
    L:N,R:T,X:Z  entered values: L=11172.62518, M=0, N=8483.934491, R=8358.171276, S=0, T=8358.171276, X=0, Y=0, Z=0  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L11:M11)-N11   <- as written in O11  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=2688.690691, U=0, AA=0
    P,V,AB  =IFERROR(SUM(L11:M11)/N11, "--")   <- as written in P11  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.316915541, V=1, AB=--
    K,Q,W  EMPTY (no value, no formula)
[12] B="G" | C="National India" | D="3 Graces/GW" | E="I Haryana"
    G  =L12+M12+R12+S12+X12+Y12   <- as written in G12  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=996199.5548
    H:I  =N12+T12+Z12   <- as written in H12  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=838739.0666, I=157460.4882
    J  =IFERROR(G12/H12, "--")   <- as written in J12  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.187734773
    L:N,R:T,X:Z  entered values: L=0, M=332066.5183, N=317901.0666, R=38513.14496, S=293553.3733, T=265243, X=332066.5183, Y=0, Z=255595  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L12:M12)-N12   <- as written in O12  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=14165.4517, U=66823.51826, AA=76471.51826
    P,V,AB  =IFERROR(SUM(L12:M12)/N12, "--")   <- as written in P12  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.044559309, V=1.251933202, AB=1.299190196
    K,Q,W  EMPTY (no value, no formula)
[13] B="G" | C="National India" | D="3 Graces/GW" | E="I India National"
    G  =L13+M13+R13+S13+X13+Y13   <- as written in G13  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=741457.691
    H:I  =N13+T13+Z13   <- as written in H13  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=787717.986, I=-46260.295
    J  =IFERROR(G13/H13, "--")   <- as written in J13  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.9412730243
    L:N,R:T,X:Z  entered values: L=0, M=247152.5637, N=203248.986, R=25700.01889, S=221452.5448, T=315259, X=247152.5637, Y=0, Z=269210  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L13:M13)-N13   <- as written in O13  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=43903.57768, U=-68106.43634, AA=-22057.43634
    P,V,AB  =IFERROR(SUM(L13:M13)/N13, "--")   <- as written in P13  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.21600884, V=0.7839667184, AB=0.9180660587
    K,Q,W  EMPTY (no value, no formula)
[14] B="G" | C="National India" [note] | D="GW/DtWI Aldo" | E="I India National"
    G  =L14+M14+R14+S14+X14+Y14   <- as written in G14  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=1554908.757
    H:I  =N14+T14+Z14   <- as written in H14  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=1409228.052, I=145680.705
    J  =IFERROR(G14/H14, "--")   <- as written in J14  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.103376245
    L:N,R:T,X:Z  entered values: L=944840.4269, M=0, N=673585.1648, R=610068.33, S=0, T=735642.8862, X=0, Y=0, Z=0.001  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L14:M14)-N14   <- as written in O14  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=271255.2621, U=-125574.5562, AA=-0.001
    P,V,AB  =IFERROR(SUM(L14:M14)/N14, "--")   <- as written in P14  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.402703736, V=0.8292995711, AB=0
    K,Q,W  EMPTY (no value, no formula)
[15] B="G" | C="National India" | D="END Fund Rajasthan/GW" | E="I Rajasthan"
    G  =L15+M15+R15+S15+X15+Y15   <- as written in G15  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=390685.7459
    H:I  =N15+T15+Z15   <- as written in H15  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=588493.39, I=-197807.6441
    J  =IFERROR(G15/H15, "--")   <- as written in J15  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.6638744845
    L:N,R:T,X:Z  entered values: L=70881.42, M=200700.0209, N=350284.78, R=0, S=58099.66097, T=116199.3219, X=0, Y=61004.64402, Z=122009.288  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L15:M15)-N15   <- as written in O15  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=-78703.33911, U=-58099.66097, AA=-61004.64402
    P,V,AB  =IFERROR(SUM(L15:M15)/N15, "--")   <- as written in P15  (pattern 5 of 5 in this row)  fmt 0%
        values: P=0.7753161325, V=0.5, AB=0.5
    K,Q,W  EMPTY (no value, no formula)
[16] B="G" | C="National India" | D="END Fund Rajasthan/GW" | E="I India National"
    G  =L16+M16+R16+S16+X16+Y16   <- as written in G16  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=234535.8029
    H:I  =N16+T16+Z16   <- as written in H16  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=330729.1956, I=-96193.39274
    J  =IFERROR(G16/H16, "--")   <- as written in J16  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.7091475624
    L:N,R:T,X:Z  entered values: L=12495.02, M=112126.8069, N=110901.2437, R=0, S=53616.57364, T=107233.1473, X=0, Y=56297.40232, Z=112594.8046  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L16:M16)-N16   <- as written in O16  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=13720.58323, U=-53616.57364, AA=-56297.40232
    P,V,AB  =IFERROR(SUM(L16:M16)/N16, "--")   <- as written in P16  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.12371893, V=0.5, AB=0.5
    K,Q,W  EMPTY (no value, no formula)
[17] B="G" | C="National India" | D="GW" | E="I Karnataka"
    G  =L17+M17+R17+S17+X17+Y17   <- as written in G17  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=1130815.208
    H:I  =N17+T17+Z17   <- as written in H17  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=936113.5075, I=194701.7007
    J  =IFERROR(G17/H17, "--")   <- as written in J17  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.207989415
    L:N,R:T,X:Z  entered values: L=376938.4027, M=0, N=345327.5075, R=376938.4027, S=0, T=300951, X=376938.4027, Y=0, Z=289835  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L17:M17)-N17   <- as written in O17  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=31610.89519, U=75987.40274, AA=87103.40274
    P,V,AB  =IFERROR(SUM(L17:M17)/N17, "--")   <- as written in P17  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.091538886, V=1.252490946, AB=1.300527551
    K,Q,W  EMPTY (no value, no formula)
[18] B="G" | C="National India" | D="GW" | E="I Madhya Pradesh"
    G  =L18+M18+R18+S18+X18+Y18   <- as written in G18  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=475186.0574
    H:I  =N18+T18+Z18   <- as written in H18  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=654985.3067, I=-179799.2493
    J  =IFERROR(G18/H18, "--")   <- as written in J18  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.7254911714
    L:N,R:T,X:Z  entered values: L=326093.0287, M=0, N=391723.3067, R=149093.0287, S=0, T=131631, X=0, Y=0, Z=131631  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L18:M18)-N18   <- as written in O18  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=-65630.27799, U=17462.02869, AA=-131631
    P,V,AB  =IFERROR(SUM(L18:M18)/N18, "--")   <- as written in P18  (pattern 5 of 5 in this row)  fmt 0%
        values: P=0.8324575616, V=1.132658938, AB=0
    K,Q,W  EMPTY (no value, no formula)
[19] B="G" | C="National India" | D="GW" | E="I India National"
    G  =L19+M19+R19+S19+X19+Y19   <- as written in G19  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=2580152.105
    H:I  =N19+T19+Z19   <- as written in H19  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=2752847.577, I=-172695.4715
    J  =IFERROR(G19/H19, "--")   <- as written in J19  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.9372666061
    L:N,R:T,X:Z  entered values: L=1547716.951, M=0, N=802606.577, R=1113965.395, S=0, T=997577, X=-81530.24042, Y=0, Z=952664  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L19:M19)-N19   <- as written in O19  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=745110.3741, U=116388.3948, AA=-1034194.24
    P,V,AB  =IFERROR(SUM(L19:M19)/N19, "--")   <- as written in P19  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.928363155, V=1.116671089, AB=-0.08558131767
    K,Q,W  EMPTY (no value, no formula)
[20] B="G" | C="National India" | D="Steadview/GW" | E="I Uttarakhand"
    G  =L20+M20+R20+S20+X20+Y20   <- as written in G20  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=818972.7698
    H:I  =N20+T20+Z20   <- as written in H20  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=684925.8822, I=134046.8877
    J  =IFERROR(G20/H20, "--")   <- as written in J20  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.195710063
    L:N,R:T,X:Z  entered values: L=137029.5821, M=121477.5995, N=256615.8822, R=280232.7941, S=0, T=217351, X=280232.7941, Y=0, Z=210959  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L20:M20)-N20   <- as written in O20  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=1891.299438, U=62881.79411, AA=69273.79411
    P,V,AB  =IFERROR(SUM(L20:M20)/N20, "--")   <- as written in P20  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.007370157, V=1.289309891, AB=1.328375628
    K,Q,W  EMPTY (no value, no formula)
[21] B="G" | C="National India" | D="Steadview/GW" | E="I India National"
    G  =L21+M21+R21+S21+X21+Y21   <- as written in G21  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=690739.2863
    H:I  =N21+T21+Z21   <- as written in H21  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=713973.2274, I=-23233.94111
    J  =IFERROR(G21/H21, "--")   <- as written in J21  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.967458246
    L:N,R:T,X:Z  entered values: L=114401.9626, M=126629.4005, N=190626.4064, R=224853.9616, S=0, T=244694, X=224853.9616, Y=0, Z=278652.821  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L21:M21)-N21   <- as written in O21  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=50404.95661, U=-19840.03836, AA=-53798.85936
    P,V,AB  =IFERROR(SUM(L21:M21)/N21, "--")   <- as written in P21  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.264417494, V=0.9189189831, AB=0.8069322996
    K,Q,W  EMPTY (no value, no formula)
[22] B="G" | C="National Kenya" | D="GW/END Fund/ Epic" | E="National Kenya"
    G  =L22+M22+R22+S22+X22+Y22   <- as written in G22  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=7930442.756
    H:I  =N22+T22+Z22   <- as written in H22  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=7429574.448, I=500868.3079
    J  =IFERROR(G22/H22, "--")   <- as written in J22  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.067415477
    L:N,R:T,X:Z  entered values: L=2843607.984, M=611319.77, N=2262155.085, R=2595087.296, S=450000, T=2745086.816, X=1330427.706, Y=100000, Z=2422332.547  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L22:M22)-N22   <- as written in O22  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=1192772.669, U=300000.4792, AA=-991904.8406
    P,V,AB  =IFERROR(SUM(L22:M22)/N22, "--")   <- as written in P22  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.527272722, V=1.109286336, AB=0.5905166522
    K,Q,W  EMPTY (no value, no formula)
[23] B="G" | C="National Nigeria" | D="GW" | E="N Cross River"
    G  =L23+M23+R23+S23+X23+Y23   <- as written in G23  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=498507.6179
    H:I  =N23+T23+Z23   <- as written in H23  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=344372.2038, I=154135.4141
    J  =IFERROR(G23/H23, "--")   <- as written in J23  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.447583784
    L:N,R:T,X:Z  entered values: L=498507.6179, M=0, N=344372.2038, R=0, S=0, T=0, X=0, Y=0, Z=0  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L23:M23)-N23   <- as written in O23  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=154135.4141, U=0, AA=0
    P,V,AB  =IFERROR(SUM(L23:M23)/N23, "--")   <- as written in P23  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.447583784, V=--, AB=--
    K,Q,W  EMPTY (no value, no formula)
[24] B="G" | C="National Nigeria" | D="GW" | E="N Ogun"
    G  =L24+M24+R24+S24+X24+Y24   <- as written in G24  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=1822034.024
    H:I  =N24+T24+Z24   <- as written in H24  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=1148966.695, I=673067.3285
    J  =IFERROR(G24/H24, "--")   <- as written in J24  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.585802296
    L:N,R:T,X:Z  entered values: L=1097546.599, M=0, N=550594.3884, R=724487.425, S=0, T=598372.3058, X=0, Y=0, Z=0.001  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L24:M24)-N24   <- as written in O24  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=546952.2103, U=126115.1192, AA=-0.001
    P,V,AB  =IFERROR(SUM(L24:M24)/N24, "--")   <- as written in P24  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.993385007, V=1.21076363, AB=0
    K,Q,W  EMPTY (no value, no formula)
[25] B="G" | C="National Nigeria" | D="GW" | E="N Oyo"
    G  =L25+M25+R25+S25+X25+Y25   <- as written in G25  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=1759634.08
    H:I  =N25+T25+Z25   <- as written in H25  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=1551859.168, I=207774.9112
    J  =IFERROR(G25/H25, "--")   <- as written in J25  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.133887736
    L:N,R:T,X:Z  entered values: L=946418.5546, M=0, N=771786.651, R=813215.525, S=0, T=780072.5164, X=0, Y=0, Z=0.001  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L25:M25)-N25   <- as written in O25  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=174631.9036, U=33143.00858, AA=-0.001
    P,V,AB  =IFERROR(SUM(L25:M25)/N25, "--")   <- as written in P25  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.226269661, V=1.042487087, AB=0
    K,Q,W  EMPTY (no value, no formula)
[26] B="G" | C="National Nigeria" | D="GW" | E="N Rivers"
    G  =L26+M26+R26+S26+X26+Y26   <- as written in G26  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=1622011.849
    H:I  =N26+T26+Z26   <- as written in H26  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=1267778.071, I=354233.7781
    J  =IFERROR(G26/H26, "--")   <- as written in J26  (pattern 3 of 5 in this row)  fmt 0%
        values: J=1.279413082
    L:N,R:T,X:Z  entered values: L=921801.5487, M=0, N=662497.2115, R=700210.3, S=0, T=605280.8581, X=0, Y=0, Z=0.001  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L26:M26)-N26   <- as written in O26  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=259304.3372, U=94929.44191, AA=-0.001
    P,V,AB  =IFERROR(SUM(L26:M26)/N26, "--")   <- as written in P26  (pattern 5 of 5 in this row)  fmt 0%
        values: P=1.391404421, V=1.156835361, AB=0
    K,Q,W  EMPTY (no value, no formula)
[27] B="G" | C="National Nigeria" | D="GW" | E="National Nigeria"
    G  =L27+M27+R27+S27+X27+Y27   <- as written in G27  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=502893.8425
    H:I  =N27+T27+Z27   <- as written in H27  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=985262.726, I=-482368.8834
    J  =IFERROR(G27/H27, "--")   <- as written in J27  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.5104159828
    L:N,R:T,X:Z  entered values: L=323811.9925, M=0, N=499467.7769, R=179081.85, S=0, T=485794.9481, X=0, Y=0, Z=0.001  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L27:M27)-N27   <- as written in O27  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=-175655.7843, U=-306713.0981, AA=-0.001
    P,V,AB  =IFERROR(SUM(L27:M27)/N27, "--")   <- as written in P27  (pattern 5 of 5 in this row)  fmt 0%
        values: P=0.6483140806, V=0.3686367071, AB=0
    K,Q,W  EMPTY (no value, no formula)
[28] B="G" | C="National Pakistan" | D="GW" | E="National Pakistan"
    G  =L28+M28+R28+S28+X28+Y28   <- as written in G28  (pattern 1 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=9351198.758
    H:I  =N28+T28+Z28   <- as written in H28  (pattern 2 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=9673934.953, I=-322736.1946
    J  =IFERROR(G28/H28, "--")   <- as written in J28  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.9666385813
    L:N,R:T,X:Z  entered values: L=5242112.758, M=0, N=2444756.597, R=4109086, S=0, T=3526428.466, X=0, Y=0, Z=3702749.889  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L28:M28)-N28   <- as written in O28  (pattern 4 of 5 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=2797356.161, U=582657.534, AA=-3702749.889
    P,V,AB  =IFERROR(SUM(L28:M28)/N28, "--")   <- as written in P28  (pattern 5 of 5 in this row)  fmt 0%
        values: P=2.144226858, V=1.165225962, AB=0
    K,Q,W  EMPTY (no value, no formula)
[30] B="G" | C="National India" [note] | D="GV/DtWI Aldo" | E="Reserves"
    G  =L30+M30+R30+S30+X30+Y30   <- as written in G30  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=5492078.4
    H:I  =N30+T30+Z30   <- as written in H30  (pattern 2 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=0, I=5492078.4
    J,P,V  =IFERROR(G30/H30, "--")   <- as written in J30  (pattern 3 of 4 in this row)  fmt 0%
        values: J=--, P=--, V=--
    L:N,R:T,X:Z  entered values: L=3661385.6, M=0, N=0, R=1830692.8, S=0, T=0, X=0, Y=0, Z=0  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L30:M30)-N30   <- as written in O30  (pattern 4 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=3661385.6, U=1830692.8, AA=0
    K,Q,W  EMPTY (no value, no formula)
[31] B="G" | C="Global Global" [note] | D="GV/DtWI Aldo" | E="Reserves"
    G  =L31+M31+R31+S31+X31+Y31   <- as written in G31  (pattern 1 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=4972921.493
    H:I  =N31+T31+Z31   <- as written in H31  (pattern 2 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=0, I=4972921.493
    J,P,V  =IFERROR(G31/H31, "--")   <- as written in J31  (pattern 3 of 4 in this row)  fmt 0%
        values: J=--, P=--, V=--
    L:N,R:T,X:Z  entered values: L=4972921.493, M=0, N=0, R=0, S=0, T=0, X=0, Y=0, Z=0  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    O,U,AA  =SUM(L31:M31)-N31   <- as written in O31  (pattern 4 of 4 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: O=4972921.493, U=0, AA=0
    K,Q,W  EMPTY (no value, no formula)
[33] C="KEY"
[34] C="Location" | G="This field represents the primary geography/country belonging to each row. By filtering through each 'location,' the funding pipeline for each major geography/country can be isolated."
[35] C="Funder" | G="This field represents the primary source(s) of funding belonging to each row. By filtering through each funder, the funding pipeline for each funder can be isolated. Note that some rows receive funding from multiple sources."
[36] C="Program" | G="This field represents the sub-program or geography belonging to each row (i.e. province, state, reserves, etc.). In cases where there is only one 'sub-program', the location classification is repeated (Global Global, National Kenya, etc.)."
[37] C="Earmark" | G="This field represents the total available funding available for each row over the entire timeframe captured by the pipeline."
[38] C="Budget" | G="This field represents the current organization budget (2019) and 'out year budget' forecasts (2020-2021) for each row over the entire timeframe captured by the pipeline"
[39] C="Variance" | G="This field represents the projected funding surplus or deficit (difference between available funding and budget projection) for each respective year (2019-2020) and in total for the entire timeframe captured by the pipeline."
[40] C="Flex Funding" | G="This field represents funding sourced from flexible sources (Good Ventures, GiveWell, individual or corporate donations, etc.). Allocation of this funding aligns with communication between the program and GiveWell."
[41] C="Restricted Funding" | G="This field represents funding sourced from 'traditional grants' (END Fund, CIFF, etc.)."
```
