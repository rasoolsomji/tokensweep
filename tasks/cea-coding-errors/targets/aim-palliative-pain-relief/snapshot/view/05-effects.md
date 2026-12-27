# Effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effects"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="India" | H="Nigeria" | I="Lesotho" | J="Eswatini" | K="Zambia" | L="Mozambique" | M="Tanzania" | N="Malawi" | O="Ethiopia" | P="Kenya"
[3] A="Core DALY burden, per person requiring palliative care"
[4] A="DALY burden per patient treated with opioids in palliative care" [note] | B="Multiplied daily DALY by 14 (chosen avg PC treatment length)" | C="Calculation" | E="DALY" | G:P="-"
    F  =F5*F7   <- as written in F4  fmt #,##0.00
        values: F=0.01835896815
[5] A="Average palliative care treatment length" | B="Range 14 - 90 days. HLI use 2 weeks as that is the length of time Pallium treat palliative care patients in Kerala state." | C="Data input" | E="Days" | G:P="-"
    F  entered values: F=14  fmt #,##0
[6] A="Average GBD weight of having diseases requiring palliative care" | B="Averaged all sequelae falling into relevant groups. n = 188 diseases (cancer, HIV/AIDS, COPD, neurological diseases etc.). Average DALY cost of these diseases for a year = 0.48 (0.33-0.62)" | C="Data input" | D="Relevant GBD Weights 2023" | E="DALY" | G:P="-"
    F  ='Relevant GBD Weights 2023'!$D$2   <- as written in F6  fmt #,##0.00
        values: F=0.4786445267
[7] A="Average daily DALY cost" | B="Converted annual DALY to daily DALY each untreated day in palliative care costs about this" | C="Calculation" | E="DALY" | G:P="-"
    F  =$F$6/365   <- as written in F7  fmt #,##0.0000
        values: F=0.001311354868
[9] A="Adjusting for Spillover effect"
[10] A="Additional DALYs burden per patient due to spillover effect" | B="effect on recipient * spillover rate * non-recipient household size" | C="Calculation" | E="DALY"
    F  =AVERAGE(G10:P10)   <- as written in F10  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=0.01006255044
    G:P  =PRODUCT($F$4,$F$11,G12)   <- as written in G10  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=0.01013708785, H=0.01132968642, I=0.008199115174, J=0.008944489281, K=0.01132968642, L=0.01013708785, M=0.01103153678, N=0.009838938209, O=0.01132968642, P=0.008348189995
[11] A="Spillover effect multiplier for those in the household benefitting from patient's pain relief" | B="16.24% of the DALY averted per patient" | C="Calculation" | D="https://www.happierlivesinstitute.org/report/the-wellbeing-cost-effectiveness-of-strongminds-and-friendship-bench-combining-a-systematic-review-and-meta-analysis-with-charity-related-data-nov-2024-update/" | E="DALY" | G:P="-"
    F  entered values: F=0.1624  fmt 0.00%
[12] A="Average additional people in the household" [note] | B="Household size in the country - 1" | C="Subjective estimation" | D="Recent census data for each country" | E="Count"
    F  =AVERAGE(G12:P12)   <- as written in F12  (pattern 1 of 8 in this row)  fmt #,##0
        values: F=3.375
    G,L  =4.4-1   <- as written in G12  (pattern 2 of 8 in this row)
        values: G=3.4, L=3.4
    H,K,O  =4.8-1   <- as written in H12  (pattern 3 of 8 in this row)
        values: H=3.8, K=3.8, O=3.8
    I  =AVERAGE(3.6,3.9)-1   <- as written in I12  (pattern 4 of 8 in this row)
        values: I=2.75
    J  =4-1   <- as written in J12  (pattern 5 of 8 in this row)
        values: J=3
    M  =4.7-1   <- as written in M12  (pattern 6 of 8 in this row)
        values: M=3.7
    N  =4.3-1   <- as written in N12  (pattern 7 of 8 in this row)
        values: N=3.3
    P  =3.8-1   <- as written in P12  (pattern 8 of 8 in this row)
        values: P=2.8
[14] A="Adjusting for Side effects"
[15] A="Expected dis-benefit of opioid medication, per patient" | C="Calculation" | E="DALY" | G:P="-"
    F  =((F16/365)*F5)*F17   <- as written in F15  fmt #,##0.000
        values: F=0.000138147741
[16] A="Side effect GBD weight" | B="Using health state: "has pain in the belly and feels nauseous. The person has difficulties with daily activities." See GBD Weights 2023 Tab." | C="Data input" | E="DALY" | G:P="-"
    F  ='GBD Weights 2023'!$D$1897   <- as written in F16  fmt 0.00
        values: F=0.114339967
