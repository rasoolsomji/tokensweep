# Village Enterprise

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Village Enterprise cost-effectiveness analysis" | B="Conservative estimate" | C="Best guess estimate" | D="Optimistic estimate"
[2] A="Consumption gains"
[3] A="Per capita yearly consumption at baseline (USD)"
    C  entered values: C=247.65  fmt #,##0
    E  =HYPERLINK("https://www.csae.ox.ac.uk/materials/papers/csae-wps-2017-15-2.pdf","Sedlmayr et al. (2017) table 1")   <- as written in E3  fmt 0
        values: E=Sedlmayr et al. (2017) table 1
[4] A="Proportional GDP growth in Uganda 2014-2017" | E="Calculation"
    C  =1.05106*1.05188*1.04657   <- as written in C4  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=1.157076272
    F  =HYPERLINK("https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=UG","World Bank Data (used 11/09/2018)")   <- as written in F4  (pattern 2 of 2 in this row)  fmt 0
        values: F=World Bank Data (used 11/09/2018)
[5] A="Time average per capita yearly consumption in control (USD)" | E="Calculation"
    C  =C3*(C4+1)/2   <- as written in C5  fmt #,##0
        values: C=267.0999694
[6] A="Per capita yearly consumption increase (USD)"
    C  =247.65/624072*26061   <- as written in C6  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=10.34176609
    E  =HYPERLINK("https://www.csae.ox.ac.uk/materials/papers/csae-wps-2017-15-2.pdf","Sedlmayr et al. (2017) table 1")   <- as written in E6  (pattern 2 of 3 in this row)  fmt 0
        values: E=Sedlmayr et al. (2017) table 1
    F  =HYPERLINK("https://www.csae.ox.ac.uk/materials/papers/csae-wps-2017-15-2.pdf","Sedlmayr et al. (2017) table 7")   <- as written in F6  (pattern 3 of 3 in this row)  fmt 0
        values: F=Sedlmayr et al. (2017) table 7
    D  EMPTY (no value, no formula)
[7] A="Proportional per capita consumption increase" | E="Calculation"
    C  =(C5+C6)/C5   <- as written in C7  fmt 0.00
        values: C=1.038718709
[8] A="Increase in per capita ln(consumption)" | E="Calculation"
    C  =ln(C7)   <- as written in C8  fmt 0.00
        values: C=0.03798794341
[9] A="Duration of increase in consumption" | E="Estimate" | G="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    B:D  entered values: B=2, C=3, D=5
    F  =HYPERLINK("https://www.csae.ox.ac.uk/materials/papers/csae-wps-2017-15-2.pdf","Sedlmayr et al. (2017) table A2")   <- as written in F9  fmt 0
        values: F=Sedlmayr et al. (2017) table A2
[10] A="Discount rate" | E="Subjective input"
    C  entered values: C=0.045  fmt 0.00%
    F  =HYPERLINK("https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models","GiveWell cost-effectiveness analyses (2018)")   <- as written in F10
        values: F=GiveWell cost-effectiveness analyses (20…
[11] A="Total units of increase in ln(consumption) per household for one year" | E="Calculation"
    B  =PV(C10,B9-1,-C8)+C8   <- as written in B11  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.07434004236
    C  =PV(C10,C9-1,-C8)+C8   <- as written in C11  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1091267399
    D  =PV(C10,D9-1,-C8)+C8   <- as written in D11  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1742706666
[12] A="Cost per household (USD)"
    C  entered values: C=232.46
    E  =HYPERLINK("https://www.csae.ox.ac.uk/materials/papers/csae-wps-2017-15-2.pdf","Sedlmayr et al. (2017) table 2")   <- as written in E12  fmt 0
        values: E=Sedlmayr et al. (2017) table 2
[13] A="Average number of household members"
    C  entered values: C=5.9
    E  =HYPERLINK("https://www.csae.ox.ac.uk/materials/papers/csae-wps-2017-15-2.pdf","Sedlmayr et al. (2017) table 3")   <- as written in E13  fmt 0
        values: E=Sedlmayr et al. (2017) table 3
[14] A="Cost per beneficiary (USD)" | E="Calculation"
    C  =C12/C13   <- as written in C14
        values: C=39.4
[15] A="Cost per unit of increase in ln(consumption) for one year for one person (USD)" | E="Calculation"
    B  =C14/B11   <- as written in B15  (pattern 1 of 3 in this row)  fmt 0
        values: B=529.9970077
    C  =C14/C11   <- as written in C15  (pattern 2 of 3 in this row)  fmt 0
        values: C=361.0480807
    D  =C14/D11   <- as written in D15  (pattern 3 of 3 in this row)  fmt 0
        values: D=226.0850938
[16] A="Cost to double consumption for one person for one year (USD)" | E="Calculation"
    B:D  =B15*ln(2)   <- as written in B16  fmt 0
        values: B=367.3659316, C=250.2594592, D=156.7102453
```
