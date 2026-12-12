# InclusionExclusion

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Charity/Intervention" | B="Items considered for inclusion" | C="Included?" [note] | D="Rough best guess of effect size" [note] | E="Can it be objectively justified?" | F="Ease of modeling" | G="Consistency" | H="Notes"
[2] J="3-criteria score" [note] | K="Weighting of best guess of effect"
[3]
    J  entered values: J=1
    K  entered values: K=0.1  fmt 0%
[4]
    J  entered values: J=2
    K  =K3+10%   <- as written in K4  fmt 0%
        values: K=0.2
[5]
    J  entered values: J=3
    K  =K4+10%   <- as written in K5  fmt 0%
        values: K=0.3
[6]
    J  entered values: J=4
    K  =K5+10%   <- as written in K6  fmt 0%
        values: K=0.4
[7]
    J  entered values: J=5
    K  =K6+10%   <- as written in K7  fmt 0%
        values: K=0.5
[8]
    J  entered values: J=6
    K  =K7+10%   <- as written in K8  fmt 0%
        values: K=0.6
[9]
    J  entered values: J=7
    K  =K8+10%   <- as written in K9  fmt 0%
        values: K=0.7
[10]
    J  entered values: J=8
    K  =K9+10%   <- as written in K10  fmt 0%
        values: K=0.8
[11]
    J  entered values: J=9
    K  =K10+10%   <- as written in K11  fmt 0%
        values: K=0.9
[13] C="Color code" | D="<15% = very low" | E="0 = Not really" | F="0 = It is impossible to model the effect with any reasonable degree of accuracy"
[14] D="15-25% = medium" | E="1 = Quantifying the effect is a guess - but some answers are more likely than others; the evidence relies on non-experimental studies; or the evidence is very contradictory." | F="1 = It's unclear how we would model this effect, and it would add a lot of complexity to the model" | G="1 = The effect would be equally relevant to other CEAs, and has not been included"
[15] D="25-50% = high" | E="2 = Quantifying the effect requires an extrapolation from direct evidence, the evidence is mixed, or the evidence relies on quasi-experimental studies." | F="2 = The methodology is clear, but adds substantial complexity to the model" | G="2 = The effect is included in other CEAs, but is less (half as) relevant here OR the effect is not included in other CEAs, but is more (twice as) relevant here"
[16] D=">50% = very high" | E="3 = There is strong direct evidence of this effect (e.g. an RCT in a similar setting); or the effect is obvious" | F="3 = The methodology is clear and simple" | G="3 = The effect is included in other CEAs"
[18] B="AMF" | J="3 criteria score" | K="Weighting of best guess of effect" | L="Weighted best guess of effect (if excluded)" | M="Impacts cost per life saved estimates? (if excluded)"
[19] A="AMF" | B="Malaria child mortality" | C="Included" | H="Main effect of intervention; Meta-analysis of RCTs; simple modeling; consistent with SMC" | M="-"
    E:G  entered values: E=3, F=3, G=3
    J  =sum(E19:G19)   <- as written in J19  (pattern 1 of 3 in this row)
        values: J=9
    K  =index($K$3:$K$11,MATCH(J19,$J$3:$J$11,0))   <- as written in K19  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =iferror(if(C19="Excluded",K19*D19,0),"Not specified")   <- as written in L19  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[20] A="AMF" | B="Malaria adult mortality" | C="Included" | H="Large effect; extrapolation from effect on child mortality; simple modeling; inconsistent with SMC (but more important for nets)" | M="-"
    E:G  entered values: E=2, F=3, G=2
    J  =sum(E20:G20)   <- as written in J20  (pattern 1 of 3 in this row)
        values: J=7
    K  =index($K$3:$K$11,MATCH(J20,$J$3:$J$11,0))   <- as written in K20  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.7
    L  =iferror(if(C20="Excluded",K20*D20,0),"Not specified")   <- as written in L20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[21] A="AMF" | B="Developmental effects" | C="Included" | H="Smallish effect; Quasi-experimental evidence; hard to model; consistency with deworming (but less important here)" | M="-"
    E:G  entered values: E=2, F=1, G=3
    J  =sum(E21:G21)   <- as written in J21  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J21,$J$3:$J$11,0))   <- as written in K21  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C21="Excluded",K21*D21,0),"Not specified")   <- as written in L21  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[22] A="AMF" | B="Malaria morbidity" | C="Excluded" | H="Likely small effect, see here: https://docs.google.com/spreadsheets/d/1_rKbwvqAJ_ixg_wSy6qLSy3hn-XPsFipbpARpv3nLZo/edit?usp=sharing. Clearly a relevant effect but tricky to model because depends on severity of episodes; none of our CEAs include morbidity." | M="-"
    D  entered values: D=0.15  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E22:G22)   <- as written in J22  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J22,$J$3:$J$11,0))   <- as written in K22  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C22="Excluded",K22*D22,0),"Not specified")   <- as written in L22  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.09
    I  EMPTY (no value, no formula)
[23] A="AMF" | B="Short-term anemia effects" | C="Excluded" | H="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | M="-"
    D  entered values: D=0.15  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E23:G23)   <- as written in J23  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J23,$J$3:$J$11,0))   <- as written in K23  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C23="Excluded",K23*D23,0),"Not specified")   <- as written in L23  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.09
    I  EMPTY (no value, no formula)
