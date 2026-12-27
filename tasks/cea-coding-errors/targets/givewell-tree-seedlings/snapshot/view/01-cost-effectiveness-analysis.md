# Cost-effectiveness analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="One Acre Fund Seedlings Program" | B="Kenya" | E="Burundi" | H="Rwanda" | K="Malawi" | N="Ethiopia"
[2] A="Scenario" | B="Costs: 3 year base, benefits: 15 years" | C="Costs: faster growth, benefits 15 years" | D="Costs: 3 year base, benefits: 10 years" | E="Costs: 3 year base, benefits: 15 years" | F="Costs: faster growth, benefits 15 years" | G="Costs: 3 year base, benefits: 10 years" | H="Costs: 3 year base, benefits: 15 years" | I="Costs: faster growth, benefits 15 years" | J="Costs: 3 year base, benefits: 10 years" | K="Costs: 3 year base, benefits: 15 years" | L="Costs: faster growth, benefits 15 years" | M="Costs: 3 year base, benefits: 10 years" | N="Costs: 3 year base, benefits: 15 years" | O="Costs: faster growth, benefits 15 years" | P="Costs: 3 year base, benefits: 10 years"
[4] A="Number of farmers enrolled with a hypothetical donation"
[6] A="Arbitrary donation size"
    B:P  entered values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000  fmt "$"#,##0
[7] A="Estimated cost per adopting farmer" [note]
    B  =-'Program costs and room for more'!M3   <- as written in B7  (pattern 1 of 15 in this row)  fmt "$"#,##0.00
        values: B=4.587709961
    C  =-'Program costs and room for more'!S3   <- as written in C7  (pattern 2 of 15 in this row)  fmt "$"#,##0.00
        values: C=4.55971054
    D  =-'Program costs and room for more'!M3   <- as written in D7  (pattern 3 of 15 in this row)  fmt "$"#,##0.00
        values: D=4.587709961
    E  =-'Program costs and room for more'!M5   <- as written in E7  (pattern 4 of 15 in this row)  fmt "$"#,##0.00
        values: E=9.084448057
    F  =-'Program costs and room for more'!S5   <- as written in F7  (pattern 5 of 15 in this row)  fmt "$"#,##0.00
        values: F=7.845105972
    G  =-'Program costs and room for more'!M5   <- as written in G7  (pattern 6 of 15 in this row)  fmt "$"#,##0.00
        values: G=9.084448057
    H  =-'Program costs and room for more'!M4   <- as written in H7  (pattern 7 of 15 in this row)  fmt "$"#,##0.00
        values: H=1.826458597
    I  =-'Program costs and room for more'!S4   <- as written in I7  (pattern 8 of 15 in this row)  fmt "$"#,##0.00
        values: I=1.810678961
    J  =-'Program costs and room for more'!M4   <- as written in J7  (pattern 9 of 15 in this row)  fmt "$"#,##0.00
        values: J=1.826458597
    K  =-'Program costs and room for more'!M8   <- as written in K7  (pattern 10 of 15 in this row)  fmt "$"#,##0.00
        values: K=9.31287119
    L  =-'Program costs and room for more'!S8   <- as written in L7  (pattern 11 of 15 in this row)  fmt "$"#,##0.00
        values: L=7.560060543
    M  =-'Program costs and room for more'!M8   <- as written in M7  (pattern 12 of 15 in this row)  fmt "$"#,##0.00
        values: M=9.31287119
    N  =-'Program costs and room for more'!M10   <- as written in N7  (pattern 13 of 15 in this row)  fmt "$"#,##0.00
        values: N=20.65876964
    O  =-'Program costs and room for more'!S10   <- as written in O7  (pattern 14 of 15 in this row)  fmt "$"#,##0.00
        values: O=17.48735455
    P  =-'Program costs and room for more'!M10   <- as written in P7  (pattern 15 of 15 in this row)  fmt "$"#,##0.00
        values: P=20.65876964
