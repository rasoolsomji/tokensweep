# Additional calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Togo"
[3] A="Malaria-attributable deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]"
    B  entered values: B=0.8991166972  fmt 0.00
[4] A="Direct malaria deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]"
    B  entered values: B=0.5994111314  fmt 0.00
[5] A="Proportion of total population aged 1-59 months that are targeted for SMC programs" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]"
    B  entered values: B=0.4466400255  fmt 0%
[6] A="In AMF's absence, what is our best guess at the probabilty that available bed nets would be targeted across the country evenly?" | C="GiveWell's rough best guess, informed by background knowledge about malaria programs in Togo"
    B  entered values: B=0.7  fmt 0%
[7] A="In AMF's absence, what is our best guess at the probabilty that available bed nets would be targeted at areas in which SMC is delivered?" | C="GiveWell's rough best guess, informed by background knowledge about malaria programs in Togo"
    B  entered values: B=0.3  fmt 0%
[8] A="What % of the nets that AMF counterfactually causes to be distributed are in areas with SMC distribution?" | C="Calculation"
    B  =product(B5:B6)+B7*100%   <- as written in B8  fmt 0%
        values: B=0.6126480178
[9] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (before adjustment for SMC)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=8.279774515  fmt 0.0
[10] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (after adjustment for SMC)" | C="Calculation"
    B  =B9-B3*B8   <- as written in B10  fmt 0.0
        values: B=7.728932453
[11] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (before SMC adjustment)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=1.639136168  fmt 0.0
[12] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (after SMC adjustment)" | C="Calculation"
    B  =B11-B4*B8   <- as written in B12  fmt 0.0
        values: B=1.271908126
[14] A="Chad"
[15] A="Malaria-attributable deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]"
    B  entered values: B=0.7486351424  fmt #,##0.00
[16] A="Direct malaria deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]"
    B  entered values: B=0.4990900949  fmt #,##0.00
[17] A="What % of the nets that AMF counterfactually causes to be distributed are in areas with SMC distribution?" | C="GiveWell's rough best guess, informed by background knowledge about malaria programs in Chad"
    B  entered values: B=1  fmt 0%
[18] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (before adjustment for SMC)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=18.38064919  fmt 0.0
[19] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (after adjustment for SMC)" | C="Calculation"
    B  =B18-B15*B17   <- as written in B19  fmt 0.0
        values: B=17.63201404
[20] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (before SMC adjustment)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=1.319031224  fmt 0.0
[21] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (after SMC adjustment)" | C="Calculation"
    B  =B20-B16*B17   <- as written in B21  fmt 0.0
        values: B=0.8199411295
[23] A="Nigeria (PMI states)"
[24] A="Malaria-attributable deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]" | D="Note that this estimate uses national-level data for Nigeria. We have not calculated adjustments for SMC using state-level data separately for PMI states and Global Fund states."
    B  entered values: B=1.283641526  fmt 0.00
[25] A="Direct malaria deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]" | D="Note that this estimate uses national-level data for Nigeria. We have not calculated adjustments for SMC using state-level data separately for PMI states and Global Fund states."
    B  entered values: B=0.8557610176  fmt 0.00
[26] A="Proportion of total population aged 1-59 months that are targeted for SMC programs" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]" | D="Note that this estimate uses national-level data for Nigeria. We have not calculated adjustments for SMC using state-level data separately for PMI states and Global Fund states."
    B  entered values: B=0.8236111269  fmt 0%
[27] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (before adjustment for SMC)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=16.74247464  fmt 0.0
[28] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (after adjustment for SMC)" | C="Calculation"
    B  =B27-B24*B26   <- as written in B28  fmt 0.0
        values: B=15.6852532
[29] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (before SMC adjustment)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=2.906527756  fmt 0.0
[30] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (after SMC adjustment)" | C="Calculation"
    B  =B29-B25*B26   <- as written in B30  fmt 0.0
        values: B=2.20171346
[32] A="Nigeria (Global Fund states)"
[33] A="Malaria-attributable deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]" | D="Note that this estimate uses national-level data for Nigeria. We have not calculated adjustments for SMC using state-level data separately for PMI states and Global Fund states."
    B  entered values: B=1.283641526  fmt 0.00
[34] A="Direct malaria deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]" | D="Note that this estimate uses national-level data for Nigeria. We have not calculated adjustments for SMC using state-level data separately for PMI states and Global Fund states."
    B  entered values: B=0.8557610176  fmt 0.00
[35] A="Proportion of total population aged 1-59 months that are targeted for SMC programs" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]" | D="Note that this estimate uses national-level data for Nigeria. We have not calculated adjustments for SMC using state-level data separately for PMI states and Global Fund states."
    B  entered values: B=0.4366684645  fmt 0%
[36] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (before adjustment for SMC)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=17.65108606  fmt 0.0
[37] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (after adjustment for SMC)" | C="Calculation"
    B  =B36-B33*B35   <- as written in B37  fmt 0.0
        values: B=17.09056029
[38] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (before SMC adjustment)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=2.70483019  fmt 0.0
[39] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (after SMC adjustment)" | C="Calculation"
    B  =B38-B34*B35   <- as written in B39  fmt 0.0
        values: B=2.331146341
[41] A="South Sudan"
[42] A="Malaria-attributable deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]"
    B  entered values: B=1.32205  fmt 0.00
[43] A="Direct malaria deaths averted in treated population per 1,000 children targeted (after internal and external validity adjustments), SMC" | C="2021 GiveWell cost-effectiveness analysis [SMC adjustments for LLINs]"
    B  entered values: B=0.88137  fmt 0.00
[44] A="What % of the nets that AMF counterfactually causes to be distributed are in areas with SMC distribution?" | C="GiveWell's rough best guess, informed by background knowledge about malaria programs in South Sudan"
    B  entered values: B=0.3  fmt 0%
[45] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (before adjustment for SMC)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=14.17933  fmt 0.0
[46] A="1-59 mos all-cause mortality in a year per 1,000 children of that age (GBD) (after adjustment for SMC)" | C="Calculation"
    B  =B45-B42*B44   <- as written in B46  fmt 0.0
        values: B=13.782715
[47] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (before SMC adjustment)" | C="GBD 2019 - Calculation for baseline all-cause mortality in 1-59 month olds"
    B  entered values: B=2.51618  fmt 0.0
[48] A="1-59 mos direct malaria mortality rate per 1,000 person-years (GBD) (after SMC adjustment)" | C="Calculation"
    B  =B47-B43*B44   <- as written in B48  fmt 0.0
        values: B=2.251769
```
