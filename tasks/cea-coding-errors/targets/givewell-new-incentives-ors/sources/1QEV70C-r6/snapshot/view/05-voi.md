# VOI

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="8x bar for future opportunities" | C="10x bar for future opportunities" | D="12x bar for future opportunities" | F="Notes"
[2] A="Costs"
[3] A="Total grant cost (millions)" | F="CHAI email 24 October 2023"
    B:D  =B4+B5   <- as written in B3  fmt "$"#,##0.00
        values: B=6.593815, C=6.593815, D=6.593815
[4] A="Grant cost going toward RCT (millions)" | F="CHAI email 24 October 2023"
    B:D  =0.715+1.731   <- as written in B4  fmt "$"#,##0.00
        values: B=2.446, C=2.446, D=2.446
[5] A="Grant cost going toward direct benefit (millions)" | F="CHAI email 24 October 2023"
    B  =CEA!B32/1000000   <- as written in B5  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=4.147815
    C  =B5   <- as written in C5  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=4.147815
    D  =B5   <- as written in D5  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=4.147815
[7] A="Generic parameters"
[8] A="Cost-effectiveness of counterfactual opportunity"
    B:D  entered values: B=8, C=10, D=12
[9] A="Weight on different scenario" | F="Assumption. This is based on forecasted funds raised."
    B:D  entered values: B=0.15, C=0.5, D=0.35  fmt 0%
[10] A="Units of value per dollar, GiveDirectly" | F="Top charities cost-effectiveness analysis"
    B:D  entered values: B=0.00335, C=0.00335, D=0.00335  fmt #,##0.00000
[11] A="Discount rate" | F="GiveWell moral weights"
    B:D  entered values: B=0.04, C=0.04, D=0.04  fmt 0%
[13] A="RFMF"
[14] A="Probability that we fund this program in the absence of study" | F="Because we currently estimate that this program is highly cost-effective, we think there is some chance that we would fund implementation without a trial. However, due to our high uncertainty about the cost-effectiveness of the program in practice, we think it is unlikely that we would fund the program without additional trial evidence (particularly in cases where our funding bar is higher). We se…"
    B:D  =B34*0.8   <- as written in B14  fmt 0%
        values: B=0.5, C=0.328, D=0.204
[15] A="Assuming we fund program in future, how long would we fund for (years)" | F="Assumption. We've typically assumed this in CEAs, but we haven't explored this in depth at all."
    B:D  entered values: B=10, C=10, D=10
[17] A="Other contexts" | F="See slide 9 for countries and slide 8 for Nigerian states tentatively suggested: https://files.givewell.org/files/DWDA%202009/CHAI/2023.07.13_CHAI_ORS_zinc_PPT_redacted.pdf"
[18] A="Cameroon U5 population (millions)" | F="https://ghdx.healthdata.org/record/ihme-data/gbd-2019-population-estimates-1950-2019"
    B:D  entered values: B=4.207109249, C=4.207109249, D=4.207109249  fmt #,##0.0
[19] A="Democratic Republic of the Congo U5 population (millions)" | F="https://ghdx.healthdata.org/record/ihme-data/gbd-2019-population-estimates-1950-2019"
    B:D  entered values: B=13.62946515, C=13.62946515, D=13.62946515  fmt #,##0.0
[20] A="Ethiopia U5 population (millions)" | F="https://ghdx.healthdata.org/record/ihme-data/gbd-2019-population-estimates-1950-2019"
    B:D  entered values: B=16.6796699, C=16.6796699, D=16.6796699  fmt #,##0.0
[21] A="Senegal U5 population (millions)" | F="https://ghdx.healthdata.org/record/ihme-data/gbd-2019-population-estimates-1950-2019"
    B:D  entered values: B=2.150606828, C=2.150606828, D=2.150606828  fmt #,##0.0
[22] A="14 Nigerian states U5 population (millions)" | F="Available at GeoPoDe. Data downloaded here. We have used the sum of U5 population estimates for Bauchi, Borno, Gombe, Jigawa, Kaduna, Kano, Katsina, Kebbi, Nasarawa, Plateau, Sokoto, Taraba, Yobe, and Zamfara."
    B:D  entered values: B=20.13838162, C=20.13838162, D=20.13838162  fmt #,##0
