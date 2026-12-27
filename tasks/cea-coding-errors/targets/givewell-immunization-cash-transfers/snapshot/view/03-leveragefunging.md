# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Group:"
    B:C  ='CEA Main'!B1   <- as written in B1
        values: B=High coverage districts, C=Low coverage districts
[3] A="Costs of ZM alone and ZM with mCCTs"
[4] A="Percent of non-incentive costs due to ZM"
    B:C  =Costs!B21   <- as written in B4  fmt 0%
        values: B=0.6, C=0.6
[5] A="Total additional (non-incentive) costs per each infant enrolled"
    B:C  =Costs!B28   <- as written in B5  fmt "$"#,##0.00
        values: B=2.824339887, C=7.36927975
[6] A="Cost of the program per enrolled infant (current USD), ZM"
    B:C  =Costs!B29   <- as written in B6  fmt "$"#,##0.00
        values: B=2.824339887, C=3.078558767
[7] A="Cost of the program per enrolled infant (current USD), marginal cost of adding mCCTs"
    B:C  =Costs!B30+Costs!B15   <- as written in B7  fmt "$"#,##0.00
        values: B=0, C=8.086265417
[9] A="Cost-effectiveness of ZM alone and ZM with mCCTs"
[10] A="Total units of value from ZM (ZM vs. no ZM)"
    B:C  =('CEA Main'!B24/'CEA Main'!B26)*('CEA Main'!B31+'CEA Main'!B34+'CEA Main'!B36)*(1+'CEA Main'!B42)*(1+'CEA Main'!B43)   <- as written in B10  fmt #,##0
        values: B=34.82793981, C=59.53959082
[11] A="Total units of value from ZM + mCCTs"
    B:C  ='CEA Main'!B45   <- as written in B11  fmt #,##0
        values: B=34.82793981, C=211.7754861
[12] A="Total cost of ZM alone" [note]
    B:C  =(B6*'CEA Main'!B7)+(sum('CEA Main'!B51:B52)*average('Effect size - ZM'!B20:B25)*'CEA Main'!B7)   <- as written in B12  fmt "$"#,##0
        values: B=2277.765656, C=2355.141306
[13] A="Marginal cost to government of additional vaccinations from ZM alone"
    B:C  ='CEA Main'!B51*average('Effect size - ZM'!B20:B25)*'CEA Main'!B7   <- as written in B13  fmt "$"#,##0
        values: B=361.9741338, C=397.1610322
[14] A="Marginal cost to Gavi of additional vaccinations from ZM alone"
    B:C  ='CEA Main'!B52*average('Effect size - ZM'!B20:B25)*'CEA Main'!B7   <- as written in B14  fmt "$"#,##0
        values: B=442.4128302, C=485.4190393
[15] A="Units of value generated per dollar spent, before accounting for leverage/funging, ZM alone"
    B:C  =B10/B19   <- as written in B15  fmt #,##0.000
        values: B=0.02363814544, C=0.04043267567
[16] A="Units of value generated per dollar spent, before accounting for leverage/funging, ZM with mCCTs"
    B:C  =B11/B21   <- as written in B16  fmt #,##0.000
        values: B=0.02363814544, C=0.03965499355
[18] A="Total expenditure attributable to different actors"
[19] A="IRD, ZM"
    B:C  =B6*'CEA Main'!B7   <- as written in B19  fmt "$"#,##0
        values: B=1473.378692, C=1472.561235
[20] A="IRD, mCCTs"
    B:C  =B7*'CEA Main'!B7   <- as written in B20  fmt "$"#,##0
        values: B=0, C=3867.888154
[21] A="IRD, total"
    B:C  ='CEA Main'!B53   <- as written in B21  fmt "$"#,##0
        values: B=1473.378692, C=5340.449389
[22] A="Domestic government, ZM"
    B:C  =B13   <- as written in B22  fmt "$"#,##0
        values: B=361.9741338, C=397.1610322
[23] A="Domestic government, mCCTs"
    B:C  ='CEA Main'!B51*average('Effect size - mCCTs'!B58:B63)*'CEA Main'!B7   <- as written in B23  fmt "$"#,##0
        values: B=0, C=625.8704213
[24] A="Domestic government, total"
    B:C  ='CEA Main'!B54   <- as written in B24  fmt "$"#,##0
        values: B=361.9741338, C=1023.031453
[25] A="Gavi, ZM"
    B:C  =B14   <- as written in B25  fmt "$"#,##0
        values: B=442.4128302, C=485.4190393
