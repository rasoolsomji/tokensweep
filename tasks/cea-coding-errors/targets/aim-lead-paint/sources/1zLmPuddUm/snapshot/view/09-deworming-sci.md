# Deworming - SCI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - SCI" | B="Active" | C="Overall" | D="Ethiopia" | E="Malawi" | F="Mozambique" | G="DRC" | H="Madagascar" | I="Tanzania" | J="Cote d'Ivoire" | K="Zambia" | L="Liberia"
[2] A=""Active" column pulls data from:" [note]
[3]
    A  =Results!C11   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:L7,,match($A$3,$A$1:$L$1,0))   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:L7)   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:L  =D18*D20/sumproduct($D$18:$L$18,$D$20:$L$20)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2193359407, E=0.1891314733, F=0.154376165, G=0.1879950678, H=0.06071489496, I=0.06937808361, J=0.07217029541, K=0.03932822386, L=0.007569855434
[9] A="Number of children dewormed per year with hypothetical donation (SCI)"
[11] A="Arbitrary donation size" [note]
    B  =index(A11:L11,,match($A$3,$A$1:$L$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:L  =$C$11*D7   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=21933.59407, E=18913.14733, F=15437.6165, G=18799.50678, H=6071.489496, I=6937.808361, J=7217.029541, K=3932.822386, L=756.9855434
[12] A="Proportion of deworming going to children — SCI" [note]
    B  =index(A12:L12,,match($A$3,$A$1:$L$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8511219285
    C  =sumproduct(D12:L12,D20:L20)   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8511219285
    D:L  entered values: D=0.7284988187, E=0.6535351615, F=1, G=0.9373111284, H=1, I=0.9081686885, J=1, K=0.9130891972, L=0.7058896864  fmt 0%
[13] A="Worm intensity adjustment — SCI" [note]
    B  =index(A13:L13,,match($A$3,$A$1:$L$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.08803557653
    C  =sumproduct(D13:L13,D20:L20)   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.08803557653
    D:L  entered values: D=0.052, E=0.026, F=0.049, G=0.188, H=0.095, I=0.138, J=0.142, K=0.065, L=0.087  fmt 0.0%
[14] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A14:L14,,match($A$3,$A$1:$L$1,0))   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1491343933
    C  ='Deworming - DtW'!C26   <- as written in C14  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1491343933
    D:L  =$C$14   <- as written in D14  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1491343933, E=0.1491343933, F=0.1491343933, G=0.1491343933, H=0.1491343933, I=0.1491343933, J=0.1491343933, K=0.1491343933, L=0.1491343933
[15] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — SCI"
    B  =index(A15:L15,,match($A$3,$A$1:$L$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=0.0111744924
    C  =C14*B12*C13   <- as written in C15  (pattern 2 of 3 in this row)  fmt #,##0.00000
        values: C=0.0111744924
    D:L  =D14*D12*D13   <- as written in D15  (pattern 3 of 3 in this row)  fmt #,##0.00000
        values: D=0.005649499927, E=0.002534078815, F=0.007307585273, G=0.02627964138, H=0.01416776737, I=0.01869060772, J=0.02117708385, K=0.008851245225, L=0.009158701421
[16] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A16:L16,,match($A$3,$A$1:$L$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZG$33,match($A16,'Moral weights'!$A$1:$A$33,0),match('Deworming - DtW'!B$1,'Moral weights'!$A$1:$ZG$1,0))   <- as written in C16  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:L  =$C$16   <- as written in D16  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041
[17] A="Units of value from each year of deworming — SCI"
    B  =index(A17:L17,,match($A$3,$A$1:$L$1,0))   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.01612138477
    C  =(C15*$C$16)   <- as written in C17  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.01612138477
    D:L  =(D15*D16)   <- as written in D17  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.008150505528, E=0.00365590294, F=0.01054261703, G=0.03791350829, H=0.02043976772, I=0.02696484707, J=0.03055207385, K=0.01276964759, L=0.01321321312
[18] A="Cost per person dewormed (per year) — SCI" [note]
    B  =index(A18:L18,,match($A$3,$A$1:$L$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.98861
    C  entered values: C=0.98861  fmt "$"#,##0.00
    D:L  =$C$18   <- as written in D18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=0.98861, E=0.98861, F=0.98861, G=0.98861, H=0.98861, I=0.98861, J=0.98861, K=0.98861, L=0.98861
[19] A="Total number of children dewormed (per year) with hypothetical donation ($100,000) — SCI"
    B  =index(A19:L19,,match($A$3,$A$1:$L$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=101152.1227
    C  =sum(D19:L19)   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=101152.1227
    D:L  =D11/D18   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=22186.29598, E=19131.04999, F=15615.47678, G=19016.10016, H=6141.440503, I=7017.740424, J=7300.178574, K=3978.133324, L=765.7069455
[20] A="Percentage of children dewormed (per year) in each country" [note]
    B  =index(A20:L20,,match($A$3,$A$1:$L$1,0))   <- as written in B20  (pattern 1 of 11 in this row)  fmt 0%
        values: B=1
    C  =sum(D20:L20)   <- as written in C20  (pattern 2 of 11 in this row)  fmt 0%
        values: C=1
    D  =15.7635385452849%*100/71.8693821833439   <- as written in D20  (pattern 3 of 11 in this row)  fmt 0%
        values: D=0.2193359407
    E  =13.5927621383359%*100/71.8693821833439   <- as written in E20  (pattern 4 of 11 in this row)  fmt 0%
        values: E=0.1891314733
    F  =11.0949196019869%*100/71.8693821833439   <- as written in F20  (pattern 5 of 11 in this row)  fmt 0%
        values: F=0.154376165
    G  =13.5110893748189%*100/71.8693821833439   <- as written in G20  (pattern 6 of 11 in this row)  fmt 0%
        values: G=0.1879950678
    H  =4.36354198999784%*100/71.8693821833439   <- as written in H20  (pattern 7 of 11 in this row)  fmt 0%
        values: H=0.06071489496
    I  =4.98616000605503%*100/71.8693821833439   <- as written in I20  (pattern 8 of 11 in this row)  fmt 0%
        values: I=0.06937808361
    J  =5.18683454276367%*100/71.8693821833439   <- as written in J20  (pattern 9 of 11 in this row)  fmt 0%
        values: J=0.07217029541
    K  =2.82649515085857%*100/71.8693821833439   <- as written in K20  (pattern 10 of 11 in this row)  fmt 0%
        values: K=0.03932822386
    L  =0.54404083324221%*100/71.8693821833439   <- as written in L20  (pattern 11 of 11 in this row)  fmt 0%
        values: L=0.007569855434
[23] A="Intuition check"
[25] A="Aggregate adjustment to Miguel and Kremer development effect — SCI"
    B  =index(A25:L25,,match($A$3,$A$1:$L$1,0))   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.006695105595
    C:L  =product('Deworming - DtW'!C11:C13,C13)   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.006695105595, D=0.0039546, E=0.0019773, F=0.00372645, G=0.0142974, H=0.00722475, I=0.0104949, J=0.0107991, K=0.00494325, L=0.00661635
[27] A="Results before leverage / funging"
[29]
    A,C:L  =A15   <- as written in A29  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, C=0.0111744924, D=0.005649499927, E=0.002534078815, F=0.007307585273, G=0.02627964138, H=0.01416776737, I=0.01869060772, J=0.02117708385, K=0.008851245225, L=0.009158701421
    B  =index(A29:L29,,match($A$3,$A$1:$L$1,0))   <- as written in B29  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.0111744924
[30]
    A,C:L  =A16   <- as written in A30  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041
    B  =index(A30:L30,,match($A$3,$A$1:$L$1,0))   <- as written in B30  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[31]
    A,C:L  =A19   <- as written in A31  (pattern 1 of 2 in this row)
        values: A=Total number of children dewormed (per y…, C=101152.1227, D=22186.29598, E=19131.04999, F=15615.47678, G=19016.10016, H=6141.440503, I=7017.740424, J=7300.178574, K=3978.133324, L=765.7069455
    B  =index(A31:L31,,match($A$3,$A$1:$L$1,0))   <- as written in B31  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=101152.1227
[32] A="Total units of value generated with hypothetical donation ($100,000), before accounting for leverage and funging"
    B  =index(A32:L32,,match($A$3,$A$1:$L$1,0))   <- as written in B32  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1735.080172
    C  =sum(D32:L32)   <- as written in C32  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1735.080172
    D:L  =product(D29:D31)   <- as written in D32  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=180.829528, E=69.94126191, F=164.6279915, G=720.9670711, H=125.5296173, I=189.2322973, J=223.0355949, K=50.79936062, L=10.11744906
[33] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, before accounting for leverage/funging"
    B  =index(A33:L33,,match($A$3,$A$1:$L$1,0))   <- as written in B33  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1735.080172
    C:L  =$C11/C11*C32   <- as written in C33  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1735.080172, D=824.440935, E=369.8023427, F=1066.408092, G=3835.031842, H=2067.525892, I=2727.551519, J=3090.407122, K=1291.67696, L=1336.544555
[35] A="Cost-effectiveness in multiples of cash, before accounting for leverage/funging"
    B  =index(C35:AA35,,match($A$3,$C$1:$AA$1,0))   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.043476767
    C:L  =C33/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C35  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=5.043476767, D=2.39645912, E=1.074929882, F=3.099801681, G=11.14755059, H=6.009819586, I=7.928361432, J=8.98309875, K=3.754606181, L=3.885025902
[37] A="Leverage/Funging adjustment" [note]
[39] A="Cost per treatment breakdown:" [note]
[40] A="Philanthropic actors"
    B  =index(A40:L40,,match($A$3,$A$1:$L$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.32258
    C  =sumproduct(D40:T40,D7:T7)   <- as written in C40  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.32258
    D:L  entered values: D=0.32258, E=0.32258, F=0.32258, G=0.32258, H=0.32258, I=0.32258, J=0.32258, K=0.32258, L=0.32258  fmt "$"#,##0.00
[41] A="Government staff time"
    B  =index(A41:L41,,match($A$3,$A$1:$L$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.29658
    C  =sumproduct(D41:T41,D7:T7)   <- as written in C41  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.29658
    D:L  entered values: D=0.29658, E=0.29658, F=0.29658, G=0.29658, H=0.29658, I=0.29658, J=0.29658, K=0.29658, L=0.29658  fmt "$"#,##0.00
[42] A="Government financial costs"
    B  =index(A42:L42,,match($A$3,$A$1:$L$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0
    C  =sumproduct(D42:T42,D7:T7)   <- as written in C42  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0.00
[43] A="Donated drug costs"
    B  =index(A43:L43,,match($A$3,$A$1:$L$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.36945
    C  =sumproduct(D43:T43,D7:T7)   <- as written in C43  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.36945
    D:L  entered values: D=0.36945, E=0.36945, F=0.36945, G=0.36945, H=0.36945, I=0.36945, J=0.36945, K=0.36945, L=0.36945  fmt "$"#,##0.00
[44] A="Total costs"
    B  =index(A44:L44,,match($A$3,$A$1:$L$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.98861
    C:L  =sum(C40:C43)   <- as written in C44  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.98861, D=0.98861, E=0.98861, F=0.98861, G=0.98861, H=0.98861, I=0.98861, J=0.98861, K=0.98861, L=0.98861
[45] A="CHECKSUM"
    B  =index(A45:L45,,match($A$3,$A$1:$L$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0
    C:L  =(C44-C18)/C44   <- as written in C45  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[47] A="Total expenditure attributable to different actors:"
[48] A="Philanthropic actors"
    B  =index(A48:L48,,match($A$3,$A$1:$L$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:L  =C11   <- as written in C48  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=21933.59407, E=18913.14733, F=15437.6165, G=18799.50678, H=6071.489496, I=6937.808361, J=7217.029541, K=3932.822386, L=756.9855434
[49] A="Government staff time"
    B  =index(A49:L49,,match($A$3,$A$1:$L$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=91939.98388
    C:L  =(C41/C40)*C48   <- as written in C49  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=91939.98388, D=20165.74285, E=17388.74461, F=14193.34212, G=17284.2635, H=5582.126464, I=6378.619889, J=6635.335796, K=3615.836267, L=695.9723866
[50] A="Government financial costs"
    B  =index(A50:L50,,match($A$3,$A$1:$L$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C:L  =(C42/C40)*C48   <- as written in C50  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[51] A="Donated drug costs"
    B  =index(A51:L51,,match($A$3,$A$1:$L$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=114529.7291
    C:L  =(C43/C40)*C48   <- as written in C51  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=114529.7291, D=25120.48586, E=21661.1764, F=17680.66035, G=21531.02418, H=6953.660469, I=7945.853118, J=8265.644379, K=4504.250823, L=866.9734918
[52] A="Total expenditure"
    B  =index(A52:L52,,match($A$3,$A$1:$L$1,0))   <- as written in B52  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=306469.7129
    C:L  =sum(C48:C51)   <- as written in C52  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=306469.7129, D=67219.82277, E=57963.06833, F=47311.61897, G=57614.79446, H=18607.27643, I=21262.28137, J=22118.00972, K=12052.90948, L=2319.931422
[54] A="Upstream / downstream expenditure"
[55] A="Expenditure causally upstream of our donation" [note]
    B  =index(A55:L55,,match($A$3,$A$1:$L$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:L  =C48+C50   <- as written in C55  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=21933.59407, E=18913.14733, F=15437.6165, G=18799.50678, H=6071.489496, I=6937.808361, J=7217.029541, K=3932.822386, L=756.9855434
[56] A="Expenditure causally downstream of our donation" [note]
    B  =index(A56:L56,,match($A$3,$A$1:$L$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=206469.7129
    C:L  =C49+C51   <- as written in C56  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=206469.7129, D=45286.2287, E=39049.921, F=31874.00247, G=38815.28768, H=12535.78693, I=14324.47301, J=14900.98018, K=8120.08709, L=1562.945878
[58] A="Counterfactual value of spending from non-philanthropic actors (units of value per $100,000)"
[59] A="Government staff time"
    B  =index(A59:L59,,match($A$3,$A$1:$L$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0
        values: B=357.7681507
    C:L  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0
        values: C=357.7681507, D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507, I=357.7681507, J=357.7681507, K=357.7681507, L=357.7681507
[60] A="Government financial costs"
    B  =index(A60:L60,,match($A$3,$A$1:$L$1,0))   <- as written in B60  (pattern 1 of 2 in this row)  fmt 0
        values: B=357.7681507
    C:L  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in C60  (pattern 2 of 2 in this row)  fmt 0
        values: C=357.7681507, D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507, I=357.7681507, J=357.7681507, K=357.7681507, L=357.7681507
[61] A="Donated drug costs"
    B  =index(A61:L61,,match($A$3,$A$1:$L$1,0))   <- as written in B61  (pattern 1 of 2 in this row)  fmt 0
        values: B=659.4129308
    C:L  =100000/'Counterfactual non-philanthropi'!$D$34*'Moral weights'!$B$6   <- as written in C61  (pattern 2 of 2 in this row)  fmt 0
        values: C=659.4129308, D=659.4129308, E=659.4129308, F=659.4129308, G=659.4129308, H=659.4129308, I=659.4129308, J=659.4129308, K=659.4129308, L=659.4129308
[63] A="Probability of scenarios in absence of philanthropic funding" [note]
[64] A="1) Government costs would replace philanthropic costs" [note]
    B  =index(A64:L64,,match($A$3,$A$1:$L$1,0))   <- as written in B64  fmt 0%
        values: B=0.2
    C:L  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2  fmt 0%
[65] A="2) Government financial costs would stay the same" [note]
    B  =index(A65:L65,,match($A$3,$A$1:$L$1,0))   <- as written in B65  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[66] A="3) Distributions would go unfunded" [note]
    B  =index(A66:L66,,match($A$3,$A$1:$L$1,0))   <- as written in B66  fmt 0%
        values: B=0.8
    C:L  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8  fmt 0%
[68] A="What fraction of the program would still happen?"
[69] A="1) Government costs would replace philanthropic costs"
    B  =index(A69:L69,,match($A$3,$A$1:$L$1,0))   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:L  =1   <- as written in C69  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[70] A="2) Government financial costs would stay the same"
    B  =index(A70:L70,,match($A$3,$A$1:$L$1,0))   <- as written in B70  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =C50/C55   <- as written in C70  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[71] A="3) Distributions would go unfunded"
    B  =index(A71:L71,,match($A$3,$A$1:$L$1,0))   <- as written in B71  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[73] A="How many extra $ are spent on this intervention by non-philanthropic actors as a result of donation?"
[74] A="1) Government costs would replace philanthropic costs"
[75] A="Government staff"
    B  =index(A75:L75,,match($A$3,$A$1:$L$1,0))   <- as written in B75  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D75:T75,"<>#DIV/0!")   <- as written in C75  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt #,##0
[76] A="Government financial"
    B  =index(A76:L76,,match($A$3,$A$1:$L$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-100000
    C  =sumif(D76:T76,"<>#DIV/0!")   <- as written in C76  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-100000
    D:L  =-D48   <- as written in D76  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-21933.59407, E=-18913.14733, F=-15437.6165, G=-18799.50678, H=-6071.489496, I=-6937.808361, J=-7217.029541, K=-3932.822386, L=-756.9855434
[77] A="Donated drugs"
    B  =index(A77:L77,,match($A$3,$A$1:$L$1,0))   <- as written in B77  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D77:T77,"<>#DIV/0!")   <- as written in C77  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt #,##0
[79] A="2) Government financial costs would stay the same"
[80] A="Government staff" [note]
    B  =index(A80:L80,,match($A$3,$A$1:$L$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=91939.98388
    C  =sumif(D80:T80,"<>#DIV/0!")   <- as written in C80  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=91939.98388
    D:L  =D49-D70*D49   <- as written in D80  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=20165.74285, E=17388.74461, F=14193.34212, G=17284.2635, H=5582.126464, I=6378.619889, J=6635.335796, K=3615.836267, L=695.9723866
[81] A="Government financial"
    B  =index(A81:L81,,match($A$3,$A$1:$L$1,0))   <- as written in B81  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D81:T81,"<>#DIV/0!")   <- as written in C81  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt #,##0
[82] A="Donated drugs" [note]
    B  =index(A82:L82,,match($A$3,$A$1:$L$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=114529.7291
    C  =sumif(D82:T82,"<>#DIV/0!")   <- as written in C82  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=114529.7291
    D:L  =D51-D51*D70   <- as written in D82  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=25120.48586, E=21661.1764, F=17680.66035, G=21531.02418, H=6953.660469, I=7945.853118, J=8265.644379, K=4504.250823, L=866.9734918
[84] A="3) Distributions would go unfunded"
[85] A="Government staff" [note]
    B  =index(A85:L85,,match($A$3,$A$1:$L$1,0))   <- as written in B85  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=91939.98388
    C  =sumif(D85:T85,"<>#DIV/0!")   <- as written in C85  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=91939.98388
    D:L  =D49   <- as written in D85  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=20165.74285, E=17388.74461, F=14193.34212, G=17284.2635, H=5582.126464, I=6378.619889, J=6635.335796, K=3615.836267, L=695.9723866
[86] A="Government financial"
    B  =index(A86:L86,,match($A$3,$A$1:$L$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D86:T86,"<>#DIV/0!")   <- as written in C86  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D50   <- as written in D86  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[87] A="Donated drugs" [note]
    B  =index(A87:L87,,match($A$3,$A$1:$L$1,0))   <- as written in B87  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=114529.7291
    C  =sumif(D87:T87,"<>#DIV/0!")   <- as written in C87  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=114529.7291
    D:L  =D51   <- as written in D87  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=25120.48586, E=21661.1764, F=17680.66035, G=21531.02418, H=6953.660469, I=7945.853118, J=8265.644379, K=4504.250823, L=866.9734918
[89] A="How many additional units of value are created/lost from more/less money being spent on this intervention as a result of donation?"
[90] A="1) Government costs would replace philanthropic costs"
[91] A="Government staff"
    B  =index(A91:L91,,match($A$3,$A$1:$L$1,0))   <- as written in B91  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D91:T91,"<>#DIV/0!")   <- as written in C91  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D32/D11*D75   <- as written in D91  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[92] A="Government financial"
    B  =index(A92:L92,,match($A$3,$A$1:$L$1,0))   <- as written in B92  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1735.080172
    C  =sumif(D92:T92,"<>#DIV/0!")   <- as written in C92  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1735.080172
    D:L  =D32/D11*D76   <- as written in D92  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-180.829528, E=-69.94126191, F=-164.6279915, G=-720.9670711, H=-125.5296173, I=-189.2322973, J=-223.0355949, K=-50.79936062, L=-10.11744906
[93] A="Donated drugs"
    B  =index(A93:L93,,match($A$3,$A$1:$L$1,0))   <- as written in B93  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D93:T93,"<>#DIV/0!")   <- as written in C93  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D32/D11*D77   <- as written in D93  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[95] A="2) Government financial costs would stay the same"
[96] A="Government staff"
    B  =index(A96:L96,,match($A$3,$A$1:$L$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1595.23243
    C  =sumif(D96:T96,"<>#DIV/0!")   <- as written in C96  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1595.23243
    D:L  =D32/D11*D80   <- as written in D96  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=166.2546389, E=64.30398492, F=151.3589488, G=662.8570089, H=115.4119099, I=173.9801437, J=205.05889, K=46.70492397, L=9.301981034
[97] A="Government financial"
    B  =index(A97:L97,,match($A$3,$A$1:$L$1,0))   <- as written in B97  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D97:T97,"<>#DIV/0!")   <- as written in C97  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D32/D11*D81   <- as written in D97  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[98] A="Donated drugs"
    B  =index(A98:L98,,match($A$3,$A$1:$L$1,0))   <- as written in B98  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1987.18262
    C  =sumif(D98:T98,"<>#DIV/0!")   <- as written in C98  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1987.18262
    D:L  =D32/D11*D82   <- as written in D98  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=207.1035685, E=80.10353776, F=188.5479926, G=825.7216331, H=143.7687306, I=216.7272374, J=255.4420626, K=58.18037009, L=11.587487
[100] A="3) Distributions would go unfunded"
[101] A="Government staff"
    B  =index(A101:L101,,match($A$3,$A$1:$L$1,0))   <- as written in B101  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1595.23243
    C  =sumif(D101:T101,"<>#DIV/0!")   <- as written in C101  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1595.23243
    D:L  =(D32/D11)*D85   <- as written in D101  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=166.2546389, E=64.30398492, F=151.3589488, G=662.8570089, H=115.4119099, I=173.9801437, J=205.05889, K=46.70492397, L=9.301981034
[102] A="Government financial"
    B  =index(A102:L102,,match($A$3,$A$1:$L$1,0))   <- as written in B102  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D102:T102,"<>#DIV/0!")   <- as written in C102  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D32/D11*D86   <- as written in D102  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[103] A="Donated drugs"
    B  =index(A103:L103,,match($A$3,$A$1:$L$1,0))   <- as written in B103  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1987.18262
    C  =sumif(D103:T103,"<>#DIV/0!")   <- as written in C103  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1987.18262
    D:L  =D32/D11*D87   <- as written in D103  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=207.1035685, E=80.10353776, F=188.5479926, G=825.7216331, H=143.7687306, I=216.7272374, J=255.4420626, K=58.18037009, L=11.587487
[106] A="How many additional units of value are created/lost from more/less money being spent on their counterfactual use?"
[107] A="1) Government costs would replace philanthropic costs"
[108] A="Government staff"
    B  =index(A108:L108,,match($A$3,$A$1:$L$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D108:T108,"<>#DIV/0!")   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D75*D59/100000   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[109] A="Government financial"
    B  =index(A109:L109,,match($A$3,$A$1:$L$1,0))   <- as written in B109  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357.7681507
    C  =sumif(D109:T109,"<>#DIV/0!")   <- as written in C109  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=357.7681507
    D:L  =-D76*D60/100000   <- as written in D109  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=78.47141387, E=67.66521744, F=55.23087506, G=67.25864774, H=21.72185569, I=24.82126867, J=25.82023312, K=14.07038592, L=2.70825318
[110] A="Donated drugs"
    B  =index(A110:L110,,match($A$3,$A$1:$L$1,0))   <- as written in B110  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D110:T110,"<>#DIV/0!")   <- as written in C110  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D77*D61/100000   <- as written in D110  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[112] A="2) Government financial costs would stay the same"
[113] A="Government staff"
    B  =index(A113:L113,,match($A$3,$A$1:$L$1,0))   <- as written in B113  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-328.9319801
    C  =sumif(D113:T113,"<>#DIV/0!")   <- as written in C113  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-328.9319801
    D:L  =-D80*D59/100000   <- as written in D113  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-72.14660526, E=-62.21139001, F=-50.77925763, G=-61.83758989, H=-19.97107062, I=-22.82067042, J=-23.73911817, K=-12.93631055, L=-2.489967537
[114] A="Government financial"
    B  =index(A114:L114,,match($A$3,$A$1:$L$1,0))   <- as written in B114  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D114:T114,"<>#DIV/0!")   <- as written in C114  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D81*D60/100000   <- as written in D114  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[115] A="Donated drugs"
    B  =index(A115:L115,,match($A$3,$A$1:$L$1,0))   <- as written in B115  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-755.2238431
    C  =sumif(D115:T115,"<>#DIV/0!")   <- as written in C115  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-755.2238431
    D:L  =-D82*D61/100000   <- as written in D115  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-165.647732, E=-142.8365981, F=-116.5885606, G=-141.9783576, H=-45.8533363, I=-52.39598293, J=-54.50472785, K=-29.70161236, L=-5.716935312
[117] A="3) Distributions would go unfunded"
[118] A="Government staff"
    B  =index(A118:L118,,match($A$3,$A$1:$L$1,0))   <- as written in B118  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-328.9319801
    C  =sumif(D118:T118,"<>#DIV/0!")   <- as written in C118  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-328.9319801
    D:L  =-D85*D59/100000   <- as written in D118  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-72.14660526, E=-62.21139001, F=-50.77925763, G=-61.83758989, H=-19.97107062, I=-22.82067042, J=-23.73911817, K=-12.93631055, L=-2.489967537
[119] A="Government financial"
    B  =index(A119:L119,,match($A$3,$A$1:$L$1,0))   <- as written in B119  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D119:T119,"<>#DIV/0!")   <- as written in C119  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D86*D60/100000   <- as written in D119  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[120] A="Donated drugs"
    B  =index(A120:L120,,match($A$3,$A$1:$L$1,0))   <- as written in B120  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-755.2238431
    C  =sumif(D120:T120,"<>#DIV/0!")   <- as written in C120  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-755.2238431
    D:L  =-D87*D61/100000   <- as written in D120  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-165.647732, E=-142.8365981, F=-116.5885606, G=-141.9783576, H=-45.8533363, I=-52.39598293, J=-54.50472785, K=-29.70161236, L=-5.716935312
[123] A="How many additional units of value are created/lost from leverage and funging of this donation?"
[124] A="1) Government costs would replace philanthropic costs"
    B  =index(A124:L124,,match($A$3,$A$1:$L$1,0))   <- as written in B124  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1377.312021
    C  =sumif(D124:T124,"<>#DIV/0!")   <- as written in C124  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1377.312021
    D:L  =sum(D108:D110)+sum(D91:D93)   <- as written in D124  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-102.3581141, E=-2.276044464, F=-109.3971164, G=-653.7084233, H=-103.8077617, I=-164.4110287, J=-197.2153618, K=-36.72897471, L=-7.40919588
[125] A="2) Government financial costs would stay the same"
    B  =index(A125:L125,,match($A$3,$A$1:$L$1,0))   <- as written in B125  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2498.259227
    C  =sumif(D125:T125,"<>#DIV/0!")   <- as written in C125  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2498.259227
    D:L  =sum(D113:D115)+sum(D96:D98)   <- as written in D125  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=135.5638701, E=-60.64046544, F=172.5391232, G=1284.762695, H=193.3562337, I=315.4907277, J=382.2571066, K=62.24737115, L=12.68256518
[126] A="3) Distributions would go unfunded"
    B  =index(A126:L126,,match($A$3,$A$1:$L$1,0))   <- as written in B126  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2498.259227
    C  =sumif(D126:T126,"<>#DIV/0!")   <- as written in C126  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2498.259227
    D:L  =sum(D118:D120)+sum(D101:D103)   <- as written in D126  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=135.5638701, E=-60.64046544, F=172.5391232, G=1284.762695, H=193.3562337, I=315.4907277, J=382.2571066, K=62.24737115, L=12.68256518
[128] A="How many units of value are created by this donation?"
[129] A="1) Government costs would replace philanthropic costs"
    B  =index(A129:L129,,match($A$3,$A$1:$L$1,0))   <- as written in B129  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357.7681507
    C  =sumif(D129:T129,"<>#DIV/0!")   <- as written in C129  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=357.7681507
    D:L  =D32+D124   <- as written in D129  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=78.47141387, E=67.66521744, F=55.23087506, G=67.25864774, H=21.72185569, I=24.82126867, J=25.82023312, K=14.07038592, L=2.70825318
[130] A="2) Government financial costs would stay the same"
    B  =index(A130:L130,,match($A$3,$A$1:$L$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4233.339399
    C  =sumif(D130:T130,"<>#DIV/0!")   <- as written in C130  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4233.339399
    D:L  =D32+D125   <- as written in D130  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=316.3933981, E=9.300796468, F=337.1671147, G=2005.729766, H=318.885851, I=504.7230251, J=605.2927016, K=113.0467318, L=22.80001424
[131] A="3) Distributions would go unfunded"
    B  =index(A131:L131,,match($A$3,$A$1:$L$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4233.339399
    C  =sumif(D131:T131,"<>#DIV/0!")   <- as written in C131  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4233.339399
    D:L  =D32+D126   <- as written in D131  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=316.3933981, E=9.300796468, F=337.1671147, G=2005.729766, H=318.885851, I=504.7230251, J=605.2927016, K=113.0467318, L=22.80001424
[132] A="Overall"
    B  =index(A132:L132,,match($A$3,$A$1:$L$1,0))   <- as written in B132  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=8825.446948
    C  =SUM(C129:C131,C64:C66)   <- as written in C132  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=8825.446948
    D:L  =SUMPRODUCT(D129:D131,D64:D66)   <- as written in D132  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=268.8090012, E=20.97368066, F=280.7798668, G=1618.035542, H=259.4530519, I=408.7426738, J=489.3982079, K=93.2514626, L=18.78166203
[134] A="Total additional expected value from leverage / funging — SCI"
    B  =index(A134:L134,,match($A$3,$A$1:$L$1,0))   <- as written in B134  (pattern 1 of 3 in this row)  fmt 0%
        values: B=4.0864779
    C:D,F:L  =C132/C32-1   <- as written in C134  (pattern 2 of 3 in this row)  fmt 0%
        values: C=4.0864779, D=0.4865326709, F=0.705541471, G=1.244257203, H=1.066867226, I=1.160004817, J=1.194260553, K=0.8356818168, L=0.8563633894
    E  =if(E13<>0,E132/E32-1,"Relative worm burden is 0")   <- as written in E134  (pattern 3 of 3 in this row)  fmt 0%
        values: E=-0.7001243602
[136] A="Results after leverage / funging"
[138] A="Total units of value generated with hypothetical donation ($100,000), after accounting for leverage and funging"
    B  =index(A138:L138,,match($A$3,$A$1:$L$1,0))   <- as written in B138  (pattern 1 of 4 in this row)  fmt 0
        values: B=3458.225149
    C  =sum(D138:L138)   <- as written in C138  (pattern 2 of 4 in this row)  fmt 0
        values: C=3458.225149
    D,F:L  =D32*(1+D$134)   <- as written in D138  (pattern 3 of 4 in this row)  fmt 0
        values: D=268.8090012, F=280.7798668, G=1618.035542, H=259.4530519, I=408.7426738, J=489.3982079, K=93.2514626, L=18.78166203
    E  =if(E13<>0,E32*(1+E$134),0)   <- as written in E138  (pattern 4 of 4 in this row)  fmt 0
        values: E=20.97368066
[139] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging"
    B  =index(A139:L139,,match($A$3,$A$1:$L$1,0))   <- as written in B139  (pattern 1 of 4 in this row)  fmt 0
        values: B=3458.225149
    C  =C138   <- as written in C139  (pattern 2 of 4 in this row)  fmt 0
        values: C=3458.225149
    D,F:L  =D138*$C11/D11   <- as written in D139  (pattern 3 of 4 in this row)  fmt 0
        values: D=1225.558385, F=1818.803225, G=8606.797834, H=4273.301504, I=5891.52442, J=6781.158441, K=2371.107908, L=2481.11238
    E  =if(E13<>0,E138*$C11/E11,0)   <- as written in E139  (pattern 4 of 4 in this row)  fmt 0
        values: E=110.8947141
[140] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF" [note]
    B  =index(A140:L140,,match($A$3,$A$1:$L$1,0))   <- as written in B140  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=2891.656723
    C:D,F:L  =if(C11<>0,C11/C138*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0")   <- as written in C140  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=2891.656723, D=8159.545984, F=5498.120886, G=1161.872301, H=2340.111034, I=1697.353569, J=1474.674289, K=4217.437749, L=4030.450246
    E  =if(E13<>0,if(E11<>0,E11/E138*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0"),"Relative worm burden is 0")   <- as written in E140  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=90175.62361
[142] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging" [note]
    B  =index(C142:L142,,match($A$3,$C$1:$L$1,0))   <- as written in B142  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: B=10.05226068
    C  =C139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in C142  (pattern 2 of 11 in this row)  fmt #,##0.0
        values: C=10.05226068
    D  =D139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in D142  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: D=3.562414776
    E  =E139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in E142  (pattern 4 of 11 in this row)  fmt #,##0.0
        values: E=0.322345286
    F  =F139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in F142  (pattern 5 of 11 in this row)  fmt #,##0.0
        values: F=5.286840319
    G  =G139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in G142  (pattern 6 of 11 in this row)  fmt #,##0.0
        values: G=25.01797071
    H  =H139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in H142  (pattern 7 of 11 in this row)  fmt #,##0.0
        values: H=12.42149913
    I  =I139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in I142  (pattern 8 of 11 in this row)  fmt #,##0.0
        values: I=17.12529889
    J  =J139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in J142  (pattern 9 of 11 in this row)  fmt #,##0.0
        values: J=19.71125923
    K  =K139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in K142  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: K=6.892262295
    L  =L139/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in L142  (pattern 11 of 11 in this row)  fmt #,##0.0
        values: L=7.212019851
[144] A="Downside adjusments — SCI" [note]
[146] A="Risk of wastage"
[147] A="Double treatment"
    B  =index(C147:Z147,,match($A$3,$C$1:$Z$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C147   <- as written in D147  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[148] A="Ineffective goods"
    B  =index(C148:Z148,,match($A$3,$C$1:$Z$1,0))   <- as written in B148  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C148   <- as written in D148  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[149] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C149:Z149,,match($A$3,$C$1:$Z$1,0))   <- as written in B149  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C149   <- as written in D149  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[150] A="Total adjustment for risk of wastage"
    B  =index(C150:Z150,,match($A$3,$C$1:$Z$1,0))   <- as written in B150  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =SUM(C147:C149)   <- as written in C150  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[152] A="Quality of monitoring and evaluation"
    B  =index(C152:Z152,,match($A$3,$C$1:$Z$1,0))   <- as written in B152  fmt 0%
        values: B=
[153] A="Misappropriation without monitoring results"
    B  =index(C153:Z153,,match($A$3,$C$1:$Z$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:L  =$C153   <- as written in D153  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1
[154] A="False monitoring results"
    B  =index(C154:Z154,,match($A$3,$C$1:$Z$1,0))   <- as written in B154  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C154   <- as written in D154  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[155] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C155:Z155,,match($A$3,$C$1:$Z$1,0))   <- as written in B155  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15
    C:L  =sum(C152:C154)   <- as written in C155  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15
[157] A="Confidence in funds being used for intended purpose"
[158] A="Change of priorities"
    B  =index(C158:Z158,,match($A$3,$C$1:$Z$1,0))   <- as written in B158  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C158   <- as written in D158  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[159] A="Non-funding bottlenecks"
    B  =index(C159:Z159,,match($A$3,$C$1:$Z$1,0))   <- as written in B159  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C159   <- as written in D159  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[160] A="Within-org fungibility"
    B  =index(C160:Z160,,match($A$3,$C$1:$Z$1,0))   <- as written in B160  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C160   <- as written in D160  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[161] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C161:Z161,,match($A$3,$C$1:$Z$1,0))   <- as written in B161  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =sum(C158:C160)   <- as written in C161  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[163] A="Total downside adjustment factor"
    B  =index(C163:Z163,,match($A$3,$C$1:$Z$1,0))   <- as written in B163  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C:L  =1-sum(C150,C155,C161)   <- as written in C163  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85
[165] A="Inclusion/exclusion — Deworming"
[166] A="Included effects"
[167]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A167; the stored result is all the export keeps
        values: A=Developmental effects
[169] A="Adjustments for excluded effects"
[170]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A170; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C170:Y170,,match($A$3,$C$1:$Y$1,0))   <- as written in B170  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A170),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A170)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C170  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:L  =$C170   <- as written in D170  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008
[171] A="HIV reduction"
    B  =index(C171:Y171,,match($A$3,$C$1:$Y$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A171),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A171)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C171  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C171   <- as written in D171  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[172] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(C172:Y172,,match($A$3,$C$1:$Y$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A172),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A172)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C172  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:L  =$C172   <- as written in D172  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025
[173] A="Averted mortality"
    B  =index(C173:Y173,,match($A$3,$C$1:$Y$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A173),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A173)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C173  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:L  =$C173   <- as written in D173  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035
[174] A="Short-term anemia effects"
    B  =index(C174:Y174,,match($A$3,$C$1:$Y$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A174),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A174)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C174  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C174   <- as written in D174  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[175] A="Investment of income increases"
    B  =index(C175:Y175,,match($A$3,$C$1:$Y$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A175),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A175)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C175  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:L  =$C175   <- as written in D175  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1
[176] A="Non-income long-run benefits of deworming"
    B  =index(C176:Y176,,match($A$3,$C$1:$Y$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A176),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A176)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C176  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:L  =$C176   <- as written in D176  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04
[177] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B  =index(C177:Y177,,match($A$3,$C$1:$Y$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A177),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A177)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C177  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14
    D:L  =$C177   <- as written in D177  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14
[178] A="Drug resistance"
    B  =index(C178:Y178,,match($A$3,$C$1:$Y$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A178),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A178)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C178  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:L  =$C178   <- as written in D178  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04
[179] A="Unprogrammed deworming"
    B  =index(C179:Y179,,match($A$3,$C$1:$Y$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A179),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A179)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C179  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.14
    D:L  =$C179   <- as written in D179  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14
[180] A="Marginal funding goes to lower priority areas"
    B  =index(C180:Y180,,match($A$3,$C$1:$Y$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A180),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A180)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C180  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:L  =$C180   <- as written in D180  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025
[181] A="General equilibrium effects"
    B  =index(C181:Y181,,match($A$3,$C$1:$Y$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A181),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A181)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C181  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.03
    D:L  =$C181   <- as written in D181  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03
[182]
    B  =index(C182:Y182,,match($A$3,$C$1:$Y$1,0))   <- as written in B182  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A182),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A182)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C182  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:L  =$C182   <- as written in D182  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=
[183] A="Total adjustment factor for excluded effects"
    B  =index(C183:Y183,,match($A$3,$C$1:$Y$1,0))   <- as written in B183  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:L  =1+sum(C169:C182)   <- as written in C183  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213
[184] A="Checksum"
    B  =index(C184:Y184,,match($A$3,$C$1:$Y$1,0))   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:L  =if(C183=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK
[186] A="Cost-effectiveness after all adjustments"
[187] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C187:Y187,,match($A$3,$C$1:$Y$1,0))   <- as written in B187  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3565.60304
    C:L  =C139*C163*C183   <- as written in C187  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3565.60304, D=1263.611973, E=114.337995, F=1875.277065, G=8874.038906, H=4405.987516, I=6074.456253, J=6991.71341, K=2444.730809, L=2558.150919
[189] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C189:Y,,match($A$3,$C$1:$Y$1,0))   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=10.36438338
    C:L  =C187/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C189  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=10.36438338, D=3.673027755, E=0.3323541071, F=5.450996711, G=25.7947787, H=12.80718668, I=17.65703942, J=20.32329383, K=7.10626704, L=7.435953067
```
