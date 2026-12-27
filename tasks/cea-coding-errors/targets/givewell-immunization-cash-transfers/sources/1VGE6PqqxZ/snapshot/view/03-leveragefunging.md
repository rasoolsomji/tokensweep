# Leveragefunging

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
        values: B=1.253844989, C=4.053369788
[6] A="Cost of the program per enrolled infant (current USD), ZM"
    B:C  =Costs!B29   <- as written in B6  fmt "$"#,##0.00
        values: B=1.253844989, C=1.323503043
[7] A="Cost of the program per enrolled infant (current USD), marginal cost of adding mCCTs"
    B:C  =Costs!B30+Costs!B15   <- as written in B7  fmt "$"#,##0.00
        values: B=0, C=8.181370142
[9] A="Cost-effectiveness of ZM alone and ZM with mCCTs"
[10] A="Total units of value from ZM (ZM vs. no ZM)"
    B:C  =('CEA Main'!B24/'CEA Main'!B26)*('CEA Main'!B31+'CEA Main'!B34+'CEA Main'!B36)*(1+'CEA Main'!B42)*(1+'CEA Main'!B43)   <- as written in B10  fmt #,##0
        values: B=31.41118019, C=25.54656123
[11] A="Total cost of ZM alone" [note]
    B:C  entered values: B=1673.068329, C=893.0685899  fmt "$"#,##0
[12] A="Marginal cost to government of additional vaccinations from ZM alone"
    B:C  entered values: B=371.018488, C=209.3813258  fmt "$"#,##0
[13] A="Marginal cost to Gavi of additional vaccinations from ZM alone"
    B:C  entered values: B=453.4670409, C=255.9105093  fmt "$"#,##0
[14] A="Units of value generated per dollar spent, before accounting for leverage/funging, ZM alone"
    B:C  =B10/B11   <- as written in B14  fmt 0.00000
        values: B=0.01877459495, C=0.02860537424
[15] A="Units of value generated per dollar spent, before accounting for leverage/funging, ZM with mCCTs"
    B:C  ='CEA Main'!B59   <- as written in B15  fmt #,##0.00000
        values: B=0.01877459495, C=0.02577306316
[17] A="Total expenditure attributable to different actors"
[18] A="IRD, ZM"
    B:C  =B6*'CEA Main'!B7   <- as written in B18  fmt "$"#,##0
        values: B=848.5827997, C=427.7767549
[19] A="IRD, mCCTs"
    B:C  =B7*'CEA Main'!B7   <- as written in B19  fmt "$"#,##0
        values: B=0, C=2644.345993
[20] A="IRD, total"
    B:C  ='CEA Main'!B53   <- as written in B20  fmt "$"#,##0
        values: B=848.5827997, C=3072.122748
[21] A="Domestic government, ZM"
    B:C  =B12   <- as written in B21  fmt "$"#,##0
        values: B=371.018488, C=209.3813258
[22] A="Domestic government, mCCTs"
    B:C  entered values: B=0, C=447.6318951  fmt "$"#,##0
[23] A="Domestic government, total"
    B:C  ='CEA Main'!B54   <- as written in B23  fmt "$"#,##0
        values: B=371.018488, C=657.0132208
[24] A="Gavi, ZM"
    B:C  =B13   <- as written in B24  fmt "$"#,##0
        values: B=453.4670409, C=255.9105093
[25] A="Gavi, mCCTs"
    B:C  entered values: B=0, C=547.1056495  fmt "$"#,##0
[26] A="Gavi, total"
    B:C  ='CEA Main'!B55   <- as written in B26  fmt "$"#,##0
        values: B=453.4670409, C=803.0161588
[28] A="Upstream / downstream expenditure"
[29] A="Expenditure causally upstream of our donation, ZM" [note]
    B:C  =B18   <- as written in B29  fmt "$"#,##0
        values: B=848.5827997, C=427.7767549
[30] A="Expenditure causally upstream of our donation, mCCTs" [note]
    B:C  =B19   <- as written in B30  fmt "$"#,##0
        values: B=0, C=2644.345993
[31] A="Expenditure causally upstream of our donation, total" [note]
    B:C  =B20   <- as written in B31  fmt "$"#,##0
        values: B=848.5827997, C=3072.122748