[24] A="AMF" | B="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)" | C="Excluded" | H="Don't know if there's evidence for this; small effect because original RCTs included all-cause mortality; complicated to model and other CEAs don't include non-main disease effects" | M="-"
    D  entered values: D=0.05  fmt 0%
    E:G  entered values: E=2, F=1, G=1
    J  =sum(E24:G24)   <- as written in J24  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J24,$J$3:$J$11,0))   <- as written in K24  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C24="Excluded",K24*D24,0),"Not specified")   <- as written in L24  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.02
    I  EMPTY (no value, no formula)
[25] A="AMF" | B="Prevention of stillbirths" | C="Excluded" | H="Chris estimated ~10% ; essentially a mortality effect so consistent" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=3, F=3, G=3
    J  =sum(E25:G25)   <- as written in J25  (pattern 1 of 3 in this row)
        values: J=9
    K  =index($K$3:$K$11,MATCH(J25,$J$3:$J$11,0))   <- as written in K25  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =iferror(if(C25="Excluded",K25*D25,0),"Not specified")   <- as written in L25  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.09
    I  EMPTY (no value, no formula)
[26] A="AMF" | B="Investment of income increases" | C="Excluded" | H="Guess would double income effect; the evidence is likely to be speculative; consistency with GD but inconsistency with SMC/Deworming" | M="-"
    D  entered values: D=0.05  fmt 0%
    E:G  entered values: E=1, F=2, G=2
    J  =sum(E26:G26)   <- as written in J26  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J26,$J$3:$J$11,0))   <- as written in K26  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C26="Excluded",K26*D26,0),"Not specified")   <- as written in L26  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.025
    I  EMPTY (no value, no formula)
[27] A="AMF" | B="Rebound effects / decreased immunity development" | C="Excluded" | H="Guess would have ~10% effect, uncertain if it can be justified; seems difficult to model; haven't included for SMC" | M="Yes"
    D  entered values: D=-0.1  fmt 0%
    E:G  entered values: E=2, F=1, G=1
    J  =sum(E27:G27)   <- as written in J27  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J27,$J$3:$J$11,0))   <- as written in K27  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C27="Excluded",K27*D27,0),"Not specified")   <- as written in L27  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.04
    I  EMPTY (no value, no formula)
[28] A="AMF" | B="Effect on fertility" | C="Excluded" | D="?" | H="Excluded because very difficult to model as depends on population dynamics and controversial population ethics; evidence is contradictory and non-experimental; don't include anywhere else. Individuals who place weight on this should do so through subjective moral weights." | M="-"
    E:G  entered values: E=1, F=1, G=1
    J  =sum(E28:G28)   <- as written in J28  (pattern 1 of 3 in this row)
        values: J=3
    K  =index($K$3:$K$11,MATCH(J28,$J$3:$J$11,0))   <- as written in K28  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.3
    L  =iferror(if(C28="Excluded",K28*D28,0),"Not specified")   <- as written in L28  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=Not specified
    I  EMPTY (no value, no formula)
[29] A="AMF" | B="Treatment costs averted from prevention" | C="Excluded" | H="Excluded for now but obviously a relevant effect which is feasible to model and could affect our judgment on the value of treatment vs. prevention. Seems particularly important for interventions like antiretroviral therapy" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E29:G29)   <- as written in J29  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J29,$J$3:$J$11,0))   <- as written in K29  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C29="Excluded",K29*D29,0),"Not specified")   <- as written in L29  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.06
    I  EMPTY (no value, no formula)
[30] A="AMF" | B="Subnational adjustments" | C="Excluded" | H="Excluded because such a small effect and would involve annual updating. An internal-only email thread discussing possible subnational adjustments is at https://givewell.box.com/s/xmkmr616eomejjy3bntnfl2d2num8foq." | M="Yes"
    D  entered values: D=0.03  fmt 0%
    E:G  entered values: E=3, F=3, G=2
    J  =sum(E30:G30)   <- as written in J30  (pattern 1 of 3 in this row)
        values: J=8
    K  =index($K$3:$K$11,MATCH(J30,$J$3:$J$11,0))   <- as written in K30  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.8
    L  =iferror(if(C30="Excluded",K30*D30,0),"Not specified")   <- as written in L30  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.024
    I  EMPTY (no value, no formula)
[31] A="AMF" | B="Marginal funding goes to lower priority areas" | C="Excluded" | H="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas. Excluded because we often have relatively little data on which distributions are being funded with marginal funds. Funding gaps in countries AMF serves are small, but we have limited information about which distributions would be funded on the margin. Distri…" | M="Yes"
    D  entered values: D=-0.3  fmt 0%
    E:G  entered values: E=2, F=1, G=2
    J  =sum(E31:G31)   <- as written in J31  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J31,$J$3:$J$11,0))   <- as written in K31  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C31="Excluded",K31*D31,0),"Not specified")   <- as written in L31  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.15
    I  EMPTY (no value, no formula)
[32] A="AMF" | B="Mosquito insecticide resistance in trials underlying our estimates" | C="Excluded" | H="Our cost-effectiveness analysis assumes that the trials underlying our estimates were conducted in contexts without mosquito insecticide resistance (our data come from Lengeler 2004 and Pryce et al. 2018: http://doi.org/10.1002/14651858.CD000363.pub2, https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD000363.pub3/epdf/full). Our insecticide resistance adjustment calculation also assumes t…" | M="Yes"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=2, F=2, G=1
    J  =sum(E32:G32)   <- as written in J32  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J32,$J$3:$J$11,0))   <- as written in K32  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C32="Excluded",K32*D32,0),"Not specified")   <- as written in L32  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.05
    I  EMPTY (no value, no formula)
