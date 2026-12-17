# DRC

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
[12] B="Helen Keller's 2022-mid-2023 actual expenses on government grants for program implemenation in DRC" | D="See "Helen Keller spending" sheet"
    C  =SUM('Helen Keller spending'!F61:F67)   <- as written in C12  fmt "$"#,##0
        values: C=2201722
[13] B="Helen Keller's 2022-mid-2023 actual expenses on other direct and indirect costs for DRC" | D="See "Helen Keller spending" sheet"
    C  =SUM('Helen Keller spending'!F50:F60,'Helen Keller spending'!F69)   <- as written in C13  fmt "$"#,##0
        values: C=2738793
[14] B="Allocation of Helen Keller's 2022-mid-2023 spending on regional support and other costs" | D="See "Helen Keller spending" sheet"
    C  ='Helen Keller spending'!F70/SUM('Helen Keller spending'!C70:K70)*'Helen Keller spending'!L70   <- as written in C14  fmt "$"#,##0
        values: C=559666.3346
[15] B="Helen Keller's total 2022-mid 2023 spending in DRC" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=5500181.335
[17] B="Helen Keller's mid 2023-mid 2024 actual expenses on government grants for program implemenation in DRC"
    C  =SUM('Helen Keller spending'!F16:F22)   <- as written in C17  fmt "$"#,##0
        values: C=2147649
[18] B="Helen Keller's mid 2023 - mid 2024 actual expenses on other direct and indirect costs for DRC"
    C  =SUM('Helen Keller spending'!F5:F15,'Helen Keller spending'!F24)   <- as written in C18  fmt "$"#,##0
        values: C=2544555
[19] B="Allocation of Helen Keller's mid 2023-mid 2024 spending on regional support and other costs"
    C  ='Helen Keller spending'!F25/SUM('Helen Keller spending'!C25:L25)*'Helen Keller spending'!M25   <- as written in C19  fmt "$"#,##0
        values: C=578070.9929
[20] B="Helen Keller's total mid 2023-mid 2024 spending in DRC"
    C  =SUM(C17:C19)   <- as written in C20  fmt "$"#,##0
        values: C=5270274.993
[22] B="Helen Keller's total spending in DRC, 2022- mid 2024" | D="Calculation"
    C  =sum(C15,C20)   <- as written in C22  fmt "$"#,##0
        values: C=10770456.33
[24] A="Number of supplements delivered"
[25] B="Supplements delivered in Helen Keller-supported areas, 2022-mid-2024" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!J238:J274)   <- as written in C25  fmt #,##0
        values: C=31064931.67
[26] B="Target population adjustment" [note] | D="Rough guess"
    C  entered values: C=0.9  fmt 0%
[27] B="Supplements delivered in Helen Keller-supported areas, 2022-mid-2024, adjusted for target population" | D="Calculation"
    C  =C25*C26   <- as written in C27  fmt #,##0
        values: C=27958438.5
[29] A="Cost per supplement estimates"
[30] B="Helen Keller's total cost per child covered per supplementation round" | D="Calculation"
    C  =C22/C27   <- as written in C30  fmt "$"#,##0.00
        values: C=0.3852309679
[31] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C31  fmt "$"#,##0.00
        values: C=0.07089706256
[32] B="Total in-kind government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C30:C31)/(1-C9)-sum(C30:C31)   <- as written in C32  fmt "$"#,##0.00
        values: C=0.1140320076
[33] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C30:C32)   <- as written in C33  fmt "$"#,##0.00
        values: C=0.5701600381
[35] A="% of total costs"
[36] B="Percentage of total costs covered by Helen Keller" | D="Calculation"
    C  =C30/C33   <- as written in C36  fmt 0%
        values: C=0.6756541009
[37] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =sum(C31)/C33   <- as written in C37  fmt 0%
        values: C=0.1243458991
[38] B="Percentage of total costs covered by other philanthropic actors" | D="We have not seen any other philanthropic actor costs in DRC."
    C  entered values: C=0  fmt 0%
[39] B="Government financial costs as a percentage of total costs" | D="We have not seen any government finanical costs in DRC."
    C  entered values: C=0  fmt 0%
[40] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C32/C33   <- as written in C40  fmt 0%
        values: C=0.2
[41] B="Check sum:"
    C  =SUM(C36:C40)   <- as written in C41  fmt 0%
        values: C=1
```
