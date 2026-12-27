# Effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effects"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="India" | H="Pakistan" | I="China" | J="Nigeria" | K="Bangladesh" | L="Indonesia" | M="Egypt" | N="Brazil" | O="Tajikistan" | P="Ethiopia" | Q="Malaysia"
[3] A="Effect 1: Direct depression symptom reduction (primary pathway)"
[4] A="1.1 Overall Effect size - Method (1) converting PHQ-9 Scores to DALY burden"
[5] A="Adjusted effect size - DALYs" | C="Calculation" | E="DALY/Year"
    F  =F7*(1+F8)*(1+F9)*(1+F10)*(1+F11)   <- as written in F5  fmt #,##0.00
        values: F=0.0785749578
[6] A="Adjusted effect size - WELLBYs" | B="Conversion from DALY to WELLBYs as reported by founder's pledge (FP), at 1 DALY to 3.82 WELLBYs" | C="Calculation" | E="WELLBYs/ Year"
    F  =F5*3.82   <- as written in F6  fmt #,##0.00
        values: F=0.3001563388
[7] A="Effect Size - DALY per year per person treated, on average" | C="Calculation" | E="DALY/ Year"
    F  ='Effects WHO Step-by-Step'!AJ3   <- as written in F7  fmt #,##0.00
        values: F=0.1252543677
[8] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" | B="Small sample sizes across studies Note that this could be a bigger discount. HLI used 50%." | C="Subjective estimation" | E="%"
    F  entered values: F=-0.1  fmt 0%
[9] A="Differential attrition discount Attrition Discount" | B="There is differential attrition between treatment and control groups in the study, where there is more attrition in the control group, which can bias the results" | C="Calculation" | E="%"
    F  ='Attrition Rates Discount from R'!AD4   <- as written in F9  fmt 0%
        values: F=-0.06115565447
[10] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" | B="Evidence largely from Lebanon with refugees. We provide additional discounts below." | C="Subjective estimation" | E="%"
    F  entered values: F=-0.08  fmt 0%
[11] A="External validity adjustment to account for the gap between RCT completion rates and real-world completion in Kaya Guides’ implementation." | B="We apply a discount to reflect higher attrition in Kaya Guides’ real-world implementation compared with the RCTs." | C="Calculation" | E="%"
    F  ='Adjustments Based on Kaya Guide'!F3   <- as written in F11  fmt 0%
        values: F=-0.1930114999
[13] A="1.2 Overall Effect size - Method (2) converting Standard Deviation Effect Sizes to WELLBYs"
[14] A="Adjusted effect size - WELLBYs" | B="=Effect size * (1+Internal validity adjustment) * (1+External validity adjustment)" | C="Calculation" | E="WELLBYs/ person reached"
    F  =F20*(1+F8)*(1+F9)*(1+F10)*(1+F11)   <- as written in F14  fmt 0.00
        values: F=0.4424620505
[15] A="Adjusted effect size - DALYs" | B="Conversion from DALY to WELLBYs as reported by founder's pledge (FP), at 1 DALY to 3.82 WELLBYs" | C="Calculation" | E="DALYs/Person/Year"
    F  =F14/3.82   <- as written in F15  fmt 0.00
        values: F=0.1158277619
[16] A="Effect Size - SDs, on average (immediately post treatment)" | B="Took the average SDs (either in Hedges' g or SMD) of each WHO Step by Step study (4 RCTs). Each effect size was multiplied by a weight based on sample size and how similar it is to our TOC (population treated)." | C="Calculation" | E="SD"
    F  ='Effects in SDs WHO Step-by-Step'!H3*'Effects in SDs WHO Step-by-Step'!Q3+'Effects in SDs WHO Step-by-Step'!H7*'Effects in SDs WHO Step-by-Step'!Q7+'Effects in SDs WHO Step-by-Step'!H15*'Effects in SDs WHO Step-by-Step'!Q15+'Effects in SDs WHO Step-by-Step'!H19*'Effects in SDs WHO Step-by-Step'!Q19   <- as written in F16  fmt #,##0.00
        values: F=0.4121367647
