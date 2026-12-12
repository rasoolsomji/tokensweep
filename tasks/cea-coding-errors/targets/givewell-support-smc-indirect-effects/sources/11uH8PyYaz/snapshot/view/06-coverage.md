# Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="For details on methodology of coverage surveys, see http://www.givewell.org/node/2770#Coveragesurveys"
[3] AH="Mathematical model for experimenting with coverage estimates (Note that the below model assumes the probability of receiving each cycle is independent of whether the child received other cycles)" | AK="-"
[4] A="2015 ACCESS-SMC coverage survey results" | N="2015 ACCESS-SMC administrative coverage estimates" | AH="Child's probability of receiving a given cycles"
    AI  entered values: AI=0.8  fmt 0%
[6] A="Country" | B="Received at least 1 cycle (either using proxy of having an SMC card or directly measured)" | C="Received at least 3 cycles" | D="Received all 4 cycles" | E="Source" | F="ACCESS-SMC's 2015 target population (subset of 3-59 month olds) for SMC" | G="Source" | H="Children 6-7yrs old who received SMC at least once" | I="Source" | N="ACCESS-SMC Country" | O="Administrative coverage (% who received 4 cycles of those targeted)" | P="Source" | Q="Average number of children treated" | R="Source" | S="-" | T="Population of children eligible for SMC, 2016" | U="Source" | V="Population targeted as % of children eligible" | W="Source" | Y="Northern Nigeria coverage survey results (from 2 of the 4 districts where Malaria Consortium worked in 2014)" | AH="Total number of cycles"
    AI  entered values: AI=4
[7] A="Burkina Faso" | E="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that around 84% of eligible children received at least 3 cycles of SMC, 69% received all 4 cycles with the remainder each receiving two cycles or less." Pg. 37, ACCESS-SMC multi-country cost analysis, August 2016" | G="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2016" | I="ACCESS-SMC private coverage information" | M="-" | N="Burkina Faso" | P="See Table 2, Pg. 18, Multi-country cost analysis ACCESS-SMC" | R="Slide 17, ACCESS-SMC Presentation, "Progress in scale-up of SMC in the Sahel," November 2016" | S="-" | U="Slide 11, http://www.malariaconsortium.org/media-downloads/824/The%20cost%20and%20impact%20of%20ACCESS-SMC" | W="Calculation" | Y="District" | Z="Received at least one cycle of SMC" | AA="Received at least 3 cycles of SMC" | AB="Received cycle 1" | AC="Received cycle 2" | AD="Received at least 3 cycle of SMC" | AE="Received cycle 4" | AF="Source" | AG="-"
    B:D,H  entered values: B=0.958, C=0.839, D=0.692, H=0.819  fmt 0%
    F,Q,T  entered values: F=649693, Q=680433, T=2433851  fmt #,##0
    O  entered values: O=1.0473  fmt 0.00%
    V  =F7/T7   <- as written in V7  fmt 0.00%
        values: V=0.2669403345
    J:L  EMPTY (no value, no formula)
[8] A="Chad" | E="ACCESS-SMC private coverage information. "However, coverage surveys conducted by LSHTM indicate that 82% of children received an SMC card (were reached), and around 60% of eligible children received at least 3 cycles and only 22.7% of the children (3 to 59 months) received the full four cycles, with the remainder each receiving three cycles or less." Pg. 41, ACCESS-SMC multi-country cost analysis,…" | G="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2017" | I="ACCESS-SMC private coverage information" | M="-" | N="Chad" | P="See Table 2, Pg. 18, Multi-country cost analysis ACCESS-SMC" | R="Slide 17, ACCESS-SMC Presentation, "Progress in scale-up of SMC in the Sahel," November 2017" | S:V="-" | W="Calculation" | Y="Dutsi" | AF="See Table 5.3, Pg. 31, Malaria Consortium, Nigeria SMC evaluation report, 2014" | AG="-" | AH="Received cycle 4"
    B:D,H  entered values: B=0.96, C=0.605, D=0.227, H=0.85  fmt 0%
    F,Q  entered values: F=275000, Q=265354  fmt #,##0
    O,Z:AE  entered values: O=0.9621, Z=0.948, AA=0.738, AB=0.906, AC=0.856, AD=0.747, AE=0.673  fmt 0.00%
    J:L,X  EMPTY (no value, no formula)
