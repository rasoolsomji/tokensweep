# Uncertainty analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Uncertainty analysis" | P="Best guess notes"
[2] B="Orange indicates the parameter that was changed relative to the "Model" sheet"
[3] N="All parameters"
    B  =Model!A126   <- as written in B3  (pattern 1 of 6 in this row)
        values: B=Unintended pregnancies averted per year …
    D  =Model!A127   <- as written in D3  (pattern 2 of 6 in this row)
        values: D=Effect of averting an unwanted birth on …
    F  =Model!A128   <- as written in F3  (pattern 3 of 6 in this row)
        values: F=Percentage annual increase in income per…
    H  =Model!A129   <- as written in H3  (pattern 4 of 6 in this row)
        values: H=Duration of benefits
    J  =Model!A130   <- as written in J3  (pattern 5 of 6 in this row)
        values: J=Reduction in under-5 mortality due to im…
    L  =Model!A131   <- as written in L3  (pattern 6 of 6 in this row)
        values: L=DALY improvement per year of modern cont…
    C,E,G,I,K  EMPTY (no value, no formula)
[4] B="25th percentile" | C="75th percentile" | D="25th percentile" | E="75th percentile" | F="25th percentile" | G="75th percentile" | H="25th percentile" | I="75th percentile" | J="25th percentile" | K="75th percentile" | L="25th percentile" | M="75th percentile" | N="25th percentile" | O="75th percentile"
[5]
    A  =Model!A3   <- as written in A5
        values: A=Unintended pregnancies averted
[6] P="See "Pregnancies averted" tab"
    A  =Model!A4   <- as written in A6  (pattern 1 of 4 in this row)
        values: A=Unintended pregnancies averted per year …
    B:C  =Model!C126   <- as written in B6  (pattern 2 of 4 in this row)
        values: B=0.2, C=0.4
    D:M  =Model!$B$4   <- as written in D6  (pattern 3 of 4 in this row)  fmt 0.00
        values: D=0.3008880645, E=0.3008880645, F=0.3008880645, G=0.3008880645, H=0.3008880645, I=0.3008880645, J=0.3008880645, K=0.3008880645, L=0.3008880645, M=0.3008880645
    N:O  =B6   <- as written in N6  (pattern 4 of 4 in this row)  fmt 0.00
        values: N=0.2, O=0.4
[7] P="Source: Sedgh, Singh, and Hussain 2014, Pg 310, Table 4. Unintended pregnancies lead to the following outcomes in Africa: about 33% abortions, about 14% miscarriages, about 53% unplanned births (of which roughly 2/3rds are "mistimed" births and 1/3rd is an "unwanted" birth). We have not vetted the estimates of Sedgh, Singh, and Hussain 2014."
    A  =Model!A5   <- as written in A7
        values: A=Breakdown of unintended pregnancies:
[8] P="Source: Bearak et al, 2020 estimates that 37% of unintended pregnancies in sub-Saharan Africa end in abortion"
    A  =Model!A6   <- as written in A8  (pattern 1 of 2 in this row)
        values: A=% of unintended pregnancies that result …
    B  entered values: B=0.37  fmt 0%
    C:O  =B8   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.37, D=0.37, E=0.37, F=0.37, G=0.37, H=0.37, I=0.37, J=0.37, K=0.37, L=0.37, M=0.37, N=0.37, O=0.37
[9] P="Source: Sedgh, Singh, and Hussain, 2014, “Miscarriages are estimated to equal approximately the sum of 20 percent of live births and 10 percent of induced abortions. The miscarriages that represent 10 percent of all abortions and 20 percent of unplanned births are classified as unintended pregnancies.”"
    A  =Model!A7   <- as written in A9  (pattern 1 of 2 in this row)
        values: A=% of unintended pregnancies that result …
    B  entered values: B=0.14  fmt 0%
    C:O  =B9   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.14, D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14
[10] P="Source: Sedgh, Singh, and Hussain, 2014. These rates of unintended pregnancies are based on “nationally representative Demographic and Health Surveys conducted among women in 64 countries by Macro International, Reproductive Health Surveys conducted in six countries by the Centers for Disease Control, and similar surveys conducted in Brazil and Mexico. Most of these surveys asked women about the i…"
    A  =Model!A8   <- as written in A10  (pattern 1 of 3 in this row)
        values: A=% of unintended pregnancies that result …
    B  =1-B8-B9   <- as written in B10  (pattern 2 of 3 in this row)  fmt 0%
        values: B=0.49
    C:O  =B10   <- as written in C10  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.49, D=0.49, E=0.49, F=0.49, G=0.49, H=0.49, I=0.49, J=0.49, K=0.49, L=0.49, M=0.49, N=0.49, O=0.49
[11] P="Source: Sedgh, Singh, and Hussain 2014, Pg 310, Table 4. Unintended pregnancies lead to the following outcomes in Africa: about 33% abortions, about 14% miscarriages, about 53% unplanned births (of which roughly 2/3rds are "mistimed" births and 1/3rd is an "unwanted" birth). We have not vetted the estimates of Sedgh, Singh, and Hussain 2014."
    A  =Model!A9   <- as written in A11  (pattern 1 of 3 in this row)
        values: A=of those, % that are unwanted
    B  =1/3   <- as written in B11  (pattern 2 of 3 in this row)  fmt 0%
        values: B=0.3333333333
    C:O  =B11   <- as written in C11  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.3333333333, D=0.3333333333, E=0.3333333333, F=0.3333333333, G=0.3333333333, H=0.3333333333, I=0.3333333333, J=0.3333333333, K=0.3333333333, L=0.3333333333, M=0.3333333333, N=0.3333333333, O=0.3333333333
[12] P="Calculation"
    A  =Model!A10   <- as written in A12  (pattern 1 of 2 in this row)
        values: A=Number of abortions averted per year of …
    B:O  =B8*B6   <- as written in B12  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: B=0.074, C=0.148, D=0.1113285839, E=0.1113285839, F=0.1113285839, G=0.1113285839, H=0.1113285839, I=0.1113285839, J=0.1113285839, K=0.1113285839, L=0.1113285839, M=0.1113285839, N=0.074, O=0.148
[13] P="Calculation"
    A  =Model!A11   <- as written in A13  (pattern 1 of 2 in this row)
        values: A=Number of miscarriages averted per year …
    B:O  =B9*B6   <- as written in B13  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: B=0.028, C=0.056, D=0.04212432903, E=0.04212432903, F=0.04212432903, G=0.04212432903, H=0.04212432903, I=0.04212432903, J=0.04212432903, K=0.04212432903, L=0.04212432903, M=0.04212432903, N=0.028, O=0.056