[17] A="Effect Size - SDs, on average (at 3 month follow up)" | B="Took the average SDs at 3 months (either in Hedges' g or SMD) of each WHO Step by Step study (4 RCTs). Each effect size was multiplied by a weight based on sample size and how similar it is to our TOC (population treated)." | C="Calculation" | E="SD"
    F  ='Effects in SDs WHO Step-by-Step'!H4*'Effects in SDs WHO Step-by-Step'!Q4+'Effects in SDs WHO Step-by-Step'!H8*'Effects in SDs WHO Step-by-Step'!Q8+'Effects in SDs WHO Step-by-Step'!H16*'Effects in SDs WHO Step-by-Step'!Q16+'Effects in SDs WHO Step-by-Step'!H20*'Effects in SDs WHO Step-by-Step'!Q20   <- as written in F17  fmt #,##0.00
        values: F=0.3526588235
[18] A="SD- Years immediately post treatment" | B="Multiple SDs * years effects last - An SD gives the size of the wellbeing change at a single point in time. SD-years estimate of total SDs accumulated over the duration of the effect. (see section 5 of HLI's Methodology)" [note] | C="Calculation" | D="https://www.happierlivesinstitute.org/research/cost-effectiveness-analysis-methodology/#ch7" | E="SD-Years"
    F  =F16*F51   <- as written in F18  fmt #,##0.000
        values: F=0.4121367647
[19] A="SD- Years (at 3 month follow up)" | B="Multiple SDs * years effects last - An SD gives the size of the wellbeing change at a single point in time. SD-years estimate of total SDs accumulated over the duration of the effect. (see section 5 of HLI's Methodology)" | C="Calculation" | D="https://www.happierlivesinstitute.org/research/cost-effectiveness-analysis-methodology/#ch7" | E="SD Years"
    F  =F17*F51   <- as written in F19  fmt #,##0.000
        values: F=0.3526588235
[20] A="WELLBYS at 3 month follow up" | B="HLI has a universal paramater they use across their evaluations, where they assument 1 SD-Years is equal to 2 WELLBYs (section 5 of HLI's Methodology). This is based on the 'general SD' of wellbeing is 2, using data Gallup World Poll in the World Happiness Report (HLI). The assumption is that this data generalized across this population, such that 1 standard deviation = 2 points on the Cantrill La…" | C="Calculation" | D="https://www.happierlivesinstitute.org/research/cost-effectiveness-analysis-methodology/#ch7" | E="WELLBYs"
    F  =F19*2   <- as written in F20  fmt #,##0.000
        values: F=0.7053176471
[23] A="Interim effect per Direct Recipient"
[24] A="DALYs per direct recipient - Method 1" | C="Calculation"
    F  =F5   <- as written in F24  fmt 0.00
        values: F=0.0785749578
[25] A="DALYs per direct recipient - Method 2" | C="Calculation"
    F  =F15   <- as written in F25  fmt 0.00
        values: F=0.1158277619
[26] A="DALYs per direct recipient - Average Methods 1 & 2" | C="Calculation"
    F  =average(F5,F15)   <- as written in F26  fmt 0.000
        values: F=0.09720135986
[27] A="WELLBYs per direct recipient - Method 1" | B="Average of WELLBys per direct recipient from two methods calculated in this CEA (method 1 and 2)" | C="Calculation"
    F  =F6   <- as written in F27  fmt 0.00
        values: F=0.3001563388
[28] A="WELLBYs per direct recipient - Method 2" | C="Calculation"
    F  =F14   <- as written in F28  fmt 0.00
        values: F=0.4424620505
[29] A="WELLBYs per direct recipient - Average of Methods 1 & 2" | C="Calculation"
    F  =average(F6,F14)   <- as written in F29  fmt 0.00
        values: F=0.3713091947
[31] A="2. Effect 2: Adjusting for Spillover Effects"
[32] A="2.1 Assumptions for household spillovers"
[33] A="Estimates on Spillover Effects from HLI per household member" | B="HLI estimates that spilover effects of 0.1624 per person in the household. This means that, if the direct recipient benefits a certain amount X from an intervention, then each household member benefits 16.24% of X." | C="Data input"
    F  entered values: F=0.1624  fmt 0.00%
