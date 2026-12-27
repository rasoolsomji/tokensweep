# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Sierra Leone" | C="Nigeria" | D="Notes / sources"
[2] A="Costs"
[3] A="Cost of running outreach program for one year" | D="Estimates from a major implementer (unpublished)"
    B  =3000000/30*12   <- as written in B3  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1200000
    C  =3307053/36*12   <- as written in C3  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1102351
[4] A="Cost of commodities provided for one year" | D="Estimates from a major implementer (unpublished)"
    B  =(1685655-214840)/30*12   <- as written in B4  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=588326
    C  =221125/36*12   <- as written in C4  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=73708.33333
[5] A="Other costs covered by government and other funders (e.g. health worker time to support community-mobilisation and outreach days)" | D="We assume that these costs are 10% of the total cost of the program, because our impression is that only a limited amount of health worker time is required for activities that are not explicitly paid for by the implementer. This is also roughly at the average of the assumptions made in our Top Charities CEAs, which are 0% (for New Incentives CCTs), ~5% for insecticide-treated net distributions, ~1…"
    B:C  =sum(B3:B4)/9   <- as written in B5  fmt "$"#,##0
        values: B=198702.8889, C=130673.2593
[7] A="Reach"
[8] A="Number of clients visits (not necessarily distinct clients) per year" | D="Projection from an implementer, with -10% adjustment for Nigeria to account for risk of overestimating amount of contraception provided by new teams"
    B  =265241/30*12   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=106096.4
    C  =151239/36*12*0.9   <- as written in C8  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=45371.7
[9] A="Number of couple-years of protection (CYPs) provided per year" | D="Projection from an implementer, with -10% adjustment for Nigeria to account for risk of overestimating amount of contraception provided by new teams. Our understanding is that this implementer estimates CYPs by using past data to estimate the number of client visits, the mix of methods taken up clients, and then applying standard 'CYP factors' that estimate the average years of protection provided…"
    B  =583531/30*12   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=233412.4
    C  =544858/36*12*0.9   <- as written in C9  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=163457.4
[10] A="Number of years of contraception per client visit, implementer projections" [note] | D="Calc"
    B:C  =B9/B8   <- as written in B10  fmt #,##0.0
        values: B=2.200003016, C=3.602628952
[11] A="Number of years of contraception per client visit, estimate from client exit interviews" [note] | D="See estimating counterfactual additionality tabs"
    B  ='Estimating counterfactual addit'!D19   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=2.0134375
    C  =Sheet8!D19   <- as written in C11  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=2.8871875
[12] A="For all client visits, % of years of contraception that is counterfactually additional, estimate from client exit interviews" | D="See estimating counterfactual additionality tabs"
    B  ='Estimating counterfactual addit'!B23   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.49559
    C  =Sheet8!B23   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.5550575
[13] A="Cost per year of contraception (implementer only)" | D="Calc"
    B:C  =B3/B9   <- as written in B13  fmt "$"#,##0.00
        values: B=5.141115039, C=6.743965094
[14] A="Cost per year of contraception (implementer + UNFPA + other funders)" | D="Calc"
    B:C  =(B3+B4+B5)/B9   <- as written in B14  fmt "$"#,##0.00
        values: B=8.51295342, C=7.994331199
[15] A="Sense check: commodity cost per year of contraception" | D="Calc"
    B  =(1685655/30*12)/B9   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=2.888715424
    C  =(1063844/36*12)*0.9/C9   <- as written in C15  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.952516068
[17] A="Sense checks:"
[18] A="Adjustment for repeat visits in a year" | D="Guess. Assuming there's more repeat visits in Sierra Leone than in Nigeria because i) they seem to visit communities more frequently in SL (4 times a year vs. 1-2 times in Nigeria) and a higher prop of clients take up short-term methods in SL"
    B:C  entered values: B=-0.35, C=-0.1  fmt 0%
[19] A="Number of distinct clients" | D="Calc"
    B:C  =B8*(1+B18)   <- as written in B19  fmt #,##0
        values: B=68962.66, C=40834.53
[20] A="Number of women currently using modern contraception in the geographic area" | D="Calc"
    B:C  =B23*B22   <- as written in B20  fmt #,##0
        values: B=152970.36, C=200005.4499
[21] A="Number of clients reached as % of number of women currently using modern contraception" | D="Calc"
    B:C  =B19/B20   <- as written in B21  fmt 0%
        values: B=0.4508236759, C=0.2041670866
[22] A="Modern contraceptive prevalence rate (% of all women age 15-49)"
    B  entered values: B=0.24  fmt 0%
    C  =average(0.099,0.11)   <- as written in C22  fmt 0%
        values: C=0.1045
[23] A="Number of women of reproductive age (age 15-49)"
    B  =sum(557257,528038,545947,620703,297561)*0.25   <- as written in B23  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=637376.5
    C  =sum(4396098,3259613)*0.25   <- as written in C23  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1913927.75
