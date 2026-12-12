# Not completed For CEA analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This sheet may not be applicable to all charities and is to be completed by GiveWell. Delete if not applicable."
[2] A="When applicable, fill in tiers of room for more funding below along with parameters to enter into the cost-effectiveness model."
[3] A="This is used to look at how cost-effectiveness varies at different levels of funding."
[5] A="Nets"
[6] A="Country" | B="Priority for charity" | C="Room for more funding" | D="Cost per ITN" | E="Net use adjustment" | F="Efficacy reduction due to insecticide resistance" | G="Percent of all individuals owning nets (in absence of a distribution)" | H="Number of ITNs distributed per person in the community" | I="Lifespan of an ITN" | J="Mortality rates"
[7] E:I="[If using country-specific estimate]" | J="[Skip – included in main model]"
[10] A="Deworming"
[11] A="Country/state" | B="Priority for charity" | C="Room for more funding" | D="Cost per person dewormed (per year)" | E="Proportion of deworming going to children" | F="Worm intensity adjustment"
[12] E="[If using country-specific estimate]" | F="[Skip – included in main model]"
[15] A="SMC"
[16] A="Country/state" | B="Priority for charity" | C="Room for more funding" | D="Cost per child targeted" | E="Coverage adjustment" | F="Adherence adjustment" | G="Mortality rates" | H="Percent of 3- to 59-month old deaths directly attributed to malaria"
[17] G:H="[Skip – included in main model]"
[19] A="VAS"
[20] A="Country/state" | B="Priority for charity" | C="Room for more funding" | D="Cost per child covered per supplementation round" | E="Baseline deaths per 1,000 child-years for children aged 6- to 59-months" | F="External validity adjustment"
```
