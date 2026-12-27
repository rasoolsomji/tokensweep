# ILC costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="ILC costs"
[3] A="GiveWell estimates"
[4] A="GiveWell short-term costs estimate"
[5] B="Parameter" | C="Kenya" | D="Uganda" | E="Malawi" | F="Notes"
[6] B="Number of ILC devices per country" | F="ILC, "Cost Per ILC device Per Year, Long Term""
    C:E  =C41   <- as written in C6  fmt #,##0
        values: C=2093, D=2458, E=1518
[7] B="Scale-up phase cost" | F="ILC budget below"
    C  =C$65   <- as written in C7  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1712280.231
    D  =C$74   <- as written in D7  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=1966865.999
    E  =C$83   <- as written in E7  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=1512160.491
[8] B="Scale up phase equivalent device years" | F="ILC, "Cost Per ILC device Per Year, Long Term""
    C:E  =C43   <- as written in C8  fmt #,##0.00
        values: C=0.3, D=0.26, E=0.3
[9] B="Maintenance phase cost" | F="Calc"
    C  =sum(D$65:G$65)   <- as written in C9  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=3407632.774
    D  =sum(D$74:G$74)   <- as written in D9  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=3788586.378
    E  =sum(D$83:G$83)   <- as written in E9  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=2942753.317
[10] B="Number of maintenance years" [note] | F="Direct EvAc input"
    C:E  entered values: C=4, D=4, E=4  fmt #,##0
[11] B="Exit phase cost" | F="Direct EvAc input"
    C  =sum(H$65:I$65)   <- as written in C11  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1420185.78
    D  =sum(H$74:I$74)   <- as written in D11  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=1578684.205
    E  =sum(H$83:I$83)   <- as written in E11  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=1225294.362
[12] B="Exit phase equivalent device years" | F="Direct EvAc input"
    C:E  =C48   <- as written in C12  fmt #,##0.00
        values: C=1.25, D=1.25, E=1.25
[13] B="Additional baseline costs per device, subnational M&E" | F="See "Source: ILC baseline budget" sheet, ongoing M&E is national-level"
    C:D  ='Source ILC baseline budget'!B40   <- as written in C13  fmt "$"#,##0
        values: C=53.07, D=53.98
[14] B="Cost per device per year" | F="Calc"
    C:E  =(C7+C9+C11+(C13*C6))/(C8+C10+C12)/C6   <- as written in C14  fmt "$"#,##0
        values: C=572.5799249, D=551.3179988, E=674.2166875
[15] B="Average number of people per household" | F="Direct EvAc input (set to be the same as DSW, see here)"
    C  entered values: C=5.2  fmt 0.0
    D:E  =D50   <- as written in D15  fmt 0.0
        values: D=5.8, E=4.6
[16] B="Average number of households per water point" | F="See notes"
    C  =C51   <- as written in C16  (pattern 1 of 3 in this row)  fmt 0
        values: C=64.1
    D  =53.4   <- as written in D16  (pattern 2 of 3 in this row)  fmt 0
        values: D=53.4
    E  =117.3   <- as written in E16  (pattern 3 of 3 in this row)  fmt 0
        values: E=117.3
[17] B="Average number of people served per ILC device" | F="Calc"
    C:E  =C15*C16   <- as written in C17  fmt 0
        values: C=333.32, D=309.72, E=539.58
[18] B="Cost per person per year" | F="Calc"
    C:E  =C14/C17   <- as written in C18  fmt "$"#,##0.00
        values: C=1.717808487, D=1.780052947, E=1.249521271
[19] B="Short term estimate vs long term estimate" | F="Calc"
    C:E  =C18/C34   <- as written in C19  fmt 0%
        values: C=1.176747096, D=1.186160784, E=1.171049908
[20] A="GiveWell long-term costs estimate"
[21] B="Parameter" | C="Kenya" | D="Uganda" | E="Malawi" | F="Notes"
[22] B="Number of ILC devices per country" | F="ILC, "Cost Per ILC device Per Year, Long Term""
    C:E  =C6   <- as written in C22  fmt #,##0
        values: C=2093, D=2458, E=1518
[23] B="Scale-up phase cost" | F="ILC budget"
    C:E  =C7   <- as written in C23  fmt #,##0
        values: C=1712280.231, D=1966865.999, E=1512160.491
[24] B="Scale up phase equivalent device years" | F="ILC, "Cost Per ILC device Per Year, Long Term""
    C:E  =C8   <- as written in C24  fmt #,##0.0
        values: C=0.3, D=0.26, E=0.3
[25] B="Number of maintenance years" | F="GW assumption"
    C:E  entered values: C=10, D=10, E=10  fmt #,##0
[26] B="Maintenance phase costs" | F="Calc"
    C:E  =C9/C10*C25   <- as written in C26  fmt "$"#,##0
        values: C=8519081.934, D=9471465.945, E=7356883.293
