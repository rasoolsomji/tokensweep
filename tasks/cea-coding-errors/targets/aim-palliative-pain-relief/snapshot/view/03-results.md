# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Tractability & Counterfactuals"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="India" | H="Nigeria" | I="Lesotho" | J="Eswatini" | K="Zambia" | L="Mozambique" | M="Tanzania" | N="Malawi" | O="Ethiopia" | P="Kenya"
[3] A="Results - at scale, discounted, unadjusted"
[4] C="Calculation" | E="2023 USD / DALY"
    A  ="Cost-effectiveness at scale - discounted, unadjusted (2023 USD /"&'Assumptions & Guidance'!B7&")"   <- as written in A4  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F:P  =F6/F7   <- as written in F4  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: F=58.23493163, G=56.79907262, H=55.97806935, I=260.4495603, J=423.916595, K=73.33234478, L=69.0322928, M=60.82940923, N=77.41058904, O=57.27722603, P=68.43089409
    B,D  EMPTY (no value, no formula)
[5] C="Calculation" | E="DALY / 1,000 2023 USD"
    A  =" Cost-effectiveness at scale - discounted, unadjusted ("&'Assumptions & Guidance'!B7&"/ 1,000 2023 USD)"   <- as written in A5  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F:P  =1000*(1/F4)   <- as written in F5  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: F=17.17182406, G=17.60592126, H=17.86413879, I=3.839515024, J=2.358954596, K=13.63654746, L=14.48597402, M=16.4394166, N=12.91812932, O=17.45894607, P=14.61328269
    B,D  EMPTY (no value, no formula)
[6] A="Cost at scale - discounted, unadjusted" | B="costs at scale, no tractaiblity & counterfactual adjustments" | C="Calculation" | D="Costing" | E="2023 USD"
    F:P  =Costing!F31   <- as written in F6  fmt [$$]#,##0
        values: F=8478103.925, G=58671886.52, H=9776489.422, I=410874.6595, J=372482.1313, K=1180976.053, L=1734122.18, M=3126133.901, N=1199863.168, O=5707194.544, P=2601016.67
[7] A="Benefits at scale - discounted, unadjusted" | B="benefits at scale, no tractaiblity & counterfactual adjustments" | C="Calculation" | D="Effects" | E="DALY"
    F:P  =Effects!F32   <- as written in F7  fmt #,##0
        values: F=145584.5089, G=1032972.614, H=174648.5639, I=1577.559428, J=878.6684355, K=16104.436, L=25120.44884, M=51391.81755, N=15499.98757, O=99641.60172, P=38009.39187
[9] A="Results - at scale, discounted, adjusted"
[10] B="Adjusts for chance of success and chance change happens w/out organization" | C="Calculation" | E="2023 USD / DALY"
    A  ="Cost-effectiveness at scale - discounted, adjusted (2023 USD /"&'Assumptions & Guidance'!B7&")"   <- as written in A10  (pattern 1 of 3 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F  =F$4*1/('Tractability & Counterfactuals'!F4*(1-'Tractability & Counterfactuals'!F7))   <- as written in F10  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: F=150.5204608
    G:P  =G$4*1/('Tractability & Counterfactuals'!$F$4*(1-'Tractability & Counterfactuals'!$F$7))   <- as written in G10  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: G=146.8091804, H=144.6871243, I=673.1868097, J=1095.701831, K=189.5429086, L=178.4285176, M=157.2264352, N=200.0839909, O=148.0450687, P=176.8740758
    D  EMPTY (no value, no formula)
[11] B="Adjusts for chance of success and chance change happens w/out organization" | C="Calculation" | E="DALY / 1,000 2023 USD"
    A  =" Cost-effectiveness at scale - discounted, adjusted ("&'Assumptions & Guidance'!B7&"/ 1,000 2023 USD)"   <- as written in A11  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F:P  =1000*(1/F10)   <- as written in F11  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=6.643615059, G=6.811563128, H=6.91146503, I=1.485471767, J=0.9126570494, K=5.27585024, L=5.604485279, M=6.360253595, N=4.997901108, O=6.754699827, P=5.653739789
    D  EMPTY (no value, no formula)
```
