# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Against Malaria Foundation"
[2] I="Chad" [note] | J="DRC" | K="Guinea" | L:M="Nigeria" | N="South Sudan" [note] | O="Togo" | P="Uganda"
[3] F="unit" | G="type" | H="Overall" | L="GF states" | M="PMI states"
[4] A="Simple CEA"
[6] C="Grant"
[7] E="Grant size" | F="$" | G="input" | H="-"
    I:P  entered values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000, N=1000000, O=1000000, P=1000000  fmt "$"#,##0
[9] C="Under-five mortality benefits"
[10] E="Cost per person under age five reached" | F="$" | G="input" | H="-"
    I:P  ='Main CEA'!I$29/'Main CEA'!$H$37/'Main CEA'!I$41/'Main CEA'!I$50   <- as written in I10  fmt "$"#,##0.00
        values: I=15.18872526, J=26.23829482, K=17.70918353, L=21.92266447, M=21.92266447, N=25.0474119, O=23.04674709, P=22.14787358
[11] E="Number of people under age five reached" | F="#" | G="calc" | H="-"
    I:P  =I7/I10   <- as written in I11  fmt #,##0
        values: I=65838.30986, J=38112.23279, K=56467.87714, L=45614.89327, M=45614.89327, N=39924.28456, O=43390.07132, P=45151.0614
[12] E="Years of effective coverage provided by nets" | F="#" | G="input"
    H:P  ='Main CEA'!H43   <- as written in H12  fmt #,##0.0
        values: H=-, I=1.965608617, J=1.192516657, K=1.965608617, L=1.965608617, M=1.31712103, N=1.26901599, O=1.965608617, P=1.965608617
[13] E="Malaria-attributable mortality rate among people under age five" | F="%" | G="input"
    H:P  ='Main CEA'!H$76   <- as written in H13
        values: H=-, I=0.001508254121, J=0.007982855406, K=0.008802499665, L=0.005508102085, M=0.004797231947, N=0.004952000966, O=0.003125463445, P=0.006442007678
[14] E="Effect of ITN distributions on deaths related to malaria" | F="%" | G="input"
    H:P  ='Main CEA'!H$69   <- as written in H14
        values: H=-, I=0.2402078397, J=0.558318464, K=0.4600684292, L=0.5016739686, M=0.5016739686, N=0.4018858601, O=0.3892651892, P=0.513467417
[15] E="Number of deaths averted among people under age five" | F="#" | G="calc" | H="-"
    I:P  =I11*I12*I13*I14   <- as written in I15  fmt #,##0
        values: I=46.8853777, J=202.5671883, K=449.4971659, L=247.7577553, M=144.5921218, N=100.8295162, O=103.7641668, P=293.5615279
[17] C="Initial cost-effectiveness estimate"
[18] E="Cost per under-five death averted" | F="$" | G="calc" | H="-"
    I:P  =I7/I15   <- as written in I18  fmt "$"#,##0
        values: I=21328.61137, J=4936.633659, K=2224.708132, L=4036.200598, M=6916.006123, N=9917.730812, O=9637.238279, P=3406.440916
[19] E="Moral value of averting the death of a person under age five" | F="UoV" | G="input"
    H:P  ='Main CEA'!H$112   <- as written in H19  fmt 0
        values: H=116.25262, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-
[20] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:P  =((I15*$H19)/I7)/'Main CEA'!$H$144   <- as written in I20  fmt #,##0.0
        values: I=1.6368012, J=7.071761672, K=15.69225922, L=8.649395848, M=5.04781171, N=3.52002866, O=3.622479354, P=10.24843746
[22] C="Adjustments for other benefits"
[23] E="Adjustment to account for mortalities averted among people age 5 and older" | F="%" | G="input" | H="-"
    I:P  ='Main CEA'!I137/'Main CEA'!I136   <- as written in I23  fmt 0%
        values: I=0.2969752467, J=0.1494882031, K=0.1942628175, L=0.3669750311, M=0.4319031483, N=0.1380293717, O=0.9524234675, P=0.1506696907
[24] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
    I:P  ='Main CEA'!I138/SUM('Main CEA'!I136:I137)   <- as written in I24  fmt 0%
        values: I=0.6089414816, J=0.4916448888, K=0.3155709332, L=0.3926438401, M=0.5069783506, N=0.4541608686, O=0.6156760124, P=0.4724033031
[26] C="Percentage of program impact coming from different benefits"
[27] E="Mortalities averted for people under age five" | F="%" | G="calc" | H="-"
    I:P  =1-SUM(I28:I29)   <- as written in I27  fmt 0%
        values: I=0.4792124182, J=0.5832168153, K=0.6364815506, L=0.525290269, M=0.4634248764, N=0.6042742324, O=0.3170090815, P=0.590231717
[28] E="Mortalities averted for people age five and older" | F="%" | G="calc" | H="-"
    I:P  =I23/((1+I23)*(1+I24))   <- as written in I28  fmt 0%
        values: I=0.1423142261, J=0.08718403374, K=0.1236446993, L=0.1927684128, M=0.2001546631, N=0.08340759261, O=0.3019268886, P=0.08893003025
[29] E="Developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:P  =I24/(1+I24)   <- as written in I29  fmt 0%
        values: I=0.3784733557, J=0.3295991509, K=0.2398737501, L=0.2819413182, M=0.3364204605, N=0.312318175, O=0.3810640299, P=0.3208382528
[31] C="Additional adjustments"
[32] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-"
    I:P  ='Main CEA'!I189   <- as written in I32  fmt 0%
        values: I=0.529, J=0.479, K=0.379, L=0.479, M=0.479, N=0.379, O=0.379, P=0.379
[33] E="Adjustment for grantee-level factors" | F="%" | G="input" | H="-"
    I:P  ='Main CEA'!$H172   <- as written in I33  fmt 0%
        values: I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04
[34] E="Adjustment for leverage" | F="%" | G="input" | H="-"
    I:P  =LeverageFunging!I111   <- as written in I34  fmt 0%
        values: I=-0.008308060237, J=-0.004114250426, K=-0.001382525591, L=-0.001698012775, M=-0.003159222382, N=-0.01129290244, O=-0.001691670199, P=-0.001853405826
[35] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$195   <- as written in H35  (pattern 1 of 2 in this row)  fmt 0%
        values: H=-
    I:P  =LeverageFunging!I112   <- as written in I35  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.0302403437, J=-0.1461607338, K=-0.3003019883, L=-0.280617756, M=-0.1400660492, N=-0.05985331551, O=-0.4161821599, P=-0.319351647
[37] C="Final cost-effectiveness estimate"
[38] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:P  =I20/I27*(1+I32)*(1+I33)*(1+SUM(I34:I35))   <- as written in I38  fmt #,##0.0
        values: I=4.820299402, J=14.62902526, K=22.79223041, L=16.77873555, M=13.25042655, N=7.163000428, O=8.806165397, P=15.60303965
[39] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:P  =I18*('Main CEA'!I77/SUM('Main CEA'!I77,'Main CEA'!I85))/(1+'Main CEA'!I216)   <- as written in I39  fmt "$"#,##0
        values: I=15638.66725, J=5100.994521, K=2940.580429, L=3846.913247, M=5191.904725, N=10710.11937, O=7966.478396, P=4897.784622
```
