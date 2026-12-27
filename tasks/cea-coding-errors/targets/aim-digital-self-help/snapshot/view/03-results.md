# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Tractability & Counterfactuals"
[2] A="Effects"
[3] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="India" | H="Pakistan" | I="China" | J="Nigeria" | K="Bangladesh" | L="Indonesia" | M="Egypt" | N="Brazil" | O="Tajikistan" | P="Ethiopia" | Q="Malaysia"
[4] A="1. Costs and benefits at scale - discounted, unadjusted"
[5] A="1.1 Costs at scale - discounted, unadjusted" | B="costs at scale, no tractaiblity & counterfactual adjustments" | E="2023 USD"
    F:Q  =Costs!F3   <- as written in F5  fmt #,##0
        values: F=1348935.147, G=1304627.534, H=1021179.111, I=2500725.487, J=880404.0658, K=859310.4299, L=1194764.151, M=860250.1852, N=2671883.019, O=1335522.373, P=594100.3007, Q=1615519.959
[6] A="1.2 Benefits at scale - discounted, unadjusted" [note] | B="benefits at scale, no tractaiblity & counterfactual adjustments"
[7] A="Benefits in DALYs (Method 1)" | E="DALYs"
    F  =AVERAGE(G7:Q7)   <- as written in F7  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=11401.61231
    G:Q  =Effects!G75   <- as written in G7  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=11365.93632, H=13625.41557, I=10771.33651, J=11841.61616, K=11960.53612, L=10890.25648, M=10723.76853, N=11449.18029, O=9463.21695, P=11841.61616, Q=11484.85628
[8] A="Benefits in DALYs (Method 2)" | E="DALYs"
    F  =AVERAGE(G8:Q8)   <- as written in F8  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=16807.17715
    G:Q  =Effects!G76   <- as written in G8  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=16754.58699, H=20085.29733, I=15878.08427, J=17455.78917, K=17631.08971, L=16053.38481, M=15807.96405, N=16877.29737, O=13949.77828, P=17455.78917, Q=16929.88754
[9] A="Benefits in DALYs (Average of Methods 1 & 2)" | E="DALYs"
    F  =AVERAGE(G9:Q9)   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=14104.39473
    G:Q  =Effects!G77   <- as written in G9  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=14060.26165, H=16855.35645, I=13324.71039, J=14648.70266, K=14795.81292, L=13471.82064, M=13265.86629, N=14163.23883, O=11706.49762, P=14648.70266, Q=14207.37191
[10] A="Benefits in WELLBYs (Method 1)" | E="WELLBYs"
    F  =AVERAGE(G10:Q10)   <- as written in F10  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=43554.15901
    G:Q  =Effects!G78   <- as written in G10  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=43417.87673, H=52049.08746, I=41146.50549, J=45234.97373, K=45689.24797, L=41600.77974, M=40964.79579, N=43735.8687, O=36149.48875, P=45234.97373, Q=43872.15098
[11] A="Benefits in WELLBYs (Method 2)" | E="WELLBYs"
    F  =AVERAGE(G11:Q11)   <- as written in F11  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=64203.41673
    G:Q  =Effects!G79   <- as written in G11  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=64002.52231, H=76725.83581, I=60654.28191, J=66681.11462, K=67350.7627, L=61323.92999, M=60386.42268, N=64471.27596, O=53288.15304, P=66681.11462, Q=64672.17039
[12] A="Benefits in WELLBYs (Average of Method 1 & 2)" | E="WELLBYs"
    F  =AVERAGE(G12:Q12)   <- as written in F12  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=53878.78787
    G:Q  =Effects!G80   <- as written in G12  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=53710.19952, H=64387.46163, I=50900.3937, J=55958.04417, K=56520.00534, L=51462.35486, M=50675.60923, N=54103.57233, O=44718.8209, P=55958.04417, Q=54272.16068
