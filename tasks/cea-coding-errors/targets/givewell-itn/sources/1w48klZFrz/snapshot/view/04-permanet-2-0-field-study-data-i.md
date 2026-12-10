# PermaNet 2.0 Field Study Data I

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Data on PermaNet 2.0 from Monitoring Studies"
[2] B="Distribution"
[3] B="Zambia" | C="Rwanda" [note] | D="Mozambique" | E="Nigeria" | F="Madagascar" | G="Myanmar" | H="Tanzania" | I="Ethiopia" | J="Tanzania" | K="Benin" | L="India" | M="Average at follow-up point"
[4] A="Distribution year" | C="2010-2013" | D="2008-2011" | E="2012-2014" | F="2015-2017" | G:H="2016-2019" | I="2005-2006"
    B,J:L  entered values: B=2011, J=2013, K=2017, L=2017
[5] A="Monitoring points (months)" | B="12, 18, 24, 30" [note] | C="6, 12, 18, 24" [note] | F="3-6, 12, 24" [note] | G:H="0-6, 12, 24, 36" [note] | I="24-36 (entered at 24 months)" [note] | J="10 (entered as 12), 22 (entered as 24), 36" [note]
    D:E  entered values: D=13508, E=13508  fmt m, d, yy
    K  entered values: K=43994  fmt m, d
    L  entered values: L=30
[6] A="Sample size for PermaNet 2.0" | C="500 per sector, 1500 total" [note] | E="5,669 in total, unclear how many are PermaNet vs. DawaPlus" [note] | G="Approx. 370" [note] | L="130 inspected of 246 distributed" [note]
    B,D,F,H:K  entered values: B=499, D=4000, F=1440, H=411, I=227, J=3513, K=270
[7] A="Contributing relevant data (attrition and/or too torn)?" | B:L="Y"
    M  =countif(B7:L7,"Y")   <- as written in M7
        values: M=11
[8] A="Attrition and physical integrity data?" | B:C="Y" | D="N" | E:H="Y" | I="N" | J:L="Y"
[9] A="Other brands of nets studied" | B="Olyset" | D="Olyset" | E="DawaPlus" | F="DawaPlus, Yorkool" | G="Dawa Plus" | H="Olyset" | J="Olyset, NetProtect" | K="Aspirational, DawaPlus 2.0, Olyset, PermaNet 3.0, Yorkool, Royal Sentry" [note]
[11] A="Survival" [note]
[12] A="Percent surviving, 6 mos post-distribution" | C:E="n/a"
    F  =1300/1440   <- as written in F12  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.9027777778
    K  entered values: K=0.9
    M  =average(B12:L12)   <- as written in M12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: M=0.9013888889
    G:J,L  EMPTY (no value, no formula)
[13] A="Percent surviving, 12 mos post-distribution"
    C  =average(0.89,0.92,0.95)   <- as written in C13  (pattern 1 of 7 in this row)
        values: C=0.92
    D,K  entered values: D=0.92, K=0.72
    E  =1-average(0.06,0.222)   <- as written in E13  (pattern 2 of 7 in this row)
        values: E=0.859
    F  =(992/1440)/(567/600)   <- as written in F13  (pattern 3 of 7 in this row)  fmt 0.00
        values: F=0.7289829512
    G  =1-21.7/100   <- as written in G13  (pattern 4 of 7 in this row)  fmt 0.00
        values: G=0.783
    H  =1-19.1/100   <- as written in H13  (pattern 5 of 7 in this row)  fmt 0.00
        values: H=0.809
    J  =1-0.05   <- as written in J13  (pattern 6 of 7 in this row)  fmt 0.00
        values: J=0.95
    M  =average(B13:L13)   <- as written in M13  (pattern 7 of 7 in this row)  fmt 0.00%
        values: M=0.8362478689
    I,L  EMPTY (no value, no formula)
[14] A="Percent surviving, 18 mos post-distribution" | C:F="n/a"
    B  =721/999   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.7217217217
    M  =average(B14:L14)   <- as written in M14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: M=0.7217217217
