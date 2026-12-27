# Supplemental intervention-level

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Charity/Intervention" | C="Potential outcomes of top charity interventions" | D="Explicitly modeled in our CEA?" [note] | E="Rough best guess of effect size" [note] | F="Can it be objectively justified?" | G="Ease of modeling" | H="Consistency" | I="Notes"
[2] K="3-criteria score" [note] | L="Weighting of best guess of effect"
[3]
    K  entered values: K=1
    L  entered values: L=0.1  fmt 0%
[4]
    K  entered values: K=2
    L  =L3+10%   <- as written in L4  fmt 0%
        values: L=0.2
[5]
    K  entered values: K=3
    L  =L4+10%   <- as written in L5  fmt 0%
        values: L=0.3
[6]
    K  entered values: K=4
    L  =L5+10%   <- as written in L6  fmt 0%
        values: L=0.4
[7]
    K  entered values: K=5
    L  =L6+10%   <- as written in L7  fmt 0%
        values: L=0.5
[8]
    K  entered values: K=6
    L  =L7+10%   <- as written in L8  fmt 0%
        values: L=0.6
[9]
    K  entered values: K=7
    L  =L8+10%   <- as written in L9  fmt 0%
        values: L=0.7
[10]
    K  entered values: K=8
    L  =L9+10%   <- as written in L10  fmt 0%
        values: L=0.8
[11]
    K  entered values: K=9
    L  =L10+10%   <- as written in L11  fmt 0%
        values: L=0.9
[13] C="Note: We only explicitly model some of the potential outcomes of each top charity's intervention. Many other potential outcomes of each intervention are excluded to keep the core models tractable. On this sheet, we include rough guesses on how much other potential impacts of our top charity's interventions would change our overall cost-effectiveness estimates if it were explicitly modeled (column …" | D="Color code" | E="<15% = very low" | F="0 = Not really" | G="0 = It is impossible to model the effect with any reasonable degree of accuracy"
[14] E="15-25% = medium" | F="1 = Quantifying the effect is a guess - but some answers are more likely than others; the evidence relies on non-experimental studies; or the evidence is very contradictory." | G="1 = It's unclear how we would model this effect, and it would add a lot of complexity to the model" | H="1 = The effect would be equally relevant to other CEAs, and has not been included"
[15] E="25-50% = high" | F="2 = Quantifying the effect requires an extrapolation from direct evidence, the evidence is mixed, or the evidence relies on quasi-experimental studies." | G="2 = The methodology is clear, but adds substantial complexity to the model" | H="2 = The effect is included in other CEAs, but is less (half as) relevant here OR the effect is not included in other CEAs, but is more (twice as) relevant here"
[16] E=">50% = very high" | F="3 = There is strong direct evidence of this effect (e.g. an RCT in a similar setting); or the effect is obvious" | G="3 = The methodology is clear and simple" | H="3 = The effect is included in other CEAs"
[18] C="AMF" | K="3 criteria score" | L="Weighting of best guess of effect" | M="Weighted best guess of effect (if excluded)" | N="Impacts cost per life saved estimates? (if excluded)"
[19] A="AMF" | C="Malaria child mortality" | D="Explicitly modeled" | I="Main effect of intervention; Meta-analysis of RCTs; simple modeling; consistent with SMC" | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F19:H19)   <- as written in K19  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K19,$K$3:$K$11,0))   <- as written in L19  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D19="Not explicitly modeled",L19*E19,0),"Not specified")   <- as written in M19  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[20] A="AMF" | C="Malaria adult mortality" | D="Explicitly modeled" | I="Large effect; extrapolation from effect on child mortality; simple modeling; consistent with SMC (but more important for nets)" | N="-"
    F:H  entered values: F=2, G=3, H=3
    K  =sum(F20:H20)   <- as written in K20  (pattern 1 of 3 in this row)
        values: K=8
    L  =index($L$3:$L$11,MATCH(K20,$K$3:$K$11,0))   <- as written in L20  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8
    M  =iferror(if(D20="Not explicitly modeled",L20*E20,0),"Not specified")   <- as written in M20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[21] A="AMF" | C="Developmental effects" | D="Explicitly modeled" | I="Smallish effect; Quasi-experimental evidence; hard to model; consistency with deworming (but less important here)" | N="-"
    F:H  entered values: F=2, G=1, H=3
    K  =sum(F21:H21)   <- as written in K21  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K21,$K$3:$K$11,0))   <- as written in L21  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D21="Not explicitly modeled",L21*E21,0),"Not specified")   <- as written in M21  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[22] A="AMF" | C="Malaria morbidity" | D="Not explicitly modeled" | I="Likely small effect, see here: https://docs.google.com/spreadsheets/d/1_rKbwvqAJ_ixg_wSy6qLSy3hn-XPsFipbpARpv3nLZo/edit?usp=sharing. Clearly a relevant effect but tricky to model because depends on severity of episodes; none of our CEAs include morbidity." | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F22:H22)   <- as written in K22  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K22,$K$3:$K$11,0))   <- as written in L22  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D22="Not explicitly modeled",L22*E22,0),"Not specified")   <- as written in M22  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[23] A="AMF" | C="Short-term anemia effects" | D="Not explicitly modeled" | I="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F23:H23)   <- as written in K23  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K23,$K$3:$K$11,0))   <- as written in L23  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D23="Not explicitly modeled",L23*E23,0),"Not specified")   <- as written in M23  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[24] A="AMF" | C="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)" | D="Not explicitly modeled" | I="Don't know if there's evidence for this; small effect because original RCTs included all-cause mortality; complicated to model and other CEAs don't include non-main disease effects" | N="-"
    E  entered values: E=0.05  fmt 0%
    F:H  entered values: F=2, G=1, H=1
    K  =sum(F24:H24)   <- as written in K24  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K24,$K$3:$K$11,0))   <- as written in L24  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D24="Not explicitly modeled",L24*E24,0),"Not specified")   <- as written in M24  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.02
    J  EMPTY (no value, no formula)
[25] A="AMF" | C="Prevention of stillbirths" | D="Not explicitly modeled" | I="We roughly estimate ~10% ; essentially a mortality effect so consistent" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F25:H25)   <- as written in K25  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K25,$K$3:$K$11,0))   <- as written in L25  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D25="Not explicitly modeled",L25*E25,0),"Not specified")   <- as written in M25  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[26] A="AMF" | C="Investment of income increases" | D="Not explicitly modeled" | I="Guess would double income effect; the evidence is likely to be speculative; consistency with GD but inconsistency with SMC/Deworming/VAS" | N="-"
    E  entered values: E=0.05  fmt 0%
    F:H  entered values: F=1, G=2, H=2
    K  =sum(F26:H26)   <- as written in K26  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K26,$K$3:$K$11,0))   <- as written in L26  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D26="Not explicitly modeled",L26*E26,0),"Not specified")   <- as written in M26  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.025
    J  EMPTY (no value, no formula)
