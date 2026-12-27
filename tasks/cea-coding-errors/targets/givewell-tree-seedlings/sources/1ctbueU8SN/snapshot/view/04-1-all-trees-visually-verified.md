# 1. All Trees Visually Verified 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="This section presents the results of Trees visually verified in farmers' plots, about 4 months after planting. In our methodology, we count ALL trees in the farmers plots (species of interest) on the treatment and control farmers plots, and we only take credit for the incremental difference in trees between the two groups. Hence, trees on treatment farmer's plots may have both, OAF and non OAF tre…"
[8] B="1) All Woredas"
[9] B="NUMBER TREES VISUALLY VERIFIED - NOVEMBER 2021"
[10] C="Control clients Verified" | D="Treatment clients Verified" | E="Incremental Trees Verified for Treatment" | F="P>|t| OAF Vs Controls for trees verified" | G="OAF Trees from OAF Nursery" | H="Incremental Rate"
[11] B="# Observations (N, farmers)"
    C:D  entered values: C=1217, D=1335  fmt 0
[12] B="Decurrens"
    C:D,G  entered values: C=3.1245, D=11.2701, G=8.509363296  fmt 0.0
    E  =D12-C12   <- as written in E12  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=8.1456
    F  entered values: F=0.0022  fmt 0.000
    H  =E12/G12   <- as written in H12  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.9572514084
[13] B="Gesho"
    C:D,G  entered values: C=9.8698, D=28.3389, G=21.45093633  fmt 0.0
    E  =D13-C13   <- as written in E13  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=18.4691
    F  entered values: F=0  fmt 0.000
    H  =E13/G13   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.8609927192
[14] B="Grevillea"
    C:D,G  entered values: C=4.5641, D=22.2595, G=21.03370787  fmt 0.0
    E  =D14-C14   <- as written in E14  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=17.6954
    F  entered values: F=0  fmt 0.000
    H  =E14/G14   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.8412877135
[15] B="Wanza"
    C:D,G  entered values: C=0.2115, D=4.0278, G=3.465168539  fmt 0.0
    E  =D15-C15   <- as written in E15  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=3.8163
    F  entered values: F=0  fmt 0.000
    H  =E15/G15   <- as written in H15  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1.101331712
[16] B="Total OAF Tree Varieties"
    C:D  entered values: C=17.7515, D=65.3711  fmt 0.0
    E  =D16-C16   <- as written in E16  (pattern 1 of 3 in this row)  fmt 0.0
        values: E=47.6196
    F  entered values: F=0  fmt 0.000
    G  =sum(G12:G15)   <- as written in G16  (pattern 2 of 3 in this row)  fmt 0.0
        values: G=54.45917604
    H  =E16/G16   <- as written in H16  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.8744091165
[17] B="Bold indicates significant OAF Impact on incremental trees planted p<0.01 = Significant at 99% CI p<0.05, = Significant at 95% CI p<0.1= Significant at 90% CI. Weak evidence"
[20] B="2) All Woredas Excluding Banja"
[21] B="NUMBER TREES VISUALLY VERIFIED - NOVEMBER 2021"
[22] C="Control Trees Verified" | D="Treatment Trees Verified" | E="Incremental Trees Verified for Treatment" | F="P>|t| OAF Vs Controls for trees verified" | G="OAF Trees from OAF Nursery"
[23] B="# Observations (N, farmers)"
    C  entered values: C=2340  fmt 0
[24] B="Decurrens"
    C:D,G  entered values: C=2.631, D=10.836, G=8.649023  fmt 0.0
    E  =D24-C24   <- as written in E24  fmt 0.0
        values: E=8.205
    F  entered values: F=0.003  fmt 0.000
[25] B="Gesho"
    C:D,G  entered values: C=10.698, D=29.518, G=22.19463  fmt 0.0
    E  =D25-C25   <- as written in E25  fmt 0.0
        values: E=18.82
    F  entered values: F=0  fmt 0.000
[26] B="Grevillea"
    C:D,G  entered values: C=5.137, D=22.275, G=21.11726  fmt 0.0
    E  =D26-C26   <- as written in E26  fmt 0.0
        values: E=17.138
    F  entered values: F=0  fmt 0.000
[27] B="Wanza"
    C:D,G  entered values: C=0.24, D=4.13, G=3.748371  fmt 0.0
    E  =D27-C27   <- as written in E27  fmt 0.0
        values: E=3.89
    F  entered values: F=0  fmt 0.000
[28] B="Total OAF Tree Varieties"
    C:D  entered values: C=18.691, D=66.406  fmt 0.0
    E  =D28-C28   <- as written in E28  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=47.715
    F  entered values: F=0  fmt 0.000
    G  =SUM(G24:G27)   <- as written in G28  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=55.709284
[29] B="Bold indicates significant OAF Impact on incremental trees planted p<0.01 = Significant at 99% CI p<0.05, = Significant at 95% CI p<0.1= Significant at 90% CI. Weak evidence"
[32] B="3) Banja only"
[33] B="NUMBER TREES VISUALLY VERIFIED - NOVEMBER 2021"
[34] C="Control Trees Verified" | D="Treatment Trees Verified" | E="Incremental Trees Verified for Treatment" | F="P>|t| OAF Vs Controls for trees verified" | G="OAF Trees from OAF Nursery"
[35] B="# Observations (N, farmers)"
    C  entered values: C=212  fmt 0
[36] B="Decurrens"
    C:D,G  entered values: C=6.143, D=18.411, G=6.906542  fmt 0.0
    E  =D36-C36   <- as written in E36  fmt 0.0
        values: E=12.268
    F  entered values: F=0.13  fmt 0.000
[37] B="Gesho"
    C:D,G  entered values: C=1.295, D=14.617, G=12.91589  fmt 0.0
    E  =D37-C37   <- as written in E37  fmt 0.0
        values: E=13.322
    F  entered values: F=0  fmt 0.000
[38] B="Grevillea"
    C:D,G  entered values: C=-0.949, D=21.539, G=20.07477  fmt 0.0
    E  =D38-C38   <- as written in E38  fmt 0.0
        values: E=22.488
    F  entered values: F=0  fmt 0.000
[39] B="Wanza"
    C:D,G  entered values: C=0.005, D=0.625, G=0.214953  fmt 0.0
    E  =D39-C39   <- as written in E39  fmt 0.0
        values: E=0.62
    F  entered values: F=0.002  fmt 0.000
[40] B="Total OAF Tree Varieties"
    C:D  entered values: C=6.484, D=54.787  fmt 0.0
    E  =D40-C40   <- as written in E40  (pattern 1 of 2 in this row)  fmt 0.0
        values: E=48.303
    F  entered values: F=0.001  fmt 0.000
    G  =SUM(G36:G39)   <- as written in G40  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=40.112155
[41] B="Bold indicates significant OAF Impact on incremental trees planted p<0.01 = Significant at 99% CI p<0.05, = Significant at 95% CI p<0.1= Significant at 90% CI. Weak evidence"
```