[24] A="Total population reached (assuming 25% reached)" | F="Calculation"
    B:D  =sum(B18:B22)*0.25   <- as written in B24  fmt #,##0.0
        values: B=14.20130819, C=14.20130819, D=14.20130819
[25] A="Cost per U5 population" | F="Costs in a non-trial context. This is a simplifying assumption as it is likely that costs will differ across different geographies."
    B:D  =CEA!$C$32/CEA!$C$4   <- as written in B25  fmt "$"#,##0.00
        values: B=1.970339291, C=1.970339291, D=1.970339291
[27] A="Assuming we fund this program in future, how much would fund per year? (millions)" | F="Calculation"
    B:D  =B24*B25   <- as written in B27  fmt "$"#,##0
        values: B=27.98139551, C=27.98139551, D=27.98139551
[28] A="Expected yearly funding to program in absence of study (millions)" | F="Key parameter. For RCTs, this is the change in funding as a result of learning this is below the bar (in which case we move less to the program), conditional on updating toward believing this is below our bar."
    B:D  =B27*B14   <- as written in B28  fmt "$"#,##0
        values: B=13.99069776, C=9.177897728, D=5.708204684
[29] A="Additional funding to program in presence of study (millions)" | F="Key parameter. For RCTs, this is the change in funding as a result of learning this is above the bar (in which case we move more to the program), conditional on updating toward believing this is above our bar."
    B:D  =B27-B28   <- as written in B29  fmt "$"#,##0
        values: B=13.99069776, C=18.80349778, D=22.27319083
[31] A="Optionality/information value"
[32] A="Probability of different scenarios"
[33] A="Probability the trial/study fails" | F="Assumption. This should take into account the probability that trial fails for some reason—e.g., pandemic, political instability, half the treatment group getting lost to follow-up, etc."
    B:D  entered values: B=0.1, C=0.1, D=0.1  fmt 0%
[34] A="Probability that we conclude program is above bar after the trial (assuming no failure)" | F="Key parameter. For RCTs, this is probability we update toward believing the program is above our bar."
    B  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$11:$AO$11,1)   <- as written in B34  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.625
    C  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$12:$AO$12,1)   <- as written in C34  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.41
    D  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$13:$AO$13,1)   <- as written in D34  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.255
[35] A="Probability that we conclude program is above bar after the trial" | F="Calculation"
    B:D  =B34*(1-B33)   <- as written in B35  fmt 0%
        values: B=0.5625, C=0.369, D=0.2295
[36] A="Probability that we conclude program is below bar after the trial (assuming no failure)"
    B  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$11:$AO$11,0)   <- as written in B36  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.375
    C  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$12:$AO$12,0)   <- as written in C36  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.59
    D  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$13:$AO$13,0)   <- as written in D36  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.745
[37] A="Probability that we conclude program is below bar after the trial" | F="Calculation"
    B:D  =B36*(1-B33)   <- as written in B37  fmt 0%
        values: B=0.3375, C=0.531, D=0.6705
[39] A="Probability of scenario 1: We update our view and direct funding to this program" | F="Calculation"
    B:D  =(1-B14)*B35   <- as written in B39  fmt 0%
        values: B=0.28125, C=0.247968, D=0.182682
[40] A="Probability of scenario 2: We update our view and redirect funding away from this program" | F="Calculation"
    B:D  =B14*B37   <- as written in B40  fmt 0%
        values: B=0.16875, C=0.174168, D=0.136782
[41] A="Probability of scenario 3: We make no change to our funding" | F="Calculation"
    B:D  =(B14*B35)+((1-B14)*B37)+B33   <- as written in B41  fmt 0%
        values: B=0.55, C=0.577864, D=0.680536
[43] A="Scenario 1: Value from directing more funding to program"
[44] A="Change in funding to program per year if we update (millions)" | F="Key parameter. For RCTs, this is the change in funding as a result of learning this is above the bar (in which case we move more to the program) or below the bar (in which case we move less to the program), conditional on updating toward believing this is above/below our bar."
    B:D  =B29   <- as written in B44  fmt "$"#,##0
        values: B=13.99069776, C=18.80349778, D=22.27319083
