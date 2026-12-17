# Burkina Faso

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Value" | D="Source / notes" | E="Additional source / notes"
[2] A="Supplement costs"
[3] B="Cost to procure and ship a vitamin A capsule (2004 USD)" | E="Nutrition International funds the procurement and shipment of vitamin A capsules for VAS programs supported by Helen Keller (see source in next cell). We have not seen documents on Nutrition International's budgets or actual spending for these activities. We instead rely on Neidecker-Gonzales et al. 2007, a literature review of vitamin A supplementation costing analyses, for our estimate of the co…" [note] | F="Helen Keller country-level technical support related to vitamin A supplementation (unpublished source)"
    C  entered values: C=0.04  fmt "$"#,##0.00
    D  =HYPERLINK("http://journals.sagepub.com/doi/pdf/10.1177/156482650702800307","Neidecker-Gonzales et al. 2007")   <- as written in D3  fmt #,##0
        values: D=Neidecker-Gonzales et al. 2007
[4] B="Cost to procure and ship a vitamin A capsule (2022-23 USD)" | D="Calculation" | E="See "Inflation adjustment" sheet"
    C  =C3*'Inflation adjustment'!G6   <- as written in C4  fmt "$"#,##0.00
        values: C=0.0638073563
[5] B="Capsule wastage" | D="GiveWell's judgment" [note]
    C  entered values: C=0.1  fmt 0%
[6] B="Cost per vitamin A capsule, accounting for wastage" | D="Calculation"
    C  =C4/(1-C5)   <- as written in C6  fmt "$"#,##0.00
        values: C=0.07089706256
[8] A="In-kind government costs"
[9] B="In-kind government contributions, as a percentage of total costs" | D="Leslie et al. 2011" [note] | E="We consider this estimate to be a rough best guess. In our cost per treatment analysis for the Schistosomiasis Control Initiative, we use an estimate from Leslie et al. 2011 for the proportion of the total costs of a deworming program that are covered by in-kind government contributions (e.g., time use of salaried government officials, office space, etc.). We would guess that VAS programs and dewo…"
    C  entered values: C=0.2  fmt 0%
[11] A="Helen Keller's costs"
[12] B="Helen Keller's 2022-mid-2023 actual expenses on government grants for program implemenation in Burkina Faso" | D="See "Helen Keller spending" sheet"
    C  =SUM('Helen Keller spending'!C61:C67)   <- as written in C12  fmt "$"#,##0
        values: C=787418
[13] B="Helen Keller's 2022-mid-2023 actual expenses on other direct and indirect costs for Burkina Faso" | D="See "Helen Keller spending" sheet"
    C  =SUM('Helen Keller spending'!C50:C60,'Helen Keller spending'!C69)   <- as written in C13  fmt "$"#,##0
        values: C=824536
[14] B="Allocation of Helen Keller's 2022-mid-2023 spending on regional support and other costs" | D="See "Helen Keller spending" sheet"
    C  ='Helen Keller spending'!C70/SUM('Helen Keller spending'!C70:K70)*'Helen Keller spending'!L70   <- as written in C14  fmt "$"#,##0
        values: C=182603.6374
[15] B="Helen Keller's total 2022-mid 2023 spending in Burkina Faso" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=1794557.637
[17] B="Helen Keller's mid-2023 - mid-2024 actual expenses on government grants for program implemenation in Burkina Faso"
    C  =SUM('Helen Keller spending'!C16:C22)   <- as written in C17  fmt "$"#,##0
        values: C=509361
[18] B="Helen Keller's mid-2023 - mid-2024 actual expenses on other direct and indirect costs for Burkina Faso"
    C  =SUM('Helen Keller spending'!C5:C15,'Helen Keller spending'!C24)   <- as written in C18  fmt "$"#,##0
        values: C=740792
[19] B="Allocation of Helen Keller's mid-2023 - mid-2024 spending on regional support and other costs"
    C  ='Helen Keller spending'!C25/SUM('Helen Keller spending'!C25:L25)*'Helen Keller spending'!M25   <- as written in C19  fmt "$"#,##0
        values: C=154016.3855
