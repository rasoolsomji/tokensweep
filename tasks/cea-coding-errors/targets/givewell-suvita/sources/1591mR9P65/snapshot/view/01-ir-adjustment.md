# IR adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Insecticide resistance adjustment, not taking into account PBOs" | E="Overall" | F="DRC" | G="Togo" | H="Uganda" | I="Guinea" | J="Nigeria" | K="Chad" | L="Zambia" | M="Source / Notes" | N="Link"
[3] D="Maintenance level spending by country (2021-2023)" | M="GiveWell's room for more funding analysis for AMF [2020]" [note]
    F:I  entered values: F=0.7157596054, G=0.05317047643, H=0.168506684, I=0.06256323416  fmt 0%
[5] A="Mosquito mortality in pyrethroid 2010-16 (WHO insecticide susceptibility or CDC bottle bioassays using discriminating concentrations)"
[6] D="Sites tested" | M="WHO Global Report on insecticide resistance 2010-2016 (Annex 1)" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    F:L  entered values: F=12, G=5, H=21, I=10, J=54, K=9, L=109
[7] D="Years" | F="2010-16" | G="2011-13" | H="2011-16" | I="2012-2015" | J="2010-2016" | K="2010-2014" | L="2011-2016" | M="WHO Global Report on insecticide resistance 2010-2016 (Annex 1)" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
[8] D="Mean" | M="WHO Global Report on insecticide resistance 2010-2016 (Annex 1)" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    F:L  entered values: F=0.81, G=0.37, H=0.53, I=0.47, J=0.79, K=0.57, L=0.6  fmt 0%
[9] D="Min" | M="WHO Global Report on insecticide resistance 2010-2016 (Annex 1)" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    F:L  entered values: F=0.12, G=0.01, H=0.04, I=0, J=0, K=0.02, L=0  fmt 0%
[10] D="Max" | M="WHO Global Report on insecticide resistance 2010-2016 (Annex 1)" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    F:L  entered values: F=1, G=0.93, H=1, I=1, J=1, K=1, L=1  fmt 0%
[11] D="Mosquitoes tested" | F:G="An. gambiae s.l." | H="An. arabiensis, An. funestus s.l., An. gambiae s.l., An. gambiae s.s., An. parensis" | J="An. coluzzii, An. funestus s.l., An. gambiae s.l" | K="An. gambiae s.l." | L="An. funestus s.l., An. gambiae s.l., An. gambiae s.s" | M="WHO Global Report on insecticide resistance 2010-2016 (Annex 1)" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    I  =G11   <- as written in I11
        values: I=An. gambiae s.l.
[14] A="Change over time"
[15] F="2010-16" | G="Annual"
[16] D="Increase in frequency West Africa" | M="We use the estimated increase in median mortality to permethrin. "Trends analyses were conducted to determine whether there were any significant changes between 2010 and 2016 in malaria vector resistance to specific insecticides, and in specific vector groups (Fig. 4.4 and Fig. 4.5). A global increase in resistance frequency was observed for all pyrethroid insecticides tested. Increases were great…" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    F  entered values: F=0.05  fmt 0%
    G  =F16/6   <- as written in G16  fmt 0.00%
        values: G=0.008333333333
[17] D="Increase in frequency Central Africa" | M="We use the estimated increase in median mortality to permethrin. "Trends analyses were conducted to determine whether there were any significant changes between 2010 and 2016 in malaria vector resistance to specific insecticides, and in specific vector groups (Fig. 4.4 and Fig. 4.5). A global increase in resistance frequency was observed for all pyrethroid insecticides tested. Increases were great…" | N="http://apps.who.int/iris/bitstream/handle/10665/272533/9789241514057-eng.pdf?sequence=1&isAllowed=y"
    F  entered values: F=0.05  fmt 0%
    G  =F17/6   <- as written in G17  fmt 0.00%
        values: G=0.008333333333
[18] D="Increase in frequency East and Southern Africa"
    F  entered values: F=0.05  fmt 0%
    G  =F18/6   <- as written in G18  fmt 0.00%
        values: G=0.008333333333
