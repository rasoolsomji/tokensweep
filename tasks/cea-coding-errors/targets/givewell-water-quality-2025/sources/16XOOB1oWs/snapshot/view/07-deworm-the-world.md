# Deworm the World

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Deworm the World" | C="Overall" | D="Kenya" | E="Pakistan" | F="Lagos, Nigeria" | G="Oyo, Nigeria" | H="Ogun, Nigeria" | I="Rivers, Nigeria"
    B  ="Active"   <- as written in B1
        values: B=Active
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C9   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Long-term income effects from deworming"
[7] A="Treatment effect of deworming on ln(income) in the Miguel and Kremer 2004 study population" [note]
    B  =index(A7:I7,,match($A$3,$A$1:$I$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.109
    C  entered values: C=0.109  fmt #,##0.000
    D:I  =$C7   <- as written in D7  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: D=0.109, E=0.109, F=0.109, G=0.109, H=0.109, I=0.109
[8] A="Coverage in the treatment group (Miguel and Kremer)" [note]
    B  =index(A8:I8,,match($A$3,$A$1:$I$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.75
    C  entered values: C=0.75  fmt 0%
    D:I  =$C8   <- as written in D8  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75
[9] A="Coverage in the control group (Miguel and Kremer)" [note]
    B  =index(A9:I9,,match($A$3,$A$1:$I$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:I  =$C9   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05
[10] A="Estimated treatment effect on the treated" [note]
    B  =index(A10:I10,,match($A$3,$A$1:$I$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.1569361457
    C:I  =C7/((C8-C9)-C9*C7)   <- as written in C10  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.1569361457, D=0.1569361457, E=0.1569361457, F=0.1569361457, G=0.1569361457, H=0.1569361457, I=0.1569361457
[11] A="Replicability adjustment for deworming" [note]
    B  =index(A11:I11,,match($A$3,$A$1:$I$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.13
    C  entered values: C=0.13  fmt 0%
    D:I  =$C11   <- as written in D11  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.13, E=0.13, F=0.13, G=0.13, H=0.13, I=0.13
[12] A="Adjustment for years of treatment in Miguel and Kremer vs. years of treatment in charities' programs"
    B  =index(A12:I12,,match($A$3,$A$1:$I$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C  entered values: C=0.9  fmt 0%
    D:I  =$C12   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9
[13] A="Additional years of treatment assigned to the treatment group from Miguel and Kremer" [note]
    B  =index(A13:I13,,match($A$3,$A$1:$I$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=2.41
    C  entered values: C=2.41  fmt #,##0.00
    D:I  =$C13   <- as written in D13  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=2.41, E=2.41, F=2.41, G=2.41, H=2.41, I=2.41
[14] A="Estimated annual treatment effect on the treated after adjustments"
    B  =index(A14:I14,,match($A$3,$A$1:$I$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: B=0.007618891721
    C:I  =C10*C11/C13*C12   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.007618891721, D=0.007618891721, E=0.007618891721, F=0.007618891721, G=0.007618891721, H=0.007618891721, I=0.007618891721
[16] A="Discount rate"
    B  =index(A16:I16,,match($A$3,$A$1:$I$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.04
    C  =index('Moral weights and discount rate'!1:35,match("Overall discount rate",'Moral weights and discount rate'!A:A,0), match("Active",'Moral weights and discount rate'!1:1,0))   <- as written in C16  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.04
    D:I  =$C16   <- as written in D16  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04
[17] A="Average number of years between deworming and the beginning of long-term benefits" [note]
    B  =index(A17:I17,,match($A$3,$A$1:$I$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8
    C  entered values: C=8  fmt #,##0
    D:I  =$C17   <- as written in D17  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=8, E=8, F=8, G=8, H=8, I=8
[18] A="Benefit on one year's income (discounted back because of delay between deworming and working for income)"
    B  =index(A18:I18,,match($A$3,$A$1:$I$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.005567049553
    C:I  =C14/(1+C16)^C17   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.005567049553, D=0.005567049553, E=0.005567049553, F=0.005567049553, G=0.005567049553, H=0.005567049553, I=0.005567049553
[19] A="Duration of long-term benefits of deworming (in years)" [note]
    B  =index(A19:I19,,match($A$3,$A$1:$I$1,0))   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=40
    C  entered values: C=40  fmt #,##0
    D:I  =$C19   <- as written in D19  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=40, E=40, F=40, G=40, H=40, I=40
[21] A="Present value of lifetime benefits from a year of deworming (in terms of increases in ln(income))"
    B  =index(A21:I21,,match($A$3,$A$1:$I$1,0))   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.1145948471
    C:I  =pv(C16,C19,-C18,,1)   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.1145948471, D=0.1145948471, E=0.1145948471, F=0.1145948471, G=0.1145948471, H=0.1145948471, I=0.1145948471
[23] A="Multiplier for resource sharing within households" [note]
    B  =index(A23:I23,,match($A$3,$A$1:$I$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2
    C  entered values: C=2  fmt #,##0
    D:I  =$C$23   <- as written in D23  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2, H=2, I=2
[25] A="Adjusted long-term benefits per year of deworming per person assigned to treatment in terms of ln(consumption)"
    B  =index(A25:I25,,match($A$3,$A$1:$I$1,0))   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.2291896943
    C:I  =C23*C21   <- as written in C25  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943, I=0.2291896943
[27] A="Funding allocation"
[29] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A29:I29,,match($A$3,$A$1:$I$1,0))   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D29:I29)   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:I  entered values: D=0.3025394225, E=0.3567755983, F=0.04274711779, G=0.1023037306, H=0.09573907075, I=0.09989506006  fmt 0%
[30] A="Percentage of total costs covered by Deworm the World" [note]
    B  =index(A30:I30,,match($A$3,$A$1:$I$1,0))   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6281150778
    C  =sumproduct(D30:I30,$D$39:$I$39)/sum($D$39:$I$39)   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6281150778
    D:I  entered values: D=0.6105460036, E=0.6615351534, F=0.6062993536, G=0.589803699, H=0.6270353205, I=0.6220757006  fmt 0%
[31] A="Percentage of total costs covered by other philanthropic actors" [note]
    B  =index(A31:I31,,match($A$3,$A$1:$I$1,0))   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01116764915
    C  =sumproduct(D31:I31,$D$39:$I$39)/sum($D$39:$I$39)   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.01116764915
    D:I  entered values: D=0.02150123117, E=0, F=0.01847612766, G=0.01217006489, H=0, I=0.02311365514  fmt 0%
[32] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B  =index(A32:I32,,match($A$3,$A$1:$I$1,0))   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.001053240413
    C  =sumproduct(D32:I32,$D$39:$I$39)/sum($D$39:$I$39)   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.001053240413
    D:I  entered values: D=0.003330029243, E=0, F=0.0003790082282, G=0, H=0, I=0  fmt 0%
[33] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B  =index(A33:I33,,match($A$3,$A$1:$I$1,0))   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3
    C  =sumproduct(D33:I33,$D$39:$I$39)/sum($D$39:$I$39)   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:I  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3  fmt 0%
[34] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A34:I34,,match($A$3,$A$1:$I$1,0))   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05966401858
    C  =sumproduct(D34:I34,$D$39:$I$39)/sum($D$39:$I$39)   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05966401858
    D:I  entered values: D=0.06462273601, E=0.03846484661, F=0.07484545534, G=0.0980261853, H=0.07296462213, I=0.05481063817  fmt 0%
[36] A="Number of children dewormed per year"
[38] A="Donation to Deworm the World (arbitrary size)" [note]
    B  =index(A38:I38,,match($A$3,$A$1:$I$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:I  =if($C$38*D29<>0,$C$38*D29,0.01)   <- as written in D38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=30253.94225, E=35677.55983, F=4274.711779, G=10230.37306, H=9573.907075, I=9989.506006
[39] A="Total spending by all contributors" [note]
    B  =index(A39:I39,,match($A$3,$A$1:$I$1,0))   <- as written in B39  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=159206.495
    C  =sum(D39:I39)   <- as written in C39  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=159206.495
    D:I  =D38/D30   <- as written in D39  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=49552.27301, E=53931.46478, F=7050.497009, G=17345.3864, H=15268.52916, I=16058.34466
[40] A="Proportion of deworming going to children — DtW" [note]
    B  =index(A40:I40,,match($A$3,$A$1:$I$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:I  =$C$40   <- as written in D40  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1, H=1, I=1
[41] A="Worm burden adjustment — DtW" [note]
    B  =index(A41:I41,,match($A$3,$A$1:$I$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1001712005
    C  =sumproduct(ifna(D41:I41,0),D47:I47)   <- as written in C41  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1001712005
    D:I  entered values: D=0.178456373, E=0.02913396089, F=0.04541513563, G=0.110400789, H=0.178456373, I=0.08326108198  fmt 0.0%
[42] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B  =index(A42:I42,,match($A$3,$A$1:$I$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0.00000
        values: B=0.02295820682
    C:I  =$C$25*$C$40*C41   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0.00000
        values: C=0.02295820682, D=0.04090036157, E=0.006677203589, F=0.01040868105, G=0.02530272308, H=0.04090036157, I=0.01908258192
[43] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A43:I43,,match($A$3,$A$1:$I$1,0))   <- as written in B43  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A43,'Moral weights and discount rate'!$A$1:$A$35,0),match(B$1,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in C43  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:I  =$C$43   <- as written in D43  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041
[44] A="Units of value from each year of deworming — DtW"
    B  =index(A44:I44,,match($A$3,$A$1:$I$1,0))   <- as written in B44  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.03312169112
    C  =(C42*$C$43)   <- as written in C44  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.03312169112
    D:I  =(D42*D43)   <- as written in D44  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.0590067488, E=0.009633168504, F=0.01501655253, G=0.0365041131, H=0.0590067488, I=0.02753034631
[45] A="Cost per child dewormed (per year) — DtW" [note]
    B  =index(A45:I45,,match($A$3,$A$1:$I$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.7197660088
    C  =C39/C46   <- as written in C45  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.7197660088
    D:I  entered values: D=0.6555847527, E=0.6229606886, F=0.9687729239, G=0.8573351642, H=1.518246103, I=0.7480077174  fmt "$"#,##0.00
[46] A="Total number of children dewormed (per year) — DtW"
    B  =index(A46:I46,,match($A$3,$A$1:$I$1,0))   <- as written in B46  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=221192.0167
    C  =sum(D46:I46)   <- as written in C46  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=221192.0167
    D:I  =D39/D45   <- as written in D46  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=75584.84666, E=86572.82196, F=7277.76018, G=20231.74498, H=10056.68918, I=21468.15372
[47] A="Percentage of children dewormed (per year) in each country"
    B  =index(A47:I47,,match($A$3,$A$1:$I$1,0))   <- as written in B47  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D47:ZQ47)   <- as written in C47  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:I  =D46/$C$46   <- as written in D47  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3417159796, E=0.3913921635, F=0.03290245412, G=0.09146688601, H=0.04546587772, I=0.09705663904
[49] A="Intuition check"
[51] A="Aggregate adjustment to Miguel and Kremer development effect — DtW"
    B  =index(A51:I51,,match($A$3,$A$1:$I$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.01172003046
    C:I  =product(C11:C12,C41)   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.01172003046, D=0.02087939564, E=0.003408673424, F=0.005313570868, G=0.01291689231, H=0.02087939564, I=0.009741546592
[53] A="Initial results"
[55]
    A,C:I  =A42   <- as written in A55  (pattern 1 of 2 in this row)  fmt 0.000
        values: A=Present value of lifetime benefits from …, C=0.02295820682, D=0.04090036157, E=0.006677203589, F=0.01040868105, G=0.02530272308, H=0.04090036157, I=0.01908258192
    B  =index(A55:I55,,match($A$3,$A$1:$I$1,0))   <- as written in B55  (pattern 2 of 2 in this row)  fmt 0.00000
        values: B=0.02295820682
[56]
    A,C:I  =A43   <- as written in A56  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041
    B  =index(A56:I56,,match($A$3,$A$1:$I$1,0))   <- as written in B56  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[57]
    A,C:I  =A46   <- as written in A57  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: A=Total number of children dewormed (per y…, C=221192.0167, D=75584.84666, E=86572.82196, F=7277.76018, G=20231.74498, H=10056.68918, I=21468.15372
    B  =index(A57:I57,,match($A$3,$A$1:$I$1,0))   <- as written in B57  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=221192.0167
[58] A="Total units of value generated"
    B  =index(A58:I58,,match($A$3,$A$1:$I$1,0))   <- as written in B58  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7326.253656
    C  =sum(ifna(D58:ZQ58,0))   <- as written in C58  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7326.253656
    D:I  =product(D55:D57)   <- as written in D58  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4460.01606, E=833.9705818, F=109.2868681, G=738.5419069, H=593.4125323, I=591.0257065
[59] A="Units of value generated per dollar spent"
    B  =index(A59:I59,,match($A$3,$A$1:$I$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.04601730385
    C:I  =C58/C39   <- as written in C59  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04601730385, D=0.09000628608, E=0.01546352552, F=0.01550059066, G=0.0425785791, H=0.03886507509, I=0.03680489608
[61] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C61:R61,,match($A$3,$C$1:$R$1,0))   <- as written in B61  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=13.37773757
    C:I  =C59/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C61  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=13.37773757, D=26.16581968, E=4.495417353, F=4.506192597, G=12.37806237, H=11.29850582, I=10.69958906
[63] A="Downside adjustments — Deworm the World" [note]
[65] A="Risk of wastage"
[66] A="Double treatment" [note]
    B  =index(A66:I66,,match($A$3,$A$1:$I$1,0))   <- as written in B66  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:I  =$C66   <- as written in D66  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0
[67] A="Ineffective goods" [note]
    B  =index(A67:I67,,match($A$3,$A$1:$I$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:I  =$C67   <- as written in D67  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02
[68] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(A68:I68,,match($A$3,$A$1:$I$1,0))   <- as written in B68  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:I  =$C68   <- as written in D68  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0
[69] A="Total adjustment for risk of wastage"
    B  =index(A69:I69,,match($A$3,$A$1:$I$1,0))   <- as written in B69  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =sum(C66:C68)   <- as written in C69  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:I  =SUM(D66:D68)   <- as written in D69  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02
[71] A="Quality of monitoring and evaluation"
[72] A="Misappropriation without monitoring results" [note]
    B  =index(A72:I72,,match($A$3,$A$1:$I$1,0))   <- as written in B72  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01
    C  entered values: C=0.01  fmt 0%
    D:I  =$C72   <- as written in D72  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01
[73] A="False monitoring results" [note]
    B  =index(A73:I73,,match($A$3,$A$1:$I$1,0))   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:I  =$C73   <- as written in D73  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0
[74] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(A74:I74,,match($A$3,$A$1:$I$1,0))   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01
    C:I  =sum(C71:C73)   <- as written in C74  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01
[76] A="Confidence in funds being used for intended purpose"
[77] A="Change of priorities" [note]
    B  =index(A77:I77,,match($A$3,$A$1:$I$1,0))   <- as written in B77  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:I  =$C77   <- as written in D77  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0
[78] A="Non-funding bottlenecks" [note]
    B  =index(A78:I78,,match($A$3,$A$1:$I$1,0))   <- as written in B78  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:I  =$C78   <- as written in D78  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0
[79] A="Within-org fungibility" [note]
    B  =index(A79:I79,,match($A$3,$A$1:$I$1,0))   <- as written in B79  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:I  =$C79   <- as written in D79  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05
[80] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(A80:I80,,match($A$3,$A$1:$I$1,0))   <- as written in B80  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C:I  =sum(C77:C79)   <- as written in C80  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05
[82] A="Total downside adjustment factor"
    B  =index(A82:I82,,match($A$3,$A$1:$I$1,0))   <- as written in B82  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.92
    C:I  =1-sum(C69,C74,C80)   <- as written in C82  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.92, D=0.92, E=0.92, F=0.92, G=0.92, H=0.92, I=0.92
[84] A="Results after downside adjustments"
[86] A="Total units of value generated"
    B  =index(C86:R86,,match($A$3,$C$1:$R$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6740.153363
    C  =sum(D86:I86)   <- as written in C86  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6740.153363
    D:I  =D58*D82   <- as written in D86  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4103.214775, E=767.2529353, F=100.5439186, G=679.4585543, H=545.9395298, I=543.74365
[87] A="Units of value per dollar spent"
    B  =index(C87:R87,,match($A$3,$C$1:$R$1,0))   <- as written in B87  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.04233591954
    C:I  =C86/C39   <- as written in C87  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04233591954, D=0.08280578319, E=0.01422644348, F=0.0142605434, G=0.03917229277, H=0.03575586908, I=0.0338605044
[88] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C88:R88,,match($A$3,$C$1:$R$1,0))   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=12.30751856
    C:I  =C87/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C88  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=12.30751856, D=24.07255411, E=4.135783965, F=4.14569719, G=11.38781738, H=10.39462535, I=9.843621939
[90] A="Inclusion/exclusion — Deworming"
[91] A="Included effects"
[92]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A92; the stored result is all the export keeps
        values: A=Developmental effects
[94] A="Adjustments for excluded effects"
[95]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Excluded",InclusionExclusion!B:B="SCIDTWI")   <- Google-only formula recovered from the export wrapper, as in A95; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(A95:I95,,match($A$3,$A$1:$I$1,0))   <- as written in B95  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A95),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A95)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C95  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:I  =$C95   <- as written in D95  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008
[96] A="HIV reduction"
    B  =index(A96:I96,,match($A$3,$A$1:$I$1,0))   <- as written in B96  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A96),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A96)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C96  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:I  =$C96   <- as written in D96  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06
[97] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(A97:I97,,match($A$3,$A$1:$I$1,0))   <- as written in B97  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A97),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A97)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C97  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:I  =$C97   <- as written in D97  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025
[98] A="Averted mortality"
    B  =index(A98:I98,,match($A$3,$A$1:$I$1,0))   <- as written in B98  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A98),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A98)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C98  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:I  =$C98   <- as written in D98  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035
[99] A="Short-term anemia effects"
    B  =index(A99:I99,,match($A$3,$A$1:$I$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A99),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A99)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C99  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:I  =$C99   <- as written in D99  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09
[100] A="Investment of income increases"
    B  =index(A100:I100,,match($A$3,$A$1:$I$1,0))   <- as written in B100  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A100),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A100)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C100  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:I  =$C100   <- as written in D100  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1
[101] A="Non-income long-run benefits of deworming"
    B  =index(A101:I101,,match($A$3,$A$1:$I$1,0))   <- as written in B101  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A101),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A101)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C101  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:I  =$C101   <- as written in D101  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04
[102] A="Drug resistance"
    B  =index(A102:I102,,match($A$3,$A$1:$I$1,0))   <- as written in B102  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A102),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A102)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C102  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:I  =$C102   <- as written in D102  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04
[103] A="Unprogrammed deworming"
    B  =index(A103:I103,,match($A$3,$A$1:$I$1,0))   <- as written in B103  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A103),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A103)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C103  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=-0.14
    D:I  =$C103   <- as written in D103  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14
[104] A="Marginal funding goes to lower priority areas"
    B  =index(A104:I104,,match($A$3,$A$1:$I$1,0))   <- as written in B104  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A104),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A104)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C104  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=-0.025
    D:I  =$C104   <- as written in D104  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025
[105] A="General equilibrium effects"
    B  =index(A105:I105,,match($A$3,$A$1:$I$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A105),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A105)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C105  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=-0.03
    D:I  =$C105   <- as written in D105  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03
[106]
    B  =index(A106:I106,,match($A$3,$A$1:$I$1,0))   <- as written in B106  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A106),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A106)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C106  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=
    D:I  =$C106   <- as written in D106  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=
[107]
    C  =iferror(if(isblank(A107),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A107)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C107  (pattern 1 of 2 in this row)  fmt 0%
        values: C=
    D:I  =$C107   <- as written in D107  (pattern 2 of 2 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=
[108] A="Total adjustment factor for excluded effects"
    B  =index(A108:I108,,match($A$3,$A$1:$I$1,0))   <- as written in B108  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.073
    C:I  =1+sum(C94:C107)   <- as written in C108  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073, I=1.073
[110] A="Results after adjustments for excluded effects"
[112] A="Total units of value generated"
    B  =index(C112:R112,,match($A$3,$C$1:$R$1,0))   <- as written in B112  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7232.184559
    C  =sum(D112:I112)   <- as written in C112  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7232.184559
    D:I  =D86*D108   <- as written in D112  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4402.749454, E=823.2623995, F=107.8836247, G=729.0590288, H=585.7931154, I=583.4369365
[113] A="Units of value per dollar spent"
    B  =index(C113:R113,,match($A$3,$C$1:$R$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.04542644167
    C:I  =C112/C39   <- as written in C113  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04542644167, D=0.08885060537, E=0.01526497385, F=0.01530156307, G=0.04203187014, H=0.03836604753, I=0.03633232122
[114] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C114:R114,,match($A$3,$C$1:$R$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=13.20596742
    C:I  =C113/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C114  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=13.20596742, D=25.82985056, E=4.437696194, F=4.448333084, G=12.21912805, H=11.153433, I=10.56220634
[116] A="Leverage/Funging adjustment" [note]
[118] A="Cost per treatment breakdown:" [note]
[119] A="Deworm the World"
    B  =index(A119:I119,,match($A$3,$A$1:$I$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.4520958826
    C:I  =C30*C$45   <- as written in C119  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4520958826, D=0.4002646508, E=0.4121103947, F=0.5873663975, G=0.5056594511, H=0.9519939317, I=0.4653174248
[120] A="Other philanthropic actors"
    B  =index(A120:I120,,match($A$3,$A$1:$I$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.008038094254
    C:I  =C31*C$45   <- as written in C120  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.008038094254, D=0.01409587932, E=0, F=0.01789917221, G=0.01043382458, H=0, I=0.01728919242
[121] A="Government financial costs"
    B  =index(A121:I121,,match($A$3,$A$1:$I$1,0))   <- as written in B121  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.0007580866482
    C:I  =C32*C$45   <- as written in C121  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.0007580866482, D=0.002183116398, E=0, F=0.0003671729094, G=0, H=0, I=0
[122] A="Government in-kind costs"
    B  =index(A122:I122,,match($A$3,$A$1:$I$1,0))   <- as written in B122  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2159298026
    C:I  =C33*C$45   <- as written in C122  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2159298026, D=0.1966754258, E=0.1868882066, F=0.2906318772, G=0.2572005493, H=0.4554738309, I=0.2244023152
[123] A="Drug donations"
    B  =index(A123:I123,,match($A$3,$A$1:$I$1,0))   <- as written in B123  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.04294413252
    C:I  =C34*C$45   <- as written in C123  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.04294413252, D=0.04236568041, E=0.02396208733, F=0.07250825061, G=0.08404129567, H=0.1107782532, I=0.04099878035
[124] A="Total costs"
    B  =index(A124:I124,,match($A$3,$A$1:$I$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.7197659986
    C:I  =sum(C119:C123)   <- as written in C124  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.7197659986, D=0.6555847527, E=0.6229606886, F=0.9687728704, G=0.8573351206, H=1.518246016, I=0.7480077128
[125] A="CHECKSUM"
    B  =index(A125:I125,,match($A$3,$A$1:$I$1,0))   <- as written in B125  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=-1.410103665e-08
    C:I  =(C124-C45)/C124   <- as written in C125  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=-1.410103665e-08, D=0, E=0, F=-5.518990867e-08, G=-5.080634398e-08, H=-5.740709758e-08, I=-6.107902757e-09
[127] A="Total expenditure attributable to different actors:"
[128] A="Deworm the World"
    B  =index(A128:I128,,match($A$3,$A$1:$I$1,0))   <- as written in B128  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sum(D128:I128)   <- as written in C128  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:I  =D30*D$39   <- as written in D128  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=30253.94225, E=35677.55983, F=4274.711779, G=10230.37306, H=9573.907075, I=9989.506006
[129] A="Other philanthropic actors"
    B  =index(A129:I129,,match($A$3,$A$1:$I$1,0))   <- as written in B129  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=1777.962278
    C  =sum(D129:I129)   <- as written in C129  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1777.962278
    D:I  =D31*D$39   <- as written in D129  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=1065.434877, E=0, F=130.2658828, G=211.0944781, H=0, I=371.1670406
[130] A="Government financial costs"
    B  =index(A130:I130,,match($A$3,$A$1:$I$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=167.6827145
    C  =sum(D130:I130)   <- as written in C130  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=167.6827145
    D:I  =D32*D$39   <- as written in D130  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=165.0105182, E=0, F=2.672196379, G=0, H=0, I=0
[131] A="Government in-kind costs"
    B  =index(A131:I131,,match($A$3,$A$1:$I$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=47761.94851
    C  =sum(D131:I131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=47761.94851
    D:I  =D33*D$39   <- as written in D131  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=14865.6819, E=16179.43943, F=2115.149103, G=5203.61592, H=4580.558748, I=4817.503399
[132] A="Drug donations"
    B  =index(A132:I132,,match($A$3,$A$1:$I$1,0))   <- as written in B132  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=9498.899277
    C  =sum(D132:I132)   <- as written in C132  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=9498.899277
    D:I  =D34*D$39   <- as written in D132  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=3202.203457, E=2074.46552, F=527.697659, G=1700.302061, H=1114.062461, I=880.1681189
[133] A="Total expenditure"
    B  =index(A133:I133,,match($A$3,$A$1:$I$1,0))   <- as written in B133  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=159206.4928
    C:I  =sum(C128:C132)   <- as written in C133  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=159206.4928, D=49552.27301, E=53931.46478, F=7050.49662, G=17345.38552, H=15268.52828, I=16058.34456
[135] A="Upstream / downstream expenditure"
[136] A="Expenditure causally upstream of our donation" [note]
    B  =index(A136:I136,,match($A$3,$A$1:$I$1,0))   <- as written in B136  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=101945.645
    C  =sum(D136:I136)   <- as written in C136  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=101945.645
    D:I  =sum(D128:D129,D130)   <- as written in D136  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=31484.38765, E=35677.55983, F=4407.649858, G=10441.46754, H=9573.907075, I=10360.67305
[137] A="Expenditure causally downstream of our donation" [note]
    B  =index(A137:I137,,match($A$3,$A$1:$I$1,0))   <- as written in B137  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=57260.84778
    C  =sum(D137:I137)   <- as written in C137  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=57260.84778
    D:I  =sum(D132,D131)   <- as written in D137  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=18067.88536, E=18253.90495, F=2642.846762, G=6903.917982, H=5694.621209, I=5697.671518
[139] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[140] A="Domestic government financial costs"
    B  =index(A140:I140,,match($A$3,$A$1:$I$1,0))   <- as written in B140  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:I  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C140  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606
[141] A="Domestic government in-kind costs"
    B  =index(A141:I141,,match($A$3,$A$1:$I$1,0))   <- as written in B141  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:I  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C141  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606
[142] A="Donated drug costs"
    B  =index(A142:I142,,match($A$3,$A$1:$I$1,0))   <- as written in B142  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.005443126011
    C:I  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in C142  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011, G=0.005443126011, H=0.005443126011, I=0.005443126011
[144] A="Probability of scenarios in absence of philanthropic spending" [note]
[145] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A145:I145,,match($A$3,$A$1:$I$1,0))   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  =sumproduct(D145:Q145,D$29:Q$29)   <- as written in C145  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2
    D:I  entered values: D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2  fmt 0%
[146] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A146:I146,,match($A$3,$A$1:$I$1,0))   <- as written in B146  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =sumproduct(D146:Q146,D$29:Q$29)   <- as written in C146  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0
    D:I  entered values: D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[147] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A147:I147,,match($A$3,$A$1:$I$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C  =sumproduct(D147:Q147,D$29:Q$29)   <- as written in C147  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8
    D:I  entered values: D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8  fmt 0%
[149] A="What fraction of the program would still happen?"
[150] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A150:I150,,match($A$3,$A$1:$I$1,0))   <- as written in B150  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:I  =1   <- as written in C150  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1
[151] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A151:I151,,match($A$3,$A$1:$I$1,0))   <- as written in B151  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.001644824696
    C:I  =C130/C136   <- as written in C151  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.001644824696, D=0.005241026759, E=0, F=0.000606263307, G=0, H=0, I=0
[152] A="Scenario 4: Distributions would go unfunded"
    B  =index(A152:I152,,match($A$3,$A$1:$I$1,0))   <- as written in B152  fmt 0%
        values: B=0
    C:I  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0  fmt 0%
[154] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[155] A="Scenario 1: Government costs would replace philanthropic costs"
[156] A="Government financial"
    B  =index(A156:I156,,match($A$3,$A$1:$I$1,0))   <- as written in B156  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=101777.9623
    C  =sumif(D156:Q156,"<>#DIV/0!")   <- as written in C156  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=101777.9623
    D:I  =sum(D128:D129)   <- as written in D156  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=31319.37713, E=35677.55983, F=4404.977662, G=10441.46754, H=9573.907075, I=10360.67305
[157] A="Government in-kind"
    B  =index(A157:I157,,match($A$3,$A$1:$I$1,0))   <- as written in B157  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D157:Q157,"<>#DIV/0!")   <- as written in C157  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:I  entered values: D=0, E=0, F=0, G=0, H=0, I=0  fmt "$"#,##0
[158] A="Donated drugs"
    B  =index(A158:I158,,match($A$3,$A$1:$I$1,0))   <- as written in B158  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D158:Q158,"<>#DIV/0!")   <- as written in C158  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:I  entered values: D=0, E=0, F=0, G=0, H=0, I=0  fmt "$"#,##0
[160] A="Scenario 3: Government financial costs would stay the same"
[161] A="Government financial"
    B  =index(A161:I161,,match($A$3,$A$1:$I$1,0))   <- as written in B161  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D161:Q161,"<>#DIV/0!")   <- as written in C161  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:I  entered values: D=0, E=0, F=0, G=0, H=0, I=0  fmt "$"#,##0
[162] A="Government in-kind" [note]
    B  =index(A162:I162,,match($A$3,$A$1:$I$1,0))   <- as written in B162  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-47682.75473
    C  =sumif(D162:Q162,"<>#DIV/0!")   <- as written in C162  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-47682.75473
    D:I  =(D131-D151*D131)*-1   <- as written in D162  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-14787.77047, E=-16179.43943, F=-2113.866765, G=-5203.61592, H=-4580.558748, I=-4817.503399
[163] A="Donated drugs" [note]
    B  =index(A163:I163,,match($A$3,$A$1:$I$1,0))   <- as written in B163  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-9481.79652
    C  =sumif(D163:Q163,"<>#DIV/0!")   <- as written in C163  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-9481.79652
    D:I  =(D132-D151*D132)*-1   <- as written in D163  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-3185.420623, E=-2074.46552, F=-527.3777352, G=-1700.302061, H=-1114.062461, I=-880.1681189
[165] A="Scenario 4: Distributions would go unfunded"
[166] A="Government financial"
    B  =index(A166:I166,,match($A$3,$A$1:$I$1,0))   <- as written in B166  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-167.6827145
    C  =sumif(D166:Q166,"<>#DIV/0!")   <- as written in C166  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-167.6827145
    D:I  =-D130   <- as written in D166  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-165.0105182, E=0, F=-2.672196379, G=0, H=0, I=0
[167] A="Government in-kind" [note]
    B  =index(A167:I167,,match($A$3,$A$1:$I$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-47761.94851
    C  =sumif(D167:Q167,"<>#DIV/0!")   <- as written in C167  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-47761.94851
    D:I  =-D131   <- as written in D167  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-14865.6819, E=-16179.43943, F=-2115.149103, G=-5203.61592, H=-4580.558748, I=-4817.503399
[168] A="Donated drugs" [note]
    B  =index(A168:I168,,match($A$3,$A$1:$I$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-9498.899277
    C  =sumif(D168:Q168,"<>#DIV/0!")   <- as written in C168  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-9498.899277
    D:I  =-D132   <- as written in D168  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-3202.203457, E=-2074.46552, F=-527.697659, G=-1700.302061, H=-1114.062461, I=-880.1681189
[170] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[171] A="Scenario 1: Government costs would replace philanthropic costs"
[172] A="Government financial"
    B  =index(A172:I172,,match($A$3,$A$1:$I$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4577.380362
    C  =sum(ifna(D172:Q172,0))   <- as written in C172  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4577.380362
    D:I  =D156*D$113   <- as written in D172  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2782.745618, E=544.6170178, F=67.40304352, G=438.8744077, H=367.3129739, I=376.4273012
[173] A="Government in-kind"
    B  =index(A173:I173,,match($A$3,$A$1:$I$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D173:Q173,0))   <- as written in C173  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:I  =D157*D$113   <- as written in D173  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0
[174] A="Donated drugs"
    B  =index(A174:I174,,match($A$3,$A$1:$I$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D174:Q174,0))   <- as written in C174  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:I  =D158*D$113   <- as written in D174  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0
[176] A="Scenario 3: Government financial costs would stay the same"
[177] A="Government financial"
    B  =index(A177:I177,,match($A$3,$A$1:$I$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D177:Q177,0))   <- as written in C177  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:I  =D161*D$113   <- as written in D177  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0
[178] A="Government in-kind"
    B  =index(A178:I178,,match($A$3,$A$1:$I$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2162.713268
    C  =sum(ifna(D178:Q178,0))   <- as written in C178  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2162.713268
    D:I  =D162*D$113   <- as written in D178  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-1313.902358, E=-246.9787199, F=-32.34546563, G=-218.7177086, H=-175.7379346, I=-175.0310809
[179] A="Donated drugs"
    B  =index(A179:I179,,match($A$3,$A$1:$I$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-468.9505159
    C  =sum(ifna(D179:Q179,0))   <- as written in C179  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-468.9505159
    D:I  =D163*D$113   <- as written in D179  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-283.0265507, E=-31.66666192, F=-8.069703678, G=-71.46687545, H=-42.74217331, I=-31.97855082
[181] A="Scenario 4: Distributions would go unfunded"
[182] A="Government financial"
    B  =index(A182:I182,,match($A$3,$A$1:$I$1,0))   <- as written in B182  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-14.70217321
    C  =sum(ifna(D182:Q182,0))   <- as written in C182  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-14.70217321
    D:I  =D166*D$113   <- as written in D182  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-14.66128443, E=0, F=-0.04088878143, G=0, H=0, I=0
[183] A="Government in-kind"
    B  =index(A183:I183,,match($A$3,$A$1:$I$1,0))   <- as written in B183  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2169.655368
    C  =sum(ifna(D183:Q183,0))   <- as written in C183  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2169.655368
    D:I  =D167*D$113   <- as written in D183  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-1320.824836, E=-246.9787199, F=-32.3650874, G=-218.7177086, H=-175.7379346, I=-175.0310809
[184] A="Donated drugs"
    B  =index(A184:I184,,match($A$3,$A$1:$I$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-470.4465762
    C  =sum(ifna(D184:Q184,0))   <- as written in C184  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-470.4465762
    D:I  =D168*D$113   <- as written in D184  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-284.5177157, E=-31.66666192, F=-8.074599011, G=-71.46687545, H=-42.74217331, I=-31.97855082
[187] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[188] A="Scenario 1: Government costs would replace philanthropic costs"
[189] A="Government financial"
    B  =index(A189:I189,,match($A$3,$A$1:$I$1,0))   <- as written in B189  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-367.371225
    C  =sumif(D189:Q189,"<>#DIV/0!")   <- as written in C189  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-367.371225
    D:I  =-D156*D140   <- as written in D189  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-113.0484211, E=-128.7794387, F=-15.89992572, G=-37.6888536, H=-34.55736283, I=-37.39722297
[190] A="Government in-kind"
    B  =index(A190:I190,,match($A$3,$A$1:$I$1,0))   <- as written in B190  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D190:Q190,"<>#DIV/0!")   <- as written in C190  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:I  =-D157*D141   <- as written in D190  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0
[191] A="Donated drugs"
    B  =index(A191:I191,,match($A$3,$A$1:$I$1,0))   <- as written in B191  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D191:Q191,"<>#DIV/0!")   <- as written in C191  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:I  =-D158*D142   <- as written in D191  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0
[193] A="Scenario 3: Government financial costs would stay the same"
[194] A="Government financial"
    B  =index(A194:I194,,match($A$3,$A$1:$I$1,0))   <- as written in B194  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D194:Q194,"<>#DIV/0!")   <- as written in C194  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:I  =-D161*D140   <- as written in D194  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0
[195] A="Government in-kind"
    B  =index(A195:I195,,match($A$3,$A$1:$I$1,0))   <- as written in B195  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=172.1126227
    C  =sumif(D195:Q195,"<>#DIV/0!")   <- as written in C195  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=172.1126227
    D:I  =-D162*D141   <- as written in D195  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=53.37699075, E=58.40027008, F=7.630078317, G=18.78263931, H=16.53369198, I=17.38895224
[196] A="Donated drugs"
    B  =index(A196:I196,,match($A$3,$A$1:$I$1,0))   <- as written in B196  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=51.61061327
    C  =sumif(D196:Q196,"<>#DIV/0!")   <- as written in C196  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=51.61061327
    D:I  =-D163*D142   <- as written in D196  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=17.33864585, E=11.29157723, F=2.870583469, G=9.254958378, H=6.063982358, I=4.790865982
[198] A="Scenario 4: Distributions would go unfunded"
[199] A="Government financial"
    B  =index(A199:I199,,match($A$3,$A$1:$I$1,0))   <- as written in B199  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0.6052568049
    C  =sumif(D199:Q199,"<>#DIV/0!")   <- as written in C199  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0.6052568049
    D:I  =-D166*D140   <- as written in D199  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0.5956114157, E=0, F=0.00964538919, G=0, H=0, I=0
[200] A="Government in-kind"
    B  =index(A200:I200,,match($A$3,$A$1:$I$1,0))   <- as written in B200  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=172.3984755
    C  =sumif(D200:Q200,"<>#DIV/0!")   <- as written in C200  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=172.3984755
    D:I  =-D167*D141   <- as written in D200  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=53.65821489, E=58.40027008, F=7.634706959, G=18.78263931, H=16.53369198, I=17.38895224
[201] A="Donated drugs"
    B  =index(A201:I201,,match($A$3,$A$1:$I$1,0))   <- as written in B201  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=51.70370574
    C  =sumif(D201:Q201,"<>#DIV/0!")   <- as written in C201  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=51.70370574
    D:I  =-D168*D142   <- as written in D201  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=17.42999693, E=11.29157723, F=2.872324854, G=9.254958378, H=6.063982358, I=4.790865982
[204] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[205] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A205:I205,,match($A$3,$A$1:$I$1,0))   <- as written in B205  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4210.009137
    C  =sum(ifna(D205:Q205,0))   <- as written in C205  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4210.009137
    D:I  =sum(D172:D174,D189:D191)   <- as written in D205  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2669.697197, E=415.837579, F=51.5031178, G=401.1855541, H=332.755611, I=339.0300782
[206] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A206:I206,,match($A$3,$A$1:$I$1,0))   <- as written in B206  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2407.940548
    C  =sum(ifna(D206:Q206,0))   <- as written in C206  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2407.940548
    D:I  =sum(D177:D179,D194:D196)   <- as written in D206  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-1526.213272, E=-208.9535345, F=-29.91450753, G=-262.1469864, H=-195.8824336, I=-184.8298135
[207] A="Scenario 4: Distributions would go unfunded"
    B  =index(A207:I207,,match($A$3,$A$1:$I$1,0))   <- as written in B207  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2430.096679
    C  =sum(ifna(D207:Q207,0))   <- as written in C207  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2430.096679
    D:I  =sum(D182:D184,D199:D201)   <- as written in D207  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-1548.320013, E=-208.9535345, F=-29.96389799, G=-262.1469864, H=-195.8824336, I=-184.8298135
[209] A="Net units of value created by philanthropic spending"
[210] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A210:I210,,match($A$3,$A$1:$I$1,0))   <- as written in B210  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=367.371225
    C  =sum(ifna(D210:Q210,0))   <- as written in C210  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=367.371225
    D:I  =sum(D$30:D$31)*D$112-D205   <- as written in D210  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=113.0484211, E=128.7794387, F=15.89992572, G=37.6888536, H=34.55736283, I=37.39722297
[211] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A211:I211,,match($A$3,$A$1:$I$1,0))   <- as written in B211  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6985.320909
    C  =sum(ifna(D211:Q211,0))   <- as written in C211  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6985.320909
    D:I  =sum(D$30:D$31)*D$112-D206   <- as written in D211  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4308.95889, E=753.5705522, F=97.31755105, G=701.0213941, H=563.1954075, I=561.2571147
[212] A="Scenario 4: Distributions would go unfunded"
    B  =index(A212:I212,,match($A$3,$A$1:$I$1,0))   <- as written in B212  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7007.477041
    C  =sum(ifna(D212:Q212,0))   <- as written in C212  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7007.477041
    D:I  =sum(D$30:D$31)*D$112-D207   <- as written in D212  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=4331.065631, E=753.5705522, F=97.36694151, G=701.0213941, H=563.1954075, I=561.2571147
[213] A="Overall"
    B  =index(A213:I213,,match($A$3,$A$1:$I$1,0))   <- as written in B213  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5679.455878
    C  =SUM(iferror(D213:Q213,0))   <- as written in C213  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5679.455878
    D:I  =SUMPRODUCT(D210:D212,D145:D147)   <- as written in D213  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3487.462189, E=628.6123295, F=81.07353835, G=568.354886, H=457.4677985, I=456.4851363
[215] A="Results after leverage / funging adjustment"
[217] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(A217:I217,,match($A$3,$A$1:$I$1,0))   <- as written in B217  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5679.455878
    C:I  =C213   <- as written in C217  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5679.455878, D=3487.462189, E=628.6123295, F=81.07353835, G=568.354886, H=457.4677985, I=456.4851363
[218] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A218:I218,,match($A$3,$A$1:$I$1,0))   <- as written in B218  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.05580241292
    C:I  =C217/sum(C128:C129)   <- as written in C218  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.05580241292, D=0.1113515819, E=0.01761926355, F=0.01840498286, G=0.05443247167, H=0.04778276987, I=0.04405940949
[220] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(A220:I220,,match($A$3,$A$1:$I$1,0))   <- as written in B220  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=16.22237666
    C:I  =C218/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C220  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=16.22237666, D=32.37113252, E=5.122114167, F=5.350531431, G=15.82411963, H=13.89097801, I=12.80855609
[221] A="% change in cost-effectiveness from leverage and funging"
    B  =index(A221:I,,match($A$3,$A$1:$I$1,0))   <- as written in B221  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2284125914
    C:I  =(C220-C114)/C114   <- as written in C221  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2284125914, D=0.2532450565, E=0.1542282173, F=0.2028171744, G=0.2950285459, H=0.245444161, I=0.2126780788
```