[27] A="AMF" | C="Rebound effects / decreased immunity development" | D="Not explicitly modeled" | I="Guess would have ~10% effect, uncertain if it can be justified; seems difficult to model; haven't included for SMC" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=2, G=1, H=1
    K  =sum(F27:H27)   <- as written in K27  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K27,$K$3:$K$11,0))   <- as written in L27  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D27="Not explicitly modeled",L27*E27,0),"Not specified")   <- as written in M27  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[28] A="AMF" | C="Effect on fertility" | D="Not explicitly modeled" | E="?" | I="Excluded because very difficult to model as depends on population dynamics and controversial population ethics; evidence is contradictory and non-experimental; don't include anywhere else. Individuals who place weight on this should do so through subjective moral weights." | N="-"
    F:H  entered values: F=1, G=1, H=1
    K  =sum(F28:H28)   <- as written in K28  (pattern 1 of 3 in this row)
        values: K=3
    L  =index($L$3:$L$11,MATCH(K28,$K$3:$K$11,0))   <- as written in L28  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.3
    M  =iferror(if(D28="Not explicitly modeled",L28*E28,0),"Not specified")   <- as written in M28  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=Not specified
    J  EMPTY (no value, no formula)
[29] A="AMF" | C="Treatment costs averted from prevention" | D="Not explicitly modeled" | I="Excluded for now but obviously a relevant effect which is feasible to model and could affect our judgment on the value of treatment vs. prevention. Seems particularly important for interventions like antiretroviral therapy" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F29:H29)   <- as written in K29  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K29,$K$3:$K$11,0))   <- as written in L29  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D29="Not explicitly modeled",L29*E29,0),"Not specified")   <- as written in M29  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[30] A="AMF" | C="Subnational adjustments" | D="Not explicitly modeled" | I="Excluded because such a small effect and would involve annual updating. An internal-only email thread discussing possible subnational adjustments is at https://givewell.box.com/s/xmkmr616eomejjy3bntnfl2d2num8foq." | N="Yes"
    E  entered values: E=0.03  fmt 0%
    F:H  entered values: F=3, G=3, H=2
    K  =sum(F30:H30)   <- as written in K30  (pattern 1 of 3 in this row)
        values: K=8
    L  =index($L$3:$L$11,MATCH(K30,$K$3:$K$11,0))   <- as written in L30  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8
    M  =iferror(if(D30="Not explicitly modeled",L30*E30,0),"Not specified")   <- as written in M30  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.024
    J  EMPTY (no value, no formula)
[31] A="AMF" | C="Marginal funding goes to lower priority areas" | D="Not explicitly modeled" | E="Varies by country" [note] | I="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas. Excluded because we often have relatively little data on which distributions are being funded with marginal funds. Funding gaps in countries AMF serves are small, but we have limited information about which distributions would be funded on the margin. Distri…" | N="Yes"
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F31:H31)   <- as written in K31  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K31,$K$3:$K$11,0))   <- as written in L31  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D31="Not explicitly modeled",L31*E31,0),"Not specified")   <- as written in M31  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=Not specified
    J  EMPTY (no value, no formula)
[32] A="AMF" | C="Mosquito insecticide resistance in trials underlying our estimates" | D="Not explicitly modeled" | I="Our cost-effectiveness analysis assumes that the trials underlying our estimates were conducted in contexts without mosquito insecticide resistance (our data come from Lengeler 2004 and Pryce et al. 2018: http://doi.org/10.1002/14651858.CD000363.pub2, https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD000363.pub3/epdf/full). Our insecticide resistance adjustment calculation also assumes t…" | N="Yes"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=2, G=2, H=1
    K  =sum(F32:H32)   <- as written in K32  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K32,$K$3:$K$11,0))   <- as written in L32  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D32="Not explicitly modeled",L32*E32,0),"Not specified")   <- as written in M32  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.05
    J  EMPTY (no value, no formula)
[33] A="AMF" | C="Differences in mosquito species" | D="Not explicitly modeled" | I="Our insecticide resistance adjustment model is based on resistance data from specific mosquito species in specific regions. The model assumes that the species represented in the resistance data we use are the same species that are prevalent in our locations of interest. This assumption matters because some evidence suggests that mosquito species differ in their resistance levels to the insecticide…" | N="Yes"
    E  entered values: E=-0.05  fmt 0%
    F:H  entered values: F=1, G=2, H=1
    K  =sum(F33:H33)   <- as written in K33  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K33,$K$3:$K$11,0))   <- as written in L33  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D33="Not explicitly modeled",L33*E33,0),"Not specified")   <- as written in M33  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.02
    J  EMPTY (no value, no formula)
[34] A="AMF" | C="Adjustment for program impact being to move distributions closer together" | D="Not explicitly modeled" | E="Varies by country" [note] | I="See our CEA changelog here for more details: https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models/changelog-2021#Adjustment_for_impact_relative_to_the_counterfactual_being_to_move_distributions_closer_together" | N="Yes"
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F34:H34)   <- as written in K34  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K34,$K$3:$K$11,0))   <- as written in L34  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D34="Not explicitly modeled",L34*E34,0),"Not specified")   <- as written in M34  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=Not specified
    J  EMPTY (no value, no formula)
[36] C="Deworming"
[37] A="Deworming" | B="SCIDTWI" | C="Developmental effects" | D="Explicitly modeled" | I="Very large effect; complex and contradictory evidence base; difficult to model (because involves large replicability adjustment); not modeling for Vit A" | N="-"
    F:H  entered values: F=2, G=1, H=3
    K  =sum(F37:H37)   <- as written in K37  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K37,$K$3:$K$11,0))   <- as written in L37  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D37="Not explicitly modeled",L37*E37,0),"Not specified")   <- as written in M37  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[38] A="Deworming" | B="SCIDTWI" | C="Direct health effects" | D="Not explicitly modeled" | I="Unclear what benefits are at typical levels of worm prevalence and instensity seen in today's programs. Difficult to model in a satisfying way." | N="-"
    E  entered values: E=0.02  fmt 0%
    F:H  entered values: F=2, G=1, H=1
    K  =sum(F38:H38)   <- as written in K38  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K38,$K$3:$K$11,0))   <- as written in L38  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D38="Not explicitly modeled",L38*E38,0),"Not specified")   <- as written in M38  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.008
    J  EMPTY (no value, no formula)
[39] A="Deworming" | B="SCIDTWI" | C="HIV reduction" | D="Not explicitly modeled" | I="We have not seen strong evidence for these effects; fairly easy to model; consistency not obvious: on the one hand it's mortality, on the other it's side effects which we don't include for e.g. malaria" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=2, G=2, H=2
    K  =sum(F39:H39)   <- as written in K39  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K39,$K$3:$K$11,0))   <- as written in L39  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D39="Not explicitly modeled",L39*E39,0),"Not specified")   <- as written in M39  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[40] A="Deworming" | B="SCIDTWI" | C="Possible increases in diseases of affluence (harms of deworming)" | D="Not explicitly modeled" | I="Initial evidence scan suggests this is a small effect; hard to model and a kind of long-run, speculative effect." | N="-"
    E  entered values: E=-0.05  fmt 0%
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F40:H40)   <- as written in K40  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K40,$K$3:$K$11,0))   <- as written in L40  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D40="Not explicitly modeled",L40*E40,0),"Not specified")   <- as written in M40  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.025
    J  EMPTY (no value, no formula)
[41] A="Deworming" | B="SCIDTWI" | C="Averted mortality" | D="Not explicitly modeled" | I="Our understanding is that mortality is rare enough that it would have only a very small effect on CEA" | N="-"
    E  entered values: E=0.05  fmt 0%
    F:H  entered values: F=1, G=3, H=3
    K  =sum(F41:H41)   <- as written in K41  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K41,$K$3:$K$11,0))   <- as written in L41  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D41="Not explicitly modeled",L41*E41,0),"Not specified")   <- as written in M41  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.035
    J  EMPTY (no value, no formula)
