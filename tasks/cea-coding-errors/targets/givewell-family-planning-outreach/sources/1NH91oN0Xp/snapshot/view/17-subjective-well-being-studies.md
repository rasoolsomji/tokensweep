# Subjective well-being studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Translating effects of uptake on mental health scores into units of value, using GiveDirectly as a reference"
[3] A="Parameter" | B="Value" | C="Source" | D="Notes"
[4] A="Transfer per household, GiveDirectly" | C="GiveDirectly CEA"
    B  entered values: B=1000  fmt "$"#,##0
[5] A="SD-year benefit per $1,000 transfer, GiveDirectly" [note] | C="Happier Lives Institute, Cash Transfer Cost-Effectiveness Analysis Table 2"
    B  entered values: B=1.09
[6] A="Average household size, GiveDirectly" | C="GiveDirectly CEA" | D="Default value comes from GiveWell's Analysis of Household Size"
    B  entered values: B=4.7  fmt 0.00
[7] A="Size of transfer per person, Give Directly" | C="Calculation"
    B  =B4/B6   <- as written in B7  fmt 0.00
        values: B=212.7659574
[8] A="Baseline annual consumption per capita, GiveDirectly" | C="GiveDirectly CEA" | D="The calculation behind this value can be found in the "Cash" section of the "Parameters" tab at https://www.givewell.org/files/DWDA%202009/Interventions/GiveWell_cost-effectiveness_analysis_2016.xlsx. In Haushofer and Shapiro 2013, non-durable expenditure in the control group is measured as USD 157.40 PPP per month (p. 49). This value is then multiplied by 12 to put it in annual terms, converted t…"
    B  entered values: B=285.9222881  fmt 0.00
[9] A="Percentage increase in consumption, GiveDirectly" | C="GiveDirectly CEA, Size of transfer per person / Baseline annual consumption per capita"
    B  =B7/B8   <- as written in B9  fmt 0.00
        values: B=0.7441391116
[10] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | C="Source: GiveWell moral weights"
    B  entered values: B=1.44  fmt 0.00
[11] A="Units of value per person, GiveDirectly" | C="Calculation"
    B  =ln(1+B9)*B10   <- as written in B11  fmt 0.00
        values: B=0.8010159669
[12] A="Units of value per SD" | C="Calculation"
    B  =B11/B5   <- as written in B12  fmt 0.00
        values: B=0.7348770338
[13] A="SD-years per year of modern contraception, Ashraf" | C="Ashraf et al. (2014). We divide the effect if improved access to contraception on mental health index with covariates from Table 2 by the effect of improved access to contraception on contraception utilization with covariates in Table 1"
    B  =0.062/0.042   <- as written in B13  fmt 0.0
        values: B=1.476190476
[14] A="SD-years per year of modern contraception, Glennerster" | C="Glennerster, Murray, and Pouliquen (2023). The figure for SD of improvement in subjective wellbeing comes from Table 7 [Currently using modern contraception / Comparing campaign and noncampaign areas / All women / Teat. Coef.] The figure for SD of improvement in modern cotraception use comes from Table 3 [Currently using modern contraception / Comparing campaign and noncampaign areas / All women /…"
    B  =0.269/0.059   <- as written in B14  fmt 0.0
        values: B=4.559322034
[15] A="Units of value per year of modern contraception, Ashraf" | C="Calculation"
    B  =B12*B13   <- as written in B15  fmt 0.0
        values: B=1.084818479
[16] A="Units of value per year of modern contraception, Glennerster" | C="Calculation"
    B  =B12*B14   <- as written in B16  fmt 0.0
        values: B=3.350541053
```