[8] A="Total number of farmers enrolled with hypothetical donation of $100,000"
    B:P  =B6/B7   <- as written in B8  fmt #,##0
        values: B=21797.3675, C=21931.21671, D=21797.3675, E=11007.82341, F=12746.80041, G=11007.82341, H=54750.76203, I=55227.90188, J=54750.76203, K=10737.82703, L=13227.4073, M=10737.82703, N=4840.559324, O=5718.417826, P=4840.559324
[10] A="Income/consumption effects from training"
[12] A="Present value of change in ln(income) due to program among compliers (LATE) over 15 or 10 years" [note]
    B:C  =Kenya!$C$66   <- as written in B12  (pattern 1 of 10 in this row)  fmt #,##0.00
        values: B=0.1464584492, C=0.1464584492
    D  =Kenya!C67   <- as written in D12  (pattern 2 of 10 in this row)  fmt #,##0.00
        values: D=0.1234257964
    E:F  =Burundi!$C$57   <- as written in E12  (pattern 3 of 10 in this row)  fmt #,##0.00
        values: E=0.3104956794, F=0.3104956794
    G  =Burundi!$C$58   <- as written in G12  (pattern 4 of 10 in this row)  fmt #,##0.00
        values: G=0.3021032055
    H:I  =Rwanda!$C$50   <- as written in H12  (pattern 5 of 10 in this row)  fmt #,##0.00
        values: H=0.08438045561, I=0.08438045561
    J  =Rwanda!$C$51   <- as written in J12  (pattern 6 of 10 in this row)  fmt #,##0.00
        values: J=0.04057325762
    K:L  =Malawi!$C$52   <- as written in K12  (pattern 7 of 10 in this row)  fmt #,##0.00
        values: K=0.01639102506, L=0.01639102506
    M  =Malawi!$C$53   <- as written in M12  (pattern 8 of 10 in this row)  fmt #,##0.00
        values: M=-0.03024891996
    N:O  =Ethiopia!$C$49   <- as written in N12  (pattern 9 of 10 in this row)  fmt #,##0.00
        values: N=0.0924765804, O=0.0924765804
    P  =Ethiopia!$C$50   <- as written in P12  (pattern 10 of 10 in this row)  fmt #,##0.00
        values: P=0.0924765804
[13] A="Adjustment to acount for seedlings dying after year 1" [note]
    B:P  ='Seedling survival adjustment'!$K$23   <- as written in B13  fmt 0%
        values: B=0.9646569107, C=0.9646569107, D=0.9646569107, E=0.9646569107, F=0.9646569107, G=0.9646569107, H=0.9646569107, I=0.9646569107, J=0.9646569107, K=0.9646569107, L=0.9646569107, M=0.9646569107, N=0.9646569107, O=0.9646569107, P=0.9646569107
[14] A="Farmer selection into treatment" [note]
    B:P  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95, O=0.95, P=0.95  fmt 0%
[15] A="Quality of evidence adjustment" [note]
    B:P  entered values: B=0.7, C=0.7, D=0.7, E=0.6, F=0.6, G=0.6, H=0.6, I=0.6, J=0.6, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7  fmt 0%
[16] A="Internal validity adjustment - total" [note]
    B:P  =product(B13:B15)   <- as written in B16  fmt 0%
        values: B=0.6414968456, C=0.6414968456, D=0.6414968456, E=0.5498544391, F=0.5498544391, G=0.5498544391, H=0.5498544391, I=0.5498544391, J=0.5498544391, K=0.6414968456, L=0.6414968456, M=0.6414968456, N=0.6414968456, O=0.6414968456, P=0.6414968456
[17] A="Additional external validity concerns" [note]
    B:P  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95, I=0.95, J=0.95, K=0.95, L=0.95, M=0.95, N=0.95, O=0.95, P=0.95  fmt 0%
[18] A="Intuition check - total adjustment (excluding substitution effects)"
    B:P  =B17*B16   <- as written in B18  fmt 0%
        values: B=0.6094220033, C=0.6094220033, D=0.6094220033, E=0.5223617171, F=0.5223617171, G=0.5223617171, H=0.5223617171, I=0.5223617171, J=0.5223617171, K=0.6094220033, L=0.6094220033, M=0.6094220033, N=0.6094220033, O=0.6094220033, P=0.6094220033