[42] A="Deworming" | B="SCIDTWI" | C="Short-term anemia effects" | D="Not explicitly modeled" | I="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F42:H42)   <- as written in K42  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K42,$K$3:$K$11,0))   <- as written in L42  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D42="Not explicitly modeled",L42*E42,0),"Not specified")   <- as written in M42  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[43] A="Deworming" | B="SCIDTWI" | C="Investment of income increases" | D="Not explicitly modeled" | I="Evidence likely to be speculative, income earned in future so won't compound that much; relatively easy to model and consistent with GiveDirectly" | N="-"
    E  entered values: E=0.2  fmt 0%
    F:H  entered values: F=1, G=2, H=2
    K  =sum(F43:H43)   <- as written in K43  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K43,$K$3:$K$11,0))   <- as written in L43  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D43="Not explicitly modeled",L43*E43,0),"Not specified")   <- as written in M43  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.1
    J  EMPTY (no value, no formula)
[44] A="Deworming" | B="SCIDTWI" | C="Non-income long-run benefits of deworming" | D="Not explicitly modeled" | I="Doubt there'll be any evidence and seems very difficult to model; we don't do this for anything else" | N="-"
    E  entered values: E=0.4  fmt 0%
    F:H  entered values: F=0, G=0, H=1
    K  =sum(F44:H44)   <- as written in K44  (pattern 1 of 3 in this row)
        values: K=1
    L  =index($L$3:$L$11,MATCH(K44,$K$3:$K$11,0))   <- as written in L44  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.1
    M  =iferror(if(D44="Not explicitly modeled",L44*E44,0),"Not specified")   <- as written in M44  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[45] A="Deworming" | C="Other NTD prevention (relevant to Sightsavers and END Fund)" | D="Not explicitly modeled" | I="Guess ~20% effect; likely to be decent evidence but hard to model because involves doing CEAs of everything else; most relevant for Sightsavers and END Fund." | N="-"
    E  entered values: E=0.2  fmt 0%
    F:H  entered values: F=3, G=2, H=2
    K  =sum(F45:H45)   <- as written in K45  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K45,$K$3:$K$11,0))   <- as written in L45  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D45="Not explicitly modeled",L45*E45,0),"Not specified")   <- as written in M45  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.14
    J  EMPTY (no value, no formula)
[46] A="Deworming" | B="SCIDTWI" | C="Drug resistance" | D="Not explicitly modeled" | I="Have not seen evidence on this in the past, so would be a speculative input; consistent with AMF to include" | N="-"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F46:H46)   <- as written in K46  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K46,$K$3:$K$11,0))   <- as written in L46  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D46="Not explicitly modeled",L46*E46,0),"Not specified")   <- as written in M46  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[47] A="Deworming" | B="SCIDTWI" | C="Unprogrammed deworming" | D="Not explicitly modeled" | I="Deworming separate from national MDAs may be common, but we have little sense of how common it is. Harris et al. 2015, Hafiz et al. 2013, and Addiss 2015 all found relatively high rates of unprogrammed deworming in the studied populations." | N="-"
    E  entered values: E=-0.35  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F47:H47)   <- as written in K47  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K47,$K$3:$K$11,0))   <- as written in L47  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D47="Not explicitly modeled",L47*E47,0),"Not specified")   <- as written in M47  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.14
    J  EMPTY (no value, no formula)
[48] A="Deworming" | B="SCIDTWI" | C="Marginal funding goes to lower priority areas" | D="Not explicitly modeled" | I="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas" | N="-"
    E  entered values: E=-0.05  fmt 0%
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F48:H48)   <- as written in K48  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K48,$K$3:$K$11,0))   <- as written in L48  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D48="Not explicitly modeled",L48*E48,0),"Not specified")   <- as written in M48  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.025
    J  EMPTY (no value, no formula)
[49] A="Deworming" | B="SCIDTWI" | C="General equilibrium effects" | D="Not explicitly modeled" | I="We cannot directly measure the "general equilibrium" effects of deworming. For example, the randomised evaluations we rely on likely overestimate the effect because they do not account for the fact that recipients and non-recipients interact in a competitive labor market. On the other hand, people may benefit from others' higher productivity, for example through lower prices. We believe the overal…" | N="-"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=1
    K  =sum(F49:H49)   <- as written in K49  (pattern 1 of 3 in this row)
        values: K=3
    L  =index($L$3:$L$11,MATCH(K49,$K$3:$K$11,0))   <- as written in L49  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.3
    M  =iferror(if(D49="Not explicitly modeled",L49*E49,0),"Not specified")   <- as written in M49  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.03
    J  EMPTY (no value, no formula)
[51] C="SMC"
[52] A="SMC" | C="Malaria child mortality" | D="Explicitly modeled" | I="Main effect of intervention; Meta-analysis of RCTs; simple modeling; consistent with AMF" | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F52:H52)   <- as written in K52  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K52,$K$3:$K$11,0))   <- as written in L52  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D52="Not explicitly modeled",L52*E52,0),"Not specified")   <- as written in M52  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[53] A="SMC" | C="Developmental effects" | D="Explicitly modeled" | I="Smallish effect; Quasi-experimental evidence; hard to model; consistency with deworming (but less important here)" | N="-"
    F:H  entered values: F=2, G=1, H=3
    K  =sum(F53:H53)   <- as written in K53  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K53,$K$3:$K$11,0))   <- as written in L53  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D53="Not explicitly modeled",L53*E53,0),"Not specified")   <- as written in M53  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[54] A="SMC" | C="Malaria adult mortality" | D="Explicitly modeled" | I="Medium effect (less than nets), one recent cluster RCT showing reduction; easy to model and consistent with AMF" | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F54:H54)   <- as written in K54  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K54,$K$3:$K$11,0))   <- as written in L54  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D54="Not explicitly modeled",L54*E54,0),"Not specified")   <- as written in M54  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[55] A="SMC" | C="Malaria morbidity" | D="Not explicitly modeled" | I="Likely small effect, see here: https://docs.google.com/spreadsheets/d/1_rKbwvqAJ_ixg_wSy6qLSy3hn-XPsFipbpARpv3nLZo/edit?usp=sharing. Clearly a relevant effect but tricky to model because depends on severity of episodes; none of our CEAs include morbidity." | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F55:H55)   <- as written in K55  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K55,$K$3:$K$11,0))   <- as written in L55  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D55="Not explicitly modeled",L55*E55,0),"Not specified")   <- as written in M55  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[56] A="SMC" | C="Short-term anemia effects" | D="Not explicitly modeled" | I="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F56:H56)   <- as written in K56  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K56,$K$3:$K$11,0))   <- as written in L56  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D56="Not explicitly modeled",L56*E56,0),"Not specified")   <- as written in M56  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[57] A="SMC" | C="Investment of income increases" | D="Not explicitly modeled" | I="Guess would double income effect; evidence likely to be speculative; consistency with GD" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=1, G=2, H=2
    K  =sum(F57:H57)   <- as written in K57  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K57,$K$3:$K$11,0))   <- as written in L57  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D57="Not explicitly modeled",L57*E57,0),"Not specified")   <- as written in M57  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.05
    J  EMPTY (no value, no formula)
