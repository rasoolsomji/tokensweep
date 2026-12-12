# END Fund

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - END Fund" | B="Active" | C="Overall" | D="Ethiopia" | E="Angola" | F="DRC" | G="Rwanda" | H="Zimbabwe"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C11   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:AAJ7,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:H7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:H  entered values: D=0.358531325, E=0.2622970794, F=0.2040497283, G=0.08963865898, H=0.08548320821  fmt 0%
[8] A="Percentage of total costs covered by The END Fund" [note]
    B  =index(A8:AAJ8,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3329512957
    C  =SUMPRODUCT(D8:H8,$D$7:$H$7)/sum($D$7:$H$7)   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3329512957
    D:H  entered values: D=0.3329512957, E=0.3329512957, F=0.3329512957, G=0.3329512957, H=0.3329512957  fmt 0%
[9] A="Percentage of total costs covered by other philanthropic actors" [note]
    B  =index(A9:AAJ9,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.241700568
    C  =SUMPRODUCT(D9:H9,$D$7:$H$7)/sum($D$7:$H$7)   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.241700568
    D:H  entered values: D=0.241700568, E=0.241700568, F=0.241700568, G=0.241700568, H=0.241700568  fmt 0%
[10] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B  =index(A10:AAJ10,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =SUMPRODUCT(D10:H10,$D$7:$H$7)/sum($D$7:$H$7)   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0
    D:H  entered values: D=0, E=0, F=0, G=0, H=0  fmt 0%
[11] A="Percentage of total costs covered by domestic governments (government in-kind costs)" [note]
    B  =index(A11:AAJ11,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3
    C  =SUMPRODUCT(D11:H11,$D$7:$H$7)/sum($D$7:$H$7)   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:H  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3  fmt 0%
[12] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A12:AAJ12,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1253481362
    C  =SUMPRODUCT(D12:H12,$D$7:$H$7)/sum($D$7:$H$7)   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1253481362
    D:H  entered values: D=0.1253481362, E=0.1253481362, F=0.1253481362, G=0.1253481362, H=0.1253481362  fmt 0%
[14] A="Number of children dewormed per year with hypothetical donation (The END Fund)"
[16] A="Donation to The END Fund (arbitrary size)" [note]
    B  =index(A16:AAJ16,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:H  =$C$16*D7   <- as written in D16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=35853.1325, E=26229.70794, F=20404.97283, G=8963.865898, H=8548.320821
[17] A="Total spending by all contributors" [note]
    B  =index(A17:AAJ17,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B17  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=300344.2284
    C  =sum(D17:H17)   <- as written in C17  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=300344.2284
    D:H  =D16/D8   <- as written in D17  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=107682.8142, E=78779.41393, F=61285.1582, G=26922.45386, H=25674.38821
[18] A="Proportion of deworming going to children — END Fund" [note]
    B  =index(A18:AAJ18,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B18  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.8511219285
    C  ='SCI Foundation'!C17   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.8511219285
    D:H  =C18   <- as written in D18  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.8511219285, E=0.8511219285, F=0.8511219285, G=0.8511219285, H=0.8511219285
[19] A="Worm intensity adjustment — END Fund" [note]
    B  =index(A19:AAJ19,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.06223066603
    C  =sumproduct(D7:H7,D19:H19)   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.06223066603
    D:H  entered values: D=0.02762653119, E=0.09041218264, F=0.07992333506, G=0.08330269344, H=0.05656504137  fmt 0.0%
[20] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A20:AAJ20,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1491343933
    C:H  ='Deworm the World'!C26   <- as written in C20  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1491343933, D=0.1491343933, E=0.1491343933, F=0.1491343933, G=0.1491343933, H=0.1491343933
[21] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — END Fund"
    B  =index(A21:AAJ21,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B21  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: B=0.007899035049
    C:H  =C19*C18*C20   <- as written in C21  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.007899035049, D=0.003506678493, E=0.0114761587, F=0.010144793, G=0.0105737402, H=0.007179888515
[22] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A22:AAJ22,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZU$28,match($A22,'Moral weights'!$A$1:$A$28,0),match('Deworm the World'!B$1,'Moral weights'!$A$1:$ZU$1,0))   <- as written in C22  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:H  =C22   <- as written in D22  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[23] A="Units of value from each year of deworming — END Fund"
    B  =index(A23:AAJ23,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: B=0.01139589869
    C:H  =(C21*C22)   <- as written in C23  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: C=0.01139589869, D=0.005059067672, E=0.01655659725, F=0.01463584255, G=0.01525468255, H=0.01035838955
[24] A="Cost per person dewormed (per year) — END Fund" [note]
    B  =index(A24:AAJ24,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B24  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.805121139
    C  entered values: C=0.805121139  fmt "$"#,##0.00
    D:H  =$C24   <- as written in D24  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=0.805121139, E=0.805121139, F=0.805121139, G=0.805121139, H=0.805121139
[25] A="Total number of children dewormed (per year) — END Fund"
    B  =index(A25:AAJ25,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B25  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=373042.2837
    C  =sum(D25:H25)   <- as written in C25  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=373042.2837
    D:H  =D17/D24   <- as written in D25  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=133747.3443, E=97847.90153, F=76119.17665, G=33439.01006, H=31888.85121
[26]
    B  =index(A26:AAJ26,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B26  fmt #,##0.0000
        values: B=
[27] A="Initial results"
[29] A="Total units of value generated"
    B  =index(A29:AAJ29,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B29  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4251.152074
    C:H  =C23*C25   <- as written in C29  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=4251.152074, D=676.6368656, E=1620.028297, F=1114.068284, G=510.1014833, H=330.3171433
[30] A="Units of value generated per dollar spent"
    B  =index(A30:AAJ30,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B30  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01415426591
    C:H  =C29/C17   <- as written in C30  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01415426591, D=0.006283610536, E=0.020564107, F=0.01817843531, G=0.018947065, H=0.0128656286
[32] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C32:AK32,,match($A$3,$C$1:$AK$1,0))   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.114317738
    C:H  =C30/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C32  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=4.114317738, D=1.826500254, E=5.977510294, F=5.284050712, G=5.507473584, H=3.739740676
[34] A="Intuition check"
[36] A="Aggregate adjustment to Miguel and Kremer development effect — END Fund"
    B  =index(A36:AAJ36,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B36  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.004732642152
    C  =product('Deworm the World'!C11:C13,C19)   <- as written in C36  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.004732642152
    D:H  =product('Deworm the World'!$C$11:$C$13,D19)   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.002100997697, E=0.00687584649, F=0.006078169631, G=0.006335169836, H=0.004301771396
[38] A="Downside adjustments — END Fund" [note]
[40] A="Risk of wastage"
[41] A="Double treatment" [note]
    B  =index(C41:AJ41,,match($A$3,$C$1:$AJ$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C41   <- as written in D41  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[42] A="Ineffective goods" [note]
    B  =index(C42:AJ42,,match($A$3,$C$1:$AJ$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C42   <- as written in D42  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[43] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C43:AJ43,,match($A$3,$C$1:$AJ$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C43   <- as written in D43  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[44] A="Total adjustment for risk of wastage"
    B  =index(C44:AJ44,,match($A$3,$C$1:$AJ$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:H  =SUM(C41:C43)   <- as written in C44  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[46] A="Quality of monitoring and evaluation"
    B  =index(C46:AJ46,,match($A$3,$C$1:$AJ$1,0))   <- as written in B46  fmt 0%
        values: B=
[47] A="Misappropriation without monitoring results" [note]
    B  =index(C47:AJ47,,match($A$3,$C$1:$AJ$1,0))   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07
    C  entered values: C=0.07  fmt 0%
    D:H  =$C47   <- as written in D47  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.07, E=0.07, F=0.07, G=0.07, H=0.07
[48] A="False monitoring results" [note]
    B  =index(C48:AJ48,,match($A$3,$C$1:$AJ$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:H  =$C48   <- as written in D48  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1
[49] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C49:AJ49,,match($A$3,$C$1:$AJ$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.17
    C:H  =sum(C46:C48)   <- as written in C49  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.17, D=0.17, E=0.17, F=0.17, G=0.17, H=0.17
[51] A="Confidence in funds being used for intended purpose"
[52] A="Change of priorities" [note]
    B  =index(C52:AJ52,,match($A$3,$C$1:$AJ$1,0))   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C52   <- as written in D52  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[53] A="Non-funding bottlenecks" [note]
    B  =index(C53:AJ53,,match($A$3,$C$1:$AJ$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C53   <- as written in D53  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[54] A="Within-org fungibility" [note]
    B  =index(C54:AJ54,,match($A$3,$C$1:$AJ$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:H  =$C54   <- as written in D54  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0
[55] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C55:AJ55,,match($A$3,$C$1:$AJ$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:H  =sum(C52:C54)   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[57] A="Total downside adjustment factor"
    B  =index(C57:AJ57,,match($A$3,$C$1:$AJ$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.83
    C:H  =1-sum(C44,C49,C55)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.83, D=0.83, E=0.83, F=0.83, G=0.83, H=0.83
[59] A="Results after downside adjustments"
[61] A="Total units of value generated"
    B  =index(A61:AAJ61,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B61  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3528.456221
    C  =sum(D61:H61)   <- as written in C61  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3528.456221
    D:H  =D29*D57   <- as written in D61  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=561.6085984, E=1344.623487, F=924.6766758, G=423.3842311, H=274.1632289
[62] A="Units of value per dollar spent"
    B  =index(A62:AAJ62,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B62  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01174804071
    C:H  =C61/C17   <- as written in C62  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01174804071, D=0.005215396745, E=0.01706820881, F=0.01508810131, G=0.01572606395, H=0.01067847174
[63] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C63:AK63,,match($A$3,$C$1:$AK$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=3.414883723
    C:H  =C62/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C63  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=3.414883723, D=1.515995211, E=4.961333544, F=4.385762091, G=4.571203075, H=3.103984761
[65] A="Inclusion/exclusion — Deworming"
[66] A="Included effects"
[67]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A67; the stored result is all the export keeps
        values: A=Developmental effects
[69] A="Adjustments for excluded effects"
[70]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A70; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C70:AI70,,match($A$3,$C$1:$AI$1,0))   <- as written in B70  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A70),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A70)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C70  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:H  =$C70   <- as written in D70  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008
[71]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=HIV reduction
    B  =index(C71:AI71,,match($A$3,$C$1:$AI$1,0))   <- as written in B71  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A71),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A71)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C71  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:H  =$C71   <- as written in D71  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[72]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A72; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Possible increases in diseases of afflue…
    B  =index(C72:AI72,,match($A$3,$C$1:$AI$1,0))   <- as written in B72  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A72),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A72)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C72  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:H  =$C72   <- as written in D72  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[73]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A73; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Averted mortality
    B  =index(C73:AI73,,match($A$3,$C$1:$AI$1,0))   <- as written in B73  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A73),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A73)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C73  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.035
    D:H  =$C73   <- as written in D73  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035
[74]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term anemia effects
    B  =index(C74:AI74,,match($A$3,$C$1:$AI$1,0))   <- as written in B74  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A74),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A74)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C74  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:H  =$C74   <- as written in D74  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[75]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A75; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Investment of income increases
    B  =index(C75:AI75,,match($A$3,$C$1:$AI$1,0))   <- as written in B75  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A75),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A75)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C75  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.1
    D:H  =$C75   <- as written in D75  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1
[76]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A76; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B  =index(C76:AI76,,match($A$3,$C$1:$AI$1,0))   <- as written in B76  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A76),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A76)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C76  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.04
    D:H  =$C76   <- as written in D76  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[77]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A77; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Other NTD prevention (relevant to Sights…
    B  =index(C77:AI77,,match($A$3,$C$1:$AI$1,0))   <- as written in B77  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A77),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A77)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C77  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.14
    D:H  =$C77   <- as written in D77  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14
[78]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Drug resistance
    B  =index(C78:AI78,,match($A$3,$C$1:$AI$1,0))   <- as written in B78  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A78),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A78)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C78  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.04
    D:H  =$C78   <- as written in D78  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Unprogrammed deworming
    B  =index(C79:AI79,,match($A$3,$C$1:$AI$1,0))   <- as written in B79  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A79),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A79)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C79  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.14
    D:H  =$C79   <- as written in D79  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14
[80]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A80; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Marginal funding goes to lower priority …
    B  =index(C80:AI80,,match($A$3,$C$1:$AI$1,0))   <- as written in B80  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A80),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A80)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C80  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:H  =$C80   <- as written in D80  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[81]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A81; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=General equilibrium effects
    B  =index(C81:AI81,,match($A$3,$C$1:$AI$1,0))   <- as written in B81  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A81),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A81)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C81  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.03
    D:H  =$C81   <- as written in D81  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03
[82]
    B  =index(C82:AI82,,match($A$3,$C$1:$AI$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A82),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A82)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C82  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:H  =$C82   <- as written in D82  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=
[83] A="Total adjustment factor for excluded effects"
    B  =index(C83:AI83,,match($A$3,$C$1:$AI$1,0))   <- as written in B83  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:H  =1+sum(C69:C82)   <- as written in C83  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213
[84] A="Checksum"
    B  =index(C84:AI84,,match($A$3,$C$1:$AI$1,0))   <- as written in B84  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:H  =if(C83=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C84  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK
[86] A="Results after adjustments for excluded effects"
[88] A="Total units of value generated"
    B  =index(A88:AAJ88,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B88  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4280.017396
    C  =sum(D88:H88)   <- as written in C88  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4280.017396
    D:H  =D61*D83   <- as written in D88  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=681.2312299, E=1631.028289, F=1121.632808, G=513.5650724, H=332.5599967
[89] A="Units of value per dollar spent"
    B  =index(A89:AAJ89,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01425037338
    C:H  =C88/C17   <- as written in C89  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01425037338, D=0.006326276251, E=0.02070373729, F=0.01830186689, G=0.01907571557, H=0.01295298622
[90] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C90:AK90,,match($A$3,$C$1:$AK$1,0))   <- as written in B90  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.142253956
    C:H  =C89/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C90  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=4.142253956, D=1.838902191, E=6.018097589, F=5.319929416, G=5.54486933, H=3.765133515
[92] A="Leverage/Funging adjustment" [note]
[94] A="Cost per treatment breakdown:" [note]
[95] A="The END Fund"
    B  =index(A95:AAJ95,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B95  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2680661265
    C:H  =C8*C$24   <- as written in C95  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2680661265, D=0.2680661265, E=0.2680661265, F=0.2680661265, G=0.2680661265, H=0.2680661265
[96] A="Other philanthropic actors"
    B  =index(A96:AAJ96,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.1945982366
    C:H  =C9*C$24   <- as written in C96  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.1945982366, D=0.1945982366, E=0.1945982366, F=0.1945982366, G=0.1945982366, H=0.1945982366
[97] A="Government financial costs"
    B  =index(A97:AAJ97,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0
    C:H  =C10*C$24   <- as written in C97  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0
[98] A="Government in-kind costs"
    B  =index(A98:AAJ98,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2415363417
    C:H  =C11*C$24   <- as written in C98  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2415363417, D=0.2415363417, E=0.2415363417, F=0.2415363417, G=0.2415363417, H=0.2415363417
[99] A="Donated drug costs"
    B  =index(A99:AAJ99,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B99  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.1009204342
    C:H  =C12*C$24   <- as written in C99  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.1009204342, D=0.1009204342, E=0.1009204342, F=0.1009204342, G=0.1009204342, H=0.1009204342
[100] A="Total costs"
    B  =index(A100:AAJ100,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B100  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.805121139
    C:H  =sum(C95:C99)   <- as written in C100  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.805121139, D=0.805121139, E=0.805121139, F=0.805121139, G=0.805121139, H=0.805121139
[101] A="CHECKSUM"
    C:H  =(C100-C24)/C100   <- as written in C101  fmt 0.00%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[103] A="Total expenditure attributable to different actors:"
[104] A="The END Fund"
    B  =index(A104:AAJ104,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B104  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:H  =C16   <- as written in C104  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=35853.1325, E=26229.70794, F=20404.97283, G=8963.865898, H=8548.320821
[105] A="Other philanthropic actors"
    B  =index(A105:AAJ105,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=72593.3706
    C  =sum(D105:H105)   <- as written in C105  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=72593.3706
    D:H  =D9*D17   <- as written in D105  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=26026.99735, E=19041.0291, F=14812.65755, G=6507.172392, H=6205.514214
[106] A="Government financial costs"
    B  =index(A106:AAJ106,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B106  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D106:H106)   <- as written in C106  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:H  =(D97/D95)*D104   <- as written in D106  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0
[107] A="Government in-kind costs"
    B  =index(A107:AAJ107,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B107  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=90103.26851
    C  =sum(D107:H107)   <- as written in C107  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=90103.26851
    D:H  =(D98/D95)*D104   <- as written in D107  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=32304.84425, E=23633.82418, F=18385.54746, G=8076.736159, H=7702.316463
[108] A="Donated drug costs"
    B  =index(A108:AAJ108,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=37647.58925
    C  =sum(D108:H108)   <- as written in C108  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=37647.58925
    D:H  =(D99/D95)*D104   <- as written in D108  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=13497.84006, E=9874.852708, F=7681.980358, G=3374.679414, H=3218.23671
[109] A="Total expenditure"
    B  =index(A109:AAJ109,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B109  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=300344.2284
    C:H  =sum(C104:C108)   <- as written in C109  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=300344.2284, D=107682.8142, E=78779.41393, F=61285.1582, G=26922.45386, H=25674.38821
[111] A="Upstream / downstream expenditure"
[112] A="Expenditure causally upstream of our donation" [note]
    B  =index(A112:AAJ112,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B112  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=172593.3706
    C  =sum(D112:H112)   <- as written in C112  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=172593.3706
    D:H  =sum(D104:D106)   <- as written in D112  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=61880.12985, E=45270.73704, F=35217.63038, G=15471.03829, H=14753.83504
[113] A="Expenditure causally downstream of our donation" [note]
    B  =index(A113:AAJ113,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=127750.8578
    C:H  =C107+C108   <- as written in C113  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=127750.8578, D=45802.6843, E=33508.67689, F=26067.52782, G=11451.41557, H=10920.55317
[115] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[116] A="Domestic government financial costs"
    B  =index(A116:R116,,match($A$3,$A$1:$R$1,0))   <- as written in B116  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:H  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C116  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507
[117] A="Domestic government in-kind costs"
    B  =index(A117:R117,,match($A$3,$A$1:$R$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:H  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C117  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507
[118] A="Donated drug costs"
    B  =index(A118:R118,,match($A$3,$A$1:$R$1,0))   <- as written in B118  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00524276989
    C:H  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$34   <- as written in C118  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00524276989, D=0.00524276989, E=0.00524276989, F=0.00524276989, G=0.00524276989, H=0.00524276989
[120] A="Probability of scenarios in absence of philanthropic spending"
[121] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A121:AAJ121,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B121  fmt 0%
        values: B=0.2
    C:H  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[122] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A122:AAJ122,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B122  fmt 0%
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[123] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A123:AAJ123,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B123  fmt 0%
        values: B=0.8
    C:H  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[125] A="What fraction of the program would still happen?"
[126] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A126:AAJ126,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B126  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:H  =1   <- as written in C126  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1
[127] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A127:AAJ127,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B127  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:H  =C106/C112   <- as written in C127  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[128] A="Scenario 4: Distributions would go unfunded"
    B  =index(A128:AAJ128,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B128  fmt 0%
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[130] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[131] A="Scenario 1: Government costs would replace philanthropic costs"
[132] A="Government financial"
    B  =index(A132:AAJ132,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B132  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=172593.3706
    C  =sum(D132:H132)   <- as written in C132  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=172593.3706
    D:H  =sum(D104:D105)   <- as written in D132  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=61880.12985, E=45270.73704, F=35217.63038, G=15471.03829, H=14753.83504
[133] A="Government in-kind"
    B  =index(A133:AAJ133,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B133  fmt "$"#,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[134] A="Donated drugs"
    B  =index(A134:AAJ134,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B134  fmt "$"#,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[136] A="Scenario 3: Government financial costs would stay the same"
[137] A="Government financial"
    B  =index(A137:AAJ137,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B137  fmt "$"#,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[138] A="Government in-kind" [note]
    B  =index(A138:AAJ138,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B138  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-90103.26851
    C  =sum(D138:H138)   <- as written in C138  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-90103.26851
    D:H  =(D107-D127*D107)*-1   <- as written in D138  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-32304.84425, E=-23633.82418, F=-18385.54746, G=-8076.736159, H=-7702.316463
[139] A="Donated drugs" [note]
    B  =index(A139:AAJ139,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B139  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-37647.58925
    C  =sum(D139:H139)   <- as written in C139  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-37647.58925
    D:H  =(D108-D108*D127)*-1   <- as written in D139  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-13497.84006, E=-9874.852708, F=-7681.980358, G=-3374.679414, H=-3218.23671
[141] A="Scenario 4: Distributions would go unfunded"
[142] A="Government financial"
    B  =index(A142:AAJ142,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B142  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D142:H142)   <- as written in C142  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:H  =-D106   <- as written in D142  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0
[143] A="Government in-kind" [note]
    B  =index(A143:AAJ143,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B143  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-90103.26851
    C  =sum(D143:H143)   <- as written in C143  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-90103.26851
    D:H  =-D107   <- as written in D143  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-32304.84425, E=-23633.82418, F=-18385.54746, G=-8076.736159, H=-7702.316463
[144] A="Donated drugs" [note]
    B  =index(A144:AAJ144,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B144  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-37647.58925
    C  =sum(D144:H144)   <- as written in C144  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-37647.58925
    D:H  =-D108   <- as written in D144  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-13497.84006, E=-9874.852708, F=-7681.980358, G=-3374.679414, H=-3218.23671
[146] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[147] A="Scenario 1: Government costs would replace philanthropic costs"
[148] A="Government financial"
    B  =index(A148:AAJ148,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B148  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=2442.932462
    C  =sum(D148:H148)   <- as written in C148  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=2442.932462
    D  =D132*D$30   <- as written in D148  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=388.8306359
    E:H  =E132*E30   <- as written in E148  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=930.9522804, F=640.2014158, G=293.1307681, H=189.817362
[149] A="Government in-kind"
    B  =index(A149:AAJ149,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B149  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D149:H149)   <- as written in C149  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D133*D$30   <- as written in D149  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[150] A="Donated drugs"
    B  =index(A150:AAJ150,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B150  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D150:H150)   <- as written in C150  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D134*D$30   <- as written in D150  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[152] A="Scenario 3: Government financial costs would stay the same"
[153] A="Government financial"
    B  =index(A153:AAJ153,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B153  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D153:H153)   <- as written in C153  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D137*D$30   <- as written in D153  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[154] A="Government in-kind"
    B  =index(A154:AAJ154,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B154  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1275.345622
    C  =sum(D154:H154)   <- as written in C154  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1275.345622
    D:H  =D138*D$30   <- as written in D154  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-202.9910597, E=-486.0084892, F=-334.2204852, G=-153.030445, H=-99.09514299
[155] A="Donated drugs"
    B  =index(A155:AAJ155,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-532.8739892
    C  =sum(D155:H155)   <- as written in C155  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-532.8739892
    D:H  =D139*D$30   <- as written in D155  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-84.81516999, E=-203.0675277, F=-139.646383, G=-63.94027021, H=-41.40463827
[157] A="Scenario 4: Distributions would go unfunded"
[158] A="Government financial"
    B  =index(A158:AAJ158,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B158  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D158:H158)   <- as written in C158  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D142*D$89   <- as written in D158  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[159] A="Government in-kind"
    B  =index(A159:AAJ159,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B159  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1284.005219
    C  =sum(D159:H159)   <- as written in C159  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1284.005219
    D:H  =D143*D$89   <- as written in D159  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-204.369369, E=-489.3084868, F=-336.4898423, G=-154.0695217, H=-99.76799901
[160] A="Donated drugs"
    B  =index(A160:AAJ160,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B160  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-536.4922036
    C  =sum(D160:H160)   <- as written in C160  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-536.4922036
    D:H  =D144*D$89   <- as written in D160  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-85.391065, E=-204.4463562, F=-140.594582, G=-64.37442465, H=-41.68577577
[163] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[164] A="Scenario 1: Government costs would replace philanthropic costs"
[165] A="Government financial"
    B  =index(A165:AAJ165,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B165  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-617.4841102
    C  =sum(D165:H165)   <- as written in C165  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-617.4841102
    D:H  =-D132*D116   <- as written in D165  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-221.3873962, E=-161.9642787, F=-125.9974649, G=-55.35044758, H=-52.78452276
[166] A="Government in-kind"
    B  =index(A166:AAJ166,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B166  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D166:H166)   <- as written in C166  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D133*D117   <- as written in D166  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[167] A="Donated drugs"
    B  =index(A167:AAJ167,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D167:H167)   <- as written in C167  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D134*D118   <- as written in D167  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[169] A="Scenario 3: Government financial costs would stay the same"
[170] A="Government financial"
    B  =index(A170:AAJ170,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D170:H170)   <- as written in C170  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D137*D116   <- as written in D170  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[171] A="Government in-kind"
    B  =index(A171:AAJ171,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=322.3607975
    C  =sum(D171:H171)   <- as written in C171  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=322.3607975
    D:H  =-D138*D117   <- as written in D171  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=115.5764438, E=84.5542957, F=65.77763314, G=28.89598959, H=27.55643517
[172] A="Donated drugs"
    B  =index(A172:AAJ172,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=197.3776474
    C  =sum(D172:H172)   <- as written in C172  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=197.3776474
    D:H  =-D139*D118   <- as written in D172  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=70.76606944, E=51.77158045, F=40.27485532, G=17.69266762, H=16.87247453
[173]
    B  =index(A173:AAJ173,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B173  fmt #,##0
        values: B=
[174] A="Scenario 4: Distributions would go unfunded"
[175] A="Government financial"
    B  =index(A175:AAJ175,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D175:H175)   <- as written in C175  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D142*D116   <- as written in D175  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[176] A="Government in-kind"
    B  =index(A176:AAJ176,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=322.3607975
    C  =sum(D176:H176)   <- as written in C176  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=322.3607975
    D:H  =-D143*D117   <- as written in D176  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=115.5764438, E=84.5542957, F=65.77763314, G=28.89598959, H=27.55643517
[177] A="Donated drugs"
    B  =index(A177:AAJ177,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=197.3776474
    C  =sum(D177:H177)   <- as written in C177  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=197.3776474
    D:H  =-D144*D118   <- as written in D177  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=70.76606944, E=51.77158045, F=40.27485532, G=17.69266762, H=16.87247453
[180] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[181] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A181:AAJ181,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1825.448352
    C  =sum(D181:H181)   <- as written in C181  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1825.448352
    D:H  =sum(D148:D150,D165:D167)   <- as written in D181  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=167.4432397, E=768.9880017, F=514.2039509, G=237.7803205, H=137.0328393
[182] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A182:AAJ182,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B182  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1288.481166
    C  =sum(D182:H182)   <- as written in C182  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1288.481166
    D:H  =sum(D153:D155,D170:D172)   <- as written in D182  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-101.4637164, E=-552.7501407, F=-367.8143798, G=-170.382058, H=-96.07087157
[183] A="Scenario 4: Distributions would go unfunded"
    B  =index(A183:AAJ183,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B183  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1300.758978
    C  =sum(D183:H183)   <- as written in C183  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1300.758978
    D:H  =sum(D158:D160,D175:D177)   <- as written in D183  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-103.4179207, E=-557.4289669, F=-371.0319358, G=-171.8552891, H=-97.02486509
[185] A="Net units of value created by philanthropic spending"
[186] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A186:AAJ186,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B186  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=634.0716216
    C  =sum(D186:H186)   <- as written in C186  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=634.0716216
    D:H  =sum(D$8:D$9)*D$88-D181   <- as written in D186  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=224.0275562, E=168.2854447, F=130.3444326, G=57.3408055, H=54.07338265
[187] A="Scenario 2: Government financial costs would stay the same"
    B  =index(A187:AAJ187,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B187  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3748.00114
    C  =sum(D187:H187)   <- as written in C187  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3748.00114
    D:H  =sum(D$8:D$9)*D$88-D182   <- as written in D187  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=492.9345123, E=1490.023587, F=1012.362763, G=465.503184, H=287.1770935
[188] A="Scenario 4: Distributions would go unfunded"
    B  =index(A188:AAJ188,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B188  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3760.278951
    C  =sum(D188:H188)   <- as written in C188  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3760.278951
    D:H  =sum(D$8:D$9)*D$88-D183   <- as written in D188  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=494.8887166, E=1494.702413, F=1015.580319, G=466.9764152, H=288.131087
[189] A="Overall"
    B  =index(A189:Y189,,match($A$3,$A$1:$Y$1,0))   <- as written in B189  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3135.037485
    C  =sum(D189:H189)   <- as written in C189  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3135.037485
    D:H  =SUMPRODUCT(D186:D188,D121:D123)   <- as written in D189  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=440.7164845, E=1229.41902, F=838.5331419, G=385.0492932, H=241.3195461
[191] A="Results after leverage / funging"
[192] A="Total units of value generated, after accounting for leverage and funging"
    B  =index(A192:AAJ192,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B192  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3135.037485
    C:H  =C189   <- as written in C192  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3135.037485, D=440.7164845, E=1229.41902, F=838.5331419, G=385.0492932, H=241.3195461
[193] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A193:AAJ193,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B193  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.0181642984
    C:H  =C192/sum(C104:C105)   <- as written in C193  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.0181642984, D=0.007122100189, E=0.02715703565, F=0.02381003869, G=0.02488839378, H=0.01635639449
[194] A="Cost per outcome as good as: averting the death of an individual under 5" [note]
    B  =index(A194:AAJ194,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B194  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5505.304846
    C:H  =index('Moral weights'!$A$1:$ZU$28,match("Value assigned to averting the death of an individual under 5",'Moral weights'!$A$1:$A$28,0),match($B1,'Moral weights'!$A$1:$ZU1,0))/C193   <- as written in C194  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=5505.304846, D=14040.8022, E=3682.287025, F=4199.909177, G=4017.93707, H=6113.816834
[196] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(A196:AAJ196,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B196  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.279941437
    C:H  =C193/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C196  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=5.279941437, D=2.070229804, E=7.893922169, F=6.921027564, G=7.23448045, H=4.754425586
[197] A="% change in cost-effectiveness from leverage and funging"
    B  =index(A197:AAJ,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B197  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2746542085
    C:H  =(C196-C90)/C90   <- as written in C197  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2746542085, D=0.1257965833, E=0.3116972686, F=0.3009622915, G=0.3047161294, H=0.2627508603
```
