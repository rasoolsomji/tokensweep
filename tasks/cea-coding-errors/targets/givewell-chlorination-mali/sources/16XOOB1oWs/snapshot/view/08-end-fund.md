# END Fund

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - END Fund" | B="Active" | C="Overall" | D="Ethiopia" | E="Angola" | F="DRC" | G="Rwanda" | H="Zimbabwe"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C10   <- as written in A3  fmt 0.0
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
    C  =SUMPRODUCT(D8:H8,$D$17:$H$17)/sum($D$17:$H$17)   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3329512957
    D:H  entered values: D=0.3329512957, E=0.3329512957, F=0.3329512957, G=0.3329512957, H=0.3329512957  fmt 0%
[9] A="Percentage of total costs covered by other philanthropic actors" [note]
    B  =index(A9:AAJ9,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.241700568
    C  =SUMPRODUCT(D9:H9,$D$17:$H$17)/sum($D$17:$H$17)   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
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
    C  =SUMPRODUCT(D11:H11,$D$17:$H$17)/sum($D$17:$H$17)   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:H  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3  fmt 0%
[12] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A12:AAJ12,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1253481362
    C  =SUMPRODUCT(D12:H12,$D$17:$H$17)/sum($D$17:$H$17)   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0%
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
        values: B=0.7862707986
    C  ='SCI Foundation'!C17   <- as written in C18  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.7862707986
    D:H  =C18   <- as written in D18  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.7862707986, E=0.7862707986, F=0.7862707986, G=0.7862707986, H=0.7862707986
[19] A="Worm burden adjustment — END Fund" [note]
    B  =index(A19:AAJ19,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.08346470165
    C  =sumproduct(D7:H7,D19:H19)   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.08346470165
    D:H  entered values: D=0.02131515745, E=0.178456373, F=0.07502395246, G=0.05670895852, H=0.1008622936  fmt 0.0%
[20] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A20:AAJ20,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.2291896943
    C:H  ='Deworm the World'!$C$25   <- as written in C20  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943
[21] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — END Fund"
    B  =index(A21:AAJ21,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B21  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: B=0.01504077024
    C:H  =C19*C18*C20   <- as written in C21  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.01504077024, D=0.003841101443, E=0.03215875995, F=0.01351970365, G=0.01021924717, H=0.01817590616
[22] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A22:AAJ22,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A22,'Moral weights and discount rate'!$A$1:$A$35,0),match('Deworm the World'!B$1,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in C22  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:H  =C22   <- as written in D22  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041
[23] A="Units of value from each year of deworming — END Fund"
    B  =index(A23:AAJ23,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: B=0.02169924464
    C:H  =(C21*C22)   <- as written in C23  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: C=0.02169924464, D=0.005541538004, E=0.0463952835, F=0.01950480941, G=0.01474325721, H=0.02622228968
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
        values: B=8094.735776
    C:H  =C23*C25   <- as written in C29  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=8094.735776, D=741.1659912, E=4539.681132, F=1484.690033, G=492.9999261, H=836.1986939
[30] A="Units of value generated per dollar spent"
    B  =index(A30:AAJ30,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B30  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.02695152765
    C:H  =C29/C17   <- as written in C30  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.02695152765, D=0.006882862386, E=0.05762522092, F=0.02422593131, G=0.0183118496, H=0.03256937174
[32] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C32:AK32,,match($A$3,$C$1:$AK$1,0))   <- as written in B32  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=7.835106229
    C:H  =C30/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C32  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=7.835106229, D=2.000923979, E=16.75228704, F=7.042745324, G=5.323456568, H=9.468275443
[34] A="Intuition check"
[36] A="Aggregate adjustment to Miguel and Kremer development effect — END Fund"
    B  =index(A36:AAJ36,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B36  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.009765370093
    C  =product('Deworm the World'!C11:C12,C19)   <- as written in C36  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.009765370093
    D:H  =product('Deworm the World'!$C$11:$C$12,D19)   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.002493873422, E=0.02087939564, F=0.008777802437, G=0.006634948147, H=0.01180088835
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
        values: B=6718.630694
    C  =sum(D61:H61)   <- as written in C61  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6718.630694
    D:H  =D29*D57   <- as written in D61  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=615.1677727, E=3767.935339, F=1232.292728, G=409.1899387, H=694.0449159
[62] A="Units of value per dollar spent"
    B  =index(A62:AAJ62,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B62  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.02236976795
    C:H  =C61/C17   <- as written in C62  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.02236976795, D=0.00571277578, E=0.04782893337, F=0.02010752299, G=0.01519883517, H=0.02703257855
[63] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C63:AK63,,match($A$3,$C$1:$AK$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=6.50313817
    C:H  =C62/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C63  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=6.50313817, D=1.660766903, E=13.90439824, F=5.845478619, G=4.418468951, H=7.858668618
[65] A="Inclusion/exclusion — Deworming"
[66] A="Included effects"
[67]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A67; the stored result is all the export keeps
        values: A=Developmental effects
[69] A="Adjustments for excluded effects"
[70]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Excluded")   <- Google-only formula recovered from the export wrapper, as in A70; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C70:AI70,,match($A$3,$C$1:$AI$1,0))   <- as written in B70  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A70),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A70)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C70  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:H  =$C70   <- as written in D70  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008
[71] A="HIV reduction"
    B  =index(C71:AI71,,match($A$3,$C$1:$AI$1,0))   <- as written in B71  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A71),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A71)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C71  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:H  =$C71   <- as written in D71  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06
[72] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(C72:AI72,,match($A$3,$C$1:$AI$1,0))   <- as written in B72  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A72),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A72)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C72  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:H  =$C72   <- as written in D72  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[73] A="Averted mortality"
    B  =index(C73:AI73,,match($A$3,$C$1:$AI$1,0))   <- as written in B73  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A73),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A73)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C73  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:H  =$C73   <- as written in D73  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035
[74] A="Short-term anemia effects"
    B  =index(C74:AI74,,match($A$3,$C$1:$AI$1,0))   <- as written in B74  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A74),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A74)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C74  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:H  =$C74   <- as written in D74  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09
