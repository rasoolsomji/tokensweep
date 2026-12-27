# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[2] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[4] A="Number of deaths from malaria (2019, IHME, SSA)"
    D:X  =sumifs('IHME data'!$H$4:$H$59,'IHME data'!$D$4:$D$59,D$1)   <- as written in D4
        values: D=0, E=18301.58, F=113665.8, G=212622.6, H=19352.95, I=10596.33, J=12758.93, K=13160.68, L=11311.19, M=11257.74, N=12407.38, O=14766.19, P=16121.92, Q=19563.48, R=21913.68, S=24722.26, T=22219.87, U=24215.46, V=10792.14, W=3846.746, X=751.4578
[5] A="% of deaths in each age bracket"
    D:X  =D4/sum($D$4:$X$4)   <- as written in D5  fmt 0%
        values: D=0, E=0.03079268069, F=0.1912443999, G=0.3577406885, H=0.03256162636, I=0.0178284829, J=0.02146708959, K=0.02214303994, L=0.01903124549, M=0.01894131507, N=0.02087560148, O=0.0248443344, P=0.0271253703, Q=0.03291584622, R=0.03687009269, S=0.04159557033, T=0.03738526192, U=0.04074287179, V=0.01815793614, W=0.006472207387, X=0.001264338931
[6] A="% of deaths in each age bracket (under 5)"
    D:G  =D4/sum($D$4:$G$4)   <- as written in D6  fmt 0%
        values: D=0, E=0.05311117868, F=0.3298581114, G=0.6170307099
[8] A="Value of preventing an under 5 death from malaria"
    D  =SUMPRODUCT(D6:G6,D2:G2)   <- as written in D8  fmt 0
        values: D=116.2526158
[10] A="% of deaths in each age bracket (over 5)"
    H:X  =H4/sum($H$4:$X$4)   <- as written in H10  fmt 0.0%
        values: H=0.07748668195, I=0.04242632015, J=0.05108508785, K=0.05269364234, L=0.04528852614, M=0.04507451933, N=0.04967752761, O=0.0591218945, P=0.0645500602, Q=0.07832961655, R=0.08773951013, S=0.09898469731, T=0.08896545486, U=0.09695553636, V=0.04321031779, W=0.01540186813, X=0.003008738799
[11] A="Value of preventing an over 5 death from malaria"
    D  =SUMPRODUCT(H10:X10,H2:X2)   <- as written in D11  fmt 0
        values: D=73.19140463
[14] A="Doubling consumption for one person for one year"
    B  entered values: B=1
[15] A="One year lived with disability (YLD)"
    B  entered values: B=2.3
```