[33] A="AMF" | B="Differences in net types" | C="Excluded" | H="The types of insecticide-treated bed net distributed by AMF are different than the nets that were used in the trials that underlie our estimates of bed net effectiveness, yet we currently assume that they are functionally the same. We evaluated this assumption and found that over the relevant time period, one type of net used by AMF (PermaNet 2.0) likely retains greater insecticidal activity but a…" | M="Yes"
    D  entered values: D=0.05  fmt 0%
    E:G  entered values: E=1, F=2, G=1
    J  =sum(E33:G33)   <- as written in J33  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J33,$J$3:$J$11,0))   <- as written in K33  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C33="Excluded",K33*D33,0),"Not specified")   <- as written in L33  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.02
    I  EMPTY (no value, no formula)
[34] A="AMF" | B="Differences in mosquito species" | C="Excluded" | H="Our insecticide resistance adjustment model is based on resistance data from specific mosquito species in specific regions. The model assumes that the species represented in the resistance data we use are the same species that are prevalent in our locations of interest. This assumption matters because some evidence suggests that mosquito species differ in their resistance levels to the insecticide…" | M="Yes"
    D  entered values: D=-0.05  fmt 0%
    E:G  entered values: E=1, F=2, G=1
    J  =sum(E34:G34)   <- as written in J34  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J34,$J$3:$J$11,0))   <- as written in K34  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C34="Excluded",K34*D34,0),"Not specified")   <- as written in L34  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.02
    I  EMPTY (no value, no formula)
[35] J="AMF adjustment factor"
    L  =1+sum(iferror(L19:L34,0))   <- as written in L35  fmt 0.00%
        values: L=1.259
[36] B="Deworming"
[37] A="Deworming" | B="Developmental effects" | C="Included" | H="Very large effect; complex and contradictory evidence base; difficult to model (because involves large replicability adjustment); not modeling for Vit A" | M="-"
    E:G  entered values: E=2, F=1, G=3
    J  =sum(E37:G37)   <- as written in J37  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J37,$J$3:$J$11,0))   <- as written in K37  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C37="Excluded",K37*D37,0),"Not specified")   <- as written in L37  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[38] A="Deworming" | B="Direct health effects" | C="Excluded" | H="Unclear what benefits are at typical levels of worm prevalence and instensity seen in today's programs. Difficult to model in a satisfying way." | M="-"
    D  entered values: D=0.02  fmt 0%
    E:G  entered values: E=2, F=1, G=1
    J  =sum(E38:G38)   <- as written in J38  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J38,$J$3:$J$11,0))   <- as written in K38  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C38="Excluded",K38*D38,0),"Not specified")   <- as written in L38  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.008
    I  EMPTY (no value, no formula)
[39] A="Deworming" | B="HIV reduction" | C="Excluded" | H="We have not seen strong evidence for these effects; fairly easy to model; consistency not obvious: on the one hand it's mortality, on the other it's side effects which we don't include for e.g. malaria" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=2, F=2, G=2
    J  =sum(E39:G39)   <- as written in J39  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J39,$J$3:$J$11,0))   <- as written in K39  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C39="Excluded",K39*D39,0),"Not specified")   <- as written in L39  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.06
    I  EMPTY (no value, no formula)
[40] A="Deworming" | B="Possible increases in diseases of affluence (harms of deworming)" | C="Excluded" | H="Initial evidence scan suggests this is a small effect; hard to model and a kind of long-run, speculative effect." | M="-"
    D  entered values: D=-0.05  fmt 0%
    E:G  entered values: E=2, F=1, G=2
    J  =sum(E40:G40)   <- as written in J40  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J40,$J$3:$J$11,0))   <- as written in K40  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C40="Excluded",K40*D40,0),"Not specified")   <- as written in L40  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.025
    I  EMPTY (no value, no formula)
[41] A="Deworming" | B="Averted mortality" | C="Excluded" | H="Our understanding is that mortality is rare enough that it would have only a very small effect on CEA" | M="-"
    D  entered values: D=0.05  fmt 0%
    E:G  entered values: E=1, F=3, G=3
    J  =sum(E41:G41)   <- as written in J41  (pattern 1 of 3 in this row)
        values: J=7
    K  =index($K$3:$K$11,MATCH(J41,$J$3:$J$11,0))   <- as written in K41  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.7
    L  =iferror(if(C41="Excluded",K41*D41,0),"Not specified")   <- as written in L41  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.035
    I  EMPTY (no value, no formula)
[42] A="Deworming" | B="Short-term anemia effects" | C="Excluded" | H="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | M="-"
    D  entered values: D=0.15  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E42:G42)   <- as written in J42  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J42,$J$3:$J$11,0))   <- as written in K42  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C42="Excluded",K42*D42,0),"Not specified")   <- as written in L42  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.09
    I  EMPTY (no value, no formula)
