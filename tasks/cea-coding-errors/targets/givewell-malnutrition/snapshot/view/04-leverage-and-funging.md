# Leverage and funging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="ALIMA"
[2]
    B:C  ='Treatment change'!B1   <- as written in B2  fmt 0
        values: B=Niger, Dakoro and Mirriah departments, C=Nigeria, Kaita local government area, Ka…
[3] A="Number of children with MAM who change from no treatment to ALIMA, 2023-2025"
    B:C  ='Treatment change'!B22   <- as written in B3  fmt #,##0
        values: B=54403.01912, C=55075.72665
[4] A="Number of children with SAM who change from no treatment to ALIMA, 2023-2025"
    B:C  ='Treatment change'!B23   <- as written in B4  fmt #,##0
        values: B=16590.01191, C=64218.93529
[5] A="Number of children with MAM who change from government treatment to ALIMA, 2023-2025"
    B:C  ='Treatment change'!B24   <- as written in B5  fmt #,##0
        values: B=85490.45861, C=5969.397547
[6] A="Number of children with SAM who change from government treatment to ALIMA, 2023-2025"
    B:C  ='Treatment change'!B25   <- as written in B6  fmt #,##0
        values: B=45622.53274, C=10223.41628
[8] A="Government costs"
[9] A="Cost per child with GAM switching from no treatment to ALIMA" [note]
    B:C  ='Main CEA'!B93*0.33   <- as written in B9  fmt "$"#,##0.00
        values: B=12.84392416, C=13.61376104
[10] A="Cost per child with GAM switching from government treatment to ALIMA" [note]
    B  =B9*(average('Treatment effect'!$C$8/'Treatment effect'!$C$6,'Treatment effect'!$C$9/'Treatment effect'!$C$7)-1)   <- as written in B10  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.8940378582
    C  =C9*(average('Treatment effect'!$B$8/'Treatment effect'!$B$6,'Treatment effect'!$B$9/'Treatment effect'!$B$7)-1)   <- as written in C10  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.460900304
[13] A="Leverage/Funging adjustment" [note]
[14] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:C  ='Main CEA'!B88/B20   <- as written in B14  fmt #,##0.00
        values: B=0.03062254906, C=0.04099181085
[15] A="Total expenditure attributable to different actors:"
[16] A="ALIMA, annual" [note]
    B:C  =Costs!B10/3   <- as written in B16  fmt "$"#,##0
        values: B=2622054.973, C=1863125.373
[17] A="Domestic government, annual"
    B:C  =(sum(B3:B4)*B9+sum(B5:B6)*B10)/3   <- as written in B17  fmt "$"#,##0
        values: B=343016.3614, C=549235.036
[18] A="UNICEF, annual" [note]
    B:C  =(Costs!B6/Costs!B5*(1+Costs!B8)-Costs!B6)/3*((1-AVERAGE.WEIGHTED('Treatment change'!B10:B11,'Treatment change'!B22:B23))*1.1)   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  fmt "$"#,##0
        values: B=885132.9439, C=999882.5511
[19] A="Other philanthropic funders" [note]
    B:C  =Costs!B6   <- as written in B19  fmt "$"#,##0
        values: B=690666, C=711622.4
[20] A="Total expenditure, annual"
    B:C  =sum(B16:B19)   <- as written in B20  fmt "$"#,##0
        values: B=4540870.279, C=4123865.36
[22] A="Upstream / downstream expenditure"
[23] A="Expenditure causally upstream of our donation" [note]
    B:C  =B16   <- as written in B23  fmt "$"#,##0
        values: B=2622054.973, C=1863125.373
[24] A="Expenditure causally downstream of our donation" [note]
    B:C  =sum(B17:B19)   <- as written in B24  fmt "$"#,##0
        values: B=1918815.305, C=2260739.987
[26] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[27] A="Domestic government" [note]
    B:C  entered values: B=0.005071038557, C=0.005071038557  fmt 0.00000
[28] A="UNICEF" [note]
    B:C  =0.01516   <- as written in B28  fmt 0.00000
        values: B=0.01516, C=0.01516
[29] A="Other philanthropic funders" [note]
    B:C  =average($B$14,$C$14)*0.5   <- as written in B29  fmt 0.00000
        values: B=0.01790358998, C=0.01790358998
