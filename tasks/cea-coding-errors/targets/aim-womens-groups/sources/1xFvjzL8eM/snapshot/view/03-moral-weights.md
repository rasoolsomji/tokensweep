# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral Weights Sheet" | B="Ajeya" | C="Andrew" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="Josh" | J="Natalie" | K="Rebecca" | L="Sophie" | M="Tim" | N="Anyone" | O="Notes"
[2] A="Arbitrary anchor value (optional)"
[3] A="Anchoring value—in this version of the CEA, the anchoring value is 1 disability-adjusted life-year (DALY)" [note]
    B:M  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1  fmt 0.0
[5] A="Consumption Increases"
[6] A="Value assigned to doubling consumption for one person for one year" [note]
    B:M  =$B$48   <- as written in B6  fmt 0.00
        values: B=0.4, C=0.4, D=0.4, E=0.4, F=0.4, G=0.4, H=0.4, I=0.4, J=0.4, K=0.4, L=0.4, M=0.4
[8] A="Deworming"
[9] A="Value assigned to short-term health benefits from one year of deworming" [note]
    B:M  entered values: B=0.001826885, C=0.001826885, D=0.001826885, E=0.001826885, F=0.001826885, G=0.001826885, H=0.001826885, I=0.001826885, J=0.001826885, K=0.001826885, L=0.001826885, M=0.001826885  fmt #,##0.0000
    O  =HYPERLINK("http://blog.givewell.org/2017/01/04/how-thin-the-reed-generalizing-from-worms-at-work/","See David Roodman's blog post that discusses meta-analyses on the short-term health effects of deworming")   <- as written in O9  fmt 0.0000
        values: O=See David Roodman's blog post that discu…
    N  EMPTY (no value, no formula)
[11] A="AMF"
[12] A="Value assigned to averting the death of an individual under 5 — AMF" [note]
    B:M  =$B$45   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0
        values: B=36.52783105, C=36.52783105, D=36.52783105, E=36.52783105, F=36.52783105, G=36.52783105, H=36.52783105, I=36.52783105, J=36.52783105, K=36.52783105, L=36.52783105, M=36.52783105
    O  =HYPERLINK("http://journals.plos.org/plosone/article/figure/image?size=large&id=info:doi/10.1371/journal.pone.0008988.g002","Chart from Carneiro et al. 2010 showing malaria deaths by age")   <- as written in O12  (pattern 2 of 2 in this row)  fmt 0
        values: O=Chart from Carneiro et al. 2010 showing …
    N  EMPTY (no value, no formula)
[13] A="Value assigned to averting the death of an individual 5 or older — AMF"
    B:M  =$B$46   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0
        values: B=29.77233069, C=29.77233069, D=29.77233069, E=29.77233069, F=29.77233069, G=29.77233069, H=29.77233069, I=29.77233069, J=29.77233069, K=29.77233069, L=29.77233069, M=29.77233069
    O  =HYPERLINK("https://docs.google.com/spreadsheets/d/1i_f1yJE0x5zHIG89fkcA579Ij37keQPRYfMUxIXg2MU/edit?usp=sharing","Malaria deaths by age based on Global Burden of Disease estimates")   <- as written in O13  (pattern 2 of 2 in this row)  fmt 0
        values: O=Malaria deaths by age based on Global Bu…
    N  EMPTY (no value, no formula)
[15] A="Malaria Consortium"
[16] A="Value assigned to averting the death of a 3- to 59-month old child— SMC" [note]
    B:M  =B12   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0
        values: B=36.52783105, C=36.52783105, D=36.52783105, E=36.52783105, F=36.52783105, G=36.52783105, H=36.52783105, I=36.52783105, J=36.52783105, K=36.52783105, L=36.52783105, M=36.52783105
    O  =HYPERLINK("http://journals.plos.org/plosone/article/figure/image?size=large&id=info:doi/10.1371/journal.pone.0008988.g002","Chart from Carneiro et al. 2010 showing malaria deaths by age")   <- as written in O16  (pattern 2 of 2 in this row)  fmt 0
        values: O=Chart from Carneiro et al. 2010 showing …
    N  EMPTY (no value, no formula)
[18] A="Derived value assignments"
[19] A="Value assigned to increasing consumption by 10% for one person for one year"
    B:M  =B6*(ln(1.1)/ln(2))   <- as written in B19  fmt 0.00
        values: B=0.0550014095, C=0.0550014095, D=0.0550014095, E=0.0550014095, F=0.0550014095, G=0.0550014095, H=0.0550014095, I=0.0550014095, J=0.0550014095, K=0.0550014095, L=0.0550014095, M=0.0550014095
[20] A="Value assigned to increasing consumption by 25% for one person for one year"
    B:M  =B6*(ln(1.25)/ln(2))   <- as written in B20  fmt 0.00
        values: B=0.128771238, C=0.128771238, D=0.128771238, E=0.128771238, F=0.128771238, G=0.128771238, H=0.128771238, I=0.128771238, J=0.128771238, K=0.128771238, L=0.128771238, M=0.128771238
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:M  =B6/ln(2)   <- as written in B21  fmt 0.00
        values: B=0.5770780164, C=0.5770780164, D=0.5770780164, E=0.5770780164, F=0.5770780164, G=0.5770780164, H=0.5770780164, I=0.5770780164, J=0.5770780164, K=0.5770780164, L=0.5770780164, M=0.5770780164