[26] A="Gavi, mCCTs"
    B:C  ='CEA Main'!B52*average('Effect size - mCCTs'!B58:B63)*'CEA Main'!B7   <- as written in B26  fmt "$"#,##0
        values: B=0, C=764.9527372
[27] A="Gavi, total"
    B:C  ='CEA Main'!B55   <- as written in B27  fmt "$"#,##0
        values: B=442.4128302, C=1250.371776
[29] A="Upstream / downstream expenditure"
[30] A="Expenditure causally upstream of our donation, ZM" [note]
    B:C  =B19   <- as written in B30  fmt "$"#,##0
        values: B=1473.378692, C=1472.561235
[31] A="Expenditure causally upstream of our donation, mCCTs" [note]
    B:C  =B20   <- as written in B31  fmt "$"#,##0
        values: B=0, C=3867.888154
[32] A="Expenditure causally upstream of our donation, total" [note]
    B:C  =B21   <- as written in B32  fmt "$"#,##0
        values: B=1473.378692, C=5340.449389
[33] A="Expenditure causally downstream of our donation, domestic government" [note]
    B:C  =B24   <- as written in B33  fmt "$"#,##0
        values: B=361.9741338, C=1023.031453
[34] A="Expenditure causally downstream of our donation, Gavi" [note]
    B:C  =B27   <- as written in B34  fmt "$"#,##0
        values: B=442.4128302, C=1250.371776
[35] A="Expenditure causally downstream of our donation" [note]
    B:C  =sum(B24,B27)   <- as written in B35  fmt "$"#,##0
        values: B=804.386964, C=2273.40323
[37] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[38] A="Domestic government" [note]
    B:C  entered values: B=0.00507, C=0.00507  fmt 0.0000
[39] A="Gavi" [note]
    B:C  entered values: B=0.007, C=0.007  fmt 0.0000
[41] A="Probability of scenarios in absence of IRD's spending"
[42] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B  entered values: B=0.1  fmt 0%
    C  =$B42   <- as written in C42  fmt 0%
        values: C=0.1
[43] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B  entered values: B=0.05  fmt 0%
    C  =$B43   <- as written in C43  fmt 0%
        values: C=0.05
[44] A="Scenario 3: Government financial costs would stay the same"
    B  entered values: B=0  fmt 0%
    C  =$B44   <- as written in C44  fmt 0%
        values: C=0
[45] A="Scenario 4: Distributions would go unfunded"
    B  =1-sum(B42:B44)   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C  =$B45   <- as written in C45  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.85
[47] A="What fraction of the program would still happen?"
[48] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B  entered values: B=1  fmt 0%
    C  =$B48   <- as written in C48  fmt 0%
        values: C=1
[49] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B  entered values: B=1  fmt 0%
    C  =$B49   <- as written in C49  fmt 0%
        values: C=1
[50] A="Scenario 3: Government financial costs would stay the same"
    B  entered values: B=0  fmt 0%
    C  =$B50   <- as written in C50  fmt 0%
        values: C=0
[51] A="Scenario 4: Distributions would go unfunded"
    B  entered values: B=0  fmt 0%
    C  =$B51   <- as written in C51  fmt 0%
        values: C=0
[53] A="Expected change in amount of funding spent on the program by other actors in absence of IRD's spending"
[54] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
[55] A="Government spending"
    B:C  =B19*B48   <- as written in B55  fmt "$"#,##0
        values: B=1473.378692, C=1472.561235
[56] A="Gavi spending"
    B  =B48*(B25-B27)   <- as written in B56  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =-C26   <- as written in C56  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=-764.9527372
[58] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
[59] A="Government spending"
    B:C  =B49*B32   <- as written in B59  fmt "$"#,##0
        values: B=1473.378692, C=5340.449389
[60] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[62] A="Scenario 3: Government financial costs would stay the same"
[63] A="Government spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[64] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[66] A="Scenario 4: Distributions would go unfunded"
[67] A="Government spending"
    B:C  =-B33   <- as written in B67  fmt "$"#,##0
        values: B=-361.9741338, C=-1023.031453
[68] A="Gavi spending"
    B:C  =-B34   <- as written in B68  fmt "$"#,##0
        values: B=-442.4128302, C=-1250.371776
[70] A="Units of value generated by changes in amount of funding spent on the program by other actors in absence of IRD's spending"
[71] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
[72] A="Government spending"
    B:C  =B55*B15   <- as written in B72  fmt #,##0.0
        values: B=34.82793981, C=59.53959082