[15] A="Percent surviving, 24 mos post-distribution"
    B  =520/999   <- as written in B15  (pattern 1 of 9 in this row)  fmt 0.00
        values: B=0.5205205205
    C  =average(0.64,0.77,0.7)   <- as written in C15  (pattern 2 of 9 in this row)  fmt 0.00
        values: C=0.7033333333
    D  entered values: D=0.83
    E  =1-average(0.256,0.19)   <- as written in E15  (pattern 3 of 9 in this row)
        values: E=0.777
    F  =(543/1440)/(484/600)   <- as written in F15  (pattern 4 of 9 in this row)  fmt 0.00
        values: F=0.4674586777
    G  =1-26.7/100   <- as written in G15  (pattern 5 of 9 in this row)  fmt 0.00
        values: G=0.733
    H  =1-37/100   <- as written in H15  (pattern 6 of 9 in this row)  fmt 0.00
        values: H=0.63
    I  =72/100   <- as written in I15  (pattern 7 of 9 in this row)  fmt 0.00
        values: I=0.72
    J  =1-0.2   <- as written in J15  (pattern 8 of 9 in this row)  fmt 0.00
        values: J=0.8
    M  =average(B15:L15)   <- as written in M15  (pattern 9 of 9 in this row)  fmt 0.00%
        values: M=0.6868125035
    K:L  EMPTY (no value, no formula)
[16] A="Percent surviving, 30 mos post-distribution" | C:F="n/a"
    B  =325/999   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.3253253253
    L  entered values: L=0.748
    M  =average(B16:L16)   <- as written in M16  (pattern 2 of 2 in this row)  fmt 0.00%
        values: M=0.5366626627
    G:K  EMPTY (no value, no formula)
[17] A="Percent surviving, 36 mos post-distribution"
    D  entered values: D=0.64
    E  =1-average(0.336,0.323)   <- as written in E17  (pattern 1 of 5 in this row)
        values: E=0.6705
    G  =1-33.4/100   <- as written in G17  (pattern 2 of 5 in this row)  fmt 0.00
        values: G=0.666
    H  =1-45.4/100   <- as written in H17  (pattern 3 of 5 in this row)  fmt 0.00
        values: H=0.546
    J  =1-0.42   <- as written in J17  (pattern 4 of 5 in this row)  fmt 0.00
        values: J=0.58
    M  =average(B17:L17)   <- as written in M17  (pattern 5 of 5 in this row)  fmt 0.00%
        values: M=0.6205
    F,I,K:L  EMPTY (no value, no formula)
[19] A="Of nets lost, percent given away, 6 mos post-distribution"
[20] A="Of nets lost, percent given away, 12 mos post-distribution"
    G  =19.4/21.7   <- as written in G20  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: G=0.8940092166
    H  =18/19.1   <- as written in H20  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: H=0.942408377
    M  =average(B20:L20)   <- as written in M20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.9182087968
    I:L  EMPTY (no value, no formula)
[21] A="Of nets lost, percent given away, 24 mos post-distribution"
    G  =21.6/26.7   <- as written in G21  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: G=0.808988764
    H  =26.1/37   <- as written in H21  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: H=0.7054054054
    M  =average(B21:L21)   <- as written in M21  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.7571970847
    I:L  EMPTY (no value, no formula)
[22] A="Of nets lost, percent given away, 30 mos post-distribution"
    B  =0.11+0.063+0.018   <- as written in B22  (pattern 1 of 3 in this row)
        values: B=0.191
    L  =2.85/25.2   <- as written in L22  (pattern 2 of 3 in this row)  fmt 0.00
        values: L=0.1130952381
    M  =average(B22:L22)   <- as written in M22  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.152047619
    C:K  EMPTY (no value, no formula)
[23] A="Of nets lost, percent given away, 36 mos post-distribution"
    G  =24.4/33.4   <- as written in G23  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: G=0.7305389222
    H  =29.7/45.4   <- as written in H23  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: H=0.654185022
    M  =average(B23:L23)   <- as written in M23  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.6923619721
    I:L  EMPTY (no value, no formula)
[25] A="Physical Integrity" [note]
[26] A="Some results available but skipped due to incompatible format?" [note] | D="Y" | I="Y"
[27] A="Percent too torn, 6 mos post-distribution" | E="n/a"
    F  =average(0,0.029,0.013,0.021)   <- as written in F27  (pattern 1 of 3 in this row)  fmt 0.00
        values: F=0.01575
    K  =0/225   <- as written in K27  (pattern 2 of 3 in this row)
        values: K=0
    M  =average(B27:L27)   <- as written in M27  (pattern 3 of 3 in this row)  fmt 0.000
        values: M=0.007875
    G:J,L  EMPTY (no value, no formula)
