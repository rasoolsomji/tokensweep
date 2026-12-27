# Scenarios

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Scenario used:" | B="Baseline (staff inputs)"
[3] A="Conclusions" | D="Central estimate is 10x cash" | E="Most pessimistic methodology is 0.5x cash (excluding any reduced crop production)" | F="Most optimistic methodology is 27x cash" | G="Still looks quite good (6x) even if only Andra Pradesh covered (because most government costs are proportional to Indian population covered)" | H="Nepal alone gives 5.2x cash" | I="Andra Pradesh alone is 8x cash" | J="Not too important if legislation slips a year (because most costs are costs of imposing legisation)" | K="Most costs are government costs" | L="2x cash if suicide rate has been overestimated by 50%" | M="Everything goes right - 190x cash"
[4] B="Current scenario" | C="Custom scenario" | D="Baseline (staff inputs)" | E="Most pessimistic" | F="Most optimistic" | G="Baseline + Andra Pradesh" | H="Only Nepal succeeds" | I="Only Andra Pradesh succeeds" | J="Baseline + 1 year slip in both countries" | K="Baseline with no government costs" | L="Baseline + Andra Pradesh, overestimate of suicide rate" | M="Best case scenario"
[5] A="Shared" | D="Baseline model for central estimate; uses staff inputs" | E="Uses the worst plausible inputs for everything" | F="Uses the best plausible inputs for everything" | G="Bans only implemented in Andra Pradesh rather than across India" | H="Bans are implemented in Nepal but not India" | I="Bans are implemented in Andra Pradesh" | J="Implementation of bans slips by one year in each country" | K="Assume the government implements ban for free" | L="Baseline suicide rate is 50% lower than expected" | M="Everything goes right, no government costs"
[6] A="Internal validity adjustment"
    B  =index(C6:Z6,,match($B$1,$C$4:$Z$4,0))   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.7
    C:D,G:L  ='Pesticide suicide (Nepal+India)'!$E$12   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.7, D=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7
    E  entered values: E=0.5  fmt 0%
    F,M  entered values: F=1, M=1  fmt 0.00%
[7] A="Cost per person" | C:D="Baseline" | E="High estimate" | F="Low estimate" | G:J="Baseline" | K="Very low estimate (nil)" | L="Baseline" | M="Very low estimate (nil)"
    B  =index(C7:Z7,,match($B$1,$C$4:$Z$4,0))   <- as written in B7
        values: B=Baseline
[8] A="Suicide estimates" | C:D="Baseline" | E="50% lower" | F:K="Baseline" | L="50% lower" | M="Baseline"
    B  =index(C8:Z8,,match($B$1,$C$4:$Z$4,0))   <- as written in B8
        values: B=Baseline
