# Bandhans THP programme

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Bandhan's THP programme cost-effectiveness analysis" | B="Conservative estimate" | C="Best guess estimate" | D="Optimistic estimate" | E="Sources"
[2] A="Consumption gains"
[3] A="Per capita monthly consumption in control after 1.5 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=45.88  fmt 0.00
[4] A="Per capita monthly consumption in control after 2.5 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=57.17  fmt 0.00
[5] A="Per capita monthly consumption in control after 7 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=62.55  fmt 0.00
[6] A="Per capita monthly consumption in control after 10 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=75.42  fmt 0.00
[7] A="Per capita monthly consumption difference with control after 1.5 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=7.04  fmt 0.00
[8] A="Per capita monthly consumption difference with control after 2.5 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=6.6  fmt 0.00
[9] A="Per capita monthly consumption difference with control after 7 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=16.2  fmt 0.00
[10] A="Per capita monthly consumption difference with control after 10 years (USD)" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    C  entered values: C=13.9  fmt 0.00
[11] A="Proportional per capita consumption difference after 1.5 years" | E="Calculation"
    C  =(C3+C7)/C3   <- as written in C11  fmt 0.00
        values: C=1.153443766
[12] A="Proportional per capita consumption difference after 2.5 years" | E="Calculation"
    C  =(C4+C8)/C4   <- as written in C12  fmt 0.00
        values: C=1.115445164
[13] A="Proportional per capita consumption difference after 7 years" | E="Calculation"
    C  =(C5+C9)/C5   <- as written in C13  fmt 0.00
        values: C=1.258992806
[14] A="Proportional per capita consumption difference after 10 years" | E="Calculation"
    C  =(C6+C10)/C6   <- as written in C14  fmt 0.00
        values: C=1.184301246
[15] A="Time average of proportional consumption difference per capita" | E="Calculation"
    C  =(C11*2+C12*2.75+C13*3.75+C14*3)/11.5   <- as written in C15  fmt 0.00
        values: C=1.186825086
[16] A="Time average of increase in ln(consumption) per capita" | E="Calculation"
    C  =ln(C15)   <- as written in C16  fmt 0.00
        values: C=0.171281747
[17] A="Duration of increase in consumption" | E="Private correspondence with Abhijit Banerjee and Esther Duflo, 31 August 2018" [note]
    B:D  entered values: B=10, C=15, D=20
[18] A="Discount rate" | E="Subjective input"
    C  entered values: C=0.045  fmt 0.00%
    F  =HYPERLINK("https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models","GiveWell cost-effectiveness analyses (2018)")   <- as written in F18
        values: F=GiveWell cost-effectiveness analyses (20…
[19] A="Total units of increase in ln(consumption) per capita for one year" | E="Calculation"
    B  =PV(C18,B17-1,-C16)+C16   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.416292882
    C  =PV(C18,C17-1,-C16)+C16   <- as written in C19  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=1.922265121
    D  =PV(C18,D17-1,-C16)+C16   <- as written in D19  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=2.328283074
[20] A="Adjustment for different circumstances in 2008 and 2018" | E="Subjective input"
    B:D  entered values: B=0.5, C=0.8, D=1
[21] A="Cost per household (USD)" | E="Private correspondence with Bandhan, 11 July 2018"
    C  entered values: C=410  fmt 0
[22] A="Average number of household members" | E="Private correspondence with Bandhan, 17 July 2018"
    C  entered values: C=3
[23] A="Cost per beneficiary (USD)" | E="Calculation"
    C  =C21/C22   <- as written in C23  fmt 0
        values: C=136.6666667
[24] A="Cost per unit of increase in ln(consumption) for one year for one person (USD)" | E="Calculation"
    B  =C23/B19/B20   <- as written in B24  (pattern 1 of 3 in this row)  fmt 0
        values: B=192.9920971
    C  =C23/C19/C20   <- as written in C24  (pattern 2 of 3 in this row)  fmt 0
        values: C=88.87084901
    D  =C23/D19/D20   <- as written in D24  (pattern 3 of 3 in this row)  fmt 0
        values: D=58.69847536
[25] A="Cost to double consumption for one person for one year (USD)" | E="Calculation"
    B:D  =B24*ln(2)   <- as written in B25  fmt 0
        values: B=133.771928, C=61.60057842, D=40.6866827
```
