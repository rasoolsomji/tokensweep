# HIV

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? Simple BOTEC of anti-retroviral therapy (ART)"
[2] A="Source: GiveWell ART BOTEC (internal)"
[3] A="Note: Because we think anti-retroviral therapy is the dominant focus of GF's HIV programming, we assume it's a reasonable proxy for the cost-effectiveness of their programming in this area. We'd expect it to be potentially less cost-effective than preventative programs (e.g. contraception-based programs), but more cost-effective than systems strengthening."
[5] A="Antiretroval therapy"
[6] B="GF countries" | D="Source" | E="Notes"
[7] A="Cost per person per year of antiretroviral therapy" | D=""In 2014, treatment costs for the national ART program were estimated at US$480 per person.[14] This cost is expected to rise to US$600 per person by 2030", CGD on ART in Botswana" | E="Take the midpoint; assume costs in Botswana are a reasonable proxy for Uganda"
    B  entered values: B=540  fmt "$"#,##0
[8] A="Life expectancy of an HIV patient without ART" | D=""For incident HIV cases the median survival from seroconversion to death was 9.0 years (95% CI 7.5, 10.6). Removing background mortality (as measured in the HIV-negative population) from the mortality experience of the HIV-positive individuals yielded an estimate for net mortality attributable to HIV that would correspond to a median survival of 10.2 years." van der Paal 2007"
    B  entered values: B=9
[9] A="Life expectancy of an HIV patient with ART" | D=""Life expectancy at age 20 years for the overall cohort was 26.7 (CI, 25.0 to 28.4) additional years and at age 35 years was 27.9 (CI, 26.7 to 29.1) additional years", Mills et al. (2011)"
    B  entered values: B=27
[10] A="Discount rate" | E="Standard rate to discount the costs of ART treatment over time; GiveWell moral weights"
    B  entered values: B=0.04  fmt 0%
[11] A="Discounted lifetime cost for treating someone with ART"
    B  =pv(B10,B9,-B7)   <- as written in B11  fmt "$"#,##0
        values: B=8817.976303
[12] A="Life years gained from ART"
    B  =B9-B8   <- as written in B12
        values: B=18
[13] A="Units of value per DALY averted" | E="GiveWell moral weights"
    B  entered values: B=2.3
[14] A="Units of value gained per person treated with ART"
    B  =B12*B13   <- as written in B14
        values: B=41.4
[15] A="Units of value per $"
    B  =B14/B11   <- as written in B15  fmt #,##0.00000
        values: B=0.004694954781
[16] A="Initial CE estimates"
    B  =B15/0.003355   <- as written in B16  fmt 0.0
        values: B=1.399390397
[17] A="Implementor level adjustments" | E="We adjust for our relative confidence that funds are used effectively for their intended purpose by implementors. For GiveWell top charities, this adjustment is usually 91-85%. Here we are accounting for slightly lower confidence in GF implementors."
    B  entered values: B=0.8  fmt 0%
[18] A="Bottom-line cost-effectiveness estimate"
    B  =B16*B17   <- as written in B18  fmt 0.0
        values: B=1.119512317
```
