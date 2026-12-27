# GHG BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This tab does a quick BOTEC to estimate the potential climate co-benefit of this idea"
[2] A="Variable" | B="Value" | C="Unit" | D="Comment" | E="Source"
[3] A="PM2.5 reduction per city (expected value)" | C="µg/m^3"
    B  ='ToC #2 Stronger local teams '!B48   <- as written in B3  fmt #,##0.00
        values: B=0.4641
[4] A="Assumed population of target cities" | C="people"
    B  ='ToC #1 More local groups'!B94   <- as written in B4  fmt #,##0
        values: B=1613307.549
[5] A="Density of cities in sub-Saharan Africa (SSA)" | C="people/km^2" | D=""On average, across the 47 SSA countries, 55 percent of people live in cities that have an average density of 1,383 people per km2"" | E="https://blogs.worldbank.org/en/developmenttalk/when-place-urban-applying-new-method-defining-urbanization-africa?utm_source=chatgpt.com"
    B  entered values: B=1400  fmt #,##0
[6] A="Size of target cities" | C="km^2"
    B  =B4/B5   <- as written in B6  fmt #,##0
        values: B=1152.362535
[7] A="Height that PM2.5 reaches" | C="km" | D="Highly uncertain. In a study in Beijing, concentrations were very similar at 280 metres and at 8 metres above the ground, indicating a height of at least 280 metres." | E="https://www.sciencedirect.com/science/article/abs/pii/S1352231013001775"
    B  entered values: B=0.3
[8] A="Volume of air above the city" | C="km^3"
    B  =B6*B7   <- as written in B8  fmt #,##0
        values: B=345.7087604
[9] A="Mass of removed PM2.5 above the city at any one point" | C="kg"
    B  =B3*10^-9 * B8*10^9   <- as written in B9  fmt #,##0
        values: B=160.4434357
[10] A="How long PM2.5 stays in the air" | C="days" | D=""The preliminary results indicate that the mean residence time of submicron particles in the absence of precipitation is on the order of 10^2–10^3 h" 100 h ~= 4 days" | E="https://www.sciencedirect.com/science/article/abs/pii/0004698171901132"
    B  entered values: B=4
[11] A="Total mass of PM2.5 removed over the course of a year, per city" | C="kg/city/year"
    B  =365/B10*B9   <- as written in B11  fmt #,##0
        values: B=14640.46351
[12] A="Cities affected per year of charity's work at scale" | C="cities" | D="Includes the attribution percentage to the charity and counterfactual duration of the effect"
    B  ='ToC #1 More local groups'!B93*'ToC #1 More local groups'!B45*'ToC #1 More local groups'!B57*'ToC #1 More local groups'!B61 + 'ToC #2 Stronger local teams '!B95*'ToC #2 Stronger local teams '!B47*'ToC #2 Stronger local teams '!B59*'ToC #2 Stronger local teams '!B66   <- as written in B12  fmt 0.00
        values: B=7.001
[13] A="Total mass of PM2.5 removed per year" | C="tons/year"
    B  =B11*B12/1000   <- as written in B13  fmt #,##0.0
        values: B=102.497885
[14] A="Converted to kilotons of PM2.5" | C="kt/year"
    B  =B13/1000   <- as written in B14  fmt #,##0.000
        values: B=0.102497885
[15] A="Associated Mt of CO2 emitted" | C="MtCO2/year" | D="Based on data from China. Figure 1. (I dropped the fixed term because of was driving most of my result)" | E="https://www.sciencedirect.com/science/article/pii/S1876610216315727"
    B  =0.3066*B14   <- as written in B15  fmt #,##0.000
        values: B=0.03142585155
[16] A="Coverted to tCO2" | C="tCO2/year" | D="Note that we are only modeling CO2, not other GHGs"
    B  =B15*10^6   <- as written in B16  fmt #,##0
        values: B=31425.85155
```