[43] A="Deworming" | B="Investment of income increases" | C="Excluded" | H="Evidence likely to be speculative, income earned in future so won't compound that much; relatively easy to model and consistent with GiveDirectly" | M="-"
    D  entered values: D=0.2  fmt 0%
    E:G  entered values: E=1, F=2, G=2
    J  =sum(E43:G43)   <- as written in J43  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J43,$J$3:$J$11,0))   <- as written in K43  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C43="Excluded",K43*D43,0),"Not specified")   <- as written in L43  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.1
    I  EMPTY (no value, no formula)
[44] A="Deworming" | B="Non-income long-run benefits of deworming" | C="Excluded" | H="Doubt there'll be any evidence and seems very difficult to model; we don't do this for anything else" | M="-"
    D  entered values: D=0.4  fmt 0%
    E:G  entered values: E=0, F=0, G=1
    J  =sum(E44:G44)   <- as written in J44  (pattern 1 of 3 in this row)
        values: J=1
    K  =index($K$3:$K$11,MATCH(J44,$J$3:$J$11,0))   <- as written in K44  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.1
    L  =iferror(if(C44="Excluded",K44*D44,0),"Not specified")   <- as written in L44  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.04
    I  EMPTY (no value, no formula)
[45] A="Deworming" | B="Other NTD prevention (relevant to Sightsavers and END Fund)" | C="Excluded" | H="Guess ~20% effect; likely to be decent evidence but hard to model because involves doing CEAs of everything else; most relevant for Sightsavers and END Fund." | M="-"
    D  entered values: D=0.2  fmt 0%
    E:G  entered values: E=3, F=2, G=2
    J  =sum(E45:G45)   <- as written in J45  (pattern 1 of 3 in this row)
        values: J=7
    K  =index($K$3:$K$11,MATCH(J45,$J$3:$J$11,0))   <- as written in K45  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.7
    L  =iferror(if(C45="Excluded",K45*D45,0),"Not specified")   <- as written in L45  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.14
    I  EMPTY (no value, no formula)
[46] A="Deworming" | B="Drug resistance" | C="Excluded" | H="Have not seen evidence on this in the past, so would be a speculative input; consistent with AMF to include" | M="-"
    D  entered values: D=-0.1  fmt 0%
    E:G  entered values: E=1, F=1, G=2
    J  =sum(E46:G46)   <- as written in J46  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J46,$J$3:$J$11,0))   <- as written in K46  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C46="Excluded",K46*D46,0),"Not specified")   <- as written in L46  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.04
    I  EMPTY (no value, no formula)
[47] A="Deworming" | B="Unprogrammed deworming" | C="Excluded" | H="Deworming separate from national MDAs may be common, but we have little sense of how common it is. Harris et al. 2015, Hafiz et al. 2013, and Addiss 2015 all found relatively high rates of unprogrammed deworming in the studied populations." | M="-"
    D  entered values: D=-0.35  fmt 0%
    E:G  entered values: E=1, F=1, G=2
    J  =sum(E47:G47)   <- as written in J47  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J47,$J$3:$J$11,0))   <- as written in K47  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C47="Excluded",K47*D47,0),"Not specified")   <- as written in L47  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.14
    I  EMPTY (no value, no formula)
[48] A="Deworming" | B="Marginal funding goes to lower priority areas" | C="Excluded" | H="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas" | M="-"
    D  entered values: D=-0.05  fmt 0%
    E:G  entered values: E=2, F=1, G=2
    J  =sum(E48:G48)   <- as written in J48  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J48,$J$3:$J$11,0))   <- as written in K48  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C48="Excluded",K48*D48,0),"Not specified")   <- as written in L48  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.025
    I  EMPTY (no value, no formula)
[49] A="Deworming" | B="General equilibrium effects" | C="Excluded" | H="We cannot directly measure the "general equilibrium" effects of deworming. For example, the randomised evaluations we rely on likely overestimate the effect because they do not account for the fact that recipients and non-recipients interact in a competitive labor market. On the other hand, people may benefit from others' higher productivity, for example through lower prices. We believe the overal…" | M="-"
    D  entered values: D=-0.1  fmt 0%
    E:G  entered values: E=1, F=1, G=1
    J  =sum(E49:G49)   <- as written in J49  (pattern 1 of 3 in this row)
        values: J=3
    K  =index($K$3:$K$11,MATCH(J49,$J$3:$J$11,0))   <- as written in K49  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.3
    L  =iferror(if(C49="Excluded",K49*D49,0),"Not specified")   <- as written in L49  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.03
    I  EMPTY (no value, no formula)
[50] J="Deworming adjustment factor"
    L  =1+sum(iferror(L37:L49,0))   <- as written in L50  fmt 0.00%
        values: L=1.213
