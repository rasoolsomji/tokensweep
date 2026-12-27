# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results"
[3] A="To engage with this sheet: Make a copy of the CEA using File --> Make a copy. Cells B6 - B13 will populate with dropdown menus that can be used to change which values are used for staff inputs (in the "User inputs" and "Moral weights" sheets) and country programs (in all of the other sheets listed here). Cell B29 will populate with a dropdown menu that can be used to compare charities according to…"
[5] A="Drop-down settings" [note]
[6] A="User inputs" | B:C="Staff aggregate"
[7] A="Moral weights" | B:C="GiveWell 2019"
[8] A="Country for bednets" | B:C="Overall"
[9] A="Country for deworming: Deworm the World" | B:C="Overall"
[10] A="Country for deworming: The END Fund" | B:C="Overall"
[11] A="Country for deworming: SCI" | B:C="Overall"
[12] A="Country for deworming: Sightsavers" | B:C="Overall"
[13] A="Country for seasonal malaria chemoprevention" | B:C="Overall"
[14] A="Country for vitamin A supplementation" | B:C="Overall"
[15] A="Adjust for leverage and funging?" [note] | B:C="Include leverage/funging adjustments"
[16] A="Include additional adjustments?" | B:C="Do not include additional adjustments"
[19] A="Charity vs. cash" [note]
[20] A="Against Malaria Foundation vs Cash"
    B:C  =if(isnumber(B40),B40/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B40)   <- as written in B20  fmt 0.0
        values: B=17.20326647, C=17.20326647
[21] A="GiveDirectly vs Cash"
    B:C  =if(isnumber(B41),B41/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B41)   <- as written in B21  fmt 0.0
        values: B=1, C=1
[22] A="Deworm the World vs Cash"
    B:C  =if(isnumber(B42),B42/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B42)   <- as written in B22  fmt 0.0
        values: B=60.55766073, C=60.55766073
[23] A="The END Fund vs Cash"
    B:C  =if(isnumber(B43),B43/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B43)   <- as written in B23  fmt 0.0
        values: B=5.166916505, C=5.166916505
[24] A="Schistosomiasis Control Initiative vs Cash"
    B:C  =if(isnumber(B44),B44/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B44)   <- as written in B24  fmt 0.0
        values: B=10.05226068, C=10.05226068
[25] A="Sightsavers vs Cash"
    B:C  =if(isnumber(B45),B45/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B45)   <- as written in B25  fmt 0.0
        values: B=9.687831433, C=9.687831433
[26] A="Malaria Consortium vs Cash"
    B:C  =if(isnumber(B46),B46/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B46)   <- as written in B26  fmt 0.0
        values: B=15.76292479, C=15.76292479
[27] A="Helen Keller International vs Cash"
    B:C  =if(isnumber(B47),B47/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0)),B47)   <- as written in B27  fmt 0.0
        values: B=12.62235239, C=12.62235239
[29] A="Outcome metric" [note] | B:C="Cost per outcome as good as: averting the death of an individual under 5 — AMF"
[30] A="Against Malaria Foundation"
    B  =if(isnumber(B40),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B40*100000,B40)   <- as written in B30  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1689.660928
    C  =if(isnumber(C40),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C40*100000,C40)   <- as written in C30  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1689.660928
[31] A="GiveDirectly"
    B  =if(isnumber(B41),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B41*100000,B41)   <- as written in B31  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=29067.68718
    C  =if(isnumber(C41),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C41*100000,C41)   <- as written in C31  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=29067.68718
[32] A="Deworm the World"
    B  =if(isnumber(B42),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B42*100000,B42)   <- as written in B32  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=480.0001657
    C  =if(isnumber(C42),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C42*100000,C42)   <- as written in C32  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=480.0001657
[33] A="The END Fund"
    B  =if(isnumber(B43),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B43*100000,B43)   <- as written in B33  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5625.731933
    C  =if(isnumber(C43),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C43*100000,C43)   <- as written in C33  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=5625.731933
[34] A="Schistosomiasis Control Initiative"
    B  =if(isnumber(B44),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B44*100000,B44)   <- as written in B34  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2891.656723
    C  =if(isnumber(C44),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C44*100000,C44)   <- as written in C34  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2891.656723
[35] A="Sightsavers"
    B  =if(isnumber(B45),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B45*100000,B45)   <- as written in B35  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3000.432799
    C  =if(isnumber(C45),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C45*100000,C45)   <- as written in C35  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3000.432799