[14] P="Calculation"
    A  =Model!A12   <- as written in A14  (pattern 1 of 2 in this row)
        values: A=Number of mistimed births averted per ye…
    B:O  =B6*B10*(1-B11)   <- as written in B14  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.06533333333, C=0.1306666667, D=0.09829010107, E=0.09829010107, F=0.09829010107, G=0.09829010107, H=0.09829010107, I=0.09829010107, J=0.09829010107, K=0.09829010107, L=0.09829010107, M=0.09829010107, N=0.06533333333, O=0.1306666667
[15] P="Calculation"
    A  =Model!A13   <- as written in A15  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…
    B:O  =B6*B10*B11   <- as written in B15  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.03266666667, C=0.06533333333, D=0.04914505053, E=0.04914505053, F=0.04914505053, G=0.04914505053, H=0.04914505053, I=0.04914505053, J=0.04914505053, K=0.04914505053, L=0.04914505053, M=0.04914505053, N=0.03266666667, O=0.06533333333
[16]
    A  =Model!A14   <- as written in A16  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B16   <- as written in C16  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[17]
    A  =Model!A15   <- as written in A17
        values: A=More resources for existing children due…
[18] P="Calculation. See above"
    A  =Model!A16   <- as written in A18  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…
    B:O  =B15   <- as written in B18  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.03266666667, C=0.06533333333, D=0.04914505053, E=0.04914505053, F=0.04914505053, G=0.04914505053, H=0.04914505053, I=0.04914505053, J=0.04914505053, K=0.04914505053, L=0.04914505053, M=0.04914505053, N=0.03266666667, O=0.06533333333
[19] P="See 'Benefits for existing children' sheet for the derivation of this figure"
    A  =Model!A17   <- as written in A19  (pattern 1 of 3 in this row)
        values: A=Effect of averting an unwanted birth on …
    B  ='Benefits for existing childrenf'!B7   <- as written in B19  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.534
    C:O  =B19   <- as written in C19  (pattern 3 of 3 in this row)  fmt 0.00
        values: C=0.534, D=0.534, E=0.534, F=0.534, G=0.534, H=0.534, I=0.534, J=0.534, K=0.534, L=0.534, M=0.534, N=0.534, O=0.534
[20] P="See "Income effects" sheet. We take a geometric mean of the estimate of returns to education for women and men."
    A  =Model!A18   <- as written in A20  (pattern 1 of 3 in this row)
        values: A=Effect of years of schooling on income
    B  =GEOMEAN('Income effects'!B29,'Income effects'!B30)   <- as written in B20  (pattern 2 of 3 in this row)  fmt 0.0%
        values: B=0.04824031141
    C:O  =B20   <- as written in C20  (pattern 3 of 3 in this row)  fmt 0.0%
        values: C=0.04824031141, D=0.04824031141, E=0.04824031141, F=0.04824031141, G=0.04824031141, H=0.04824031141, I=0.04824031141, J=0.04824031141, K=0.04824031141, L=0.04824031141, M=0.04824031141, N=0.04824031141, O=0.04824031141
[21] P="Calculation"
    A  =Model!A19   <- as written in A21  (pattern 1 of 6 in this row)
        values: A=Effect of averting an unwanted birth on …
    B  =B19*B20   <- as written in B21  (pattern 2 of 6 in this row)  fmt 0.0%
        values: B=0.02576032629
    C,G:M  =B21   <- as written in C21  (pattern 3 of 6 in this row)  fmt 0.0%
        values: C=0.02576032629, G=0.02576032629, H=0.02576032629, I=0.02576032629, J=0.02576032629, K=0.02576032629, L=0.02576032629, M=0.02576032629
    D:E  =Model!C127   <- as written in D21  (pattern 4 of 6 in this row)  fmt 0.0%
        values: D=0.009760326292, E=0.04176032629
    F  =C21   <- as written in F21  (pattern 5 of 6 in this row)  fmt 0.0%
        values: F=0.02576032629
    N:O  =D21   <- as written in N21  (pattern 6 of 6 in this row)  fmt 0.0%
        values: N=0.009760326292, O=0.04176032629
[22] P="GiveWell guesstimate. Our best guess is that individuals work for ~40 years"
    A  =Model!A20   <- as written in A22  (pattern 1 of 3 in this row)
        values: A=Duration of benefit
    B  =40   <- as written in B22  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: B=40
    C:O  =B22   <- as written in C22  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: C=40, D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40, M=40, N=40, O=40
[23] P="GiveWell guesstimate. Our best guess is that child begins working full-time around 13 years after averted birth on average. This is based on adding 5 to the 8 years estimate from the deworming CEA since children could be under 5 in this setting."
    A  =Model!A21   <- as written in A23  (pattern 1 of 2 in this row)
        values: A=Average number of years between interven…
    B  entered values: B=13  fmt #,##0.00
    C:O  =B23   <- as written in C23  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=13, D=13, E=13, F=13, G=13, H=13, I=13, J=13, K=13, L=13, M=13, N=13, O=13
[24] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A22   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=Discount rate
    B  entered values: B=0.04  fmt #,##0.00
    C:O  =B24   <- as written in C24  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04
[25] P="Calculation"
    A  =Model!A23   <- as written in A25  (pattern 1 of 3 in this row)
        values: A=Benefit on one year's income (discounted…
    B:C  =(B20*B19)/(1+B24)^B23   <- as written in B25  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: B=0.01547098442, C=0.01547098442
    D:O  =(D21)/(1+D24)^D23   <- as written in D25  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.005861799043, E=0.0250801698, F=0.01547098442, G=0.01547098442, H=0.01547098442, I=0.01547098442, J=0.01547098442, K=0.01547098442, L=0.01547098442, M=0.01547098442, N=0.005861799043, O=0.0250801698
[26] P="Calculation"
    A  =Model!A24   <- as written in A26  (pattern 1 of 2 in this row)
        values: A=Present value of income per affected chi…
    B:O  =pv(B24,B22,-B25,,1)   <- as written in B26  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=0.3184622443, C=0.3184622443, D=0.1206621135, E=0.516262375, F=0.3184622443, G=0.3184622443, H=0.3184622443, I=0.3184622443, J=0.3184622443, K=0.3184622443, L=0.3184622443, M=0.3184622443, N=0.1206621135, O=0.516262375
[27] P="Source: Based on our Deworming CEA"
    A  =Model!A25   <- as written in A27  (pattern 1 of 2 in this row)
        values: A=Multiplier for resource sharing within h…
    B  entered values: B=2  fmt #,##0.00
    C:O  =B27   <- as written in C27  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2, O=2
