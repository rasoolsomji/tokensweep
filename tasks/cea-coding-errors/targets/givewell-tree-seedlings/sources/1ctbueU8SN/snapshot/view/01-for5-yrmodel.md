# For5-YrModel

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="All data from ET 2020 Tree Planting Data Analysis" | D="indicates used in 5-yr model" | H="HH in our project areas:"
    I  entered values: I=109201
[3] B="All woredas" | C="Gesho" | D="Grevillea" | E="Decurrens" | F="Wanza" | G="Total"
[4] B="Number of OAF trees received per farmer (self reported, absolute)" | I="scale based on farmer self-report"
    C:G  entered values: C=42.3, D=38.2, E=25.1, F=10.4, G=109.6
    H  =5800000/G4   <- as written in H4  fmt 0
        values: H=52919.70803
[5]
    C,E  =C4+D4   <- as written in C5  fmt #,##0.0
        values: C=80.5, E=35.5
[6] B="Adjusted OAF trees received per farmer, based on reported scale and trees distributed" | I="scale based on distribution lists and ghost farmer survey"
    C  =C5/sum(C5:F5)*89   <- as written in C6  (pattern 1 of 4 in this row)  fmt 0.0
        values: C=61.76293103
    E  =E5/sum(C5:F5)*89   <- as written in E6  (pattern 2 of 4 in this row)  fmt 0.0
        values: E=27.23706897
    G  =sum(C6:F6)   <- as written in G6  (pattern 3 of 4 in this row)  fmt 0.0
        values: G=89
    H  =5800000/G6   <- as written in H6  (pattern 4 of 4 in this row)  fmt 0
        values: H=65168.53933
    D,F  EMPTY (no value, no formula)
[7] B="Number of OAF trees planted per farmer (self-reported, absolute)"
    C:G  entered values: C=40.5, D=36.5, E=24.1, F=10, G=107.2
[8]
    C,E  =C7+D7   <- as written in C8  fmt #,##0
        values: C=77, E=34.1
[9] B="Adjusted OAF trees planted per farmer, based on reported scale and trees distributed"
    C,E  =C6/C5*C8   <- as written in C9  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=59.07758621, E=26.16293103
    G  =E18+C9   <- as written in G9  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=79.84311724
    D,F  EMPTY (no value, no formula)
[10] B="Planting rate (self report)"
    C:G  =C7/C4   <- as written in C10  fmt 0.0%
        values: C=0.9574468085, D=0.9554973822, E=0.9601593625, F=0.9615384615, G=0.9781021898
[11] B="Planting rate (self report)" | E="see below"
    C  =C9/C6   <- as written in C11  fmt 0.00%
        values: C=0.9565217391
[12] B="% of trees that died after planting (before incremental survey)" | H="A check to make sure farmer self-report planting % is reasonable"
    C:D  =D74   <- as written in C12  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.284, D=0.281
    E  =C74   <- as written in E12  (pattern 2 of 3 in this row)  fmt 0.00%
        values: E=0.286
    F  =F74   <- as written in F12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: F=0.261
[13] B="Calculated total trees alive @ 3 mos based on farmer self-report"
    C:F  =C7*(1-C12)   <- as written in C13  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=28.998, D=26.2435, E=17.2074, F=7.39
    G  =sum(C13:F13)   <- as written in G13  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=79.8389
[14]
    C,E  =C13+D13   <- as written in C14  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=55.2415, E=24.5974
    G  =sum(C14:F14)   <- as written in G14  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=79.8389
    D,F  EMPTY (no value, no formula)
[15] B="Observed total trees per farmer @ 3 mos (observed, absolute)"
    C:G  entered values: C=50.4, D=30.2, E=13.1, F=6.1, G=99.8
[16]
    C,E  =C15+D15   <- as written in C16  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=80.6, E=19.2
    G  =sum(C16:F16)   <- as written in G16  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=99.8
    D,F  EMPTY (no value, no formula)
[17] B="CHECK"
    C,E,G  =C14<C16   <- as written in C17  fmt 0%
        values: C=TRUE, E=FALSE, G=TRUE
    D,F  EMPTY (no value, no formula)