[9] A="Discount of government costs"
    B  =index(C9:Z9,,match($B$1,$C$4:$Z$4,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.5
    C,E  entered values: C=0, E=1  fmt 0%
    D,G:L  ='Pesticide suicide (Nepal+India)'!$E$17   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
    F,M  entered values: F=0.3, M=0  fmt 0.00%
[10] A="India"
[11] A="External validity adjustment (India)"
    B  =index(C11:Z11,,match($B$1,$C$4:$Z$4,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.64
    C:D,G:L  ='Pesticide suicide (Nepal+India)'!$E$14   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.64, D=0.64, G=0.64, H=0.64, I=0.64, J=0.64, K=0.64, L=0.64
    E  entered values: E=0.7  fmt 0%
    F,M  entered values: F=1, M=1  fmt 0.00%
[12] A="% chance of success (at implementing bans) India"
    B:D,G,J:L  ='Pesticide suicide (Nepal+India)'!$E$15   <- as written in B12  fmt 0.00%
        values: B=0.1, C=0.1, D=0.1, G=0.1, J=0.1, K=0.1, L=0.1
    E,I  entered values: E=0.05, I=1  fmt 0%
    F,H,M  entered values: F=0.5, H=0, M=1  fmt 0.00%
[13] A="India implementation" | C="Implementation year 3" | D:E="Implementation year 4" | F:I="Implementation year 3" | J="Implementation year 4" | K:M="Implementation year 3"
    B  =index(C13:Z13,,match($B$1,$C$4:$Z$4,0))   <- as written in B13
        values: B=Implementation year 4
[14] A="Years in country" | C:E="3 years in country" | F:I="2 years in country" | J="3 years in country" | K:M="2 years in country"
    B  =index(C14:Z14,,match($B$1,$C$4:$Z$4,0))   <- as written in B14
        values: B=3 years in country
[15] A="Location" | C:D="All India" | E="Andhra Pradesh only" | F="All India" | G="Andhra Pradesh only" | H="All India" | I="Andhra Pradesh only" | J:K="All India" | L="Andhra Pradesh only" | M="All India"
    B  =index(C15:Z15,,match($B$1,$C$4:$Z$4,0))   <- as written in B15
        values: B=All India
[16] A="Nepal"
[17] A="External validity adjustment (Nepal)"
    B  =index(C17:Z17,,match($B$1,$C$4:$Z$4,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.74
    C:D,G:L  ='Pesticide suicide (Nepal+India)'!$E$13   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.74, D=0.74, G=0.74, H=0.74, I=0.74, J=0.74, K=0.74, L=0.74
    E  entered values: E=0.7  fmt 0%
    F,M  entered values: F=1, M=1  fmt 0.00%
[18] A="% chance of success (at implementing bans) Nepal"
    B  =index(C18:Z18,,match($B$1,$C$4:$Z$4,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.6
    C:D,G,J:L  ='Pesticide suicide (Nepal+India)'!$E$16   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.6, D=0.6, G=0.6, J=0.6, K=0.6, L=0.6
    E,I  entered values: E=0.4, I=0  fmt 0%
    F,H,M  entered values: F=0.9, H=1, M=1  fmt 0.00%
[19] A="Nepal implementation" | C="Implementation year 3" | D:E="Implementation year 4" | F:I="Implementation year 3" | J="Implementation year 4" | K:M="Implementation year 3"
    B  =index(C19:Z19,,match($B$1,$C$4:$Z$4,0))   <- as written in B19
        values: B=Implementation year 4
[20] A="Years in country" | C:E="3 years in country" | F:I="2 years in country" | J="3 years in country" | K:M="2 years in country"
    B  =index(C20:Z20,,match($B$1,$C$4:$Z$4,0))   <- as written in B20
        values: B=3 years in country
[22] A="vs. GiveDirectly"
    B:C  ='Pesticide suicide (Nepal+India)'!$E$98   <- as written in B22  fmt 0.0
        values: B=#REF!, C=#REF!
    D:F  entered values: D=9.816466743, E=0.4826765493, F=27.19061091  fmt 0.0
    G:M  entered values: G=6.209715161, H=5.254510395, I=7.884839475, J=8.658523297, K=18.33558472, L=2.268274224, M=189.7825722
[24] A="The potential damage of reducing agricultural yields is not included in the model"
[26] A="Scenarios"
    C  entered values: C=2017
    D:M  =C26+1   <- as written in D26
        values: D=2018, E=2019, F=2020, G=2021, H=2022, I=2023, J=2024, K=2025, L=2026, M=2027
[27] A="Nepal"
[28] A="Government costs" | B="Implementation year 3"
    C:D  entered values: C=0, D=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    E:M  ='Pesticide suicide (Nepal+India)'!I45*'Pesticide suicide (Nepal+India)'!$E$35   <- as written in E28  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=403029, F=407484, G=411898.5, H=416232, I=420484.5, J=424642.5, K=428679, L=432594, M=436387.5
[29] A="Government costs" | B="Implementation year 4"
    C:E  entered values: C=0, D=0, E=0  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F:M  ='Pesticide suicide (Nepal+India)'!J45*'Pesticide suicide (Nepal+India)'!$E$35   <- as written in F29  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=407484, G=411898.5, H=416232, I=420484.5, J=424642.5, K=428679, L=432594, M=436387.5
[30] A="CPSP costs" | B="2 years in country"
    C:D  =('Pesticide suicide (Nepal+India)'!G27+('Pesticide suicide (Nepal+India)'!G27/('Pesticide suicide (Nepal+India)'!G27+'Pesticide suicide (Nepal+India)'!G28))*'Pesticide suicide (Nepal+India)'!G29)*'Pesticide suicide (Nepal+India)'!G39   <- as written in C30  fmt 0
        values: C=211990.9813, D=193588.6021
[31] A="CPSP costs" | B="3 years in country"
    C:D  =C30   <- as written in C31  (pattern 1 of 2 in this row)  fmt 0
        values: C=211990.9813, D=193588.6021
    E  =D31   <- as written in E31  (pattern 2 of 2 in this row)  fmt 0
        values: E=193588.6021
[32] A="Reduction in pesticide suicide" | B="Implementation year 3"
    C:M  entered values: C=0, D=0, E=0.05, F=0.1, G=0.15, H=0.2, I=0.25, J=0.3, K=0.35, L=0.4, M=0.45  fmt 0.00%
[33] A="Reduction in pesticide suicide" | B="Implementation year 4"
    C:E  entered values: C=0, D=0, E=0  fmt 0.00%
    F:M  =E32   <- as written in F33  fmt 0.00%
        values: F=0.05, G=0.1, H=0.15, I=0.2, J=0.25, K=0.3, L=0.35, M=0.4
[35] A="India"
[36] A="Population" | B="All India"
    C:M  ='Parameters from other countries'!P17   <- as written in C36  fmt #,##0
        values: C=1340000000, D=1360000000, E=1370000000, F=1390000000, G=1400000000, H=1420000000, I=1430000000, J=1450000000, K=1460000000, L=1480000000, M=1490000000
[37] A="Population" | B="Andhra Pradesh only"
    C  entered values: C=50000000  fmt #,##0
    D:M  =C37*(D36/C36)   <- as written in D37  fmt #,##0
        values: D=50746268.66, E=51119402.99, F=51865671.64, G=52238805.97, H=52985074.63, I=53358208.96, J=54104477.61, K=54477611.94, L=55223880.6, M=55597014.93
[38] A="Baseline suicides" | B="All India"
    C:M  entered values: C=63600, D=64000, E=64300, F=64600, G=64900, H=65200, I=65400, J=65700, K=65900, L=66100, M=66200
[39] A="Baseline suicides" | B="Andhra Pradesh only"
    C:M  =C38*C37/C36   <- as written in C39  fmt #,##0
        values: C=2373.134328, D=2388.059701, E=2399.253731, F=2410.447761, G=2421.641791, H=2432.835821, I=2440.298507, J=2451.492537, K=2458.955224, L=2466.41791, M=2470.149254
[40] A="Government costs" | B="Implementation year 3"
    C:D  entered values: C=0, D=0
    E:M  ='Pesticide suicide (Nepal+India)'!I71*'Pesticide suicide (Nepal+India)'!$E$35   <- as written in E40  fmt #,##0
        values: E=18495000, F=18765000, G=18900000, H=19170000, I=19305000, J=19575000, K=19710000, L=19980000, M=20115000
[41] A="Government costs" | B="Implementation year 4"
    C:E  entered values: C=0, D=0, E=0
    F:M  ='Pesticide suicide (Nepal+India)'!J71*'Pesticide suicide (Nepal+India)'!$E$35   <- as written in F41  fmt #,##0
        values: F=18765000, G=18900000, H=19170000, I=19305000, J=19575000, K=19710000, L=19980000, M=20115000
[42] A="Reduction in pesticide suicide" | B="Implementation year 3"
    C:M  entered values: C=0, D=0, E=0.05, F=0.1, G=0.15, H=0.2, I=0.25, J=0.3, K=0.35, L=0.4, M=0.45  fmt 0.00%
[43] A="Reduction in pesticide suicide" | B="Implementation year 4"
    C:E  entered values: C=0, D=0, E=0  fmt 0.00%
    F:M  =E42   <- as written in F43  fmt 0.00%
        values: F=0.05, G=0.1, H=0.15, I=0.2, J=0.25, K=0.3, L=0.35, M=0.4
[44] A="CPSP costs" | B="2 years in country"
    C:D  =('Pesticide suicide (Nepal+India)'!G28+('Pesticide suicide (Nepal+India)'!G28/('Pesticide suicide (Nepal+India)'!G28+'Pesticide suicide (Nepal+India)'!G27))*'Pesticide suicide (Nepal+India)'!G29)*'Pesticide suicide (Nepal+India)'!G39   <- as written in C44  fmt 0
        values: C=401064.0187, D=393226.8479
[45] A="CPSP costs" | B="3 years in country"
    C:D  =C44   <- as written in C45  (pattern 1 of 2 in this row)  fmt 0
        values: C=401064.0187, D=393226.8479
    E  =D45   <- as written in E45  (pattern 2 of 2 in this row)  fmt 0
        values: E=393226.8479
[47] A="Shared"
[48] A="Suicide estimates" | B="Baseline"
    C  entered values: C=1  fmt 0.00%
[49] A="Suicide estimates" | B="20% lower"
    C  entered values: C=0.8  fmt 0%
[50] A="Suicide estimates" | B="50% lower"
    C  entered values: C=0.5  fmt 0%
[51] A="Government costs per person" | B="Baseline"
    C  =average(C52,C54)   <- as written in C51
        values: C=0.0135
[52] A="Government costs per person" | B="High estimate"
    C  ='Pesticide suicide (Nepal+India)'!E34   <- as written in C52
        values: C=0.02
[53] A="Government costs per person" | B="Very low estimate (nil)"
    C  entered values: C=0
[54] A="Government costs per person" | B="Low estimate"
    C  ='Pesticide suicide (Nepal+India)'!E33   <- as written in C54
        values: C=0.007
```