[45] A="Best guess on CE of this reallocated funding (x cash)" | F="Key parameter. This is based on our best guess of cost-effectiveness after the study in a scenario where we learn the program is above our funding bar. In this case, the program would be more cost-effective than the counterfactual opportunity, and we might direct more funding to the program."
    B  =AVERAGE.WEIGHTED(VOI_Priors!K10:$AO10,VOI_Priors!K5:$AO5)   <- Google-only formula recovered from the export wrapper, as in B45; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=11.82565942
    C  =AVERAGE.WEIGHTED(VOI_Priors!N10:$AO10,VOI_Priors!N5:$AO5)   <- Google-only formula recovered from the export wrapper, as in C45; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=13.25983713
    D  =AVERAGE.WEIGHTED(VOI_Priors!P10:$AO10,VOI_Priors!P5:$AO5)   <- Google-only formula recovered from the export wrapper, as in D45; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=14.54411967
[46] A="Adjustment for cost-effectiveness declining over time" | F="This is a subjective adjustment to account for the probability that over time the cost-effectiveness of this intervention would decline due to contemporaneous interventions such as WASH programs or rotavirus vaccine coverage."
    B:D  entered values: B=0.9, C=0.9, D=0.9  fmt 0%
[47] A="Adjusted best guess on CE of this reallocated funding (x cash)" | F="Calculation"
    B:D  =B45*B46   <- as written in B47  fmt 0.00
        values: B=10.64309347, C=11.93385342, D=13.0897077
[48] A="How long we would fund program if above bar after the trial (years)" | F="Assumption. We've typically assumed this in CEAs, but we haven't explored this in depth at all."
    B:D  =B15   <- as written in B48
        values: B=10, C=10, D=10
[49] A="Increase in units of value from pilot/trial in this scenario per year" | F="Calculation"
    B:D  =(B47-B$8)*B$10*B44*10^6   <- as written in B49  fmt #,##0
        values: B=123878.7185, C=121816.7483, D=81308.7464
[50] A="Expected increase in units of value from pilot/trial per year" | F="Calculation"
    B:D  =B49*B39   <- as written in B50  fmt #,##0
        values: B=34840.88959, C=30206.65544, D=14853.64441
[51] A="Present-discounted expected value of increase in units of value from trial" | F="Calculation"
    B:D  =pv(B11,B48,-B50)   <- as written in B51  fmt #,##0
        values: B=282590.8243, C=245003.0341, D=120476.3618
[53] A="Scenario 2: Value from directing less funding to program"
[54] A="Change in funding to program per year if we update (millions)"
    B:D  =B28   <- as written in B54  fmt "$"#,##0
        values: B=13.99069776, C=9.177897728, D=5.708204684
[55] A="Best guess on CE of this reallocated funding (x cash)" | F="Key parameter. This is based on our best guess of cost-effectiveness after the study in a scenario where we learn the program is below our funding bar. In this case, the program would be less cost-effective than the counterfactual opportunity, and we would direct funding to other opportunities."
    B  =AVERAGE.WEIGHTED(VOI_Priors!$B10:J10,VOI_Priors!$B8:J8)   <- Google-only formula recovered from the export wrapper, as in B55; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=4.948628762
    C  =AVERAGE.WEIGHTED(VOI_Priors!$B10:M10,VOI_Priors!$B8:M8)   <- Google-only formula recovered from the export wrapper, as in C55; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=6.458033386
    D  =AVERAGE.WEIGHTED(VOI_Priors!$B10:O10,VOI_Priors!$B8:O8)   <- Google-only formula recovered from the export wrapper, as in D55; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=7.433587122
[56] A="How long we would fund program if above bar after the trial (years)" | F="Assumption. We've typically assumed this in CEAs, but we haven't explored this in depth at all."
    B:D  =B15   <- as written in B56
        values: B=10, C=10, D=10
[57] A="Increase in units of value from pilot/trial in this scenario per year" | F="Calculation"
    B:D  =ABS(B55-B$8)*B$10*B54*10^6   <- as written in B57  fmt #,##0
        values: B=143014.2227, C=108901.1546, D=87321.16493
[58] A="Expected increase in units of value from pilot/trial per year" | F="Calculation"
    B:D  =B57*B40   <- as written in B58  fmt #,##0
        values: B=24133.65008, C=18967.09629, D=11943.96358
[59] A="Present-discounted expected value of increase in units of value from trial" | F="Calculation"
    B:D  =pv(B11,B56,-B58)   <- as written in B59  fmt #,##0
        values: B=195745.5205, C=153840.1413, D=96876.24381
[61] A="Scenario 3: Value from no change to program funding"
[62] A="Change in funding to program per year if we update (millions)"
    B:D  entered values: B=0, C=0, D=0  fmt "$"#,##0
