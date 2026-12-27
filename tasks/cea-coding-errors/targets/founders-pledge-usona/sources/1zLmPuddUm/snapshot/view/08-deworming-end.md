# Deworming - END

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - END Fund" | B="Active" | C="Overall" | D="Ethiopia" | E="Angola" | F="DRC" | G="Rwanda" | H="Zimbabwe"
[2] A=""Active" column pulls data from:" [note]
[3]
    A  =Results!C10   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:ZZ7,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=1
    C  =sum(D7:H7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=1
    D:H  entered values: D=0.358531325, E=0.2622970794, F=0.2040497283, G=0.08963865898, H=0.08548320821  fmt 0.00%
[9] A="Number of children dewormed per year with hypothetical donation (The END Fund)"
[11] A="Arbitrary donation size" [note]
    B  =index(A11:ZZ11,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:H  =$C$11*D7   <- as written in D11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=35853.1325, E=26229.70794, F=20404.97283, G=8963.865898, H=8548.320821
[12] A="Proportion of deworming going to children — END Fund" [note]
    B  =index(A12:ZZ12,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.8511219285
    C  ='Deworming - SCI'!C12   <- as written in C12  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.8511219285
    D:H  =C12   <- as written in D12  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.8511219285, E=0.8511219285, F=0.8511219285, G=0.8511219285, H=0.8511219285
[13] A="Worm intensity adjustment — END Fund" [note]
    B  =index(A13:ZZ13,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.06223066603
    C  =sumproduct(D7:H7,D13:H13)   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.06223066603
    D:H  entered values: D=0.02762653119, E=0.09041218264, F=0.07992333506, G=0.08330269344, H=0.05656504137  fmt 0.0%
[14] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A14:ZZ14,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1491343933
    C:H  ='Deworming - DtW'!C26   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1491343933, D=0.1491343933, E=0.1491343933, F=0.1491343933, G=0.1491343933, H=0.1491343933
[15] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — END Fund"
    B  =index(A15:ZZ15,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: B=0.007899035049
    C:H  =C13*C12*C14   <- as written in C15  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.007899035049, D=0.003506678493, E=0.0114761587, F=0.010144793, G=0.0105737402, H=0.007179888515
[16] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A16:ZZ16,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZG$33,match($A16,'Moral weights'!$A$1:$A$33,0),match('Deworming - DtW'!B$1,'Moral weights'!$A$1:$ZG$1,0))   <- as written in C16  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:H  =C16   <- as written in D16  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[17] A="Units of value from each year of deworming — END Fund"
    B  =index(A17:ZZ17,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: B=0.01139589869
    C:H  =(C15*C16)   <- as written in C17  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: C=0.01139589869, D=0.005059067672, E=0.01655659725, F=0.01463584255, G=0.01525468255, H=0.01035838955
[18] A="Cost per person dewormed (per year) — END Fund" [note]
    B  =index(A18:ZZ18,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.805121139
    C  entered values: C=0.805121139  fmt "$"#,##0.00
    D:H  =$C18   <- as written in D18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=0.805121139, E=0.805121139, F=0.805121139, G=0.805121139, H=0.805121139
[19] A="Total number of children dewormed (per year) with hypothetical donation ($100,000) — END Fund"
    B  =index(A19:ZZ19,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=124204.9117
    C:H  =C11/C18   <- as written in C19  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=124204.9117, D=44531.35158, E=32578.5856, F=25343.9785, G=11133.56173, H=10617.43433
[20]
    B  =index(A20:ZZ20,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B20  fmt #,##0.0000
        values: B=
[21] A="Results before leverage / funging"
[23] A="Total units of value generated with hypothetical donation ($100,000), before accounting for leverage/funging"
    B  =index(A23:ZZ23,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1415.426591
    C:H  =C17*C19   <- as written in C23  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1415.426591, D=225.2871211, E=539.3905207, F=370.9304787, G=169.8389498, H=109.9795209
[24] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, before accounting for leverage/funging"
    B  =index(A24:ZZ24,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1415.426591
    C:H  =$C11/C11*C23   <- as written in C24  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1415.426591, D=628.3610536, E=2056.4107, F=1817.843531, G=1894.7065, H=1286.56286
[26] A="Cost-effectiveness in multiples of cash, before accounting for leverage/funging"
    B  =index(C26:AA26,,match($A$3,$C$1:$AA$1,0))   <- as written in B26  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.114317738
    C:H  =C24/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C26  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=4.114317738, D=1.826500254, E=5.977510294, F=5.284050712, G=5.507473584, H=3.739740676
[28] A="Intuition check"
[30] A="Aggregate adjustment to Miguel and Kremer development effect — END Fund"
    B  =index(A30:ZZ30,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.004732642152
    C:H  =product('Deworming - DtW'!C11:C13,C13)   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.004732642152, D=0.002100997697, E=0.00687584649, F=0.006078169631, G=0.006335169836, H=0.004301771396
[32] A="Leverage/Funging adjustment" [note]
[34] A="Cost per treatment breakdown:" [note]
[35] A="Philanthropic actors"
    B  =index(A35:ZZ35,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B35  fmt "$"#,##0.00
        values: B=0.4626643629
    C:H  entered values: C=0.4626643629, D=0.4626643629, E=0.4626643629, F=0.4626643629, G=0.4626643629, H=0.4626643629  fmt "$"#,##0.00
[36] A="Government staff time"
    B  =index(A36:ZZ36,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B36  fmt "$"#,##0.00
        values: B=0.2415363416
    C:H  entered values: C=0.2415363416, D=0.2415363416, E=0.2415363416, F=0.2415363416, G=0.2415363416, H=0.2415363416  fmt "$"#,##0.00
[37] A="Government financial costs"
    B  =index(A37:ZZ37,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B37  fmt "$"#,##0.00
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0.00
[38] A="Donated drug costs"
    B  =index(A38:ZZ38,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B38  fmt "$"#,##0.00
        values: B=0.100920434
    C:H  entered values: C=0.100920434, D=0.100920434, E=0.100920434, F=0.100920434, G=0.100920434, H=0.100920434  fmt "$"#,##0.00
[39] A="Total costs"
    B  =index(A39:ZZ39,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.8051211385
    C:H  =sum(C35:C38)   <- as written in C39  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.8051211385, D=0.8051211385, E=0.8051211385, F=0.8051211385, G=0.8051211385, H=0.8051211385
[40] A="CHECKSUM"
    C:H  =(C39-C18)/C39   <- as written in C40  fmt 0.00%
        values: C=-6.210244725e-10, D=-6.210244725e-10, E=-6.210244725e-10, F=-6.210244725e-10, G=-6.210244725e-10, H=-6.210244725e-10
[42] A="Total expenditure attributable to different actors:"
[43] A="Philanthropic actors"
    B  =index(A43:ZZ43,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:H  =C11   <- as written in C43  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=35853.1325, E=26229.70794, F=20404.97283, G=8963.865898, H=8548.320821
[44] A="Government staff time"
    B  =index(A44:ZZ44,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=52205.5211
    C:H  =(C36/C35)*C43   <- as written in C44  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=52205.5211, D=18717.31465, E=13693.35572, F=10652.5224, G=4679.632903, H=4462.69543
[45] A="Government financial costs"
    B  =index(A45:ZZ45,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C:H  =(C37/C35)*C43   <- as written in C45  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[46] A="Donated drug costs"
    B  =index(A46:ZZ46,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=21812.88253
    C:H  =(C38/C35)*C43   <- as written in C46  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=21812.88253, D=7820.601677, E=5721.455383, F=4450.912755, G=1955.277539, H=1864.635179
[47] A="Total expenditure"
    C:H  =sum(C43:C46)   <- as written in C47  fmt "$"#,##0
        values: C=174018.4036, D=62391.04883, E=45644.51904, F=35508.40799, G=15598.77634, H=14875.65143
[49] A="Upstream / downstream expenditure"
[50] A="Expenditure causally upstream of our donation" [note]
    B  =index(A50:ZZ50,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:H  =C43+C45   <- as written in C50  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=35853.1325, E=26229.70794, F=20404.97283, G=8963.865898, H=8548.320821
[51] A="Expenditure causally downstream of our donation" [note]
    B  =index(A51:ZZ51,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=74018.40363
    C:H  =C44+C46   <- as written in C51  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=74018.40363, D=26537.91633, E=19414.8111, F=15103.43515, G=6634.910442, H=6327.33061
[53] A="Counterfactual value of spending from non-philanthropic actors (units of value per $100,000)"
[54] A="Government staff time"
    B  =index(A54:ZZ54,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0
        values: B=357.7681507
    C:H  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0
        values: C=357.7681507, D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507
[55] A="Government financial costs"
    B  =index(A55:ZZ55,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0
        values: B=357.7681507
    C:H  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0
        values: C=357.7681507, D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507
[56] A="Donated drug costs"
    B  =index(A56:ZZ56,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0
        values: B=659.4129308
    C:H  =100000/'Counterfactual non-philanthropi'!$D$34*'Moral weights'!$B$6   <- as written in C56  (pattern 2 of 2 in this row)  fmt 0
        values: C=659.4129308, D=659.4129308, E=659.4129308, F=659.4129308, G=659.4129308, H=659.4129308
[58] A="Probability of scenarios in absence of philanthropic funding"
[59] A="1) Government costs would replace philanthropic costs" [note]
    B  =index(A59:ZZ59,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B59  fmt 0%
        values: B=0.2
    C:H  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[60] A="2) Government financial costs would stay the same" [note]
    B  =index(A60:ZZ60,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B60  fmt 0%
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[61] A="3) Distributions would go unfunded" [note]
    B  =index(A61:ZZ61,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B61  fmt 0%
        values: B=0.8
    C:H  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[63] A="What fraction of the program would still happen?"
[64] A="1) Government costs would replace philanthropic costs"
    B  =index(A64:ZZ64,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B64  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:H  =1   <- as written in C64  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1
[65] A="2) Government financial costs would stay the same"
    B  =index(A65:ZZ65,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:H  =C45/C50   <- as written in C65  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[66] A="3) Distributions would go unfunded"
    B  =index(A66:ZZ66,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B66  fmt 0%
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[68] A="How many extra $ are spent on this intervention by non-philanthropic actors as a result of donation?"
[69] A="1) Government costs would replace philanthropic costs"
[70] A="Government staff"
    B  =index(A70:ZZ70,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B70  fmt #,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt #,##0
[71] A="Government financial"
    B  =index(A71:ZZ71,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B71  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-100000
    C:H  =-C43   <- as written in C71  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-100000, D=-35853.1325, E=-26229.70794, F=-20404.97283, G=-8963.865898, H=-8548.320821
[72] A="Donated drugs"
    B  =index(A72:ZZ72,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B72  fmt #,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt #,##0
[74] A="2) Government financial costs would stay the same"
[75] A="Government staff" [note]
    B  =index(A75:ZZ75,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B75  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=52205.5211
    C:H  =C44-C65*C44   <- as written in C75  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=52205.5211, D=18717.31465, E=13693.35572, F=10652.5224, G=4679.632903, H=4462.69543
[76] A="Government financial"
    B  =index(A76:ZZ76,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B76  fmt #,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt #,##0
[77] A="Donated drugs" [note]
    B  =index(A77:ZZ77,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B77  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=21812.88253
    C:H  =C46-C46*C65   <- as written in C77  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=21812.88253, D=7820.601677, E=5721.455383, F=4450.912755, G=1955.277539, H=1864.635179
[79] A="3) Distributions would go unfunded"
[80] A="Government staff" [note]
    B  =index(A80:ZZ80,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B80  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=52205.5211
    C:H  =C44   <- as written in C80  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=52205.5211, D=18717.31465, E=13693.35572, F=10652.5224, G=4679.632903, H=4462.69543
[81] A="Government financial"
    B  =index(A81:ZZ81,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B81  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =C45   <- as written in C81  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[82] A="Donated drugs" [note]
    B  =index(A82:ZZ82,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B82  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=21812.88253
    C:H  =C46   <- as written in C82  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=21812.88253, D=7820.601677, E=5721.455383, F=4450.912755, G=1955.277539, H=1864.635179
[84] A="How many additional units of value are created/lost from more/less money being spent on this intervention as a result of donation?"
[85] A="1) Government costs would replace philanthropic costs"
[86] A="Government staff"
    B  =index(A86:ZZ86,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B86  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =C23/C11*C70   <- as written in C86  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[87] A="Government financial"
    B  =index(A87:ZZ87,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B87  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1415.426591
    C:H  =C23/C11*C71   <- as written in C87  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-1415.426591, D=-225.2871211, E=-539.3905207, F=-370.9304787, G=-169.8389498, H=-109.9795209
[88] A="Donated drugs"
    B  =index(A88:ZZ88,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =C23/C11*C72   <- as written in C88  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[90] A="2) Government financial costs would stay the same"
[91] A="Government staff"
    B  =index(A91:ZZ91,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B91  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=738.9308278
    C:H  =C23/C11*C75   <- as written in C91  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=738.9308278, D=117.6123156, E=281.5916321, F=193.6461893, G=88.66530879, H=57.41538197
[92] A="Government financial"
    B  =index(A92:ZZ92,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B92  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =C23/C11*C76   <- as written in C92  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[93] A="Donated drugs"
    B  =index(A93:ZZ93,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B93  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=308.7453397
    C:H  =C23/C11*C77   <- as written in C93  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=308.7453397, D=49.14161509, E=117.6566207, F=80.9106296, G=37.04677062, H=23.9897037
[95] A="3) Distributions would go unfunded"
[96] A="Government staff"
    B  =index(A96:ZZ96,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=738.9308278
    C:H  =(C23/C11)*C80   <- as written in C96  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=738.9308278, D=117.6123156, E=281.5916321, F=193.6461893, G=88.66530879, H=57.41538197
[97] A="Government financial"
    B  =index(A97:ZZ97,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =C23/C11*C81   <- as written in C97  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[98] A="Donated drugs"
    B  =index(A98:ZZ98,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=308.7453397
    C:H  =C23/C11*C82   <- as written in C98  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=308.7453397, D=49.14161509, E=117.6566207, F=80.9106296, G=37.04677062, H=23.9897037
[101] A="How many additional units of value are created/lost from more/less money being spent on their counterfactual use?"
[102] A="1) Government costs would replace philanthropic costs"
[103] A="Government staff"
    B  =index(A103:ZZ103,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B103  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =-C70*C54/100000   <- as written in C103  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[104] A="Government financial"
    B  =index(A104:ZZ104,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B104  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=357.7681507
    C:H  =-C71*C55/100000   <- as written in C104  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=357.7681507, D=128.2710891, E=93.84154104, F=73.00249395, G=32.06985725, H=30.58316932
[105] A="Donated drugs"
    B  =index(A105:ZZ105,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B105  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =-C72*C56/100000   <- as written in C105  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[107] A="2) Government financial costs would stay the same"
[108] A="Government staff"
    B  =index(A108:ZZ108,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B108  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-186.7747274
    C:H  =-C75*C54/100000   <- as written in C108  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-186.7747274, D=-66.9645905, E=-48.99046551, F=-38.11133239, G=-16.7422361, H=-15.96610291
[109] A="Government financial"
    B  =index(A109:ZZ109,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B109  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =-C76*C55/100000   <- as written in C109  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[110] A="Donated drugs"
    B  =index(A110:ZZ110,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B110  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-143.836968
    C:H  =-C77*C56/100000   <- as written in C110  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-143.836968, D=-51.57005873, E=-37.72801662, F=-29.34989425, G=-12.89335292, H=-12.29564549
[111]
    B  =index(A111:ZZ111,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B111  fmt #,##0
        values: B=
[112] A="3) Distributions would go unfunded"
[113] A="Government staff"
    B  =index(A113:ZZ113,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-186.7747274
    C:H  =-C80*C54/100000   <- as written in C113  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-186.7747274, D=-66.9645905, E=-48.99046551, F=-38.11133239, G=-16.7422361, H=-15.96610291
[114] A="Government financial"
    B  =index(A114:ZZ114,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:H  =-C81*C55/100000   <- as written in C114  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[115] A="Donated drugs"
    B  =index(A115:ZZ115,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-143.836968
    C:H  =-C82*C56/100000   <- as written in C115  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-143.836968, D=-51.57005873, E=-37.72801662, F=-29.34989425, G=-12.89335292, H=-12.29564549
[118] A="How many additional units of value are created/lost from leverage and funging of this donation?"
[119] A="1) Government costs would replace philanthropic costs"
    B  =index(A119:ZZ119,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1057.658441
    C:H  =sum(C103:C105)+sum(C86:C88)   <- as written in C119  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-1057.658441, D=-97.01603201, E=-445.5489797, F=-297.9279848, G=-137.7690926, H=-79.39635155
[120] A="2) Government financial costs would stay the same"
    B  =index(A120:ZZ120,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=717.0644721
    C:H  =sum(C108:C110)+sum(C91:C93)   <- as written in C120  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=717.0644721, D=48.21928143, E=312.5297706, F=207.0955923, G=96.07649038, H=53.14333728
[121] A="3) Distributions would go unfunded"
    B  =index(A121:ZZ121,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B121  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=717.0644721
    C:H  =sum(C113:C115)+sum(C96:C98)   <- as written in C121  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=717.0644721, D=48.21928143, E=312.5297706, F=207.0955923, G=96.07649038, H=53.14333728
[123] A="How many units of value are created by this donation?"
[124] A="1) Government costs would replace philanthropic costs"
    B  =index(A124:ZZ124,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=357.7681507
    C:H  =C23+C119   <- as written in C124  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=357.7681507, D=128.2710891, E=93.84154104, F=73.00249395, G=32.06985725, H=30.58316932
[125] A="2) Government financial costs would stay the same"
    B  =index(A125:ZZ125,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B125  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2132.491063
    C:H  =C23+C120   <- as written in C125  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2132.491063, D=273.5064026, E=851.9202914, F=578.0260711, G=265.9154402, H=163.1228581
[126] A="3) Distributions would go unfunded"
    B  =index(A126:ZZ126,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B126  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2132.491063
    C:H  =C23+C121   <- as written in C126  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2132.491063, D=273.5064026, E=851.9202914, F=578.0260711, G=265.9154402, H=163.1228581
[127] A="Overall"
    B  =index(A127:O127,,match($A$3,$A$1:$O$1,0))   <- as written in B127  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1777.546481
    C  =sum(D127:H127)   <- as written in C127  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1777.546481
    D:H  =SUMPRODUCT(D124:D126,D59:D61)   <- as written in D127  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=244.4593399, E=700.3045413, F=477.0213556, G=219.1463236, H=136.6149204
[129] A="Total additional expected value from leverage / funging — END"
    B  =index(A129:ZZ129,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B129  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2558379868
    C:H  =C127/C23-1   <- as written in C129  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2558379868, D=0.08510126386, E=0.2983256368, F=0.2860128325, G=0.2903184096, H=0.2421850841
[131] A="Results after leverage / funging"
[132] A="Total units of value generated with hypothetical donation ($100,000), after accounting for leverage and funging"
    B  =index(A132:ZZ132,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B132  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1777.546481
    C:H  =C127   <- as written in C132  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1777.546481, D=244.4593399, E=700.3045413, F=477.0213556, G=219.1463236, H=136.6149204
[133] A="Checksum"
    C:H  =C23*(1+C129)-C132   <- as written in C133  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0
[134] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging"
    B  =index(A134:ZZ134,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B134  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1777.546481
    C  =C132   <- as written in C134  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1777.546481
    D:H  =D132*$C11/D11   <- as written in D134  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=681.8353734, E=2669.890731, F=2337.770109, G=2444.774678, H=1598.149195
[135] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF" [note]
    B  =index(A135:ZZ135,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5625.731933
    C:H  =if(C11<>0,C11/C132*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0")   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=5625.731933, D=14666.29687, E=3745.471634, F=4277.580572, G=4090.356503, H=6257.23808
[137] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging" [note]
    B  =index(A137:ZZ137,,match($A$3,$A$1:$ZZ$1,0))   <- as written in B137  (pattern 1 of 7 in this row)  fmt #,##0.0
        values: B=5.166916505
    C  =C134/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in C137  (pattern 2 of 7 in this row)  fmt #,##0.0
        values: C=5.166916505
    D  =D134/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in D137  (pattern 3 of 7 in this row)  fmt #,##0.0
        values: D=1.981937734
    E  =E134/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in E137  (pattern 4 of 7 in this row)  fmt #,##0.0
        values: E=7.760754859
    F  =F134/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in F137  (pattern 5 of 7 in this row)  fmt #,##0.0
        values: F=6.795357023
    G  =G134/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in G137  (pattern 6 of 7 in this row)  fmt #,##0.0
        values: G=7.106394556
    H  =H134/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in H137  (pattern 7 of 7 in this row)  fmt #,##0.0
        values: H=4.645450086
[139] A="Downside adjusments — END Fund" [note]
[141] A="Risk of wastage"
[142] A="Double treatment"
    B  =index(C142:Z142,,match($A$3,$C$1:$Z$1,0))   <- as written in B142  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C142   <- as written in D142  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[143] A="Ineffective goods"
    B  =index(C143:Z143,,match($A$3,$C$1:$Z$1,0))   <- as written in B143  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C143   <- as written in D143  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[144] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C144:Z144,,match($A$3,$C$1:$Z$1,0))   <- as written in B144  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C144   <- as written in D144  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[145] A="Total adjustment for risk of wastage"
    B  =index(C145:Z145,,match($A$3,$C$1:$Z$1,0))   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:H  =SUM(C142:C144)   <- as written in C145  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[147] A="Quality of monitoring and evaluation"
    B  =index(C147:Z147,,match($A$3,$C$1:$Z$1,0))   <- as written in B147  fmt 0%
        values: B=
[148] A="Misappropriation without monitoring results"
    B  =index(C148:Z148,,match($A$3,$C$1:$Z$1,0))   <- as written in B148  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07
    C  entered values: C=0.07  fmt 0%
    D:H  =$C148   <- as written in D148  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.07, E=0.07, F=0.07, G=0.07, H=0.07
[149] A="False monitoring results"
    B  =index(C149:Z149,,match($A$3,$C$1:$Z$1,0))   <- as written in B149  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:H  =$C149   <- as written in D149  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1
[150] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C150:Z150,,match($A$3,$C$1:$Z$1,0))   <- as written in B150  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.17
    C:H  =sum(C147:C149)   <- as written in C150  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17
[152] A="Confidence in funds being used for intended purpose"
[153] A="Change of priorities"
    B  =index(C153:Z153,,match($A$3,$C$1:$Z$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C153   <- as written in D153  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[154] A="Non-funding bottlenecks"
    B  =index(C154:Z154,,match($A$3,$C$1:$Z$1,0))   <- as written in B154  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C154   <- as written in D154  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[155] A="Within-org fungibility"
    B  =index(C155:Z155,,match($A$3,$C$1:$Z$1,0))   <- as written in B155  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C155   <- as written in D155  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[156] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C156:Z156,,match($A$3,$C$1:$Z$1,0))   <- as written in B156  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:H  =sum(C153:C155)   <- as written in C156  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[158] A="Total downside adjustment factor"
    B  =index(C158:Z158,,match($A$3,$C$1:$Z$1,0))   <- as written in B158  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.83
    C:H  =1-sum(C145,C150,C156)   <- as written in C158  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.83, D=0.83, E=0.83, F=0.83, G=0.83, H=0.83
[160] A="Inclusion/exclusion — Deworming"
[161] A="Included effects"
[162]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A162; the stored result is all the export keeps
        values: A=Developmental effects
[164] A="Adjustments for excluded effects"
[165]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A165; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C165:Y165,,match($A$3,$C$1:$Y$1,0))   <- as written in B165  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A165),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A165)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C165  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:H  =$C165   <- as written in D165  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008
[166] A="HIV reduction"
    B  =index(C166:Y166,,match($A$3,$C$1:$Y$1,0))   <- as written in B166  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A166),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A166)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C166  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:H  =$C166   <- as written in D166  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[167] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(C167:Y167,,match($A$3,$C$1:$Y$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A167),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A167)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C167  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:H  =$C167   <- as written in D167  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[168] A="Averted mortality"
    B  =index(C168:Y168,,match($A$3,$C$1:$Y$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A168),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A168)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C168  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:H  =$C168   <- as written in D168  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035
[169] A="Short-term anemia effects"
    B  =index(C169:Y169,,match($A$3,$C$1:$Y$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A169),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A169)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C169  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:H  =$C169   <- as written in D169  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[170] A="Investment of income increases"
    B  =index(C170:Y170,,match($A$3,$C$1:$Y$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A170),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A170)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C170  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:H  =$C170   <- as written in D170  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1
[171] A="Non-income long-run benefits of deworming"
    B  =index(C171:Y171,,match($A$3,$C$1:$Y$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A171),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A171)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C171  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:H  =$C171   <- as written in D171  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[172] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B  =index(C172:Y172,,match($A$3,$C$1:$Y$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A172),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A172)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C172  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14
    D:H  =$C172   <- as written in D172  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14
[173] A="Drug resistance"
    B  =index(C173:Y173,,match($A$3,$C$1:$Y$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A173),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A173)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C173  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:H  =$C173   <- as written in D173  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[174] A="Unprogrammed deworming"
    B  =index(C174:Y174,,match($A$3,$C$1:$Y$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A174),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A174)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C174  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.14
    D:H  =$C174   <- as written in D174  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14
[175] A="Marginal funding goes to lower priority areas"
    B  =index(C175:Y175,,match($A$3,$C$1:$Y$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A175),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A175)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C175  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:H  =$C175   <- as written in D175  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[176] A="General equilibrium effects"
    B  =index(C176:Y176,,match($A$3,$C$1:$Y$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A176),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A176)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C176  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.03
    D:H  =$C176   <- as written in D176  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03
[177]
    B  =index(C177:Y177,,match($A$3,$C$1:$Y$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A177),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A177)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C177  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:H  =$C177   <- as written in D177  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=
[178] A="Total adjustment factor for excluded effects"
    B  =index(C178:Y178,,match($A$3,$C$1:$Y$1,0))   <- as written in B178  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:H  =1+sum(C164:C177)   <- as written in C178  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213
[179] A="Checksum"
    B  =index(C179:Y179,,match($A$3,$C$1:$Y$1,0))   <- as written in B179  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:H  =if(C178=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C179  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK
[181] A="Cost-effectiveness after all adjustments"
[182] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C182:Y182,,match($A$3,$C$1:$Y$1,0))   <- as written in B182  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1789.616021
    C:H  =C134*C158*C178   <- as written in C182  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1789.616021, D=686.4650356, E=2688.01929, F=2353.643568, G=2461.374698, H=1609.000628
[184] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(C184:Y,,match($A$3,$C$1:$Y$1,0))   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.201999868
    C:H  =C182/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=5.201999868, D=1.995395091, E=7.813450385, F=6.841497497, G=7.154646975, H=4.676992693
```
