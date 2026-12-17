# Cost per supplement Burkina Fas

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
[8] A="Indirect government costs"
[9] B="Indirect government contributions, as a percentage of total costs" | E="We consider this estimate to be a rough best guess. In our cost per treatment analysis for the Schistosomiasis Control Initiative, we use an estimate from Leslie et al. 2011 for the proportion of the total costs of a deworming program that are covered by indirect government contributions (e.g., time use of salaried government officials, office space, etc.). We would guess that VAS programs and dew…"
    C  entered values: C=0.3  fmt 0%
    D  =HYPERLINK("http://www.plosntds.org/article/info%3Adoi%2F10.1371%2Fjournal.pntd.0001326","Leslie et al. 2011")   <- as written in D9
        values: D=Leslie et al. 2011
[11] A="HKI's costs"
[12] B="HKI's 2018 actual expenses on government grants for program implementation in Burkina Faso" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!E14:E19)   <- as written in C12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=152661
    E  =HYPERLINK("http://files.givewell.org/files/conversations/HKI_04-23-18_(public).pdf","GiveWell's non-verbatim summary of a conversation with Helen Keller International, April 23, 2018")   <- as written in E12  (pattern 2 of 2 in this row)
        values: E=GiveWell's non-verbatim summary of a con…
[13] B="HKI's 2018 actual expenses on other direct and indirect costs for Burkina Faso" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!E4:E13,'HKI 2018-2019 spending'!E21)   <- as written in C13  fmt "$"#,##0
        values: C=338879
[14] B="Allocation of HKI's 2018 actual expenses on regional support, headquarters costs, and other costs" | D="See "HKI 2018-2019 spending" sheet" | E="Note that an allocation of the funding HKI spent in Sierra Leone is included here. We have allocated funding spent in Sierra Leone across other countries because HKI did not deliver any VAS supplements through mass campaigns in Sierra Leone. It instead spent funding on routine VAS systems." | F="HKI annual report to GiveWell 2018" [note]
    C  ='HKI 2018-2019 spending'!E22/sum('HKI 2018-2019 spending'!C22:F22)*sum('HKI 2018-2019 spending'!G22:H22)   <- as written in C14  fmt "$"#,##0
        values: C=53167.84215
[15] B="HKI's total 2018 actual expenses in Burkina Faso" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=544707.8422
[16] B="HKI's 2019 actual expenses on government grants for program implementation in Burkina Faso" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!E38:E44)   <- as written in C16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=179784
    E  =HYPERLINK("http://files.givewell.org/files/conversations/HKI_04-23-18_(public).pdf","GiveWell's non-verbatim summary of a conversation with Helen Keller International, April 23, 2018")   <- as written in E16  (pattern 2 of 2 in this row)
        values: E=GiveWell's non-verbatim summary of a con…
[17] B="HKI's 2019 actual expenses on other direct and indirect costs for Burkina Faso" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!E27:E37,'HKI 2018-2019 spending'!E46)   <- as written in C17  fmt "$"#,##0
        values: C=385259
[18] B="Allocation of HKI's 2019 spending on regional support and other costs" | D="See "HKI 2018-2019 spending" sheet" | E="Note that an allocation of the funding HKI spent in Sierra Leone is included here. We have allocated funding spent in Sierra Leone across other countries because HKI did not deliver any VAS supplements through mass campaigns in Sierra Leone. It instead spent funding on routine VAS systems." | F="HKI VAS 2019 Annual Report" [note]
    C  ='HKI 2018-2019 spending'!E47/sum('HKI 2018-2019 spending'!C47:H47)*sum('HKI 2018-2019 spending'!I47:J47)   <- as written in C18  fmt "$"#,##0
        values: C=171720.1224
[19] B="HKI's total 2019 spending in Burkina Faso" | D="Calculation"
    C  =sum(C16:C18)   <- as written in C19  fmt "$"#,##0
        values: C=736763.1224
[20] B="Total of HKI's 2018 and 2019 actual expenses for Burkina Faso" | D="Calculation"
    C  =sum(C15,C19)   <- as written in C20  fmt "$"#,##0
        values: C=1281470.965
[22] A="Global Fund and government financial contributions"
[23] B="Global Fund 2019 budget for government grants for program implementation in Burkina Faso, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet" | E="We assume that the Global Fund is primarily acting as a funder (rather than an implementing organization, like HKI and UNICEF), so we do not add additional direct and indirect expenses for the Global Fund. We have not seen detailed descriptions of the Global Fund's role in this vitamin A supplemenation round, so we are uncertain about this assumption."
    C  ='Budgets of other organizations'!D39   <- as written in C23  fmt "$"#,##0
        values: C=151945
[24] B="Ministry of Health 2019 budget, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!D37   <- as written in C24  fmt "$"#,##0
        values: C=455834