[31] A="Probability of scenarios in absence of ALIMA's spending"
[32] A="Scenario 1: Government costs would replace ALIMA's costs" [note]
    B:C  entered values: B=0, C=0  fmt 0%
[33] A="Scenario 2: Other philanthropic funders would replace ALIMA's costs" [note]
    B:C  entered values: B=0.25, C=0.25  fmt 0%
[34] A="Scenario 3: Distributions would go unfunded" [note]
    B:C  =1-B33   <- as written in B34  fmt 0%
        values: B=0.75, C=0.75
[36] A="What fraction of the program would still happen?"
[37] A="Scenario 1: Government costs would replace ALIMA's costs"
    B:C  entered values: B=1, C=1  fmt 0%
[38] A="Scenario 2: Other philanthropic funders would replace ALIMA's costs"
    B:C  entered values: B=1, C=1  fmt 0%
[39] A="Scenario 3: Distributions would go unfunded"
    B:C  entered values: B=0, C=0  fmt 0%
[41] A="Expected change in amount of funding spent on the program by other actors in absence of ALIMA's spending"
[42] A="Scenario 1: Government costs would replace ALIMA's costs"
[43] A="Government spending"
    B:C  =B23   <- as written in B43  fmt "$"#,##0
        values: B=2622054.973, C=1863125.373
[44] A="UNICEF"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[45] A="Other philanthropic funders spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[47] A="Scenario 2: Other philanthropic funders would replace ALIMA's costs" [note]
[48] A="Government spending"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[49] A="UNICEF"
    B:C  entered values: B=0, C=0  fmt "$"#,##0
[50] A="Other philanthropic funders spending"
    B:C  =B23   <- as written in B50  fmt "$"#,##0
        values: B=2622054.973, C=1863125.373
[52] A="Scenario 3: Distributions would go unfunded"
[53] A="Government spending"
    B:C  =-B17   <- as written in B53  fmt "$"#,##0
        values: B=-343016.3614, C=-549235.036
[54] A="UNICEF"
    B:C  =-B18   <- as written in B54  fmt "$"#,##0
        values: B=-885132.9439, C=-999882.5511
[55] A="Other philanthropic funders spending"
    B:C  =-B19   <- as written in B55  fmt "$"#,##0
        values: B=-690666, C=-711622.4
[57] A="Units of value generated by changes in amount of funding spent on the program by other actors in absence of ALIMA's spending"
[58] A="Scenario 1: Government costs would replace philanthropic costs"
[59] A="Government spending"
    B:C  =B43*B14   <- as written in B59  fmt #,##0
        values: B=80294.00706, C=76372.88289
[60] A="UNICEF"
    B:C  =B44*B14   <- as written in B60  fmt #,##0
        values: B=0, C=0
[61] A="Other philanthropic funders spending"
    B:C  =B45*B14   <- as written in B61  fmt #,##0
        values: B=0, C=0
[63] A="Scenario 2: Other philanthropic funders costs would replace philanthropic costs"
[64] A="Government spending"
    B:C  =B48*B14   <- as written in B64  fmt #,##0
        values: B=0, C=0
[65] A="UNICEF"
    B:C  =B49*B14   <- as written in B65  fmt #,##0
        values: B=0, C=0
[66] A="Other philanthropic funders spending"
    B:C  =B50*B14   <- as written in B66  fmt #,##0
        values: B=80294.00706, C=76372.88289
[68] A="Scenario 3: Distributions would go unfunded"
[69] A="Government spending"
    B:C  =B53*B14   <- as written in B69  fmt #,##0
        values: B=-10504.03536, C=-22514.13871
[70] A="UNICEF"
    B:C  =B54*B14   <- as written in B70  fmt #,##0
        values: B=-27105.027, C=-40986.9964
[71] A="Other philanthropic funders spending"
    B:C  =B55*B14   <- as written in B71  fmt #,##0
        values: B=-21149.95347, C=-29170.69082
[73] A="Units of value generated by changes in amount of funding spent on counterfactual programs by other actors in absence of ALIMA's spending"
[74] A="Scenario 1: Government costs would replace philanthropic costs"
[75] A="Government spending"
    B:C  =-B43*B27   <- as written in B75  fmt #,##0
        values: B=-13296.54187, C=-9447.980604
[76] A="UNICEF"
    B:C  =-B44*B28   <- as written in B76  fmt #,##0
        values: B=0, C=0