[28] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A26   <- as written in A28  (pattern 1 of 3 in this row)
        values: A=Value assigned to increasing ln(consumpt…
    B  =1/ln(2)   <- as written in B28  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C:O  =B28   <- as written in C28  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041
[29] P="Source: World Bank. ( 1 ) United Nations Population Division. World Population Prospects: 2022 Revision; ( 2 ) Statistical databases and publications from national statistical offices; ( 3 ) Eurostat: Demographic Statistics."
    A  =Model!A27   <- as written in A29  (pattern 1 of 2 in this row)
        values: A=Total fertility rate in low-income count…
    B  entered values: B=4.550631304  fmt #,##0.00
    C:O  =B29   <- as written in C29  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=4.550631304, D=4.550631304, E=4.550631304, F=4.550631304, G=4.550631304, H=4.550631304, I=4.550631304, J=4.550631304, K=4.550631304, L=4.550631304, M=4.550631304, N=4.550631304, O=4.550631304
[30] P="Source: IHME GBD 2021"
    A  =Model!A28   <- as written in A30  (pattern 1 of 3 in this row)
        values: A=Annual under-20 mortality rate in low-in…
    B  =(1-(20*(499/100000)))   <- as written in B30  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: B=0.9002
    C:O  =B30   <- as written in C30  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: C=0.9002, D=0.9002, E=0.9002, F=0.9002, G=0.9002, H=0.9002, I=0.9002, J=0.9002, K=0.9002, L=0.9002, M=0.9002, N=0.9002, O=0.9002
[31] P="Calculation. Estimate based on total fertility rate in low-income countries, subtracting averted unwanted births (refer to "Pregnancies averted" sheet) and children who pass away before the age of 20 (using estimate of annual mortality rate under 20 in low SDI from IHME)"
    A  =Model!A30   <- as written in A31  (pattern 1 of 3 in this row)
        values: A=Number of children surviving to adulthoo…
    B  =(B29-'Pregnancies averted'!$C$24)*B30   <- as written in B31  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: B=3.380955821
    C:O  =B31   <- as written in C31  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: C=3.380955821, D=3.380955821, E=3.380955821, F=3.380955821, G=3.380955821, H=3.380955821, I=3.380955821, J=3.380955821, K=3.380955821, L=3.380955821, M=3.380955821, N=3.380955821, O=3.380955821
[32] P="GiveWell guesstimate. Intended to capture children having greater consumption due to more resources and the limited evidence of contraception resulting in better physical/cognitive development for children (Maggio, Karra, and Canning, 2023)"
    A  =Model!A31   <- as written in A32
        values: A=Additional benefits for existing childre…
    B:O  entered values: B=0.25, C=0.25, D=0.25, E=0.25, F=0.25, G=0.25, H=0.25, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25  fmt 0%
[33] P="Calculation"
    A  =Model!A32   <- as written in A33  (pattern 1 of 2 in this row)
        values: A=Units of value from more resources for e…
    B:O  =B18*B31*B26*B27*B28*(1+B32)   <- as written in B33  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.1268576949, C=0.2537153899, D=0.07231106497, E=0.309388598, F=0.1908498315, G=0.1908498315, H=0.1908498315, I=0.1908498315, J=0.1908498315, K=0.1908498315, L=0.1908498315, M=0.1908498315, N=0.04806509363, O=0.4113005925
[34]
    A  =Model!A33   <- as written in A34  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B34   <- as written in C34  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[35]
    A  =Model!A34   <- as written in A35
        values: A=Increases in household income through in…
[36] P="See "Income effects" tab"
    A  =Model!A35   <- as written in A36  (pattern 1 of 6 in this row)
        values: A=Percentage annual increase in income per…
    B  ='Income effects'!B6   <- as written in B36  (pattern 2 of 6 in this row)  fmt 0.0%
        values: B=0.001677507064
    C:E,I:M  =B36   <- as written in C36  (pattern 3 of 6 in this row)  fmt 0.0%
        values: C=0.001677507064, D=0.001677507064, E=0.001677507064, I=0.001677507064, J=0.001677507064, K=0.001677507064, L=0.001677507064, M=0.001677507064
    F:G  =Model!C128   <- as written in F36  (pattern 4 of 6 in this row)  fmt 0.0%
        values: F=0.0001, G=0.007
    H  =E36   <- as written in H36  (pattern 5 of 6 in this row)  fmt 0.0%
        values: H=0.001677507064
    N:O  =F36   <- as written in N36  (pattern 6 of 6 in this row)  fmt 0.0%
        values: N=0.0001, O=0.007
[37] P="GiveWell guesstimate. We assume there are two main income-earners per household and each account for roughly half of household income."
    A  =Model!A36   <- as written in A37  (pattern 1 of 2 in this row)
        values: A=Share of household income from user of c…
    B  entered values: B=0.5  fmt 0%
    C:O  =B37   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5
[38] P="Calculation. Subtracting projected lifetime unintended pregnancies averted from counterfactual household size."
    A  =Model!A37   <- as written in A38  (pattern 1 of 3 in this row)
        values: A=Household size with contraception
    B  ='Household size'!B20-'Pregnancies averted'!C24   <- as written in B38  (pattern 2 of 3 in this row)  fmt 0.0
        values: B=3.855151657
    C:O  =B38   <- as written in C38  (pattern 3 of 3 in this row)  fmt 0.0
        values: C=3.855151657, D=3.855151657, E=3.855151657, F=3.855151657, G=3.855151657, H=3.855151657, I=3.855151657, J=3.855151657, K=3.855151657, L=3.855151657, M=3.855151657, N=3.855151657, O=3.855151657
[39] P="GiveWell guesstimate. We guess that the duration of benefits lasts 15 years. This estimate likely depends on the age profile of workers. Younger users who receive more education due to modern contraception might receive lifelong economic benefits. In contrast, older users may only receive temporary benefits because they have fewer years left in their career and are less likely to be making long-te…"
    A  =Model!A38   <- as written in A39  (pattern 1 of 5 in this row)
        values: A=Duration of benefits
    B  entered values: B=15
    C:G  =B39   <- as written in C39  (pattern 2 of 5 in this row)
        values: C=15, D=15, E=15, F=15, G=15
    H:I  =Model!C129   <- as written in H39  (pattern 3 of 5 in this row)
        values: H=10, I=20
    J:M  =$B$39   <- as written in J39  (pattern 4 of 5 in this row)
        values: J=15, K=15, L=15, M=15
    N:O  =H39   <- as written in N39  (pattern 5 of 5 in this row)
        values: N=10, O=20
[40] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A39   <- as written in A40  (pattern 1 of 2 in this row)
        values: A=Units of value per increase in ln(consum…
    B  entered values: B=1.44
    C:O  =B40   <- as written in C40  (pattern 2 of 2 in this row)
        values: C=1.44, D=1.44, E=1.44, F=1.44, G=1.44, H=1.44, I=1.44, J=1.44, K=1.44, L=1.44, M=1.44, N=1.44, O=1.44
[41] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A40   <- as written in A41  (pattern 1 of 2 in this row)
        values: A=Discount rate
    B  entered values: B=0.04  fmt 0%
    C:O  =B41   <- as written in C41  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04
[42] P="Calculation"
    A  =Model!A41   <- as written in A42  (pattern 1 of 2 in this row)
        values: A=Units of value from increases in income …
    B:O  =pv(B41,B39,-ln(1+B36)*B37*B38*B40)   <- as written in B42  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.05172685967, C=0.05172685967, D=0.05172685967, E=0.05172685967, F=0.003085986724, G=0.215277277, H=0.03773489369, I=0.06322723579, J=0.05172685967, K=0.05172685967, L=0.05172685967, M=0.05172685967, N=0.002251236238, O=0.2631396384
[43]
    A  =Model!A42   <- as written in A43  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B43   <- as written in C43  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[44]
    A  =Model!A43   <- as written in A44
        values: A=Reduction in maternal mortality due to f…
[45] P="See 'Heterogeneity across locations' sheet. Source: IHME GBD 2021 and UN IGME 2022. Note that this is maternal deaths from "any cause related to or aggravated by pregnancy or its management (excluding accidental or incidental causes) during pregnancy and childbirth or within 42 days of termination of pregnancy". We cannot apply this directly to the number of live births averted because this ratio …"
    A  =Model!A47   <- as written in A45  (pattern 1 of 3 in this row)
        values: A=Maternal mortality ratio (Ratio of mater…
    B  ='Heterogeneity across locations'!B5   <- as written in B45  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: B=0.00347745
    C:O  =B45   <- as written in C45  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: C=0.00347745, D=0.00347745, E=0.00347745, F=0.00347745, G=0.00347745, H=0.00347745, I=0.00347745, J=0.00347745, K=0.00347745, L=0.00347745, M=0.00347745, N=0.00347745, O=0.00347745
[46] P="See "Maternal mortality calculations" sheet"
    A  =Model!A48   <- as written in A46  (pattern 1 of 3 in this row)
        values: A=Maternal deaths per birth
    B  ='Maternal mortality calculations'!B38   <- as written in B46  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: B=0.0030949305
    C:O  =B46   <- as written in C46  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: C=0.0030949305, D=0.0030949305, E=0.0030949305, F=0.0030949305, G=0.0030949305, H=0.0030949305, I=0.0030949305, J=0.0030949305, K=0.0030949305, L=0.0030949305, M=0.0030949305, N=0.0030949305, O=0.0030949305
[47] P="See "Maternal mortality calculations" sheet"
    A  =Model!A49   <- as written in A47  (pattern 1 of 3 in this row)
        values: A=Maternal deaths per abortion
    B  ='Maternal mortality calculations'!B28   <- as written in B47  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: B=0.001139507676
    C:O  =B47   <- as written in C47  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: C=0.001139507676, D=0.001139507676, E=0.001139507676, F=0.001139507676, G=0.001139507676, H=0.001139507676, I=0.001139507676, J=0.001139507676, K=0.001139507676, L=0.001139507676, M=0.001139507676, N=0.001139507676, O=0.001139507676
[48] P="See "Maternal mortality calculations" sheet"
    A  =Model!A50   <- as written in A48  (pattern 1 of 3 in this row)
        values: A=Maternal deaths per miscarriage
    B  ='Maternal mortality calculations'!B33   <- as written in B48  (pattern 2 of 3 in this row)  fmt 0.0000
        values: B=0.000704058291
    C:O  =B48   <- as written in C48  (pattern 3 of 3 in this row)  fmt 0.0000
        values: C=0.000704058291, D=0.000704058291, E=0.000704058291, F=0.000704058291, G=0.000704058291, H=0.000704058291, I=0.000704058291, J=0.000704058291, K=0.000704058291, L=0.000704058291, M=0.000704058291, N=0.000704058291, O=0.000704058291
[49] P="Calculation"
    A  =Model!A51   <- as written in A49  (pattern 1 of 2 in this row)
        values: A=Maternal deaths averted per year of mode…
    B:O  =B15*B46+B47*B12+B48*B13   <- as written in B49  (pattern 2 of 2 in this row)  fmt 0.0000
        values: B=0.0002051382632, C=0.0004102765264, D=0.0003086182748, E=0.0003086182748, F=0.0003086182748, G=0.0003086182748, H=0.0003086182748, I=0.0003086182748, J=0.0003086182748, K=0.0003086182748, L=0.0003086182748, M=0.0003086182748, N=0.0002051382632, O=0.0004102765264
[50] P="Source: GiveWell's Facility-based MNH BOTEC"
    A  =Model!A52   <- as written in A50  (pattern 1 of 2 in this row)
        values: A=Units of value per maternal death averte…
    B  entered values: B=125
    C:O  =B50   <- as written in C50  (pattern 2 of 2 in this row)
        values: C=125, D=125, E=125, F=125, G=125, H=125, I=125, J=125, K=125, L=125, M=125, N=125, O=125
[51] P="Calculation"
    A  =Model!A53   <- as written in A51  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value from less maternal mortal…
    B:O  =B50*B49   <- as written in B51  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.0256422829, C=0.0512845658, D=0.03857728435, E=0.03857728435, F=0.03857728435, G=0.03857728435, H=0.03857728435, I=0.03857728435, J=0.03857728435, K=0.03857728435, L=0.03857728435, M=0.03857728435, N=0.0256422829, O=0.0512845658
[52]
    A  =Model!A54   <- as written in A52  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B52   <- as written in C52  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[53]
    A  =Model!A55   <- as written in A53
        values: A=Reduction in maternal mortality due to f…
[54] P="Calculation. See above"
    A  =Model!A56   <- as written in A54  (pattern 1 of 2 in this row)
        values: A=Number of mistimed births averted per ye…
    B:O  =B14   <- as written in B54  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: B=0.06533333333, C=0.1306666667, D=0.09829010107, E=0.09829010107, F=0.09829010107, G=0.09829010107, H=0.09829010107, I=0.09829010107, J=0.09829010107, K=0.09829010107, L=0.09829010107, M=0.09829010107, N=0.06533333333, O=0.1306666667
[55] P="See "Maternal mortality calculations" sheet"
    A  =Model!A57   <- as written in A55  (pattern 1 of 2 in this row)
        values: A=Maternal deaths per birth
    B:O  =B46   <- as written in B55  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: B=0.0030949305, C=0.0030949305, D=0.0030949305, E=0.0030949305, F=0.0030949305, G=0.0030949305, H=0.0030949305, I=0.0030949305, J=0.0030949305, K=0.0030949305, L=0.0030949305, M=0.0030949305, N=0.0030949305, O=0.0030949305
[56] P="See "Mortality benefits from improved spacing""
    A  =Model!A58   <- as written in A56  (pattern 1 of 3 in this row)
        values: A=Reduction in maternal mortality due to i…
    B  ='Mortality benefits due to impro'!B43   <- as written in B56  (pattern 2 of 3 in this row)  fmt 0%
        values: B=0.2699351842
    C:O  =B56   <- as written in C56  (pattern 3 of 3 in this row)  fmt 0%
        values: C=0.2699351842, D=0.2699351842, E=0.2699351842, F=0.2699351842, G=0.2699351842, H=0.2699351842, I=0.2699351842, J=0.2699351842, K=0.2699351842, L=0.2699351842, M=0.2699351842, N=0.2699351842, O=0.2699351842
[57] P="Calculation"
    A  =Model!A59   <- as written in A57  (pattern 1 of 2 in this row)
        values: A=Maternal deaths averted per year of mode…
    B:O  =B56*B14*B55   <- as written in B57  (pattern 2 of 2 in this row)  fmt 0.00000
        values: B=5.458146812e-05, C=0.0001091629362, D=8.21145615e-05, E=8.21145615e-05, F=8.21145615e-05, G=8.21145615e-05, H=8.21145615e-05, I=8.21145615e-05, J=8.21145615e-05, K=8.21145615e-05, L=8.21145615e-05, M=8.21145615e-05, N=5.458146812e-05, O=0.0001091629362
[58] P="Source: GiveWell's Facility-based MNH BOTEC"
    A  =Model!A60   <- as written in A58  (pattern 1 of 2 in this row)
        values: A=Units of value per maternal death averte…
    B  entered values: B=125
    C:O  =B58   <- as written in C58  (pattern 2 of 2 in this row)
        values: C=125, D=125, E=125, F=125, G=125, H=125, I=125, J=125, K=125, L=125, M=125, N=125, O=125
[59] P="Calculation. Note: in general, we are not discounting for the time between a potential mistimed birth and the later intended birth. That's because we do not think it would make a large difference. We would only be discounting for temporal uncertainty (1.4% discount rate) and the gap between these potential births is likely <10 years."
    A  =Model!A61   <- as written in A59  (pattern 1 of 3 in this row)
        values: A=Units of value from less maternal mortal…
    B  =B58*B57   <- as written in B59  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.006822683515
    C:O  =B59   <- as written in C59  (pattern 3 of 3 in this row)  fmt 0.00
        values: C=0.006822683515, D=0.006822683515, E=0.006822683515, F=0.006822683515, G=0.006822683515, H=0.006822683515, I=0.006822683515, J=0.006822683515, K=0.006822683515, L=0.006822683515, M=0.006822683515, N=0.006822683515, O=0.006822683515
[60]
    A  =Model!A62   <- as written in A60  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B60   <- as written in C60  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[61]
    A  =Model!A63   <- as written in A61
        values: A=Reduction in maternal morbidity due to f…
[62] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A64   <- as written in A62  (pattern 1 of 2 in this row)
        values: A=Units of value per DALY
    B  entered values: B=2.3
    C:O  =B62   <- as written in C62  (pattern 2 of 2 in this row)
        values: C=2.3, D=2.3, E=2.3, F=2.3, G=2.3, H=2.3, I=2.3, J=2.3, K=2.3, L=2.3, M=2.3, N=2.3, O=2.3
[63] P="Calculation. See above."
    A  =Model!A65   <- as written in A63  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…
    B:O  =B15   <- as written in B63  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.03266666667, C=0.06533333333, D=0.04914505053, E=0.04914505053, F=0.04914505053, G=0.04914505053, H=0.04914505053, I=0.04914505053, J=0.04914505053, K=0.04914505053, L=0.04914505053, M=0.04914505053, N=0.03266666667, O=0.06533333333
[64] P="GiveWell guesstimate. We based this on our Maternal Health Initiatives CEA which estimated the DALYs lost based on the prevalence and duration of common health conditions brought about by pregnancy. Also evidence that maternal morbidity being associated with high fertility rates - bone density loss, tooth loss, etc. See Conde-Agudelo et al. 2006 and Conde-Agudelo et al. 2012."
    A  =Model!A66   <- as written in A64  (pattern 1 of 3 in this row)
        values: A=DALY loss from unwanted births
    B  ='Maternal morbidity'!B10   <- as written in B64  (pattern 2 of 3 in this row)  fmt 0.00
        values: B=0.1055095911
    C:O  =B64   <- as written in C64  (pattern 3 of 3 in this row)  fmt 0.00
        values: C=0.1055095911, D=0.1055095911, E=0.1055095911, F=0.1055095911, G=0.1055095911, H=0.1055095911, I=0.1055095911, J=0.1055095911, K=0.1055095911, L=0.1055095911, M=0.1055095911, N=0.1055095911, O=0.1055095911
[65] P="Calculation"
    A  =Model!A67   <- as written in A65  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…
    B:O  =B64*B15*B62   <- as written in B65  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=0.007927287275, C=0.01585457455, D=0.01192613062, E=0.01192613062, F=0.01192613062, G=0.01192613062, H=0.01192613062, I=0.01192613062, J=0.01192613062, K=0.01192613062, L=0.01192613062, M=0.01192613062, N=0.007927287275, O=0.01585457455
[66] P="Calculation. See above."
    A  =Model!A68   <- as written in A66  (pattern 1 of 2 in this row)
        values: A=Number of mistimed births averted per ye…
    B:O  =B14   <- as written in B66  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: B=0.06533333333, C=0.1306666667, D=0.09829010107, E=0.09829010107, F=0.09829010107, G=0.09829010107, H=0.09829010107, I=0.09829010107, J=0.09829010107, K=0.09829010107, L=0.09829010107, M=0.09829010107, N=0.06533333333, O=0.1306666667
[67] P="GiveWell guesstimate. This is based on maternal morbidity being associated with short interpregnancy intervals - anemia, bone density loss, tooth loss, etc. See Conde-Agudelo et al. 2006 and Conde-Agudelo et al. 2012."
    A  =Model!A69   <- as written in A67  (pattern 1 of 2 in this row)
        values: A=DALY loss from mistimed births
    B:O  =B64*(0.3*0.75)   <- as written in B67  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=0.02373965799, C=0.02373965799, D=0.02373965799, E=0.02373965799, F=0.02373965799, G=0.02373965799, H=0.02373965799, I=0.02373965799, J=0.02373965799, K=0.02373965799, L=0.02373965799, M=0.02373965799, N=0.02373965799, O=0.02373965799
[68] P="Calculation"
    A  =Model!A70   <- as written in A68  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…
    B:O  =B14*B67*B62   <- as written in B68  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.003567279274, C=0.007134558547, D=0.005366758781, E=0.005366758781, F=0.005366758781, G=0.005366758781, H=0.005366758781, I=0.005366758781, J=0.005366758781, K=0.005366758781, L=0.005366758781, M=0.005366758781, N=0.003567279274, O=0.007134558547
[69] P="Calculation. See above."
    A  =Model!A71   <- as written in A69  (pattern 1 of 2 in this row)
        values: A=Number of abortions averted per year of …
    B:O  =B12   <- as written in B69  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=0.074, C=0.148, D=0.1113285839, E=0.1113285839, F=0.1113285839, G=0.1113285839, H=0.1113285839, I=0.1113285839, J=0.1113285839, K=0.1113285839, L=0.1113285839, M=0.1113285839, N=0.074, O=0.148
[70] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A72   <- as written in A70  (pattern 1 of 3 in this row)
        values: A=DALY loss per abortion
    B  =0.121*0.45   <- as written in B70  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: B=0.05445
    C:O  =B70   <- as written in C70  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: C=0.05445, D=0.05445, E=0.05445, F=0.05445, G=0.05445, H=0.05445, I=0.05445, J=0.05445, K=0.05445, L=0.05445, M=0.05445, N=0.05445, O=0.05445
[71] P="Calculation"
    A  =Model!A73   <- as written in A71  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…
    B:O  =B12*B70*B62   <- as written in B71  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.00926739, C=0.01853478, D=0.0139422352, E=0.0139422352, F=0.0139422352, G=0.0139422352, H=0.0139422352, I=0.0139422352, J=0.0139422352, K=0.0139422352, L=0.0139422352, M=0.0139422352, N=0.00926739, O=0.01853478
[72] P="Calculation. See above."
    A  =Model!A74   <- as written in A72  (pattern 1 of 2 in this row)
        values: A=Number of miscarriages averted per year …
    B:O  =B13   <- as written in B72  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=0.028, C=0.056, D=0.04212432903, E=0.04212432903, F=0.04212432903, G=0.04212432903, H=0.04212432903, I=0.04212432903, J=0.04212432903, K=0.04212432903, L=0.04212432903, M=0.04212432903, N=0.028, O=0.056
[73] P="GiveWell guesstimate. We assume the burden of miscarriage (also known as ‘spontaneous abortion’) is low. For instance, a WHO paper reports that “Spontaneous abortions seldom have severe complications and are rarely fatal. No attempt has been made to quantify the burden of disability and deaths due to spontaneous abortion for the GBD 2000" (source). Any increase in risk of maternal mortality from m…"
    A  =Model!A75   <- as written in A73  (pattern 1 of 2 in this row)
        values: A=DALY loss per miscarriage
    B:O  =B70*0.667   <- as written in B73  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=0.03631815, C=0.03631815, D=0.03631815, E=0.03631815, F=0.03631815, G=0.03631815, H=0.03631815, I=0.03631815, J=0.03631815, K=0.03631815, L=0.03631815, M=0.03631815, N=0.03631815, O=0.03631815
[74] P="Calculation"
    A  =Model!A76   <- as written in A74  (pattern 1 of 2 in this row)
        values: A=Units of value from lower maternal morbi…
    B:O  =B13*B73*B62   <- as written in B74  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.00233888886, C=0.00467777772, D=0.003518718711, E=0.003518718711, F=0.003518718711, G=0.003518718711, H=0.003518718711, I=0.003518718711, J=0.003518718711, K=0.003518718711, L=0.003518718711, M=0.003518718711, N=0.00233888886, O=0.00467777772
[75] P="GiveWell guesstimate. Includes severe maternal "near miss" mortalities and disability associated with being pregnant."
    A  =Model!A77   <- as written in A75  (pattern 1 of 2 in this row)
        values: A=Additional morbidity benefits
    B  entered values: B=0.3  fmt 0%
    C:O  =B75   <- as written in C75  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3
[76] P="Calculation"
    A  =Model!A78   <- as written in A76  (pattern 1 of 2 in this row)
        values: A=Units of value from lower morbidity due …
    B:O  =(B71+B74+B68+B65)*(1+B75)   <- as written in B76  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.03003109903, C=0.06006219806, D=0.04517999631, E=0.04517999631, F=0.04517999631, G=0.04517999631, H=0.04517999631, I=0.04517999631, J=0.04517999631, K=0.04517999631, L=0.04517999631, M=0.04517999631, N=0.03003109903, O=0.06006219806
[77]
    A  =Model!A79   <- as written in A77  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B77   <- as written in C77  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[78]
    A  =Model!A80   <- as written in A78
        values: A=Reduction in child mortality due to fewe…
[79] P="Calculation. See above."
    A  =Model!A81   <- as written in A79  (pattern 1 of 2 in this row)
        values: A=Number of mistimed births averted per ye…
    B:O  =B14   <- as written in B79  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.06533333333, C=0.1306666667, D=0.09829010107, E=0.09829010107, F=0.09829010107, G=0.09829010107, H=0.09829010107, I=0.09829010107, J=0.09829010107, K=0.09829010107, L=0.09829010107, M=0.09829010107, N=0.06533333333, O=0.1306666667
[80] P="See "Heterogeneity across locations" sheet. Source: IHME GBD 2021 and UN IGME 2022"
    A  =Model!A82   <- as written in A80  (pattern 1 of 3 in this row)
        values: A=Infant mortality rate
    B  ='Heterogeneity across locations'!B8   <- as written in B80  (pattern 2 of 3 in this row)  fmt 0.0%
        values: B=0.04714965242
    C:O  =B80   <- as written in C80  (pattern 3 of 3 in this row)  fmt 0.0%
        values: C=0.04714965242, D=0.04714965242, E=0.04714965242, F=0.04714965242, G=0.04714965242, H=0.04714965242, I=0.04714965242, J=0.04714965242, K=0.04714965242, L=0.04714965242, M=0.04714965242, N=0.04714965242, O=0.04714965242
[81] P="See "Mortality benefits from improved spacing" sheet"
    A:B  =Model!A83   <- as written in A81  (pattern 1 of 2 in this row)
        values: A=Reduction in infant mortality due to imp…, B=0.1138664309
    C:O  =B81   <- as written in C81  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1138664309, D=0.1138664309, E=0.1138664309, F=0.1138664309, G=0.1138664309, H=0.1138664309, I=0.1138664309, J=0.1138664309, K=0.1138664309, L=0.1138664309, M=0.1138664309, N=0.1138664309, O=0.1138664309
[82] P="Calculation"
    A  =Model!A84   <- as written in A82  (pattern 1 of 2 in this row)
        values: A=Infant deaths averted due to fewer misti…
    B:O  =B80*B81*B79   <- as written in B82  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.0003507591592, C=0.0007015183185, D=0.0005276962226, E=0.0005276962226, F=0.0005276962226, G=0.0005276962226, H=0.0005276962226, I=0.0005276962226, J=0.0005276962226, K=0.0005276962226, L=0.0005276962226, M=0.0005276962226, N=0.0003507591592, O=0.0007015183185
[83] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A85   <- as written in A83  (pattern 1 of 2 in this row)
        values: A=Units of value per infant death
    B  entered values: B=84  fmt 0
    C:O  =B83   <- as written in C83  (pattern 2 of 2 in this row)  fmt 0
        values: C=84, D=84, E=84, F=84, G=84, H=84, I=84, J=84, K=84, L=84, M=84, N=84, O=84
[84] P="See "Heterogeneity across locations" sheet. Source: IHME GBD 2021 and UN IGME 2022"
    A  =Model!A86   <- as written in A84  (pattern 1 of 3 in this row)
        values: A=Under-5 mortality rate
    B  ='Heterogeneity across locations'!B11   <- as written in B84  (pattern 2 of 3 in this row)  fmt 0.0%
        values: B=0.06930822761
    C:O  =B84   <- as written in C84  (pattern 3 of 3 in this row)  fmt 0.0%
        values: C=0.06930822761, D=0.06930822761, E=0.06930822761, F=0.06930822761, G=0.06930822761, H=0.06930822761, I=0.06930822761, J=0.06930822761, K=0.06930822761, L=0.06930822761, M=0.06930822761, N=0.06930822761, O=0.06930822761
[85] P="See "Mortality benefits from improved spacing" sheet"
    A:B  =Model!A87   <- as written in A85  (pattern 1 of 5 in this row)
        values: A=Reduction in under-5 mortality due to im…, B=0.1128099174
    C:I,M  =B85   <- as written in C85  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1128099174, D=0.1128099174, E=0.1128099174, F=0.1128099174, G=0.1128099174, H=0.1128099174, I=0.1128099174, M=0.1128099174
    J:K  =Model!C130   <- as written in J85  (pattern 3 of 5 in this row)  fmt 0%
        values: J=0.01280991736, K=0.2128099174
    L  =I85   <- as written in L85  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.1128099174
    N:O  =J85   <- as written in N85  (pattern 5 of 5 in this row)  fmt 0%
        values: N=0.01280991736, O=0.2128099174
[86] P="Calculation. Note that we subtract out the neonatal deaths from the under-5 deaths averted to avoid double-counting."
    A  =Model!A88   <- as written in A86  (pattern 1 of 2 in this row)
        values: A=Under-5 deaths averted due to fewer mist…
    B:O  =B85*B84*B79-B82   <- as written in B86  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.0001600596621, C=0.0003201193242, D=0.0002408002097, E=0.0002408002097, F=0.0002408002097, G=0.0002408002097, H=0.0002408002097, I=0.0002408002097, J=-0.00044043106, K=0.0009220314793, L=0.0002408002097, M=0.0002408002097, N=-0.0002927540916, O=0.001225746832
[87] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A89   <- as written in A87  (pattern 1 of 2 in this row)
        values: A=Units of value per under-5 death
    B  entered values: B=116  fmt #,##0
    C:O  =B87   <- as written in C87  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=116, D=116, E=116, F=116, G=116, H=116, I=116, J=116, K=116, L=116, M=116, N=116, O=116
[88] P="GiveWell guesstimate. We intended this to be consistent with long-term income increase benefits from our top charities. We calculate that for seasonal malaria chemoprevention 16% of benefits come from long-term income increases, for New Incentives 21%, and Vitamin A supplementation 20%."
    A  =Model!A90   <- as written in A88  (pattern 1 of 2 in this row)
        values: A=Additional benefits from long-term incom…
    B  entered values: B=0.2  fmt 0%
    C:O  =B88   <- as written in C88  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2
[89] P="Calculation."
    A  =Model!A91   <- as written in A89  (pattern 1 of 2 in this row)
        values: A=Units of value from fewer child deaths d…
    B:O  =(1+B88)*(B82*B83+B86*B87)   <- as written in B89  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.05763682822, C=0.1152736564, D=0.08671116843, E=0.08671116843, F=0.08671116843, G=0.08671116843, H=0.08671116843, I=0.08671116843, J=-0.008116224309, K=0.1815385612, L=0.08671116843, M=0.08671116843, N=-0.005394846301, O=0.2413370055
[90]
    A  =Model!A92   <- as written in A90  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B90   <- as written in C90  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[91]
    A  =Model!A93   <- as written in A91
        values: A=Reduction in child morbidity due to fewe…
[92] P="GiveWell guesstimate. We intended this to be consistent with development benefits from our top charities. Seasonal malaria chemoprevention applies a 9% adjustment for child morbidity, New Incentives applies a 6% adjustment, and Vitamin A supplementation applies a 6% adjustment for morbidity."
    A  =Model!A94   <- as written in A92  (pattern 1 of 2 in this row)
        values: A=Additional benefit from reduced child mo…
    B  entered values: B=0.07  fmt 0%
    C:O  =B92   <- as written in C92  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07, M=0.07, N=0.07, O=0.07
[93] P="Calculation"
    A  =Model!A95   <- as written in A93  (pattern 1 of 2 in this row)
        values: A=Units of value from lower child morbidit…
    B:O  =B89*(B92)   <- as written in B93  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.004034577975, C=0.00806915595, D=0.00606978179, E=0.00606978179, F=0.00606978179, G=0.00606978179, H=0.00606978179, I=0.00606978179, J=-0.0005681357016, K=0.01270769928, L=0.00606978179, M=0.00606978179, N=-0.0003776392411, O=0.01689359038
[94]
    A  =Model!A96   <- as written in A94  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B94   <- as written in C94  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[95]
    A  =Model!A97   <- as written in A95
        values: A=Reduction in healthcare spending due to …
[96] P="Calculation"
    A  =Model!A98   <- as written in A96  (pattern 1 of 2 in this row)
        values: A=Units of value from improved woman and c…
    B:O  =sum(B51,B59,B76,B89,B93)   <- as written in B96  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=0.1241674716, C=0.2415122598, D=0.1833609144, E=0.1833609144, F=0.1833609144, G=0.1833609144, H=0.1833609144, I=0.1833609144, J=0.08189560417, K=0.2848262246, L=0.1833609144, M=0.1833609144, N=0.0567235799, O=0.3764000432
[97] P="GiveWell guesstimate. We're setting this to be consistent with medical costs averted from our top charities (see our figure for seasonal malaria chemoprevention)."
    A  =Model!A99   <- as written in A97  (pattern 1 of 2 in this row)
        values: A=Additional benefit from medical costs av…
    B  entered values: B=0.2  fmt 0%
    C:O  =B97   <- as written in C97  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2
[98] P="Calculation"
    A  =Model!A100   <- as written in A98  (pattern 1 of 2 in this row)
        values: A=Units of value from medical costs averte…
    B:O  =B96*B97   <- as written in B98  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.02483349433, C=0.04830245195, D=0.03667218288, E=0.03667218288, F=0.03667218288, G=0.03667218288, H=0.03667218288, I=0.03667218288, J=0.01637912083, K=0.05696524493, L=0.03667218288, M=0.03667218288, N=0.01134471598, O=0.07528000865
[99]
    A  =Model!A101   <- as written in A99  (pattern 1 of 2 in this row)
        values: A=
    C:O  =B99   <- as written in C99  (pattern 2 of 2 in this row)
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
    B  EMPTY (no value, no formula)
[100]
    A  =Model!A102   <- as written in A100
        values: A=Improvements in subjective well-being no…
[101] P="GiveWell guesstimate. This is the average of DALY burden of mild and moderate anxiety from our 'Comparisons to other outcomes' sheet"
    A:B  =Model!A103   <- as written in A101  (pattern 1 of 4 in this row)
        values: A=DALY improvement per year of modern cont…, B=0.1
    C:K  =B101   <- as written in C101  (pattern 2 of 4 in this row)  fmt 0.00
        values: C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1
    L:M  =Model!C131   <- as written in L101  (pattern 3 of 4 in this row)  fmt 0.00
        values: L=0.05, M=0.15
    N:O  =L101   <- as written in N101  (pattern 4 of 4 in this row)  fmt 0.00
        values: N=0.05, O=0.15
[102] P="Source: GiveWell's moral weights and discount rate"
    A  =Model!A104   <- as written in A102  (pattern 1 of 2 in this row)
        values: A=Units of value per DALY
    B  entered values: B=2.3
    C:O  =B102   <- as written in C102  (pattern 2 of 2 in this row)
        values: C=2.3, D=2.3, E=2.3, F=2.3, G=2.3, H=2.3, I=2.3, J=2.3, K=2.3, L=2.3, M=2.3, N=2.3, O=2.3
[103] P="Calculation"
    A  =Model!A105   <- as written in A103  (pattern 1 of 2 in this row)
        values: A=Units of value from improvements in subj…
    B:O  =B101*B102   <- as written in B103  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.23, C=0.23, D=0.23, E=0.23, F=0.23, G=0.23, H=0.23, I=0.23, J=0.23, K=0.23, L=0.115, M=0.345, N=0.115, O=0.345
[104] P="Calculation"
    A  =Model!A106   <- as written in A104  (pattern 1 of 2 in this row)
        values: A=Units of value per year of modern contra…
    B:O  =sum(B33,B42,B51,B59, B76,B89,B93,B98, B103)   <- as written in B104  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.5575855206, C=0.8252569613, D=0.5740710219, E=0.811148555, F=0.6439689155, G=0.8561602057, H=0.6786178225, I=0.7041101646, J=0.5708514162, K=0.8143681607, L=0.5776097884, M=0.8076097884, N=0.2333846258, O=1.471120283
[105] P="Calculation"
    A  =Model!A107   <- as written in A105  (pattern 1 of 2 in this row)
        values: A=Units of value per unintended pregnancy …
    B:O  =B104/B6   <- as written in B105  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=2.787927603, C=2.063142403, D=1.907922213, E=2.695848226, F=2.140227518, G=2.845444226, H=2.25538299, I=2.340106663, J=1.897221869, K=2.70654857, L=1.919683286, M=2.684087153, N=1.166923129, O=3.677800707
[107]
    C:O  =B107   <- as written in C107
        values: C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=
[108] B:O="Units of value"
    A  =Model!A110   <- as written in A108
        values: A=Breakdown of units of value per benefit:
[109]
    A  =Model!A111   <- as written in A109  (pattern 1 of 2 in this row)
        values: A=Improved health for women and children
    B:O  =sum(B51,B59,B76,B89,B93,B98)   <- as written in B109  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.149000966, C=0.2898147117, D=0.2200330973, E=0.2200330973, F=0.2200330973, G=0.2200330973, H=0.2200330973, I=0.2200330973, J=0.098274725, K=0.3417914696, L=0.2200330973, M=0.2200330973, N=0.06806829588, O=0.4516800519
[110]
    A  =Model!A113   <- as written in A110  (pattern 1 of 2 in this row)
        values: A=Increased resources for existing childre…
    B:O  =B33   <- as written in B110  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.1268576949, C=0.2537153899, D=0.07231106497, E=0.309388598, F=0.1908498315, G=0.1908498315, H=0.1908498315, I=0.1908498315, J=0.1908498315, K=0.1908498315, L=0.1908498315, M=0.1908498315, N=0.04806509363, O=0.4113005925
[111]
    A  =Model!A112   <- as written in A111  (pattern 1 of 2 in this row)
        values: A=Increased earnings for women
    B:O  =B42   <- as written in B111  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.05172685967, C=0.05172685967, D=0.05172685967, E=0.05172685967, F=0.003085986724, G=0.215277277, H=0.03773489369, I=0.06322723579, J=0.05172685967, K=0.05172685967, L=0.05172685967, M=0.05172685967, N=0.002251236238, O=0.2631396384
[112]
    A  =Model!A114   <- as written in A112  (pattern 1 of 2 in this row)
        values: A=Improved subjective well-being benefits …
    B:O  =B103   <- as written in B112  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.23, C=0.23, D=0.23, E=0.23, F=0.23, G=0.23, H=0.23, I=0.23, J=0.23, K=0.23, L=0.115, M=0.345, N=0.115, O=0.345
[113]
    A  =Model!A115   <- as written in A113  (pattern 1 of 2 in this row)  fmt 0.00
        values: A=Units of value per year of modern contra…
    B:O  =SUM(B109:B112)   <- as written in B113  (pattern 2 of 2 in this row)  fmt 0.00
        values: B=0.5575855206, C=0.8252569613, D=0.5740710219, E=0.811148555, F=0.6439689155, G=0.8561602057, H=0.6786178225, I=0.7041101646, J=0.5708514162, K=0.8143681607, L=0.5776097884, M=0.8076097884, N=0.2333846258, O=1.471120283
```