[73] A="Gavi spending"
    B  =B56*B15   <- as written in B73  fmt #,##0.0
        values: B=0
    C  entered values: C=0  fmt #,##0.0
[75] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
[76] A="Government spending"
    B:C  =B59*B16   <- as written in B76  fmt #,##0.0
        values: B=34.82793981, C=211.7754861
[77] A="Gavi spending"
    B:C  =B60*B16   <- as written in B77  fmt #,##0.0
        values: B=0, C=0
[79] A="Scenario 3: Government financial costs would stay the same"
[80] A="Government spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[81] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[83] A="Scenario 4: Distributions would go unfunded"
[84] A="Government spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[85] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[87] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of IRD's spending"
[88] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
[89] A="Government spending"
    B:C  =-B55*B38   <- as written in B89  fmt #,##0.0
        values: B=-7.470029968, C=-7.465885461
[90] A="Gavi spending"
    B:C  =-B56*B39   <- as written in B90  fmt #,##0.0
        values: B=0, C=5.35466916
[92] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
[93] A="Government spending"
    B:C  =-B59*B38   <- as written in B93  fmt #,##0.0
        values: B=-7.470029968, C=-27.0760784
[94] A="Gavi spending"
    B:C  =-B60*B39   <- as written in B94  fmt #,##0.0
        values: B=0, C=0
[96] A="Scenario 3: Government financial costs would stay the same"
[97] A="Government spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[98] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[100] A="Scenario 4: Distributions would go unfunded"
[101] A="Government spending"
    B:C  =-B67*B38   <- as written in B101  fmt #,##0.0
        values: B=1.835208858, C=5.186769469
[102] A="Gavi spending"
    B:C  =-B68*B39   <- as written in B102  fmt #,##0.0
        values: B=3.096889811, C=8.752602435
[104] A="Net units of value created by changes in spending by other actors in absence of IRD's spending"
[105] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B:C  =-sum(B72:B73,B89:B90)   <- as written in B105  fmt #,##0.0
        values: B=-27.35790984, C=-57.42837452
[106] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B:C  =-sum(B76:B77,B93:B94)   <- as written in B106  fmt #,##0.0
        values: B=-27.35790984, C=-184.6994077
[107] A="Scenario 3: Government financial costs would stay the same"
    B:C  =-sum(B80:B81,B97:B98)   <- as written in B107  fmt #,##0.0
        values: B=0, C=0
[108] A="Scenario 4: Distributions would go unfunded"
    B:C  =-sum(B84:B85,B101:B102)   <- as written in B108  fmt #,##0.0
        values: B=-4.93209867, C=-13.9393719
[110] A="Net units of value created by IRD's spending"
[111] A="Units of value created by IRD's spending before leverage/funging"
    B:C  =B11   <- as written in B111  fmt #,##0.0
        values: B=34.82793981, C=211.7754861
[112] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B:C  =B105*B42   <- as written in B112  fmt #,##0.0
        values: B=-2.735790984, C=-5.742837452
[113] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B:C  =B106*B43   <- as written in B113  fmt #,##0.0
        values: B=-1.367895492, C=-9.234970385
[114] A="Scenario 3: Government financial costs would stay the same"
    B:C  =B107*B44   <- as written in B114  fmt #,##0.0
        values: B=0, C=0
[115] A="Scenario 4: Distributions would go unfunded"
    B:C  =B108*B45   <- as written in B115  fmt #,##0.0
        values: B=-4.192283869, C=-11.84846612
[116] A="Overall"
    B:C  =SUM(B111:B115)   <- as written in B116  fmt #,##0.0
        values: B=26.53196946, C=184.9492121
[118] A="Total units of value generated, after accounting for leverage/funging"
    B:C  =B116   <- as written in B118  fmt #,##0.0
        values: B=26.53196946, C=184.9492121
[119] A="Units of value generated per dollar spent by IRD"
    B:C  =B118/B21   <- as written in B119  fmt #,##0.0000
        values: B=0.01800756968, C=0.03463176948
[121] A="Cost-effectiveness after accounting for leverage/funging, by group (x cash)" [note]
    B:C  =B119/0.00335   <- as written in B121  fmt 0.0
        values: B=5.375393934, C=10.33784163
[123] A="Cost effectiveness, after leverage/funging (x cash)" [note]
    B  =sum(B118:C118)/sum(B21:C21)/0.00335   <- as written in B123  fmt #,##0.0
        values: B=9.264793619
```