[18] B="Adjusted trees planted per farmer for free trees (bc failed the checks)"
    E  =E9-(E14-E16)   <- as written in E18  fmt #,##0.00
        values: E=20.76553103
[19] B="Adjusted planting rate for free trees (bc failed the checks)"
    E  =E9/E5   <- as written in E19  fmt 0%
        values: E=0.7369839728
[20] B="3-month survival rate"
    C:G  =C15/C7   <- as written in C20  fmt 0%
        values: C=1.244444444, D=0.8273972603, E=0.5435684647, F=0.61, G=0.9309701493
[21] B="Incremental trees per farmer (observed, over control, at 3 mos)"
    C:G  entered values: C=12.8, D=29.8, E=7.9, F=5.2, G=55.7
[22]
    C,E  =C21+D21   <- as written in C22  fmt #,##0
        values: C=42.6, E=13.1
[23] B="Likely survival rate (from 2018 survey)"
[24] B="Likely trees survived"
[25] B="Impact per tree (from 2019-20 study)"
[26] B="% of farmers adopting this species"
    C:F  entered values: C=0.763, D=0.805, E=0.552, F=0.383  fmt 0.00%
    G  entered values: G=1  fmt 0%
[27] B="Number of farmers adopting this species"
    C:F  =C26*$G$27   <- as written in C27
        values: C=49978.026, D=52729.11, E=36157.104, F=25087.266
    G  entered values: G=65502
[28] B="% of population"
    C:G  =C27/$I$1   <- as written in C28  fmt 0.00%
        values: C=0.4576700397, D=0.4828628859, E=0.3311059789, F=0.2297347643, G=0.5998296719
[29] B="% of farmers adopting either of the group (sales vs free)"
    C  entered values: C=0.96  fmt 0%
    E  entered values: E=0.594  fmt 0.00%
[30] B="Number of farmers adopting"
    C  =C29*G27   <- as written in C30  (pattern 1 of 2 in this row)
        values: C=62881.92
    E  =E29*G27   <- as written in E30  (pattern 2 of 2 in this row)
        values: E=38908.188
[31] B="% of HH adopting"
    C,E  =C30/$I$1   <- as written in C31  fmt 0.00%
        values: C=0.575836485, E=0.3562988251
[34] B="Banja" | C="Gesho" | D="Grevillea" | E="Decurrens" | F="Wanza"
[35] B="Number of trees received per farmer (self reported, absolute)"
[36] B="Number of trees planted per farmer (self-reported, absolute)"
[37] B="Number of trees planted per farmer (self-reported, over control)"
[38] B="Incremental trees per farmer (observed, absolute)"
[39] B="Incremental trees per farmer (observed, over control)"
[40] B="% of farmers adopting this species"
[41] B="% of farmers adopting either of the group (sales vs free)"
[42] B="***Only include statistically significant figures; low significance is okay"
[46] B="Woreda" | C="Total # Farmers Surveyed" | D="%Farmers Adopted Free Species" | E="%Farmers Adopted Sales Species"
[47] B="Hulet Eju Enesie"
    C  entered values: C=106
    D:E  entered values: D=0.3962, E=0.934  fmt 0.00%
[48] B="Goncha Siso Enesie"
    C  entered values: C=147
    D:E  entered values: D=0.8163, E=0.9184  fmt 0.00%
[49] B="Bibugn"
    C  entered values: C=116
    D:E  entered values: D=0.6897, E=0.9828  fmt 0.00%
[50] B="Gonji"
    C  entered values: C=108
    D:E  entered values: D=0.5278, E=0.9722  fmt 0.00%
[51] B="Banja"
    C  entered values: C=105
    D:E  entered values: D=0.2476, E=0.9429  fmt 0.00%
[52] B="Burie Zuriya"
    C  entered values: C=105
    D:E  entered values: D=0.7333, E=1  fmt 0.00%
[53] B="Jabi Tehnan"
    C  entered values: C=135
    D:E  entered values: D=0.6148, E=1  fmt 0.00%
[54] B="Quarit"
    C  entered values: C=106
    D:E  entered values: D=0.6226, E=0.934  fmt 0.00%