[28] A="Percent damaged, 6 mos post-distribution" | E="n/a"
    F  =average(0.034,0.111,0.092,0.082)   <- as written in F28  (pattern 1 of 3 in this row)  fmt 0.00
        values: F=0.07975
    K  =1/225   <- as written in K28  (pattern 2 of 3 in this row)  fmt 0.000
        values: K=0.004444444444
    M  =average(B28:L28)   <- as written in M28  (pattern 3 of 3 in this row)  fmt 0.000
        values: M=0.04209722222
    G:J,L  EMPTY (no value, no formula)
[30] A="Percent too torn, 12 mos post-distribution"
    B  entered values: B=0.096  fmt 0.00
    C  =average(0.33,0.2,0.13)   <- as written in C30  (pattern 1 of 7 in this row)  fmt 0.00
        values: C=0.22
    E  =1-(average(0.985,0.923))   <- as written in E30  (pattern 2 of 7 in this row)  fmt 0.00
        values: E=0.046
    F  =average(0.053,0.096,0.092,0.092)   <- as written in F30  (pattern 3 of 7 in this row)  fmt 0.00
        values: F=0.08325
    G  =1.1/100   <- as written in G30  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: G=0.011
    H  =4.9/100   <- as written in H30  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: H=0.049
    J  entered values: J=0.09  fmt 0%
    K  =2/167   <- as written in K30  (pattern 6 of 7 in this row)  fmt 0.000
        values: K=0.0119760479
    M  =average(B30:L30)   <- as written in M30  (pattern 7 of 7 in this row)  fmt 0.000
        values: M=0.07590325599
    D,I,L  EMPTY (no value, no formula)
[31] A="Percent damaged, 12 mos post-distribution"
    B  entered values: B=0.247  fmt 0.00
    C  =average(0.2,0.13,0.37)   <- as written in C31  (pattern 1 of 7 in this row)  fmt 0.00
        values: C=0.2333333333
    E  =average(0.985,0.923)-average(0.947,0.809)   <- as written in E31  (pattern 2 of 7 in this row)  fmt 0.00
        values: E=0.076
    F  =average(0.163,0.3,0.175,0.275)   <- as written in F31  (pattern 3 of 7 in this row)  fmt 0.00
        values: F=0.22825
    G  =1-92.3/100-G30   <- as written in G31  (pattern 4 of 7 in this row)  fmt #,##0.00
        values: G=0.066
    H  =95.1/100-78.4/100   <- as written in H31  (pattern 5 of 7 in this row)  fmt #,##0.00
        values: H=0.167
    J  entered values: J=0.2  fmt 0%
    K  =5/167   <- as written in K31  (pattern 6 of 7 in this row)  fmt 0.000
        values: K=0.02994011976
    M  =average(B31:L31)   <- as written in M31  (pattern 7 of 7 in this row)  fmt 0.000
        values: M=0.1559404316
    D,I,L  EMPTY (no value, no formula)
[33] A="Percent too torn, 18 mos post-distribution" | E:F="n/a"
    B  entered values: B=0.187  fmt 0.00
    M  =average(B33:L33)   <- as written in M33  fmt 0.000
        values: M=0.187
[34] A="Percent damaged, 18 mos post-distribution" | E:F="n/a"
    B  entered values: B=0.284  fmt 0.00
    M  =average(B34:L34)   <- as written in M34  fmt 0.000
        values: M=0.284
[36] A="Percent too torn, 24 mos post-distribution"
    B  entered values: B=0.254  fmt 0.00
    C  =average(0.63,0.5,0.53)   <- as written in C36  (pattern 1 of 6 in this row)  fmt 0.00
        values: C=0.5533333333
    E  =1-average(0.939,0.726)   <- as written in E36  (pattern 2 of 6 in this row)  fmt 0.00
        values: E=0.1675
    F  =average(0.114,0.252,0.2,0.183)   <- as written in F36  (pattern 3 of 6 in this row)  fmt 0.00
        values: F=0.18725
    G  =2.9/100   <- as written in G36  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: G=0.029
    H  =15.1/100   <- as written in H36  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: H=0.151
    J  entered values: J=0.22  fmt 0%
    M  =average(B36:L36)   <- as written in M36  (pattern 6 of 6 in this row)  fmt 0.000
        values: M=0.2231547619
    D,I,K:L  EMPTY (no value, no formula)
