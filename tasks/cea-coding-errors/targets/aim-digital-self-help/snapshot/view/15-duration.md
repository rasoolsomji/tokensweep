# Duration

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Purpose of this tab: We originally considered an effect duration of 2.5 years. However, after flagging concerns, Joel did some research and found the duration of effects were closer to 1 year."
[2] A="Follow-up Period" | B="Study" | C="Intervention Type" | D="Effect Size" | E="95% CI" | F="Significant?" | G="Sample Size" | H="Source/Notes"
[3] A="Post-treatment (8 weeks)" | B="Cuijpers 2022" | C="Guided Step-by-Step" | D="g=0.48" | E="0.26-0.70" | F="YES" | G="N=569" | H="PLOS Medicine 2022"
[4] A="3 months" | B="Cuijpers 2022" | C="Guided Step-by-Step" | D="g=0.61" | E="0.37-0.85" | F="YES" | G="N=569" | H="Effect INCREASED from post-tx"
[5] A="3 months" | B="Burchert 2024" | C="Self-guided Step-by-Step" | D="g=0.23" | E="Not provided" | F="YES" | G="N=538" | H="Much weaker without guidance"
[6] A="6 months" | B="Karyotaki 2021" | C="Guided iCBT meta-analysis" | D="MD=-1.1" | E="-1.7 to -0.5" | F="YES" | G="39 studies" | H="PHQ-9 points difference"
[7] A="6-8 months" | B="Mamukashvili-Delau 2023" | C="iCBT guided meta-analysis" | D="SMD=-0.59" | E="-0.95 to -0.23" | F="YES" | G="15 studies, n=1946" | H="Still moderate effect"
[8] A="6-9 months" | B="Cuijpers 2023" | C="CBT meta-analysis" | D="g=0.74" | E="Not provided" | F="YES" | G="409 trials" | H="Large meta-analysis"
[9] A="10-12 months" | B="Cuijpers 2023" | C="CBT meta-analysis" | D="g=0.49" | E="Not provided" | F="YES" | G="409 trials" | H="33% reduction from 6-9 months"
[10] A="12 months" | B="Karyotaki 2021" | C="Guided iCBT meta-analysis" | D="MD=-0.5" | E="-1.1 to 0.1" | F="BARELY" | G="39 studies" | H="Approaching non-significance"
[11] A=">12 months" | B="Mamukashvili-Delau 2023" | C="iCBT guided meta-analysis" | D="SMD=-0.12" | E="-0.27 to 0.04" | F="NO" | G="15 studies" | H="NOT SIGNIFICANT"
[13] A="Table 1: Primary Evidence on Effect Duration"
[15] A="Time Period" | B="Finding" | C="Study" | D="Sample" | E="Interpretation" | F="Source"
[16] A="12 months" | B="53% relapsed" | C="Richards 2016" | D="Low-intensity CBT" | E="Half lose gains within a year" | F="Cited in reports"
[17] A="24 months" | B="40-50% relapsed" | C="Vittengl 2007" | D="CBT responders" | E="Without maintenance treatment" | F="Cited in reports"
[18] A="Mean 4.4 years" | B="39% relapsed (95% CI: 29-50%)" | C="Steinert 2014" | D="11 RCTs" | E="Long-term follow-up" | F="Meta-analysis"
[19] A="2+ years" | B="53.1% vs 71.1% relapse" | C="Steinert 2014" | D="Therapy vs control" | E="Therapy better but still high relapse" | F="Meta-analysis"
[20] A="24+ months" | B="HR=0.24" | C="Zhang 2018" | D="CBT relapse prevention" | E="For preventing relapse ONLY, not acute treatment" | F="Meta-analysis"
[22] A="Table 2: Relapse & Long-Term Decay"
[24] A="Month" | B="% of Original Effect Retained" | C="Evidence Base" | D="Confidence Level" | E="Rationale"
[25] C="Post-treatment" | D="HIGH" | E="Direct trial data"
    A  entered values: A=0
    B  entered values: B=1  fmt 0%
[26] B="100-127%*" | C="Cuijpers 2022 shows increase" | D="HIGH" | E="*Unusual increase to g=0.61 from g=0.48"
    A  entered values: A=3