[58] A="SMC" | C="Rebound effects / decreased immunity development" | D="Not explicitly modeled" | I="Guess would have ~10% effect, evidence that this isn't happening in short term but may happen in long term; seems difficult to model; haven't included for AMF" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=2, G=1, H=1
    K  =sum(F58:H58)   <- as written in K58  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K58,$K$3:$K$11,0))   <- as written in L58  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D58="Not explicitly modeled",L58*E58,0),"Not specified")   <- as written in M58  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[59] A="SMC" | C="Drug resistance" | D="Not explicitly modeled" | I="Did some initial work looking into this and doesn't appear to be happening yet (although there will be a long term effect)" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F59:H59)   <- as written in K59  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K59,$K$3:$K$11,0))   <- as written in L59  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D59="Not explicitly modeled",L59*E59,0),"Not specified")   <- as written in M59  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[60] A="SMC" | C="Effect on fertility" | D="Not explicitly modeled" | E="?" | I="Excluded because very difficult to model as depends on population dynamics and controversial population ethics; evidence is contradictory and non-experimental; don't include anywhere else. Individuals who place weight on this should do so through subjective moral weights." | N="-"
    F:H  entered values: F=1, G=1, H=1
    K  =sum(F60:H60)   <- as written in K60  (pattern 1 of 3 in this row)
        values: K=3
    L  =index($L$3:$L$11,MATCH(K60,$K$3:$K$11,0))   <- as written in L60  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.3
    M  =iferror(if(D60="Not explicitly modeled",L60*E60,0),"Not specified")   <- as written in M60  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=Not specified
    J  EMPTY (no value, no formula)
[61] A="SMC" | C="Treatment costs averted from prevention" | D="Not explicitly modeled" | I="Excluded for now but obviously a relevant effect which is feasible to model and could affect our judgement on the value of treatment vs. prevention. Seems particularly important for ART" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F61:H61)   <- as written in K61  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K61,$K$3:$K$11,0))   <- as written in L61  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D61="Not explicitly modeled",L61*E61,0),"Not specified")   <- as written in M61  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[62] A="SMC" | C="Subnational adjustments" | D="Not explicitly modeled" | I="Excluded because such a small effect and would involve annual updating. An internal-only email thread discussing possible subnational adjustments is at https://givewell.box.com/s/xmkmr616eomejjy3bntnfl2d2num8foq." | N="Yes"
    E  entered values: E=0.04  fmt 0%
    F:H  entered values: F=3, G=3, H=2
    K  =sum(F62:H62)   <- as written in K62  (pattern 1 of 3 in this row)
        values: K=8
    L  =index($L$3:$L$11,MATCH(K62,$K$3:$K$11,0))   <- as written in L62  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8
    M  =iferror(if(D62="Not explicitly modeled",L62*E62,0),"Not specified")   <- as written in M62  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.032
    J  EMPTY (no value, no formula)
[63] A="SMC" | C="Marginal funding goes to lower priority areas" | D="Not explicitly modeled" | E="Varies by country" [note] | I="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas. Excluded because we often have relatively little data on which distributions are being funded with marginal funds. Funding gaps in countries Malaria Consortium serves are reasonably large; uncovered but eligible areas in Niger appear to have incidence roughl…" | N="Yes"
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F63:H63)   <- as written in K63  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K63,$K$3:$K$11,0))   <- as written in L63  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D63="Not explicitly modeled",L63*E63,0),"Not specified")   <- as written in M63  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=Not specified
    J  EMPTY (no value, no formula)
[64] A="SMC" | C="Counterfactual mortality rates" | D="Not explicitly modeled" | I="Mortality rates in areas receiving SMC programs might be even higher in absence of SMC. We don't currently make adjustments to account for this possibility. At the moment (November 2018), we don't expect this omission has a large effect on our bottom line estimates. Large-scale SMC programs only began recently. The mortality estimates we rely on are a few years old and are drawn from models that m…" | N="Yes"
    E  entered values: E=-0.02  fmt 0%
    F:H  entered values: F=2, G=3, H=3
    K  =sum(F64:H64)   <- as written in K64  (pattern 1 of 3 in this row)
        values: K=8
    L  =index($L$3:$L$11,MATCH(K64,$K$3:$K$11,0))   <- as written in L64  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8
    M  =iferror(if(D64="Not explicitly modeled",L64*E64,0),"Not specified")   <- as written in M64  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.016
    J  EMPTY (no value, no formula)
[65] A="SMC" | C="Serious adverse events due to side effects of treatment" | D="Not explicitly modeled" | I="For more details, see this document: https://docs.google.com/document/d/1r7WhAkJTGrhwjU2xF-SvQxOy-CVhFunessPfchI3T_U/edit?usp=sharing. For minor adverse events, see discussion here under "Side effects of SMC drugs": https://www.givewell.org/charities/malaria-consortium#Are_there_any_negative_or_offsetting_impacts" | N="-"
    E  entered values: E=-0.01  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F65:H65)   <- as written in K65  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K65,$K$3:$K$11,0))   <- as written in L65  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D65="Not explicitly modeled",L65*E65,0),"Not specified")   <- as written in M65  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.006
    J  EMPTY (no value, no formula)
[66] A="SMC" | C="Failure to ingest first day of treatment of SMC" | D="Not explicitly modeled" | I="Our understanding is that Malaria Consortium's coverage surveys are designed to assess whether children received the first day of SMC treatment, but that they are not designed to measure the degree to which those treatments are fully ingested by program participants. (Some children may vomit the treatments back up.) We would guess that some relatively small portion of children may be counted as ha…" | N="-"
    E  entered values: E=-0.05  fmt 0%
    F:H  entered values: F=3, G=2, H=2
    K  =sum(F66:H66)   <- as written in K66  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K66,$K$3:$K$11,0))   <- as written in L66  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D66="Not explicitly modeled",L66*E66,0),"Not specified")   <- as written in M66  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.035
    J  EMPTY (no value, no formula)
[68] C="HKI"
[69] A="HKI" | C="Mortality effects" | D="Explicitly modeled" | I="Main effect; strong evidence" | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F69:H69)   <- as written in K69  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K69,$K$3:$K$11,0))   <- as written in L69  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D69="Not explicitly modeled",L69*E69,0),"Not specified")   <- as written in M69  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[70] A="HKI" | C="Development effects" | D="Explicitly modeled" | I="Don't know about evidence; difficult to model; would be consistent with deworming to include" | N="-"
    F:H  entered values: F=1, G=1, H=3
    K  =sum(F70:H70)   <- as written in K70  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K70,$K$3:$K$11,0))   <- as written in L70  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D70="Not explicitly modeled",L70*E70,0),"Not specified")   <- as written in M70  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[71] A="HKI" | C="Short-term consequences of reduced infectious disease morbidity" | D="Not explicitly modeled" | I="Don't know about evidence; quite difficult to model; inconsistent to include" | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=2, G=1, H=1
    K  =sum(F71:H71)   <- as written in K71  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K71,$K$3:$K$11,0))   <- as written in L71  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D71="Not explicitly modeled",L71*E71,0),"Not specified")   <- as written in M71  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[72] A="HKI" | C="Short-term anemia effects" | D="Not explicitly modeled" | I="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F72:H72)   <- as written in K72  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K72,$K$3:$K$11,0))   <- as written in L72  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D72="Not explicitly modeled",L72*E72,0),"Not specified")   <- as written in M72  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[73] A="HKI" | C="Investment of income increases" | D="Not explicitly modeled" | I="Guess would double income effect; evidence likely to be speculative; consistency with GD" | N="-"
    E  entered values: E=0.05  fmt 0%
    F:H  entered values: F=1, G=2, H=3
    K  =sum(F73:H73)   <- as written in K73  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K73,$K$3:$K$11,0))   <- as written in L73  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D73="Not explicitly modeled",L73*E73,0),"Not specified")   <- as written in M73  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.03
    J  EMPTY (no value, no formula)