[19] A="Adjusted benefits per farmer in terms of ln(consumption) over 15 or 10 years"
    B:P  =B12*B18   <- as written in B19  fmt 0.00
        values: B=0.08925500149, C=0.08925500149, D=0.07521839609, E=0.1621910562, F=0.1621910562, G=0.1578071492, H=0.04407711968, I=0.04407711968, J=0.02119391652, K=0.009989051328, L=0.009989051328, M=-0.0184343574, N=0.05635726289, O=0.05635726289, P=0.05635726289
[21] A="Results before leverage / funging adjustment"
[23] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B:P  entered values: B=1.44, C=1.44, D=1.44, E=1.44, F=1.44, G=1.44, H=1.44, I=1.44, J=1.44, K=1.44, L=1.44, M=1.44, N=1.44, O=1.44, P=1.44  fmt #,##0.00
[24] A="Units of value generated by the program"
    B:P  =B19*B23   <- as written in B24  fmt 0.00
        values: B=0.1285272021, C=0.1285272021, D=0.1083144904, E=0.233555121, F=0.233555121, G=0.2272422948, H=0.06347105234, I=0.06347105234, J=0.03051923979, K=0.01438423391, L=0.01438423391, M=-0.02654547465, N=0.08115445856, O=0.08115445856, P=0.08115445856
[25] A="Total units of value generated with hypothetical donation ($100,000)"
    B:P  =B24*B8   <- as written in B25  fmt #,##0
        values: B=2801.554659, C=2818.757924, D=2360.970752, E=2570.933528, F=2977.080511, G=2501.443053, H=3475.088482, I=3505.373051, J=1670.951635, K=154.4554157, L=190.2661206, M=-285.0407153, N=392.832971, O=464.0751025, P=392.832971
[27] A="Cost-effectiveness in multiples of cash transfers, before adjustments" [note]
    B:P  =B25/335   <- as written in B27  fmt #,##0.0
        values: B=8.362849728, C=8.414202758, D=7.047673887, E=7.674428443, F=8.886807496, G=7.466994189, H=10.37339846, I=10.46380015, J=4.987915328, K=0.4610609425, L=0.5679585691, M=-0.8508678069, N=1.172635734, O=1.385298813, P=1.172635734
[29] A="Adjustments for effects excluded from our core model"
[30] A="Environmental benefits" [note]
    B:P  entered values: B=0.005, C=0.005, D=0.005, E=0.005, F=0.005, G=0.005, H=0.005, I=0.005, J=0.005, K=0.005, L=0.005, M=0.005, N=0.005, O=0.005, P=0.005  fmt 0.0%
[31] A="Benefits for other crops" [note]
    B:P  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02  fmt 0%
[32] A="Year-to-year spillovers" [note]
    B:P  entered values: B=0.02, C=0.02, D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02  fmt 0%
[33] A="Spillovers to non-participants" [note]
    B:P  entered values: B=0.01, C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01  fmt 0%
[35] A="Total adjustment factor for excluded effects"
    B:P  =SUM(1, B30:B33)   <- as written in B35
        values: B=1.055, C=1.055, D=1.055, E=1.055, F=1.055, G=1.055, H=1.055, I=1.055, J=1.055, K=1.055, L=1.055, M=1.055, N=1.055, O=1.055, P=1.055
[37] A="Results after adjustments for excluded effects"
[39] A="Total units of value generated, before accounting for leverage/funging" [note]
    B:P  =if(B25>0, B25*B35, B25+(B25*(1-B35)))   <- as written in B39  fmt #,##0
        values: B=2955.640165, C=2973.78961, D=2490.824144, E=2712.334873, F=3140.819939, G=2639.022421, H=3666.218349, I=3698.168569, J=1762.853975, K=162.9504636, L=200.7307573, M=-269.363476, N=414.4387844, O=489.5992331, P=414.4387844
