# Burkina Faso

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Value" | D="Source / notes" | E="Additional source / notes"
[2] A="Supplement costs"
[3] B="Cost to procure and ship a vitamin A capsule (2004 USD)" | E="Nutrition International funds the procurement and shipment of vitamin A capsules for VAS programs supported by HKI (see source in next cell). We have not seen documents on Nutrition International's budgets or actual spending for these activities. We instead rely on Neidecker-Gonzales et al. 2007, a literature review of vitamin A supplementation costing analyses, for our estimate of the cost to pro…" [note] | F="HKI country-level technical support related to vitamin A supplementation (unpublished source)"
    C  entered values: C=0.04  fmt "$"#,##0.00
    D  =HYPERLINK("http://journals.sagepub.com/doi/pdf/10.1177/156482650702800307","Neidecker-Gonzales et al. 2007")   <- as written in D3  fmt #,##0
        values: D=Neidecker-Gonzales et al. 2007
[4] B="Cost to procure and ship a vitamin A capsule (2022-23 USD)" | D="Calculation" | E="See "Inflation adjustment" sheet"
    C  =C3*'Inflation adjustment'!G6   <- as written in C4  fmt "$"#,##0.00
        values: C=0.06264597468
[5] B="Capsule wastage" | D="GiveWell's judgment" [note]
    C  entered values: C=0.1  fmt 0%
[6] B="Cost per vitamin A capsule, accounting for wastage" | D="Calculation"
    C  =C4/(1-C5)   <- as written in C6  fmt "$"#,##0.00
        values: C=0.06960663853
[8] A="In-kind government costs"
[9] B="In-kind government contributions, as a percentage of total costs" | E="We consider this estimate to be a rough best guess. In our cost per treatment analysis for the Schistosomiasis Control Initiative, we use an estimate from Leslie et al. 2011 for the proportion of the total costs of a deworming program that are covered by in-kind government contributions (e.g., time use of salaried government officials, office space, etc.). We would guess that VAS programs and dewo…"
    C  entered values: C=0.3  fmt 0%
    D  =HYPERLINK("http://www.plosntds.org/article/info%3Adoi%2F10.1371%2Fjournal.pntd.0001326","Leslie et al. 2011")   <- as written in D9
        values: D=Leslie et al. 2011
[11] A="HKI's costs"
[12] B="HKI's 2022-mid-2023 actual expenses on government grants for program implemenation in Burkina Faso" | D="See "HKI spending" sheet"
    C  =SUM('HKI spending'!C16:C22)   <- as written in C12  fmt "$"#,##0
        values: C=787418
[13] B="HKI's 2022-mid-2023 actual expenses on other direct and indirect costs for Burkina Faso" | D="See "HKI spending" sheet"
    C  =SUM('HKI spending'!C5:C15,'HKI spending'!C24)   <- as written in C13  fmt "$"#,##0
        values: C=824536
[14] B="Allocation of HKI's 2022-mid-2023 spending on regional support and other costs" | D="See "HKI spending" sheet"
    C  ='HKI spending'!C25/SUM('HKI spending'!C25:K25)*'HKI spending'!L25   <- as written in C14  fmt "$"#,##0
        values: C=182603.6374
[15] B="HKI's total 2022-mid 2023 spending in Burkina Faso" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=1794557.637
[17] A="World Bank and government financial contributions"
[18] B="Ministry of Health 2022 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C7   <- as written in C18  fmt "$"#,##0
        values: C=573918
[19] B="Ministry of Health 2022 budget, second vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C8   <- as written in C19  fmt "$"#,##0
        values: C=573918
[20] B="World Bank 2022 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!L7+'Budgets of other organizations'!I7   <- as written in C20  fmt "$"#,##0
        values: C=319685
[21] B="World Bank 2022 budget, second vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!L8+'Budgets of other organizations'!I8   <- as written in C21  fmt "$"#,##0
        values: C=319685
[22] B="Ministry of Health 2023 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!C32   <- as written in C22  fmt "$"#,##0
        values: C=573918
[23] B="World Bank 2023 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!L32+'Budgets of other organizations'!I32   <- as written in C23  fmt "$"#,##0
        values: C=319685
[24] B="Estimate of Ministry of Health spending for all campaign rounds, 2022-mid-2023" | D="Calculation"
    C  =SUM(C18:C19,C22)   <- as written in C24  fmt "$"#,##0
        values: C=1721754
[25] B="Estimate of World Bank spending for all campaign rounds, 2022-mid-2023" | D="Calculation"
    C  =SUM(C20:C21,C23)   <- as written in C25  fmt "$"#,##0
        values: C=959055