[25] B="Estimate of Ministry of Health budget for all campaign rounds, 2018-2019" | D="Calculation" | E="Direct financial contributions from the Ministry of Health are not included in HKI's budgets for other organizations for the first or second rounds of 2018 (see "HKI budgets of other organizations" sheet). However, it is our understanding that the Ministry of Health's 2019 contributions were for community health workers, which we expect should be counted for each distribution. HKI has also told us…" [note]
    C  =C24*4   <- as written in C25  fmt "$"#,##0
        values: C=1823336
[27] A="Number of supplements delivered"
[28] B="Supplements delivered in HKI-supported areas, 2018-2019" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!I2:I13)   <- as written in C28  fmt #,##0
        values: C=1759566.474
[30] A="Targeted populations"
[31] B="Targeted population in HKI-supported areas, first campaign round, 2018" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!E2:E4)   <- as written in C31  fmt #,##0
        values: C=612081
[32] B="Targeted population in non-HKI-supported areas, first campaign round, 2018" | D="See "HKI population targets" sheet"
    C  =sum('HKI population targets 2018'!B40,'HKI population targets 2018'!E40)-C31   <- as written in C32  fmt #,##0
        values: C=2551482
[34] B="Targeted population in HKI-supported areas, second campaign round, 2018" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!E5:E7)   <- as written in C34  fmt #,##0
        values: C=598671
[35] B="Targeted population in non-HKI-supported areas, second campaign round, 2018" | D="See "HKI population targets" sheet"
    C  =sum('HKI population targets 2018'!B40,'HKI population targets 2018'!E40)-C34   <- as written in C35  fmt #,##0
        values: C=2564892
[37] B="Targeted population in HKI-supported areas, first campaign round, 2019" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!E8)   <- as written in C37  fmt #,##0
        values: C=573155
[38] B="Targeted population in non-HKI-supported areas, first campaign round, 2019" | D="HKI VAS annual report Burkina Faso 2019" [note]
    C  entered values: C=2672219  fmt #,##0
[40] B="Targeted population in HKI-supported areas, second campaign round, 2019" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!E11)   <- as written in C40  fmt #,##0
        values: C=573155
[41] B="Targeted population in non-HKI-supported areas, second campaign round, 2019" | D="HKI VAS annual report Burkina Faso 2019" [note]
    C  entered values: C=2672219  fmt #,##0
[43] B="Proportion of the Global Fund's costs to attribute to HKI-supported areas" | D="Calculation" | E="It is our understanding that the Global Fund's contributions were not only allocated to HKI-supported areas. We assume here that the Global Fund's contributions are proportionally allocated to HKI-supported geographic areas and non-HKI-supported geographic areas based on target population size. We have not seen detailed descriptions of the Global Fund's role in vitamin A supplemenation campaigns, …"
    C  =C37/sum(C37:C38)   <- as written in C43  fmt 0%
        values: C=0.176606764
[44] B="Proportion of the Ministry of Health's costs to attribute to HKI-supported areas" | D="Calculation" | E="It is our understanding that the Ministry of Health's contributions were not only allocated to HKI-supported areas. We assume here that the Ministry of Health's contributions are proportionally allocated to HKI-supported geographic areas and non-HKI-supported geographic areas based on target population size. We have not seen detailed descriptions of the Ministry of Health's spending across the vit…"
    C  =sum(C31,C34,C37,C40)/sum(C31:C41)   <- as written in C44  fmt 0%
        values: C=0.1838886854
[46] A="Cost per supplement estimates"
[47] B="HKI's total cost per child covered per supplementation round" | D="Calculation"
    C  =C20/C28   <- as written in C47  fmt "$"#,##0.00
        values: C=0.7282878957
[48] B="The Global Fund's total cost per child covered per supplementation round" | D="Calculation"
    C  =C23*C43/C28   <- as written in C48  fmt "$"#,##0.00
        values: C=0.01525063994
[49] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C49  fmt "$"#,##0.00
        values: C=0.06067348949
[50] B="Government financial costs per child covered per supplementation round" | D="Calculation"
    C  =C25*C44/C28   <- as written in C50  fmt "$"#,##0.00
        values: C=0.1905531079
[51] B="In-kind government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C47:C50)/(1-C9)-sum(C47:C50)   <- as written in C51  fmt "$"#,##0.00
        values: C=0.4263279142
[52] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C47:C51)   <- as written in C52  fmt "$"#,##0.00
        values: C=1.421093047
[54] A="% of total costs"
[55] B="Percentage of total costs covered by HKI" | D="Calculation"
    C  =C47/C52   <- as written in C55  fmt 0%
        values: C=0.5124843142
[56] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C49/C52   <- as written in C56  fmt 0%
        values: C=0.042694945
[57] B="Percentage of total costs covered by other philanthropic actors" | D="Calculation"
    C  =C48/C52   <- as written in C57  fmt 0%
        values: C=0.0107316266
[58] B="Government financial costs as a percentage of total costs" | D="Calculation"
    C  =C50/C52   <- as written in C58  fmt 0%
        values: C=0.1340891142
[59] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C51/C52   <- as written in C59  fmt 0%
        values: C=0.3
```