[77] A="Other philanthropic funders spending"
    B:C  =-B45*B29   <- as written in B77  fmt #,##0
        values: B=0, C=0
[79] A="Scenario 2: Other philanthropic funders costs would replace philanthropic costs"
[80] A="Government spending"
    B:C  =-B48*B27   <- as written in B80  fmt #,##0
        values: B=0, C=0
[81] A="UNICEF"
    B:C  =-B49*B28   <- as written in B81  fmt #,##0
        values: B=0, C=0
[82] A="Other philanthropic funders spending"
    B:C  =-B50*B29   <- as written in B82  fmt #,##0
        values: B=-46944.19714, C=-33356.63276
[84] A="Scenario 3: Distributions would go unfunded"
[85] A="Government spending"
    B:C  =-B53*B27   <- as written in B85  fmt #,##0
        values: B=1739.449194, C=2785.192044
[86] A="UNICEF"
    B:C  =-B54*B28   <- as written in B86  fmt #,##0
        values: B=13418.61543, C=15158.21947
[87] A="Other philanthropic funders spending"
    B:C  =-B55*B29   <- as written in B87  fmt #,##0
        values: B=12365.40087, C=12740.59567
[89] A="Net units of value created by changes in spending by other actors in absence of ALIMA's spending"
[90] A="Scenario 1: Government costs would replace philanthropic costs"
    B:C  =sum(B59:B61,B75:B77)   <- as written in B90  fmt #,##0
        values: B=66997.46519, C=66924.90228
[91] A="Scenario 2: Government financial costs would stay the same"
    B:C  =sum(B64:B66,B80:B82)   <- as written in B91  fmt #,##0
        values: B=33349.80992, C=43016.25013
[92] A="Scenario 3: Distributions would go unfunded"
    B:C  =sum(B69:B71,B85:B87)   <- as written in B92  fmt #,##0
        values: B=-31235.55033, C=-61987.81874
[94] A="Net units of value created by ALIMA's spending"
[95] A="Scenario 1: Government costs would replace philanthropic costs"
    B:C  =(B$16/B$20)*'Main CEA'!B88-B90   <- as written in B95  fmt #,##0
        values: B=13296.54187, C=9447.980604
[96] A="Scenario 2: Other philanthropic funders costs would replace philanthropic costs"
    B:C  =(B$16/B$20)*'Main CEA'!B88-B91   <- as written in B96  fmt #,##0
        values: B=46944.19714, C=33356.63276
[97] A="Scenario 3: Distributions would go unfunded"
    B:C  =(B$16/B$20)*'Main CEA'!B88-B92   <- as written in B97  fmt #,##0
        values: B=111529.5574, C=138360.7016
[98] A="Overall"
    B:C  =sumproduct(B32:B34,B95:B97)   <- as written in B98  fmt #,##0
        values: B=95383.21732, C=112109.6844
[100] A="Results after leverage / funging adjustment"
[102] A="Total units of value generated, after accounting for leverage/funging"
    B:C  =B98   <- as written in B102  fmt #,##0
        values: B=95383.21732, C=112109.6844
[103] A="Units of value generated per dollar spent by ALIMA"
    B:C  =B102/B16   <- as written in B103  fmt #,##0.0000
        values: B=0.03637727595, C=0.06017291483
[105] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:C  =B103/(33.5/10000)   <- as written in B105  fmt #,##0.0
        values: B=10.85888834, C=17.96206413
[107] A="% costs shouldered by different actors"
[108] A="ALIMA, annual"
    B:C  =B16/B$20   <- as written in B108  fmt 0.0%
        values: B=0.5774344591, C=0.4517910287
[109] A="Domestic government, annual"
    B:C  =B17/B$20   <- as written in B109  fmt 0.0%
        values: B=0.07553978431, C=0.1331845218
[110] A="UNICEF, annual"
    B:C  =B18/B$20   <- as written in B110  fmt 0.0%
        values: B=0.1949258379, C=0.2424624627
[111] A="Other philanthropic funders spending, annual"
    B:C  =B19/B$20   <- as written in B111  fmt 0.0%
        values: B=0.1520999187, C=0.1725619868
[112] A="Total expenditure, annual"
    B:C  =sum(B108:B111)   <- as written in B112  fmt 0.0%
        values: B=1, C=1
```