[34] A="Household Size in Country, Excluding the household member" | B="Household size in the country - 1" | C="Data input" | D="Recent census data for each country"
    F  =AVERAGE(G34:Q34)   <- as written in F34  (pattern 1 of 11 in this row)  fmt 0.00
        values: F=3.43
    G  =4.4-1   <- as written in G34  (pattern 2 of 11 in this row)  fmt 0.00
        values: G=3.4
    H  =6.3-1   <- as written in H34  (pattern 3 of 11 in this row)
        values: H=5.3
    I  =3.9-1   <- as written in I34  (pattern 4 of 11 in this row)
        values: I=2.9
    J,P  =4.8-1   <- as written in J34  (pattern 5 of 11 in this row)
        values: J=3.8, P=3.8
    K  =4.9-1   <- as written in K34  (pattern 6 of 11 in this row)
        values: K=3.9
    L  =4-1   <- as written in L34  (pattern 7 of 11 in this row)
        values: L=3
    M  =3.86-1   <- as written in M34  (pattern 8 of 11 in this row)
        values: M=2.86
    N  =4.47-1   <- as written in N34  (pattern 9 of 11 in this row)
        values: N=3.47
    O  =2.8-1   <- as written in O34  (pattern 10 of 11 in this row)
        values: O=1.8
    Q  =4.5-1   <- as written in Q34  (pattern 11 of 11 in this row)
        values: Q=3.5
[35] A="2.2 Estimating Household Spillovers Effects"
[36] A="Total effect on household (non recipients) - DALYs (Method 1)" | C="Calculation"
    F  =AVERAGE(G36:Q36)   <- as written in F36  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.04376876589
    G:Q  =$F24*$F$33*G$34   <- as written in G36  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.0433859487, H=0.06763103767, I=0.03700566212, J=0.04849017796, K=0.04976623527, L=0.03828171944, M=0.0364952392, N=0.04427918882, O=0.02296903166, P=0.04849017796, Q=0.04466200601
[37] A="Total effect on household (non recipients) - DALYs (Method 2)" | C="Calculation"
    F  =AVERAGE(G37:Q37)   <- as written in F37  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.06451976988
    G:Q  =$F25*$F$33*G$34   <- as written in G37  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.06395545702, H=0.09969527124, I=0.05455024275, J=0.07147962844, K=0.07336067129, L=0.05643128561, M=0.05379782561, N=0.06527218702, O=0.03385877136, P=0.07147962844, Q=0.06583649988
[38] A="Total effect on household (non recipients) - DALYs (Average Methods 1 & 2)" | C="Calculation" | E="DALYs"
    F  =AVERAGE(G38:Q38)   <- as written in F38  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.05414426788
    G:Q  =$F26*$F$33*G$34   <- as written in G38  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.05367070286, H=0.08366315446, I=0.04577795244, J=0.0599849032, K=0.06156345328, L=0.04735650252, M=0.04514653241, N=0.05477568792, O=0.02841390151, P=0.0599849032, Q=0.05524925294
[39] A="Total effect on household (non recipients) - WELLBYs (Method 1)" | C="Calculation"
    F  =AVERAGE(G39:Q39)   <- as written in F39  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.1671966857
    G:Q  =$F27*$F$33*G$34   <- as written in G39  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.165734324, H=0.2583505639, I=0.1413616293, J=0.1852324798, K=0.1901070187, L=0.1462361683, M=0.1394118137, N=0.1691465013, O=0.08774170095, P=0.1852324798, Q=0.170608863
[40] A="Total effect on household (non recipients) - WELLBYs (Method 2)" | C="Calculation"
    F  =AVERAGE(G40:Q40)   <- as written in F40  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.2464655209
    G:Q  =$F28*$F$33*G$34   <- as written in G40  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.2443098458, H=0.3808359361, I=0.2083819273, J=0.2730521806, K=0.2802377643, L=0.215567511, M=0.2055076938, N=0.2493397544, O=0.1293405066, P=0.2730521806, Q=0.2514954295
[41] A="Total effect on household (non recipients) - WELLBYs (Average Methods 1 & 2)" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G41:Q41)   <- as written in F41  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.2068311033
    G:Q  =$F29*$F$33*G$34   <- as written in G41  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.2050220849, H=0.31959325, I=0.1748717783, J=0.2291423302, K=0.2351723915, L=0.1809018396, M=0.1724597538, N=0.2092431278, O=0.1085411038, P=0.2291423302, Q=0.2110521462
[42] A="2.3 Total Effects incl. Spillovers Effects"
[43] A="Total effect (including spillovers)- DALYs (Method 1)" | C="Calculation"
    F  =AVERAGE(G43:Q43)   <- as written in F43  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.1223437237
    G:Q  =G36+$F$24   <- as written in G43  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.1219609065, H=0.1462059955, I=0.1155806199, J=0.1270651358, K=0.1283411931, L=0.1168566772, M=0.115070197, N=0.1228541466, O=0.1015439895, P=0.1270651358, Q=0.1232369638
