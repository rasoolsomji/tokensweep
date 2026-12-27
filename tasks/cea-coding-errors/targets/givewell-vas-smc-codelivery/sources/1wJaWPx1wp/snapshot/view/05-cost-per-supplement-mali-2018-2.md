# Cost per supplement Mali 2018-2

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
[12] B="HKI's 2018 actual expenses on government grants for program implementation in Mali" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!D14:D19)   <- as written in C12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=214871
    E  =HYPERLINK("http://files.givewell.org/files/conversations/HKI_04-23-18_(public).pdf","GiveWell's non-verbatim summary of a conversation with Helen Keller International, April 23, 2018")   <- as written in E12  (pattern 2 of 2 in this row)
        values: E=GiveWell's non-verbatim summary of a con…
[13] B="HKI's 2018 actual expenses on other direct and indirect costs for Mali" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!D4:D13,'HKI 2018-2019 spending'!D21)   <- as written in C13  fmt "$"#,##0
        values: C=369630
[14] B="Allocation of HKI's 2018 actual expenses on regional support and headquarters costs" | D="See "HKI 2018-2019 spending" sheet" | E="Note that an allocation of the funding HKI spent in Sierra Leone is included here. We have allocated funding spent in Sierra Leone across other countries because HKI did not deliver any VAS supplements through mass campaigns in Sierra Leone. It instead spent funding on routine VAS systems." | F="HKI annual report to GiveWell 2018" [note]
    C  ='HKI 2018-2019 spending'!D22/sum('HKI 2018-2019 spending'!C22:F22)*sum('HKI 2018-2019 spending'!G22:H22)   <- as written in C14  fmt "$"#,##0
        values: C=63223.04778
[15] B="HKI's total 2018 actual expenses in Mali" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=647724.0478
[16] B="HKI's 2019 actual expenses on government grants for program implementation in Mali" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!D38:D44)   <- as written in C16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=209473
    E  =HYPERLINK("http://files.givewell.org/files/conversations/HKI_04-23-18_(public).pdf","GiveWell's non-verbatim summary of a conversation with Helen Keller International, April 23, 2018")   <- as written in E16  (pattern 2 of 2 in this row)
        values: E=GiveWell's non-verbatim summary of a con…
[17] B="HKI's 2019 actual expenses of other direct and indirect costs for Mali" | D="See "HKI 2018-2019 spending" sheet"
    C  =sum('HKI 2018-2019 spending'!D27:D37,'HKI 2018-2019 spending'!D46)   <- as written in C17  fmt "$"#,##0
        values: C=364663
[18] B="Allocation of HKI's 2019 spending on regional support and other costs" | D="See "HKI 2018-2019 spending" sheet" | E="Note that an allocation of the funding HKI spent in Sierra Leone is included here. We have allocated funding spent in Sierra Leone across other countries because HKI did not deliver any VAS supplements through mass campaigns in Sierra Leone. It instead spent funding on routine VAS systems." | F="HKI VAS 2019 Annual Report" [note]
    C  ='HKI 2018-2019 spending'!D47/sum('HKI 2018-2019 spending'!C47:H47)*sum('HKI 2018-2019 spending'!I47:J47)   <- as written in C18  fmt "$"#,##0
        values: C=174483.5423
[19] B="HKI's total 2019 actual expenses in Mali" | D="Calculation"
    C  =SUM(C16:C18)   <- as written in C19  fmt "$"#,##0
        values: C=748619.5423
[20] B="Total of HKI's 2018 and 2019 actual expenses for Mali" | D="Calculation"
    C  =sum(C15,C19)   <- as written in C20  fmt "$"#,##0
        values: C=1396343.59
[22] B="% of HKI's 2018 and 2019 expenses allocated to government grants for program implementation" | D="Calculation"
    C  =sum(C12,C16)/C20   <- as written in C22  fmt 0%
        values: C=0.3038965503
[23] A="WHO's costs"
[24] B="WHO's 2018 budget for government grants for program implementation in Mali, first supplementation round" | D="See "Budgets of other organizations" sheet" | E="David Doledec, HKI Regional VAS Program Manager, email to GiveWell, May 10, 2018" [note]
    C  ='Budgets of other organizations'!C5   <- as written in C24  fmt "$"#,##0
        values: C=131053
[25] B="WHO's 2019 budget for government grants for program implementation in Mali, first supplementation round" | D="See "Budgets of other organizations" sheet"
    C  ='Budgets of other organizations'!H104   <- as written in C25  fmt "$"#,##0
        values: C=371458