[32] A="Expenditure causally downstream of our donation, domestic government" [note]
    B:C  =B23   <- as written in B32  fmt "$"#,##0
        values: B=371.018488, C=657.0132208
[33] A="Expenditure causally downstream of our donation, Gavi" [note]
    B:C  =B26   <- as written in B33  fmt "$"#,##0
        values: B=453.4670409, C=803.0161588
[34] A="Expenditure causally downstream of our donation" [note]
    B:C  =sum(B23,B26)   <- as written in B34  fmt "$"#,##0
        values: B=824.4855288, C=1460.02938
[36] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[37] A="Domestic government" [note]
    B:C  entered values: B=0.00499, C=0.00499  fmt 0.0000
[38] A="Gavi" [note]
    B:C  entered values: B=0.01799, C=0.01799  fmt 0.0000
[40] A="Probability of scenarios in absence of New Incentives' spending"
[41] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B  entered values: B=0.1  fmt 0%
    C  =$B41   <- as written in C41  fmt 0%
        values: C=0.1
[42] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B  entered values: B=0.05  fmt 0%
    C  =$B42   <- as written in C42  fmt 0%
        values: C=0.05
[43] A="Scenario 3: Government financial costs would stay the same"
    B  entered values: B=0  fmt 0%
    C  =$B43   <- as written in C43  fmt 0%
        values: C=0
[44] A="Scenario 4: Distributions would go unfunded"
    B  =1-sum(B41:B43)   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C  =$B44   <- as written in C44  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.85
[46] A="What fraction of the program would still happen?"
[47] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B  entered values: B=1  fmt 0%
    C  =$B47   <- as written in C47  fmt 0%
        values: C=1
[48] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B  entered values: B=1  fmt 0%
    C  =$B48   <- as written in C48  fmt 0%
        values: C=1
[49] A="Scenario 3: Government financial costs would stay the same"
    B  entered values: B=0  fmt 0%
    C  =$B49   <- as written in C49  fmt 0%
        values: C=0
[50] A="Scenario 4: Distributions would go unfunded"
    B  entered values: B=0  fmt 0%
    C  =$B50   <- as written in C50  fmt 0%
        values: C=0
[52] A="Expected change in amount of funding spent on the program by other actors in absence of IRD's spending"
[53] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
[54] A="Government spending"
    B:C  =B47*(B29-(B23-B21))   <- as written in B54  fmt "$"#,##0
        values: B=848.5827997, C=-19.85514018
[55] A="Gavi spending"
    B:C  =B47*(B24-B26)   <- as written in B55  fmt "$"#,##0
        values: B=0, C=-547.1056495
[57] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
[58] A="Government spending"
    B:C  =B48*B31   <- as written in B58  fmt "$"#,##0
        values: B=848.5827997, C=3072.122748
[59] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[61] A="Scenario 3: Government financial costs would stay the same"
[62] A="Government spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[63] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[65] A="Scenario 4: Distributions would go unfunded"
[66] A="Government spending"
    B:C  =-B32   <- as written in B66  fmt "$"#,##0
        values: B=-371.018488, C=-657.0132208
[67] A="Gavi spending"
    B:C  =-B33   <- as written in B67  fmt "$"#,##0
        values: B=-453.4670409, C=-803.0161588
[69] A="Units of value generated by changes in amount of funding spent on the program by other actors in absence of IRD's spending"
[70] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
[71] A="Government spending"
    B:C  =B54*B14   <- as written in B71  fmt #,##0.0
        values: B=15.93179834, C=-0.5679637155
[72] A="Gavi spending"
    B:C  =B55*B14   <- as written in B72  fmt #,##0.0
        values: B=0, C=-15.65016185
[74] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
[75] A="Government spending"
    B:C  =B58*B15   <- as written in B75  fmt #,##0.0
        values: B=15.93179834, C=79.17801363
[76] A="Gavi spending"
    B:C  =B59*B15   <- as written in B76  fmt #,##0.0
        values: B=0, C=0
[78] A="Scenario 3: Government financial costs would stay the same"
[79] A="Government spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[80] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[82] A="Scenario 4: Distributions would go unfunded"
[83] A="Government spending"
    B:C  =B66*B15   <- as written in B83  fmt #,##0.0
        values: B=-6.96572183, C=-16.93324324