[40] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:P  =B39/B6   <- as written in B40  fmt 0.000
        values: B=0.02955640165, C=0.0297378961, D=0.02490824144, E=0.02712334873, F=0.03140819939, G=0.02639022421, H=0.03666218349, I=0.03698168569, J=0.01762853975, K=0.001629504636, L=0.002007307573, M=-0.00269363476, N=0.004144387844, O=0.004895992331, P=0.004144387844
[41] A="Cost-effectiveness in multiples of cash transfers, before accounting for leverage/funging" [note]
    B:P  =B39/335   <- as written in B41  fmt #,##0.0
        values: B=8.822806463, C=8.876983909, D=7.435295951, E=8.096522008, F=9.375581909, G=7.877678869, H=10.94393537, I=11.03930916, J=5.262250671, K=0.4864192943, L=0.5991962904, M=-0.8040700775, N=1.2371307, O=1.461490248, P=1.2371307
[43] A="Leverage/Funging adjustment" [note]
[45] A="Total expenditure attributable to different actors:"
[46] A="NGO"
    B:P  =B6   <- as written in B46  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000
[47] A="Other philanthropic actors"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[48] A="Domestic government"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[49] A="Total expenditure"
    B:P  =sum(B46:B48)   <- as written in B49  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000
[51] A="Upstream / downstream expenditure"
[52] A="Expenditure causally upstream of our donation" [note]
    B:P  =sum(B46:B47)   <- as written in B52  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000
[53] A="Expenditure causally downstream of our donation" [note]
    B:P  =B48   <- as written in B53  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[55] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[56] A="Domestic government" [note]
    B:P  entered values: B=0.0027, C=0.0027, D=0.0027, E=0.0027, F=0.0027, G=0.0027, H=0.0027, I=0.0027, J=0.0027, K=0.0027, L=0.0027, M=0.0027, N=0.0027, O=0.0027, P=0.0027  fmt 0.0000
[57] A="Other philanthropic actors" [note]
    B:P  entered values: B=0.0167, C=0.0167, D=0.0167, E=0.0167, F=0.0167, G=0.0167, H=0.0167, I=0.0167, J=0.0167, K=0.0167, L=0.0167, M=0.0167, N=0.0167, O=0.0167, P=0.0167  fmt 0.0000
[59] A="Probability of scenarios in absence of philanthropic funding"
[60] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[61] A="Scenario 2: Other philanthropic actors would replace philanthropic costs" [note]
    B:P  entered values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15  fmt 0%
[62] A="Scenario 3: Program would go unfunded" [note]
    B:P  =1-B60-B61   <- as written in B62  fmt 0%
        values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85
[64] A="What fraction of the program would still happen?"
[65] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:P  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1  fmt 0%
[66] A="Scenario 2: Other philanthropic actors would replace philanthropic costs" [note]
    B:P  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1  fmt 0%
[67] A="Scenario 3: Program would go unfunded" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[69] A="Expected change in amount of funding spent on Community Health Program by other actors in absence of philanthropic spending"
[70] A="Scenario 1: Government costs would replace philanthropic costs"
[71] A="Other philanthropic actors"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[72] A="Government financial costs"
    B:P  =sum(B46:B47)*B65   <- as written in B72  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000
[73] A="Government in-kind costs"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[75] A="Scenario 2: Other philanthropic actors would replace philanthropic costs"
[76] A="Other philanthropic actors"
    B:P  =sum(B46:B47)*B66   <- as written in B76  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000, G=100000, H=100000, I=100000, J=100000, K=100000, L=100000, M=100000, N=100000, O=100000, P=100000
[77] A="Government financial costs"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[78] A="Government in-kind costs"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[80] A="Scenario 3: Program would go unfunded" [note]
[81] A="Other philanthropic actors"
    B:P  =-B47   <- as written in B81  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[82] A="Government financial costs"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[83] A="Government in-kind costs"
    B:P  =-B48   <- as written in B83  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[85] A="Units of value generated by changes in amount of funding spent on Community Health Program by other actors in absence of philanthropic spending"