[26] B="WHO's 2018-2019 budget for government grants for program implementation in Mali" | D="Calculation" | E="We have not seen information indicating that WHO contributed to the second VAS campaign in Mali in 2018, and the second VAS campaign in 2019 was not implemented. See "Budgets of other organizations" sheet for more details."
    C  =sum(C24:C25)   <- as written in C26  fmt "$"#,##0
        values: C=502511
[27] B="WHO's additional direct and indirect costs" | D="GiveWell's guess" | E="HKI has told us that it expects that WHO may incur costs additional to its government grants for program implementation (e.g. staff time), but that it does not have as much on-the-ground presence as HKI or UNICEF. We do not have information on these cost amounts—as a rough guess, we assume that these costs raise WHO's expenditure by 20%." [note]
    C  entered values: C=0.2  fmt 0%
[28] B="WHO's total 2018-2019 expenses" | D="Calculation"
    C  =C26*(1+C27)   <- as written in C28  fmt "$"#,##0
        values: C=603013.2
[30] A="Save the Children's costs"
[31] B="Save the Children's 2018 budget for government grants for program implementation in Mali, first supplementation round" | D="See "Budgets of other organizations" sheet" | E="David Doledec, HKI Regional VAS Program Manager, email to GiveWell, May 10, 2018" [note]
    C  ='Budgets of other organizations'!C3   <- as written in C31  fmt "$"#,##0
        values: C=222320
[32] B="Save the Children's 2018 budget for government grants for program implementation in Mali, second supplementation round" | D="See "Budgets of other organizations" sheet" | E="HKI's responses to GiveWell's questions, October 10, 2020" [note]
    C  ='Budgets of other organizations'!J23   <- as written in C32  fmt "$"#,##0
        values: C=91773
[33] B="Estimate of all additional Save the Children direct and indirect expenses (personnel, overheads, etc) for Mali in 2018" | D="Rough estimate" | E="We have not seen detailed information on Save the Children's budget for supporting Child Health Week programs in Mali in 2018. As a rough estimate, we assume that Save the Children's direct and indirect expenses other than funds budgeted for government grants are proportional to HKI's budgets for government grants and other expenses. See cell formula for our calculation. We are highly uncertain ab…"
    C  =sum($C$13:$C$14)/$C$12*sum(C31:C32)   <- as written in C33  fmt "$"#,##0
        values: C=632733.6511
[34] B="Save the Children's total 2018 budget in Mali" | D="Calculation" | E="Due to its reliance on the above estimate, we are highly uncertain about the value for Save the Children's total 2018 budget for Mali."
    C  =sum(C31:C33)   <- as written in C34  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=946826.6511
    F  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_budgets_round_1_2019.xlsx","HKI budgets round 1 2019")   <- as written in F34  (pattern 2 of 2 in this row)  fmt h:mm:ss am/pm
        values: F=HKI budgets round 1 2019
[36] A="World Vision's costs"
[37] B="World Vision's 2018 budget for government grants for program implementation in Mali, first supplementation round" | D="See "Budgets of other organizations" sheet" | E="David Doledec, HKI Regional VAS Program Manager, email to GiveWell, May 10, 2018" [note]
    C  ='Budgets of other organizations'!C6   <- as written in C37  fmt "$"#,##0
        values: C=47502
[38] B="Estimate of all additional World Vision direct and indirect expenses (personnel, overheads, etc) for Mali in 2018" | D="Rough estimate" | E="We have not seen detailed information on World Vision's budget for supporting Child Health Week programs in Mali in 2018. As a rough estimate, we assume that World Vision's direct and indirect expenses other than funds budgeted for government grants are proportional to HKI's budgets for government grants and other expenses. See cell formula for our calculation. We are highly uncertain about this e…"
    C  =sum($C$13:$C$14)/$C$12*C37   <- as written in C38  fmt "$"#,##0
        values: C=95691.76611
[39] B="World Vision's total 2018 budget for Mali" | D="Calculation" | E="Due to its reliance on the above estimate, we are highly uncertain about the value for World Vision's total 2018 budget for Mali."
    C  =sum(C37,C38)   <- as written in C39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=143193.7661
    F  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_budgets_round_1_2019.xlsx","HKI budgets round 1 2019")   <- as written in F39  (pattern 2 of 2 in this row)
        values: F=HKI budgets round 1 2019
[41] A="Targeted populations"
[42] B="Targeted population in HKI-supported areas, first supplementation round, 2018" | D="See "Supplements delivered in HKI-supported areas" sheet"
    C  =sum('Supplements delivered in HKI-su'!E26:E27)   <- as written in C42  fmt #,##0
        values: C=1128805