[74] A="HKI" | C="Vision benefits" | D="Not explicitly modeled" | I="There seems to be strong evidence that VAS reduces the risk of night blindness and Bitot's spots. It is much less clear how often VAS progams may be expected to avert cases of total blindness. Additional rough notes on this topic here: https://docs.google.com/document/d/1wuZC00Llw3SpvNFGCadCHNFBSqwo4wU3Elu80n6Cl6k/edit?usp=sharing" | N="-"
    E  entered values: E=0.15  fmt 0%
    F:H  entered values: F=2, G=2, H=2
    K  =sum(F74:H74)   <- as written in K74  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K74,$K$3:$K$11,0))   <- as written in L74  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D74="Not explicitly modeled",L74*E74,0),"Not specified")   <- as written in M74  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[75] A="HKI" | C="Benefits from other programs supported by our funding (e.g. deworming, immunizations)" | D="Not explicitly modeled" | I="Seems to be happening; don't have a good sense of how much yet. At least in Guinea, Burkina Faso, and Mali (countries where HKI supported VAS programs in 2018), worm burdens among preschool-aged children may be low enough that including the impacts of deworming does not make much difference in HKI's overall cost-effectiveness. See this rough copy of our cost-effectiveness analysis that incorporate…" | N="-"
    E  entered values: E=0.3  fmt 0%
    F:H  entered values: F=2, G=2, H=2
    K  =sum(F75:H75)   <- as written in K75  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K75,$K$3:$K$11,0))   <- as written in L75  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D75="Not explicitly modeled",L75*E75,0),"Not specified")   <- as written in M75  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.18
    J  EMPTY (no value, no formula)
[76] A="HKI" | C="Interaction between VAS and vaccines" | D="Not explicitly modeled" | I="Our write-up on the biological plausibility of an interaction between VAS and vaccines is here: https://docs.google.com/document/d/15N-fwdm08kIe0RdFYz8iXTYXwfezChwXvnMcIbr7xBM/edit?usp=sharing. Our best guess is that there would be a small positive effect size for this item. From our write-up: "...it is fairly plausible that VAS can enhance the beneficial nonspecific effects of vaccines in charity…" | N="Yes"
    E  entered values: E=0.05  fmt 0%
    F:H  entered values: F=1, G=1, H=1
    K  =sum(F76:H76)   <- as written in K76  (pattern 1 of 3 in this row)
        values: K=3
    L  =index($L$3:$L$11,MATCH(K76,$K$3:$K$11,0))   <- as written in L76  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.3
    M  =iferror(if(D76="Not explicitly modeled",L76*E76,0),"Not specified")   <- as written in M76  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.015
    J  EMPTY (no value, no formula)
[77] A="HKI" | C="Effect on fertility" | D="Not explicitly modeled" | E="?" | I="Excluded because very difficult to model as depends on population dynamics and controversial population ethics; evidence is contradictory and non-experimental; don't include anywhere else. Individuals who place weight on this should do so through subjective moral weights." | N="-"
    F:H  entered values: F=1, G=1, H=1
    K  =sum(F77:H77)   <- as written in K77  (pattern 1 of 3 in this row)
        values: K=3
    L  =index($L$3:$L$11,MATCH(K77,$K$3:$K$11,0))   <- as written in L77  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.3
    M  =iferror(if(D77="Not explicitly modeled",L77*E77,0),"Not specified")   <- as written in M77  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=Not specified
    J  EMPTY (no value, no formula)
[78] A="HKI" | C="Treatment costs averted from prevention" | D="Not explicitly modeled" | I="Excluded for now but obviously a relevant effect which is feasible to model and could affect our judgement on the value of treatment vs. prevention. Seems particularly important for ART" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F78:H78)   <- as written in K78  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K78,$K$3:$K$11,0))   <- as written in L78  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D78="Not explicitly modeled",L78*E78,0),"Not specified")   <- as written in M78  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[79] A="HKI" | C="Marginal funding goes to lower priority areas" | D="Not explicitly modeled" | I="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas. Even though HKI and UNICEF are officially supporting different regions, it makes the most sense to think of the impact of our funding to HKI as enabling an additional VAS campaign to occur *in the whole country* each year. In 2017, at least one VAS campaign …" | N="Yes"
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F79:H79)   <- as written in K79  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K79,$K$3:$K$11,0))   <- as written in L79  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D79="Not explicitly modeled",L79*E79,0),"Not specified")   <- as written in M79  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[81] C="Cash"
[82] A="Cash" | C="Immediate consumption benefit" | D="Explicitly modeled" | I="Main effect; strong evidence" | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F82:H82)   <- as written in K82  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K82,$K$3:$K$11,0))   <- as written in L82  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D82="Not explicitly modeled",L82*E82,0),"Not specified")   <- as written in M82  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[83] A="Cash" | C="Investment of income increases" | D="Explicitly modeled" | I="Big effect; relies on guesses of ROI" | N="-"
    F:H  entered values: F=2, G=2, H=1
    K  =sum(F83:H83)   <- as written in K83  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K83,$K$3:$K$11,0))   <- as written in L83  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D83="Not explicitly modeled",L83*E83,0),"Not specified")   <- as written in M83  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[84] A="Cash" | C="Changes in PPP and exchange rates" | D="Not explicitly modeled" | I="Unlikely to have large effect" | N="-"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=2
    K  =sum(F84:H84)   <- as written in K84  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K84,$K$3:$K$11,0))   <- as written in L84  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D84="Not explicitly modeled",L84*E84,0),"Not specified")   <- as written in M84  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.07
    J  EMPTY (no value, no formula)
[85] A="Cash" | C="Developmental effects" | D="Not explicitly modeled" | I="No strong evidence on this specifically" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=1, G=2, H=2
    K  =sum(F85:H85)   <- as written in K85  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K85,$K$3:$K$11,0))   <- as written in L85  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D85="Not explicitly modeled",L85*E85,0),"Not specified")   <- as written in M85  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.05
    J  EMPTY (no value, no formula)
[86] A="Cash" | C="Reduced morbidity" | D="Not explicitly modeled" | I="Do children in households that receive cash transfers have better access to health care and experience less morbidity? No strong evidence on this suggesting large effects that we're aware of." | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=1, G=2, H=1
    K  =sum(F86:H86)   <- as written in K86  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K86,$K$3:$K$11,0))   <- as written in L86  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D86="Not explicitly modeled",L86*E86,0),"Not specified")   <- as written in M86  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[87] A="Cash" | C="Child mortality effects" | D="Not explicitly modeled" | I="No strong evidence on this specifically" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=1, G=2, H=1
    K  =sum(F87:H87)   <- as written in K87  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K87,$K$3:$K$11,0))   <- as written in L87  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D87="Not explicitly modeled",L87*E87,0),"Not specified")   <- as written in M87  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[89] C="New Incentives"