[9] A="Guinea" | E="ACCESS-SMC private coverage information" | G="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2018" | I="ACCESS-SMC private coverage information" | M="-" | N="Guinea" | P="See Table 2, Pg. 18, Multi-country cost analysis ACCESS-SMC" | R="Slide 17, ACCESS-SMC Presentation, "Progress in scale-up of SMC in the Sahel," November 2018" | S="-" | U="Slide 11, http://www.malariaconsortium.org/media-downloads/824/The%20cost%20and%20impact%20of%20ACCESS-SMC" | W="Calculation" | Y="Maiadua" | AF="See Table 5.3, Pg. 31, Malaria Consortium, Nigeria SMC evaluation report, 2015" | AG="-"
    B:D,H,AC  entered values: B=0.942, C=0.716, D=0.536, H=0.819, AC=0.52  fmt 0%
    F,Q,T  entered values: F=210047, Q=201283, T=426279  fmt #,##0
    O,Z:AB,AD:AE  entered values: O=0.9583, Z=0.751, AA=0.522, AB=0.623, AD=0.538, AE=0.458  fmt 0.00%
    V  =F9/T9   <- as written in V9  (pattern 1 of 2 in this row)  fmt 0.00%
        values: V=0.4927453616
    AH  entered values: AH=4
    AI  =BINOMDIST(AH9,AI6,AI4,false)   <- as written in AI9  (pattern 2 of 2 in this row)  fmt 0%
        values: AI=0.4096
    J:L,X  EMPTY (no value, no formula)
[10] A="Mali" | E="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that the reach of the SMC Programme in Mali has been good, with 86% of children having received an SMC card and at least one cycle of SMC; around 56% of eligible children received at least 3 cycles of SMC, 38% received all 4 cycles. Coverage of the first cycle appears to be highest at around …" | G="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2019" | I="ACCESS-SMC private coverage information" | M="-" | N="Mali" | P="See Table 2, Pg. 18, Multi-country cost analysis ACCESS-SMC" | R="Slide 17, ACCESS-SMC Presentation, "Progress in scale-up of SMC in the Sahel," November 2019" | S="-" | U="Slide 11, http://www.malariaconsortium.org/media-downloads/824/The%20cost%20and%20impact%20of%20ACCESS-SMC" | W="Calculation" | Y="Combined" | AF="See Table 5.3, Pg. 31, Malaria Consortium, Nigeria SMC evaluation report, 2016" | AG="-"
    B:D,H,AB  entered values: B=0.872, C=0.562, D=0.377, H=0.165, AB=0.75  fmt 0%
    F,Q,T  entered values: F=809638, Q=687838, T=2982007  fmt #,##0
    O,Z:AA,AC:AE  entered values: O=0.8496, Z=0.839, AA=0.618, AC=0.671, AD=0.631, AE=0.554  fmt 0.00%
    V  =F10/T10   <- as written in V10  (pattern 1 of 2 in this row)  fmt 0.00%
        values: V=0.2715077463
    AH  entered values: AH=3
    AI  =1-BINOMDIST(AH10,$AI$6,$AI$4,false)   <- as written in AI10  (pattern 2 of 2 in this row)  fmt 0%
        values: AI=0.5904
    J:L,X  EMPTY (no value, no formula)