[43] B="Targeted population in non-HKI-supported areas, first supplementation round, 2018" | D="HKI post-event coverage survey report, Mali round 1 2018" [note]
    C  =490347+4292845-C42   <- as written in C43  fmt #,##0
        values: C=3654387
[45] B="Targeted population in HKI-supported areas, second supplementation round, 2018" | D="See "Supplements delivered in HKI-supported areas" sheet"
    C  =sum('Supplements delivered in HKI-su'!E28:E29)   <- as written in C45  fmt #,##0
        values: C=1128805
[46] B="Targeted population in non-HKI-supported areas, second supplementation round, 2018" | D="We have not seen estimates of targeted populations in non-HKI supported areas for the second round of 2018. We assume that the targeted population size is the same as it was in the first round of 2018."
    C  =C43   <- as written in C46  fmt #,##0
        values: C=3654387
[48] B="Targeted population in HKI-supported areas, first supplementation round, 2019" | D="See "Supplements delivered in HKI-supported areas" sheet"
    C  =sum('Supplements delivered in HKI-su'!E30)   <- as written in C48  fmt #,##0
        values: C=2701314
[49] B="Targeted population in non-HKI-supported areas, first supplementation round, 2019" | D="We have not seen estimates of targeted populations in non-HKI supported areas for the first round of 2019. We assume that the total targeted population size in Mali is the same as it was in 2018. Note that a second supplementation round in Mali in 2019 was not implemented (see "Supplements delivered in HKI-supported areas" sheet)."
    C  =sum(C45:C46)-C48   <- as written in C49  fmt #,##0
        values: C=2081878
[51] B="Proportion of WHO's national-level contributions to attribute to HKI-supported areas" | D="Calculation"
    C  =SUM(C42,C48)/SUM(C42,C43,C48,C49)   <- as written in C51  fmt 0%
        values: C=0.4003727009
[52] B="Proportion of Save the Children's national-level contributions to attribute to HKI-supported areas" | D="Calculation"
    C  =SUM(C42,C45)/SUM(C42:C46)   <- as written in C52  fmt 0%
        values: C=0.2359940809
[53] B="Proportion of World Vision's national-level contributions to attribute to HKI-supported areas" | D="Calculation"
    C  =C42/SUM(C42:C43)   <- as written in C53  fmt 0%
        values: C=0.2359940809
[54] A="Cost per supplement estimates"
[55] B="Total estimated supplements delivered in HKI-supported areas in 2018-19" | D="Calculation"
    C  =sum('Supplements delivered in HKI-su'!I26:I32)   <- as written in C55  fmt #,##0
        values: C=3915486.954
[56] B="HKI's total cost per child covered per supplementation round" | D="Calculation"
    C  =C20/C55   <- as written in C56  fmt "$"#,##0.00
        values: C=0.3566206723
[57] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C57  fmt "$"#,##0.00
        values: C=0.06067348949
[58] B="Save the Children's total cost per child covered per supplementation round" | D="Calculation"
    C  =C34*C52/C55   <- as written in C58  fmt "$"#,##0.00
        values: C=0.05706709994
[59] B="WHO's total cost per child covered per supplementation round" | D="Calculation"
    C  =C28*C51/C55   <- as written in C59  fmt "$"#,##0.00
        values: C=0.06166028042
[60] B="World Vision's total cost per child covered per supplementation round" | D="Calculation"
    C  =C39*C53/C55   <- as written in C60  fmt "$"#,##0.00
        values: C=0.008630569231
[61] B="Total indirect government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C56:C60)/(1-C9)-sum(C56:C60)   <- as written in C61  fmt "$"#,##0.00
        values: C=0.2334223335
[62] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C56:C61)   <- as written in C62  fmt "$"#,##0.00
        values: C=0.7780744449
[64] A="% of total costs"
[65] B="Percentage of total costs covered by HKI" | D="Calculation"
    C  =C56/C62   <- as written in C65  fmt 0%
        values: C=0.4583374697
[66] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C57/C62   <- as written in C66  fmt 0%
        values: C=0.07797902873
[67] B="Percentage of total costs covered by other philanthropic actors" | D="Calculation"
    C  =sum(C58:C60)/C62   <- as written in C67  fmt 0%
        values: C=0.1636835015
[68] B="Government financial costs as a percentage of total costs" | D="We have not seen any government finanical costs in Mali."
    C  entered values: C=0  fmt 0%
[69] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C61/C62   <- as written in C69  fmt 0%
        values: C=0.3
```
