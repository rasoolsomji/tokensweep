# Top Down - BLL

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This CEA is moddeled after LeRA, which is a Blood lead level top down approach. Especially sensitive to the estimate of line 8"
[2] C="Bangladesh" | D="Argentina" | E="Thailand" | F="Units" | G="Description" | H="Source"
[3] A="BLL in Country" | F="µg/dL" | G="This is 2019, just assume nothing changed, which is conservative probably. Note that Brazil was only 2.19 at the time" | H="https://ourworldindata.org/grapher/lead-concentrations-blood-children?tab=table"
    C,E  entered values: C=7.87, E=5.12  fmt 0.00
    D  =AVERAGE(D4:D6)   <- as written in D3  fmt 0.00
        values: D=2.96
[4] B="Colombia"
    D  entered values: D=3.06
[5] B="Brazil"
    D  entered values: D=2.65
[6] B="Equador"
    D  entered values: D=3.17
[8] A="Reduction in BLL thanks to policies introduced" | F="% change" | G="A guess. LeRA CEA had a higher number, (12.5%) but I consider that optimistic. Moddeled this loosely after the brazil model ( 20% due to ULAB, able to make that 25% better; which is a bit more optimistic than the brazil model sheet actually...)"
    C  entered values: C=0.05  fmt 0.0%
[9] A="Intermediate effect size - reduction in BLL" | F="μg/dL"
    C:E  =C3*$C$8   <- as written in C9  fmt #,##0.00
        values: C=0.3935, D=0.148, E=0.256
[10] A="Internal validity effect [Suggest range 0% to -80%, e.g. -40%]" [note] | F="% change" | G="Not used (this is relevant when effect size is taken from a study)"
    C  entered values: C=0  fmt 0%
[11] A="External validity effect [Suggest range +40% to -80%, e.g. -10%]" [note] | F="% change" | G="Not used"
    C  entered values: C=0  fmt 0%
[12] A="Discounted effect size - reduction in BLL" | F="μg/dL"
    C:E  =C9*(1+$C$10)*(1+$C$11)   <- as written in C12  fmt #,##0.00
        values: C=0.3935, D=0.148, E=0.256
[13] A="Estimated IQ point loss per 1 μg/dl increase in blood levels throughout childhood" | F="IQ points per μg/dL" | G="Following GiveWell" | H="https://docs.google.com/document/d/1NH99fuXpXcCcz-vjaP1x3ZOVDNYd4gflWWb2B5y3TcQ/edit#heading=h.cqwbetxdrmad" | I="Thijs: LEEP uses a higher number, and also I don't see the used number straight away in the Give well linked doc"
    C  entered values: C=0.15  fmt #,##0.00
[14] A="IQ points gained per person" | F="IQ points"
    C:E  =C12*$C$13   <- as written in C14  fmt #,##0.000
        values: C=0.059025, D=0.0222, E=0.0384
[15] A="% increase in income (/consumption) for every 1 point increase in IQ" | F="% change" | G="From GiveWell" | H="https://docs.google.com/spreadsheets/d/15h60n8jDSQMFpmA_y4ilYOUE0mP-C9SRosEMHuWDnug/edit#gid=154585324"
    C  entered values: C=0.0067  fmt 0.00%
[16] A="% increase in income per person (in each year of working life)" | F="% change"
    C:E  =C14*$C$15   <- as written in C16  fmt 0.000%
        values: C=0.0003954675, D=0.00014874, E=0.00025728
[17] A="Multiplier for resource sharing" | F="coefficient" | G="Following GiveWell's reasoning: Each working adult's income benefits multiple people; on average ~2"
    C  entered values: C=2  fmt 0.0
[18] A="Conversion to consumption doublings" | F="ratio" | G="Assuming all extra income is consumed"
    C:E  =log(1+C16,2)*$C$17   <- as written in C18  fmt #,##0.00000
        values: C=0.001140852432, D=0.0004291410063, E=0.0007422576803
[19] A="One year of doubled consumption to DALYs [fixed]" | F="ratio" | G="From GiveWell"
    C  =1/2.3   <- as written in C19  fmt #,##0.000
        values: C=0.4347826087
