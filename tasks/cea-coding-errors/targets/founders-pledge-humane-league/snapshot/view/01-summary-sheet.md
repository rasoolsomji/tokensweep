# Summary sheet

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costs"
[2] C="Source"
[3] A="THL Budget 2015, $"
    B  entered values: B=922705  fmt "$"#,##0.00
    C  =HYPERLINK("https://projects.propublica.org/nonprofits/organizations/43817491","ProPublica")   <- as written in C3
        values: C=ProPublica
[4] A="THL Budget 2016, $"
    B  entered values: B=1625000  fmt "$"#,##0.00
    C  =hyperlink("https://www.getguesstimate.com/models/7371", "Animal Charity Evaluators assessment of The Humane League 2016")   <- as written in C4
        values: C=Animal Charity Evaluators assessment of …
[5] A="THL Budget 2017, $"
    B  entered values: B=4500000  fmt "$"#,##0.00
    C  =HYPERLINK("https://www.getguesstimate.com/models/9604","Animal Charity Evaluators assessment of the Humane League 2017")   <- as written in C5
        values: C=Animal Charity Evaluators assessment of …
[6] A="THL Budget 2018, $" | C="Email exchange with Michelle Kucerak"
    B  entered values: B=7400000  fmt "$"#,##0.00
[7] A="THL Total budget, 2015-2018, $" | C="https://drive.google.com/drive/folders/1OlhyGd4LLS_Gz6sG8pOYOILWfSfAAsYp"
    B  =sum(B3:B6)   <- as written in B7  fmt "$"#,##0.00
        values: B=14447705
[8] A="Benefits"
[9] A="Benefit per chicken affected"
[10] A="1 hen-year of battery-cage averted" | C="Benchmark"
    B  entered values: B=1  fmt #,##0.00
[11] A="1 chicken switching from battery cages system to aviaries for one year" | C="subjective input, see report"
    B  entered values: B=1  fmt #,##0.0
[12] A="1 broiler chicken switching from current to improved broiler welfare, hen-years of shift from battery cage to aviaries equivalent" | C="subjective input, see report"
    B  entered values: B=0.1  fmt #,##0.00
[13] A="1 chick spared from culling, hen-years of shift from battery cage to aviaries equivalent" | C="subjective input, see report"
    B  =B12/10   <- as written in B13  fmt #,##0.000
        values: B=0.01
[15] A="Total estimates of animals affected" | B="Best guess"
[16] A="Chicks culled" | C="Calc"
    B  entered values: B=260000000  fmt #,##0
[17] A="Broilers" | C="Calc"
    B  ='THL campaigns 2015-8'!B328+'THL campaigns 2015-8'!B361+'THL campaigns 2015-8'!B367   <- as written in B17  fmt #,##0
        values: B=1421239998
[18] A="Cage-free" | C="Calc"
    B  ='THL campaigns 2015-8'!B156+'THL campaigns 2015-8'!B249+'THL campaigns 2015-8'!B254+'THL campaigns 2015-8'!B261   <- as written in B18  fmt #,##0
        values: B=216654227.6
[20] A="Benefit per chicken affected"
[21] A="1 chicken switching from battery cages system to aviaries for one year" | C="benchmark"
    B  entered values: B=1  fmt #,##0
[22] A="1 broiler chicken switching from current to improved broiler welfare, hen-years of shift from battery cage to aviaries equivalent" | C="subjective input, see report"
    B  entered values: B=0.1  fmt #,##0.00
[23] A="1 chick spared from culling, hen-years of shift from battery cage to aviaries equivalent" | C="subjective input, see report"
    B  entered values: B=0.01  fmt #,##0.000
[24] A="By how long THL brought the campaign forward"
[26] A="THL brought United Egg Producer's chick culling policy forward by how many years" | C="subjective input, see report"
    B  entered values: B=0.5  fmt #,##0.00
[27] A="THL brought Sodexo's cage-free policy forward by how many years" | C="subjective input, see report"
    B  entered values: B=1  fmt #,##0.00