[51] B="SMC"
[52] A="SMC" | B="Malaria child mortality" | C="Included" | H="Main effect of intervention; Meta-analysis of RCTs; simple modeling; consistent with AMF" | M="-"
    E:G  entered values: E=3, F=3, G=3
    J  =sum(E52:G52)   <- as written in J52  (pattern 1 of 3 in this row)
        values: J=9
    K  =index($K$3:$K$11,MATCH(J52,$J$3:$J$11,0))   <- as written in K52  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =iferror(if(C52="Excluded",K52*D52,0),"Not specified")   <- as written in L52  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[53] A="SMC" | B="Developmental effects" | C="Included" | H="Smallish effect; Quasi-experimental evidence; hard to model; consistency with deworming (but less important here)" | M="-"
    E:G  entered values: E=2, F=1, G=3
    J  =sum(E53:G53)   <- as written in J53  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J53,$J$3:$J$11,0))   <- as written in K53  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C53="Excluded",K53*D53,0),"Not specified")   <- as written in L53  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[54] A="SMC" | B="Malaria adult mortality" | C="Included" | H="Medium effect (less than nets), one recent cluster RCT showing reduction; easy to model and consistent with AMF" | M="-"
    D  entered values: D=0.05  fmt 0%
    E:G  entered values: E=3, F=3, G=3
    J  =sum(E54:G54)   <- as written in J54  (pattern 1 of 3 in this row)
        values: J=9
    K  =index($K$3:$K$11,MATCH(J54,$J$3:$J$11,0))   <- as written in K54  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =iferror(if(C54="Excluded",K54*D54,0),"Not specified")   <- as written in L54  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[55] A="SMC" | B="Malaria morbidity" | C="Excluded" | H="Likely small effect, see here: https://docs.google.com/spreadsheets/d/1_rKbwvqAJ_ixg_wSy6qLSy3hn-XPsFipbpARpv3nLZo/edit?usp=sharing. Clearly a relevant effect but tricky to model because depends on severity of episodes; none of our CEAs include morbidity." | M="-"
    D  entered values: D=0.15  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E55:G55)   <- as written in J55  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J55,$J$3:$J$11,0))   <- as written in K55  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C55="Excluded",K55*D55,0),"Not specified")   <- as written in L55  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.09
    I  EMPTY (no value, no formula)
[56] A="SMC" | B="Short-term anemia effects" | C="Excluded" | H="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | M="-"
    D  entered values: D=0.15  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E56:G56)   <- as written in J56  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J56,$J$3:$J$11,0))   <- as written in K56  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C56="Excluded",K56*D56,0),"Not specified")   <- as written in L56  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.09
    I  EMPTY (no value, no formula)
[57] A="SMC" | B="Investment of income increases" | C="Excluded" | H="Guess would double income effect; evidence likely to be speculative; consistency with GD" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=1, F=2, G=3
    J  =sum(E57:G57)   <- as written in J57  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J57,$J$3:$J$11,0))   <- as written in K57  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C57="Excluded",K57*D57,0),"Not specified")   <- as written in L57  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.06
    I  EMPTY (no value, no formula)
[58] A="SMC" | B="Rebound effects / decreased immunity development" | C="Excluded" | H="Guess would have ~10% effect, evidence that this isn't happening in short term but may happen in long term; seems difficult to model; haven't included for AMF" | M="Yes"
    D  entered values: D=-0.1  fmt 0%
    E:G  entered values: E=2, F=1, G=1
    J  =sum(E58:G58)   <- as written in J58  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J58,$J$3:$J$11,0))   <- as written in K58  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C58="Excluded",K58*D58,0),"Not specified")   <- as written in L58  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.04
    I  EMPTY (no value, no formula)
[59] A="SMC" | B="Drug resistance" | C="Excluded" | H="Did some initial work looking into this and doesn't appear to be happening yet (although there will be a long term effect)" | M="Yes"
    D  entered values: D=-0.1  fmt 0%
    E:G  entered values: E=1, F=1, G=2
    J  =sum(E59:G59)   <- as written in J59  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J59,$J$3:$J$11,0))   <- as written in K59  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C59="Excluded",K59*D59,0),"Not specified")   <- as written in L59  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.04
    I  EMPTY (no value, no formula)
[60] A="SMC" | B="Effect on fertility" | C="Excluded" | D="?" | H="Excluded because very difficult to model as depends on population dynamics and controversial population ethics; evidence is contradictory and non-experimental; don't include anywhere else. Individuals who place weight on this should do so through subjective moral weights." | M="-"
    E:G  entered values: E=1, F=1, G=1
    J  =sum(E60:G60)   <- as written in J60  (pattern 1 of 3 in this row)
        values: J=3
    K  =index($K$3:$K$11,MATCH(J60,$J$3:$J$11,0))   <- as written in K60  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.3
    L  =iferror(if(C60="Excluded",K60*D60,0),"Not specified")   <- as written in L60  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=Not specified
    I  EMPTY (no value, no formula)
[61] A="SMC" | B="Treatment costs averted from prevention" | C="Excluded" | H="Excluded for now but obviously a relevant effect which is feasible to model and could affect our judgement on the value of treatment vs. prevention. Seems particularly important for ART" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E61:G61)   <- as written in J61  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J61,$J$3:$J$11,0))   <- as written in K61  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C61="Excluded",K61*D61,0),"Not specified")   <- as written in L61  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.06
    I  EMPTY (no value, no formula)
[62] A="SMC" | B="Subnational adjustments" | C="Excluded" | H="Excluded because such a small effect and would involve annual updating. An internal-only email thread discussing possible subnational adjustments is at https://givewell.box.com/s/xmkmr616eomejjy3bntnfl2d2num8foq." | M="Yes"
    D  entered values: D=0.04  fmt 0%
    E:G  entered values: E=3, F=3, G=2
    J  =sum(E62:G62)   <- as written in J62  (pattern 1 of 3 in this row)
        values: J=8
    K  =index($K$3:$K$11,MATCH(J62,$J$3:$J$11,0))   <- as written in K62  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.8
    L  =iferror(if(C62="Excluded",K62*D62,0),"Not specified")   <- as written in L62  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.032
    I  EMPTY (no value, no formula)