[27] B="Exit phase cost" | F="Direct EvAc input"
    C:E  =C11   <- as written in C27  fmt "$"#,##0
        values: C=1420185.78, D=1578684.205, E=1225294.362
[28] B="Exit phase equivalent device years" | F="Direct EvAc input"
    C:E  =C12   <- as written in C28  fmt #,##0.00
        values: C=1.25, D=1.25, E=1.25
[29] B="Additional baseline costs per device, subnational M&E" | F="See "Source: ILC baseline budget" sheet, ongoing M&E is national-level"
    C:E  =C13   <- as written in C29  fmt "$"#,##0
        values: C=53.07, D=53.98, E=
[30] B="Cost per device per year" | F="Calc"
    C:E  =(C23+C26+C27+(C29*C22))/(C24+C25+C28)/C22   <- as written in C30  fmt "$"#,##0
        values: C=486.5785748, D=464.7919625, E=575.7369372
[31] B="Average number of people per household" | F="Direct EvAc input (set to be the same as DSW, see here)"
    C:E  =C15   <- as written in C31  fmt 0.0
        values: C=5.2, D=5.8, E=4.6
[32] B="Average number of households per water point" | F="See notes"
    C  =C16   <- as written in C32  (pattern 1 of 3 in this row)  fmt 0
        values: C=64.1
    D  =53.4   <- as written in D32  (pattern 2 of 3 in this row)  fmt 0
        values: D=53.4
    E  =117.3   <- as written in E32  (pattern 3 of 3 in this row)  fmt 0
        values: E=117.3
[33] B="Average number of people served per ILC device" | F="Calc"
    C:E  =C31*C32   <- as written in C33  fmt 0
        values: C=333.32, D=309.72, E=539.58
[34] B="Cost per person per year" | F="Calc"
    C:E  =C30/C33   <- as written in C34  fmt "$"#,##0.00
        values: C=1.459794116, D=1.500684368, E=1.06700941
[36] A="Evidence Action raw data/estimates"
[37] A="Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022"
[38] A="Evidence Action, Malawi ILC Budget (condensed), Sept 2022" | B="The Malawi budget has been updated more recently than the other budgets."
[39] B="Cost Per ILC device Per Year, Long Term" [note]
[40] B="Parameter" | C="Kenya" | D="Uganda" | E="Malawi"
[41] B="Number of ILC devices per country"
    C:E  entered values: C=2093, D=2458, E=1518  fmt #,##0
[42] B="Scale up cost"
    C  =C$65   <- as written in C42  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1712280.231
    D  =C$74   <- as written in D42  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=1966865.999
    E  =C$83   <- as written in E42  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=1512160.491
[43] B="Scale up phase equivalent device years"
    C:D  entered values: C=0.3, D=0.26  fmt #,##0.00
    E  entered values: E=0.3
[44] B="Maintenance cost (4 years)"
    C  =sum(D$65:G$65)   <- as written in C44  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=3407632.774
    D  =sum(D$74:G$74)   <- as written in D44  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=3788586.378
    E  =sum(D$83:G$83)   <- as written in E44  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=2942753.317
[45] B="Maintenance, average annual cost"
    C:E  =C44/4   <- as written in C45  fmt "$"#,##0
        values: C=851908.1934, D=947146.5945, E=735688.3293
[46] B="Number of maintenance years"
    C:E  entered values: C=10, D=10, E=10  fmt #,##0
[47] B="Exit cost"
    C  =sum(H$65:I$65)   <- as written in C47  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=1420185.78
    D  =sum(H$74:I$74)   <- as written in D47  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=1578684.205
    E  =sum(H$83:I$83)   <- as written in E47  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=1225294.362
[48] B="Exit phase equivalent device years"
    C:D  entered values: C=1.25, D=1.25  fmt #,##0.00
    E  entered values: E=1.25
[49] B="Cost per device per year"
    C:E  =((C42+C45*C46+C47)/(C43+C46+C48))/(C41)   <- as written in C49  fmt "$"#,##0
        values: C=481.9837696, D=460.1021275, E=575.7369372
[50] B="Average number of people per household"
    C  entered values: C=5.18  fmt 0.0
    D:E  entered values: D=5.8, E=4.6
[51] B="Average number of households per water point"
    C:E  entered values: C=64.1, D=53.4, E=117.3  fmt 0.0
[52] B="Average number of people served per ILC device"
    C:E  =C50*C51   <- as written in C52  fmt 0
        values: C=332.038, D=309.72, E=539.58
[53] B="Cost per person, per year"
    C:E  =C49/C52   <- as written in C53  fmt "$"#,##0.00
        values: C=1.451592196, D=1.485542191, E=1.06700941
[58] B="Kenya" | C="Y1 (15 mo. Scale Up)" | D="Y2 (Maintenance)" | E="Y3 (Maintenance)" | F="Y4 (Maintenance)" | G="Y5 (Maintenance)" | H="Y6 (Transition)" | I="Y7 (6 mo. Transition)" | J="Totals"
[59] B="Personnel"
    C:J  entered values: C=442343, D=319445, E=299103, F=312698, G=326294, H=339889, I=176743, J=2216515  fmt "$"#,##0