[23] A="Value assigned to increasing consumption by 10% for 100 people for one year"
    B:M  =100*B6*(ln(1.1)/ln(2))   <- as written in B23  fmt 0.0
        values: B=5.50014095, C=5.50014095, D=5.50014095, E=5.50014095, F=5.50014095, G=5.50014095, H=5.50014095, I=5.50014095, J=5.50014095, K=5.50014095, L=5.50014095, M=5.50014095
[24] A="Value assigned to increasing consumption by 25% for 100 people for one year"
    B:M  =100*B6*(ln(1.25)/ln(2))   <- as written in B24  fmt 0.0
        values: B=12.8771238, C=12.8771238, D=12.8771238, E=12.8771238, F=12.8771238, G=12.8771238, H=12.8771238, I=12.8771238, J=12.8771238, K=12.8771238, L=12.8771238, M=12.8771238
[25] A="Value assigned to short-term health benefits from 1,000 people being dewormed"
    B:M  =B9*1000   <- as written in B25  fmt 0.0
        values: B=1.826885, C=1.826885, D=1.826885, E=1.826885, F=1.826885, G=1.826885, H=1.826885, I=1.826885, J=1.826885, K=1.826885, L=1.826885, M=1.826885
[27] A="Implications"
[28] A="Value of an age 5+ life saved (AMF) relative to an under-5 life saved (AMF)"
    B:N  =iferror(B13/B12, " ")   <- as written in B28  fmt 0%
        values: B=0.8150588148, C=0.8150588148, D=0.8150588148, E=0.8150588148, F=0.8150588148, G=0.8150588148, H=0.8150588148, I=0.8150588148, J=0.8150588148, K=0.8150588148, L=0.8150588148, M=0.8150588148, N=
[29] A="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)"
    B:N  =iferror(B6/B12, " ")   <- as written in B29  fmt 0%
        values: B=0.01095055437, C=0.01095055437, D=0.01095055437, E=0.01095055437, F=0.01095055437, G=0.01095055437, H=0.01095055437, I=0.01095055437, J=0.01095055437, K=0.01095055437, L=0.01095055437, M=0.01095055437, N=
[30] A="Value of an under-5 life saved (AMF) relative to an under-5 life saved (SMC)"
    B:N  =iferror(B12/B16, " ")   <- as written in B30  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=
[32] A="Make more comparisons on the "Values explorer" tab"
[34] A="Under actual GiveWell staff moral weights (see Row 29, Sheet "Moral weights": https://docs.google.com/spreadsheets/d/1TZ-9eP0et9eYPRj2il4l1UCGS3xmqWarucW5UKQCBIU/edit#gid=1362437801):"
[35] A="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)"
    B:M  entered values: B=0.08664, C=0.021, D=0.00662, E=0.04332, F=0.0154, G=0.05776, H=0.02888, I=0.01777, J=0.0154, K=0.09242, L=0.11885, M=0.06931  fmt 0%
[36] A="Averting the death of an under-5 year old via AMF is about X times as valuable as doubling one person's consumption for one year"
    B:M  =1/B35   <- as written in B36  fmt #,##0
        values: B=11.54201293, C=47.61904762, D=151.0574018, E=23.08402585, F=64.93506494, G=17.31301939, H=34.62603878, I=56.27462015, J=64.93506494, K=10.82016879, L=8.413967186, M=14.42793248
[40] A="Parameter" | C="Source"
[41] A="GDP per capita for GiveDirectly's target population" | C="See Row 10, Sheet "Cash". Default value taken from Haushofer and Shapiro 2013, Pg 49. Non-durable expenditure (USD) in the control group is measured as 157.40 a month. This is multiplied by 12 to get an annual estimated, adjusted for purchasing power parity, and divided by average household size. See calculations for more details."
    B  =Cash!B10   <- as written in B41  fmt "$"#,##0.00
        values: B=285.9222881
[42] A="1 DALY = GDP per capita times X" | C="See blog post: [add link]. This value is taken as a rough central estimate from the literature reviewed on that page."
    B  entered values: B=2.5
[43] A="Value of 1 DALY for GiveDirectly target population" | C="Calculation"
    B  =B41*B42   <- as written in B43  fmt "$"#,##0.00
        values: B=714.8057203
[45] A="DALYs per under-5 year old death averted – AMF" | C="From Lopez et al. 2006, Table 5.1, Pg. 402. This number is the average of male and female life expectancy at age 5, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). To experiment with different % discounts, and different age-weights, see "YLL per death" sheet: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJ…"
    B  ='YLL per death'!M8   <- as written in B45  fmt 0.00
        values: B=36.52783105
[46] A="DALYs per over-5 year old death averted – AMF" | C="From Lopez et al. 2006, Table 5.1, Pg. 402. This number is the average of male and female life expectancy at age 30, using 3% discounting and standard age weights (valuing years in the middle of the life cycle more highly). To experiment with different % discounts, and different age-weights, see "YLL per death" sheet: https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJ…"
    B  ='YLL per death'!M10   <- as written in B46  fmt 0.00
        values: B=29.77233069
[48] A="Doubling one person's consumption is X times as valuable as 1 DALY" | C="Calculation; equivalent to =1/2.5"
    B  =B41/B43   <- as written in B48  fmt #,##0.00
        values: B=0.4
[50] A="Averting the death of an under-5 year old via AMF is about X times as valuable as doubling one person's consumption for one year"
    B  =B45/B48   <- as written in B50  fmt 0
        values: B=91.31957763
```