[63] A="SMC" | B="Marginal funding goes to lower priority areas" | C="Excluded" | H="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas. Excluded because we often have relatively little data on which distributions are being funded with marginal funds. Funding gaps in countries Malaria Consortium serves are reasonably large; uncovered but eligible areas in Niger appear to have incidence roughl…" | M="Yes"
    D  entered values: D=-0.05  fmt 0%
    E:G  entered values: E=2, F=1, G=2
    J  =sum(E63:G63)   <- as written in J63  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J63,$J$3:$J$11,0))   <- as written in K63  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C63="Excluded",K63*D63,0),"Not specified")   <- as written in L63  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.025
    I  EMPTY (no value, no formula)
[64] A="SMC" | B="Spillover effects prevent child deaths <3 months, as well as adult deaths" | C="Excluded" | H="The SMC cost-effectiveness analysis currently assumes all deaths prevented by spillovers to the untreated population are adults rather than children. In fact, some of these spillovers will be untreated children under the age of 5. This affects the final answer because we value child and adult lives differently. As ~17% of malaria deaths affected by spillovers are infants under the age of 3 months …" | M="Yes"
    D  entered values: D=-0.005  fmt 0%
    E:G  entered values: E=3, F=3, G=3
    J  =sum(E64:G64)   <- as written in J64  (pattern 1 of 3 in this row)
        values: J=9
    K  =index($K$3:$K$11,MATCH(J64,$J$3:$J$11,0))   <- as written in K64  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =iferror(if(C64="Excluded",K64*D64,0),"Not specified")   <- as written in L64  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.0045
    I  EMPTY (no value, no formula)
[65] A="SMC" | B="Counterfactual mortality rates" | C="Excluded" | H="Mortality rates in areas receiving SMC programs might be even higher in absence of SMC. We don't currently make adjustments to account for this possibility. At the moment (November 2018), we don't expect this omission has a large effect on our bottom line estimates. Large-scale SMC programs only began recently. The mortality estimates we rely on are a few years old and are drawn from models that m…" | M="Yes"
    D  entered values: D=-0.02  fmt 0%
    E:G  entered values: E=2, F=3, G=3
    J  =sum(E65:G65)   <- as written in J65  (pattern 1 of 3 in this row)
        values: J=8
    K  =index($K$3:$K$11,MATCH(J65,$J$3:$J$11,0))   <- as written in K65  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.8
    L  =iferror(if(C65="Excluded",K65*D65,0),"Not specified")   <- as written in L65  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.016
    I  EMPTY (no value, no formula)
[66] A="SMC" | B="Serious adverse events due to side effects of treatment" | C="Excluded" | H="For more details, see this document: https://docs.google.com/document/d/1r7WhAkJTGrhwjU2xF-SvQxOy-CVhFunessPfchI3T_U/edit?usp=sharing. For minor adverse events, see discussion here under "Side effects of SMC drugs": https://www.givewell.org/charities/malaria-consortium#Are_there_any_negative_or_offsetting_impacts" | M="-"
    D  entered values: D=-0.01  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E66:G66)   <- as written in J66  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J66,$J$3:$J$11,0))   <- as written in K66  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C66="Excluded",K66*D66,0),"Not specified")   <- as written in L66  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.006
    I  EMPTY (no value, no formula)
[67] J="SMC adjustment factor"
    L  =1+sum(iferror(L53:L66,0))   <- as written in L67  fmt 0.00%
        values: L=1.2005
[68] B="HKI"
[69] A="HKI" | B="Mortality effects" | C="Included" | H="Main effect; strong evidence" | M="-"
    E:G  entered values: E=3, F=3, G=3
    J  =sum(E69:G69)   <- as written in J69  (pattern 1 of 3 in this row)
        values: J=9
    K  =index($K$3:$K$11,MATCH(J69,$J$3:$J$11,0))   <- as written in K69  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =iferror(if(C69="Excluded",K69*D69,0),"Not specified")   <- as written in L69  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[70] A="HKI" | B="Development effects" | C="Included" | H="Don't know about evidence; difficult to model; would be consistent with deworming to include" | M="-"
    E:G  entered values: E=1, F=1, G=3
    J  =sum(E70:G70)   <- as written in J70  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J70,$J$3:$J$11,0))   <- as written in K70  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C70="Excluded",K70*D70,0),"Not specified")   <- as written in L70  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[71] A="HKI" | B="Short-term consequences of reduced infectious disease morbidity" | C="Excluded" | H="Don't know about evidence; quite difficult to model; inconsistent to include" | M="-"
    D  entered values: D=0.35  fmt 0%
    E:G  entered values: E=2, F=1, G=1
    J  =sum(E71:G71)   <- as written in J71  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J71,$J$3:$J$11,0))   <- as written in K71  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C71="Excluded",K71*D71,0),"Not specified")   <- as written in L71  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.14
    I  EMPTY (no value, no formula)