[44] A="Total effect (including spillovers)- DALYs (Method 2)" | C="Calculation"
    F  =AVERAGE(G44:Q44)   <- as written in F44  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.1803475318
    G:Q  =G37+$F$25   <- as written in G44  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.1797832189, H=0.2155230332, I=0.1703780047, J=0.1873073904, K=0.1891884332, L=0.1722590475, M=0.1696255875, N=0.1810999489, O=0.1496865333, P=0.1873073904, Q=0.1816642618
[45] A="Total effect (including spillovers)- DALYs (Average Methods 1 & 2)" | C="Calculation" | E="DALYs"
    F  =AVERAGE(G45:Q45)   <- as written in F45  (pattern 1 of 2 in this row)  fmt 0.000
        values: F=0.1513456277
    G:Q  =G38+$F$26   <- as written in G45  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.1508720627, H=0.1808645143, I=0.1429793123, J=0.1571862631, K=0.1587648131, L=0.1445578624, M=0.1423478923, N=0.1519770478, O=0.1256152614, P=0.1571862631, Q=0.1524506128
[46] A="Total effect (including spillovers)- WELLBYs (Method 1)" | C="Calculation"
    F  =AVERAGE(G46:Q46)   <- as written in F46  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.4673530245
    G:Q  =G39+$F$27   <- as written in G46  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.4658906628, H=0.5585069027, I=0.4415179681, J=0.4853888186, K=0.4902633575, L=0.446392507, M=0.4395681525, N=0.4693028401, O=0.3878980397, P=0.4853888186, Q=0.4707652017
[47] A="Total effect (including spillovers)- WELLBYs (Method 2)" | C="Calculation"
    F  =AVERAGE(G47:Q47)   <- as written in F47  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.6889275715
    G:Q  =G40+$F$28   <- as written in G47  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.6867718964, H=0.8232979867, I=0.6508439779, J=0.7155142312, K=0.7226998149, L=0.6580295616, M=0.6479697444, N=0.691801805, O=0.5718025572, P=0.7155142312, Q=0.6939574801
[48] A="Total effect (including spillovers)- WELLBYs (Average Methods 1 & 2)" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G48:Q48)   <- as written in F48  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.578140298
    G:Q  =G41+$F$29   <- as written in G48  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.5763312796, H=0.6909024447, I=0.546180973, J=0.6004515249, K=0.6064815862, L=0.5522110343, M=0.5437689485, N=0.5805523225, O=0.4798502984, P=0.6004515249, Q=0.5823613409
[49]
    F  =F21   <- as written in F49
        values: F=
[50] A="3. Timing of effect"
[51] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" | B="We estimate that the effects would last 1 year without decay, which HLI agreed with in a quick conversation. HLI would suggest the effects last for longer, but with a decay and that would roughly equate to a 1 year effect without decay." | C="Subjective estimation" | E="Year"
    F  entered values: F=1
[52] A="Delay on impact starting from intervention date [Suggest: 0]" | B="Zero delay - participants begin benefiting during the 5-week intervention period. Effects measured at 8 weeks (post-intervention) and 3 months." | C="Data input" | D="WHO Lebanon trial timeline: 5-week intervention, assessment at 8 weeks and 3 months" | E="Year"
    F  entered values: F=0
[53] A="Number of years to reach at-scale delivery/policy implementation" | B="From tractability & counterfactuals tab" | C="Subjective estimation" | D="Tractability & Counterfactuals" | E="Year"
    F  ='Tractability & Counterfactuals'!F7   <- as written in F53  fmt #,##0.00
        values: F=5
[54] B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation"
    A  ="Value of impact in year of intervention (discounted) in DALYs, per "&'Assumptions & Guidance'!B6 & " (Method 1)"   <- as written in A54  (pattern 1 of 4 in this row)
        values: A=Value of impact in year of intervention …
    E  ='Assumptions & Guidance'!B8   <- as written in E54  (pattern 2 of 4 in this row)
        values: E=
    F  =AVERAGE(G54:Q54)   <- as written in F54  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1140161231
    G:Q  =(G43)*(1-'Assumptions & Guidance'!$B$10)^$F$53   <- as written in G54  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1136593632, H=0.1362541557, I=0.1077133651, J=0.1184161616, K=0.1196053612, L=0.1089025648, M=0.1072376853, N=0.1144918029, O=0.0946321695, P=0.1184161616, Q=0.1148485628
    D  EMPTY (no value, no formula)
