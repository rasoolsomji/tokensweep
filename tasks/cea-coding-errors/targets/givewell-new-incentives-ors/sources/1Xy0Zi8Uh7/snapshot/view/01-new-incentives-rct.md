# New Incentives RCT

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="What is this? This tab estimates the relationship between vaccine coverage and treatment effect size using data from the New Incentives RCT" [note]
[3] B="Sources:" | C="Endline coverage estimates for each vaccine dose come from IDinsight, Additional RCT data; Further data tables and information on the RCT methodology are available in IDInsight, Impact Evaluation of New Incentives, Final Report, 2020"
[4] B="Notes:" | C="We use endline control group data to represent the RCT baseline" [note]
[6] C="Unadjusted endline coverage estimates in the control group"
[7] D="BCG" | E="Measles1" | F="PENTA1" | G="PENTA2" | H="PENTA3" | I="PCV1" | J="PCV2" | K="PCV3"
[8] C="Jigawa"
    D:K  entered values: D=0.7799, E=0.655, F=0.7121, G=0.56, H=0.4466, I=0.6639, J=0.5129, K=0.3938  fmt 0%
[9] C="Katsina"
    D:K  entered values: D=0.6043, E=0.6371, F=0.5312, G=0.3828, H=0.2821, I=0.4977, J=0.348, K=0.2612  fmt 0%
[10] C="Zamfara"
    D:K  entered values: D=0.4254, E=0.4227, F=0.2855, G=0.1532, H=0.0821, I=0.2248, J=0.1149, K=0.0693  fmt 0%
[11] C="Weighted Average, IDinsight report" [note]
    D:K  entered values: D=0.63, E=0.5894, F=0.5419, G=0.3961, H=0.2978, I=0.4954, J=0.3554, K=0.266  fmt 0%
[13] C="Reporting bias adjustment" [note]
[14] C="Percent of children reported to be vaccinated against BCG"
    F  =D11   <- as written in F14  fmt 0%
        values: F=0.63
[15] C="Percent of children with BCG scars detected" [note]
    F  entered values: F=0.41  fmt 0%
[16] C="Percent of children who receive BCG vaccine who are expected to scar" [note]
    F  entered values: F=0.9  fmt 0%
[17] C="Percent of children we would expect to scar in RCT"
    F  =F16*F14   <- as written in F17  fmt 0%
        values: F=0.567
[18] C="Implied adjustment due to reporting bias"
    F  =(F15/F17)-1   <- as written in F18  fmt 0%
        values: F=-0.2768959436
```