[75] A="Investment of income increases"
    B  =index(C75:AI75,,match($A$3,$C$1:$AI$1,0))   <- as written in B75  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A75),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A75)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C75  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:H  =$C75   <- as written in D75  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1
[76] A="Non-income long-run benefits of deworming"
    B  =index(C76:AI76,,match($A$3,$C$1:$AI$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A76),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A76)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C76  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:H  =$C76   <- as written in D76  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04
[77] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B  =index(C77:AI77,,match($A$3,$C$1:$AI$1,0))   <- as written in B77  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A77),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A77)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C77  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14
    D:H  =$C77   <- as written in D77  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14
[78] A="Drug resistance"
    B  =index(C78:AI78,,match($A$3,$C$1:$AI$1,0))   <- as written in B78  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A78),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A78)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C78  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:H  =$C78   <- as written in D78  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04
[79] A="Unprogrammed deworming"
    B  =index(C79:AI79,,match($A$3,$C$1:$AI$1,0))   <- as written in B79  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A79),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A79)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C79  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.14
    D:H  =$C79   <- as written in D79  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14
[80] A="Marginal funding goes to lower priority areas"
    B  =index(C80:AI80,,match($A$3,$C$1:$AI$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A80),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A80)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C80  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:H  =$C80   <- as written in D80  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025
[81] A="General equilibrium effects"
    B  =index(C81:AI81,,match($A$3,$C$1:$AI$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A81),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A81)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C81  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.03
    D:H  =$C81   <- as written in D81  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03
[82]
    B  =index(C82:AI82,,match($A$3,$C$1:$AI$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A82),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A82)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C82  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:H  =$C82   <- as written in D82  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=
[83] A="Total adjustment factor for excluded effects"
    B  =index(C83:AI83,,match($A$3,$C$1:$AI$1,0))   <- as written in B83  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:H  =1+sum(C69:C82)   <- as written in C83  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213