[20] A="DALY equivlents per person per year of their working life" | F="DEs/person/year"
    C:E  =$C$19*C18   <- as written in C20  fmt #,##0.00000
        values: C=0.0004960227965, D=0.0001865830462, E=0.0003227207306
[21] A="Number of years of working life" | F="years" | G="Length of working life"
    C  =65-20   <- as written in C21  fmt #,##0
        values: C=45
[22] A="Discount rate for consumption impacts"
    C  entered values: C=0.04  fmt 0%
[23] A="Total DALY-equivalent benefit over working life" | F="DEs/person"
    C:E  =-PV($C$22,$C$21,C20)   <- as written in C23  fmt #,##0.0000
        values: C=0.01027761204, D=0.003866008126, E=0.006686786351
[24] A="Delay in benefits" | F="years" | G="Age when people start working"
    C  entered values: C=15  fmt #,##0
[25] A="Present value of consumption benefit" | F="DEs/person"
    C:E  =C23*(1-$C$22)^$C$24   <- as written in C25  fmt #,##0.0000
        values: C=0.005571353503, D=0.00209571035, E=0.003624815806
[26] A="Health benefit as a % of consumption benefit" | F="%" | G="For simplicity, I'm following LEEP, who estimate that health benefits make up 16% of the total." | H="https://leadelimination.org/how-cost-effective-are-leeps-paint-programs/"
    C  =16/84   <- as written in C26  fmt 0.0%
        values: C=0.1904761905
[27] A="Present value of health benefit" | F="DALYs/person"
    C:E  =$C$26*C25   <- as written in C27  fmt #,##0.00000
        values: C=0.001061210191, D=0.0003991829237, E=0.0006904411058
[28] A="Total net impact per person per year" | F="DEs/person"
    C:E  =C27+C25   <- as written in C28  fmt #,##0.00000
        values: C=0.006632563694, D=0.002494893273, E=0.004315256912
[29] A="Births per country per year" | F="Births, in 2023"
    C:E  entered values: C=3489953, D=503823, E=591200  fmt #,##0
[30] A="Total net impact per country per year" | F="DEs/country"
    C:E  =C28*C29   <- as written in C30  fmt #,##0
        values: C=23147.33556, D=1256.984614, E=2551.179886
[32] A="Probability of succes (improved policies are adopted)" | G="Intuition"
    C:E  entered values: C=0.05, D=0.4, E=0.35  fmt 0%
[33] A="Expected net impact per country per year" | F="DEs/country"
    C:E  =C30*C32   <- as written in C33  fmt #,##0
        values: C=1157.366778, D=502.7938454, E=892.9129601
[35] A="Years of counterfactual impact" | F="Years" | G="Intuition, also given LEAF things might move a bit quicker"
    C  entered values: C=7
    D:E  =C35   <- as written in D35
        values: D=7, E=7
[36] A="Discount for time discounting" | F="%" | G="Quick number to finish the calculation"
    C:E  entered values: C=0.85, D=0.85, E=0.85  fmt 0%
[37] A="Total NPV Daly averted" | F="DEs"
    C:E  =C33*C35*C36   <- as written in C37  fmt #,##0
        values: C=6886.33233, D=2991.62338, E=5312.832113
[39] A="Cost for the charity at scale" | F="$"
    C  ='Main CEA - Top down GBD'!B14   <- as written in C39  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: C=#REF!
    D:E  =C39   <- as written in D39  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: D=#REF!, E=#REF!
[40] A="Years needed for advocacy work" | F="Amount" | G="Intuition, this might be optimistic?"
    C  entered values: C=3
    D:E  =C40   <- as written in D40
        values: D=3, E=3
[41] A="Total costs" | F="$"
    C:E  =C39*C40   <- as written in C41  fmt [$$]#,##0
        values: C=#REF!, D=#REF!, E=#REF!
[43] A="Cost-effectiveness (Dollar per daly)" | F="$/Daly-equivalent"
    C:E  =C41/C37   <- as written in C43
        values: C=#REF!, D=#REF!, E=#REF!
```
