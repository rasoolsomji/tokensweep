# GiveDirectly

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cash Transfers - GiveDirectly" | B="Active"
[3] A="Size of transfer"
[4] A="Arbitrary donation size"
    B  entered values: B=100000  fmt "$"#,##0
[5] A="Transfers as a percentage of total cost" [note]
    B  entered values: B=0.83  fmt 0%
[6] A="Total funding available for cash transfers out of hypothetical donation"
    B  =B4*B5   <- as written in B6  fmt "$"#,##0
        values: B=83000
[7] A="Total size of transfer per household (nominal USD)" [note]
    B  entered values: B=1000  fmt "$"#,##0
[8] A="Average household size" [note]
    B  entered values: B=4.7  fmt #,##0.0
[9] A="Size of transfer per person (nominal USD)"
    B  =B7/B8   <- as written in B9  fmt "$"#,##0.00
        values: B=212.7659574
[11] A="Investment returns"
[12] A="Percentage of transfers invested"
    B  =index('User inputs'!$A$1:$ZZ$17,match($A12,'User inputs'!$A$1:$A$17,0),match(B$1,'User inputs'!$A$1:$ZZ$1,0))   <- as written in B12  fmt 0%
        values: B=0.39
[13] A="Amount invested (nominal USD)"
    B  =B9*B12   <- as written in B13  fmt "$"#,##0
        values: B=82.9787234
[14] A="Total increase in consumption per person made possible by funds transferred (nominal USD)"
    B  =(1-B12)*B9   <- as written in B14  fmt "$"#,##0
        values: B=129.787234
[15] A="Return on investment"
    B  =index('User inputs'!$A$1:$ZZ$17,match($A15,'User inputs'!$A$1:$A$17,0),match(B$1,'User inputs'!$A$1:$ZZ$1,0))   <- as written in B15  fmt 0%
        values: B=0.1
[16] A="Annual increase in consumption per person made possible by investment returns (nominal USD)"
    B  =B13*B15   <- as written in B16  fmt "$"#,##0.00
        values: B=8.29787234
[18] A="Present value of transfer"
[19] A="Baseline annual consumption per capita (in nominal USD)" [note]
    B  entered values: B=285.9222881  fmt "$"#,##0.00
[20] A="Total immediate increase in ln(consumption) per person made possible by funds transferred"
    B  =LN(B19+B14)-LN(B19)   <- as written in B20  fmt #,##0.00
        values: B=0.3742666983
[21] A="Future annual increase in ln(consumption) per person — from returns on investments"
    B  =LN(B19+B16)-LN(B19)   <- as written in B21  fmt 0.00
        values: B=0.02860827816
[22] A="Discount rate"
    B  =index('User inputs'!$A$1:$ZZ$17,match($A22,'User inputs'!$A$1:$A$17,0),match(B$1,'User inputs'!$A$1:$ZZ$1,0))   <- as written in B22  fmt 0.00%
        values: B=0.03995
[23] A="Duration of investment benefits (in years)"
    B  =index('User inputs'!$A$1:$ZZ$17,match($A23,'User inputs'!$A$1:$A$17,0),match(B$1,'User inputs'!$A$1:$ZZ$1,0))   <- as written in B23  fmt #,##0
        values: B=10
[24] A="Present value of future increases in ln(consumption) per person (excluding the last year of expected benefits)"
    B  =PV(B22,B23-1,-B21)   <- as written in B24  fmt 0.00
        values: B=0.2127605076
[25] A="Percent of investment returned when benefits end" [note]
    B  entered values: B=0.2  fmt 0%
[26] A="Present value of ln(consumption) increase in the last year of expected benefits"
    B  =(LN(B19+B13*(B15+B25))-LN(B19))/(1+B22)^B23   <- as written in B26  fmt #,##0.000
        values: B=0.05642371629
[27] A="Present value of all future increases in ln(consumption)"
    B  =B26+B24   <- as written in B27  fmt #,##0.00
        values: B=0.2691842239
[28] A="Total present value of cash transfer in terms of increases in ln(consumption)"
    B  =B27+B20   <- as written in B28  fmt #,##0.00
        values: B=0.6434509222
[29] A="Discount to the benefits of cash from potential negative spillover effects on consumption" [note]
    B  entered values: B=0.05  fmt 0%
[30] A="Total present value of cash transfer accounting for spillovers"
    B  =(1-B29)*B28   <- as written in B30  fmt #,##0.00
        values: B=0.6112783761
[31] A="Total units of increase in ln(consumption) per household"
    B  =B30*B8   <- as written in B31  fmt #,##0.0
        values: B=2.873008368
[33] A="Number of transfers made"
    B  =B6/B7   <- as written in B33  fmt #,##0
        values: B=83
[34] A="Total units of increase in ln(consumption)"
    B  =B31*B33   <- as written in B34  fmt #,##0
        values: B=238.4596945
[35] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index('Moral weights'!$A$1:$ZU$28,match($A35,'Moral weights'!$A$1:$A$28,0),match(B$1,'Moral weights'!$A$1:$ZU1,0))   <- as written in B35  fmt #,##0.00
        values: B=1.442695041
[37] A="Total units of value generated"
    B  =B34*B35   <- as written in B37  fmt #,##0
        values: B=344.0246187