[55] B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation"
    A  ="Value of impact in year of intervention (discounted) in DALYs, per "&'Assumptions & Guidance'!B6 & " (Method 2)"   <- as written in A55  (pattern 1 of 4 in this row)
        values: A=Value of impact in year of intervention …
    E  ='Assumptions & Guidance'!B9   <- as written in E55  (pattern 2 of 4 in this row)
        values: E=
    F  =AVERAGE(G55:Q55)   <- as written in F55  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1680717715
    G:Q  =(G44)*(1-'Assumptions & Guidance'!$B$10)^$F$53   <- as written in G55  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1675458699, H=0.2008529733, I=0.1587808427, J=0.1745578917, K=0.1763108971, L=0.1605338481, M=0.1580796405, N=0.1687729737, O=0.1394977828, P=0.1745578917, Q=0.1692988754
    D  EMPTY (no value, no formula)
[56] B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation"
    A  ="Value of impact in year of intervention (discounted) in DALYs, per "&'Assumptions & Guidance'!B6 & " (Method 1 & 2)"   <- as written in A56  (pattern 1 of 4 in this row)
        values: A=Value of impact in year of intervention …
    E  ='Assumptions & Guidance'!B7   <- as written in E56  (pattern 2 of 4 in this row)
        values: E=DALY
    F  =AVERAGE(G56:Q56)   <- as written in F56  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1410439473
    G:Q  =(G45)*(1-'Assumptions & Guidance'!$B$10)^$F$53   <- as written in G56  (pattern 4 of 4 in this row)  fmt #,##0.000000
        values: G=0.1406026165, H=0.1685535645, I=0.1332471039, J=0.1464870266, K=0.1479581292, L=0.1347182064, M=0.1326586629, N=0.1416323883, O=0.1170649762, P=0.1464870266, Q=0.1420737191
    D  EMPTY (no value, no formula)
[57] A="Value of impact in year of intervention (discounted) in WELLBYs, per Person treated (Method 1)" | B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G57:Q57)   <- as written in F57  (pattern 1 of 2 in this row)  fmt 0.000
        values: F=0.4355415901
    G:Q  =G46*(1-'Assumptions & Guidance'!$B$10)^$F$53   <- as written in G57  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: G=0.4341787673, H=0.5204908746, I=0.4114650549, J=0.4523497373, K=0.4568924797, L=0.4160077974, M=0.4096479579, N=0.437358687, O=0.3614948875, P=0.4523497373, Q=0.4387215098
[58] A="Value of impact in year of intervention (discounted) in WELLBYs, per Person treated (Method 2)" | B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G58:Q58)   <- as written in F58  (pattern 1 of 2 in this row)  fmt 0.000
        values: F=0.6420341673
    G:Q  =G47*(1-'Assumptions & Guidance'!$B$10)^$F$53   <- as written in G58  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: G=0.6400252231, H=0.7672583581, I=0.6065428191, J=0.6668111462, K=0.673507627, L=0.6132392999, M=0.6038642268, N=0.6447127596, O=0.5328815304, P=0.6668111462, Q=0.6467217039
[59] A="Value of impact in year of intervention (discounted) in WELLBYs, per Person treated (Method 1 & 2)" | B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G59:Q59)   <- as written in F59  (pattern 1 of 2 in this row)  fmt 0.000
        values: F=0.5387878787
    G:Q  =G48*(1-'Assumptions & Guidance'!$B$10)^$F$53   <- as written in G59  (pattern 2 of 2 in this row)  fmt #,##0.000000
        values: G=0.5371019952, H=0.6438746163, I=0.509003937, J=0.5595804417, K=0.5652000534, L=0.5146235486, M=0.5067560923, N=0.5410357233, O=0.447188209, P=0.5595804417, Q=0.5427216068
[61] A="4. Costs/Disbenefits to beneficiaries"
[62] B="I can't think of any health disbenefits from this." | C="Subjective estimation"
    A  ="Health disbenefits per "&'Assumptions & Guidance'!B6&" per year"   <- as written in A62
        values: A=Health disbenefits per Person treated pe…
    F  entered values: F=0