[24] A="Number of clients reached as % of number of women of reproductive age" | D="Calc"
    B:C  =B19/B23   <- as written in B24  fmt 0%
        values: B=0.1081976822, C=0.02133546055
[26] A="Impacts"
[27] A="Number of additional (counterfactual) couple-years of contraceptive use generated by the program per year" | D="Calc. We believe that the estimates from both implementer projections and client exit interviews are uncertain, so we take the simple average here for this model."
    B:C  =B8*AVERAGE(B10,B11)*B12   <- as written in B27  fmt #,##0
        values: B=110772.0145, C=81719.45197
[28] A="Check: implied % of years of contraception that are counterfactually additional" | D="Calc"
    B:C  =B27/B9   <- as written in B28  fmt 0%
        values: B=0.4745763915, C=0.4999434224
[29] A="For narrative purposes: total counterfactually additional years of contraception generated in grant period" | D="Calc"
    B  =B27*(30/12)   <- as written in B29  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=276930.0363
    C  =C27*(36/12)   <- as written in C29  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=245158.3559
[30] A="For narrative purposes: number of unintended pregnancies averted by a year of modern contraception" | D="Valuing Contraception BOTEC"
    B:C  entered values: B=0.29, C=0.32  fmt #,##0.00
[31] A="For narrative purposes: total number of unintended pregnancies averted as a result of grant" | D="Calc"
    B:C  =B29*B30   <- as written in B31  fmt #,##0
        values: B=80309.71053, C=78450.67389
[32] A="For narrative purposes: cost per year of contraception that would not have otherwise occurred" | D="Calc"
    B:C  =B14/B28   <- as written in B32  fmt "$"#,##0.00
        values: B=17.93800444, C=15.99047181
[34] A="Cost-effectiveness"
[35] A="Cost per additional year of contraceptive use generated by the program" | D="Calc"
    B:C  =B3/B27   <- as written in B35  fmt "$"#,##0
        values: B=10.83306109, C=13.48945659
[36] A="Value we assign to an additional year of contraceptive use by a woman who wants to use contraceptives" | D="GiveWell valuing modern contraception model"
    B:C  entered values: B=0.68, C=0.86
[37] A="Units of value generated by the program via increased take-up of contraceptives per year" | D="Calc"
    B:C  =B27*B36   <- as written in B37  fmt #,##0
        values: B=75324.96988, C=70278.72869
[39] A="Intervention-level adjustments"
[40] A="Additional value from switching to a preferred method, among non-additional years of contraception" | D="Guess"
    B:C  entered values: B=0.05, C=0.05  fmt 0%
[41] A="Adjustment for some contraception being unwanted or unused" | D="Guess - Higher for Nigeria than SL because i i) greater share of contraception provided are LARCs and ii) seem to be average lower frequency of visits per community, which could mean clients find it harder to get a LARC removed. But with a higher proportion of short-term methods in SL, there's also higher potential for some contraception provided to be unused. But given high proportion of LARCs pr…"
    B:C  entered values: B=-0.15, C=-0.2  fmt 0%
[42] A="Total units of value generated per year, before leverage and funging adjustments" | D="Calc"
    B:C  =B37*(1+B40+B41)   <- as written in B42  fmt #,##0
        values: B=67792.47289, C=59736.91939
[43] A="Units of value generated per dollar, before leverage and funging adjustments" | D="Calc"
    B:C  =B42/B3   <- as written in B43  fmt #,##0.000
        values: B=0.05649372741, C=0.05419047054
[44] A="Units of value per generated dollar, our benchmark" | D="GiveWell's benchmark"
    B:C  entered values: B=0.00333, C=0.00333  fmt #,##0.00000
[45] A="Cost-effectiveness before leverage and funging adjustments (multiples of GiveWell benchmark)"
    B:C  =B43/B44   <- as written in B45  fmt #,##0
        values: B=16.96508331, C=16.27341458
[47] A="Total units of value generated by alternative use of leveraged resources and funding, per year" | D="Assumes alternate use of leveraged resources (largely non-implementer health worker time for outreach support) and funding (commodities donated by UNFPA) is 5x as cost-effective as the direct effects of cash. This is a higher value than assumed in our Top Charities CEAs (1.5x for costs incurred by domestic governments, and 4.5x for costs incurred by Global Fund or PMI) but in the absence of a deep…"
    B:C  =sum(B4,B5)*B44*5   <- as written in B47  fmt #,##0
        values: B=13104.031, C=3402.953517
[48] A="Total units of value generated after leverage adjustment, per year" | D="Calc"
    B:C  =B42-B47   <- as written in B48  fmt #,##0
        values: B=54688.44189, C=56333.96587
