# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results - at scale, discounted, unadjusted"
[2] A="Results - at scale, discounted, unadjusted" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="Senegal" | H="Cuba" | I="Germany" | J="Trinidad and Tobago" | K="Japan" | L="Kuwait" | M="Jordan" | N="Uruguay" | O="Algeria" | P="Costa Rica"
[3] A="Cost at scale - discounted, unadjusted" | B="costs at scale, no tractaiblity & counterfactual adjustments" | C="Calculation"
    F  =AVERAGE(G3:P3)   <- as written in F3  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=460245.8963
    G:P  =Costing!G13   <- as written in G3  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=371939.3014, H=391830.6679, I=691444.3756, J=432710.3512, K=531143.3633, L=525731.7416, M=390368.0674, N=434559.5132, O=411941.4244, P=420790.1573
[4] A="Benefits at scale - discounted, unadjusted" | B="benefits at scale, no tractaiblity & counterfactual adjustments" | C="Calculation"
    F  =AVERAGE(G4:P4)   <- as written in F4  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=66123.285
    G:P  =Effects!G34   <- as written in G4  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=53077.48912, H=49870.87408, I=149710.0567, J=14988.28872, K=167600.5443, L=20810.60221, M=32692.48312, N=9681.189014, O=146430.736, P=16370.58671
[5] B="=costs at scale / benefits at scale" | C="Calculation"
    A  ="Cost-effectiveness at scale - discounted, unadjusted (2023 USD /"&'Assumptions & Guidance'!B7&")"   <- as written in A5  (pattern 1 of 3 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F  =AVERAGE(G5:P5)   <- as written in F5  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: F=16.2129483
    G:P  =G3/G4   <- as written in G5  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: G=7.007477323, H=7.856903956, I=4.618556634, J=28.86989698, K=3.169102855, L=25.26268756, M=11.94060622, N=44.88699813, O=2.813216921, P=25.70403644
    D:E  EMPTY (no value, no formula)
[6] B="=1000*(1/$ per impact)" | C="Calculation"
    A  ="Cost-effectiveness at scale - discounted, unadjusted ("&'Assumptions & Guidance'!B7&"/ 1,000 2023 USD)"   <- as written in A6  (pattern 1 of 2 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F:P  =1000*(1/F5)   <- as written in F6  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=61.67909632, G=142.7047073, H=127.2765972, I=216.5178603, J=34.63815616, K=315.5467165, L=39.58407029, M=83.74784172, N=22.2781661, O=355.4649456, P=38.90439552
    D:E  EMPTY (no value, no formula)
[8] A="Results - at scale, discounted, adjusted"
[9] B="=cost-effectiveness at scale discounted unadjusted *1/(chance of success *(1- chance happens anyways))" | C="Calculation"
    A  ="Cost-effectiveness at scale - discounted, adjusted (2023 USD /"&'Assumptions & Guidance'!B7&")"   <- as written in A9  (pattern 1 of 3 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F  =AVERAGE(G9:P9)   <- as written in F9  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: F=166.6729847
    G:P  =G$5*1/('Tractability & Counterfactuals'!$F$3*(1-'Tractability & Counterfactuals'!$F$8))   <- as written in G9  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: G=72.03854223, H=80.7708511, I=47.47986641, J=296.7894432, K=32.57913502, L=259.7064679, M=122.7522867, N=461.4490724, O=28.92054254, P=264.2436399
    D:E  EMPTY (no value, no formula)
[10] B="=1000*(1/$ per impact)" | C="Calculation"
    A  ="Cost-effectiveness at scale - discounted, adjusted ("&'Assumptions & Guidance'!B7&"/ 1,000 2023 USD)"   <- as written in A10  (pattern 1 of 3 in this row)
        values: A=Cost-effectiveness at scale - discounted…
    F  =AVERAGE(G10:P10)   <- as written in F10  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: F=13.39135643
    G:P  =1000*(1/G9)   <- as written in G10  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=13.88145802, H=12.38070401, I=21.06155884, J=3.369392082, K=30.69449203, L=3.850500944, M=8.146487748, N=2.16708638, O=34.57749794, P=3.784386259
    D:E  EMPTY (no value, no formula)
```