[37] A="Percent damaged, 24 mos post-distribution"
    B  entered values: B=0.362  fmt 0.00
    C  =average(0.27,0.47,0.37)   <- as written in C37  (pattern 1 of 6 in this row)  fmt 0.00
        values: C=0.37
    E  =average(0.939,0.726)-average(0.763,0.516)   <- as written in E37  (pattern 2 of 6 in this row)  fmt 0.00
        values: E=0.193
    F  =average(0.281,0.339,0.313,0.366)   <- as written in F37  (pattern 3 of 6 in this row)  fmt 0.00
        values: F=0.32475
    G  =1-84.7/100-G36   <- as written in G37  (pattern 4 of 6 in this row)  fmt #,##0.00
        values: G=0.124
    H  =84.9%-50.2%   <- as written in H37  (pattern 5 of 6 in this row)  fmt #,##0.00
        values: H=0.347
    J  entered values: J=0.3  fmt 0%
    M  =average(B37:L37)   <- as written in M37  (pattern 6 of 6 in this row)  fmt 0.000
        values: M=0.2886785714
    D,I,K:L  EMPTY (no value, no formula)
[39] A="Percent too torn, 30 mos post-distribution" | E:F="n/a"
    B  entered values: B=0.295  fmt 0.00
    L  entered values: L=0.35
    M  =average(B39:L39)   <- as written in M39  fmt 0.00
        values: M=0.3225
    C:D,G:K  EMPTY (no value, no formula)
[40] A="Percent damaged, 30 mos post-distribution" | E:F="n/a"
    B  entered values: B=0.345  fmt 0.00
    L  entered values: L=0.08
    M  =average(B40:L40)   <- as written in M40  fmt 0.00
        values: M=0.2125
    C:D,G:K  EMPTY (no value, no formula)
[42] A="Percent too torn, 36 mos post-distribution"
    E  =1-average(0.899,0.531)   <- as written in E42  (pattern 1 of 3 in this row)  fmt 0.00
        values: E=0.285
    G  =4.3/100   <- as written in G42  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=0.043
    H  entered values: H=0.323  fmt #,##0.00
    J  entered values: J=0.32  fmt 0%
    M  =average(B42:L42)   <- as written in M42  (pattern 3 of 3 in this row)  fmt 0.00
        values: M=0.24275
    F,I,K:L  EMPTY (no value, no formula)
[43] A="Percent damaged, 36 mos post-distribution"
    E  =average(0.899,0.531)-average(0.605,0.317)   <- as written in E43  (pattern 1 of 4 in this row)  fmt 0.00
        values: E=0.254
    G  =1-74.5/100-G42   <- as written in G43  (pattern 2 of 4 in this row)  fmt #,##0.00
        values: G=0.212
    H  =67.7%-33.3%   <- as written in H43  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: H=0.344
    J  entered values: J=0.31  fmt 0%
    M  =average(B43:L43)   <- as written in M43  (pattern 4 of 4 in this row)  fmt 0.00
        values: M=0.28
    F,I,K:L  EMPTY (no value, no formula)
[45] A="Combined survival data" [note] | B:C="Y" | D="N" | E:H="Y" | I="N" | J:L="Y" | M="Average combined" | N="Combined averages" | O="Difference"
[46] A="Physical survival (proportion found in serviceable condition), 6 mos"
    F,K  =F12-(F12*F27)   <- as written in F46  (pattern 1 of 4 in this row)  fmt 0.00
        values: F=0.8885590278, K=0.9
    M  =average(B46:L46)   <- as written in M46  (pattern 2 of 4 in this row)  fmt 0.00
        values: M=0.8942795139
    N  =M12-(M12*M27)   <- as written in N46  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.8942904514
    O  =M46-N46   <- as written in O46  (pattern 4 of 4 in this row)  fmt 0.00
        values: O=-1.09375e-05
    G:J,L  EMPTY (no value, no formula)
[47] A="Physical survival (proportion found in serviceable condition), 12 mos"
    C,E:H,J:K  =C13-(C13*C30)   <- as written in C47  (pattern 1 of 4 in this row)  fmt 0.00
        values: C=0.7176, E=0.819486, F=0.6682951205, G=0.774387, H=0.769359, J=0.8645, K=0.7113772455
    M  =average(B47:L47)   <- as written in M47  (pattern 2 of 4 in this row)  fmt 0.00
        values: M=0.7607149094
    N  =M13-(M13*M30)   <- as written in N47  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.7727739328
    O  =M47-N47   <- as written in O47  (pattern 4 of 4 in this row)  fmt 0.00
        values: O=-0.01205902341
    D,I,L  EMPTY (no value, no formula)
