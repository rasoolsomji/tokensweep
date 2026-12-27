# Maternal mortality calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Calculating the maternal moratlity rate for unintended pregnancies"
[2] C="Source"
[3] A="We calculate the maternal mortality rate for unintended pregnancies because, as Askew et al 2017; pg. 63 explains, "Applying the national [maternal mortality rate] MMR to the number of births averted would not be correct, however, because the national MMR reflects the risk of dying related to the national distribution of all pregnancies and their outcomes (live births, miscarriages, abortions)...A…"
[5] A="Pregnancy outcome parameters"
[6] A="Abortion rate per 1000 women" | C="Source: Bearak et al 2020: Table 1 Sub-Saharan Africa 2015-2019"
    B  entered values: B=33  fmt #,##0
[7] A="Unintended pregnancy rate per 1000 women" | C="Source: Bearak et al 2020: Table 1 Sub-Saharan Africa 2015-2019"
    B  entered values: B=91
[8] A="Pregnancy rate per 1000 women" | C="Source: Bankole et al 2020: Executive summary, Unintended pregnancy and abortion section"
    B  entered values: B=218
[10] A="Maternal mortality parameters"
[11] A="Maternal mortality ratio (Ratio of maternal deaths to live births)" | C="Source: World Bank. Note that this is maternal deaths from "any cause related to or aggravated by pregnancy or its management (excluding accidental or incidental causes) during pregnancy and childbirth or within 42 days of termination of pregnancy". We cannot apply this directly to the number of live births averted because this ratio applies to all pregnancies. We must recalculate it for unintende…"
    B  =Model!B47   <- as written in B11  fmt #,##0.0000
        values: B=0.00347745
[12] A="% of maternal deaths attributable to abortion" | C="Source: Adding it up 2020 methodology report Table MA3.4: The % of maternal deaths attributable to abortion in sub-Saharan Africa."
    B  =0.07   <- as written in B12  fmt 0.0%
        values: B=0.07
[13] A="% of maternal deaths attributable to miscarriages/ectopic pregnancies" | C="Source: Adding it up 2020 methodology report Table MA3.4: The % of maternal deaths attributable to miscarriages and ectopic pregnancies in sub-Saharan Africa"
    B  entered values: B=0.04  fmt 0.0%
[15] A="Breakdown of unintended pregnancies:"
[16] A="% of unintended pregnancies that result in abortion" | C="Refer to "Model" sheet"
    B  =Model!B6   <- as written in B16  fmt 0%
        values: B=0.37
[17] A="% of unintended pregnancies that result in miscarriage" | C="Refer to "Model" sheet"
    B  =Model!B7   <- as written in B17  fmt 0%
        values: B=0.14
[18] A="% of unintended pregnancies that result in live birth" | C="Refer to "Model" sheet"
    B  =Model!B8   <- as written in B18  fmt 0%
        values: B=0.49
[20] A="Breakdown of all pregnancies:"
[21] A="Breakdown of all pregnancies:"
[22] A="% of pregnancies that result in abortion" | C="Calculation. Source: Bearak et al 2020 Assumes no abortions for intended pregnancies following."
    B  =B6/B8   <- as written in B22  fmt 0%
        values: B=0.1513761468
[23] A="% of pregnancies that result in miscarriage" | C="See above. We assume the same rate for intended pregnancies as for unintended pregnancies"
    B  =B17   <- as written in B23  fmt 0%
        values: B=0.14
[24] A="% of pregnancies that result in live birth" | C="Calculation"
    B  =1-B23-B22   <- as written in B24  fmt 0%
        values: B=0.7086238532
[25] A="Maternal deaths per abortion calculations"
[26] A="Ratio of abortions to live births" | C="Calculation"
    B  =B22/B24   <- as written in B26  fmt #,##0.00
        values: B=0.2136198861
[27] A="Ratio of maternal deaths attributed to abortion to live birth" | C="Calculation"
    B  =B12*B11   <- as written in B27  fmt #,##0.00000
        values: B=0.0002434215
[28] A="Maternal deaths per abortion" | C="Calculation. Similar to estimate from Bankole et al 2020: "As of 2019, Sub-Saharan Africa has the highest abortion case-fatality rate of any world region, at roughly 185 deaths per 100,000 abortions, for a total of 15,000 preventable deaths every year. Ongoing efforts to both improve the safety of abortion and expand access to quality postabortion care have likely contributed to a two-fifths decli…"
    B  =B27/B26   <- as written in B28  fmt #,##0.0000
        values: B=0.001139507676
[30] A="Maternal deaths per miscarriage calculations"
[31] A="Ratio of miscarriages to live births" | C="Calculation"
    B  =B23/B24   <- as written in B31  fmt #,##0.00
        values: B=0.197566028
[32] A="Ratio of maternal deaths attributed to miscarriage to live birth" | C="Calculation"
    B  =B13*B11   <- as written in B32  fmt #,##0.00000
        values: B=0.000139098
[33] A="Maternal deaths per miscarriage" | C="Calculation"
    B  =B32/B31   <- as written in B33  fmt #,##0.0000
        values: B=0.000704058291
[35] A="Maternal deaths per live birth calculations"
[36] A="Ratio of births to live births" | C="Calculation"
    B  =1   <- as written in B36  fmt #,##0.00
        values: B=1
[37] A="Maternal deaths attributed to births to live birth ratio" | C="Calculation"
    B  =(1-B12-B13)*B11   <- as written in B37  fmt #,##0.0000
        values: B=0.0030949305
[38] A="Maternal deaths per birth" | C="Calculation"
    B  =B37/B36   <- as written in B38  fmt #,##0.0000
        values: B=0.0030949305
```