[72] A="HKI" | B="Short-term anemia effects" | C="Excluded" | H="We have not done a detailed calculation of how much this could matter. It is currently excluded from our core CEA for similar reasons to why we exclude other kinds of morbidity: we do not expect short-term anemia effects to be the dominant effects of the relevant interventions, and they may apply to some extent to each of AMF, SMC, deworming, and vitamin A supplementation, so we have excluded the …" | M="-"
    D  entered values: D=0.15  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E72:G72)   <- as written in J72  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J72,$J$3:$J$11,0))   <- as written in K72  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C72="Excluded",K72*D72,0),"Not specified")   <- as written in L72  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.09
    I  EMPTY (no value, no formula)
[73] A="HKI" | B="Investment of income increases" | C="Excluded" | H="Guess would double income effect; evidence likely to be speculative; consistency with GD" | M="-"
    D  entered values: D=0.05  fmt 0%
    E:G  entered values: E=1, F=2, G=3
    J  =sum(E73:G73)   <- as written in J73  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J73,$J$3:$J$11,0))   <- as written in K73  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C73="Excluded",K73*D73,0),"Not specified")   <- as written in L73  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.03
    I  EMPTY (no value, no formula)
[74] A="HKI" | B="Vision benefits" | C="Excluded" | H="There seems to be strong evidence that VAS reduces the risk of night blindness and Bitot's spots. It is much less clear how often VAS progams may be expected to avert cases of total blindness. Additional rough notes on this topic here: https://docs.google.com/document/d/1wuZC00Llw3SpvNFGCadCHNFBSqwo4wU3Elu80n6Cl6k/edit?usp=sharing" | M="-"
    D  entered values: D=0.15  fmt 0%
    E:G  entered values: E=1, F=2, G=2
    J  =sum(E74:G74)   <- as written in J74  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J74,$J$3:$J$11,0))   <- as written in K74  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C74="Excluded",K74*D74,0),"Not specified")   <- as written in L74  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.075
    I  EMPTY (no value, no formula)
[75] A="HKI" | B="Benefits from other programs supported by our funding (e.g. deworming, immunizations)" | C="Excluded" | H="Seems to be happening; don't have a good sense of how much yet. At least in Guinea, Burkina Faso, and Mali (countries where HKI supported VAS programs in 2018), worm burdens among preschool-aged children may be low enough that including the impacts of deworming does not make much difference in HKI's overall cost-effectiveness. See this rough copy of our cost-effectiveness analysis that incorporate…" | M="-"
    D  entered values: D=0.3  fmt 0%
    E:G  entered values: E=2, F=2, G=2
    J  =sum(E75:G75)   <- as written in J75  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J75,$J$3:$J$11,0))   <- as written in K75  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C75="Excluded",K75*D75,0),"Not specified")   <- as written in L75  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.18
    I  EMPTY (no value, no formula)
[76] A="HKI" | B="Interaction between VAS and vaccines" | C="Excluded" | H="Our write-up on the biological plausibility of an interaction between VAS and vaccines is here: https://docs.google.com/document/d/15N-fwdm08kIe0RdFYz8iXTYXwfezChwXvnMcIbr7xBM/edit?usp=sharing. Our best guess is that there would be a small positive effect size for this item. From our write-up: "...it is fairly plausible that VAS can enhance the beneficial nonspecific effects of vaccines in charity…" | M="Yes"
    D  entered values: D=0.05  fmt 0%
    E:G  entered values: E=1, F=1, G=1
    J  =sum(E76:G76)   <- as written in J76  (pattern 1 of 3 in this row)
        values: J=3
    K  =index($K$3:$K$11,MATCH(J76,$J$3:$J$11,0))   <- as written in K76  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.3
    L  =iferror(if(C76="Excluded",K76*D76,0),"Not specified")   <- as written in L76  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.015
    I  EMPTY (no value, no formula)
[77] A="HKI" | B="Effect on fertility" | C="Excluded" | D="?" | H="Excluded because very difficult to model as depends on population dynamics and controversial population ethics; evidence is contradictory and non-experimental; don't include anywhere else. Individuals who place weight on this should do so through subjective moral weights." | M="-"
    E:G  entered values: E=1, F=1, G=1
    J  =sum(E77:G77)   <- as written in J77  (pattern 1 of 3 in this row)
        values: J=3
    K  =index($K$3:$K$11,MATCH(J77,$J$3:$J$11,0))   <- as written in K77  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.3
    L  =iferror(if(C77="Excluded",K77*D77,0),"Not specified")   <- as written in L77  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=Not specified
    I  EMPTY (no value, no formula)
[78] A="HKI" | B="Treatment costs averted from prevention" | C="Excluded" | H="Excluded for now but obviously a relevant effect which is feasible to model and could affect our judgement on the value of treatment vs. prevention. Seems particularly important for ART" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=3, F=2, G=1
    J  =sum(E78:G78)   <- as written in J78  (pattern 1 of 3 in this row)
        values: J=6
    K  =index($K$3:$K$11,MATCH(J78,$J$3:$J$11,0))   <- as written in K78  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.6
    L  =iferror(if(C78="Excluded",K78*D78,0),"Not specified")   <- as written in L78  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.06
    I  EMPTY (no value, no formula)
