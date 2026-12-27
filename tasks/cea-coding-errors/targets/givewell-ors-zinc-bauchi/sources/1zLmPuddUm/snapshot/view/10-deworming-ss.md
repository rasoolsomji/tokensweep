# Deworming - SS

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Sightsavers" | B="Active" | C="Overall" | D="Guinea" | E="DRC" | F="Guinea Bissau" | G="Cameroon" | H="Bauchi State" [note] | I="Benue State" [note] | J="Kebbi State" [note] | K="Kogi State" [note] | L="Kwara State" [note] | M="Sokoto State" [note] | N="Yobe State" [note]
[2] A=""Active" column pulls data from:" [note]
[3]
    A  =Results!C12   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:ZX7,,match($A$3,$A$1:$ZX$1,0))   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:N7)   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:N  =D18*D20/sumproduct($D$18:$N$18,$D$20:$N$20)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2418107434, E=0.02595726387, F=0.1131800093, G=0.04833643564, H=0.07029953805, I=0.2170339955, J=0.0738823342, K=0.0475581167, L=0.04770355437, M=0.08013615383, N=0.03410185512
[9] A="Number of children dewormed per year with hypothetical donation (Sightsavers)"
[11] A="Arbitrary donation size" [note]
    B  =index(A11:ZX11,,match($A$3,$A$1:$ZX$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:N  =if(D7*$C$11<>0,D7*$C$11,1)   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=24181.07434, E=2595.726387, F=11318.00093, G=4833.643564, H=7029.953805, I=21703.39955, J=7388.23342, K=4755.81167, L=4770.355437, M=8013.615383, N=3410.185512
[12] A="Proportion of deworming going to children — Sightsavers" [note]
    B  =index(A12:ZX12,,match($A$3,$A$1:$ZX$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:N  =$C$12   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1
[13] A="Worm intensity adjustment — Sightsavers" [note]
    B  =index(A13:ZX13,,match($A$3,$A$1:$ZX$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.0804760296
    C  =sumproduct(D13:N13,D20:N20)   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0804760296
    D:N  entered values: D=0.106, E=0.188, F=0.026, G=0.1233, H=0.055, I=0.07, J=0.072, K=0.06, L=0.098, M=0.066, N=0.056  fmt 0.0%
[14] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A14:ZX14,,match($A$3,$A$1:$ZX$1,0))   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1491343933
    C  ='Deworming - DtW'!C26   <- as written in C14  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1491343933
    D:N  =$C$14   <- as written in D14  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1491343933, E=0.1491343933, F=0.1491343933, G=0.1491343933, H=0.1491343933, I=0.1491343933, J=0.1491343933, K=0.1491343933, L=0.1491343933, M=0.1491343933, N=0.1491343933
[15] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption)"
    B  =index(A15:ZX15,,match($A$3,$A$1:$ZX$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=0.01200174385
    C  =C13*B12*C14   <- as written in C15  (pattern 2 of 3 in this row)  fmt #,##0.00000
        values: C=0.01200174385
    D:N  =D13*D12*D14   <- as written in D15  (pattern 3 of 3 in this row)  fmt #,##0.00000
        values: D=0.01580824569, E=0.02803726594, F=0.003877494226, G=0.0183882707, H=0.008202391632, I=0.01043940753, J=0.01073767632, K=0.008948063599, L=0.01461517055, M=0.009842869959, N=0.008351526026
[16] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A16:ZX16,,match($A$3,$A$1:$ZX$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZG$33,match($A16,'Moral weights'!$A$1:$A$33,0),match('Deworming - DtW'!B$1,'Moral weights'!$A$1:$ZG$1,0))   <- as written in C16  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:N  =$C$16   <- as written in D16  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041
[17] A="Units of value from each year of deworming — Sightsavers"
    B  =index(A17:ZX17,,match($A$3,$A$1:$ZX$1,0))   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.01731485634
    C  =(C15*$C$16)   <- as written in C17  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.01731485634
    D:N  =(D15*D16)   <- as written in D17  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.02280647766, E=0.04044922454, F=0.005594041691, G=0.02652866694, H=0.01183354973, I=0.01506088148, J=0.01549119238, K=0.01290932698, L=0.02108523407, M=0.01420025968, N=0.01204870518
[18] A="Cost per person dewormed (per year) - Sightsavers" [note]
    B  =index(A18:ZX18,,match($A$3,$A$1:$ZX$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.056479557
    C  =average.weighted(D18:N18,D19:N19)   <- Google-only formula recovered from the export wrapper, as in C18; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.056479557
    D:N  entered values: D=2.815863594, E=0.5920751032, F=3.189992708, G=0.6208762012, H=0.7336792425, I=1.207277757, J=0.6435710695, K=0.6435710695, L=0.6435710695, M=0.6435710695, N=0.8406847501  fmt "$"#,##0.00
[19] A="Total number of children dewormed (per year) with hypothetical donation ($100,000)"
    B  =index(A19:ZX19,,match($A$3,$A$1:$ZX$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=94653.98491
    C  =sum(D19:N19)   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=94653.98491
    D:N  =D11/D18   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=8587.445211, E=4384.116766, F=3547.970785, G=7785.19704, H=9581.780972, I=17977.13859, J=11480.05833, K=7389.722589, L=7412.321129, M=12451.79556, N=4056.437935
[20] A="Percentage of children dewormed (per year) in each country" [note]
    B  =index(A20:ZX20,,match($A$3,$A$1:$ZX$1,0))   <- as written in B20  (pattern 1 of 13 in this row)  fmt 0%
        values: B=1
    C  =sum(D20:N20)   <- as written in C20  (pattern 2 of 13 in this row)  fmt 0%
        values: C=1
    D  =0.076/0.8377   <- as written in D20  (pattern 3 of 13 in this row)  fmt 0%
        values: D=0.09072460308
    E  =0.0388/0.8377   <- as written in E20  (pattern 4 of 13 in this row)  fmt 0%
        values: E=0.04631729736
    F  =0.0314/0.8377   <- as written in F20  (pattern 5 of 13 in this row)  fmt 0%
        values: F=0.03748358601
    G  =0.0689/0.8377   <- as written in G20  (pattern 6 of 13 in this row)  fmt 0%
        values: G=0.08224901516
    H  =0.0848/0.8377   <- as written in H20  (pattern 7 of 13 in this row)  fmt 0%
        values: H=0.1012295571
    I  =0.1591/0.8377   <- as written in I20  (pattern 8 of 13 in this row)  fmt 0%
        values: I=0.1899247941
    J  =0.1016/0.8377   <- as written in J20  (pattern 9 of 13 in this row)  fmt 0%
        values: J=0.1212844694
    K  =0.0654/0.8377   <- as written in K20  (pattern 10 of 13 in this row)  fmt 0%
        values: K=0.07807090844
    L  =0.0656/0.8377   <- as written in L20  (pattern 11 of 13 in this row)  fmt 0%
        values: L=0.0783096574
    M  =0.1102/0.8377   <- as written in M20  (pattern 12 of 13 in this row)  fmt 0%
        values: M=0.1315506745
    N  =0.0359/0.8377   <- as written in N20  (pattern 13 of 13 in this row)  fmt 0%
        values: N=0.04285543751
[22] A="Intuition check"
[24] A="Aggregate adjustment to Miguel and Kremer development effect — Sightsavers"
    B  =index(A24:ZX24,,match($A$3,$A$1:$ZX$1,0))   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.006120202051
    C:N  =product('Deworming - DtW'!C11:C13,C13)   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.006120202051, D=0.0080613, E=0.0142974, F=0.0019773, G=0.009376965, H=0.00418275, I=0.0053235, J=0.0054756, K=0.004563, L=0.0074529, M=0.0050193, N=0.0002108273017
[26] A="Results before leverage / funging"
[28]
    A,C:N  =A15   <- as written in A28  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, C=0.01200174385, D=0.01580824569, E=0.02803726594, F=0.003877494226, G=0.0183882707, H=0.008202391632, I=0.01043940753, J=0.01073767632, K=0.008948063599, L=0.01461517055, M=0.009842869959, N=0.008351526026
    B  =index(A28:ZX28,,match($A$3,$A$1:$ZX$1,0))   <- as written in B28  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.01200174385
[29]
    A,C:N  =A16   <- as written in A29  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041
    B  =index(A29:ZX29,,match($A$3,$A$1:$ZX$1,0))   <- as written in B29  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[30]
    A,C:N  =A19   <- as written in A30  (pattern 1 of 2 in this row)
        values: A=Total number of children dewormed (per y…, C=94653.98491, D=8587.445211, E=4384.116766, F=3547.970785, G=7785.19704, H=9581.780972, I=17977.13859, J=11480.05833, K=7389.722589, L=7412.321129, M=12451.79556, N=4056.437935
    B  =index(A30:ZX30,,match($A$3,$A$1:$ZX$1,0))   <- as written in B30  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=94653.98491
[31] A="Total units of value generated with hypothetical donation ($100,000), before accounting for leverage and funging"
    B  =index(A31:ZX31,,match($A$3,$A$1:$ZX$1,0))   <- as written in B31  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1638.92015
    C  =sum(D31:N31)   <- as written in C31  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1638.92015
    D:N  =product(D28:D30)   <- as written in D31  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=195.8493774, E=177.3341234, F=19.84749649, G=206.5308994, H=113.3864817, I=270.7515536, J=177.8397921, K=95.3963452, L=156.290526, M=176.8187304, N=48.87482477
[32] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, before accounting for leverage/funging"
    B  =index(A32:ZX32,,match($A$3,$A$1:$ZX$1,0))   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1638.92015
    C:N  =$C11/C11*C31   <- as written in C32  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1638.92015, D=809.9283541, E=6831.772577, F=175.3622093, G=4272.778839, H=1612.905074, I=1247.507576, J=2407.067861, K=2005.889884, L=3276.286811, M=2206.478872, N=1433.201349
[34] A="Cost-effectiveness in multiples of cash, before accounting for leverage/funging"
    B  =index(C34:Y34,,match($A$3,$C$1:$Y$1,0))   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.763961825
    C:N  =C32/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C34  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=4.763961825, D=2.354274404, E=19.85838282, F=0.5097373845, G=12.41997987, H=4.688342016, I=3.626215997, J=6.99678956, K=5.830657967, L=9.523408013, M=6.413723764, N=4.165984848
[36] A="Leverage/Funging adjustment" [note]
[38] A="Cost per treatment breakdown:" [note]
[39] A="Philanthropic actors"
    B  =index(A39:ZX39,,match($A$3,$A$1:$ZX$1,0))   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.8331664969
    C  =sumproduct(D39:R39,D$7:R$7)   <- as written in C39  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.8331664969
    D:N  entered values: D=1.669937048, E=0.2072636087, F=1.967218529, G=0.1795724192, H=0.2578571711, I=0.5533497016, J=0.1761364412, K=0.1761364412, L=0.1761364412, M=0.1761364412, N=0.3084237695  fmt "$"#,##0.00
[40] A="Government staff time"
    B  =index(A40:ZX40,,match($A$3,$A$1:$ZX$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.4770075303
    C  =sumproduct(D40:R40,D$7:R$7)   <- as written in C40  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4770075303
    D:N  entered values: D=0.8447590783, E=0.177622531, F=0.9569978125, G=0.1862628604, H=0.2201037727, I=0.362183327, J=0.1930713209, K=0.1930713209, L=0.1930713209, M=0.1930713209, N=0.252205425  fmt "$"#,##0.00
[41] A="Government financial costs"
    B  =index(A41:ZX41,,match($A$3,$A$1:$ZX$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0
    C  =sumproduct(D41:R41,D$7:R$7)   <- as written in C41  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0.00
[42] A="Donated drug costs"
    B  =index(A42:ZX42,,match($A$3,$A$1:$ZX$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2798510737
    C  =sumproduct(D42:R42,D$7:R$7)   <- as written in C42  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2798510737
    D:N  entered values: D=0.3011674676, E=0.2071889635, F=0.2657763664, G=0.2550409217, H=0.2557182987, I=0.291744728, J=0.2743633075, K=0.2743633075, L=0.2743633075, M=0.2743633075, N=0.2800555556  fmt "$"#,##0.00
[43] A="Total costs"
    B  =index(A43:ZX43,,match($A$3,$A$1:$ZX$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.590025101
    C:N  =sum(C39:C42)   <- as written in C43  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.590025101, D=2.815863594, E=0.5920751032, F=3.189992708, G=0.6208762012, H=0.7336792425, I=1.207277757, J=0.6435710695, K=0.6435710695, L=0.6435710695, M=0.6435710695, N=0.8406847501
[44] A="CHECKSUM"
    B  =index(A44:ZX44,,match($A$3,$A$1:$ZX$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.3355579381
    C:N  =(C43-C18)/C43   <- as written in C44  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.3355579381, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[46] A="Total expenditure attributable to different actors:"
[47] A="Philanthropic actors"
    B  =index(A47:ZX47,,match($A$3,$A$1:$ZX$1,0))   <- as written in B47  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:N  =C11   <- as written in C47  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=24181.07434, E=2595.726387, F=11318.00093, G=4833.643564, H=7029.953805, I=21703.39955, J=7388.23342, K=4755.81167, L=4770.355437, M=8013.615383, N=3410.185512
[48] A="Government staff time"
    B  =index(A48:ZX48,,match($A$3,$A$1:$ZX$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=57252.36577
    C:N  =(C40/C39)*C47   <- as written in C48  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=57252.36577, D=12232.30665, E=2224.507685, F=5505.896763, G=5013.733625, H=6000.683822, I=14205.50049, J=8098.585255, K=5213.065706, L=5229.007802, M=8784.095424, N=2788.589504
[49] A="Government financial costs"
    B  =index(A49:ZX49,,match($A$3,$A$1:$ZX$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C:N  =(C41/C39)*C47   <- as written in C49  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[50] A="Donated drug costs"
    B  =index(A50:ZX50,,match($A$3,$A$1:$ZX$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=33588.85346
    C:N  =(C42/C39)*C47   <- as written in C50  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=33588.85346, D=4360.974522, E=2594.791546, F=1529.091515, G=6865.068228, H=6971.641779, I=11442.76825, J=11508.46551, K=7408.008309, L=7430.662769, M=12482.60727, N=3096.523331
[51] A="Total expenditure"
    C:N  =sum(C47:C50)   <- as written in C51  fmt "$"#,##0
        values: C=190841.2192, D=40774.35551, E=7415.025617, F=18352.98921, G=16712.44542, H=20002.27941, I=47351.66829, J=26995.28418, K=17376.88569, L=17430.02601, M=29280.31808, N=9295.298347
[53] A="Upstream / downstream expenditure"
[54] A="Expenditure causally upstream of our donation" [note]
    B  =index(A54:ZX54,,match($A$3,$A$1:$ZX$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:N  =C47+C49   <- as written in C54  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=24181.07434, E=2595.726387, F=11318.00093, G=4833.643564, H=7029.953805, I=21703.39955, J=7388.23342, K=4755.81167, L=4770.355437, M=8013.615383, N=3410.185512
[55] A="Expenditure causally downstream of our donation" [note]
    B  =index(A55:ZX55,,match($A$3,$A$1:$ZX$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=90841.21923
    C:N  =C48+C50   <- as written in C55  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=90841.21923, D=16593.28118, E=4819.299231, F=7034.988278, G=11878.80185, H=12972.3256, I=25648.26874, J=19607.05076, K=12621.07401, L=12659.67057, M=21266.7027, N=5885.112835
[57] A="Counterfactual value of spending from non-philanthropic actors (units of value per $100,000)"
[58] A="Government staff time"
    B  =index(A58:ZX58,,match($A$3,$A$1:$ZX$1,0))   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0
        values: B=357.7681507
    C:N  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in C58  (pattern 2 of 2 in this row)  fmt 0
        values: C=357.7681507, D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507, I=357.7681507, J=357.7681507, K=357.7681507, L=357.7681507, M=357.7681507, N=357.7681507
[59] A="Government financial costs"
    B  =index(A59:ZX59,,match($A$3,$A$1:$ZX$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0
        values: B=357.7681507
    C:N  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0
        values: C=357.7681507, D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507, I=357.7681507, J=357.7681507, K=357.7681507, L=357.7681507, M=357.7681507, N=357.7681507
[60] A="Donated drug costs"
    B  =index(A60:ZX60,,match($A$3,$A$1:$ZX$1,0))   <- as written in B60  (pattern 1 of 2 in this row)  fmt 0
        values: B=659.4129308
    C:N  =100000/'Counterfactual non-philanthropi'!$D$34*'Moral weights'!$B$6   <- as written in C60  (pattern 2 of 2 in this row)  fmt 0
        values: C=659.4129308, D=659.4129308, E=659.4129308, F=659.4129308, G=659.4129308, H=659.4129308, I=659.4129308, J=659.4129308, K=659.4129308, L=659.4129308, M=659.4129308, N=659.4129308
[62] A="Probability of scenarios in absence of philanthropic funding"
[63] A="1) Government costs would replace philanthropic costs" [note]
    B  =index(A63:ZX63,,match($A$3,$A$1:$ZX$1,0))   <- as written in B63  fmt 0%
        values: B=0.2
    C:N  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2  fmt 0%
[64] A="2) Government financial costs would stay the same" [note]
    B  =index(A64:ZX64,,match($A$3,$A$1:$ZX$1,0))   <- as written in B64  fmt 0%
        values: B=0
    C:N  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[65] A="3) Distributions would go unfunded" [note]
    B  =index(A65:ZX65,,match($A$3,$A$1:$ZX$1,0))   <- as written in B65  fmt 0%
        values: B=0.8
    C:N  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8  fmt 0%
[67] A="What fraction of the program would still happen?"
[68] A="1) Government costs would replace philanthropic costs"
    B  =index(A68:ZX68,,match($A$3,$A$1:$ZX$1,0))   <- as written in B68  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=1
    C:N  =1   <- as written in C68  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1
[69] A="2) Government financial costs would stay the same"
    B  =index(A69:ZX69,,match($A$3,$A$1:$ZX$1,0))   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0
    C:N  =C49/C54   <- as written in C69  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[70] A="3) Distributions would go unfunded"
    B  =index(A70:ZX70,,match($A$3,$A$1:$ZX$1,0))   <- as written in B70
        values: B=0
    C:D  entered values: C=0, D=0
    E:N  entered values: E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[72] A="How many extra $ are spent on this intervention by non-philanthropic actors as a result of donation?"
[73] A="1) Government costs would replace philanthropic costs"
[74] A="Government staff"
    B  =index(A74:ZX74,,match($A$3,$A$1:$ZX$1,0))   <- as written in B74  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D74:R74,"<>#DIV/0!")   <- as written in C74  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt #,##0
[75] A="Government financial"
    B  =index(A75:ZX75,,match($A$3,$A$1:$ZX$1,0))   <- as written in B75  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-100000
    C  =sumif(D75:R75,"<>#DIV/0!")   <- as written in C75  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-100000
    D:N  =-D47   <- as written in D75  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-24181.07434, E=-2595.726387, F=-11318.00093, G=-4833.643564, H=-7029.953805, I=-21703.39955, J=-7388.23342, K=-4755.81167, L=-4770.355437, M=-8013.615383, N=-3410.185512
[76] A="Donated drugs"
    B  =index(A76:ZX76,,match($A$3,$A$1:$ZX$1,0))   <- as written in B76  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D76:R76,"<>#DIV/0!")   <- as written in C76  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt #,##0
[78] A="2) Government financial costs would stay the same"
[79] A="Government staff" [note]
    B  =index(A79:ZX79,,match($A$3,$A$1:$ZX$1,0))   <- as written in B79  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=75295.97273
    C  =sumif(D79:R79,"<>#DIV/0!")   <- as written in C79  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=75295.97273
    D:N  =D48-D69*D48   <- as written in D79  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=12232.30665, E=2224.507685, F=5505.896763, G=5013.733625, H=6000.683822, I=14205.50049, J=8098.585255, K=5213.065706, L=5229.007802, M=8784.095424, N=2788.589504
[80] A="Government financial"
    B  =index(A80:ZX80,,match($A$3,$A$1:$ZX$1,0))   <- as written in B80  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D80:R80,"<>#DIV/0!")   <- as written in C80  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt #,##0
[81] A="Donated drugs" [note]
    B  =index(A81:ZX81,,match($A$3,$A$1:$ZX$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=75690.60303
    C  =sumif(D81:R81,"<>#DIV/0!")   <- as written in C81  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=75690.60303
    D:N  =D50-D50*D69   <- as written in D81  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4360.974522, E=2594.791546, F=1529.091515, G=6865.068228, H=6971.641779, I=11442.76825, J=11508.46551, K=7408.008309, L=7430.662769, M=12482.60727, N=3096.523331
[83] A="3) Distributions would go unfunded"
[84] A="Government staff" [note]
    B  =index(A84:ZX84,,match($A$3,$A$1:$ZX$1,0))   <- as written in B84  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=75295.97273
    C  =sumif(D84:R84,"<>#DIV/0!")   <- as written in C84  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=75295.97273
    D:N  =D48   <- as written in D84  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=12232.30665, E=2224.507685, F=5505.896763, G=5013.733625, H=6000.683822, I=14205.50049, J=8098.585255, K=5213.065706, L=5229.007802, M=8784.095424, N=2788.589504
[85] A="Government financial"
    B  =index(A85:ZX85,,match($A$3,$A$1:$ZX$1,0))   <- as written in B85  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D85:R85,"<>#DIV/0!")   <- as written in C85  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D49   <- as written in D85  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[86] A="Donated drugs" [note]
    B  =index(A86:ZX86,,match($A$3,$A$1:$ZX$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=75690.60303
    C  =sumif(D86:R86,"<>#DIV/0!")   <- as written in C86  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=75690.60303
    D:N  =D50   <- as written in D86  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=4360.974522, E=2594.791546, F=1529.091515, G=6865.068228, H=6971.641779, I=11442.76825, J=11508.46551, K=7408.008309, L=7430.662769, M=12482.60727, N=3096.523331
[88] A="How many additional units of value are created/lost from more/less money being spent on this intervention as a result of donation?"
[89] A="1) Government costs would replace philanthropic costs"
[90] A="Government staff"
    B  =index(A90:ZX90,,match($A$3,$A$1:$ZX$1,0))   <- as written in B90  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D90:R90,"<>#DIV/0!")   <- as written in C90  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D31/D11*D74   <- as written in D90  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[91] A="Government financial"
    B  =index(A91:ZX91,,match($A$3,$A$1:$ZX$1,0))   <- as written in B91  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1638.92015
    C  =sumif(D91:R91,"<>#DIV/0!")   <- as written in C91  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1638.92015
    D:N  =D31/D11*D75   <- as written in D91  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-195.8493774, E=-177.3341234, F=-19.84749649, G=-206.5308994, H=-113.3864817, I=-270.7515536, J=-177.8397921, K=-95.3963452, L=-156.290526, M=-176.8187304, N=-48.87482477
[92] A="Donated drugs"
    B  =index(A92:ZX92,,match($A$3,$A$1:$ZX$1,0))   <- as written in B92  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D92:R92,"<>#DIV/0!")   <- as written in C92  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D31/D11*D76   <- as written in D92  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[94] A="2) Government financial costs would stay the same"
[95] A="Government staff"
    B  =index(A95:ZX95,,match($A$3,$A$1:$ZX$1,0))   <- as written in B95  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1453.536672
    C  =sumif(D95:R95,"<>#DIV/0!")   <- as written in C95  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1453.536672
    D:N  =D31/D11*D79   <- as written in D95  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=99.07291996, E=151.973306, F=9.655262208, G=214.2257494, H=96.78533386, I=177.2146948, J=194.9384429, K=104.5683576, L=171.317293, M=193.8192097, N=39.96610239
[96] A="Government financial"
    B  =index(A96:ZX96,,match($A$3,$A$1:$ZX$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D96:R96,"<>#DIV/0!")   <- as written in C96  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D31/D11*D80   <- as written in D96  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[97] A="Donated drugs"
    B  =index(A97:ZX97,,match($A$3,$A$1:$ZX$1,0))   <- as written in B97  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1752.665417
    C  =sumif(D97:R97,"<>#DIV/0!")   <- as written in C97  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1752.665417
    D:N  =D31/D11*D81   <- as written in D97  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=35.32076917, E=177.2702572, F=2.681448664, G=293.3291825, H=112.445964, I=142.7494009, J=277.0165745, K=148.5964893, L=243.4498242, M=275.4260922, N=44.37941415
[99] A="3) Distributions would go unfunded"
[100] A="Government staff"
    B  =index(A100:ZX100,,match($A$3,$A$1:$ZX$1,0))   <- as written in B100  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1453.536672
    C  =sumif(D100:R100,"<>#DIV/0!")   <- as written in C100  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1453.536672
    D:N  =(D31/D11)*D84   <- as written in D100  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=99.07291996, E=151.973306, F=9.655262208, G=214.2257494, H=96.78533386, I=177.2146948, J=194.9384429, K=104.5683576, L=171.317293, M=193.8192097, N=39.96610239
[101] A="Government financial"
    B  =index(A101:ZX101,,match($A$3,$A$1:$ZX$1,0))   <- as written in B101  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D101:R101,"<>#DIV/0!")   <- as written in C101  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D31/D11*D85   <- as written in D101  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[102] A="Donated drugs"
    B  =index(A102:ZX102,,match($A$3,$A$1:$ZX$1,0))   <- as written in B102  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1752.665417
    C  =sumif(D102:R102,"<>#DIV/0!")   <- as written in C102  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1752.665417
    D:N  =D31/D11*D86   <- as written in D102  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=35.32076917, E=177.2702572, F=2.681448664, G=293.3291825, H=112.445964, I=142.7494009, J=277.0165745, K=148.5964893, L=243.4498242, M=275.4260922, N=44.37941415
[105] A="How many additional units of value are created/lost from more/less money being spent on their counterfactual use?"
[106] A="1) Government costs would replace philanthropic costs"
[107] A="Government staff"
    B  =index(A107:ZX107,,match($A$3,$A$1:$ZX$1,0))   <- as written in B107  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D107:R107,"<>#DIV/0!")   <- as written in C107  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D74*D58/100000   <- as written in D107  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[108] A="Government financial"
    B  =index(A108:ZX108,,match($A$3,$A$1:$ZX$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357.7681507
    C  =sumif(D108:R108,"<>#DIV/0!")   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=357.7681507
    D:N  =-D75*D59/100000   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=86.51218248, E=9.28668229, F=40.49220263, G=17.29323719, H=25.15093572, I=77.64785121, J=26.43274608, K=17.01477946, L=17.06681243, M=28.67016356, N=12.20055764
[109] A="Donated drugs"
    B  =index(A109:ZX109,,match($A$3,$A$1:$ZX$1,0))   <- as written in B109  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D109:R109,"<>#DIV/0!")   <- as written in C109  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D76*D60/100000   <- as written in D109  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[111] A="2) Government financial costs would stay the same"
[112] A="Government staff"
    B  =index(A112:ZX112,,match($A$3,$A$1:$ZX$1,0))   <- as written in B112  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-269.3850092
    C  =sumif(D112:R112,"<>#DIV/0!")   <- as written in C112  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-269.3850092
    D:N  =-D79*D58/100000   <- as written in D112  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-43.7632973, E=-7.958580007, F=-19.69834503, G=-17.93754207, H=-21.46853554, I=-50.82275639, J=-28.9741587, K=-18.65068877, L=-18.70772451, M=-31.42669575, N=-9.976685099
[113] A="Government financial"
    B  =index(A113:ZX113,,match($A$3,$A$1:$ZX$1,0))   <- as written in B113  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D113:R113,"<>#DIV/0!")   <- as written in C113  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D80*D59/100000   <- as written in D113  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[114] A="Donated drugs"
    B  =index(A114:ZX114,,match($A$3,$A$1:$ZX$1,0))   <- as written in B114  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-499.1136238
    C  =sumif(D114:R114,"<>#DIV/0!")   <- as written in C114  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-499.1136238
    D:N  =-D81*D60/100000   <- as written in D114  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-28.75682991, E=-17.11039098, F=-10.08302718, G=-45.2691476, H=-45.97190738, I=-75.45509351, J=-75.8883097, K=-48.84936471, L=-48.99875115, M=-82.31192647, N=-20.41887525
[115]
    B  =index(A115:ZX115,,match($A$3,$A$1:$ZX$1,0))   <- as written in B115  fmt #,##0
        values: B=
[116] A="3) Distributions would go unfunded"
[117] A="Government staff"
    B  =index(A117:ZX117,,match($A$3,$A$1:$ZX$1,0))   <- as written in B117  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-269.3850092
    C  =sumif(D117:R117,"<>#DIV/0!")   <- as written in C117  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-269.3850092
    D:N  =-D84*D58/100000   <- as written in D117  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-43.7632973, E=-7.958580007, F=-19.69834503, G=-17.93754207, H=-21.46853554, I=-50.82275639, J=-28.9741587, K=-18.65068877, L=-18.70772451, M=-31.42669575, N=-9.976685099
[118] A="Government financial"
    B  =index(A118:ZX118,,match($A$3,$A$1:$ZX$1,0))   <- as written in B118  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D118:R118,"<>#DIV/0!")   <- as written in C118  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D85*D59/100000   <- as written in D118  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[119] A="Donated drugs"
    B  =index(A119:ZX119,,match($A$3,$A$1:$ZX$1,0))   <- as written in B119  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-499.1136238
    C  =sumif(D119:R119,"<>#DIV/0!")   <- as written in C119  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-499.1136238
    D:N  =-D86*D60/100000   <- as written in D119  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-28.75682991, E=-17.11039098, F=-10.08302718, G=-45.2691476, H=-45.97190738, I=-75.45509351, J=-75.8883097, K=-48.84936471, L=-48.99875115, M=-82.31192647, N=-20.41887525
[122] A="How many additional units of value are created/lost from leverage and funging of this donation?"
[123] A="1) Government costs would replace philanthropic costs"
    B  =index(A123:ZX123,,match($A$3,$A$1:$ZX$1,0))   <- as written in B123  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1281.152
    C  =sumif(D123:R123,"<>#DIV/0!")   <- as written in C123  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1281.152
    D:N  =sum(D107:D109)+sum(D90:D92)   <- as written in D123  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-109.3371949, E=-168.0474412, F=20.64470614, G=-189.2376622, H=-88.23554593, I=-193.1037024, J=-151.4070461, K=-78.38156574, L=-139.2237136, M=-148.1485668, N=-36.67426713
[124] A="2) Government financial costs would stay the same"
    B  =index(A124:ZX124,,match($A$3,$A$1:$ZX$1,0))   <- as written in B124  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2437.703456
    C  =sumif(D124:R124,"<>#DIV/0!")   <- as written in C124  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2437.703456
    D:N  =sum(D112:D114)+sum(D95:D97)   <- as written in D124  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=61.87356192, E=304.1745923, F=-17.44466133, G=444.3482423, H=141.790855, I=193.6862457, J=367.092549, K=185.6647934, L=347.0606415, M=355.5066797, N=53.9499562
[125] A="3) Distributions would go unfunded"
    B  =index(A125:ZX125,,match($A$3,$A$1:$ZX$1,0))   <- as written in B125  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2437.703456
    C  =sumif(D125:R125,"<>#DIV/0!")   <- as written in C125  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2437.703456
    D:N  =sum(D117:D119)+sum(D100:D102)   <- as written in D125  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=61.87356192, E=304.1745923, F=-17.44466133, G=444.3482423, H=141.790855, I=193.6862457, J=367.092549, K=185.6647934, L=347.0606415, M=355.5066797, N=53.9499562
[127] A="How many units of value are created by this donation?"
[128] A="1) Government costs would replace philanthropic costs"
    B  =index(A128:ZX128,,match($A$3,$A$1:$ZX$1,0))   <- as written in B128  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357.7681507
    C  =sumif(D128:R128,"<>#DIV/0!")   <- as written in C128  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=357.7681507
    D:N  =D31+D123   <- as written in D128  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=86.51218248, E=9.28668229, F=40.49220263, G=17.29323719, H=25.15093572, I=77.64785121, J=26.43274608, K=17.01477946, L=17.06681243, M=28.67016356, N=12.20055764
[129] A="2) Government financial costs would stay the same"
    B  =index(A129:ZX129,,match($A$3,$A$1:$ZX$1,0))   <- as written in B129  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4076.623606
    C  =sumif(D129:R129,"<>#DIV/0!")   <- as written in C129  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4076.623606
    D:N  =D31+D124   <- as written in D129  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=257.7229393, E=481.5087157, F=2.402835156, G=650.8791416, H=255.1773366, I=464.4377994, J=544.9323411, K=281.0611386, L=503.3511675, M=532.32541, N=102.824781
[130] A="3) Distributions would go unfunded"
    B  =index(A130:ZX130,,match($A$3,$A$1:$ZX$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4076.623606
    C  =sumif(D130:R130,"<>#DIV/0!")   <- as written in C130  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4076.623606
    D:N  =D31+D125   <- as written in D130  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=257.7229393, E=481.5087157, F=2.402835156, G=650.8791416, H=255.1773366, I=464.4377994, J=544.9323411, K=281.0611386, L=503.3511675, M=532.32541, N=102.824781
[131] A="Overall"
    B  =index(A131:N131,,match($A$3,$A$1:$N$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3332.852515
    C  =SUM(D131:N131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3332.852515
    D:N  =SUMPRODUCT(D128:D130,D63:D65)   <- as written in D131  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=223.4807879, E=387.064309, F=10.02070865, G=524.1619607, H=209.1720564, I=387.0798097, J=441.2324221, K=228.2518668, L=406.0942965, M=431.5943607, N=84.6999363
[133] A="Total additional expected value from leverage / funging — SS"
    B  =index(A133:ZX133,,match($A$3,$A$1:$ZX$1,0))   <- as written in B133  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.033566134
    C:N  =C131/C31-1   <- as written in C133  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.033566134, D=0.1410850058, E=1.182683747, F=-0.4951147286, G=1.537934819, H=0.8447706762, I=0.42964945, J=1.481066902, K=1.392668884, L=1.598329578, M=1.440885985, N=0.7329972374
[135] A="Results after leverage / funging"
[137] A="Total units of value generated with hypothetical donation ($100,000), after accounting for leverage and funging"
    B  =index(A137:ZX137,,match($A$3,$A$1:$ZX$1,0))   <- as written in B137  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3332.852515
    C:N  =C31*(1+C$133)   <- as written in C137  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3332.852515, D=223.4807879, E=387.064309, F=10.02070865, G=524.1619607, H=209.1720564, I=387.0798097, J=441.2324221, K=228.2518668, L=406.0942965, M=431.5943607, N=84.6999363
[138] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging"
    B  =index(A138:ZX138,,match($A$3,$A$1:$ZX$1,0))   <- as written in B138  (pattern 1 of 2 in this row)  fmt 0
        values: B=3332.852515
    C:N  =C137*$C11/C11   <- as written in C138  (pattern 2 of 2 in this row)  fmt 0
        values: C=3332.852515, D=924.1971007, E=14911.59897, F=88.53779666, G=10844.03419, H=2975.439985, I=1783.49852, J=5972.0964, K=4799.43031, L=8512.872927, M=5385.763355, N=2483.733979
[139] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF" [note]
    B  =index(A139:ZX139,,match($A$3,$A$1:$ZX$1,0))   <- as written in B139  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3000.432799
    C:N  =if(C11<>0,C11/C137*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0")   <- as written in C139  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3000.432799, D=10820.20274, E=670.6188936, F=112946.1132, G=922.1660338, H=3360.847488, I=5606.957275, J=1674.453882, K=2083.580624, L=1174.691562, M=1856.747009, N=4026.196076
[141] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging" [note]
    B  =index(C141:F141,,match($A$3,$C$1:$F$1,0))   <- as written in B141  (pattern 1 of 13 in this row)  fmt #,##0.0
        values: B=9.687831433
    C  =C138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in C141  (pattern 2 of 13 in this row)  fmt #,##0.0
        values: C=9.687831433
    D  =D138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in D141  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: D=2.686427222
    E  =E138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in E141  (pattern 4 of 13 in this row)  fmt #,##0.0
        values: E=43.34456941
    F  =F138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in F141  (pattern 5 of 13 in this row)  fmt #,##0.0
        values: F=0.2573588977
    G  =G138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in G141  (pattern 6 of 13 in this row)  fmt #,##0.0
        values: G=31.52109937
    H  =H138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in H141  (pattern 7 of 13 in this row)  fmt #,##0.0
        values: H=8.64891587
    I  =I138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in I141  (pattern 8 of 13 in this row)  fmt #,##0.0
        values: I=5.184217706
    J  =J138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in J141  (pattern 9 of 13 in this row)  fmt #,##0.0
        values: J=17.359503
    K  =K138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in K141  (pattern 10 of 13 in this row)  fmt #,##0.0
        values: K=13.95083389
    L  =L138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in L141  (pattern 11 of 13 in this row)  fmt #,##0.0
        values: L=24.74495273
    M  =M138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in M141  (pattern 12 of 13 in this row)  fmt #,##0.0
        values: M=15.65516844
    N  =N138/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in N141  (pattern 13 of 13 in this row)  fmt #,##0.0
        values: N=7.219640233
[143] A="Downside adjusments — Sightsavers" [note]
[145] A="Risk of wastage"
[146] A="Double treatment"
    B  =index(C146:X146,,match($A$3,$C$1:$X$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C146   <- as written in D146  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[147] A="Ineffective goods"
    B  =index(C147:X147,,match($A$3,$C$1:$X$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C147   <- as written in D147  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[148] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C148:X148,,match($A$3,$C$1:$X$1,0))   <- as written in B148  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C148   <- as written in D148  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[149] A="Total adjustment for risk of wastage"
    B  =index(C149:X149,,match($A$3,$C$1:$X$1,0))   <- as written in B149  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:N  =SUM(C146:C148)   <- as written in C149  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[151] A="Quality of monitoring and evaluation"
    B  =index(C151:X151,,match($A$3,$C$1:$X$1,0))   <- as written in B151  fmt 0%
        values: B=
[152] A="Misappropriation without monitoring results"
    B  =index(C152:X152,,match($A$3,$C$1:$X$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:N  =$C152   <- as written in D152  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1
[153] A="False monitoring results"
    B  =index(C153:X153,,match($A$3,$C$1:$X$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:N  =$C153   <- as written in D153  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05
[154] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C154:X154,,match($A$3,$C$1:$X$1,0))   <- as written in B154  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15
    C:N  =sum(C151:C153)   <- as written in C154  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15
[156] A="Confidence in funds being used for intended purpose"
[157] A="Change of priorities"
    B  =index(C157:X157,,match($A$3,$C$1:$X$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:N  =$C157   <- as written in D157  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02
[158] A="Non-funding bottlenecks"
    B  =index(C158:X158,,match($A$3,$C$1:$X$1,0))   <- as written in B158  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C158   <- as written in D158  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[159] A="Within-org fungibility"
    B  =index(C159:X159,,match($A$3,$C$1:$X$1,0))   <- as written in B159  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:N  =$C159   <- as written in D159  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05
[160] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C160:X160,,match($A$3,$C$1:$X$1,0))   <- as written in B160  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07
    C:N  =sum(C157:C159)   <- as written in C160  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07, M=0.07, N=0.07
[162] A="Total downside adjustment factor"
    B  =index(C162:X162,,match($A$3,$C$1:$X$1,0))   <- as written in B162  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.78
    C:N  =1-sum(C149,C154,C160)   <- as written in C162  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.78, D=0.78, E=0.78, F=0.78, G=0.78, H=0.78, I=0.78, J=0.78, K=0.78, L=0.78, M=0.78, N=0.78
[164] A="Inclusion/exclusion — Deworming"
[165] A="Included effects"
[166]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A166; the stored result is all the export keeps
        values: A=Developmental effects
[168] A="Adjustments for excluded effects"
[169]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A169; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C169:W169,,match($A$3,$C$1:$W$1,0))   <- as written in B169  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A169),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A169)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C169  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:N  =$C169   <- as written in D169  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008
[170] A="HIV reduction"
    B  =index(C170:W170,,match($A$3,$C$1:$W$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A170),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A170)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C170  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:N  =$C170   <- as written in D170  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06
[171] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(C171:W171,,match($A$3,$C$1:$W$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A171),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A171)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C171  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:N  =$C171   <- as written in D171  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025
[172] A="Averted mortality"
    B  =index(C172:W172,,match($A$3,$C$1:$W$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A172),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A172)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C172  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:N  =$C172   <- as written in D172  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035
[173] A="Short-term anemia effects"
    B  =index(C173:W173,,match($A$3,$C$1:$W$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A173),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A173)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C173  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:N  =$C173   <- as written in D173  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09
[174] A="Investment of income increases"
    B  =index(C174:W174,,match($A$3,$C$1:$W$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A174),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A174)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C174  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:N  =$C174   <- as written in D174  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1
[175] A="Non-income long-run benefits of deworming"
    B  =index(C175:W175,,match($A$3,$C$1:$W$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A175),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A175)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C175  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:N  =$C175   <- as written in D175  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04
[176] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B  =index(C176:W176,,match($A$3,$C$1:$W$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A176),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A176)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C176  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14
    D:N  =$C176   <- as written in D176  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14
[177] A="Drug resistance"
    B  =index(C177:W177,,match($A$3,$C$1:$W$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A177),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A177)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C177  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:N  =$C177   <- as written in D177  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04
[178] A="Unprogrammed deworming"
    B  =index(C178:W178,,match($A$3,$C$1:$W$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A178),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A178)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C178  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.14
    D:N  =$C178   <- as written in D178  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14
[179] A="Marginal funding goes to lower priority areas"
    B  =index(C179:W179,,match($A$3,$C$1:$W$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A179),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A179)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C179  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:N  =$C179   <- as written in D179  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025
[180] A="General equilibrium effects"
    B  =index(C180:W180,,match($A$3,$C$1:$W$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A180),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A180)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C180  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.03
    D:N  =$C180   <- as written in D180  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03
[181]
    B  =index(C181:W181,,match($A$3,$C$1:$W$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A181),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A181)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C181  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:N  =$C181   <- as written in D181  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=
[182] A="Total adjustment factor for excluded effects"
    B  =index(C182:W182,,match($A$3,$C$1:$W$1,0))   <- as written in B182  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:N  =1+sum(C168:C181)   <- as written in C182  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213
[183] A="Checksum"
    B  =index(C183:W183,,match($A$3,$C$1:$W$1,0))   <- as written in B183  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:N  =if(C182=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C183  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK, M=OK, N=OK
[185] A="Cost-effectiveness after all adjustments"
[186] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C186:W186,,match($A$3,$C$1:$W$1,0))   <- as written in B186  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3153.345079
    C:N  =C138*(C162)*C182   <- as written in C186  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3153.345079, D=874.4198449, E=14108.46025, F=83.76915093, G=10259.97451, H=2815.182787, I=1687.439289, J=5650.439288, K=4540.932994, L=8054.369591, M=5095.686141, N=2349.960067
[188] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C188:W188,,match($A$3,$C$1:$W$1,0))   <- as written in B188  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=9.166044832
    C:N  =C186/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C188  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=9.166044832, D=2.541736252, E=41.0100309, F=0.2434975475, G=29.82337295, H=8.183085262, I=4.90499574, J=16.42452017, K=13.19944198, L=23.41218957, M=14.81198107, N=6.830790411
```