[63] A="Best guess on CE of this reallocated funding (x cash)"
    B:D  =CEA!$C$158   <- as written in B63  fmt 0.0
        values: B=21.30567703, C=21.30567703, D=21.30567703
[64] A="How long we would fund program if above bar after the trial (years)" | F="Assumption. We've typically assumed this in CEAs, but we haven't explored this in depth at all."
    B:D  =B15   <- as written in B64
        values: B=10, C=10, D=10
[65] A="Increase in units of value from pilot/trial in this scenario per year" | F="Calculation"
    B:D  =ABS(B63-B$8)*B$10*B62*10^6   <- as written in B65  fmt #,##0
        values: B=0, C=0, D=0
[66] A="Expected increase in units of value from pilot/trial per year" | F="Calculation"
    B:D  =B65*B41   <- as written in B66  fmt #,##0
        values: B=0, C=0, D=0
[67] A="Present-discounted expected value of increase in units of value from trial" | F="Calculation"
    B:D  =pv(B11,B64,-B66)   <- as written in B67  fmt #,##0
        values: B=0, C=0, D=0
[69] A="Total information value" | F="Calculation"
    B  =SUMPRODUCT(B51:D51,B9:D9)+SUMPRODUCT(B59:D59,B9:D9)+SUMPRODUCT(B67:D67,B9:D9)   <- as written in B69  fmt #,##0
        values: B=347245.4514
[70] A="Units of value per dollar" | F="Calculation"
    B  =B69/(B4*1000000)   <- as written in B70  fmt 0.0000
        values: B=0.1419646163
[71] A="Initial cost-effectiveness estimates" | F="Calculation"
    B  =B70/B10   <- as written in B71  fmt 0.0
        values: B=42.37749739
[73] A="Direct benefits"
[74] A="Cost-effectiveness from the program itself during trial period (x cash)"
    B:D  =CEA!$B$158   <- as written in B74  fmt #,##0
        values: B=16.67090707, C=16.67090707, D=16.67090707
[75] A="Total units of value created by direct benefits" | F="Calculation"
    B:D  =B74*B5*10^6*B10   <- as written in B75  fmt #,##0
        values: B=231645.2586, C=231645.2586, D=231645.2586
[77] A="Cost-effectiveness"
[78] A="Total units of value" | F="Calculation"
    B:D  =B51+B59+B75+B67   <- as written in B78  fmt #,##0
        values: B=709981.6035, C=630488.434, D=448997.8642
[79] A="Units of value per dollar" | F="Calculation"
    B:D  =B78/(B3*10^6)   <- as written in B79  fmt #,##0.0000
        values: B=0.1076738737, C=0.09561815641, D=0.06809379156
[80] A="Total cost-effectiveness from value of information and program itself (x cash)" | F="Calculation"
    B:D  =B79/B10   <- as written in B80  fmt #,##0
        values: B=32.14145483, C=28.54273326, D=20.32650494
[81] A="Weighted cost-effectiveness from value of information and program itself (x cash)" | F="Calculation"
    B  =sumproduct(B80:D80,B9:D9)   <- as written in B81  fmt #,##0
        values: B=26.20686158
[83] A="Ad hoc adjustments"
[84] A="Risk that we learn this is above/below our bar and are wrong" | F="Key parameter. This captures the possibility that we: (i) draw a noisy/biased treatment effect from the trial, (ii) update our funding decisions according to the trial, (iii) make the wrong ex post decision as a result."
    B  entered values: B=-0.2  fmt 0%
[85] A="Risk that pilot/study is funded without us in a few years" | F="Assumption. This could vary based on likelihood of funging for specific pilot/trial. We shouldn't be assuming trial would never be funded"
    B  entered values: B=-0.1  fmt 0%
[86] A="Benefit from influencing other funders/value to broader research community" | F="Assumption. This parameter captures the idea that the trial we fund could update the funding decisions of other grantmakers/policymakers as well as our own."
    B  entered values: B=0.2  fmt 0%
[87] A="Total downside adjustment" | F="Calculation"
    B  =sum(B84:B86)   <- as written in B87  fmt 0%
        values: B=-0.1
[89] A="Cost-effectiveness (x cash)"
    B  =B81*(1+B87)   <- as written in B89  fmt 0
        values: B=23.58617543
```
