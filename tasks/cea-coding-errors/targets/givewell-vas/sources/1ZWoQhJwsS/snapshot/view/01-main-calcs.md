# Main calcs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | F="unit" | G="type" | H="Overall"
[2] E="Final cost-effectiveness estimate (pulled from below for visibility)"
    F:H  ='Main calcs'!F93   <- as written in F2
        values: F=xcash, G=calc, H=1
[3] A="Costs"
[5] C="Total funding transferred to households"
[6] E="Grant size" | F="$" | G="input"
    H  =Inputs!H6   <- as written in H6  fmt "$"#,##0
        values: H=1000000
[7] E="Proportion of total costs transferred to households" | F="%" | G="input"
    H  =Inputs!H9   <- as written in H7  fmt 0%
        values: H=0.83
[8] E="Total funding transferred to households" | F="$" | G="calc"
    H  =H6*H7   <- as written in H8  fmt "$"#,##0
        values: H=830000
[10] A="Outputs"
[12] C="Cash transfers"
[13] E="Size of cash transfer per household" | F="$" | G="input"
    H  =Inputs!H14   <- as written in H13  fmt "$"#,##0
        values: H=1000
[14] E="Number of cash transfers made" | F="#" | G="calc"
    H  =H8/H13   <- as written in H14  fmt #,##0
        values: H=830
[15] E="People per household" | F="#" | G="input"
    H  =Inputs!H15   <- as written in H15  fmt #,##0.0
        values: H=4.7
[16] E="Size of cash transfer per person" | F="$" | G="calc"
    H  =H13/H15   <- as written in H16  fmt "$"#,##0
        values: H=212.7659574
[18] A="Outcomes"
[20] C="Baseline consumption"
[21] E="Baseline annual consumption per capita" | F="nom. $" | G="input"
    H  =Inputs!H20   <- as written in H21  fmt "$"#,##0
        values: H=285.92
[23] C="Investment returns"
[24] E="Percentage of transfers invested" | F="%" | G="input"
    H  =Inputs!H23   <- as written in H24  fmt 0%
        values: H=0.39
[25] E="Amount invested per person" | F="$" | G="calc"
    H  =H16*H24   <- as written in H25  fmt "$"#,##0
        values: H=82.9787234
[26] E="Return on investment" | F="%" | G="input"
    H  =Inputs!H24   <- as written in H26  fmt 0%
        values: H=0.1
[27] E="Annual increase in consumption per person from investment returns" | F="nom. $" | G="calc"
    H  =H25*H26   <- as written in H27  fmt "$"#,##0.00
        values: H=8.29787234
[28] E="Annual increase in ln(consumption) per person from investment returns" | F="ln($)" | G="calc"
    H  =ln(H21+H27)-ln(H21)   <- as written in H28  fmt 0.00
        values: H=0.02860850386
[29] E="Years of investment benefits" | F="#" | G="input"
    H  =Inputs!H25   <- as written in H29
        values: H=10
[30] E="Discount rate for future benefits" | F="%" | G="input"
    H  =Inputs!H26   <- as written in H30  fmt 0%
        values: H=0.04
[31] E="Present value of future increases in ln(consumption) per person (excluding the last year of expected benefits)" | F="ln($)" | G="calc"
    H  =PV(H30,(H29-1),-H28)   <- as written in H31  fmt #,##0.00
        values: H=0.2127137131
[32] E="Percent of investment returned when benefits end" | F="%" | G="input"
    H  =Inputs!H27   <- as written in H32  fmt 0%
        values: H=0.2
[33] E="Present value of ln(consumption) increase in the last year of expected benefits" | F="ln($)" | G="calc"
    H  =(ln(H21+H25*(H26+H32))-ln(H21))/(1+H30)^H29   <- as written in H33  fmt 0.00
        values: H=0.05639702837
[34] E="Present value of all future increases in ln(consumption) per person" | F="ln($)" | G="calc"
    H  =H31+H33   <- as written in H34  fmt #,##0.00
        values: H=0.2691107414
[36] C="Short-term consumption"
[37] E="Percentage of transfers not invested" | F="%" | G="calc"
    H  =1-H24   <- as written in H37  fmt 0%
        values: H=0.61
[38] E="Increase in short-term consumption per person from funds transferred" | F="$" | G="calc"
    H  =H16*H37   <- as written in H38  fmt "$"#,##0
        values: H=129.787234
[39] E="Short-term increase in ln(consumption) per person from funds transferred" | F="ln($)" | G="calc"
    H  =ln(H21+H38)-ln(H21)   <- as written in H39  fmt 0.00
        values: H=0.3742691968
[41] C="Total present value of cash transfers"
[42] E="Total present value of cash transfer per person in terms of increases in ln(consumption)" | F="ln($)" | G="calc"
    H  =H34+H39   <- as written in H42  fmt #,##0.00
        values: H=0.6433799382
[43] E="Discount to the benefits of cash from potential negative spillover effects on consumption" | F="%" | G="input"
    H  =Inputs!H30   <- as written in H43  fmt 0%
        values: H=-0.05
[44] E="Total present value of cash transfer per person, accounting for spillovers" | F="ln($)" | G="calc"
    H  =H42*(1+H43)   <- as written in H44  fmt 0.00
        values: H=0.6112109413