[17] A="Prevalence of side effects due to opioid administration for cancer-related and chronic noncancer pain / palliative care" [note] | B="% likelihood of side effects" | C="Data input" | D="https://www-sciencedirect-com.dcu.idm.oclc.org/science/article/pii/S152659000300556X" | E="%" | G:P="-"
    F  =average(2.7,3.6)/100   <- as written in F17  fmt 0.00%
        values: F=0.0315
[19] A="Adjusting for p(treatment success)"
[20] A="Expected alleviation of pain" | C="Calculation" | E="%" | G:P="-"
    F  =PRODUCT(F21,F22)   <- as written in F20  fmt 0%
        values: F=0.72
[21] A="P(patient response to treatment)" | B="Expect 90% of people to respond to opioids" | C="Data input" | D="https://ascopubs.org/doi/10.1200/JCO.22.02198? https://pmc.ncbi.nlm.nih.gov/articles/PMC6483487/?" | E="%" | G:P="-"
    F  entered values: F=0.9  fmt 0%
[22] A="Magnitude of pain relief among responders" | B="Expect an 80% reduction of pain from response to opioids" | C="Data input" | D="https://ascopubs.org/doi/10.1200/JCO.22.02198? https://pmc.ncbi.nlm.nih.gov/articles/PMC6483487/?" | E="%" | G:P="-"
    F  entered values: F=0.8  fmt 0%
[24] A="Total DALY alleviation - per person succesfully treated"
[25] A="Net DALYs alleviated per patient" | C="Calculation" | E="DALY"
    F  =AVERAGE(G25:P25)   <- as written in F25  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=0.02032534564
    G:P  =(G26*$F$20)-$F$15   <- as written in G25  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=0.02037901258, H=0.02123768355, I=0.01898367225, J=0.01952034161, K=0.02123768355, L=0.02037901258, M=0.02102301581, N=0.02016434483, O=0.02123768355, P=0.01909100612
[26] A="DALY burden per patient treated with opioids in palliative care" [note] | B="Patient DALY + Spillover DALY" | C="Calculation" | E="DALY"
    F  =AVERAGE(G26:P26)   <- as written in F26  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=0.02842151859
    G:P  =$F$4+G10   <- as written in G26  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=0.028496056, H=0.02968865457, I=0.02655808332, J=0.02730345743, K=0.02968865457, L=0.028496056, M=0.02939050493, N=0.02819790636, O=0.02968865457, P=0.02670715814
[28] A="Reach - from reach tab"
[29] A="Additional patients" | C="Calculation" | D="Reach" | E="Count"
    F:P  =Reach!F11   <- as written in F29  fmt #,##0
        values: F=1216749.6, G=8695566, H=1410750, I=14256, J=7722, K=130086, L=211464, M=419364, N=131868, O=804870, P=341550
[31] A="Total DALY alleviation - per person succesfully treated (time-discounted)"
[32] C="Calculation"
    A  ="Value of impact in year of intervention (discounted), per "&'Assumptions & Guidance'!B6   <- as written in A32  (pattern 1 of 4 in this row)  fmt #,##0
        values: A=Value of impact in year of intervention …
    E  ='Assumptions & Guidance'!B7   <- as written in E32  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=DALY
    F  =AVERAGE(G32:P32)   <- as written in F32  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=145584.5089
    G:P  =FV(-'Assumptions & Guidance'!$B$10, $F$33, -G25*G29)* (1-'Assumptions & Guidance'!$B$10)^$F$34   <- as written in G32  (pattern 4 of 4 in this row)  fmt #,##0
        values: G=1032972.614, H=174648.5639, I=1577.559428, J=878.6684355, K=16104.436, L=25120.44884, M=51391.81755, N=15499.98757, O=99641.60172, P=38009.39187
    B,D  EMPTY (no value, no formula)
[33] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | B="Pallium estimate that their advocacy sped up the process by 5-8 years. HLI think that this is an underestimate. We factor 6.5 years of benefits to account for how policy change would impact future patients at scale." | C="Subjective estimation" | E="Years" | G:P="-"
    F  =AVERAGE(5,8)   <- as written in F33  fmt #,##0.00
        values: F=6.5
[34] A="Number of years to reach at-scale delivery/policy implementation" | C="Calculation" | D="Tractability & Counterfactuals" | E="Years" | G:P="-"
    F  ='Tractability & Counterfactuals'!$F$9   <- as written in F34  fmt #,##0.00
        values: F=5
```