[11] A="Niger" | E="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that fewer than 50% of the children received the full four cycles, with the remainder each receiving three cycles or less. This presumably shows that more children were reached than the coverage rate indicates but that many of them received less than the recommended four cycles...According to…" | G="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2020" | H:I="-" | M="-" | N="Niger" | P="See Table 2, Pg. 18, Multi-country cost analysis ACCESS-SMC" | R="Slide 17, ACCESS-SMC Presentation, "Progress in scale-up of SMC in the Sahel," November 2020" | S="-" | U="Slide 11, http://www.malariaconsortium.org/media-downloads/824/The%20cost%20and%20impact%20of%20ACCESS-SMC" | W="Calculation"
    B:D  entered values: B=0.82, C=0.63, D=0.45  fmt 0%
    F,Q,T  entered values: F=595901, Q=416973, T=3840600  fmt #,##0
    O  entered values: O=0.6997  fmt 0.00%
    V  =F11/T11   <- as written in V11  (pattern 1 of 2 in this row)  fmt 0.00%
        values: V=0.1551583086
    AH  entered values: AH=2
    AI  =1-BINOMDIST(AH11,$AI$6,$AI$4,false)   <- as written in AI11  (pattern 2 of 2 in this row)  fmt 0%
        values: AI=0.8464
    J:L,X:AG  EMPTY (no value, no formula)
[12] A="Nigeria" | E="See Pg. 1, ACCESS-SMC, Nigeria coverage summary report 2015." | G="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2021" | I="Pg. 1, ACCESS-SMC, Nigeria coverage summary report 2015" | M="-" | N="Nigeria" | P="See Table 2, Pg. 18, Multi-country cost analysis ACCESS-SMC" | R="Slide 17, ACCESS-SMC Presentation, "Progress in scale-up of SMC in the Sahel," November 2021" | S="-" | U="Slide 11, http://www.malariaconsortium.org/media-downloads/824/The%20cost%20and%20impact%20of%20ACCESS-SMC" | W="Calculation"
    B:D,H  entered values: B=0.773, C=0.614, D=0.424, H=0.613  fmt 0%
    F,Q,T  entered values: F=792133, Q=787467, T=11198591  fmt #,##0
    O  entered values: O=0.9941  fmt 0.00%
    V  =F12/T12   <- as written in V12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: V=0.07073505944
    AH  entered values: AH=1
    AI  =1-BINOMDIST(AH12,$AI$6,$AI$4,false)   <- as written in AI12  (pattern 2 of 2 in this row)  fmt 0%
        values: AI=0.9744
    J:L,X:AG  EMPTY (no value, no formula)
[13] A="The Gambia" | E="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that the reach of the SMC Programme in the Gambia has been excellent, with around 95% of children having received an SMC card and at least one SMC cycle, over 84% of eligible children received at least 3 cycles of SMC and only 56% of the children received the full four cycles, with the remain…" | G="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2022" | I="ACCESS-SMC private coverage information" | M="-" | N="The Gambia" | P="See Table 2, Pg. 18, Multi-country cost analysis ACCESS-SMC" | R="Slide 17, ACCESS-SMC Presentation, "Progress in scale-up of SMC in the Sahel," November 2022" | U="Slide 11, http://www.malariaconsortium.org/media-downloads/824/The%20cost%20and%20impact%20of%20ACCESS-SMC" | W="Calculation"
    B:D,H  entered values: B=0.937, C=0.843, D=0.555, H=0.3  fmt 0%
    F,Q,T  entered values: F=90925, Q=77208, T=93835  fmt #,##0
    O  entered values: O=0.8491  fmt 0.00%
    V  =F13/T13   <- as written in V13  fmt 0.00%
        values: V=0.9689881174
    J:L,S  EMPTY (no value, no formula)
[15] A="Average (weighted by population targeted in each country)" | E="Calculation" | N="Total administrative coverage" | P="Calculation. (This is total coverage as a % of all kids targeted in these countries.)" | R="Calculation"
    B:D,H  =SUMPRODUCT(B7:B13, $F7:$F13)/sum($F7:$F13)   <- as written in B15  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.8694524839, C=0.6588059259, D=0.4627982845, H=0.4628005829
    O  =Q15/sum(F7:F13)   <- as written in O15  (pattern 2 of 3 in this row)  fmt 0%
        values: O=0.910385393
    Q  =sum(Q7:Q13)   <- as written in Q15  (pattern 3 of 3 in this row)  fmt #,##0
        values: Q=3116556
    F:G,I:M  EMPTY (no value, no formula)