[85] A="Results after adjustments for excluded effects"
[87] A="Total units of value generated"
    B  =index(A87:AAJ87,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B87  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=8149.699032
    C  =sum(D87:H87)   <- as written in C87  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=8149.699032
    D:H  =D61*D83   <- as written in D87  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=746.1985083, E=4570.505566, F=1494.771079, G=496.3473956, H=841.876483
[88] A="Units of value per dollar spent"
    B  =index(A88:AAJ88,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.02713452853
    C:H  =C87/C17   <- as written in C88  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.02713452853, D=0.006929597021, E=0.05801649617, F=0.02439042539, G=0.01843618706, H=0.03279051778
[89] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C89:AK89,,match($A$3,$C$1:$AK$1,0))   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=7.8883066
    C:H  =C88/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C89  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=7.8883066, D=2.014510253, E=16.86603507, F=7.090565564, G=5.359602838, H=9.532565033
[91] A="Leverage/Funging adjustment" [note]
[93] A="Cost per treatment breakdown:" [note]
[94] A="The END Fund"
    B  =index(A94:AAJ94,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B94  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2680661265
    C:H  =C8*C$24   <- as written in C94  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2680661265, D=0.2680661265, E=0.2680661265, F=0.2680661265, G=0.2680661265, H=0.2680661265
[95] A="Other philanthropic actors"
    B  =index(A95:AAJ95,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B95  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.1945982366
    C:H  =C9*C$24   <- as written in C95  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.1945982366, D=0.1945982366, E=0.1945982366, F=0.1945982366, G=0.1945982366, H=0.1945982366
[96] A="Government financial costs"
    B  =index(A96:AAJ96,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0
    C:H  =C10*C$24   <- as written in C96  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0
[97] A="Government in-kind costs"
    B  =index(A97:AAJ97,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2415363417
    C:H  =C11*C$24   <- as written in C97  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2415363417, D=0.2415363417, E=0.2415363417, F=0.2415363417, G=0.2415363417, H=0.2415363417
[98] A="Donated drug costs"
    B  =index(A98:AAJ98,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.1009204342
    C:H  =C12*C$24   <- as written in C98  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.1009204342, D=0.1009204342, E=0.1009204342, F=0.1009204342, G=0.1009204342, H=0.1009204342
[99] A="Total costs"
    B  =index(A99:AAJ99,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B99  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.805121139
    C:H  =sum(C94:C98)   <- as written in C99  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.805121139, D=0.805121139, E=0.805121139, F=0.805121139, G=0.805121139, H=0.805121139
[100] A="CHECKSUM"
    C:H  =(C99-C24)/C99   <- as written in C100  fmt 0.00%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[102] A="Total expenditure attributable to different actors:"
[103] A="The END Fund"
    B  =index(A103:AAJ103,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B103  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:H  =C16   <- as written in C103  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=35853.1325, E=26229.70794, F=20404.97283, G=8963.865898, H=8548.320821
[104] A="Other philanthropic actors"
    B  =index(A104:AAJ104,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B104  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=72593.3706
    C  =sum(D104:H104)   <- as written in C104  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=72593.3706
    D:H  =D9*D17   <- as written in D104  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=26026.99735, E=19041.0291, F=14812.65755, G=6507.172392, H=6205.514214
[105] A="Government financial costs"
    B  =index(A105:AAJ105,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D105:H105)   <- as written in C105  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:H  =(D96/D94)*D103   <- as written in D105  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0
[106] A="Government in-kind costs"
    B  =index(A106:AAJ106,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B106  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=90103.26851
    C  =sum(D106:H106)   <- as written in C106  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=90103.26851
    D:H  =(D97/D94)*D103   <- as written in D106  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=32304.84425, E=23633.82418, F=18385.54746, G=8076.736159, H=7702.316463
[107] A="Donated drug costs"
    B  =index(A107:AAJ107,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B107  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=37647.58925
    C  =sum(D107:H107)   <- as written in C107  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=37647.58925
    D:H  =(D98/D94)*D103   <- as written in D107  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=13497.84006, E=9874.852708, F=7681.980358, G=3374.679414, H=3218.23671
[108] A="Total expenditure"
    B  =index(A108:AAJ108,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B108  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=300344.2284
    C:H  =sum(C103:C107)   <- as written in C108  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=300344.2284, D=107682.8142, E=78779.41393, F=61285.1582, G=26922.45386, H=25674.38821
[110] A="Upstream / downstream expenditure"
[111] A="Expenditure causally upstream of our donation" [note]
    B  =index(A111:AAJ111,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B111  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=172593.3706
    C  =sum(D111:H111)   <- as written in C111  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=172593.3706
    D:H  =sum(D103:D105)   <- as written in D111  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=61880.12985, E=45270.73704, F=35217.63038, G=15471.03829, H=14753.83504
[112] A="Expenditure causally downstream of our donation" [note]
    B  =index(A112:AAJ112,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B112  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=127750.8578
    C:H  =C106+C107   <- as written in C112  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=127750.8578, D=45802.6843, E=33508.67689, F=26067.52782, G=11451.41557, H=10920.55317
[114] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[115] A="Domestic government financial costs"
    B  =index(A115:R115,,match($A$3,$A$1:$R$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:H  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C115  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606
[116] A="Domestic government in-kind costs"
    B  =index(A116:R116,,match($A$3,$A$1:$R$1,0))   <- as written in B116  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:H  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C116  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606
[117] A="Donated drug costs"
    B  =index(A117:R117,,match($A$3,$A$1:$R$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.005443126011
    C:H  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in C117  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011, G=0.005443126011, H=0.005443126011
[119] A="Probability of scenarios in absence of philanthropic spending"
[120] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A120:AAJ120,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B120  fmt 0%
        values: B=0.2
    C:H  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2  fmt 0%
[121] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A121:AAJ121,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B121  fmt 0%
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[122] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A122:AAJ122,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B122  fmt 0%
        values: B=0.8
    C:H  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8  fmt 0%
[124] A="What fraction of the program would still happen?"
[125] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A125:AAJ125,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B125  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:H  =1   <- as written in C125  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1
[126] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A126:AAJ126,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B126  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:H  =C105/C111   <- as written in C126  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0
[127] A="Scenario 4: Distributions would go unfunded"
    B  =index(A127:AAJ127,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B127  fmt 0%
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt 0%
[129] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[130] A="Scenario 1: Government costs would replace philanthropic costs"
[131] A="Government financial"
    B  =index(A131:AAJ131,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=172593.3706
    C  =sum(D131:H131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=172593.3706
    D:H  =sum(D103:D104)   <- as written in D131  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=61880.12985, E=45270.73704, F=35217.63038, G=15471.03829, H=14753.83504
[132] A="Government in-kind"
    B  =index(A132:AAJ132,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B132  fmt "$"#,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[133] A="Donated drugs"
    B  =index(A133:AAJ133,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B133  fmt "$"#,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[135] A="Scenario 3: Government financial costs would stay the same"
[136] A="Government financial"
    B  =index(A136:AAJ136,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B136  fmt "$"#,##0
        values: B=0
    C:H  entered values: C=0, D=0, E=0, F=0, G=0, H=0  fmt "$"#,##0
[137] A="Government in-kind" [note]
    B  =index(A137:AAJ137,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B137  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-90103.26851
    C  =sum(D137:H137)   <- as written in C137  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-90103.26851
    D:H  =(D106-D126*D106)*-1   <- as written in D137  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-32304.84425, E=-23633.82418, F=-18385.54746, G=-8076.736159, H=-7702.316463
[138] A="Donated drugs" [note]
    B  =index(A138:AAJ138,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B138  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-37647.58925
    C  =sum(D138:H138)   <- as written in C138  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-37647.58925
    D:H  =(D107-D107*D126)*-1   <- as written in D138  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-13497.84006, E=-9874.852708, F=-7681.980358, G=-3374.679414, H=-3218.23671
[140] A="Scenario 4: Distributions would go unfunded"
[141] A="Government financial"
    B  =index(A141:AAJ141,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B141  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D141:H141)   <- as written in C141  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:H  =-D105   <- as written in D141  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0
[142] A="Government in-kind" [note]
    B  =index(A142:AAJ142,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B142  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-90103.26851
    C  =sum(D142:H142)   <- as written in C142  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-90103.26851
    D:H  =-D106   <- as written in D142  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-32304.84425, E=-23633.82418, F=-18385.54746, G=-8076.736159, H=-7702.316463
[143] A="Donated drugs" [note]
    B  =index(A143:AAJ143,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B143  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-37647.58925
    C  =sum(D143:H143)   <- as written in C143  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-37647.58925
    D:H  =-D107   <- as written in D143  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-13497.84006, E=-9874.852708, F=-7681.980358, G=-3374.679414, H=-3218.23671
[145] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[146] A="Scenario 1: Government costs would replace philanthropic costs"
[147] A="Government financial"
    B  =index(A147:AAJ147,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B147  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=4651.655001
    C  =sum(D147:H147)   <- as written in C147  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=4651.655001
    D  =D131*D$30   <- as written in D147  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=425.9124182
    E:H  =E131*E30   <- as written in E147  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=2608.736223, F=853.1798947, G=283.3033264, H=480.5231379
[148] A="Government in-kind"
    B  =index(A148:AAJ148,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B148  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D148:H148)   <- as written in C148  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D132*D$30   <- as written in D148  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[149] A="Donated drugs"
    B  =index(A149:AAJ149,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B149  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D149:H149)   <- as written in C149  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D133*D$30   <- as written in D149  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[151] A="Scenario 3: Government financial costs would stay the same"
[152] A="Government financial"
    B  =index(A152:AAJ152,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B152  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D152:H152)   <- as written in C152  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D136*D$30   <- as written in D152  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[153] A="Government in-kind"
    B  =index(A153:AAJ153,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B153  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2428.420733
    C  =sum(D153:H153)   <- as written in C153  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2428.420733
    D:H  =D137*D$30   <- as written in D153  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-222.3497974, E=-1361.904339, F=-445.40701, G=-147.8999778, H=-250.8596082
[154] A="Donated drugs"
    B  =index(A154:AAJ154,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B154  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1014.660043
    C  =sum(D154:H154)   <- as written in C154  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1014.660043
    D:H  =D138*D$30   <- as written in D154  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-92.90377562, E=-569.0405688, F=-186.1031285, G=-61.79662189, H=-104.8159478
[156] A="Scenario 4: Distributions would go unfunded"
[157] A="Government financial"
    B  =index(A157:AAJ157,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B157  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D157:H157)   <- as written in C157  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =D141*D$88   <- as written in D157  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[158] A="Government in-kind"
    B  =index(A158:AAJ158,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B158  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2444.90971
    C  =sum(D158:H158)   <- as written in C158  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2444.90971
    D:H  =D142*D$88   <- as written in D158  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-223.8595525, E=-1371.15167, F=-448.4313236, G=-148.9042187, H=-252.5629449
[159] A="Donated drugs"
    B  =index(A159:AAJ159,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B159  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1021.549584
    C  =sum(D159:H159)   <- as written in C159  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1021.549584
    D:H  =D143*D$88   <- as written in D159  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-93.53459226, E=-572.9043543, F=-187.3667688, G=-62.21622096, H=-105.5276481
[162] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[163] A="Scenario 1: Government costs would replace philanthropic costs"
[164] A="Government financial"
    B  =index(A164:AAJ164,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B164  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-622.981995
    C  =sum(D164:H164)   <- as written in C164  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-622.981995
    D:H  =-D131*D115   <- as written in D164  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-223.3585601, E=-163.4063578, F=-127.1193068, G=-55.8432706, H=-53.25449959
[165] A="Government in-kind"
    B  =index(A165:AAJ165,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B165  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D165:H165)   <- as written in C165  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D132*D116   <- as written in D165  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[166] A="Donated drugs"
    B  =index(A166:AAJ166,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B166  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D166:H166)   <- as written in C166  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D133*D117   <- as written in D166  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[168] A="Scenario 3: Government financial costs would stay the same"
[169] A="Government financial"
    B  =index(A169:AAJ169,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D169:H169)   <- as written in C169  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D136*D115   <- as written in D169  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[170] A="Government in-kind"
    B  =index(A170:AAJ170,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=325.2309968
    C  =sum(D170:H170)   <- as written in C170  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=325.2309968
    D:H  =-D137*D116   <- as written in D170  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=116.6055002, E=85.30714062, F=66.36329655, G=29.15327042, H=27.80178902
[171] A="Donated drugs"
    B  =index(A171:AAJ171,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=204.9205723
    C  =sum(D171:H171)   <- as written in C171  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=204.9205723
    D:H  =-D138*D117   <- as written in D171  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=73.47044431, E=53.75006763, F=41.81398711, G=18.3688053, H=17.51726795
[172]
    B  =index(A172:AAJ172,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B172  fmt #,##0
        values: B=
[173] A="Scenario 4: Distributions would go unfunded"
[174] A="Government financial"
    B  =index(A174:AAJ174,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(D174:H174)   <- as written in C174  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:H  =-D141*D115   <- as written in D174  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0
[175] A="Government in-kind"
    B  =index(A175:AAJ175,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=325.2309968
    C  =sum(D175:H175)   <- as written in C175  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=325.2309968
    D:H  =-D142*D116   <- as written in D175  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=116.6055002, E=85.30714062, F=66.36329655, G=29.15327042, H=27.80178902
[176] A="Donated drugs"
    B  =index(A176:AAJ176,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=204.9205723
    C  =sum(D176:H176)   <- as written in C176  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=204.9205723
    D:H  =-D143*D117   <- as written in D176  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=73.47044431, E=53.75006763, F=41.81398711, G=18.3688053, H=17.51726795
[179] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[180] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A180:AAJ180,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4028.673006
    C  =sum(D180:H180)   <- as written in C180  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4028.673006
    D:H  =sum(D147:D149,D164:D166)   <- as written in D180  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=202.5538581, E=2445.329865, F=726.0605879, G=227.4600558, H=427.2686384
[181] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A181:AAJ181,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2912.929206
    C  =sum(D181:H181)   <- as written in C181  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2912.929206
    D:H  =sum(D152:D154,D169:D171)   <- as written in D181  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-125.1776284, E=-1791.8877, F=-523.3328548, G=-162.174524, H=-310.356499
[182] A="Scenario 4: Distributions would go unfunded"
    B  =index(A182:AAJ182,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B182  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2936.307725
    C  =sum(D182:H182)   <- as written in C182  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2936.307725
    D:H  =sum(D157:D159,D174:D176)   <- as written in D182  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-127.3182002, E=-1804.998816, F=-527.6208087, G=-163.5983639, H=-312.771536
[184] A="Net units of value created by philanthropic spending"
[185] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A185:AAJ185,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B185  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=654.5667324
    C  =sum(D185:H185)   <- as written in C185  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=654.5667324
    D:H  =sum(D$8:D$9)*D$87-D180   <- as written in D185  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=226.2505055, E=181.1196768, F=132.9123983, G=57.76690019, H=56.5172517
[186] A="Scenario 2: Government financial costs would stay the same"
    B  =index(A186:AAJ186,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B186  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7596.168944
    C  =sum(D186:H186)   <- as written in C186  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7596.168944
    D:H  =sum(D$8:D$9)*D$87-D181   <- as written in D186  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=553.9819919, E=4418.337242, F=1382.305841, G=447.40148, H=794.142389
[187] A="Scenario 4: Distributions would go unfunded"
    B  =index(A187:AAJ187,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B187  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7619.547463
    C  =sum(D187:H187)   <- as written in C187  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=7619.547463
    D:H  =sum(D$8:D$9)*D$87-D182   <- as written in D187  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=556.1225637, E=4431.448358, F=1386.593795, G=448.8253199, H=796.5574261
[188] A="Overall"
    B  =index(A188:Y188,,match($A$3,$A$1:$Y$1,0))   <- as written in B188  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6226.551317
    C  =sum(D188:H188)   <- as written in C188  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=6226.551317
    D:H  =SUMPRODUCT(D185:D187,D120:D122)   <- as written in D188  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=490.1481521, E=3581.382622, F=1135.857516, G=370.613636, H=648.5493912
[190] A="Results after leverage / funging"
[191] A="Total units of value generated, after accounting for leverage and funging"
    B  =index(A191:AAJ191,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B191  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6226.551317
    C:H  =C188   <- as written in C191  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=6226.551317, D=490.1481521, E=3581.382622, F=1135.857516, G=370.613636, H=648.5493912
[192] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A192:AAJ192,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B192  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.03607642226
    C:H  =C191/sum(C103:C104)   <- as written in C192  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.03607642226, D=0.007920929597, E=0.07911032283, F=0.03225252532, G=0.02395531761, H=0.04395802106
[194] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(A194:AAJ194,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B194  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=10.48781369
    C:H  =C192/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C194  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=10.48781369, D=2.302701562, E=22.99824304, F=9.376164693, G=6.964074936, H=12.77908136
[195] A="% change in cost-effectiveness from leverage and funging"
    B  =index(A195:AAJ,,match($A$3,$A$1:$AAJ$1,0))   <- as written in B195  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3295393072
    C:H  =(C194-C89)/C89   <- as written in C195  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3295393072, D=0.1430577526, E=0.3635832573, F=0.3223436986, G=0.2993639914, H=0.3405711174
```
