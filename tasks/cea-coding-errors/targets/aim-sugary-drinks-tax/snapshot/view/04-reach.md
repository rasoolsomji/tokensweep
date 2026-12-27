# Reach

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Reach"
[2] A="Reduction in Consumption given tax rate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
    G:P  =Results!G2   <- as written in G2
        values: G=Senegal, H=Cuba, I=Germany, J=Trinidad and Tobago, K=Japan, L=Kuwait, M=Jordan, N=Uruguay, O=Algeria, P=Costa Rica
[3] A="Tax rate (assuming specific excise tax)" [note] | B="The effective tax rate on the price of SSBs (this is input as %, but the intervention does not rely on ad valorem taxes)" | C="Subjective estimation" | E="% of price of average SSB"
    F  entered values: F=0.2  fmt 0%
[4] A="Pass through rate" | B="The incidence of tax that flows down from producers to consumers (i.e, how much does the shelf price change by)" | C="Data input" | D="Andreyeva et al., 2022" | E="% of tax"
    F  entered values: F=0.82  fmt 0%
[5] A="Price-elasticity of demand – Andreyeva et al., 2022 (n=62)" | B="The size of the change in consumption due to change in price" | C="Data input" | D="Andreyeva et al., 2022"
    F  entered values: F=-1.59
[6] A="Price-elasticity of demand – Itria et al., 2021 (n=13)" | B="The size of the change in consumption due to change in price" | C="Data input" | D="Itria et al., 2021"
    F  =AVERAGE(-0.8,-1.29)   <- as written in F6
        values: F=-1.045
[7] A="Price-elasticity of demand – Teng et al., 2019 (n=17)" | B="The size of the change in consumption due to change in price" | C="Data input" | D="Teng et al., 2019"
    F  entered values: F=-1
[8] A="Price-elasticity of demand – Afshin et al., 2017 (n=5)" | B="The size of the change in consumption due to change in price" | C="Data input" | D="Afshin et al., 2017"
    F  entered values: F=-0.7
[9] A="Price-elasticity of demand – Escobar et al., 2013 (n=9)" | B="The size of the change in consumption due to change in price" | C="Data input" | D="Escobar et al., 2013"
    F  entered values: F=-1.299
[10] A="Weighted average price-elasticity of demand" | C="Calculation"
    F  =((F5*62)+(F6*13)+(F9*9)+(F8*5)+(F7*17))/(62+13+9+5+17)   <- as written in F10  fmt 0.00
        values: F=-1.361849057
[11] A="Total change in consumption" | B="Given price change due to tax, how much does SSB consumption change?" | C="Calculation" | E="% change in SSB consumption"
    F  =F3*F4*F10   <- as written in F11  fmt 0%
        values: F=-0.2233432453
[12] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" [note] | B="Results have a high degree of heterogeneity (I^2 > 80%)" | C="Subjective estimation"
    F  entered values: F=-0.15  fmt 0%
[13] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" [note] | B="Reviews include studies from a fairly representative set of countries apart from Afshin et al., 2017 which sources all its studies from the US to measure price elasticity which could be an underestimate of the impact in LMICs" | C="Subjective estimation"
    F  =15%*(5/(62+9+5+17))   <- as written in F13  fmt 0%
        values: F=0.008064516129
[14] A="Adjusted effect size" | B="=Effect size * (1+Internal validity adjustment) * (1+External validity adjustment)" | C="Calculation"
    F  =F11*(1+F12)*(1+F13)   <- as written in F14  fmt 0%
        values: F=-0.1913727404
[15] A="Expected enforcement rates" | C="Calculation"
    F  =F18+F19   <- as written in F15  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.5648
    G:P  =G18+$F$19   <- as written in G15  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.536, H=0.518, I=0.662, J=0.506, K=0.698, L=0.56, M=0.524, N=0.44, O=0.572, P=0.632
[16] A="Baseline enforcement of SSB taxes in Ghana" | C="Data input" | D="CEARCH conversation with the Ghana Tax Authority"
    F  entered values: F=0.3  fmt 0%
[17] A="Adjustment for Ghana external validity" | C="Data input" | D="Metric 6.2, World Justice Project"
    F  =AVERAGE(G17:P17)   <- as written in F17  (pattern 1 of 10 in this row)  fmt 0%
        values: F=0.416
    G  =0.66/0.5 -1   <- as written in G17  (pattern 2 of 10 in this row)
        values: G=0.32
    H  =0.63/0.5 -1   <- as written in H17  (pattern 3 of 10 in this row)
        values: H=0.26
    I  =0.87/0.5 -1   <- as written in I17  (pattern 4 of 10 in this row)
        values: I=0.74
    J  =0.61/0.5 -1   <- as written in J17  (pattern 5 of 10 in this row)
        values: J=0.22
    K  =0.93/0.5 -1   <- as written in K17  (pattern 6 of 10 in this row)
        values: K=0.86
    L  =0.7/0.5 -1   <- as written in L17  (pattern 7 of 10 in this row)
        values: L=0.4
    M  =0.64/0.5 -1   <- as written in M17  (pattern 8 of 10 in this row)
        values: M=0.28
    N  entered values: N=0  fmt 0.0
    O  =0.72/0.5 -1   <- as written in O17  (pattern 9 of 10 in this row)
        values: O=0.44
    P  =0.82/0.5 -1   <- as written in P17  (pattern 10 of 10 in this row)
        values: P=0.64
[18] A="Estimated expected baseline enforcement in target country" | C="Calculation"
    F  =F16*(1+F17)   <- as written in F18  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.4248
    G:P  =$F$16*(1+G17)   <- as written in G18  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.396, H=0.378, I=0.522, J=0.366, K=0.558, L=0.42, M=0.384, N=0.3, O=0.432, P=0.492
[19] A="Added enforcement due to the charity's full-time assistance" | C="Calculation" | D="Best guess estimate from CEARCH"
    F  entered values: F=0.14  fmt 0%
[20] A="Adjusted reduction in consumption" | C="Calculation"
    F:P  =$F$14*F15   <- as written in F20  fmt 0%
        values: F=-0.1080873238, G=-0.1025757889, H=-0.09913107953, I=-0.1266887542, J=-0.09683460665, K=-0.1335781728, L=-0.1071687346, M=-0.100279316, N=-0.08420400578, O=-0.1094652075, P=-0.1209475719
```