[18] A="2016 ACCESS-SMC coverage survey results" | N="To summarize across two years"
[19] A="Based on coverage reported as "maximum of card or recall.""
[21] A="Country" | B="Received 0 SMC cycles" | C="Received 1 SMC cycle" | D="Received 2 SMC cycles" | E="Received 3 SMC cycles" | F="Received 4 SMC cycles" | G="Children 6-7yrs old who received SMC at least once" | H="Card available" [note] | I="Slept under a bednet last night" | J="Notes" | K="Source" | L="ACCESS-SMC's 2016 target population for SMC" | O="Coverage of at least 1 cycle (either using proxy of having an SMC card or directly measured)" | P="Coverage of at least 3 cycles" | Q="Coverage of all 4 cycles" | R="Children 6-7yrs old who received SMC at least once" [note]
[22] A="Burkina Faso" | K="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Burkina_Faso.pdf"
    B:F  entered values: B=0.007, C=0.007, D=0.023, E=0.051, F=0.912  fmt 0.0%
    G,I  entered values: G=0.81, I=0.968  fmt 0%
    H  =94.1%*71.4%   <- as written in H22  (pattern 1 of 5 in this row)  fmt 0%
        values: H=0.671874
    L  ='2016 ACCESS-SMC costs'!B27   <- as written in L22  (pattern 2 of 5 in this row)  fmt #,##0
        values: L=1462033
    O  =sum(C22:F22)   <- as written in O22  (pattern 3 of 5 in this row)  fmt 0.0%
        values: O=0.993
    P  =sum(E22:F22)   <- as written in P22  (pattern 4 of 5 in this row)  fmt 0.0%
        values: P=0.963
    Q  =F22   <- as written in Q22  (pattern 5 of 5 in this row)  fmt 0.0%
        values: Q=0.912
    J,M:N  EMPTY (no value, no formula)
[23] A="Chad" | K="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Chad.pdf"
    B:F  entered values: B=0.105, C=0.227, D=0.282, E=0.233, F=0.152  fmt 0.0%
    G,I  entered values: G=0.57, I=0.971  fmt 0%
    H  =73.2%*59.7%   <- as written in H23  (pattern 1 of 5 in this row)  fmt 0%
        values: H=0.437004
    L  ='2016 ACCESS-SMC costs'!C27   <- as written in L23  (pattern 2 of 5 in this row)  fmt #,##0
        values: L=591072
    O  =sum(C23:F23)   <- as written in O23  (pattern 3 of 5 in this row)  fmt 0.0%
        values: O=0.894
    P  =sum(E23:F23)   <- as written in P23  (pattern 4 of 5 in this row)  fmt 0.0%
        values: P=0.385
    Q  =F23   <- as written in Q23  (pattern 5 of 5 in this row)  fmt 0.0%
        values: Q=0.152
    J,M:N  EMPTY (no value, no formula)
[24] A="Guinea" | K="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Guinea.pdf"
    B:F  entered values: B=0.033, C=0.032, D=0.11, E=0.095, F=0.73  fmt 0.0%
    G,I  entered values: G=0.79, I=0.835  fmt 0%
    H  =93.9%*42.6%   <- as written in H24  (pattern 1 of 5 in this row)  fmt 0%
        values: H=0.400014
    L  ='2016 ACCESS-SMC costs'!D27   <- as written in L24  (pattern 2 of 5 in this row)  fmt #,##0
        values: L=438124
    O  =sum(C24:F24)   <- as written in O24  (pattern 3 of 5 in this row)  fmt 0.0%
        values: O=0.967
    P  =sum(E24:F24)   <- as written in P24  (pattern 4 of 5 in this row)  fmt 0.0%
        values: P=0.825
    Q  =F24   <- as written in Q24  (pattern 5 of 5 in this row)  fmt 0.0%
        values: Q=0.73
    J,M:N  EMPTY (no value, no formula)
