# June 2025 UPDATE Simple CEA for

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] F="unit" | G="type" | H="All locations" | I="Nigeria (Niger)" | J="75% confidence intervals" | K="Cost-effectiveness range (xcash)" | L="Notes"
[3] A="Simple CEA"
[5] C="Grant"
[6] E="Grant size" | F="$" | G="input" | H="-" | L="Original October 2023 grant of $420,291 plus July 2025 grant of $409,540 (added on "Inputs" sheet here)."
    I  =Inputs!X8   <- as written in I6  fmt "$"#,##0
        values: I=829831
[8] C="Under-5 mortality benefits"
[9] E="% of children reached" | F="%" | G="input" | J="58.3%-86.6%" | L="Lower bound = coverage MC achieved in last round of VAS+SMC Upper bound = coverage from last MNCHW Source: Malaria Consortium, "Evaluation of the effect of integration of vitamin A supplementation with Seasonal Malaria Chemoprevention on Maternal Newborn and Child Health Weeks in Niger state, Nigeria," 2024 (unpublished)."
    I  ='Main CEA'!H40   <- as written in I9  fmt 0.00%
        values: I=0.67005
    K  entered values: K=45977  fmt m-d
[10] E="Number of people under age 5 reached" | F="#" | G="calc" | H="-" | L="Updated to reflect MC's final plan for number of children to target (1.68 million). Source: GiveWell, non-verbatim notes from call with Malaria Consortium (June 16, 2025), unpublished."
    I  =1680000*I9   <- as written in I10  fmt #,##0
        values: I=1125684
[11] E="Proportion of children reached who would have received VAS without this program" | F="%" | G="input" | H="-" | J="20%-60%" | K="8-17" | L="40% comes from a previous model's central estimate of historic coverage. While last year's actual coverage was 86.6%, suggesting higher counterfactual coverage, MC has since discouraged VAS delivery through MNCHWs, justifying our assumption here that lower coverage would occur without this program. Source: Malaria Consortium, "Evaluation of the effect of integration of vitamin A supplementation wi…"
    I  entered values: I=0.4  fmt 0%
[12] E="All-cause mortality rate among 6-to-59-month-olds in the absence of VAS" | F="%" | G="input" | H="-"
    I  ='Main CEA'!X55   <- as written in I12  fmt 0.00%
        values: I=0.009466240368
[13] E="Expected reduction in all-cause mortality among 6-to-59-month-olds receiving VAS" | F="%" | G="input" | L="This value is already adjusted for the effects of a single round (see "Main CEA" sheet here)."
    H  ='Main CEA'!H$56   <- as written in H13  (pattern 1 of 2 in this row)
        values: H=-
    I  ='Main CEA'!X54   <- as written in I13  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.03178456338
[14] E="Number of deaths averted among people under age 5" | F="#" | G="calc" | H="-"
    I  =I10*(1-I11)*I12*I13   <- as written in I14  fmt #,##0
        values: I=203.2176952
[16] C="Initial cost-effectiveness estimate (mortality benefits only)"
[17] E="Cost per under-5 death averted" | F="$" | G="calc" | H="-"
    I  =I6/I14   <- as written in I17  fmt "$"#,##0
        values: I=4083.458378
[18] E="Moral value of averting the death of a person under age 5" | F="UoV" | G="input"
    H  ='Main CEA'!H$69   <- as written in H18  (pattern 1 of 2 in this row)  fmt 0
        values: H=118.73259
    I  ='Main CEA'!X$69   <- as written in I18  (pattern 2 of 2 in this row)
        values: I=-
[19] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I  =((I14*$H18)/I6)/'Main CEA'!$H$94   <- as written in I19  fmt #,##0.0
        values: I=8.667902389
[21] C="Percentage of program impact coming from different benefits"
[22] E="Proportion of total units of value attributed to mortality reduction among people under age 5" | F="%" | G="input" | H="-"
    I  ='Main CEA'!X98   <- as written in I22  fmt 0%
        values: I=0.8503157808