[63] A="Cost per beneficiary per year" [note] | B="- This is free and they can do it remotely. - 15-20 minutes per week for the call, and ~1 hour per week on the module. - I could see an argument that this could make them more productive economically, so there would be additional benefit if anything, not a disbenefit." | C="Subjective estimation"
    F  entered values: F=0
[66] A="5. Total impact per person"
[67] B="= Sum off all Benefits - Disbenefits" | C="Calculation" | E="DALYs"
    A  ="Total net "&'Assumptions & Guidance'!B7&" per "&'Assumptions & Guidance'!B6&" (Method 1)"   <- as written in A67  (pattern 1 of 3 in this row)
        values: A=Total net DALY per Person treated (Metho…
    F  =AVERAGE(G67:P67)   <- as written in F67  (pattern 2 of 3 in this row)  fmt 0.00
        values: F=0.1139328791
    G:Q  =G54-$F$63-$F$62   <- as written in G67  (pattern 3 of 3 in this row)  fmt 0.00
        values: G=0.1136593632, H=0.1362541557, I=0.1077133651, J=0.1184161616, K=0.1196053612, L=0.1089025648, M=0.1072376853, N=0.1144918029, O=0.0946321695, P=0.1184161616, Q=0.1148485628
    D  EMPTY (no value, no formula)
[68] B="= Sum off all Benefits - Disbenefits" | C="Calculation" | E="DALYs"
    A  ="Total net "&'Assumptions & Guidance'!B7&" per "&'Assumptions & Guidance'!B6 & " (Method 2)"   <- as written in A68  (pattern 1 of 3 in this row)
        values: A=Total net DALY per Person treated (Metho…
    F  =AVERAGE(G68:P68)   <- as written in F68  (pattern 2 of 3 in this row)  fmt 0.00
        values: F=0.1679490612
    G:Q  =G55-$F$63-$F$62   <- as written in G68  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.1675458699, H=0.2008529733, I=0.1587808427, J=0.1745578917, K=0.1763108971, L=0.1605338481, M=0.1580796405, N=0.1687729737, O=0.1394977828, P=0.1745578917, Q=0.1692988754
    D  EMPTY (no value, no formula)
[69] B="= Sum off all Benefits - Disbenefits" | C="Calculation" | E="DALYs"
    A  ="Total net "&'Assumptions & Guidance'!B7&" per "&'Assumptions & Guidance'!B6 & " (Method 1 &2)"   <- as written in A69  (pattern 1 of 3 in this row)
        values: A=Total net DALY per Person treated (Metho…
    F  =AVERAGE(G69:P69)   <- as written in F69  (pattern 2 of 3 in this row)  fmt 0.00
        values: F=0.1409409701
    G:Q  =G56-$F$63-$F$62   <- as written in G69  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=0.1406026165, H=0.1685535645, I=0.1332471039, J=0.1464870266, K=0.1479581292, L=0.1347182064, M=0.1326586629, N=0.1416323883, O=0.1170649762, P=0.1464870266, Q=0.1420737191
    D  EMPTY (no value, no formula)
[70] A="Total net WELLBYs per Person treated (Method 1)" | B="= Sum off all Benefits - Disbenefits" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G70:P70)   <- as written in F70  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.4352235981
    G:Q  =G57-$F$63-$F$62   <- as written in G70  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.4341787673, H=0.5204908746, I=0.4114650549, J=0.4523497373, K=0.4568924797, L=0.4160077974, M=0.4096479579, N=0.437358687, O=0.3614948875, P=0.4523497373, Q=0.4387215098
[71] A="Total net WELLBYs per Person treated (Method 2)" | B="= Sum off all Benefits - Disbenefits" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G71:P71)   <- as written in F71  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.6415654136
    G:Q  =G58-$F$63-$F$62   <- as written in G71  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.6400252231, H=0.7672583581, I=0.6065428191, J=0.6668111462, K=0.673507627, L=0.6132392999, M=0.6038642268, N=0.6447127596, O=0.5328815304, P=0.6668111462, Q=0.6467217039
[72] A="Total net WELLBYs per Person treated (Method 1 & 2)" | B="= Sum off all Benefits - Disbenefits" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G72:P72)   <- as written in F72  (pattern 1 of 2 in this row)  fmt 0.00
        values: F=0.5383945059
    G:Q  =G59-$F$63-$F$62   <- as written in G72  (pattern 2 of 2 in this row)  fmt 0.00
        values: G=0.5371019952, H=0.6438746163, I=0.509003937, J=0.5595804417, K=0.5652000534, L=0.5146235486, M=0.5067560923, N=0.5410357233, O=0.447188209, P=0.5595804417, Q=0.5427216068
