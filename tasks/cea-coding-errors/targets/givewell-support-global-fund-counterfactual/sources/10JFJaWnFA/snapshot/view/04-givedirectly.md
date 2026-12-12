# GiveDirectly

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cash Transfers - GiveDirectly" | B="Overall"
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
[12] A="Percentage of transfers invested" [note]
    B  entered values: B=0.39  fmt 0%
[13] A="Amount invested (nominal USD)"
    B  =B9*B12   <- as written in B13  fmt "$"#,##0
        values: B=82.9787234
[14] A="Total increase in consumption per person made possible by funds transferred (nominal USD)"
    B  =(1-B12)*B9   <- as written in B14  fmt "$"#,##0
        values: B=129.787234
[15] A="Return on investment" [note]
    B  entered values: B=0.1  fmt 0%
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
    B  =index('Moral weights and discount rate'!1:39,match("Overall discount rate",'Moral weights and discount rate'!A:A,0), match("Active",'Moral weights and discount rate'!1:1,0))   <- as written in B22  fmt 0.00%
        values: B=0.04
[23] A="Duration of investment benefits (in years)" [note]
    B  entered values: B=10  fmt #,##0
[24] A="Present value of future increases in ln(consumption) per person (excluding the last year of expected benefits)"
    B  =PV(B22,B23-1,-B21)   <- as written in B24  fmt 0.00
        values: B=0.2127120349
[25] A="Percent of investment returned when benefits end" [note]
    B  entered values: B=0.2  fmt 0%
[26] A="Present value of ln(consumption) increase in the last year of expected benefits"
    B  =(LN(B19+B13*(B15+B25))-LN(B19))/(1+B22)^B23   <- as written in B26  fmt #,##0.000
        values: B=0.05639659538
[27] A="Present value of all future increases in ln(consumption)"
    B  =B26+B24   <- as written in B27  fmt #,##0.00
        values: B=0.2691086303
[28] A="Total present value of cash transfer in terms of increases in ln(consumption)"
    B  =B27+B20   <- as written in B28  fmt #,##0.00
        values: B=0.6433753286
[29] A="Discount to the benefits of cash from potential negative spillover effects on consumption" [note]
    B  entered values: B=0.05  fmt 0%
[30] A="Total present value of cash transfer accounting for spillovers"
    B  =(1-B29)*B28   <- as written in B30  fmt #,##0.00
        values: B=0.6112065622
[31] A="Total units of increase in ln(consumption) per household"
    B  =B30*B8   <- as written in B31  fmt #,##0.0
        values: B=2.872670842
[33] A="Number of transfers made"
    B  =B6/B7   <- as written in B33  fmt #,##0
        values: B=83
[34] A="Total units of increase in ln(consumption)"
    B  =B31*B33   <- as written in B34  fmt #,##0
        values: B=238.4316799
[35] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A35,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU1,0))   <- as written in B35  fmt #,##0.00
        values: B=1.442695041
[37] A="Total units of value generated"
    B  =B34*B35   <- as written in B37  fmt #,##0
        values: B=343.9842022
[38] A="Units of value generated per dollar spent"
    B  =B37/B4   <- as written in B38  fmt #,##0.0000
        values: B=0.003439842022
[40] A="Contribution of each outcome to overall cost-effectiveness"
[42] A="Percent of cash's modeled benefits coming from short-term consumption increases"
    B  =if(B12<>"", iferror(B20/(B20+B27)," "), "")   <- as written in B42  fmt 0%
        values: B=0.5817237337
[43] A="Percent of cash's modeled benefits coming from investment returns in the future"
    B  =if(B12<>"", iferror(B27/(B27+B20)," "), "")   <- as written in B43  fmt 0%
        values: B=0.4182762663
[45] A="Initial cost-effectiveness estimate in multiples of cash transfers" [note]
    B  =B37/index(GiveDirectly!B:B,match("Total units of value generated, after accounting for all adjustments",GiveDirectly!A:A,0))   <- as written in B45  fmt #,##0.0
        values: B=1.025430681
[47] A="Supplemental charity-level adjustments — GiveDirectly" [note]
[49] A="Risk of wastage"
[50] A="Double treatment" [note]
    B  entered values: B=0  fmt 0%