[23] E="Proportion of total units of value attributed to long-term income increases" | F="%" | G="input" | H="-"
    I  ='Main CEA'!X99   <- as written in I23  fmt 0%
        values: I=0.1496842192
[25] C="Supplemental adjustments"
[26] E="Adjustment for charity-level factors" | F="%" | G="input" | H="-" | L="See the adjustments included in "Main CEA" sheet here."
    I  ='Main CEA'!X121   <- as written in I26  fmt 0%
        values: I=0
[27] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | H="-" | L="See the adjustments included in "Main CEA" sheet here."
    I  ='Main CEA'!X133   <- as written in I27  fmt 0%
        values: I=0.265
[28] E="Adjustment for leverage" | F="%" | G="input" | H="-" | L="We have adjusted the "Leverage/Funging" sheet to reflect our estimation that, without GiveWell's support, there is a 95% chance this program goes unfunded and 5% chance that other funders would cover the gap."
    I  =LeverageFunging!X127   <- as written in I28  fmt 0%
        values: I=-0.01490638162
[29] E="Adjustment for funging" | F="%" | G="input"
    H  ='Main CEA'!H$139   <- as written in H29  (pattern 1 of 2 in this row)
        values: H=-
    I  =LeverageFunging!X128   <- as written in I29  (pattern 2 of 2 in this row)  fmt 0%
        values: I=-0.04294279671
[31] C="Final cost-effectiveness estimate (mortality benefits only)"
[32] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-" | L="This cost-effectiveness estimate takes into account only the mortality benefits of the VAS portion of this grant. This sets a very conservative lower bound on the grant's actual cost-effectiveness."
    I  =I19/I22*(1+I26)*(1+I27)*(1+SUM(I28:I29))   <- as written in I32  fmt #,##0
        values: I=12.14911742
[33] E="Difference compared to final estimates from main CEA"
    I  =(I32-'Main CEA'!X3)/'Main CEA'!X3   <- as written in I33  fmt 0.0%
        values: I=0.2039850874
[34] A="Copy of simple CEA (for sensitivity analysis)"
[36] C="Grant"
[37] E="Grant size" | F="$" | G="input"
    H  =Inputs!H$8   <- as written in H37  fmt "$"#,##0
        values: H=1000000
[39] C="Under-5 mortality benefits"
[40] E="Cost per person under age 5 reached" | F="$" | G="input" | H="-"
[41] E="Number of people under age 5 reached" | F="#" | G="calc" | H="-"
[42] E="Years of effective coverage provided by nets" | F="#" | G="input" | H="-"
[43] E="Malaria-attributable mortality rate among people under 5" | F="%" | G="input"
    H  =#REF!   <- as written in H43
        values: H=#REF!
[44] E="Effect of LLIN distributions on deaths related to malaria" | F="%" | G="input"
    H  ='Main CEA'!H$56   <- as written in H44
        values: H=-
[45] E="Number of deaths averted among people under age 5" | F="#" | G="calc" | H="-"
[47] C="Initial cost-effectiveness estimate"
[48] E="Cost per under-5 death averted" | F="$" | G="calc" | H="-"
[49] E="Moral value of averting the death of a person under age 5" | F="UoV" | G="input"
    H  ='Main CEA'!H$69   <- as written in H49  fmt 0
        values: H=118.73259
[50] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
[52] C="Percentage of program impact coming from different benefits"
[53] E="Mortalities averted for people under age 5" | F="%" | G="input" | H="-"
[54] E="Mortalities averted for people over age 5" | F="%" | G="input" | H="-"
[55] E="Developmental benefits (long-term income increases)" | F="%" | G="input" | H="-"
[56] E="Additional benefits" | F="%" | G="input" | H="-"
[58] C="Downside adjustments"
[59] E="Total downside adjustment" | F="%" | G="input" | H="-"
[61] C="Leverage and funging adjustment"
[62] E="Adjustment for leverage and funging" | F="%" | G="input"
    H  ='Main CEA'!H$139   <- as written in H62
        values: H=-
[64] C="Final cost-effectiveness estimate"
[65] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
```