[38] A="Units of value generated per dollar spent"
    B  =B37/B4   <- as written in B38  fmt #,##0.0000
        values: B=0.003440246187
[40] A="Outcome metric (select below)"
[42] A="Cost per outcome as good as: averting the death of an individual under 5" [note]
    B  =iferror((index('Moral weights'!$A$1:$ZU$28,match(CONCATENATE("Value assigned to ",mid($A42, 30,1000)),'Moral weights'!$A$1:$A$28,0),match(B$1,'Moral weights'!$A$1:$ZU$1,0))/B37)*B4," ")   <- as written in B42  fmt "$"#,##0
        values: B=29067.68718
[44] A="Contribution of each outcome to overall cost-effectiveness"
[46] A="Percent of cash's modeled benefits coming from short-term consumption increases"
    B  =if(B12<>"", iferror(B20/(B20+B27)," "), "")   <- as written in B46  fmt 0%
        values: B=0.5816553919
[47] A="Percent of cash's modeled benefits coming from investment returns in the future"
    B  =if(B12<>"", iferror(B27/(B27+B20)," "), "")   <- as written in B47  fmt 0%
        values: B=0.4183446081
[49] A="Initial cost-effectiveness estimate in multiples of cash transfers" [note]
    B  =B37/index(GiveDirectly!B:B,match("Total units of value generated",GiveDirectly!A:A,0))   <- as written in B49  fmt #,##0.0
        values: B=1
[51] A="Downside adjustments — GiveDirectly" [note]
[53] A="Risk of wastage"
[54] A="Double treatment" [note]
    B  entered values: B=0  fmt 0%
[55] A="Ineffective goods" [note]
    B  entered values: B=0  fmt 0%
[56] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  entered values: B=0.03  fmt 0%
[57] A="Total adjustment for risk of wastage"
    B  =sum(B54:B56)   <- as written in B57  fmt 0%
        values: B=0.03
[59] A="Quality of monitoring and evaluation"
[60] A="Misappropriation without monitoring results" [note]
    B  entered values: B=0  fmt 0%
[61] A="False monitoring results" [note]
    B  entered values: B=0  fmt 0%
[62] A="Total adjustment for quality of monitoring and evaluation"
    B  =sum(B59:B61)   <- as written in B62  fmt 0%
        values: B=0
[64] A="Confidence in funds being used for intended purpose"
[65] A="Change of priorities" [note]
    B  entered values: B=0  fmt 0%
[66] A="Non-funding bottlenecks" [note]
    B  entered values: B=0  fmt 0%
[67] A="Within-org fungibility" [note]
    B  entered values: B=0.05  fmt 0%
[68] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =sum(B65:B67)   <- as written in B68  fmt 0%
        values: B=0.05
[70] A="Total downside adjustment factor"
    B  =1-sum(B57,B62,B68)   <- as written in B70  fmt 0%
        values: B=0.92
[72] A="Results after downside adjustments"
[74] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =B49*B70   <- as written in B74  fmt #,##0.00
        values: B=0.92
[76] A="Inclusion/exclusion — Cash"
[77] A="Included effects"
[78]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Cash",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps
        values: A=Immediate consumption benefit
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps
        values: A=Investment of income increases
[81] A="Adjustments for excluded effects"
[82]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Cash",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A82; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Changes in PPP and exchange rates
    B  =iferror(if(isblank(A82),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A82)*(InclusionExclusion!A:A="Cash"),0))),"Not specified")   <- as written in B82  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.07
[83]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A83; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Developmental effects
    B  =iferror(if(isblank(A83),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A83)*(InclusionExclusion!A:A="Cash"),0))),"Not specified")   <- as written in B83  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.05
[84]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A84; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Reduced morbidity
    B  =iferror(if(isblank(A84),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A84)*(InclusionExclusion!A:A="Cash"),0))),"Not specified")   <- as written in B84  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04
[85]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A85; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Child mortality effects
    B  =iferror(if(isblank(A85),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A85)*(InclusionExclusion!A:A="Cash"),0))),"Not specified")   <- as written in B85  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04
[86]
    B  =iferror(if(isblank(A86),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A86)*(InclusionExclusion!A:A="Cash"),0))),"Not specified")   <- as written in B86  fmt 0%
        values: B=
[87] A="Total adjustment factor for excluded effects"
    B  =1+sum(B81:B86)   <- as written in B87  fmt 0%
        values: B=1.06
[88] A="Checksum"
    B  =if(B87=index(InclusionExclusion!$L:$L,match("Cash adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in B88  fmt #,##0
        values: B=OK
[90] A="Cost-effectiveness after all adjustments"
[91] A="Total units of value generated, after accounting for downside adjustments and adjustments for excluded effects"
    B  =B37*(B70)*B87   <- as written in B91  fmt #,##0
        values: B=335.4928082
[92] A="Units of value generated per philanthropic dollar spent, after accounting for downside adjustments and adjustments for excluded effects"
    B  =B91/B4   <- as written in B92  fmt #,##0.000
        values: B=0.003354928082
[94] A="Cost-effectiveness in multiples of cash, after accounting for downside adjustments and adjustments for excluded effects"
    B  =B91/index(GiveDirectly!$B:$B,match("Total units of value generated",GiveDirectly!$A:$A,0))   <- as written in B94  fmt #,##0.0
        values: B=0.9752
```