[20] B="Helen Keller's total mid-2023 - mid-2024 spending in Burkina Faso"
    C  =SUM(C17:C19)   <- as written in C20  fmt "$"#,##0
        values: C=1404169.385
[22] B="Helen Keller's total spending, 2022- mid 2024"
    C  =sum(C15,C20)   <- as written in C22  fmt "$"#,##0
        values: C=3198727.023
[24] A="World Bank and government financial contributions"
[25] B="Ministry of Health 2022 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C7   <- as written in C25  fmt "$"#,##0
        values: C=573918
[26] B="Ministry of Health 2022 budget, second vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C8   <- as written in C26  fmt "$"#,##0
        values: C=573918
[27] B="World Bank 2022 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!L7+'Budgets of other organizations'!I7   <- as written in C27  fmt "$"#,##0
        values: C=319685
[28] B="World Bank 2022 budget, second vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!L8+'Budgets of other organizations'!I8   <- as written in C28  fmt "$"#,##0
        values: C=319685
[29] B="Ministry of Health 2023 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C32   <- as written in C29  fmt "$"#,##0
        values: C=573918
[30] B="World Bank 2023 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!L32+'Budgets of other organizations'!I32   <- as written in C30  fmt "$"#,##0
        values: C=319685
[31] B="Ministry of Health 2023 budget, second vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C48   <- as written in C31  fmt "$"#,##0
        values: C=573918
[32] B="World Bank/USAID 2023 budget, second vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!E48   <- as written in C32  fmt "$"#,##0
        values: C=249415.5
[33] B="Ministry of Health 2024 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C49   <- as written in C33  fmt "$"#,##0
        values: C=573918
[34] B="World Bank/USAID 2024 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!E49   <- as written in C34  fmt "$"#,##0
        values: C=249415.5
[35] B="Estimate of Ministry of Health spending for all campaign rounds, 2022-mid-2024" | D="Calculation"
    C  =SUM(C25:C26,C29,C31,C33)   <- as written in C35  fmt "$"#,##0
        values: C=2869590
[36] B="Estimate of World Bank/USAID spending for all campaign rounds, 2022-mid-2024" | D="Calculation"
    C  =SUM(C27:C28,C30,C32,C34)   <- as written in C36  fmt "$"#,##0
        values: C=1457886
[38] A="Number of supplements delivered"
[39] B="Supplements delivered in Helen Keller-supported areas, 2022-mid-2024" | D="See "Supplements delivered" sheet."
    C  =sum('Supplements delivered'!J2:J6,'Supplements delivered'!J15:J18,'Supplements delivered'!J28:J31,'Supplements delivered'!J41:J44,'Supplements delivered'!J54:J58 )   <- as written in C39  fmt #,##0
        values: C=4681259.9
[40] B="Target population adjustment" [note] | D="Rough guess"
    C  entered values: C=0.9  fmt 0%
[41] B="Supplements delivered in Helen Keller-supported areas, 2022-mid-2024, adjusted for target population" | D="Calculation"
    C  =C39*C40   <- as written in C41  fmt #,##0
        values: C=4213133.91
[43] A="Targeted populations"
[44] B="Targeted population in Helen Keller-supported areas, first campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E2:E6)   <- as written in C44  fmt #,##0
        values: C=1202566
[45] B="Targeted population in non-Helen Keller-supported areas, first campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E7:E14)   <- as written in C45  fmt #,##0
        values: C=2378556
[47] B="Targeted population in Helen Keller-supported areas, second campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E15:E18)   <- as written in C47  fmt #,##0
        values: C=1073705
[48] B="Targeted population in non-Helen Keller-supported areas, second campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E19:E27)   <- as written in C48  fmt #,##0
        values: C=2507417
[50] B="Targeted population in Helen Keller-supported areas, first campaign round, 2023" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E28:E31)   <- as written in C50  fmt #,##0
        values: C=1092488
