# Calc Short-term warming

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This tab does a quick estimation of the potential overall short-term warming effect of the intervention due to the effect of SO2"
[2] B="Value" | C="Units" | D="Description" | E="Source"
[3] A="Key assumptions / data"
[4] A="GWP timeline used in effect size calculations" | B="GWP-0.8"
[6] A="CO2 Emissions of Poorly Operating Zigzag" | C="tons" | D="emissions by control kilns over the entire season in Brooks et al 2025" | E="https://www.science.org/doi/10.1126/science.adr7394 supplementary materials table S12"
    B  entered values: B=1903.12  fmt #,##0
[7] A="PM2.5 emissions of poorly operating zigzag kiln" | C="tons" | D="emissions by control kilns over the entire season in Brooks et al 2025 Note: Modal et al. 2024 has 1428 to 2856 tons per day. from 19579 kilns; that's 13 tons/season (for 200 days/season) I'd trust the actual measurement (our source) to the estimate, but if they are right then the pollution is greater and potential efficiency gains too. In other words our PM2.5 estimate is conservative Mondal et a…" | E="https://www.science.org/doi/10.1126/science.adr7394 supplementary materials table S13"
    B  entered values: B=5.02  fmt #,##0.00
[8] A="SO2 emissions of poorly operating zigzag kilns" | C="tons"
    B  =('Calc DALY per kiln (not used)'!B36/'Calc DALY per kiln (not used)'!B34)/1000   <- as written in B8  fmt #,##0.00
        values: B=4.478841739
[9] A="Portion of PM 2.5 that is black carbon" | C="percent" | D="What proportion of PM2.5 emissions are black carbon. This is a reasonable (I think) guess based on the percentages given in the cited factsheets for three types of kiln: - 11% for FCBTK - 4% for natural-draught zigzag - 8% for induced-draught zigzag But note that this can vary hugely: "Measurements in South Asian kilns show that about two thirds of the particulate matter was black carbon on averag…" | E="https://www.ccacoalition.org/sites/default/files/resources//Bricks-SEA.pdf"
    B  entered values: B=0.08  fmt 0%
[11] A="Conversion factor (global warming potential, GWP) of black carbon to CO2" | D="1 ton of BC is equivalent to this many tons CO2 on a 100-year scale in terms of Global Warming Potential." | E="IPCC, but page 7 of this: https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf"
    B  entered values: B=460  fmt #,##0
[13] A="Reduction in CO2 emissions" | C="percent" | D="percentage reduction in tons of CO2 for the season from brooks paper" | E="Brooks RCT p. 37 Table S12"
    B  entered values: B=0.09  fmt 0.0%
[14] A="Reduction in PM2.5 emissions" | C="percent" | D="percentage reduction in tons of CO2 for the season from brooks paper" | E="Brooks RCT p. 38 Table S13"
    B  entered values: B=0.09  fmt 0.0%
[15] A="Discount rate for impacts [1.5% for health, 4% for icome/other]" | C="% discounted"
    B  ='CEA-Health'!B39   <- as written in B15  fmt 0.0%
        values: B=0.014
[17] A="GWP of black carbon"
[18] A="GWP-100 of black carbon" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=460
[19] A="GWP-20 of black carbon" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=1600
[20] A="GWP-4 of black carbon" | D="Calculation assumes that the relationship between GWP-20 and GWP-100 (i.e., ~3.5x difference) holds for shorter timescales."
    B  =B19*B19/B18   <- as written in B20  fmt #,##0
        values: B=5565.217391
[21] A="GWP-0.8 of black carbon" | D="(NB time periods are chosen so that each next one is one-fifth of the previous one)"
    B  =B20*B20/B19   <- as written in B21  fmt #,##0
        values: B=19357.27788
[23] A="GWP of sulfur oxides"
[24] A="GWP-100 of SO2" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=-40
[25] A="GWP-20 of SO2" | E="https://theicct.org/sites/default/files/BC_policy-relevant_summary_Final.pdf (page 7), also IPCC"
    B  entered values: B=-140
[26] A="GWP-4 of SO2" | D="Same logic as for BC"
    B  =B25*B25/B24   <- as written in B26
        values: B=-490
[27] A="GWP-0.8 of SO2"
    B  =B26*B26/B25   <- as written in B27
        values: B=-1715
[29] A="Effect 1 - CO2"
[30] A="Baseline emissions and reduction after training"
[31] A="CO2 emissions of poorly operating zigzag" | C="tCO2/kiln/year"
    B  =B6   <- as written in B31  fmt #,##0
        values: B=1903.12
[32] A="reduction in CO2 emissions after intervention"
    B  =B14   <- as written in B32  fmt 0.0%
        values: B=0.09
[33] A="reduction in effect size from rebound effect" | C="% change" | D="reduction in effect due to rebound."
    B  ='CEA-Health'!B102   <- as written in B33  fmt 0.00%
        values: B=-0.05
[34] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change" | D="Estimate is based on one study - increased risk of it being an overestimate"
    B  ='CEA-Health'!B103   <- as written in B34  fmt 0.0%
        values: B=-0.2
[35] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change" | D="The intervention may be less effective in other locations"
    B  ='CEA-Health'!B104   <- as written in B35  fmt 0.0%
        values: B=-0.2
[36] A="Discounted effect size"
    B  =B32*(1+B33)*(1+B34)*(1+B35)   <- as written in B36  fmt 0.0%
        values: B=0.05472
[37] A="Interim result"
[38] A="Impact per kiln per year" | C="tCO2/kiln/year"
    B  =B31*B36   <- as written in B38  fmt #,##0
        values: B=104.1387264
