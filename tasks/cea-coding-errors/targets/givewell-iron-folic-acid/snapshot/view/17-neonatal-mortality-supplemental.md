# Neonatal mortality supplemental

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Christian 2003 meta-analysis weight" | C="GW iron supplementation and fortification intervention report (unpublished)"
    B  entered values: B=0.273  fmt 0%
[3] A="Zeng 2008 meta-analysis weight" | C="GW iron supplementation and fortification intervention report (unpublished)"
    B  entered values: B=0.211  fmt 0%
[4] A="Huda 2022 meta-analysis weight" | C="GW iron supplementation and fortification intervention report (unpublished)"
    B  entered values: B=0.516  fmt 0%
[5] A="Prevalence of dietary iron deficiency among population studied in Christian 2003, GBD 2021 estimate" | C=""GBD dietary iron deficiency" sheet"
    B  =FILTER('GBD dietary iron deficiency'!$H$2:$H$42,'GBD dietary iron deficiency'!$D$2:$D$42 = "Nepal", 'GBD dietary iron deficiency'!$E$2:$E$42 = "Prevalence", 'GBD dietary iron deficiency'!$G$2:$G$42 = 1999)/100000   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  fmt 0%
        values: B=0.5101844
[6] A="Prevalence of dietary iron deficiency among population studied in Zeng 2008, GBD 2021 estimate" | C=""GBD dietary iron deficiency" sheet"
    B  =FILTER('GBD dietary iron deficiency'!$H$2:$H$42,'GBD dietary iron deficiency'!$D$2:$D$42 = "Shaanxi", 'GBD dietary iron deficiency'!$E$2:$E$42 = "Prevalence", 'GBD dietary iron deficiency'!$G$2:$G$42 = 2004)/100000   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  fmt 0%
        values: B=0.14622335
[7] A="Prevalence of dietary iron deficiency among population studied in Huda 2022, GBD 2021 estimate" | C=""GBD dietary iron deficiency" sheet"
    B  =FILTER('GBD dietary iron deficiency'!$H$2:$H$42,'GBD dietary iron deficiency'!$D$2:$D$42 = "Bangladesh", 'GBD dietary iron deficiency'!$E$2:$E$42 = "Prevalence", 'GBD dietary iron deficiency'!$G$2:$G$42 = 2016)/100000   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  fmt 0%
        values: B=0.30922493
[8] A="Weighted average prevalence of dietary iron deficiency among population studied in meta-analysis" | C="Calc"
    B  =AVERAGE.WEIGHTED(B5:B7,B2:B4)   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  fmt 0%
        values: B=0.3296935319
[9] A="Prevalence of dietary iron deficiency among reproductive-aged women, India" | C=""GBD dietary iron deficiency" sheet"
    B  =FILTER('GBD dietary iron deficiency'!$H$2:$H$42,'GBD dietary iron deficiency'!$D$2:$D$42 = "India", 'GBD dietary iron deficiency'!$E$2:$E$42 = "Prevalence", 'GBD dietary iron deficiency'!$G$2:$G$42 = 2021)/100000   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  fmt 0%
        values: B=0.41203627
```