[25] A="Mali" | K="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Mali.pdf"
    B:F  entered values: B=0.086, C=0.05, D=0.096, E=0.199, F=0.569  fmt 0.0%
    G,I  entered values: G=0.53, I=0.967  fmt 0%
    H  =77.9%*33.2%   <- as written in H25  (pattern 1 of 5 in this row)  fmt 0%
        values: H=0.258628
    L  ='2016 ACCESS-SMC costs'!E27   <- as written in L25  (pattern 2 of 5 in this row)  fmt #,##0
        values: L=1479395
    O  =sum(C25:F25)   <- as written in O25  (pattern 3 of 5 in this row)  fmt 0.0%
        values: O=0.914
    P  =sum(E25:F25)   <- as written in P25  (pattern 4 of 5 in this row)  fmt 0.0%
        values: P=0.768
    Q  =F25   <- as written in Q25  (pattern 5 of 5 in this row)  fmt 0.0%
        values: Q=0.569
    J,M:N  EMPTY (no value, no formula)
[26] A="Niger" | J="Averages across 4 areas. A better approach would use a weighted average, but we didn't information on how the areas should be weighted." | K="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Niger.pdf"
    B  =average(2.5%,11%,6.2%,13.4%)   <- as written in B26  (pattern 1 of 12 in this row)  fmt 0.0%
        values: B=0.08275
    C  =average(3%,4.9%,4.8%,10%)   <- as written in C26  (pattern 2 of 12 in this row)  fmt 0.0%
        values: C=0.05675
    D  =average(11.3%,12.9%,14.3%,21%)   <- as written in D26  (pattern 3 of 12 in this row)  fmt 0.0%
        values: D=0.14875
    E  =average(19%,24.2%,22.5%,25.1%)   <- as written in E26  (pattern 4 of 12 in this row)  fmt 0.0%
        values: E=0.227
    F  =average(64.2%,47%,52.1%,30.5%)   <- as written in F26  (pattern 5 of 12 in this row)  fmt 0.0%
        values: F=0.4845
    G  =average(80%,26%,41%,25%)   <- as written in G26  (pattern 6 of 12 in this row)  fmt 0%
        values: G=0.43
    H  =average(95.9%*71.1%,86.6%*44.1%,83%*37.1%,80.4%*23.4%)   <- as written in H26  (pattern 7 of 12 in this row)  fmt 0%
        values: H=0.38995525
    I  =average(98.1%,92.7%,91.8%,91.4%)   <- as written in I26  (pattern 8 of 12 in this row)  fmt 0%
        values: I=0.935
    L  ='2016 ACCESS-SMC costs'!F27   <- as written in L26  (pattern 9 of 12 in this row)  fmt #,##0
        values: L=1119970
    O  =sum(C26:F26)   <- as written in O26  (pattern 10 of 12 in this row)  fmt 0.0%
        values: O=0.917
    P  =sum(E26:F26)   <- as written in P26  (pattern 11 of 12 in this row)  fmt 0.0%
        values: P=0.7115
    Q  =F26   <- as written in Q26  (pattern 12 of 12 in this row)  fmt 0.0%
        values: Q=0.4845
    M:N  EMPTY (no value, no formula)
[27] A="Nigeria" | K="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Nigeria.pdf"
    B:G  entered values: B=0.104, C=0.188, D=0.207, E=0.203, F=0.298, G=0.628  fmt 0.0%
    H  =62%*66.7%   <- as written in H27  (pattern 1 of 5 in this row)  fmt 0%
        values: H=0.41354
    I  entered values: I=0.341  fmt 0%
    L  ='2016 ACCESS-SMC costs'!G27   <- as written in L27  (pattern 2 of 5 in this row)  fmt #,##0
        values: L=1783883
    O  =sum(C27:F27)   <- as written in O27  (pattern 3 of 5 in this row)  fmt 0.0%
        values: O=0.896
    P  =sum(E27:F27)   <- as written in P27  (pattern 4 of 5 in this row)  fmt 0.0%
        values: P=0.501
    Q  =F27   <- as written in Q27  (pattern 5 of 5 in this row)  fmt 0.0%
        values: Q=0.298
    J,M:N  EMPTY (no value, no formula)