[84] A="Gavi spending"
    B:C  =B67*B15   <- as written in B84  fmt #,##0.0
        values: B=-8.513660015, C=-20.69618618
[86] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of IRD's spending"
[87] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
[88] A="Government spending"
    B:C  =-B54*B37   <- as written in B88  fmt #,##0.0
        values: B=-4.23442817, C=0.09907714952
[89] A="Gavi spending"
    B:C  =-B55*B38   <- as written in B89  fmt #,##0.0
        values: B=0, C=9.842430635
[91] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
[92] A="Government spending"
    B:C  =-B58*B37   <- as written in B92  fmt #,##0.0
        values: B=-4.23442817, C=-15.32989251
[93] A="Gavi spending"
    B:C  =-B59*B38   <- as written in B93  fmt #,##0.0
        values: B=0, C=0
[95] A="Scenario 3: Government financial costs would stay the same"
[96] A="Government spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[97] A="Gavi spending"
    B:C  entered values: B=0, C=0  fmt #,##0.0
[99] A="Scenario 4: Distributions would go unfunded"
[100] A="Government spending"
    B:C  =-B66*B37   <- as written in B100  fmt #,##0.0
        values: B=1.851382255, C=3.278495972
[101] A="Gavi spending"
    B:C  =-B67*B38   <- as written in B101  fmt #,##0.0
        values: B=8.157872065, C=14.4462607
[103] A="Net units of value created by changes in spending by other actors in absence of IRD's spending"
[104] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B:C  =sum(B71:B72,B88:B89)   <- as written in B104  fmt #,##0.0
        values: B=11.69737017, C=-6.276617783
[105] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B:C  =sum(B75:B76,B92:B93)   <- as written in B105  fmt #,##0.0
        values: B=11.69737017, C=63.84812112
[106] A="Scenario 3: Government financial costs would stay the same"
    B:C  =sum(B79:B80,B96:B97)   <- as written in B106  fmt #,##0.0
        values: B=0, C=0
[107] A="Scenario 4: Distributions would go unfunded"
    B:C  =sum(B83:B84,B100:B101)   <- as written in B107  fmt #,##0.0
        values: B=-5.470127525, C=-19.90467275
[109] A="Net units of value created by IRD's spending"
[110] A="Scenario 1: Government costs would replace IRD's ZM costs (but not mCCT costs)"
    B:C  =B$20*B$15-B104   <- as written in B110  fmt #,##0.0
        values: B=4.23442817, C=85.45463141
[111] A="Scenario 2: Government costs would replace IRD's ZM and mCCT costs"
    B:C  =B$20*B$15-B105   <- as written in B111  fmt #,##0.0
        values: B=4.23442817, C=15.32989251
[112] A="Scenario 3: Government financial costs would stay the same"
    B:C  =B$20*B$15-B106   <- as written in B112  fmt #,##0.0
        values: B=15.93179834, C=79.17801363
[113] A="Scenario 4: Distributions would go unfunded"
    B:C  =B$20*B$15-B107   <- as written in B113  fmt #,##0.0
        values: B=21.40192587, C=99.08268638
[114] A="Overall"
    B:C  =sumproduct(B110:B113,B41:B44)   <- as written in B114  fmt #,##0.0
        values: B=18.82680121, C=93.53224119
[116] A="Total units of value generated, after accounting for leverage/funging"
    B:C  =B114   <- as written in B116  fmt #,##0.0
        values: B=18.82680121, C=93.53224119
[117] A="Units of value generated per dollar spent by New Incentives"
    B:C  =B116/B20   <- as written in B117  fmt #,##0.0000
        values: B=0.02218616878, C=0.03044547658
[119] A="Cost-effectiveness after accounting for leverage/funging, by group"
    B:C  =B117/0.00344   <- as written in B119  fmt 0.0
        values: B=6.449467667, C=8.850429239
[121] A="Cost effectiveness, after leverage/funging"
    B  =sum(B116:C116)/sum(B20:C20)/0.00344   <- as written in B121  fmt #,##0.0
        values: B=8.330774124
```
