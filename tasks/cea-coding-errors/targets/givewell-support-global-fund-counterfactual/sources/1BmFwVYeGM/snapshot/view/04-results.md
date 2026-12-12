# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results"
[3] A="To engage with this sheet: Make a copy of the CEA using File --> Make a copy. Cells B6 - B13 will populate with dropdown menus that can be used to change which values are used for staff inputs (in the "User inputs" and "Moral weights" sheets) and country programs (in all of the other sheets listed here). Cell B25 will populate with a dropdown menu that can be used to compare charities according to…"
[5] A="Drop-down settings" [note]
[6] A="User inputs" | B="Staff aggregate"
[7] A="Moral weights" | B="GiveWell 2019"
[9] A="Country for bednets: Against Malaria Foundation" | B:C="Overall"
[10] A="Country for deworming: Deworm the World" | B:C="Overall"
[11] A="Country for deworming: The END Fund" | B:C="Overall"
[12] A="Country for deworming: SCI Foundation" | B:C="Overall"
[13] A="Country for deworming: Sightsavers" | B:C="Overall"
[14] A="Country for seasonal malaria chemoprevention: Malaria Consortium" | B:C="Overall"
[15] A="Country for vitamin A supplementation: Helen Keller International" | B:C="Overall"
[17] A="Adjustments" [note] | B:C="Include leverage/funging and all other adjustments"
[19] A="Charity vs. cash" [note]
[20] A="Against Malaria Foundation vs Cash"
    B:C  =ifs(B17="Core model only",index(AMF!$1:$1013,match("Initial cost-effectiveness estimate in multiples of cash transfers", AMF!$A:$A,0),match(B9,AMF!$1:$1,0)), B17="Include downside adjustments", index(AMF!$1:$1013,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", AMF!$A:$A,0),match(B9,AMF!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index(AMF!$1:$1013,match("Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects", AMF!$A:$A,0),match(B9,AMF!$1:$1,0)), B17="Include leverage/funging and a…   <- as written in B20  fmt 0.0
        values: B=13.60571429, C=13.60571429
[21] A="GiveDirectly vs Cash"
    B:C  =ifs(B17="Core model only",index(GiveDirectly!$1:$1000,match("Initial cost-effectiveness estimate in multiples of cash transfers", GiveDirectly!$A:$A,0),match("Active",GiveDirectly!$1:$1,0)), B17="Include downside adjustments", index(GiveDirectly!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", GiveDirectly!$A:$A,0),match("Active",GiveDirectly!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index(GiveDirectly!$1:$1000,match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and ad…   <- as written in B21  fmt 0.0
        values: B=0.9752, C=0.9752
[22] A="Deworm the World vs Cash"
    B:C  =ifs(B17="Core model only",index('Deworm the World'!$1:$1000,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'Deworm the World'!$A:$A,0),match(B11,'Deworm the World'!$1:$1,0)), B17="Include downside adjustments", index('Deworm the World'!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'Deworm the World'!$A:$A,0),match(B11,'Deworm the World'!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index('Deworm the World'!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after …   <- as written in B22  fmt 0.0
        values: B=28.98606324, C=28.98606324
[23] A="The END Fund vs Cash"
    B:C  =ifs(B17="Core model only",index('END Fund'!$1:$1000,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'END Fund'!$A:$A,0),match(B12,'END Fund'!$1:$1,0)), B17="Include downside adjustments", index('END Fund'!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'END Fund'!$A:$A,0),match(B12,'END Fund'!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index('END Fund'!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects", 'END Fund'!$A:$A,0),m…   <- as written in B23  fmt 0.0
        values: B=5.279941437, C=5.279941437
[24] A="SCI Foundation vs Cash"
    B:C  =ifs(B17="Core model only",index('SCI Foundation'!$1:$1000,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'SCI Foundation'!$A:$A,0),match(B12,'SCI Foundation'!$1:$1,0)), B17="Include downside adjustments", index('SCI Foundation'!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'SCI Foundation'!$A:$A,0),match(B12,'SCI Foundation'!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index('SCI Foundation'!$1:$1000,match("Cost-effectiveness in multiples of cash, after adjustments for excluded…   <- as written in B24  fmt 0.0
        values: B=10.79596822, C=10.79596822
[25] A="Sightsavers vs Cash"
    B:C  =ifs(B17="Core model only",index(Sightsavers!$1:$1000,match("Initial cost-effectiveness estimate in multiples of cash transfers", Sightsavers!$A:$A,0),match(B13,Sightsavers!$1:$1,0)), B17="Include downside adjustments", index(Sightsavers!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", Sightsavers!$A:$A,0),match(B13,Sightsavers!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index(Sightsavers!$1:$1000,match("Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects", Sightsavers!$A…   <- as written in B25  fmt 0.0
        values: B=7.353302099, C=7.353302099
[26] A="Malaria Consortium vs Cash"
    B:C  =ifs(B17="Core model only",index('Malaria Consortium'!$1:$1010,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'Malaria Consortium'!$A:$A,0),match(B14,'Malaria Consortium'!$1:$1,0)), B17="Include downside adjustments", index('Malaria Consortium'!$1:$1010,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'Malaria Consortium'!$A:$A,0),match(B14,'Malaria Consortium'!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index('Malaria Consortium'!$1:$1010,match("Cost-effectiveness in multiples of cash tra…   <- as written in B26  fmt 0.0
        values: B=16.10337392, C=16.10337392
[27] A="Helen Keller International vs Cash"
    B:C  =ifs(B17="Core model only",index(HKI!$1:$1006,match("Initial cost-effectiveness estimate in multiples of cash transfers", HKI!$A:$A,0),match(B15,HKI!$1:$1,0)), B17="Include downside adjustments", index(HKI!$1:$1006,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", HKI!$A:$A,0),match(B15,HKI!$1:$1,0)), B17="Include downside adjustments and adjustments for excluded effects", index(HKI!$1:$1006,match("Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects", HKI!$A:$A,0),match(B15,HKI!$1:$1,0)), B17="Include leverage/funging an…   <- as written in B27  fmt 0.0
        values: B=18.85389562, C=18.85389562
[30] A="Cost per life saved estimates" [note]
[31] A="Against Malaria Foundation"
    B:C  =index(AMF!$1:$1000,match("Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments",AMF!$A:$A,0),match(B9,AMF!$1:$1,0))   <- as written in B31  fmt "$"#,##0
        values: B=4449.603972, C=4449.603972
[32] A="Malaria Consortium"
    B:C  =index('Malaria Consortium'!$1:$1000,match("Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments",'Malaria Consortium'!$A:$A,0),match(B14,'Malaria Consortium'!$1:$1,0))   <- as written in B32  fmt "$"#,##0
        values: B=3373.459957, C=3373.459957
[33] A="Helen Keller International"
    B:C  =index(HKI!$1:$1000,match("Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments",HKI!$A:$A,0),match(B15,HKI!$1:$1,0))   <- as written in B33  fmt "$"#,##0
        values: B=4015.604875, C=4015.604875
```
