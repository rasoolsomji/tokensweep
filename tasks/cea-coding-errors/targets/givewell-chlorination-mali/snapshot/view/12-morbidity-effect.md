# Morbidity effect

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Morbidity effect: reduction in relative risk of diarrhea with chlorination in randomized controlled trials"
[2] A="Diarrhea relative risk with chlorination" [note]
    B  entered values: B=0.69
[3] A="Effect size in blinded vs. unblinded trials with objective outcome (mortality)" [note]
    B  entered values: B=0.92
[4] A="Effect size in blinded vs. unblinded trials with subjective outcome" [note]
    B  entered values: B=0.78
[5] A="Adjustment for self-report bias" [note]
    B  =B4/B3   <- as written in B5  fmt 0.00
        values: B=0.847826087
[6] A="Diarrhea RR adjusted for self-report bias"
    B  =1-((1-B2)*B5)   <- as written in B6  fmt 0.00
        values: B=0.737173913
[8] A="GBD data" [note]
[9] A="Condition" | B="Age" | C="Location" | D="Measure" | E="Unit" | F="Year" | G="Value (2021)" | H="Lower (2021)" | I="Upper (2021)" | J="Value (2022)" | K="Lower (2022)" | L="Upper (2022)"
[10] A="Enteric infections" | B="Under 5" | C="Mali" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=84.09264, H=58.00313, I=118.40806, J=77.354914, K=52.39158, L=106.6228  fmt 0.000
[11] A="Enteric infections" | B="All Ages" | C="Mali" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=213.659, H=148.22556, I=300.46776, J=215.31973, K=149.74402, L=298.48085  fmt 0.000
[12] A="Enteric infections" | B="Under 5" | C="Burkina Faso" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=110.18204, H=75.555383, I=154.66755, J=101.60911, K=67.24498, L=141.55129  fmt 0.000
[13] A="Enteric infections" | B="All Ages" | C="Burkina Faso" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=161.69393, H=112.91356, I=223.9305, J=162.82222, K=111.04742, L=230.10597  fmt 0.000
[14] A="Enteric infections" | B="Under 5" | C="Cote d'Ivoire" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=93.18303, H=62.962045, I=129.68353, J=78.549905, K=51.503547, L=109.82942  fmt 0.000
[15] A="Enteric infections" | B="All Ages" | C="Cote d'Ivoire" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=160.181, H=110.16544, I=218.72115, J=158.29772, K=108.89643, L=221.69938  fmt 0.000
[16] A="Enteric infections" | B="Under 5" | C="Low SDI" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=137.74456, H=93.04124, I=192.046, J=126.17577, K=85.318624, L=177.41804  fmt 0.000
[17] A="Enteric infections" | B="All Ages" | C="Low SDI" | D="YLDs" | E="Rate (per 100,000)"
    F  entered values: F=2021
    G:L  entered values: G=199.73041, H=140.50254, I=276.22015, J=205.5986, K=144.04625, L=285.4138  fmt 0.000
```