[60] B="Installation Costs"
    C:J  entered values: C=680660, D=0, E=0, F=0, G=0, H=0, I=0, J=680660  fmt "$"#,##0
[61] B="Maintenance & Field Activities"
    C:J  entered values: C=100715, D=287609, E=298710, F=312288, G=325866, H=339444, I=176511, J=1841143  fmt "$"#,##0
[62] B="Monitoring"
    C:J  entered values: C=137110, D=60701, E=63591, F=67303, G=69372, H=72263, I=37577, J=507915  fmt "$"#,##0
[63] B="Finance and Support Services"
    C:J  entered values: C=90257, D=33778, E=35386, F=37077, G=38603, H=40212, I=20910, J=296223  fmt "$"#,##0
[64] B="Indirect Costs (18%)"
    C:J  entered values: C=261195, D=126276, E=125422, F=131286, G=136824, H=142525, I=74113, J=997642  fmt "$"#,##0
[65] B="Totals:"
    C:J  entered values: C=1712280.231, D=827808.6323, E=822212.8201, F=860651.8811, G=896959.4401, H=934332.7501, I=485853.0301, J=6540098.784  fmt "$"#,##0
[67] B="Uganda" | C="Y1 (15 mo. Scale Up)" | D="Y2 (Maintenance)" | E="Y3 (Maintenance)" | F="Y4 (Maintenance)" | G="Y5 (Maintenance)" | H="Y6 (Transition)" | I="Y7 (6 mo. Transition)" | J="Totals"
[68] B="Personnel"
    C:J  entered values: C=467190, D=318290, E=293819, F=307174, G=320530, H=333885, I=173620, J=2214509  fmt "$"#,##0
[69] B="Installation Costs"
    C:J  entered values: C=828634, D=0, E=0, F=0, G=0, H=0, I=0, J=828634  fmt "$"#,##0
[70] B="Maintenance & Field Activities"
    C:J  entered values: C=114340, D=361099, E=375403, F=392467, G=409531, H=426594, I=221829, J=2301263  fmt "$"#,##0
[71] B="Monitoring"
    C:J  entered values: C=149844, D=60518, E=63400, F=67596, G=69163, H=72045, I=37463, J=520029  fmt "$"#,##0
[72] B="Finance and Support Services"
    C:J  entered values: C=106827, D=40027, E=41933, F=43970, G=45746, H=47652, I=24779, J=350934  fmt "$"#,##0
[73] B="Indirect Costs (18%)"
    C:J  entered values: C=300030, D=140388, E=139420, F=146017, G=152094, H=158432, I=82385, J=1118767  fmt "$"#,##0
[74] B="Totals:"
    C:J  entered values: C=1966865.999, D=920323.014, E=913975.0663, F=957224.5891, G=997063.7087, H=1038608.03, I=540076.1756, J=7334136.583  fmt "$"#,##0
[76] B="MALAWI (1,518 Installations)" [note] | C="Y1 (15 mo. Scale Up)" | D="Y2 (Maintenance)" | E="Y3 (Maintenance)" | F="Y4 (Maintenance)" | G="Y5 (Maintenance)" | H="Y6 (Transition)" | I="Y7 (6 mo. Transition)" | J="Totals"
[77] B="Personnel"
    C:J  entered values: C=468186.7369, D=309106.0454, E=290438.6447, F=303640.4013, G=316842.1579, H=330043.9144, I=171622.8355, J=2189880.736  fmt "$"#,##0
[78] B="Installation Costs"
    C:J  entered values: C=514687.2935, D=0, E=0, F=0, G=0, H=0, I=0, J=514687.2935  fmt "$"#,##0
[79] B="Maintenance & Field Activities"
    C:J  entered values: C=81550.91152, D=239248.6523, E=248426.9253, F=259719.0582, G=271011.1912, H=282303.3242, I=146797.7286, J=1529057.791  fmt "$"#,##0
[80] B="Monitoring"
    C:J  entered values: C=149403, D=33238.8, E=34821.6, F=36897.267, G=37987.2, H=39570, I=20576.4, J=352494.267  fmt "$"#,##0
[81] B="Finance and Support Services"
    C:J  entered values: C=67664, D=26234.25, E=27483.5, F=28781.05, G=29982, H=31231.25, I=16239.6, J=227615.65  fmt "$"#,##0
[82] B="Indirect Costs (18%)"
    C:J  entered values: C=230668.5495, D=109408.9946, E=108210.7206, F=113226.7998, G=118048.0588, H=122966.7279, I=63942.58153, J=866472.4328  fmt "$"#,##0
[83] B="Totals:"
    C:J  entered values: C=1512160.491, D=717236.7423, E=709381.3906, F=742264.5763, G=773870.6079, H=806115.2165, I=419179.1456, J=5680208  fmt "$"#,##0
```
