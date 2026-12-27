# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What this is: This sheet calculates GiveWell's cost-effectiveness benchmark. We define 1 unit of value as doubling consumption for one year for someone at the global poverty line ($2.15/day in 2017 PPP), then estimate the cost to achieve this in countries where we fund programs: ~$300 in nominal USD, or ~0.003 units of value per dollar. This replaces our previous benchmark, which was based on mode…"
[3] B="Value" | C="Notes"
[4] A="Value of doubling consumption for one person for one year" | C="Set by our moral weights"
    B  entered values: B=1  fmt #,##0
[5] A="Global poverty line (2017 international dollars)" | C="The new international poverty line is set at $2.15 (2017 PPP). https://datahelpdesk.worldbank.org/knowledgebase/articles/746163-what-is-the-2-15-poverty-line-and-based-on-this"
    B  entered values: B=2.15  fmt "$"#,##0.00
[6] A="Baseline annual consumption at the poverty line (2017 international dollars)" | C="Calculation"
    B  =B5*365   <- as written in B6  fmt "$"#,##0
        values: B=784.75
[7] A="USD inflation factor: 2017-2024" | C="Inflation Calculator"
    B  entered values: B=1.28  fmt 0.00
[8] A="Baseline annual consumption (2024 international dollars)" | C="Calculation Interpretation: $785 in 2017 international dollars buys a basket of goods. This same basket of goods costs $1,004 in 2024 international dollars, due to US inflation (international dollars are pegged to the US dollar)."
    B  =B6*B7   <- as written in B8  fmt "$"#,##0
        values: B=1004.48
[9] A="PPP adjustment factor (local price level relative to US, 2024)" | C="We take an average of countries we think are broadly representative of the countries where GiveWell funds programs."
    B  =average(B14:B19)   <- as written in B9  fmt 0.0000
        values: B=0.2991033317
[10] A="Baseline annual consumption in representative countries, adjusted for purchasing power (2024 nominal USD)" | C="Calculation Interpretation: In countries mentioned above, only $300 in nominal 2024 USD is needed to buy what would cost $1,004 in the United States in 2024. This accounts for both the exchange rate and these countries' lower cost of living relative to the US."
    B  =B8*B9   <- as written in B10  fmt "$"#,##0
        values: B=300.4433146
[11] A="Units of value per dollar spent, benchmark" | C="Calculation"
    B  =B4/B10   <- as written in B11  fmt #,##0.00000
        values: B=0.003328414884
[13] A="PPP adjustment factor (local price level relative to US, 2024)"
[14] A="Kenya"
    B  entered values: B=0.33328531
[15] A="Congo, Dem. Rep."
    B  entered values: B=0.3786767
[16] A="Malawi"
    B  entered values: B=0.27339903
[17] A="Nigeria"
    B  entered values: B=0.12530577
[18] A="Burkina Faso"
    B  entered values: B=0.34090383
[19] A="Chad"
    B  entered values: B=0.34304935
[20] A="Source: World Bank data"
```