[27] A="Number of supplements delivered"
[28] B="Supplements delivered in HKI-supported areas, 2022-mid-2023" | D="See "Supplements delivered" sheet."
    C  =sum('Supplements delivered'!J2:J6,'Supplements delivered'!J15:J18,'Supplements delivered'!J28:J31)   <- as written in C28  fmt #,##0
        values: C=2930820.33
[29] B="Target population adjustment" [note] | D="Rough guess"
    C  entered values: C=0.9  fmt 0%
[30] B="Supplements delivered in HKI-supported areas, 2022-mid-2023, adjusted for target population" | D="Calculation"
    C  =C28*C29   <- as written in C30  fmt #,##0
        values: C=2637738.297
[32] A="Targeted populations"
[33] B="Targeted population in HKI-supported areas, first campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E2:E6)   <- as written in C33  fmt #,##0
        values: C=1202566
[34] B="Targeted population in non-HKI-supported areas, first campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E7:E14)   <- as written in C34  fmt #,##0
        values: C=2378556
[36] B="Targeted population in HKI-supported areas, second campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E15:E18)   <- as written in C36  fmt #,##0
        values: C=1073705
[37] B="Targeted population in non-HKI-supported areas, second campaign round, 2022" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E19:E27)   <- as written in C37  fmt #,##0
        values: C=2507417
[39] B="Targeted population in HKI-supported areas, first campaign round, 2023" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E28:E31)   <- as written in C39  fmt #,##0
        values: C=1092488
[40] B="Targeted population in non-HKI-supported areas, first campaign round, 2023" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!E32:E40)   <- as written in C40  fmt #,##0
        values: C=2554303
[42] B="Proportion of the Ministry of Health's costs to attribute to HKI-supported areas" | D="Calculation" | E="It is our understanding that the Ministry of Health's contributions were not only allocated to HKI-supported areas. We assume here that the Ministry of Health's contributions are proportionally allocated to HKI-supported geographic areas and non-HKI-supported geographic areas based on target population size. We have not seen detailed descriptions of the Ministry of Health's spending across the vit…"
    C  =sum(C33,C36,C39)/sum(C33:C40)   <- as written in C42  fmt 0%
        values: C=0.3116614018
[43] B="Proportion of the World Bank's costs to attribute to HKI-supported areas" | D="Calculation" | E="It is our understanding that the World Bank's contributions were not only allocated to HKI-supported areas. We assume here that the World Bank's contributions are proportionally allocated to HKI-supported geographic areas and non-HKI-supported geographic areas based on target population size. We have not seen detailed descriptions of the World Bank's role in vitamin A supplementation campaigns, so…"
    C  =sum(C33,C36,C39)/sum(C33:C40)   <- as written in C43  fmt 0%
        values: C=0.3116614018
[45] A="Cost per supplement estimates"
[46] B="HKI's total cost per child covered per supplementation round" | D="Calculation"
    C  =C15/C30   <- as written in C46  fmt "$"#,##0.00
        values: C=0.6803395316
[47] B="The World Bank's total cost per child covered per supplementation round" | D="Calculation"
    C  =C25*C43/C30   <- as written in C47  fmt "$"#,##0.00
        values: C=0.1133169375
[48] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C48  fmt "$"#,##0.00
        values: C=0.06960663853
[49] B="Government financial costs per child covered per supplementation round" | D="Calculation"
    C  =C24*C42/C30   <- as written in C49  fmt "$"#,##0.00
        values: C=0.203433474
[50] B="In-kind government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C46:C49)/(1-C9)-sum(C46:C49)   <- as written in C50  fmt "$"#,##0.00
        values: C=0.4571556778
[51] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C46:C50)   <- as written in C51  fmt "$"#,##0.00
        values: C=1.523852259
[53] A="% of total costs"
[54] B="Percentage of total costs covered by HKI" | D="Calculation"
    C  =C46/C51   <- as written in C54  fmt 0%
        values: C=0.4464602965
[55] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C48/C51   <- as written in C55  fmt 0%
        values: C=0.04567807549
[56] B="Percentage of total costs covered by other philanthropic actors" | D="Calculation"
    C  =SUM(C47)/C51   <- as written in C56  fmt 0%
        values: C=0.07436215472
[57] B="Government financial costs as a percentage of total costs" | D="Calculation"
    C  =C49/C51   <- as written in C57  fmt 0%
        values: C=0.1334994733
[58] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C50/C51   <- as written in C58  fmt 0%
        values: C=0.3
[59] B="Check sum:"
    C  =SUM(C54:C58)   <- as written in C59  fmt 0%
        values: C=1
```