[51] A="Ineffective goods" [note]
    B  entered values: B=0  fmt 0%
[52] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  entered values: B=0.03  fmt 0%
[53] A="Total adjustment for risk of wastage"
    B  =sum(B50:B52)   <- as written in B53  fmt 0%
        values: B=0.03
[55] A="Quality of monitoring and evaluation"
[56] A="Misappropriation without monitoring results" [note]
    B  entered values: B=0  fmt 0%
[57] A="False monitoring results" [note]
    B  entered values: B=0  fmt 0%
[58] A="Total adjustment for quality of monitoring and evaluation"
    B  =sum(B55:B57)   <- as written in B58  fmt 0%
        values: B=0
[60] A="Confidence in funds being used for intended purpose"
[61] A="Change of priorities" [note]
    B  entered values: B=0  fmt 0%
[62] A="Non-funding bottlenecks" [note]
    B  entered values: B=0  fmt 0%
[63] A="Within-org fungibility" [note]
    B  entered values: B=0.05  fmt 0%
[64] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =sum(B61:B63)   <- as written in B64  fmt 0%
        values: B=0.05
[66] A="Total adjustment factor"
    B  =1-sum(B53,B58,B64)   <- as written in B66  fmt 0%
        values: B=0.92
[68] A="Results after supplemental charity-level adjustments"
[70] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B  =B45*B66   <- as written in B70  fmt #,##0.00
        values: B=0.9433962264
[72] A="Supplemental intervention-level adjustments — Cash"
[73] A="Outcomes included in our core model (above)"
[74]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Cash",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps
        values: A=Immediate consumption benefit
[75]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A75; the stored result is all the export keeps
        values: A=Investment of income increases
[77] A="Supplemental intervention-level adjustments"
[78]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Cash",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Changes in PPP and exchange rates
    B  =iferror(if(isblank(A78),"",index('Supplemental intervention-level'!$M:M,match(1,('Supplemental intervention-level'!C:C=A78)*('Supplemental intervention-level'!A:A="Cash"),0))),"Not specified")   <- as written in B78  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.07
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Developmental effects
    B  =iferror(if(isblank(A79),"",index('Supplemental intervention-level'!$M:M,match(1,('Supplemental intervention-level'!C:C=A79)*('Supplemental intervention-level'!A:A="Cash"),0))),"Not specified")   <- as written in B79  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.05
[80]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A80; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Reduced morbidity
    B  =iferror(if(isblank(A80),"",index('Supplemental intervention-level'!$M:M,match(1,('Supplemental intervention-level'!C:C=A80)*('Supplemental intervention-level'!A:A="Cash"),0))),"Not specified")   <- as written in B80  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04
[81]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A81; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Child mortality effects
    B  =iferror(if(isblank(A81),"",index('Supplemental intervention-level'!$M:M,match(1,('Supplemental intervention-level'!C:C=A81)*('Supplemental intervention-level'!A:A="Cash"),0))),"Not specified")   <- as written in B81  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04
[82]
    B  =iferror(if(isblank(A82),"",index('Supplemental intervention-level'!$M:M,match(1,('Supplemental intervention-level'!C:C=A82)*('Supplemental intervention-level'!A:A="Cash"),0))),"Not specified")   <- as written in B82  fmt 0%
        values: B=
[83] A="Total adjustment factor"
    B  =1+sum(B77:B82)   <- as written in B83  fmt 0%
        values: B=1.06
[85] A="Cost-effectiveness after all adjustments"
[86] A="Total units of value generated, after accounting for all adjustments"
    B  =B37*(B66)*B83   <- as written in B86  fmt #,##0
        values: B=335.453394
[87] A="Units of value generated per philanthropic dollar spent, after accounting for all adjustments"
    B  =B86/B4   <- as written in B87  fmt #,##0.00000
        values: B=0.00335453394
[89] A="Cost-effectiveness in multiples of cash transfers, after all adjustments"
    B  =B86/index(GiveDirectly!$B:$B,match("Total units of value generated, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B89  fmt #,##0.0
        values: B=1
```