[86] A="Scenario 1: Government costs would replace philanthropic costs"
[87] A="Other philanthropic actors"
    B:P  =B71*B$40   <- as written in B87  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[88] A="Government financial costs"
    B:P  =B72*B$40   <- as written in B88  fmt #,##0
        values: B=2955.640165, C=2973.78961, D=2490.824144, E=2712.334873, F=3140.819939, G=2639.022421, H=3666.218349, I=3698.168569, J=1762.853975, K=162.9504636, L=200.7307573, M=-269.363476, N=414.4387844, O=489.5992331, P=414.4387844
[89] A="Government in-kind costs"
    B:P  =B73*B$40   <- as written in B89  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[91] A="Scenario 2: Other philanthropic actors would replace philanthropic costs"
[92] A="Other philanthropic actors"
    B:P  =B76*B$40   <- as written in B92  fmt #,##0
        values: B=2955.640165, C=2973.78961, D=2490.824144, E=2712.334873, F=3140.819939, G=2639.022421, H=3666.218349, I=3698.168569, J=1762.853975, K=162.9504636, L=200.7307573, M=-269.363476, N=414.4387844, O=489.5992331, P=414.4387844
[93] A="Government financial costs"
    B:P  =B77*B$40   <- as written in B93  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[94] A="Government in-kind costs"
    B:P  =B78*B$40   <- as written in B94  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[96] A="Scenario 3: Program would go unfunded"
[97] A="Other philanthropic actors"
    B:P  =B81*B$40   <- as written in B97  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[98] A="Government financial costs"
    B:P  =B82*B$40   <- as written in B98  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[99] A="Government in-kind costs"
    B:P  =B83*B$40   <- as written in B99  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[101] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of philanthropic spending"
[102] A="Scenario 1: Government costs would replace philanthropic costs"
[103] A="Other philanthropic actors"
    B:P  =-B71*B$57   <- as written in B103  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[104] A="Government financial costs"
    B:P  =-B72*B$56   <- as written in B104  fmt #,##0
        values: B=-270, C=-270, D=-270, E=-270, F=-270, G=-270, H=-270, I=-270, J=-270, K=-270, L=-270, M=-270, N=-270, O=-270, P=-270
[105] A="Government in-kind costs"
    B:P  =-B73*B$56   <- as written in B105  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[107] A="Scenario 2: Other philanthropic actors would replace philanthropic costs"
[108] A="Other philanthropic actors"
    B:P  =-B76*B$57   <- as written in B108  fmt #,##0
        values: B=-1670, C=-1670, D=-1670, E=-1670, F=-1670, G=-1670, H=-1670, I=-1670, J=-1670, K=-1670, L=-1670, M=-1670, N=-1670, O=-1670, P=-1670
[109] A="Government financial costs"
    B:P  =-B77*B$56   <- as written in B109  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[110] A="Government in-kind costs"
    B:P  =-B78*B$56   <- as written in B110  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[112] A="Scenario 3: Program would go unfunded"
[113] A="Other philanthropic actors"
    B:P  =-B81*B$57   <- as written in B113  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[114] A="Government financial costs"
    B:P  =-B82*B$56   <- as written in B114  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[115] A="Government in-kind costs"
    B:P  =-B83*B$56   <- as written in B115  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[117] A="Net units of value created by changes in spending by other actors in absence of philanthropic spending"
[118] A="Scenario 1: Government costs would replace philanthropic costs"
    B:P  =sum(B87:B89,B103:B105)   <- as written in B118  fmt #,##0
        values: B=2685.640165, C=2703.78961, D=2220.824144, E=2442.334873, F=2870.819939, G=2369.022421, H=3396.218349, I=3428.168569, J=1492.853975, K=-107.0495364, L=-69.26924273, M=-539.363476, N=144.4387844, O=219.5992331, P=144.4387844