[28] A="The Gambia" | K="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_The_Gambia.pdf"
    B:F  entered values: B=0.194, C=0.061, D=0.104, E=0.208, F=0.433  fmt 0.0%
    G,I  entered values: G=0.15, I=0.613  fmt 0%
    H  =75.1%*66.1%   <- as written in H28  (pattern 1 of 5 in this row)  fmt 0%
        values: H=0.496411
    L  ='2016 ACCESS-SMC costs'!H27   <- as written in L28  (pattern 2 of 5 in this row)  fmt #,##0
        values: L=90925
    O  =sum(C28:F28)   <- as written in O28  (pattern 3 of 5 in this row)  fmt 0.0%
        values: O=0.806
    P  =sum(E28:F28)   <- as written in P28  (pattern 4 of 5 in this row)  fmt 0.0%
        values: P=0.641
    Q  =F28   <- as written in Q28  (pattern 5 of 5 in this row)  fmt 0.0%
        values: Q=0.433
    J,M:N  EMPTY (no value, no formula)
[30] A="Average (weighted by population targeted in each country)" | J="Calculation"
    B:H,O:Q  =SUMPRODUCT(B22:B28, Coverage!$L22:$L28)/sum(Coverage!$L22:$L28)   <- as written in B30  fmt 0%
        values: B=0.07319371552, C=0.09143363434, D=0.1343555105, E=0.1699225232, F=0.5309695606, G=0.6125790664, H=0.4332919793, O=0.9266812286, P=0.7008920838, Q=0.5309695606
    I,K:N  EMPTY (no value, no formula)
[32] N="Two year average (weighted by population targeted in each country)"
    O:Q  =(O30*sum(Coverage!$L$22:$L$28)+B15*sum($F$7:$F$13))/sum($F$7:$F$13,Coverage!$L$22:$L$28)   <- as written in O32  (pattern 1 of 2 in this row)  fmt 0%
        values: O=0.9078229938, P=0.6870236921, Q=0.508505501
    R  =(G30*sum(Coverage!$L$22:$L$28)+H15*sum($F$7:$F$13))/sum($F$7:$F$13,Coverage!$L$22:$L$28)   <- as written in R32  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.5632234878
[33] A="2017 coverage survey results (includes all results shared with GiveWell as of October 2017)"
[35] A="Country" | B="Cycle 1 coverage" | C="Cycle 1 retained blister pack (of those recorded as treated)" | D="Cycle 1 have card available and completed" | E="Source" | F="Cycle 2 coverage" | G="Cycle 2 retained blister pack (of those recorded as treated)" | H="Cycle 2 have card available and completed" | I="Source" | J="Cycle 3 coverage" | K="Cycle 4 coverage"
[36] A="Burkina Faso" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Preliminary_coverage_summary_2017_Burkina_Faso_cycle_1.pdf" | I="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Preliminary_coverage_summary_2017_Burkina_Faso_cycle_2_v2.pdf" | J:K="Not yet available"
    B:C,F:G  entered values: B=0.945, C=0.244, F=0.961, G=0.563  fmt 0.0%
    D  =93%*85%*91%   <- as written in D36  (pattern 1 of 2 in this row)  fmt 0.0%
        values: D=0.719355
    H  =89.1%   <- as written in H36  (pattern 2 of 2 in this row)  fmt 0.0%
        values: H=0.891
[37] A="Nigeria" | C:D="Not reported in the summary we have seen" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Preliminary_coverage_summary_2017_Nigeria_cycle_1.pdf" | F="Not yet available" | G:I="-" | J:K="Not yet available"
    B  entered values: B=0.725  fmt 0.0%
[38] A="Chad" | C:D="Not reported in the summary we have seen" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Preliminary_coverage_summary_2017_Chad_cycle_1_(French).pdf" | F="Not yet available" | G:I="-" | J:K="Not yet available"
    B  entered values: B=0.6972  fmt 0.0%
```