[51] B="Targeted population in non-Helen Keller-supported areas, first campaign round, 2023" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E32:E40)   <- as written in C51  fmt #,##0
        values: C=2554303
[53] B="Targeted population in Helen Keller-supported areas, second campaign round, 2023" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E41:E44)   <- as written in C53  fmt #,##0
        values: C=1092488
[54] B="Targeted population in non-Helen Keller-supported areas, second campaign round, 2023" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E45:E53)   <- as written in C54  fmt #,##0
        values: C=2554303
[56] B="Targeted population in Helen Keller-supported areas, first campaign round, 2024" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E54:E58)   <- as written in C56  fmt #,##0
        values: C=1240653
[57] B="Targeted population in non-Helen Keller-supported areas, first campaign round, 2024" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E59:E66)   <- as written in C57  fmt #,##0
        values: C=2464003
[59] B="Proportion of the Ministry of Health's costs to attribute to Helen Keller-supported areas" | D="Calculation" | E="It is our understanding that the Ministry of Health's contributions were not only allocated to Helen Keller-supported areas. We assume here that the Ministry of Health's contributions are proportionally allocated to Helen Keller-supported geographic areas and non-Helen Keller-supported geographic areas based on target population size. We have not seen detailed descriptions of the Ministry of Healt…"
    C  =sum(C44,C47,C50,C53,C56)/sum(C44:C57)   <- as written in C59  fmt 0%
        values: C=0.3139729441
[60] B="Proportion of the World Bank's costs to attribute to Helen Keller-supported areas" | D="Calculation" | E="It is our understanding that the World Bank's contributions were not only allocated to Helen Keller-supported areas. We assume here that the World Bank's contributions are proportionally allocated to Helen Keller-supported geographic areas and non-Helen Keller-supported geographic areas based on target population size. We have not seen detailed descriptions of the World Bank's role in vitamin A su…"
    C  =sum(C44,C47,C50,C53,C56)/sum(C44:C57)   <- as written in C60  fmt 0%
        values: C=0.3139729441
[62] A="Cost per supplement estimates"
[63] B="Helen Keller's total cost per child covered per supplementation round" | D="Calculation"
    C  =C22/C41   <- as written in C63  fmt "$"#,##0.00
        values: C=0.7592274756
[64] B="The World Bank's total cost per child covered per supplementation round" | D="Calculation"
    C  =C36*C60/C41   <- as written in C64  fmt "$"#,##0.00
        values: C=0.108645196
[65] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C65  fmt "$"#,##0.00
        values: C=0.07089706256
[66] B="Government financial costs per child covered per supplementation round" | D="Calculation"
    C  =C35*C59/C41   <- as written in C66  fmt "$"#,##0.00
        values: C=0.2138487976
[67] B="In-kind government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C63:C66)/(1-C9)-sum(C63:C66)   <- as written in C67  fmt "$"#,##0.00
        values: C=0.2881546329
[68] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C63:C67)   <- as written in C68  fmt "$"#,##0.00
        values: C=1.440773165
[70] A="% of total costs"
[71] B="Percentage of total costs covered by Helen Keller" | D="Calculation"
    C  =C63/C68   <- as written in C71  fmt 0%
        values: C=0.526958368
[72] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C65/C68   <- as written in C72  fmt 0%
        values: C=0.04920765065
[73] B="Percentage of total costs covered by other philanthropic actors" | D="Calculation"
    C  =SUM(C64)/C68   <- as written in C73  fmt 0%
        values: C=0.07540756498
[74] B="Government financial costs as a percentage of total costs" | D="Calculation"
    C  =C66/C68   <- as written in C74  fmt 0%
        values: C=0.1484264163
[75] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C67/C68   <- as written in C75  fmt 0%
        values: C=0.2
[76] B="Check sum:"
    C  =SUM(C71:C75)   <- as written in C76  fmt 0%
        values: C=1
```