[119] A="Scenario 2: Other philanthropic actors would replace philanthropic costs"
    B:P  =sum(B92:B94,B108:B110)   <- as written in B119  fmt #,##0
        values: B=1285.640165, C=1303.78961, D=820.8241435, E=1042.334873, F=1470.819939, G=969.0224211, H=1996.218349, I=2028.168569, J=92.85397494, K=-1507.049536, L=-1469.269243, M=-1939.363476, N=-1255.561216, O=-1180.400767, P=-1255.561216
[120] A="Scenario 3: Program would go unfunded"
    B:P  =sum(B97:B99,B113:B115)   <- as written in B120  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[122] A="Net units of value created by philanthropic spending"
[123] A="Scenario 1: Government costs would replace philanthropic costs"
    B:P  =(sum(B$46:B$47)/B$49)*B$39-B118   <- as written in B123  fmt #,##0
        values: B=270, C=270, D=270, E=270, F=270, G=270, H=270, I=270, J=270, K=270, L=270, M=270, N=270, O=270, P=270
[124] A="Scenario 2: Other philanthropic actors would replace philanthropic costs"
    B:P  =(sum(B$46:B$47)/B$49)*B$39-B119   <- as written in B124  fmt #,##0
        values: B=1670, C=1670, D=1670, E=1670, F=1670, G=1670, H=1670, I=1670, J=1670, K=1670, L=1670, M=1670, N=1670, O=1670, P=1670
[125] A="Scenario 3: Program would go unfunded"
    B:P  =(sum(B$46:B$47)/B$49)*B$39-B120   <- as written in B125  fmt #,##0
        values: B=2955.640165, C=2973.78961, D=2490.824144, E=2712.334873, F=3140.819939, G=2639.022421, H=3666.218349, I=3698.168569, J=1762.853975, K=162.9504636, L=200.7307573, M=-269.363476, N=414.4387844, O=489.5992331, P=414.4387844
[126] A="Overall"
    B:P  =sumproduct(B123:B125,B60:B62)   <- as written in B126  fmt #,##0
        values: B=2762.79414, C=2778.221168, D=2367.700522, E=2555.984642, F=2920.196948, G=2493.669058, H=3366.785597, I=3393.943283, J=1748.925879, K=389.0078941, L=421.1211437, M=21.54104544, N=602.7729668, O=666.6593481, P=602.7729668
[128] A="Results after leverage/funging"
[130] A="Total units of value generated by philanthropic spending, after accounting for leverage/funging"
    B:P  =B126   <- as written in B130  fmt #,##0
        values: B=2762.79414, C=2778.221168, D=2367.700522, E=2555.984642, F=2920.196948, G=2493.669058, H=3366.785597, I=3393.943283, J=1748.925879, K=389.0078941, L=421.1211437, M=21.54104544, N=602.7729668, O=666.6593481, P=602.7729668
[131] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:P  =B130/B6   <- as written in B131  fmt #,##0.000
        values: B=0.0276279414, C=0.02778221168, D=0.02367700522, E=0.02555984642, F=0.02920196948, G=0.02493669058, H=0.03366785597, I=0.03393943283, J=0.01748925879, K=0.003890078941, L=0.004211211437, M=0.0002154104544, N=0.006027729668, O=0.006666593481, P=0.006027729668
[132] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:P  =B131/(335/100000)   <- as written in B132  fmt #,##0.0
        values: B=8.247146687, C=8.293197517, D=7.067762752, E=7.6298049, F=8.717005816, G=7.443788233, H=10.05010626, I=10.13117398, J=5.220674265, K=1.161217594, L=1.257078041, M=0.06430162818, N=1.799322289, O=1.990027905, P=1.799322289
[133] A="% change in cost-effectiveness from leverage/funging"
    B:P  =(B132-B41)/B41   <- as written in B133  fmt 0%
        values: B=-0.06524678715, C=-0.0657640476, D=-0.04943087686, E=-0.05764414729, F=-0.07024375646, G=-0.0550784874, H=-0.081673464, I=-0.08226376912, J=-0.007900879164, K=1.387277001, L=1.097940293, M=-1.079970179, N=0.4544318471, O=0.3616429583, P=0.4544318471
```