[20] D="Expected annual increase (ppt)" | M="Calculation"
    F  =G17   <- as written in F20  (pattern 1 of 7 in this row)  fmt 0.00%
        values: F=0.008333333333
    G  =G16   <- as written in G20  (pattern 2 of 7 in this row)  fmt 0.00%
        values: G=0.008333333333
    H  =G18   <- as written in H20  (pattern 3 of 7 in this row)  fmt 0.00%
        values: H=0.008333333333
    I  =G16   <- as written in I20  (pattern 4 of 7 in this row)  fmt 0.00%
        values: I=0.008333333333
    J  =G16   <- as written in J20  (pattern 5 of 7 in this row)  fmt 0.00%
        values: J=0.008333333333
    K  =G16   <- as written in K20  (pattern 6 of 7 in this row)  fmt 0.00%
        values: K=0.008333333333
    L  =G16   <- as written in L20  (pattern 7 of 7 in this row)  fmt 0.00%
        values: L=0.008333333333
[22] D="Average year bioassays conducted" | M="Calculation"
    F,J  =average(2010,2016)   <- as written in F22  (pattern 1 of 5 in this row)
        values: F=2013, J=2013
    G  =average(2011,2013)   <- as written in G22  (pattern 2 of 5 in this row)
        values: G=2012
    H,L  =average(2011,2016)   <- as written in H22  (pattern 3 of 5 in this row)
        values: H=2013.5, L=2013.5
    I  =average(2012,2015)   <- as written in I22  (pattern 4 of 5 in this row)
        values: I=2013.5
    K  =average(2010,2014)   <- as written in K22  (pattern 5 of 5 in this row)
        values: K=2012
[23] D="Year of distribution" [note] | M="Input"
    F:L  entered values: F=2022, G=2022, H=2022, I=2022, J=2021, K=2022, L=2023
[24] D="Years forecast out" | M="Calculation"
    F:L  =F23-F22   <- as written in F24
        values: F=9, G=10, H=8.5, I=8.5, J=8, K=10, L=9.5
[26] D="Reduction in mosquito mortality" | M="Calculation"
    F:L  =F24*F20   <- as written in F26  fmt 0.00%
        values: F=0.075, G=0.08333333333, H=0.07083333333, I=0.07083333333, J=0.06666666667, K=0.08333333333, L=0.07916666667
[28] D="Mosquito mortality in 2019" | M="Calculation"
    F:L  =MAX(F8-F26,0)   <- as written in F28  fmt 0%
        values: F=0.735, G=0.2866666667, H=0.4591666667, I=0.3991666667, J=0.7233333333, K=0.4866666667, L=0.5208333333
[29] D="Weighted average"
    F  =SUMPRODUCT(F28:H28,F3:H3)   <- as written in F29  fmt 0%
        values: F=0.6186981656
[31] A="IR adjustment before accounting for PBO nets"
[32] D="Proportion of protection of LLIN due to physical barrier" | M="See cell formulas to left for reference to calculation on "Insecticide vs Physical Barrier" sheet"
    F:L  ='Insecticide vs Physical Barrier'!$A$14   <- as written in F32  fmt 0%
        values: F=0.2702178909, G=0.2702178909, H=0.2702178909, I=0.2702178909, J=0.2702178909, K=0.2702178909, L=0.2702178909
[33] D="Proportion of protection of LLIN due to pyrethroid" | M="See cell formulas to left for reference to calculation on "Insecticide vs Physical Barrier" sheet"
    F:L  =1-F32   <- as written in F33  fmt 0%
        values: F=0.7297821091, G=0.7297821091, H=0.7297821091, I=0.7297821091, J=0.7297821091, K=0.7297821091, L=0.7297821091
[35] D="Effectiveness of LLIN relative to Lengeler" | M="Calculation"
    E  =sumproduct(F35:I35,$F$3:$I$3)   <- as written in E35  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.7399577068
    F:L  =F32+(F33*F28)   <- as written in F35  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.8066077411, G=0.4794220955, H=0.6053095093, I=0.5615225828, J=0.7980936165, K=0.6253785173, L=0.6503127394
[36] D="Reduction in effectiveness" | M="Calculation"
    E  =sumproduct(F36:I36,$F$3:$I$3)   <- as written in E36  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.2600422932
    F:L  =1-F35   <- as written in F36  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.1933922589, G=0.5205779045, H=0.3946904907, I=0.4384774172, J=0.2019063835, K=0.3746214827, L=0.3496872606
