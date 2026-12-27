# Cost per supplement Niger 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Value" | D="Source / notes" | E="Additional source / notes"
[2] A="Supplement costs"
[3] B="Cost to procure and ship a vitamin A capsule (2004 USD)" | E="Nutrition International funds the procurement and shipment of vitamin A capsules for VAS programs supported by HKI (see source in next cell). We have not seen documents on Nutrition International's budgets or actual spending for these activities. We instead rely on Neidecker-Gonzales et al. 2007, a literature review of vitamin A supplementation costing analyses, for our estimate of the cost to pro…" | F="HKI country-level technical support related to vitamin A supplementation (unpublished source)" [note]
    C  entered values: C=0.04  fmt "$"#,##0.00
    D  =HYPERLINK("http://journals.sagepub.com/doi/pdf/10.1177/156482650702800307","Neidecker-Gonzales et al. 2007")   <- as written in D3  fmt #,##0
        values: D=Neidecker-Gonzales et al. 2007
[4] B="Cost to procure and ship a vitamin A capsule (2020 USD)" | D="Calculation" | E="See "Inflation adjustment" sheet"
    C  =C3*'Inflation adjustment'!G6   <- as written in C4  fmt "$"#,##0.00
        values: C=0.05460614054
[5] B="Capsule wastage" | D="GiveWell's judgment" [note]
    C  entered values: C=0.1  fmt 0%
[6] B="Cost per vitamin A capsule, accounting for wastage" | D="Calculation"
    C  =C4/(1-C5)   <- as written in C6  fmt "$"#,##0.00
        values: C=0.06067348949
[8] A="In-kind government costs"
[9] B="In-kind government contributions, as a percentage of total costs" | E="We consider this estimate to be a rough best guess. In our cost per treatment analysis for the Schistosomiasis Control Initiative, we use an estimate from Leslie et al. 2011 for the proportion of the total costs of a deworming program that are covered by indirect government contributions (e.g., time use of salaried government officials, office space, etc.). We would guess that VAS programs and dew…"
    C  entered values: C=0.3  fmt 0%
    D  =HYPERLINK("http://www.plosntds.org/article/info%3Adoi%2F10.1371%2Fjournal.pntd.0001326","Leslie et al. 2011")   <- as written in D9
        values: D=Leslie et al. 2011
[11] A="HKI's costs"
[12] B="HKI's 2019 actual expenses on government grants for program implementation in Niger" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!H38:H44)   <- as written in C12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=322911
    E  =HYPERLINK("http://files.givewell.org/files/conversations/HKI_04-23-18_(public).pdf","GiveWell's non-verbatim summary of a conversation with Helen Keller International, April 23, 2018")   <- as written in E12  (pattern 2 of 2 in this row)
        values: E=GiveWell's non-verbatim summary of a con…
[13] B="HKI's 2019 actual expenses on other direct and indirect costs for Niger" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!H27:H37,'HKI 2018-2019 spending'!H46)   <- as written in C13  fmt "$"#,##0
        values: C=541756
[14] B="Allocation of HKI's 2019 spending on regional support and other costs" | D="See "HKI 2018-2019 spending" sheet" | E="Note that an allocation of the funding HKI spent in Sierra Leone is included here. We have allocated funding spent in Sierra Leone across other countries because HKI did not deliver any VAS supplements through mass campaigns in Sierra Leone. It instead spent funding on routine VAS systems." [note] | F="HKI VAS 2019 Annual Report" [note]
    C  ='HKI 2018-2019 spending'!H47/sum('HKI 2018-2019 spending'!C47:H47)*sum('HKI 2018-2019 spending'!I47:J47)   <- as written in C14  fmt "$"#,##0
        values: C=262777.7409
[15] B="HKI's total 2019 spending for Niger" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=1127444.741
[17] A="WHO's costs"
[18] B="WHO's budget for government grants for Niger, first supplementation round 2019" | D="See "Budgets of other organizations" sheet"
    C  =sum('Budgets of other organizations'!D88:D89)   <- as written in C18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=1503270
    E  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_budgets_round_1_2019.xlsx","HKI budgets round 1 2019")   <- as written in E18  (pattern 2 of 2 in this row)
        values: E=HKI budgets round 1 2019
[19] B="WHO's additional direct and indirect costs" | D="GiveWell's guess" | E="HKI has told us that it expects that WHO may incur costs additional to its government grants for program implementation (e.g. staff time), but that it does not have as much on-the-ground presence as HKI or UNICEF. We do not have information on these cost amounts—as a rough guess, we assume that these costs raise WHO's expenditure by 20%." [note]
    C  entered values: C=0.2  fmt 0%
[20] B="Total estimate of WHO's spending, first supplementation round 2019" | D="Calculation"
    C  =C18*(1+C19)   <- as written in C20  fmt "$"#,##0
        values: C=1803924