[55] B="Overall"
    C  entered values: C=928
    D:E  entered values: D=0.5938, E=0.9601  fmt 0.00%
[60] B="Parameter" | C="Core Tree Project" | H="LTP Tree Project"
[61] C="Decurrens" | D="Gesho" | E="Grevillea" | F="Wanza" | G="Total OAF Trees" | H="Gesho" | I="Grevillea" | J="Wanza" | K="Total OAF Trees"
[62] B="%Farmers: 1AF Tree Seedlings Adopters"
    C:F,H:J  entered values: C=0.552, D=0.763, E=0.805, F=0.383, H=0.785, I=0.683, J=0.578  fmt 0.00%
    G  EMPTY (no value, no formula)
[63] B="%Adopters Planted OAF Seedlings"
    C:F,H:J  entered values: C=0.967, D=0.96, E=0.967, F=0.971, H=0.995, I=0.997, J=0.964  fmt 0.00%
    G  EMPTY (no value, no formula)
[64] B="#Seedlings received"
    C:K  entered values: C=25.1, D=42.3, E=38.2, F=10.4, G=109.6, H=20.4, I=15.3, J=10.7, K=46.4
[65] B="#Seedlings planted into the ground"
    C:K  entered values: C=24.1, D=40.5, E=36.5, F=10, G=107.2, H=19.7, I=15.1, J=10.1, K=44.9
[66] B="%OAF Seedlings planted into the ground"
    C:K  entered values: C=0.955, D=0.953, E=0.959, F=0.964, G=0.977, H=0.987, I=0.989, J=0.956, K=0.98  fmt 0.00%
[67] B="%Farmers: sold seedlings"
    C:F,H:J  entered values: C=0, D=0.003, E=0, F=0, H=0.002, I=0, J=0  fmt 0.00%
    G  EMPTY (no value, no formula)
[68] B="#Seedlings sold"
    C:K  entered values: C=0, D=0.14, E=0, F=0, G=0.14, H=0.1, I=0, J=0, K=0.12
[69] B="%Farmers: gave away seedlings"
    C:F,H:J  entered values: C=0.013, D=0.007, E=0.02, F=0.006, H=0.006, I=0.006, J=0.021  fmt 0.00%
    G  EMPTY (no value, no formula)
[70] B="#Seedlings given away"
    C:K  entered values: C=0.11, D=0.19, E=0.35, F=0.1, G=0.48, H=0.02, I=0.08, J=0.36, K=0.46
[71] B="%Farmers: threw away seedlings"
    C:F,H:J  entered values: C=0.019, D=0.004, E=0.007, F=0.007, H=0.004, I=0, J=0.006  fmt 0.00%
    G  EMPTY (no value, no formula)
[72] B="#Seedlings thrown away"
    C:K  entered values: C=0.3, D=0.01, E=0.06, F=0.05, G=0.16, H=0.41, I=0, J=0.13, K=0.55
[73] B="%Farmers: seedlings died before planting"
    C:F,H:J  entered values: C=0.004, D=0.007, E=0.01, F=0.001, H=0.002, I=0.004, J=0.008  fmt 0.00%
    G  EMPTY (no value, no formula)
[74] B="%Farmers: seedlings died after planting"
    C:F,H:J  entered values: C=0.286, D=0.284, E=0.281, F=0.261, H=0.46, I=0.35, J=0.331  fmt 0.00%
    G  EMPTY (no value, no formula)
[75] B="#Seedlings died before or after Planting"
    C:K  entered values: C=3.2, D=3, E=2.4, F=2.1, G=9.4, H=2.8, I=2.8, J=3.1, K=8.7
[76] B="%Farmers: saved seedlings for next year"
    C:F,H:J  entered values: C=0.015, D=0.041, E=0.027, F=0.007, H=0.008, I=0.002, J=0.002  fmt 0.00%
    G  EMPTY (no value, no formula)
[77] B="#Seedlings saved for next year"
    C:K  entered values: C=0.55, D=1.7, E=1.6, F=0.19, G=1.2, H=0.19, I=0, J=0.14, K=0.34
```