[38] D="Caveats, Limitations, Assumptions"
[39] D="Assumes 80% of effectiveness of LLINs scales linearly with mosquito mortality"
[40] D="The sites tested weren't random, or spatially distributed and mosquito mortality has a high variance, suggesting regional variation makes this very uncertain"
[42] A="Evidence from PBO trial; testing the model that 73% of effectiveness of LLINs scales linearly with mosquito mortality"
[44] B="Modelled results of PBO trial we would expect if 73% of effectiveness of LLINs scales linearly with mosquito mortality (based on proportion of protection of LLIN due to pyrethroid)"
[45] C="Standard LLIN modelled effectiveness"
[46] D="Muleba mosquito mortality (permethrin alone) in study area" | M=""Of the 13 689 Anopheline mosquitoes collected, 13 106 (95·7%) were A gambiae sensu lato and 510 (3·7%) were A funestus. Of the 990 A gambiae sensu lato identified to species, 946 (95·6%) were A gambiae sensu stricto and 44 (4·4%) were A arabiensis."; "The mortality of mosquitoes exposed to permethrin for resistance determination in the WHO cylinder tests was 8·8% (95% CI 5·3–12·3; n/N=54/613) for…" | N="https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(18)30427-6/fulltext"
    E  =(95.7%*8.8%+3.7%*54.5%)/(95.7%+3.7%)   <- as written in E46  fmt 0.00%
        values: E=0.1050110664
[47] D="Expected effectiveness of LLINs relative to Lengeler" | M="Based on model of 73% of effectiveness of LLINs scales linearly with mosquito mortality. See "Proportion of protection of LLIN due to pyrethroid" row above."
    E  =F32+F33*E46   <- as written in E47  fmt 0%
        values: E=0.3468530884
[48] D="Standard LLIN Incidence risk reduction (ITT) (i.e. 1 - risk ratio) from Lengeler" [note] | M=""ITNs reduced the incidence of uncomplicated malarial episodes in areas of stable malaria by 50% compared to no nets, and 39% compared to untreated nets" Lengeler 2004" | N="https://www.ncbi.nlm.nih.gov/pubmed/15106149"
    E  entered values: E=0.5
[50] D="Standard LLIN Incidence risk reduction (vs no nets) we would expect"
    E  =E47*E48   <- as written in E50  fmt 0.00
        values: E=0.1734265442
[51] D="Standard LLIN relative risk (vs no nets) we would expect"
    E  =1-E50   <- as written in E51  fmt 0.00
        values: E=0.8265734558
[53] C="PBO nets modelled effectiveness"
[54] D="Muleba mosquito mortality (permethrin + PBO) in study area" | M="Matowo et al. 2015" | N="https://www.ncbi.nlm.nih.gov/pubmed/25537754"
    E  entered values: E=0.935  fmt 0.00%
[55] D="Expected effectiveness of PBOs relative to Lengeler"
    E  =F32+F33*E54   <- as written in E55  fmt 0.00%
        values: E=0.9525641629
[57] D="PBO LLIN Incidence risk reduction vs no nets we would expect"
    E  =E48*E55   <- as written in E57
        values: E=0.4762820815
[58] D="PBO LLIN relative risk vs no nets we would expect"
    E  =1-E57   <- as written in E58
        values: E=0.5237179185
[60] B="Is this model consistent with the results from Propopotoff et al. 2018?"
[61] D="Relative risk of PBO vs standard LLINs we'd expect (ITT)"
    E  =E58/E51   <- as written in E61  fmt 0.00
        values: E=0.6336011819
[62] D="Relative risk of PBO vs standard LLINs we observe (ITT)"
    E  ='Propopotoff et al. 2018'!F18   <- as written in E62  fmt #,##0.00
        values: E=0.683982684
[64] B="Conclusions"
[65] D="The model is broadly consistent with the results we saw from Propopotoff et al. 2018"
[67] A="Insecticide resistance adjustment, taking into account PBOs"
[69] D="Proportion of pyrethroid-resistant mosquitos which are also resistant to PBO"
    E  =(1-E54)/(1-E46)   <- as written in E69  fmt 0%
        values: E=0.07262659633