[90] A="NI" | C="Vaccine-preventable disease mortality for individuals under 5" | D="Explicitly modeled" | I="Main effect of intervention: meta-analysis of RCTs of effect on disease; simple modeling; consistent with SMC." | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F90:H90)   <- as written in K90  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K90,$K$3:$K$11,0))   <- as written in L90  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D90="Not explicitly modeled",L90*E90,0),"Not specified")   <- as written in M90  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[91] A="NI" | C="Vaccine-preventable disease mortality for individuals 5 and older" | D="Explicitly modeled" | I="Extrapolation from effect on child mortality; simple modeling; consistent with SMC." | N="-"
    F:H  entered values: F=2, G=3, H=3
    K  =sum(F91:H91)   <- as written in K91  (pattern 1 of 3 in this row)
        values: K=8
    L  =index($L$3:$L$11,MATCH(K91,$K$3:$K$11,0))   <- as written in L91  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8
    M  =iferror(if(D91="Not explicitly modeled",L91*E91,0),"Not specified")   <- as written in M91  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[92] A="NI" | C="Developmental effects" | D="Explicitly modeled" | I="Smallish effect; potentially quasi-experimental evidence; hard to model." | N="-"
    F:H  entered values: F=2, G=1, H=3
    K  =sum(F92:H92)   <- as written in K92  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K92,$K$3:$K$11,0))   <- as written in L92  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D92="Not explicitly modeled",L92*E92,0),"Not specified")   <- as written in M92  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[93] A="NI" | C="Consumption benefits" | D="Explicitly modeled" | I="Small effect; effect is mechanical (individuals receive cash as part of program), similar to GiveDirectly." | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F93:H93)   <- as written in K93  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K93,$K$3:$K$11,0))   <- as written in L93  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D93="Not explicitly modeled",L93*E93,0),"Not specified")   <- as written in M93  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[94] A="NI" | C="Lower likelihood of infecting others" | D="Not explicitly modeled" | I="Have not modeled effect; not included in other CEAs but guess this is more relevant due to high transmissability for some vaccine-preventable diseases (e.g., measles)." | N="Yes"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=2, G=2, H=2
    K  =sum(F94:H94)   <- as written in K94  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K94,$K$3:$K$11,0))   <- as written in L94  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D94="Not explicitly modeled",L94*E94,0),"Not specified")   <- as written in M94  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[95] A="NI" | C="Herd immunity" | D="Not explicitly modeled" | I="Have not modeled effect; not included in other CEAs but guess more relevant, since herd immunity is a crucial aim of vaccination programs and some communities New Incentives serves may be close to herd immunity threshhold; magnitude is highly speculative." | N="Yes"
    E  entered values: E=0.25  fmt 0%
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F95:H95)   <- as written in K95  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K95,$K$3:$K$11,0))   <- as written in L95  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D95="Not explicitly modeled",L95*E95,0),"Not specified")   <- as written in M95  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.125
    J  EMPTY (no value, no formula)
[96] A="NI" | C="Morbidity effects from directly incentivized vaccines and rotavirus" | D="Not explicitly modeled" | I="Have not modeled effect explicitly; selected morbidity adjustment to be in line with SMC" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F96:H96)   <- as written in K96  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K96,$K$3:$K$11,0))   <- as written in L96  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D96="Not explicitly modeled",L96*E96,0),"Not specified")   <- as written in M96  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[97] A="NI" | C="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | D="Not explicitly modeled" | I="Main CEA only includes directly incentivized vaccines plus rotavirus; other indirectly incentivized vaccines likely have effect on mortality, but we guess effects are small, due to lower mortality and morbidity from these diseases" | N="Yes"
    E  entered values: E=0.04  fmt 0%
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F97:H97)   <- as written in K97  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K97,$K$3:$K$11,0))   <- as written in L97  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D97="Not explicitly modeled",L97*E97,0),"Not specified")   <- as written in M97  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.036
    J  EMPTY (no value, no formula)
[98] A="NI" | C="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | D="Not explicitly modeled" | I="Main CEA only includes directly incentivized vaccines plus rotavirus; other indirectly incentivized vaccines likely have effect on mortality, but we guess effects are small, due to lower mortality and morbidity from these diseases" | N="-"
    E  entered values: E=0.01  fmt 0%
    F:H  entered values: F=3, G=3, H=1
    K  =sum(F98:H98)   <- as written in K98  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K98,$K$3:$K$11,0))   <- as written in L98  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D98="Not explicitly modeled",L98*E98,0),"Not specified")   <- as written in M98  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.007
    J  EMPTY (no value, no formula)
[99] A="NI" | C="Effects during outbreaks" | D="Not explicitly modeled" | I="Vaccination may reduce likelihood of outbreaks (e.g., measles); have not modeled this effect; highly speculative" | N="Yes"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=2, G=1, H=1
    K  =sum(F99:H99)   <- as written in K99  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K99,$K$3:$K$11,0))   <- as written in L99  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D99="Not explicitly modeled",L99*E99,0),"Not specified")   <- as written in M99  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[100] A="NI" | C="COVID-19 leading to greater effects of cash incentives and vaccination" | D="Not explicitly modeled" | I="Conditional cash transfers may be more cost-effective during COVID-19 if counterfactual vaccination low and cash induces more caregivers to vaccinate infants; highly speculative and likely little to no evidence on this" | N="Yes"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F100:H100)   <- as written in K100  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K100,$K$3:$K$11,0))   <- as written in L100  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D100="Not explicitly modeled",L100*E100,0),"Not specified")   <- as written in M100  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[101] A="NI" | C="COVID-19 leading to weaker effects of cash incentives and vaccination" | D="Not explicitly modeled" | I="Conditional cash transfers may be less cost-effective during COVID-19 if fear of COVID-19 leads to smaller treatment effect or implementation quality is lower due to clinic staff being diverted due to COVID-19; highly speculative and likely little to no evidence on this" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F101:H101)   <- as written in K101  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K101,$K$3:$K$11,0))   <- as written in L101  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D101="Not explicitly modeled",L101*E101,0),"Not specified")   <- as written in M101  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[102] A="NI" | C="Crowding out of New Incentives" | D="Not explicitly modeled" | I="Given higher-than-expected counterfactual vaccination rates, which suggest increases in counterfactual vaccination over time, it's possible counterfactual vaccination rates will increase over time, which may (1) lead to lower treatment effect of cash and (2) lower cost-effectiveness due to higher counterfactual coverage; haven't modeled explicitly" | N="Yes"
    E  entered values: E=-0.25  fmt 0%
    F:H  entered values: F=2, G=3, H=2
    K  =sum(F102:H102)   <- as written in K102  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K102,$K$3:$K$11,0))   <- as written in L102  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D102="Not explicitly modeled",L102*E102,0),"Not specified")   <- as written in M102  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.175
    J  EMPTY (no value, no formula)
[103] A="NI" | C="Vaccine-derived polio outbreaks" | D="Not explicitly modeled" | I="Have not modeled effect or explored evidence directly; speculative" | N="Yes"
    E  entered values: E=-0.05  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F103:H103)   <- as written in K103  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K103,$K$3:$K$11,0))   <- as written in L103  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D103="Not explicitly modeled",L103*E103,0),"Not specified")   <- as written in M103  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.02
    J  EMPTY (no value, no formula)
