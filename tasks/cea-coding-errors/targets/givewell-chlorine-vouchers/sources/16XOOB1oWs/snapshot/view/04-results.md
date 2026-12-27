# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results"
[3] A="To engage with this sheet: Make a copy of the CEA using File --> Make a copy. Rows 6 - 16 will populate with dropdown menus that can be used to change which values are used for moral weights and discount rates (in the "Moral weights and discount rate" sheet) and country programs (in all of the other sheets listed here)."
[5] A="Drop-down settings" [note]
[6] A="Moral weights and discount rate" | B="GiveWell 2020"
[8] A="Country for bednets: Against Malaria Foundation" | B:C="Overall"
[9] A="Country for deworming: Deworm the World" | B:C="Overall"
[10] A="Country for deworming: The END Fund" | B:C="Overall"
[11] A="Country for deworming: SCI Foundation" | B:C="Overall"
[12] A="Country for deworming: Sightsavers" | B:C="Overall"
[13] A="Country for seasonal malaria chemoprevention: Malaria Consortium" | B:C="Overall"
[14] A="Country for vitamin A supplementation: Helen Keller International" | B:C="Overall"
[16] A="Adjustments" [note] | B:C="Include leverage/funging and all other adjustments"
[18] A="Charity vs. cash" [note]
[19] A="Against Malaria Foundation vs Cash"
    B:C  =ifs(B16="Core model only",index(AMF!$1:$1012,match("Initial cost-effectiveness estimate in multiples of cash transfers", AMF!$A:$A,0),match(B8,AMF!$1:$1,0)), B16="Include downside adjustments", index(AMF!$1:$1012,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", AMF!$A:$A,0),match(B8,AMF!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index(AMF!$1:$1012,match("Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects", AMF!$A:$A,0),match(B8,AMF!$1:$1,0)), B16="Include leverage/funging and a…   <- as written in B19  fmt 0.0
        values: B=15.43791559, C=15.43791559
[20] A="GiveDirectly vs Cash"
    B:C  =ifs(B16="Core model only",index(GiveDirectly!$1:$995,match("Initial cost-effectiveness estimate in multiples of cash transfers", GiveDirectly!$A:$A,0),match("Active",GiveDirectly!$1:$1,0)), B16="Include downside adjustments", index(GiveDirectly!$1:$995,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", GiveDirectly!$A:$A,0),match("Active",GiveDirectly!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index(GiveDirectly!$1:$995,match("Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjus…   <- as written in B20  fmt 0.0
        values: B=0.9752, C=0.9752
[21] A="Deworm the World vs Cash"
    B:C  =ifs(B16="Core model only",index('Deworm the World'!$1:$997,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'Deworm the World'!$A:$A,0),match(B10,'Deworm the World'!$1:$1,0)), B16="Include downside adjustments", index('Deworm the World'!$1:$997,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'Deworm the World'!$A:$A,0),match(B10,'Deworm the World'!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index('Deworm the World'!$1:$997,match("Cost-effectiveness in multiples of cash transfers, after adj…   <- as written in B21  fmt 0.0
        values: B=16.22237666, C=16.22237666
[22] A="The END Fund vs Cash"
    B:C  =ifs(B16="Core model only",index('END Fund'!$1:$998,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'END Fund'!$A:$A,0),match(B11,'END Fund'!$1:$1,0)), B16="Include downside adjustments", index('END Fund'!$1:$998,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'END Fund'!$A:$A,0),match(B11,'END Fund'!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index('END Fund'!$1:$998,match("Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects", 'END Fund'!$A:$A,0),matc…   <- as written in B22  fmt 0.0
        values: B=10.48781369, C=10.48781369
[23] A="SCI Foundation vs Cash"
    B:C  =ifs(B16="Core model only",index('SCI Foundation'!$1:$998,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'SCI Foundation'!$A:$A,0),match(B11,'SCI Foundation'!$1:$1,0)), B16="Include downside adjustments", index('SCI Foundation'!$1:$998,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'SCI Foundation'!$A:$A,0),match(B11,'SCI Foundation'!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index('SCI Foundation'!$1:$998,match("Cost-effectiveness in multiples of cash, after adjustments for excluded ef…   <- as written in B23  fmt 0.0
        values: B=9.88627329, C=9.88627329
[24] A="Sightsavers vs Cash"
    B:C  =ifs(B16="Core model only",index(Sightsavers!$1:$998,match("Initial cost-effectiveness estimate in multiples of cash transfers", Sightsavers!$A:$A,0),match(B12,Sightsavers!$1:$1,0)), B16="Include downside adjustments", index(Sightsavers!$1:$998,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", Sightsavers!$A:$A,0),match(B12,Sightsavers!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index(Sightsavers!$1:$998,match("Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects", Sightsavers!$A:$A…   <- as written in B24  fmt 0.0
        values: B=14.94776045, C=14.94776045
[25] A="Malaria Consortium vs Cash"
    B:C  =ifs(B16="Core model only",index('Malaria Consortium'!$1:$1007,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'Malaria Consortium'!$A:$A,0),match(B13,'Malaria Consortium'!$1:$1,0)), B16="Include downside adjustments", index('Malaria Consortium'!$1:$1007,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'Malaria Consortium'!$A:$A,0),match(B13,'Malaria Consortium'!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index('Malaria Consortium'!$1:$1007,match("Cost-effectiveness in multiples of cash tra…   <- as written in B25  fmt 0.0
        values: B=14.11631, C=14.11631
[26] A="Helen Keller International vs Cash"
    B:C  =ifs(B16="Core model only",index('Helen Keller International'!$1:$1087,match("Initial cost-effectiveness estimate in multiples of cash transfers", 'Helen Keller International'!$A:$A,0),match(B14,'Helen Keller International'!$1:$1,0)), B16="Include downside adjustments", index('Helen Keller International'!$1:$1087,match("Cost-effectiveness in multiples of cash transfers, after downside adjustments", 'Helen Keller International'!$A:$A,0),match(B14,'Helen Keller International'!$1:$1,0)), B16="Include downside adjustments and adjustments for excluded effects", index('Helen Keller International'!$1:…   <- as written in B26  fmt 0.0
        values: B=21.4227532, C=21.4227532
[29] A="Cost per life saved estimates" [note]
[30] A="Against Malaria Foundation"
    B:C  =index(AMF!$1:$999,match("Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments",AMF!$A:$A,0),match(B8,AMF!$1:$1,0))   <- as written in B30  fmt "$"#,##0
        values: B=4105.968714, C=4105.968714
[31] A="Malaria Consortium"
    B:C  =index('Malaria Consortium'!$1:$997,match("Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments",'Malaria Consortium'!$A:$A,0),match(B13,'Malaria Consortium'!$1:$1,0))   <- as written in B31  fmt "$"#,##0
        values: B=4133.443807, C=4133.443807
[32] A="Helen Keller International"
    B:C  =index('Helen Keller International'!$1:$1081,match("Cost per life saved, after downside adjustments, adjustments for excluded effects, and funging adjustments",'Helen Keller International'!$A:$A,0),match(B14,'Helen Keller International'!$1:$1,0))   <- as written in B32  fmt "$"#,##0
        values: B=2795.221011, C=2795.221011
```