[70] D="Insecticide resistance adjustment in areas covered by PBOs"
    F:L  =$E$69*F36   <- as written in F70  fmt 0.00%
        values: F=0.01404542152, G=0.03780780133, H=0.02866502694, I=0.03184512238, J=0.01466377341, K=0.0272074832, L=0.02539659552
[71] F="DRC" | G="Togo" | H="Uganda" | I="Guinea" | J="Nigeria" | K="Chad" | L="Zambia"
[72] D="Insecticide resistance adjustment incorporating PBOs"
    E  =sumproduct(F72:I72,F3:I3)/sum(F3:I3)   <- as written in E72  (pattern 1 of 4 in this row)  fmt 0%
        values: E=0.1134928857
    F:I  =index(importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:I2"),2,match(F1, importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:I1"),0))*F70+(1-index(importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:I2"),2,match(F1, importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:I1"),0)))*F36   <- Google-only formula recovered from the export wrapper, as in F72; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: F=0.05170825737, G=0.2791928529, H=0.2482803052, I=0.3164877288
    J  =index(importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:J2"),2,match(J1, importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:J1"),0))*J70+(1-index(importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:J2"),2,match(J1, importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:J1"),0)))*J36   <- Google-only formula recovered from the export wrapper, as in J72; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: J=0.01466377341
    K:L  =index(importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:K2"),2,match(K1, importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:K1"),0))*K70+(1-index(importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:K2"),2,match(K1, importrange("https://docs.google.com/spreadsheets/d/1pgu-iOyvSlv3DPCwPjw9o-O5qkjqbk40HqVXLonE0N4/edit?usp=sharing","A1:K1"),0)))*K36   <- Google-only formula recovered from the export wrapper, as in K72; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.2703972828, L=0.2524000611
[74] D="Caveats, Limitations, Assumptions"
[75] D="We have used the ITT effect from Propopotoff et al. 2018, with no adjustment for differing levels of coverage (i.e. nets that end up being used) between AMF's programs and Propopotoff et al. 2018"
[76] D="We have assumed AMF will distribute PBO nets rather than standard LLINs roughly in proportion to levels of mosquito mortality"
[78] A="What level of mosquito mortality would mean PBO nets are more cost-effective than standard LLINs?"
[79] D="Cost of PBO" | M="Givewell cost-effectiveness analysis, August 2018"
    E  entered values: E=2  fmt "$"#,##0.00
[80] D="Cost of standard LLIN" | M="Givewell cost-effectiveness analysis, August 2018"
    E  entered values: E=2.4  fmt "$"#,##0.00
[82] D="Non-net costs" | M="Givewell cost-effectiveness analysis, August 2018"
    E  =0.33+0.15+1.71+0.24   <- as written in E82  fmt "$"#,##0.00
        values: E=2.43
[84] D="How much more does delivering a PBO net cost?"
    E  =sum(E82,E80)/sum(E82,E79)-1   <- as written in E84  fmt 0.00%
        values: E=0.09029345372
[86] D="How much more effective should a PBO net be to justify this additional cost?"
    E  =E84   <- as written in E86  fmt 0.00%
        values: E=0.09029345372
[88] D="Proportion of protection of LLIN due to physical barrier"
    E  ='Insecticide vs Physical Barrier'!A14   <- as written in E88  fmt 0%
        values: E=0.2702178909
[89] D="Proportion of protection of LLIN due to pyrethroid"
    E  =1-E88   <- as written in E89  fmt 0%
        values: E=0.7297821091
[91] D="What reduction in mosquito survival do we expect from using PBO, rather than permethrin alone?"
    E  =1-(1-E54)/(1-E46)   <- as written in E91  fmt 0.00%
        values: E=0.9273734037
[93] D="What is mosquito mortality with permethrin?" | M="Sensitivity input - arbitrary"
    E  entered values: E=0.9  fmt 0%
[94] D="What is mosquito mortality with PBO?"
    E  =1-((1-E93)*(1-E91))   <- as written in E94  fmt 0%
        values: E=0.9927373404
[96] D="How much more effective is PBO than a standard LLIN?"
    E  =E88+E89*(E94/E93)-1   <- as written in E96  fmt 0%
        values: E=0.07519783538
[98] D="How much more cost-effective is PBO than a standard LLIN?"
    E  =1-(1+E96)/(1+E86)   <- as written in E98  fmt 0%
        values: E=0.01384546361
```