[39] A="Timing of effect"
[40] A="Number of years that impact lasts for [Suggest: 1-40; Min: 1]" [note] | C="years" | D="How long? Trained ones may revert; untrained ones may counterfactually change without us. Big guess."
    B  entered values: B=5
[41] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years"
    B  entered values: B=0
[42] A="Discounted impact per kiln" | C="tCO2/kiln"
    B  =IF(B40="ongoing", B38/B$15, B38*((1-(1-B$15)^B40))/(B$15)) *(1-B$15)^(B41)   <- as written in B42  fmt #,##0
        values: B=506.3168974
[44] A="Effect 2 : Black Carbon"
[45] A="Baseline emissions and reduction after training"
[46] A="PM2.5 emissions of poorly operating zigzag" | C="tons/kiln/year"
    B  =B7   <- as written in B46  fmt #,##0.00
        values: B=5.02
[47] A="Black Carbon emissions of poorly operating zigzag" | C="tons/kiln/year"
    B  =B46*B9   <- as written in B47  fmt #,##0.00
        values: B=0.4016
[48] A="Black carbon emissions of poorly operating zigzag, CO2 equivalent" | C="tCO2e/kiln/year" | D="Tons of CO2 that black carbon is equivalent to in terms of global warming potential on the specified time period (either a 20-year or 100-year time period)"
    B  =IF(B$4="GWP-100", B47*B18, IF(B$4="GWP-20", B47*B19, IF(B$4="GWP-4", B47*B20, IF(B$4="GWP-0.8",B47*B21,"error"))))   <- as written in B48  fmt #,##0.00
        values: B=7773.882798
[49] A="reduction in black carbon emissions after intervention" | C="% reduction"
    B  =B14   <- as written in B49  fmt 0.0%
        values: B=0.09
[51] A="reduction in effect size from rebound effect" | C="% change" | D="reduction in effect due to rebound."
    B  =B33   <- as written in B51  fmt 0.00%
        values: B=-0.05
[52] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change"
    B  =B34   <- as written in B52  fmt 0.0%
        values: B=-0.2
[53] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change"
    B  =B35   <- as written in B53  fmt 0.0%
        values: B=-0.2
[54] A="Discounted effect size" | C="% reduction"
    B  =B49*(1+B51)*(1+B52)*(1+B53)   <- as written in B54  fmt 0.0%
        values: B=0.05472
[55] A="Interim result"
[56] A="Impact per kiln per year" | C="tCO2e/kiln/year" | D="equivalent tCO2 reduced by the intervention (due to reduction in black carbon)"
    B  =B48*B54   <- as written in B56  fmt #,##0.00
        values: B=425.3868667
[57] A="Timing of effect"
[58] A="Number of years that impact lasts for [Suggest: 1-40; Min: 1]" [note] | C="years"
    B  entered values: B=5
[59] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years"
    B  entered values: B=0
[60] A="Discounted impact per kiln" | C="tCO2e/kiln"
    B  =IF(B58="ongoing", B56/B$15, B56*((1-(1-B$15)^B58))/(B$15)) *(1-B$15)^(B59)   <- as written in B60  fmt #,##0
        values: B=2068.20811
[62] A="Effect 3: SO2"
[64] A="Estimate #2"
[65] A="SO2 emissions of poorly operating zigzag" | C="tons/kiln/year"
    B  =B8   <- as written in B65  fmt #,##0.00
        values: B=4.478841739
[66] A="SO2 emissions of poorly operating zigzag, CO2 equivalent" | C="tCO2e/kiln/year"
    B  =IF(B$4="GWP-100", B65*B24, IF(B$4="GWP-20", B65*B25, IF(B$4="GWP-4", B65*B26, IF(B$4="GWP-0.8",B65*B27,"error"))))   <- as written in B66  fmt #,##0.00
        values: B=-7681.213583
[67] A="reduction in SO2 emissions after intervention" | C="% reduction"
    B  ='CEA-GHG'!B111   <- as written in B67  fmt 0.0%
        values: B=0.115
[69] A="reduction in effect size from rebound effect" | C="% change"
    B  =B33   <- as written in B69  fmt 0.00%
        values: B=-0.05
[70] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | C="% change"
    B  entered values: B=-0.2  fmt 0.0%
[71] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | C="% change"
    B  entered values: B=-0.2  fmt 0.0%
[72] A="Discounted effect size" | C="% reduction"
    B  =B67*(1+B69)*(1+B70)*(1+B71)   <- as written in B72  fmt 0.0%
        values: B=0.06992
[74] A="Impact per kiln per year" | C="tCO2e/kiln/year"
    B  =B66*B72   <- as written in B74  fmt #,##0.00
        values: B=-537.0704537
[76] A="Number of years that impact lasts for [Suggest: 1-40; Min: 1]" [note] | C="years"
    B  entered values: B=5
[77] A="Delay on impact starting from intervention date [Suggest: 0]" | C="years"
    B  entered values: B=0
[78] A="SO2 effect expressed in tCO2e, expressed on a 20- or 100-year basis" | C="tCO2e/kiln"
    B  =IF(B76="ongoing", B74/B$15, B74*((1-(1-B$15)^B76))/(B$15)) *(1-B$15)^(B77)   <- as written in B78  fmt #,##0
        values: B=-2611.207715
[80] A="Total impact per person per year"
[81] A="Total net GHG impact per kiln per year" | C="tCO2e/kiln"
    B  =B42+B60+B78   <- as written in B81  fmt #,##0
        values: B=-36.68270724
```
