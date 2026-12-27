# Unit Cost Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] A="Treatment cost (per person)"
[5] A="TB preventive treatment (TPT) commodity cost per person"
[7] B="India" [note] | C="Notes/Sources"
[8] A="Pediatric 3HP (pRPT 150mg DT + INH 100mg DT) 10-15 KG dosage" | C="See cost per patient calculations for the pediatric TPT regimen here. Note that the linked calculations display both the current negotiated price and the pre-intervention price. As of December 7, 2023, the price per tab of RPT (Pediatric rifapentine) has been negotiated down to $0.138 (from $0.143) and INH (Pediatric isoniazid) down to $0.03 (from $0.09). The pediatric INH is pending regulatory ap…"
    B  =4.39   <- as written in B8  fmt _-[$USD]\ * #,##0.0_-;\-[$USD]\ * #,##0.0_-;_-[$USD]\ * "-"_-;_-@
        values: B=4.39
[9] A="Pediatric 3HP (pRPT 150mg DT + INH 100mg DT) 16-23 KG dosage" | C="See cost per patient calculations for the pediatric TPT regimen here. Note that the linked calculations display both the current negotiated price and the pre-intervention price. As of December 7, 2023, the price per tab of RPT (Pediatric rifapentine) has been negotiated down to $0.138 (from $0.143) and INH (Pediatric isoniazid) down to $0.03 (from $0.09). The pediatric INH is pending regulatory ap…"
    B  =6.77   <- as written in B9  fmt _-[$USD]\ * #,##0.0_-;\-[$USD]\ * #,##0.0_-;_-[$USD]\ * "-"_-;_-@
        values: B=6.77
[11] A="TB treatment commodity cost per person"
[13] B="India" [note]
[14] A="Treatment for rifampicin-sensitive TB (INH 50 + RIF 75 + Z 150 FDC DT followed by INH 50 + RIF 75 FDC DT)" | C="Cost per child patient calculations performed by implementer using GDF catalog. Calculation details: - Using 12-15kg average weight band: RHZ FDC DT 56daysx3tabs + RH FDC 112daysx3tabs: - RHZ FDC DT 168tabsx$0.075=12.6 + RH FDC DT 336tabsx$0.052=17.64 - Total=$12.6+$17.64= $30.24"
    B  entered values: B=30.24  fmt _-[$USD]\ * #,##0.0_-;\-[$USD]\ * #,##0.0_-;_-[$USD]\ * "-"_-;_-@
[16] A="TB testing tools and modalities cost (per person)"
[18] B="India" [note]
[19] A="Xpert MTB/RIF cartridge" | C="https://www.theglobalfund.org/media/13442/operational_2023-10-cepheid-genexpert-tb-testing_briefingnote_en.pdf"
    B  entered values: B=7.97  fmt _-[$USD]\ * #,##0.0_-;\-[$USD]\ * #,##0.0_-;_-[$USD]\ * "-"_-;_-@
[20] A="Truenat MTB cartridge" | C="https://www.stoptb.org/news/stop-tb-partnership-usaid-and-global-fund-negotiate-landmark-deal-bringing-down-price-of-rapid"
    B  entered values: B=7.9  fmt _-[$USD]\ * #,##0.0_-;\-[$USD]\ * #,##0.0_-;_-[$USD]\ * "-"_-;_-@
```