[22] A="UNICEF's costs"
[23] B="UNICEF's budget for government grants for Niger, first supplementation round, 2019" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!D84   <- as written in C23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=291205
    E  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_budgets_round_1_2019.xlsx","HKI budgets round 1 2019")   <- as written in E23  (pattern 2 of 2 in this row)
        values: E=HKI budgets round 1 2019
[24] B="Estimate of all additional UNICEF direct and indirect expenses (personnel, overheads, etc) for Niger for the first round of 2019" | D="Rough estimate" | E="We have not seen detailed information on UNICEF's budget for supporting VAS campaigns. As a rough estimate, we assume that UNICEF's direct and indirect expenses other than funds budgeted for government grants are proportional to HKI's budgets for government grants and other expenses. See cell formula for our calculation. We are highly uncertain about this estimate."
    C  =C23*$C$15/$C$12-C23   <- as written in C24  fmt "$"#,##0
        values: C=725538.1452
[25] B="UNICEF's spending total for the first round of 2019" | D="Calculation"
    C  =SUM(C23:C24)   <- as written in C25  fmt "$"#,##0
        values: C=1016743.145
[27] A="Targeted population"
[28] B="Targeted population in HKI-supported areas in 2019 round 1" | D=""Supplements delivered in HKI-supported areas" sheet"
    C  ='Supplements delivered in HKI-su'!E40   <- as written in C28  fmt #,##0
        values: C=2080867
[29] B="Targeted population in non-HKI supported areas in 2019 round 1" | D="HKI's responses to GiveWell's questions, October 10, 2020" | E=""All 8 regions in Niger at central level with WHO and UNICEF (Population 5,170,238)""
    C  =5170238-C28   <- as written in C29  fmt #,##0
        values: C=3089371
[31] B="Targeted population in HKI-supported areas in 2019 round 2" | D=""Supplements delivered in HKI-supported areas" sheet"
    C  =sum('Supplements delivered in HKI-su'!E41:E43)   <- as written in C31  fmt #,##0
        values: C=2081801
[32] B="Targeted population in non-HKI supported areas in 2019 round 2" | D="HKI's responses to GiveWell's questions, October 10, 2020" | E=""All 8 regions in Niger at central level with WHO and UNICEF (Population 5,170,238)""
    C  =5170238-C31   <- as written in C32  fmt #,##0
        values: C=3088437
[34] A="Number of supplements delivered"
[35] B="2019 round 1 coverage survey results (six regions)" | D="HKI's coverage surveys, methods and results [2020]" | E=""Coverage (2019)" sheet"
    C  entered values: C=0.936  fmt 0.0%
[36] B="Adjustment to expected coverage for all eight regions, 2019 round 1" | D="GiveWell's guess" | E="HKI's responses to GiveWell's questions, October 10, 2020" [note]
    C  entered values: C=0.9  fmt 0%
[38] B="Number of supplements delivered in all eight regions, first round 2019" | D="Calculation"
    C  =sum(C28:C29)*'Supplements delivered in HKI-su'!H40*C36   <- as written in C38  fmt #,##0
        values: C=4355408.491
[39] B="Number of supplements delivered in HKI-supported areas, second round 2019" | D="Calculation"
    C  =sum('Supplements delivered in HKI-su'!I41:I43)   <- as written in C39  fmt #,##0
        values: C=1825739.477
[41] A="Cost per supplement estimates"
[42] B="HKI's total cost per child covered per supplementation round" | D="Calculation"
    C  =C15/sum(C38:C39)   <- as written in C42  fmt "$"#,##0.00
        values: C=0.1824005422
[43] B="WHO's total cost per child covered per supplementation round" | D="Calculation"
    C  =C20/sum(C38:C39)   <- as written in C43  fmt "$"#,##0.00
        values: C=0.291842876
[44] B="UNICEF's total cost per child covered per supplementation round" | D="Calculation"
    C  =C25/sum(C38:C39)   <- as written in C44  fmt "$"#,##0.00
        values: C=0.1644909895
[45] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C45  fmt "$"#,##0.00
        values: C=0.06067348949
[46] B="In-kind government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C42:C45)/(1-C9)-sum(C42:C45)   <- as written in C46  fmt "$"#,##0.00
        values: C=0.2997462416
[47] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C42:C46)   <- as written in C47  fmt "$"#,##0.00
        values: C=0.9991541388
[49] A="% of total costs"
[50] B="Percentage of total costs covered by HKI" | D="Calculation"
    C  =C42/C47   <- as written in C50  fmt 0%
        values: C=0.1825549584
[51] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C45/C47   <- as written in C51  fmt 0%
        values: C=0.06072485429
[52] B="Percentage of total costs covered by other philanthropic actors" | D="Calculation"
    C  =sum(C43:C44)/C47   <- as written in C52  fmt 0%
        values: C=0.4567201873
[53] B="Government financial costs as a percentage of total costs" | D="We have not seen any government finanical costs in Niger."
    C  entered values: C=0  fmt 0%
[54] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C46/C47   <- as written in C54  fmt 0%
        values: C=0.3
```