[36] A="Malaria Consortium"
    B  =if(isnumber(B46),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B46*100000,B46)   <- as written in B36  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1844.054169
    C  =if(isnumber(C46),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C46*100000,C46)   <- as written in C36  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1844.054169
[37] A="Helen Keller International"
    B  =if(isnumber(B47),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid(B$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/B47*100000,B47)   <- as written in B37  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2302.874004
    C  =if(isnumber(C47),index('Moral weights'!$A$1:$ZF$33,match(CONCATENATE("Value assigned to ",mid($C$29, 30,1000)),'Moral weights'!$A$1:$A$33,0),match("Active",'Moral weights'!$A$1:$ZF$1,0))/C47*100000,C47)   <- as written in C37  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2302.874004
[39] A="Total units of value per $100,000 donated" [note]
[40] A="Against Malaria Foundation"
    B:C  =if(and(B15="Do not include leverage/funging adjustments",B16="Include additional adjustments"),"Adjustment combination unsupported", iferror( index(Bednets!$B:$B,match( if(and(B15="Include leverage/funging adjustments",B16="Include additional adjustments"),"Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects", if(and(B15="Include leverage/funging adjustments",B16="Do not include additional adjustments"),"Total units of value generated with …   <- as written in B40  fmt #,##0
        values: B=5918.347188, C=5918.347188
[41] A="GiveDirectly"
    B:C  =iferror( index(Cash!$B:$B,match( if(B16="Include additional adjustments","Total units of value generated with hypothetical donation ($100,000), after accounting for downside adjustments and adjustments for excluded effects", if(B16="Do not include additional adjustments","Total units of value generated with hypothetical donation ($100,000)", "Error with settings for inclusion and exclusion of adjustments")), Cash!$A:$A,0)), "Error with settings")   <- as written in B41  fmt #,##0
        values: B=344.0246187, C=344.0246187
[42] A="Deworm the World"
    B:C  =if(and(B15="Do not include leverage/funging adjustments",B16="Include additional adjustments"),"Adjustment combination unsupported", iferror( index('Deworming - DtW'!$B:$B,match( if(and(B15="Include leverage/funging adjustments",B16="Include additional adjustments"),"Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects", if(and(B15="Include leverage/funging adjustments",B16="Do not include additional adjustments"),"Total units of value gener…   <- as written in B42  fmt #,##0
        values: B=20833.32614, C=20833.32614
[43] A="The END Fund"
    B:C  =if(and(B15="Do not include leverage/funging adjustments",B16="Include additional adjustments"),"Adjustment combination unsupported", iferror( index('Deworming - END'!$B:$B,match( if(and(B15="Include leverage/funging adjustments",B16="Include additional adjustments"),"Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects", if(and(B15="Include leverage/funging adjustments",B16="Do not include additional adjustments"),"Total units of value gener…   <- as written in B43  fmt #,##0
        values: B=1777.546481, C=1777.546481
[44] A="Schistosomiasis Control Initiative"
    B:C  =if(and(B15="Do not include leverage/funging adjustments",B16="Include additional adjustments"),"Adjustment combination unsupported", iferror( index('Deworming - SCI'!$B:$B,match( if(and(B15="Include leverage/funging adjustments",B16="Include additional adjustments"),"Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects", if(and(B15="Include leverage/funging adjustments",B16="Do not include additional adjustments"),"Total units of value gener…   <- as written in B44  fmt #,##0
        values: B=3458.225149, C=3458.225149
[45] A="Sightsavers"
    B:C  =if(and(B15="Do not include leverage/funging adjustments",B16="Include additional adjustments"),"Adjustment combination unsupported", iferror( index('Deworming - SS'!$B:$B,match( if(and(B15="Include leverage/funging adjustments",B16="Include additional adjustments"),"Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects", if(and(B15="Include leverage/funging adjustments",B16="Do not include additional adjustments"),"Total units of value genera…   <- as written in B45  fmt #,##0
        values: B=3332.852515, C=3332.852515
[46] A="Malaria Consortium"
    B:C  =if(and(B15="Do not include leverage/funging adjustments",B16="Include additional adjustments"),"Adjustment combination unsupported", iferror( index(SMC!$B:$B,match( if(and(B15="Include leverage/funging adjustments",B16="Include additional adjustments"),"Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects", if(and(B15="Include leverage/funging adjustments",B16="Do not include additional adjustments"),"Total units of value generated with hypo…   <- as written in B46  fmt #,##0
        values: B=5422.834193, C=5422.834193
[47] A="Helen Keller International"
    B:C  =if(and(B15="Do not include leverage/funging adjustments",B16="Include additional adjustments"),"Adjustment combination unsupported", iferror( index(VAS!$B:$B,match( if(and(B15="Include leverage/funging adjustments",B16="Include additional adjustments"),"Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects", if(and(B15="Include leverage/funging adjustments",B16="Do not include additional adjustments"),"Total units of value generated with hypo…   <- as written in B47  fmt #,##0
        values: B=4342.399968, C=4342.399968
[49] A="Contribution of each outcome to overall cost-effectiveness"
[50] A="Cash"
[51] A="Percent of cash's modeled benefits coming from short-term consumption increases" [note]
    B:C  =index(Cash!$A$1:$ZM$58,match($A$51,Cash!$A$1:$A$58,0),match("Active",Cash!$A$1:$ZM$1,0))   <- as written in B51  fmt 0%
        values: B=0.5816553919, C=0.5816553919
[52] A="Percent of cash's modeled benefits coming from investment returns in the future" [note]
    B:C  =index(Cash!$A$1:$ZM$58,match($A$52,Cash!$A$1:$A$58,0),match("Active",Cash!$A$1:$ZM$1,0))   <- as written in B52  fmt 0%
        values: B=0.4183446081, C=0.4183446081
[54] A="Bednets"
[55] A="Percent of nets' modeled benefits coming from under 5 mortality reduction" [note]
    B:C  =index(Bednets!$A$1:$ZW$171,match($A$55,Bednets!$A$1:$A$171,0),match("Active",Bednets!$A$1:$ZW$1,0))   <- as written in B55  fmt 0%
        values: B=0.4554042109, C=0.4554042109
[56] A="Percent of nets' modeled benefits coming from age 5 and over mortality reduction" [note]
    B:C  =index(Bednets!$A$1:$ZW$171,match($A$56,Bednets!$A$1:$A$171,0),match("Active",Bednets!$A$1:$ZW$1,0))   <- as written in B56  fmt 0%
        values: B=0.2695067213, C=0.2695067213
[57] A="Percent of nets' modeled benefits coming from development effects" [note]
    B:C  =index(Bednets!$A$1:$ZW$171,match($A$57,Bednets!$A$1:$A$171,0),match("Active",Bednets!$A$1:$ZW$1,0))   <- as written in B57  fmt 0%
        values: B=0.2750905116, C=0.2750905116
[59] A="Seasonal Malaria Chemoprevention"
[60] A="Percent of SMC's modeled benefits coming from mortality reduction (ages 3 to 59 months)" [note]
    B:C  =index(SMC!$A$1:$ZN$132,match($A$60,SMC!$A$1:$A$132,0),match("Active",SMC!$A$1:$ZN$1,0))   <- as written in B60  fmt 0%
        values: B=0.6489307894, C=0.6489307894
[61] A="Percent of SMC's modeled benefits coming from mortality reduction (ages >59 months)" [note]
    B:C  =index(SMC!$A$1:$ZN$132,match($A$61,SMC!$A$1:$A$132,0),match("Active",SMC!$A$1:$ZN$1,0))   <- as written in B61  fmt 0%
        values: B=0.05951604011, C=0.05951604011
[62] A="Percent of SMC's modeled benefits coming from development effects" [note]
    B:C  =index(SMC!$A$1:$ZN$132,match($A$62,SMC!$A$1:$A$132,0),match("Active",SMC!$A$1:$ZN$1,0))   <- as written in B62  fmt 0%
        values: B=0.2915531705, C=0.2915531705
[64] A="Vitamin A supplementation"
[65] A="Estimated percentage of total benefits of VAS that come from development effects" [note]
    B  =index(VAS!$A$1:$ZZ$996,match(A65,VAS!A:A,0),match("Active",Bednets!$A$1:$ZZ$1,0))   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.225
    C  =index(VAS!$A$1:$ZZ$996,match(A65,VAS!A:A,0),match("Active",Bednets!$A$1:$ZZ$1,0))   <- as written in C65  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.225
[66] A="Estimated percentage of total benefits of VAS that come from mortality effects"
    B:C  =1-B65   <- as written in B66  fmt 0%
        values: B=0.775, C=0.775
```