[104] A="NI" | C="Serotype replacement" | D="Not explicitly modeled" | I="Set to be consistent with "drug resistance" offset for SMC; have not explored evidence directly" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F104:H104)   <- as written in K104  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K104,$K$3:$K$11,0))   <- as written in L104  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D104="Not explicitly modeled",L104*E104,0),"Not specified")   <- as written in M104  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[105] A="NI" | C="Inflation" | D="Not explicitly modeled" | I="Inflation may weaken effect of cash transfer; have not modeled; not incorporated in other CEAs but seems more relevant here" | N="-"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=2, H=2
    K  =sum(F105:H105)   <- as written in K105  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K105,$K$3:$K$11,0))   <- as written in L105  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D105="Not explicitly modeled",L105*E105,0),"Not specified")   <- as written in M105  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.05
    J  EMPTY (no value, no formula)
[106] A="NI" | C="Treatment costs/economic losses averted from prevention" | D="Not explicitly modeled" | I="Set to be consistent with "treatment costs averted from prevention" for SMC; have not modeled explicitly" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F106:H106)   <- as written in K106  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K106,$K$3:$K$11,0))   <- as written in L106  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D106="Not explicitly modeled",L106*E106,0),"Not specified")   <- as written in M106  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[107] A="NI" | C="Increased timeliness of vaccination" | D="Not explicitly modeled" | I="RCT finds modest improvement in timeliness of measles vaccination, which may improve efficacy; have not modeled effect explicitly" | N="Yes"
    E  entered values: E=0.05  fmt 0%
    F:H  entered values: F=2, G=3, H=2
    K  =sum(F107:H107)   <- as written in K107  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K107,$K$3:$K$11,0))   <- as written in L107  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D107="Not explicitly modeled",L107*E107,0),"Not specified")   <- as written in M107  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.035
    J  EMPTY (no value, no formula)
[108] A="NI" | C="Investment of income increases" | D="Not explicitly modeled" | I="Set to be consistent with SMC" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=1, G=2, H=2
    K  =sum(F108:H108)   <- as written in K108  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K108,$K$3:$K$11,0))   <- as written in L108  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D108="Not explicitly modeled",L108*E108,0),"Not specified")   <- as written in M108  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.05
    J  EMPTY (no value, no formula)
[109] A="NI" | C="Increased clinic utilization" | D="Not explicitly modeled" | I="RCT finds no evidence of increased clinic utilization (e.g., increases receipt of VAS) as a result of intervention" | N="-"
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F109:H109)   <- as written in K109  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K109,$K$3:$K$11,0))   <- as written in L109  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D109="Not explicitly modeled",L109*E109,0),"Not specified")   <- as written in M109  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[111] C="Suvita"
[112] A="SU" | C="Vaccine-preventable disease mortality for individuals under 5" | D="Explicitly modeled" | I="Main effect of intervention: meta-analysis of RCTs of effect on disease; simple modeling; consistent with SMC." | N="-"
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F112:H112)   <- as written in K112  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K112,$K$3:$K$11,0))   <- as written in L112  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D112="Not explicitly modeled",L112*E112,0),"Not specified")   <- as written in M112  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[113] A="SU" | C="Vaccine-preventable disease mortality for individuals 5 and older" | D="Explicitly modeled" | I="Extrapolation from effect on child mortality; simple modeling; consistent with SMC." | N="-"
    F:H  entered values: F=2, G=3, H=3
    K  =sum(F113:H113)   <- as written in K113  (pattern 1 of 3 in this row)
        values: K=8
    L  =index($L$3:$L$11,MATCH(K113,$K$3:$K$11,0))   <- as written in L113  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8
    M  =iferror(if(D113="Not explicitly modeled",L113*E113,0),"Not specified")   <- as written in M113  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[114] A="SU" | C="Developmental effects" | D="Explicitly modeled" | I="Smallish effect; potentially quasi-experimental evidence; hard to model." | N="-"
    F:H  entered values: F=2, G=1, H=3
    K  =sum(F114:H114)   <- as written in K114  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K114,$K$3:$K$11,0))   <- as written in L114  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D114="Not explicitly modeled",L114*E114,0),"Not specified")   <- as written in M114  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[115] A="SU" | C="Lower likelihood of infecting others" | D="Not explicitly modeled" | I="Have not modeled effect; not included in other CEAs but guess this is more relevant due to high transmissability for some vaccine-preventable diseases (e.g., measles)." | N="Yes"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=2, G=2, H=2
    K  =sum(F115:H115)   <- as written in K115  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K115,$K$3:$K$11,0))   <- as written in L115  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D115="Not explicitly modeled",L115*E115,0),"Not specified")   <- as written in M115  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[116] A="SU" | C="Benefits of SMS reminders for breastfeeding" | D="Not explicitly modeled" | I="Suvita also sends SMS reminders for exclusive breastfeeding. We expect that these reminders increase the cost-effectiveness of the program, but we haven't modelled it explicitly. We expect to model this effect explicitly in future versions of the CEA for Suvita." | N="Yes"
    E  entered values: E=0.25  fmt 0%
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F116:H116)   <- as written in K116  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K116,$K$3:$K$11,0))   <- as written in L116  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D116="Not explicitly modeled",L116*E116,0),"Not specified")   <- as written in M116  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.225
    J  EMPTY (no value, no formula)
[117] A="SU" | C="Benefits of SMS reminders for healthcare during pregnancy" | D="Not explicitly modeled" | I="Suvita also sends SMS reminders for ANC visits for pregnant women. We expect that these reminders increase the cost-effectiveness of the program, but we haven't modelled it explicitly. We expect to model this effect explicitly in future versions of the CEA for Suvita." | N="Yes"
    E  entered values: E=0.2  fmt 0%
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F117:H117)   <- as written in K117  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K117,$K$3:$K$11,0))   <- as written in L117  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D117="Not explicitly modeled",L117*E117,0),"Not specified")   <- as written in M117  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.18
    J  EMPTY (no value, no formula)
[118] A="SU" | C="Herd immunity" | D="Not explicitly modeled" | I="Best guess is that this is not relevant for the relatively small effect of Suvita's programs." | N="Yes"
    E  entered values: E=0  fmt 0%
    F:H  entered values: F=2, G=1, H=2
    K  =sum(F118:H118)   <- as written in K118  (pattern 1 of 3 in this row)
        values: K=5
    L  =index($L$3:$L$11,MATCH(K118,$K$3:$K$11,0))   <- as written in L118  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =iferror(if(D118="Not explicitly modeled",L118*E118,0),"Not specified")   <- as written in M118  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