[79] A="HKI" | B="Marginal funding goes to lower priority areas" | C="Excluded" | H="When a country program is already receiving substantial funds, it is likely that additional funds will be used to cover lower priority areas. Even though HKI and UNICEF are officially supporting different regions, it makes the most sense to think of the impact of our funding to HKI as enabling an additional VAS campaign to occur *in the whole country* each year. In 2017, at least one VAS campaign …" | M="Yes"
    D  entered values: D=0  fmt 0%
    E:G  entered values: E=2, F=1, G=2
    J  =sum(E79:G79)   <- as written in J79  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J79,$J$3:$J$11,0))   <- as written in K79  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C79="Excluded",K79*D79,0),"Not specified")   <- as written in L79  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[80] J="HKI adjustment factor"
    L  =1+sum(iferror(L69:L79,0))   <- as written in L80  fmt 0.00%
        values: L=1.59
[81] B="Cash"
[82] A="Cash" | B="Immediate consumption benefit" | C="Included" | H="Main effect; strong evidence" | M="-"
    E:G  entered values: E=3, F=3, G=3
    J  =sum(E82:G82)   <- as written in J82  (pattern 1 of 3 in this row)
        values: J=9
    K  =index($K$3:$K$11,MATCH(J82,$J$3:$J$11,0))   <- as written in K82  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.9
    L  =iferror(if(C82="Excluded",K82*D82,0),"Not specified")   <- as written in L82  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[83] A="Cash" | B="Investment of income increases" | C="Included" | H="Big effect; relies on guesses of ROI" | M="-"
    E:G  entered values: E=2, F=2, G=1
    J  =sum(E83:G83)   <- as written in J83  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J83,$J$3:$J$11,0))   <- as written in K83  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C83="Excluded",K83*D83,0),"Not specified")   <- as written in L83  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0
    I  EMPTY (no value, no formula)
[84] A="Cash" | B="Changes in PPP and exchange rates" | C="Excluded" | H="Unlikely to have large effect" | M="-"
    D  entered values: D=-0.1  fmt 0%
    E:G  entered values: E=3, F=2, G=2
    J  =sum(E84:G84)   <- as written in J84  (pattern 1 of 3 in this row)
        values: J=7
    K  =index($K$3:$K$11,MATCH(J84,$J$3:$J$11,0))   <- as written in K84  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.7
    L  =iferror(if(C84="Excluded",K84*D84,0),"Not specified")   <- as written in L84  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=-0.07
    I  EMPTY (no value, no formula)
[85] A="Cash" | B="Developmental effects" | C="Excluded" | H="No strong evidence on this specifically" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=1, F=2, G=2
    J  =sum(E85:G85)   <- as written in J85  (pattern 1 of 3 in this row)
        values: J=5
    K  =index($K$3:$K$11,MATCH(J85,$J$3:$J$11,0))   <- as written in K85  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.5
    L  =iferror(if(C85="Excluded",K85*D85,0),"Not specified")   <- as written in L85  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.05
    I  EMPTY (no value, no formula)
[86] A="Cash" | B="Reduced morbidity" | C="Excluded" | H="Do children in households that receive cash transfers have better access to health care and experience less morbidity? No strong evidence on this suggesting large effects that we're aware of." | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=1, F=2, G=1
    J  =sum(E86:G86)   <- as written in J86  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J86,$J$3:$J$11,0))   <- as written in K86  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C86="Excluded",K86*D86,0),"Not specified")   <- as written in L86  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.04
    I  EMPTY (no value, no formula)
[87] A="Cash" | B="Child mortality effects" | C="Excluded" | H="No strong evidence on this specifically" | M="-"
    D  entered values: D=0.1  fmt 0%
    E:G  entered values: E=1, F=2, G=1
    J  =sum(E87:G87)   <- as written in J87  (pattern 1 of 3 in this row)
        values: J=4
    K  =index($K$3:$K$11,MATCH(J87,$J$3:$J$11,0))   <- as written in K87  (pattern 2 of 3 in this row)  fmt 0%
        values: K=0.4
    L  =iferror(if(C87="Excluded",K87*D87,0),"Not specified")   <- as written in L87  (pattern 3 of 3 in this row)  fmt 0.00%
        values: L=0.04
    I  EMPTY (no value, no formula)
[88] J="Cash adjustment factor"
    L  =1+sum(iferror(L82:L87,0))   <- as written in L88  fmt 0.00%
        values: L=1.06
[89] B="Cross-cutting / Structural"
[90] B="Leverage/Funging" | C="Included" | H="Very big effect but difficult to model well"
    E:G  entered values: E=1, F=2, G=3
[91] B="Long-term funging (does it displace government funding in the long term?)" | C="Excluded" | D="?" | H="Very difficult to model well; have not seen strong evidence on this"
    E:G  entered values: E=0, F=0, G=1
[92] B="Long-term funging (does it deter private actors, e.g., bednet manufacturers from creating local businesses)" | C="Excluded" | D="?" | H="Very difficult to model well; have not seen strong evidence on this"
    E:G  entered values: E=0, F=0, G=1
[93] B="Other flow-through effects" | C="Excluded" | D="?" | H="Extremely difficult to model well; read more at https://blog.givewell.org/2013/05/15/flow-through-effects/"
    E:G  entered values: E=1, F=0, G=1
[94] B="Subjective reported well-being" | C="Excluded" | D="?" | H="Ultimately, we care about increasing the well-being of beneficiaries. In our current cost-effectiveness analysis, we use improvements in health and consumption as proxies for well-being because (i) Most studies we rely on do not collect subjective reported well-being data, (ii) We have not yet addressed the difficult conceptual question of how to incorporate subjective reported well-being into our…"
    E:G  entered values: E=1, F=2, G=1
```
