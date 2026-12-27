# Cost per supplement Guinea 2018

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
[12] B="HKI's 2018 actual expenses on government grants for program implementation in Guinea" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!C14:C19)   <- as written in C12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=389868
    E  =HYPERLINK("http://files.givewell.org/files/conversations/HKI_04-23-18_(public).pdf","GiveWell's non-verbatim summary of a conversation with Helen Keller International, April 23, 2018")   <- as written in E12  (pattern 2 of 2 in this row)
        values: E=GiveWell's non-verbatim summary of a con…
[13] B="HKI's 2018 actual expenses on other direct and indirect costs for Guinea" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!C4:C13,'HKI 2018-2019 spending'!C21)   <- as written in C13  fmt "$"#,##0
        values: C=428200
[14] B="Allocation of HKI's 2018 actual expenses on regional support and other costs" | D="See "HKI 2018-2019 spending" sheet" | E="Note that an allocation of the funding HKI spent in Sierra Leone is included here. We have allocated funding spent in Sierra Leone across other countries because HKI did not deliver any VAS supplements through mass campaigns in Sierra Leone. It instead spent funding on routine VAS systems." | F="HKI annual report to GiveWell 2018" [note]
    C  ='HKI 2018-2019 spending'!C22/sum('HKI 2018-2019 spending'!C22:F22)*sum('HKI 2018-2019 spending'!G22:H22)   <- as written in C14  fmt "$"#,##0
        values: C=88487.02098
[15] B="HKI's total 2018 actual expenses for Guinea" | D="Calculation"
    C  =sum(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=906555.021
[16] B="HKI's 2019 actual expenses on government grants for program implementation in Guinea" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!C38:C44)   <- as written in C16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=380625
    E  =HYPERLINK("http://files.givewell.org/files/conversations/HKI_04-23-18_(public).pdf","GiveWell's non-verbatim summary of a conversation with Helen Keller International, April 23, 2018")   <- as written in E16  (pattern 2 of 2 in this row)
        values: E=GiveWell's non-verbatim summary of a con…
[17] B="HKI's 2019 actual expenses of other direct and indirect costs for Guinea" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!C27:C37,'HKI 2018-2019 spending'!C46)   <- as written in C17  fmt "$"#,##0
        values: C=439119
[18] B="Allocation of HKI's 2019 spending on regional support and other costs" | D="See "HKI 2018-2019 spending" sheet" | E="Note that an allocation of the funding HKI spent in Sierra Leone is included here. We have allocated funding spent in Sierra Leone across other countries because HKI did not deliver any VAS supplements through mass campaigns in Sierra Leone. It instead spent funding on routine VAS systems." | F="HKI VAS 2019 Annual Report" [note]
    C  ='HKI 2018-2019 spending'!C47/sum('HKI 2018-2019 spending'!C47:H47)*sum('HKI 2018-2019 spending'!I47:J47)   <- as written in C18  fmt "$"#,##0
        values: C=249125.3586
[19] B="HKI's total 2019 spending in Guinea" | D="Calculation"
    C  =sum(C16:C18)   <- as written in C19  fmt "$"#,##0
        values: C=1068869.359
[20] B="Total of HKI's 2018 and 2019 actual expenses for Guinea" | D="Calculation"
    C  =sum(C15,C19)   <- as written in C20  fmt "$"#,##0
        values: C=1975424.38
[21] B="% of HKI's 2018 and 2019 expenses allocated to government grants for program implementation" | D="Calculation"
    C  =sum(C12,C16)/C20   <- as written in C21  fmt 0%
        values: C=0.390039228
[22] A="WHO's costs"
[23] B="WHO's 2019 budget for government grants for program implementation in Guinea, first vitamin A supplementation round" | D="See "Budgets of other organizations" sheet" | E="We assume that WHO is primarily acting as a funder (rather than an implementing organization, like HKI), so we do not add additional direct and indirect expenses for WHO."
    C  ='Budgets of other organizations'!H41   <- as written in C23  fmt "$"#,##0
        values: C=777149
[24] B="Estimate of WHO's 2018-2019 budget for grants for program implementation in Guinea" | D="Calculation" | E="HKI distribution methods for VAS mass distribution campaigns" [note]
    C  =C23*2   <- as written in C24  fmt "$"#,##0
        values: C=1554298
[25] B="WHO's additional direct and indirect costs" | D="GiveWell's guess" | E="HKI has told us that it expects that WHO may incur costs additional to its government grants for program implementation (e.g. staff time), but that it does not have as much on-the-ground presence as HKI or UNICEF. We do not have information on these cost amounts—as a rough guess, we assume that these costs raise WHO's expenditure by 20%." [note]
    C  entered values: C=0.2  fmt 0%