[50] A="Adjustment for within-org or external funging" [note] | D="Rough guess. The average funging adjustment across GW Top Charities is -15 to -20%, excl. New Incentives (-5%). We apply a larger adjustment for Sierra Leone because we think it's possible that implementers could continue supporting outreach teams indefinitely using unrestricted funding (meaning our funding could in fact be supporting less cost-effective uses of funds), but apply a smaller adjustm…"
    B:C  entered values: B=-0.3, C=-0.1  fmt 0%
[51] A="Total units of value generated after leverage and funging adjustments, per year" | D="Calc"
    B:C  =B48*(1+B50)   <- as written in B51  fmt #,##0
        values: B=38281.90932, C=50700.56928
[52] A="Units of value generated per dollar, after leverage and funging adjustments" | D="Calc"
    B:C  =B51/B3   <- as written in B52  fmt #,##0.000
        values: B=0.0319015911, C=0.04599312677
[54] A="Cost-effectiveness after leverage and funging adjustments (multiples of GiveWell benchmark)"
    B:C  =B52/B44   <- as written in B54  fmt #,##0
        values: B=9.580057388, C=13.81174978
[55] A="... at 25th percentile valuation of contraception (0.3 given best guess of 0.7)" | D="Assumes the value of leveraged FP commodity funding would lower proportionate to the moral weight for contraception (hence the 0.3/0.7 factor on the value generated by alternative use of FP commodity funding)"
    B:C  =B52*0.3/0.7/B44   <- as written in B55  fmt #,##0
        values: B=4.105738881, C=5.919321334
[56] A="... at 75th percentile valuation of contraception (1.1 given best guess of 0.7)" | D="Assumes the value of leveraged FP commodity funding would be higher proportionate to the moral weight for contraception (hence the 1.3/0.7 factor on the value generated by alternative use of FP commodity funding)"
    B:C  =B52*1.1/0.7/B44   <- as written in B56  fmt #,##0
        values: B=15.0543759, C=21.70417823
[58] A="Cost-effectiveness if GiveWell covered total commodity cost"
    B:C  =(B42-B5*B44*5)/sum(B3+B4)*(1+B50)/B44   <- as written in B58  fmt #,##0
        values: B=7.579831566, C=13.22814525
[61] A="Simple CEAs" | B="Sierra Leone" | C="Nigeria"
[62] A="Total cost to grantee (over grant duration)"
    B  =B3/12*30   <- as written in B62  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3000000
    C  =C3/12*36   <- as written in C62  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3307053
[63] A="Number of couple-years of modern contraception provided/administered"
    B  =B9/12*30   <- as written in B63  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=583531
    C  =C9*3   <- as written in C63  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=490372.2
[64] A="Cost per year of modern contraception provided"
    B:C  =B62/B63   <- as written in B64  fmt "$"#,##0.00
        values: B=5.141115039, C=6.743965094
[65] A="% of years of contraception provided that are counterfactually additional"
    B:C  =B28   <- as written in B65  fmt 0%
        values: B=0.4745763915, C=0.4999434224
[66] A="Total number of counterfactually additional years of modern contraception provided"
    B:C  =B62/B64*B65   <- as written in B66  fmt #,##0
        values: B=276930.0363, C=245158.3559
[67] A="Value of counterfactually providing a year of contraception"
    B:C  =B36   <- as written in B67
        values: B=0.68, C=0.86
[68] A="Units of value generated"
    B:C  =B66*B67   <- as written in B68  fmt #,##0
        values: B=188312.4247, C=210836.1861
[69] A="Adjustment for other benefits or offsetting effects"
    B:C  =sum(B40:B41)   <- as written in B69  fmt 0%
        values: B=-0.1, C=-0.15
[70] A="Units of value generated after adjustments (contraception being unwanted or unused)"
    B:C  =B68*(1+B69)   <- as written in B70  fmt #,##0
        values: B=169481.1822, C=179210.7582
[71] A="Adjustment for leveraged costs"
    B:C  =B48/B42-1   <- as written in B71  fmt 0%
        values: B=-0.1932962531, C=-0.05696566799
[72] A="Adjustment for funging risk"
    B:C  =B50   <- as written in B72  fmt 0%
        values: B=-0.3, C=-0.1
[73] A="Units of value generated after leverage adjustment"
    B:C  =B70*(1+B71)*(1+B72)   <- as written in B73  fmt #,##0
        values: B=95704.77331, C=152101.7079
[74] A="Units of value per dollar generated by this program"
    B:C  =B73/B62   <- as written in B74  fmt #,##0.000
        values: B=0.0319015911, C=0.04599312677
[75] A="Units of value per dollar, our benchmark"
    B:C  =B44   <- as written in B75  fmt #,##0.00000
        values: B=0.00333, C=0.00333
[76] A="Cost-effectiveness multiple in terms of GiveWell's benchmark"
    B:C  =B74/B75   <- as written in B76  fmt #,##0
        values: B=9.580057388, C=13.81174978
```