[119] A="SU" | C="Morbidity effects from directly incentivized vaccines and rotavirus" | D="Not explicitly modeled" | I="Have not modeled effect explicitly; selected morbidity adjustment to be in line with SMC" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F119:H119)   <- as written in K119  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K119,$K$3:$K$11,0))   <- as written in L119  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D119="Not explicitly modeled",L119*E119,0),"Not specified")   <- as written in M119  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[120] A="SU" | C="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | D="Not explicitly modeled" | I="Main CEA only includes directly incentivized vaccines plus rotavirus; other indirectly incentivized vaccines likely have effect on mortality, but we guess effects are small, due to lower mortality and morbidity from these diseases" | N="Yes"
    E  entered values: E=0.04  fmt 0%
    F:H  entered values: F=3, G=3, H=3
    K  =sum(F120:H120)   <- as written in K120  (pattern 1 of 3 in this row)
        values: K=9
    L  =index($L$3:$L$11,MATCH(K120,$K$3:$K$11,0))   <- as written in L120  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =iferror(if(D120="Not explicitly modeled",L120*E120,0),"Not specified")   <- as written in M120  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.036
    J  EMPTY (no value, no formula)
[121] A="SU" | C="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" | D="Not explicitly modeled" | I="Main CEA only includes directly incentivized vaccines plus rotavirus; other indirectly incentivized vaccines likely have effect on mortality, but we guess effects are small, due to lower mortality and morbidity from these diseases" | N="-"
    E  entered values: E=0.01  fmt 0%
    F:H  entered values: F=3, G=3, H=1
    K  =sum(F121:H121)   <- as written in K121  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K121,$K$3:$K$11,0))   <- as written in L121  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D121="Not explicitly modeled",L121*E121,0),"Not specified")   <- as written in M121  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.007
    J  EMPTY (no value, no formula)
[122] A="SU" | C="Effects during outbreaks" | D="Not explicitly modeled" | I="Vaccination may reduce likelihood of outbreaks (e.g., measles); have not modeled this effect; highly speculative" | N="Yes"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=2, G=1, H=1
    K  =sum(F122:H122)   <- as written in K122  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K122,$K$3:$K$11,0))   <- as written in L122  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D122="Not explicitly modeled",L122*E122,0),"Not specified")   <- as written in M122  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[123] A="SU" | C="COVID-19 leading to greater effects of cash incentives and vaccination" | D="Not explicitly modeled" | I="Conditional cash transfers may be more cost-effective during COVID-19 if counterfactual vaccination low and cash induces more caregivers to vaccinate infants; highly speculative and likely little to no evidence on this" | N="Yes"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F123:H123)   <- as written in K123  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K123,$K$3:$K$11,0))   <- as written in L123  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D123="Not explicitly modeled",L123*E123,0),"Not specified")   <- as written in M123  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[124] A="SU" | C="COVID-19 leading to weaker effects of cash incentives and vaccination" | D="Not explicitly modeled" | I="Conditional cash transfers may be less cost-effective during COVID-19 if fear of COVID-19 leads to smaller treatment effect or implementation quality is lower due to clinic staff being diverted due to COVID-19; highly speculative and likely little to no evidence on this" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F124:H124)   <- as written in K124  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K124,$K$3:$K$11,0))   <- as written in L124  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D124="Not explicitly modeled",L124*E124,0),"Not specified")   <- as written in M124  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[125] A="SU" | C="Crowding out of Suvita" | D="Not explicitly modeled" | I="Given higher-than-expected counterfactual vaccination rates, which suggest increases in counterfactual vaccination over time, it's possible counterfactual vaccination rates will increase over time, which may (1) lead to lower treatment effect of cash and (2) lower cost-effectiveness due to higher counterfactual coverage; haven't modeled explicitly" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=2, G=3, H=2
    K  =sum(F125:H125)   <- as written in K125  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K125,$K$3:$K$11,0))   <- as written in L125  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D125="Not explicitly modeled",L125*E125,0),"Not specified")   <- as written in M125  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.07
    J  EMPTY (no value, no formula)
[126] A="SU" | C="Vaccine-derived polio outbreaks" | D="Not explicitly modeled" | I="Have not modeled effect or explored evidence directly; speculative" | N="Yes"
    E  entered values: E=-0.05  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F126:H126)   <- as written in K126  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K126,$K$3:$K$11,0))   <- as written in L126  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D126="Not explicitly modeled",L126*E126,0),"Not specified")   <- as written in M126  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.02
    J  EMPTY (no value, no formula)
[127] A="SU" | C="Serotype replacement" | D="Not explicitly modeled" | I="Set to be consistent with "drug resistance" offset for SMC; have not explored evidence directly" | N="Yes"
    E  entered values: E=-0.1  fmt 0%
    F:H  entered values: F=1, G=1, H=2
    K  =sum(F127:H127)   <- as written in K127  (pattern 1 of 3 in this row)
        values: K=4
    L  =index($L$3:$L$11,MATCH(K127,$K$3:$K$11,0))   <- as written in L127  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =iferror(if(D127="Not explicitly modeled",L127*E127,0),"Not specified")   <- as written in M127  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[128] A="SU" | C="Treatment costs/economic losses averted from prevention" | D="Not explicitly modeled" | I="Set to be consistent with "treatment costs averted from prevention" for SMC; have not modeled explicitly" | N="-"
    E  entered values: E=0.1  fmt 0%
    F:H  entered values: F=3, G=2, H=1
    K  =sum(F128:H128)   <- as written in K128  (pattern 1 of 3 in this row)
        values: K=6
    L  =index($L$3:$L$11,MATCH(K128,$K$3:$K$11,0))   <- as written in L128  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =iferror(if(D128="Not explicitly modeled",L128*E128,0),"Not specified")   <- as written in M128  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[129] A="SU" | C="Increased timeliness of vaccination" | D="Not explicitly modeled" | I="RCT finds modest improvement in timeliness of measles vaccination, which may improve efficacy; have not modeled effect explicitly" | N="Yes"
    E  entered values: E=0.05  fmt 0%
    F:H  entered values: F=2, G=3, H=2
    K  =sum(F129:H129)   <- as written in K129  (pattern 1 of 3 in this row)
        values: K=7
    L  =index($L$3:$L$11,MATCH(K129,$K$3:$K$11,0))   <- as written in L129  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =iferror(if(D129="Not explicitly modeled",L129*E129,0),"Not specified")   <- as written in M129  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.035
    J  EMPTY (no value, no formula)
[137] C="Cross-cutting / Structural"
[138] C="Leverage/Funging" | D="Explicitly modeled" | I="Very big effect but difficult to model well"
    F:H  entered values: F=1, G=2, H=3
[139] C="Long-term funging (does it displace government funding in the long term?)" | D="Not explicitly modeled" | E="?" | I="Very difficult to model well; have not seen strong evidence on this"
    F:H  entered values: F=0, G=0, H=1
[140] C="Long-term funging (does it deter private actors, e.g., bednet manufacturers from creating local businesses)" | D="Not explicitly modeled" | E="?" | I="Very difficult to model well; have not seen strong evidence on this"
    F:H  entered values: F=0, G=0, H=1
[141] C="Other flow-through effects" | D="Not explicitly modeled" | E="?" | I="Extremely difficult to model well; read more at https://blog.givewell.org/2013/05/15/flow-through-effects/"
    F:H  entered values: F=1, G=0, H=1
[142] C="Subjective reported well-being" | D="Not explicitly modeled" | E="?" | I="Ultimately, we care about increasing the well-being of beneficiaries. In our current cost-effectiveness analysis, we use improvements in health and consumption as proxies for well-being because (i) Most studies we rely on do not collect subjective reported well-being data, (ii) We have not yet addressed the difficult conceptual question of how to incorporate subjective reported well-being into our…"
    F:H  entered values: F=1, G=2, H=1
```