[26] B="Total estimate of WHO's 2018-2019 expenses in Guinea" | D="Calculation"
    C  =C24*(1+C25)   <- as written in C26  fmt "$"#,##0
        values: C=1865157.6
[28] A="Number of supplements delivered"
[29] B="Supplements delivered in HKI-supported areas, 2018-2019" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!I15:I24)   <- as written in C29  fmt #,##0
        values: C=3083500.751
[31] A="Targeted populations"
[32] B="Targeted population in HKI-supported areas, first supplementation round, 2018" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  ='Supplements delivered in HKI-su'!E15   <- as written in C32  fmt #,##0
        values: C=623826
[33] B="Targeted population in non-HKI-supported areas, first supplementation round, 2018"
    C  =sum(36747,195983,59085,315119,33680,179626,25978,138551,53534,285516,42037,225041)   <- as written in C33  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1590897
    D  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Guinea_round_1_2018.pdf","HKI post-event coverage survey report, Guinea round 1 2018")   <- as written in D33  (pattern 2 of 2 in this row)
        values: D=HKI post-event coverage survey report, G…
[35] B="Targeted population in HKI-supported areas, second supplementation round, 2018" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  ='Supplements delivered in HKI-su'!E16   <- as written in C35  fmt #,##0
        values: C=858307
[36] B="Targeted population in non-HKI-supported areas, second supplementation round, 2018" | D="Calculation" | E="We have not seen specific population estimates for non-HKI-supported areas for the second supplementation round of 2018. We assume in this calculation that the total targeted population size is the same as it was in the first round of 2018."
    C  =sum(C32:C33)-C35   <- as written in C36  fmt #,##0
        values: C=1356416
[38] B="Targeted population in HKI-supported areas, first supplementation round, 2019" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!E17:E21)   <- as written in C38  fmt #,##0
        values: C=1152336
[39] B="Targeted population in non-HKI-supported areas, first supplementation round, 2019" | D="HKI, annual report, Guinea, 2019" [note]
    C  =sum(433432,203158,236099,307904)   <- as written in C39  fmt #,##0
        values: C=1180593
[41] B="Targeted population in HKI-supported areas, second supplementation round, 2019" | D="See "Supplements delivered in HKI-supported areas" sheet."
    C  =sum('Supplements delivered in HKI-su'!E22:E24)   <- as written in C41  fmt #,##0
        values: C=1156176
[42] B="Targeted population in non-HKI-supported areas, second supplementation round, 2019" | D="HKI, annual report, Guinea, 2019" [note]
    C  =sum(220240,399691,180579,361474)   <- as written in C42  fmt #,##0
        values: C=1161984
[44] B="Proportion of WHO costs to attribute to HKI-supported areas" | D="Calculation" | E="Our understanding is that WHO contributed to VAS campaigns in Guinea in the second round of 2018 and first round of 2019 (see "WHO's costs" section above). It is also our understanding that WHO's contributions were not allocated only to HKI-supported areas. We assume here that WHO's contributions are proportionally allocated to HKI-supported geographic areas and non-HKI-supported geographic areas …"
    C  =sum(C35,C38)/sum(C35:C39)   <- as written in C44  fmt 0%
        values: C=0.4421277178
[46] A="Cost per supplement estimates"
[47] B="HKI's total cost per child covered per supplementation round" | D="Calculation"
    C  =C20/C29   <- as written in C47  fmt "$"#,##0.00
        values: C=0.6406433917
[48] B="WHO's total cost per child covered per supplementation round" | D="Calculation"
    C  =C26*C44/C29   <- as written in C48  fmt "$"#,##0.00
        values: C=0.2674355998
[49] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C49  fmt "$"#,##0.00
        values: C=0.06067348949
[50] B="Total indirect government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C47:C49)/(1-C9)-sum(C47:C49)   <- as written in C50  fmt "$"#,##0.00
        values: C=0.4151796348
[51] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C47:C50)   <- as written in C51  fmt "$"#,##0.00
        values: C=1.383932116
[53] A="% of total costs"
[54] B="Percentage of total costs covered by HKI" | D="Calculation"
    C  =C47/C51   <- as written in C54  fmt 0%
        values: C=0.4629153297
[55] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C49/C51   <- as written in C55  fmt 0%
        values: C=0.0438413769
[56] B="Percentage of total costs covered by other philanthropic actors" | D="Calculation"
    C  =C48/C51   <- as written in C56  fmt 0%
        values: C=0.1932432934
[57] B="Government financial costs as a percentage of total costs" | D="We have not seen any government finanical costs in Guinea."
    C  entered values: C=0  fmt 0%
[58] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C50/C51   <- as written in C58  fmt 0%
        values: C=0.3
```