[74] A="6. Total impact per year"
[75] B="= Impact per person * reach per year (Note, the studies effect sizes were based on Intention to Treat, so they included individuals who did not complete any sessions)" | C="Calculation" | E="DALYs"
    A  ="Total net "&'Assumptions & Guidance'!B7&" per year" & " (Method 1)"   <- as written in A75  (pattern 1 of 3 in this row)
        values: A=Total net DALY per year (Method 1)
    F  =AVERAGE(G75:P75)   <- as written in F75  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=11393.28791
    G:Q  =G67*Reach!$F$4   <- as written in G75  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=11365.93632, H=13625.41557, I=10771.33651, J=11841.61616, K=11960.53612, L=10890.25648, M=10723.76853, N=11449.18029, O=9463.21695, P=11841.61616, Q=11484.85628
    D  EMPTY (no value, no formula)
[76] B="= Impact per person * reach per year (Note, the studies effect sizes were based on Intention to Treat, so they included individuals who did not complete any sessions)" | C="Calculation" | E="DALYs"
    A  ="Total net "&'Assumptions & Guidance'!B7&" per year" & " (Method 2)"   <- as written in A76  (pattern 1 of 3 in this row)
        values: A=Total net DALY per year (Method 2)
    F  =AVERAGE(G76:P76)   <- as written in F76  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=16794.90612
    G:Q  =G68*Reach!$F$4   <- as written in G76  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=16754.58699, H=20085.29733, I=15878.08427, J=17455.78917, K=17631.08971, L=16053.38481, M=15807.96405, N=16877.29737, O=13949.77828, P=17455.78917, Q=16929.88754
    D  EMPTY (no value, no formula)
[77] B="= Impact per person * reach per year (Note, the studies effect sizes were based on Intention to Treat, so they included individuals who did not complete any sessions)" | C="Calculation" | E="DALYs"
    A  ="Total net "&'Assumptions & Guidance'!B7&" per year" & " (Method 1 & 2)"   <- as written in A77  (pattern 1 of 3 in this row)
        values: A=Total net DALY per year (Method 1 & 2)
    F  =AVERAGE(G77:P77)   <- as written in F77  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=14094.09701
    G:Q  =G69*Reach!$F$4   <- as written in G77  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=14060.26165, H=16855.35645, I=13324.71039, J=14648.70266, K=14795.81292, L=13471.82064, M=13265.86629, N=14163.23883, O=11706.49762, P=14648.70266, Q=14207.37191
    D  EMPTY (no value, no formula)
[78] A="Total net WELLBYs per year (Method 1)" | B="= Impact per person * reach per year (Note, the studies effect sizes were based on Intention to Treat, so they included individuals who did not complete any sessions)" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G78:P78)   <- as written in F78  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=43522.35981
    G:Q  =G70*Reach!$F$4   <- as written in G78  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=43417.87673, H=52049.08746, I=41146.50549, J=45234.97373, K=45689.24797, L=41600.77974, M=40964.79579, N=43735.8687, O=36149.48875, P=45234.97373, Q=43872.15098
[79] A="Total net WELLBYs per year (Method 2)" | B="= Impact per person * reach per year (Note, the studies effect sizes were based on Intention to Treat, so they included individuals who did not complete any sessions)" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G79:P79)   <- as written in F79  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=64156.54136
    G:Q  =G71*Reach!$F$4   <- as written in G79  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=64002.52231, H=76725.83581, I=60654.28191, J=66681.11462, K=67350.7627, L=61323.92999, M=60386.42268, N=64471.27596, O=53288.15304, P=66681.11462, Q=64672.17039
[80] A="Total net WELLBYs per year (Method 1 & 2)" | B="= Impact per person * reach per year (Note, the studies effect sizes were based on Intention to Treat, so they included individuals who did not complete any sessions)" | C="Calculation" | E="WELLBYs"
    F  =AVERAGE(G80:P80)   <- as written in F80  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=53839.45059
    G:Q  =G72*Reach!$F$4   <- as written in G80  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=53710.19952, H=64387.46163, I=50900.3937, J=55958.04417, K=56520.00534, L=51462.35486, M=50675.60923, N=54103.57233, O=44718.8209, P=55958.04417, Q=54272.16068
```