[27] C="Multiple meta-analyses" | D="HIGH" | E="Effects well-maintained"
    A  entered values: A=6
    B  entered values: B=1  fmt 0%
[28] C="Interpolated from data" | D="MODERATE" | E="Between 6-month and 12-month data"
    A  entered values: A=9
    B  entered values: B=0.75  fmt 0%
[29] C="Karyotaki 2021, Cuijpers 2023" | D="MODERATE" | E="Clear attenuation shown"
    A  entered values: A=12
    B  entered values: B=0.5  fmt 0%
[30] C="Extrapolated" | D="LOW" | E="No direct evidence"
    A  entered values: A=15
    B  entered values: B=0.25  fmt 0%
[31] B="10-15%" | C="Extrapolated" | D="LOW" | E="Approaching zero"
    A  entered values: A=18
[32] B="0-5%" | C="Extrapolated" | D="VERY LOW" | E="No evidence for persistence"
    A  entered values: A=24
[33] A="30 (2.5 years)" | C="No evidence" | D="NONE" | E="No guided self-help data exists"
    B  entered values: B=0  fmt 0%
[35] A="Table 3: Calculated Effect Decay Pattern"
[37] A="Scenario" | B="Duration" | C="Decay Pattern" | D="Evidence Support" | E="Use Case" | F="Justification"
[38] A="Very Conservative" | B="6 months" | C="Immediate drop to 0" | D="Some support" | E="Sensitivity analysis" | F="Mamukashvili shows non-sig at 12m"
[39] A="Conservative" | B="12 months" | C="Linear: 100% to 0" | D="STRONG" | E="RECOMMENDED BASE CASE" | F="Best evidence alignment"
[40] A="Moderate" | B="18 months" | C="Exponential: half-life 6 months" | D="Limited" | E="Sensitivity analysis" | F="Reasonable extrapolation"
[41] A="Optimistic" | B="24 months" | C="Slow linear decay" | D="Weak" | E="Upper bound only" | F="No direct evidence"
[42] A="Unrealistic" | B="30 months (2.5 years)" | C="Any pattern" | D="NONE" | E="DO NOT USE" | F="No evidence whatsoever"
[44] A="Table 4: Model Recommendations"
[46] A="Finding" | B="Implication" | C="Evidence Strength" | D="Impact on CEA"
[47] A="Effects maintained 6 months" | B="Can claim full benefit for 6 months" | C="STRONG" | D="Supports short-term effectiveness"
[48] A="Effects decay 50% by 12 months" | B="Must model decay after 6 months" | C="MODERATE-STRONG" | D="Reduces DALYs averted"
[49] A="No significance after 12 months" | B="Cannot claim benefits beyond 1 year" | C="STRONG" | D="Limits cost-effectiveness"
[50] A="Guided >> Self-guided" | B="Must specify weekly guidance" | C="STRONG" | D="Critical for implementation"
[51] A="53% relapse at 1 year" | B="Even responders lose gains" | C="MODERATE" | D="Affects long-term projections"
[52] A="No data beyond 18 months" | B="Cannot justify 2.5 years" | C="DEFINITIVE" | D="Must revise duration assumption"
[54] A="Table 5: Key Comparisons & Conclusions"
[56] A="Claim" | B="Evidence For" | C="Evidence Against" | D="Verdict"
[57] A="Effects last 6 months" | B="Multiple meta-analyses" | C="None" | D="SUPPORTED"
[58] A="Effects last 12 months" | B="Some evidence but weakening" | C="Approaching non-significance" | D="PARTIALLY SUPPORTED"
[59] A="Effects last 18 months" | B="None directly" | C="Relapse rates suggest decay" | D="NOT SUPPORTED"
[60] A="Effects last 24 months" | B="None for guided self-help" | C="40-50% relapse rates" | D="NOT SUPPORTED"
[61] A="Effects last 30 months" | B="ZERO evidence" | C="No trials with this follow-up" | D="REJECT"
[63] A="Tab 6: Why 2.5 Years is NOT Supported"
[65] A="FINAL RECOMMENDATION" | C="Use 12 months with linear decay (100% at 0-6 months, 50% at 12 months, 0% at 18 months)"
```
