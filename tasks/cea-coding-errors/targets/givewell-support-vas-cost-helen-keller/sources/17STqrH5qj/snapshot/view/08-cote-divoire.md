# Cote dIvoire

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
[9] B="in-kind government contributions, as a percentage of total costs" | E="We consider this estimate to be a rough best guess. In our cost per treatment analysis for the Schistosomiasis Control Initiative, we use an estimate from Leslie et al. 2011 for the proportion of the total costs of a deworming program that are covered by in-kind government contributions (e.g., time use of salaried government officials, office space, etc.). We would guess that VAS programs and dewo…"
    C  entered values: C=0.3  fmt 0%
    D  =HYPERLINK("http://www.plosntds.org/article/info%3Adoi%2F10.1371%2Fjournal.pntd.0001326","Leslie et al. 2011")   <- as written in D9
        values: D=Leslie et al. 2011
[11] A="HKI's costs"
[12] B="HKI's 2022-mid-2023 actual expenses on government grants for program implemenation in Cote d'Ivoire" | D="See "HKI spending" sheet"
    C  =SUM('HKI spending'!E16:E22)   <- as written in C12  fmt "$"#,##0
        values: C=1593987
[13] B="HKI's 2022-mid-2023 actual expenses on other direct and indirect costs for Cote d'Ivoire" | D="See "HKI spending" sheet"
    C  =SUM('HKI spending'!E5:E15,'HKI spending'!E24)   <- as written in C13  fmt "$"#,##0
        values: C=2514872
[14] B="Allocation of HKI's 2022-mid-2023 spending on regional support and other costs" | D="See "HKI spending" sheet"
    C  ='HKI spending'!E25/SUM('HKI spending'!C25:K25)*'HKI spending'!L25   <- as written in C14  fmt "$"#,##0
        values: C=465455.7432
[15] B="HKI's total 2022-mid 2023 spending in Cote d'Ivoire" | D="Calculation"
    C  =SUM(C12:C14)   <- as written in C15  fmt "$"#,##0
        values: C=4574314.743
[17] A="Supplements delivered"
[18] B="Total number of supplements delivered in HKI-supported areas, 2022-mid 2023" | D="See "Supplements delivered" sheet"
    C  =SUM('Supplements delivered'!J68:J73)   <- as written in C18  fmt #,##0
        values: C=11326611.83
[19] B="Target population adjustment" [note] | D="Rough guess"
    C  entered values: C=0.9  fmt 0%
[20] B="Total number of supplements delivered in HKI-supported areas, adjusted for target population, 2022-mid 2023" | D="Calculation"
    C  =C18*C19   <- as written in C20  fmt #,##0
        values: C=10193950.64
[22] A="Cost per supplement estimates"
[23] B="HKI's total cost per child covered per supplementation round" | D="Calculation"
    C  =C15/C20   <- as written in C23  fmt "$"#,##0.00
        values: C=0.448728359
[24] B="Nutrition International's total cost per child covered per supplementation round (cost of vitamin A capsules)" | D="Calculation"
    C  =C6   <- as written in C24  fmt "$"#,##0.00
        values: C=0.06960663853
[25] B="In-kind government costs per child covered per supplemtenation round" | D="Calculation"
    C  =sum(C23:C24)/(1-C9)-sum(C23:C24)   <- as written in C25  fmt "$"#,##0.00
        values: C=0.2221435704
[26] B="Total cost per child covered per supplementation round" | D="Calculation"
    C  =sum(C23:C25)   <- as written in C26  fmt "$"#,##0.00
        values: C=0.7404785679
[28] A="% of total costs"
[29] B="Percentage of total costs covered by HKI" | D="Calculation"
    C  =C23/$C$26   <- as written in C29  fmt 0%
        values: C=0.6059977675
[30] B="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)" | D="Calculation"
    C  =C24/$C$26   <- as written in C30  fmt 0%
        values: C=0.09400223255
[31] B="Percentage of total costs covered by other philanthropic actors" | D="We have not seen any other philanthropic actor costs in Cote D'Ivoire for 2022-2023"
    C  entered values: C=0  fmt 0%
[32] B="Government financial costs as a percentage of total costs" | D="We have not seen any government financial costs in Cote D'Ivoire for 2022-2023"
    C  entered values: C=0  fmt 0%
[33] B="In-kind government costs as a percentage of total costs" | D="Calculation"
    C  =C25/$C$26   <- as written in C33  fmt 0%
        values: C=0.3
[34] B="Check sum:"
    C  =SUM(C29:C33)   <- as written in C34  fmt 0%
        values: C=1
```