[45] E="Total units of increase in ln(consumption) per household" | F="ln($)" | G="calc"
    H  =H15*H44   <- as written in H45  fmt 0.00
        values: H=2.872691424
[47] A="Value of outcomes"
[49] C="Units of value generated from cash transfers"
[50] E="Number of transfers made" | F="#" | G="calc"
    H  =H8/H13   <- as written in H50
        values: H=830
[51] E="Total units of increase in ln(consumption)" | F="ln($)" | G="calc"
    H  =H45*H50   <- as written in H51  fmt 0
        values: H=2384.333882
[52] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="#" | G="input"
    H  =Inputs!H36   <- as written in H52  fmt 0.00
        values: H=1.442695041
[53] E="Total units of value generated" | F="#" | G="calc"
    H  =H51*H52   <- as written in H53  fmt #,##0
        values: H=3439.866667
[54] E="Units of value generated per dollar spent" | F="#" | G="calc"
    H  =H53/H6   <- as written in H54  fmt #,##0.000
        values: H=0.003439866667
[56] C="Contribution of each outcome to overall cost-effectiveness"
[57] E="Percent of modeled benefits coming from investment returns in the future" | F="%" | G="calc"
    H  =H34/H42   <- as written in H57  fmt 0%
        values: H=0.4182765509
[58] E="Percent of modeled benefits coming from short-term consumption increases" | F="%" | G="calc"
    H  =H39/H42   <- as written in H58  fmt 0%
        values: H=0.5817234491
[60] A="Adjustments"
[62] C="Supplemental charity-level adjustments"
[63] D="Risk of wastage"
[64] E="Double treatment" | F="%" | G="input"
    H  =Inputs!H42   <- as written in H64  fmt 0%
        values: H=0
[65] E="Ineffective goods" | F="%" | G="input"
    H  =Inputs!H43   <- as written in H65  fmt 0%
        values: H=0
[66] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" | F="%" | G="input"
    H  =Inputs!H44   <- as written in H66  fmt 0%
        values: H=-0.03
[67] E="Total adjusment for risk of wastage" | F="%" | G="calc"
    H  =SUM(H64:H66)   <- as written in H67  fmt 0%
        values: H=-0.03
[68] D="Quality of monitoring and evaluation"
[69] E="Misappropriation without monitoring results" | F="%" | G="input"
    H  =Inputs!H46   <- as written in H69  fmt 0%
        values: H=0
[70] E="Misappropriation without monitoring results" | F="%" | G="input"
    H  =Inputs!H47   <- as written in H70  fmt 0%
        values: H=0
[71] E="Total adjustment for quality of monitoring and evaluation" | F="%" | G="calc"
    H  =SUM(H69:H70)   <- as written in H71  fmt 0%
        values: H=0
[72] D="Confidence in funds being used for intended purpose"
[73] E="Change of priorities" | F="%" | G="input"
    H  =Inputs!H49   <- as written in H73  fmt 0%
        values: H=0
[74] E="Non-funding bottlenecks" | F="%" | G="input"
    H  =Inputs!H50   <- as written in H74  fmt 0%
        values: H=0
[75] E="Within-org fungibility" | F="%" | G="input"
    H  =Inputs!H51   <- as written in H75  fmt 0%
        values: H=-0.05
[76] E="Total adjustment for confidence in funds being used for intended purpose" | F="%" | G="calc"
    H  =SUM(H73:H75)   <- as written in H76  fmt 0%
        values: H=-0.05
[78] D="Total supplemental charity-level adjustment" | F="%" | G="calc"
    H  =sum(H67,H71,H76)   <- as written in H78  fmt 0%
        values: H=-0.08
[80] C="Supplemental intervention-level adjustments"
[81] E="Changes in purchasing power parity (PPP) and exchange rates" | F="%" | G="input"
    H  =Inputs!H54   <- as written in H81  fmt 0%
        values: H=-0.07
[82] E="Developmental effects" | F="%" | G="input"
    H  =Inputs!H55   <- as written in H82  fmt 0%
        values: H=0.05
[83] E="Reduced morbidity" | F="%" | G="input"
    H  =Inputs!H56   <- as written in H83  fmt 0%
        values: H=0.04
[84] E="Child mortality effects" | F="%" | G="input"
    H  =Inputs!H57   <- as written in H84  fmt 0%
        values: H=0.04
[86] D="Total supplemental intervention-level adjustment" | F="%" | G="calc"
    H  =sum(Inputs!H54:H57)   <- as written in H86  fmt 0%
        values: H=0.06
[88] A="Cost-effectiveness (after all adjustments)"
[90] C="Cost-effectiveness after all adjustments"
[91] E="Total units of value generated, after accounting for all adjustments" | F="UoV" | G="calc"
    H  =H53*(1+H78)*(1+H86)   <- as written in H91  fmt #,##0
        values: H=3354.557974
[92] E="Units of value generated per philanthropic dollar spent, after accounting for all adjustments" | F="UoV / $" | G="calc"
    H  =H91/H6   <- as written in H92  fmt #,##0.000
        values: H=0.003354557974
[93] E="Cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program, after all adjustments" | F="xcash" | G="calc"
    H  =H92/H92   <- as written in H93  fmt #,##0.0
        values: H=1
```