[48] A="Physical survival (proportion found in serviceable condition), 18 mos"
    B  =B14-(B14*B33)   <- as written in B48  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.5867597598
    M  =average(B48:L48)   <- as written in M48  (pattern 2 of 4 in this row)  fmt 0.00
        values: M=0.5867597598
    N  =M14-(M14*M33)   <- as written in N48  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.5867597598
    O  =M48-N48   <- as written in O48  (pattern 4 of 4 in this row)  fmt 0.00
        values: O=0
    C:L  EMPTY (no value, no formula)
[49] A="Physical survival (proportion found in serviceable condition), 24 mos"
    B:C,E:H,J  =B15-(B15*B36)   <- as written in B49  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.3883083083, C=0.3141555556, E=0.6468525, F=0.3799270403, G=0.711743, H=0.53487, J=0.624
    M  =average(B49:L49)   <- as written in M49  (pattern 2 of 4 in this row)  fmt 0.00
        values: M=0.5142652006
    N  =M15-(M15*M36)   <- as written in N49  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.5335470228
    O  =M49-N49   <- as written in O49  (pattern 4 of 4 in this row)  fmt 0.00
        values: O=-0.01928182222
    D,I,K:L  EMPTY (no value, no formula)
[50] A="Physical survival (proportion found in serviceable condition), 30 mos"
    B,L  =B16-(B16*B39)   <- as written in B50  (pattern 1 of 4 in this row)  fmt 0.00
        values: B=0.2293543544, L=0.4862
    M  =average(B50:L50)   <- as written in M50  (pattern 2 of 4 in this row)  fmt 0.00
        values: M=0.3577771772
    N  =M16-(M16*M39)   <- as written in N50  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.363588954
    O  =M50-N50   <- as written in O50  (pattern 4 of 4 in this row)  fmt 0.00
        values: O=-0.005811776777
    C:K  EMPTY (no value, no formula)
[51] A="Physical survival (proportion found in serviceable condition), 36 mos"
    E,G:H,J  =E17-(E17*E42)   <- as written in E51  (pattern 1 of 4 in this row)  fmt 0.00
        values: E=0.4794075, G=0.637362, H=0.369642, J=0.3944
    M  =average(B51:L51)   <- as written in M51  (pattern 2 of 4 in this row)  fmt 0.00
        values: M=0.470202875
    N  =M17-(M17*M42)   <- as written in N51  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.469873625
    O  =M51-N51   <- as written in O51  (pattern 4 of 4 in this row)  fmt 0.00
        values: O=0.00032925
    F,I,K:L  EMPTY (no value, no formula)
[53] A="Other General Information"
[54] A="Notes on qualitative and design factors in the study" | B="Monitoring did not start until 12 mos post-distribution, and some results were not disaggregated between PermaNet and Olyset nets. 19% of nets were used over a reed mat, and use with a reed mat was significantly correlated with higher pHI. The bioassay and insecticide concentration results are correlated." [note] | C="Heterogeneous results where fabric integrity was better at 24 mos in peri-urban compared to rural areas." [note] | D="The proportion of households lost to follow-up across the period was substantial (21%, Table 1)." | E="This study sampled by selecting households retrospectively for survey rather than prospectively tagging specific nets. Attrition results are thus likely affected by recall bias - the proportion of nets households remembered receiving and reported lost declined between year 1 and year 3. The authors adjust for recall bias, but the procedure isn't clear. I can't fully square reported data from Table…" | F="Results were variable, with 2 of 4 districts where PermaNet 2.0 was distributed reported substantially higher attrition rates, and giving nets away to relatives was reported as the major source of net loss (40-80% of nets lost depending on district, Table 6). We did not enter data on causes of net loss due to uncertainty about how these variables are defined (denominator and whether or not values …" [note] | G="Not peer-reviewed. There may be some inconsistencies between tables 12, 13, and 14." | H="Not peer-reviewed." | I="Peer reviewed. Biased sampling procedure that may overstate survival rates, because it excluded households with no nets present: "if a household chosen did not have PermaNet®, the next household was selected." There is data on net use." | J="Not peer-reviewed (pre-print). Very large sample size." | K="Peer reviewed. Conflict between survivorship in Table 1 and lower attrition rates reported in Table 2. The paper cites 'Net displacement' as the main reason nets couldn't be found, and this may include households that moved elsewhere. Covers multiple net brands. No insecticide data."
```