[28] A="THL brought Chick-Fil-A cage-free policy forward by how many years" | C="subjective input, see report"
    B  entered values: B=1  fmt #,##0.00
[29] A="THL brought Sodexo broiler's policy forward by how many years" | C="subjective input, see report"
    B  entered values: B=1  fmt #,##0.00
[30] A="THL brought Chipotle's broiler's policy forward by how many years" | C="subjective input, see report"
    B  entered values: B=0.5  fmt #,##0.00
[31] A="THL brought Subway's broiler's policy forward by how many years" | C="subjective input, see report"
    B  entered values: B=1.5  fmt #,##0.00
[32] A="Probability that companies will follow through with different policies"
[33] A="Probability that companies will follow-up on cage-free policy" | C="subjective input, see report"
    B  entered values: B=0.6  fmt #,##0.00
[34] A="Probability that companies will follow-up on broiler policy" | C="subjective input, see report"
    B  entered values: B=0.3  fmt #,##0.00
[35] A="Probability that companies will follow-up on chick culling poilicy" | C="subjective input, see report"
    B  entered values: B=0.3  fmt #,##0.00
[37] A="THL, hen-years of shift from battery cage to aviaries equivalent, per $ spent" | C="Calc"
    B  =((B16*B23*B26*B35)+(B17*B22*(average(B29:B31))*B34)+(B18*B21*(average(B27:B28))*B33))/$B$7   <- as written in B37  fmt #,##0.0
        values: B=11.97558619
[39] A="Split of benefits across policies"
[40] A="Benefit from chick culling policy, as a % of the total" | C="Calc"
    B  =B16*B23*B26*B35/(((B16*B23*B26*B35)+(B17*B22*(average(B29:B31))*B34)+(B18*B21*(average(B27:B28))*B33)))   <- as written in B40  fmt 0.00%
        values: B=0.002254078106
[41] A="Benefit from broilers policy, as a % of the total" | C="Calc"
    B  =B17*B22*(average(B29:B31))*B34/(((B16*B23*B26*B35)+(B17*B22*(average(B29:B31))*B34)+(B18*B21*(average(B27:B28))*B33)))   <- as written in B41  fmt 0.00%
        values: B=0.2464296895
[42] A="Benefit from cage-free policy, as a % of the total" | C="Calc"
    B  =(B18*B21*(average(B27:B28))*B33)/(((B16*B23*B26*B35)+(B17*B22*(average(B29:B31))*B34)+(B18*B21*(average(B27:B28))*B33)))   <- as written in B42  fmt 0.00%
        values: B=0.7513162324
[44] A="Rough estimate for broilers campaings"
[45] A="Budget spent on broilers campaings, assuming each campaing is equally expensive, as a % of the total"
    B  =('THL campaigns 2015-8'!B365+'THL campaigns 2015-8'!B326)/('THL campaigns 2015-8'!B154+'THL campaigns 2015-8'!B247+'THL campaigns 2015-8'!B259+'THL campaigns 2015-8'!B326+'THL campaigns 2015-8'!B365)   <- as written in B45  fmt 0.00%
        values: B=0.2279069767
[46] A="Budget spent on broilers campaings, assuming each campaing is equally expensive, $"
    B  =(B7*('THL campaigns 2015-8'!B365+'THL campaigns 2015-8'!B326)/('THL campaigns 2015-8'!B154+'THL campaigns 2015-8'!B247+'THL campaigns 2015-8'!B259+'THL campaigns 2015-8'!B326+'THL campaigns 2015-8'!B365))   <- as written in B46  fmt #,##0.0
        values: B=3292732.767
[47] A="Benefits from broiler campaings,hen-years of shift from battery cage to aviaries equivalent"
    B  =B17*B22*(average(B29:B31))*B34   <- as written in B47  fmt #,##0.0
        values: B=42637199.94
[48] A="THL, broilers campaings, hen-years of shift from battery cage to aviaries equivalent, per $ spent"
    B  =B47/B46   <- as written in B48  fmt #,##0.0
        values: B=12.94887953
```