[14] A="2. Results - at scale, discounted, adjusted"
[15] A="Cost-effectiveness at scale ($/DALY, Method 1)" | C="Calculation" | E="USD/ DALY"
    F  =AVERAGE(G15:Q15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: F=120.3045601
    G:Q  =(G$5/G7)*1/('Tractability & Counterfactuals'!$F$4*(1-'Tractability & Counterfactuals'!$F$9))   <- as written in G15  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: G=114.7839912, H=74.94663966, I=232.1648278, J=74.34830297, K=71.8454776, L=109.7094595, M=80.21901841, N=233.3689357, O=141.1277349, P=50.17054199, Q=140.6652308
[16] A="Cost-effectiveness at scale ($/DALY, Method 2)" | C="Calculation" | E="USD/ DALY"
    F  =AVERAGE(G16:Q16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: F=81.61191732
    G:Q  =(G$5/G8)*1/('Tractability & Counterfactuals'!$F$4*(1-'Tractability & Counterfactuals'!$F$9))   <- as written in G16  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: G=77.86688713, H=50.84212067, I=157.495416, J=50.43622247, K=48.73836183, L=74.42443853, M=54.41878425, N=158.3122558, O=95.73789248, P=34.03457128, Q=95.42414003
[17] A="Cost-effectiveness at scale ($/DALY, Average of Methods 1 & 2)" | B="=cost-effectiveness at scale discounted unadjusted *1/(chance of success *(1- chance happens anyways))" | C="Calculation" | E="USD/ DALY"
    F  =AVERAGE(G17:Q17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: F=97.25096174
    G:Q  =(G$5/G9)*1/('Tractability & Counterfactuals'!$F$4*(1-'Tractability & Counterfactuals'!$F$9))   <- as written in G17  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: G=92.78828277, H=60.5848422, I=187.6757853, J=60.10116295, K=58.07794643, L=88.68616817, M=64.84689098, N=188.6491537, O=114.0838547, P=40.55651305, Q=113.7099788
[18] A="Cost-effectiveness at scale ($/WELLBY, Method 1)" | C="Calculation" | E="USD / WELLBYs"
    F  =AVERAGE(G18:Q18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: F=31.49334033
    G:Q  =(G$5/G10)*1/('Tractability & Counterfactuals'!$F$4*(1-'Tractability & Counterfactuals'!$F$9))   <- as written in G18  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: G=30.04816524, H=19.61953918, I=60.77613293, J=19.46290654, K=18.80771665, L=28.71975379, M=20.99974304, N=61.09134443, O=36.94443323, P=13.13364974, Q=36.82335885
[19] A="Cost-effectiveness at scale ($/WELLBY, Method 2)" | C="Calculation" | E="USD / WELLBYs"
    F  =AVERAGE(G19:Q19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: F=21.36437626
    G:Q  =(G$5/G11)*1/('Tractability & Counterfactuals'!$F$4*(1-'Tractability & Counterfactuals'!$F$9))   <- as written in G19  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: G=20.38400187, H=13.30945567, I=41.22916649, J=13.2031996, K=12.75873346, L=19.48283731, M=14.24575504, N=41.44299891, O=25.06227552, P=8.909573634, Q=24.98014137
[20] A="Cost-effectiveness at scale ($/WELLBY, Average of Methods 1 & 2)" | B="=cost-effectiveness at scale discounted unadjusted *1/(chance of success *(1- chance happens anyways))" | C="Calculation" | E="USD / WELLBYs"
    F  =AVERAGE(G20:Q20)   <- as written in F20  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: F=25.45836695
    G:Q  =(G$5/G12)*1/('Tractability & Counterfactuals'!$F$4*(1-'Tractability & Counterfactuals'!$F$9))   <- as written in G20  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: G=24.29012638, H=15.85990633, I=49.12978673, J=15.73328873, K=15.2036509, L=23.21627439, M=16.97562591, N=49.38459521, O=29.86488344, P=10.61688823, Q=29.76701017
```
