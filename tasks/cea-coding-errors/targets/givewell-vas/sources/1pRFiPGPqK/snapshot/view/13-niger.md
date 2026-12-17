# Niger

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
[12] B="Helen Keller's 2022-mid-2023 actual expenses on government grants for program implemenation in Niger" | D="See "Helen Keller spending" sheet"
    C  =SUM('Helen Keller spending'!$J$61:$J$67)   <- as written in C12  fmt "$"#,##0
        values: C=2013893
[13] B="Helen Keller's 2022-mid-2023 actual expenses on other direct and indirect costs for Niger" | D="See "Helen Keller spending" sheet"
    C  =SUM('Helen Keller spending'!$J$50:$J$60,'Helen Keller spending'!$J$69)   <- as written in C13  fmt "$"#,##0
        values: C=1444458
[14] B="Allocation of Helen Keller's 2022-mid-2023 spending on regional support and other costs" | D="See "Helen Keller spending" sheet"
    C  ='Helen Keller spending'!$J$70/SUM('Helen Keller spending'!$C$70:$K$70)*'Helen Keller spending'!$L$70   <- as written in C14  fmt "$"#,##0
        values: C=391765.4374
[15] B="Helen Keller's total 2022-mid 2023 spending in Niger" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=3850116.437
[17] B="Helen Keller's mid 2023-mid 2024 actual expenses on government grants for program implemenation in Niger"
    C  =SUM('Helen Keller spending'!K16:K22)   <- as written in C17  fmt "$"#,##0
        values: C=1215453
[18] B="Helen Keller's mid 2023 - mid 2024 actual expenses on other direct and indirect costs for Niger"
    C  =SUM('Helen Keller spending'!K5:K15,'Helen Keller spending'!K24)   <- as written in C18  fmt "$"#,##0
        values: C=1317890
[19] B="Allocation of Helen Keller's mid 2023-mid 2024 spending on regional support and other costs"
    C  ='Helen Keller spending'!K25/SUM('Helen Keller spending'!C25:L25)*'Helen Keller spending'!M25   <- as written in C19  fmt "$"#,##0
        values: C=312103.1139
[20] B="Helen Keller's total mid 2023-mid 2024 spending in Niger"
    C  =SUM(C17:C19)   <- as written in C20  fmt "$"#,##0
        values: C=2845446.114
[22] B="Helen Keller's total spending in Niger, 2022- mid 2024" | D="Calculation"
    C  =sum(C15,C20)   <- as written in C22  fmt "$"#,##0
        values: C=6695562.551
[24] A="Number of supplements delivered"
[25] B="Supplements delivered in Helen Keller-supported areas, 2022-mid-2024" | D="See "Supplements delivered" sheet."
    C  =SUM('Supplements delivered'!J122:J159)   <- as written in C25  fmt #,##0
        values: C=27502614.55
[26] B="Target population adjustment" [note] | D="Rough guess"
    C  entered values: C=0.9  fmt 0%
[27] B="Total supplements delivered, 202-mid-2024, adjusted for target population" | D="Calculation"
    C  =C25*C26   <- as written in C27  fmt #,##0
        values: C=24752353.09
[29] A="Cost per supplement estimates"
[30] B="Helen Keller's total cost per child covered per supplementation round" | D="Calculation"
    C  =C22/C27   <- as written in C30  fmt "$"#,##0.00
        values: C=0.270502062
[31] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C31  fmt "$"#,##0.00
        values: C=0.07089706256
[32] B="In-kind government costs per child covered per supplementation round" | D="Calculation"
    C  =sum(C30:C31)/(1-C9)-sum(C30:C31)   <- as written in C32  fmt "$"#,##0.00
        values: C=0.08534978114
[33] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C30:C32)   <- as written in C33  fmt "$"#,##0.00
        values: C=0.4267489057
[35] A="% of total costs"
[36] B="Percentage of total costs covered by Helen Keller" | D="Calculation"
    C  =C30/C33   <- as written in C36  fmt 0%
        values: C=0.6338670314
[37] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C31/C33   <- as written in C37  fmt 0%
        values: C=0.1661329686
[38] B="Percentage of total costs covered by other philanthropic actors" | D="We have not seen any other philanthropic actor costs in Niger."
    C  entered values: C=0  fmt 0%
[39] B="Government financial costs as a percentage of total costs" | D="We have not seen any government finanical costs in Niger."
    C  entered values: C=0  fmt 0%
[40] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C32/C33   <- as written in C40  fmt 0%
        values: C=0.2
[41] B="Check sum:"
    C  =SUM(C36:C40)   <- as written in C41  fmt 0%
        values: C=1
```
