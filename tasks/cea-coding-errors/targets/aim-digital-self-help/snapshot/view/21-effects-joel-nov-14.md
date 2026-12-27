# Effects (Joel Nov 14)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effects"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="Lebanon - WHO Step-by-Step Trials" | H="India - Task-Shifted Interventions" | I="Indonesia - Digital Interventions" | J="Sub-Saharan Africa" | K="Global Average (Conservative)" | L="Geo6" | M="Geo7" | N="Geo8" | O="Geo9" | P="Geo10"
[3] A="Effect 1: Direct depression symptom reduction (primary pathway)"
[4] A="Effect size" | B="Weighted average DALY reduction per participant enrolled (Intention-to-Treat basis): RESPONSE DISTRIBUTION (WHO Step-by-Step Lebanon Trial, N=569): • Full remission (21.0%): PHQ-9 <5 → DW 0.396 → 0.000 = 0.21 × 0.396 × 1 year = 0.0832 DALYs averted per year • Treatment response, non-remission (16.1% = 37.1% total response - 21.0% remission): ≥50% symptom reduction → DW 0.396 → 0.198 (50% reduction…" | C="EFFECT SIZE EVIDENCE FROM META-ANALYSES AND TRIALS: PRIMARY META-ANALYSES: • Karyotaki et al. (2021) JAMA Psychiatry - 39 RCTs, 8,107 participants - Guided iCBT: MD=-0.8 PHQ-9 points vs unguided - Response rates: 48% guided vs 37% unguided - Adherence: 76% guided vs 54% unguided • Plessen et al. (2024/25) - Multiverse meta-analysis, 125 RCTs, 32,733 participants - Pooled effect: g=0.43 (95% CI: 0.…" | D="SOURCES: Karyotaki 2021 JAMA Psychiatry (IPD network MA) Plessen 2024/25 (multiverse MA) Kim 2023 (80 RCTs, 12,070 LMIC participants) Fu 2020 Lancet Psychiatry (22 studies) Cuijpers 2022 (WHO Step-by-Step)" | E="DALY / Year"
    F  =F23   <- as written in F4  fmt #,##0.00
        values: F=0.12331321
    G:K  entered values: G=0.55, H=0.45, I=0.27, J=0.6, K=0.14
[5] A="Disability Weight of Moderate Depression" | B="IHME, GBD, 2023 Disability Weights" | C="IHME Global Burden of Disease 2023 - Moderate depression" | D="GBD 2023 disability weights (Lancet 2023)" | E="DALY / Year"
    F  ='GBD Weights 2023'!D1120   <- as written in F5  fmt #,##0.000
        values: F=0.3961870202
    G:K  entered values: G=0.396, H=0.396, I=0.396, J=0.396, K=0.396
[6] A="1.1 Effect in Treatment Group" | C="WHO Step-by-Step Lebanon RCT (Cuijpers et al. 2022): • 20.8% remission (PHQ-9 <5) vs 4.9% control • OR=5.1 (95% CI: 2.8-9.6) • NNT=6 for remission" | D="Cuijpers et al. 2022, WHO/UNHCR trial"
[7] A="Full Remission in the treatment group? Question: How did this compare the number of people in remission in the control group?" | B="• Full remission (21.0%): PHQ-9 <5 → DW 0.396 → 0.000 = 0.21 × 0.396 × 1 year = 0.0832 DALYs averted per year" | C="WHO Step-by-Step Lebanon RCT: • 37.1% response (≥50% reduction) vs 13.3% control • OR=3.8 (95% CI: 2.5-6.0) • NNT=4 for response Note: Includes the 21% who achieved remission" | D="Cuijpers et al. 2022, n=569"
    F  =average(G7,I7)   <- as written in F7  fmt 0%
        values: F=0.429
    G:K  entered values: G=0.208, H=0.2, I=0.65, J=0.25, K=0.21
[8] A="Incremental Remission: Percent of people in treatment group that had treatment response (defined as >50% improvement in symptoms)" | B="• Treatment response, non-remission (16.1% = 37.1% total response - 21.0% remission): ≥50% symptom reduction → DW 0.396 → 0.198 (50% reduction) = 0.161 × 0.198 × 1 year = 0.0319 DALYs averted per year" | C="Calculation" | L="CHECK IF THESE ARE INCREMENTAL REMISSION OR TOTAL."
    F  =average(G8,I8)   <- as written in F8  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.2315
    G  =0.371-G7   <- as written in G8  (pattern 2 of 2 in this row)
        values: G=0.163
    H:K  entered values: H=0.35, I=0.3, J=0.4, K=0.371
[9] A="Percent of people in treatment group that had partial response (defined as >25% improvement in symptoms?)" | B="• Partial response (20-30% estimated): 25-49% symptom reduction → DW 0.396 → 0.297 (25% reduction conservative) = 0.25 × 0.099 × 1 year = 0.0248 DALYs averted per year" | C="EXACT CALCULATION: Remission (21%): 0.21 × 0.396 × 1.00 = 0.0832 Response-only (16%): 0.16 × 0.396 × 0.50 = 0.0317 Partial (25%): 0.25 × 0.396 × 0.25 = 0.0248 No response (37%): 0.37 × 0.396 × 0.00 = 0.0000 TOTAL = 0.140 DALYs/year" | M="CALCULATED IN OVERALL EFFECT SIZE FOR PEOPLE IN TREATMENT GROUP BUT IGNORES CONTROL GROUP"
    F  =average(G9,I9)   <- as written in F9  fmt 0%
        values: F=0.25
    G:K  entered values: G=0.25, H=0.25, I=0.25, J=0.2, K=0.25
[10] A="Effect size measured in % reduction in symptoms - without taking into account control group" | M="effect size must include control group, not just treatment, as otherwise it ignores there is a control group"
    F  =average(G10,I10)   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.240471
    G:K  =(G7*G5*1)+(G8*G5*0.5)+(G9*G5*0.25)   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.139392, H=0.17325, I=0.34155, J=0.198, K=0.181368
[11] A="Percent of people in treatment group with no response (no improvements in symptoms)" | B="• Non-response (43%): no meaningful change = 0 DALYs averted" | C="Internal validity: 0% discount applied Rationale based on quality assessment: • High-quality RCTs (pre-registered, ITT analysis) • Cochrane risk of bias: Low to moderate • Validated measures (PHQ-9, GAD-7) • Adequate sample sizes • However, inherent limitations: - Unable to blind participants (expectancy effects) - High attrition (25-46% typical) - Self-report measures predominate Conservative est…"
    F  entered values: F=0.43  fmt 0%
    G  entered values: G=0  fmt 0.00%
    H:K  entered values: H=0, I=0, J=0, K=0
[12] A="1.2 Effect in Control Group" | C="External validity: 0% discount applied Strong generalizability evidence: • Effects consistent across 13+ countries • Similar results in diverse populations: - Refugees (Lebanon) - General population (multiple countries) - Rural/urban settings - Various income levels • Cultural adaptation improves but doesn't determine success • LMIC effects comparable or larger than HIC No adjustment needed given …"
[13] A="Full Remission in the Control group" | B="• Full remission (21.0%): PHQ-9 <5 → DW 0.396 → 0.000 = 0.21 × 0.396 × 1 year = 0.0832 DALYs averted per year" | C="Data input" | L="CHECK WHAT THE GROUPS IN REMISSION HAD: in control group, what percentage had full remission? take into account" | M="ADD IN DATA ON FULL REMISSION OK!" | N="Eventually DALY per year is what we get out of this. takes into account both control and treatment effect size."
    F  =average(G13:K13)   <- as written in F13  fmt 0%
        values: F=0.2415
    G,I  entered values: G=0.049, I=0.434
    H  EMPTY (no value, no formula)
[14] A="Percent of people in Control group that had treatment response (defined as >50% improvement in symptoms)" | L="CAN USE SMD"
    F  =G14   <- as written in F14  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.084
    G  =0.133-G13   <- as written in G14  (pattern 2 of 2 in this row)
        values: G=0.084
[15] A="Percent of people in Control group that had partial response (defined as >25% improvement in symptoms?)"
[16] A="Percent of people in Control group with no response (no improvements in symptoms)" | C="EFFECT DURATION - META-ANALYTIC EVIDENCE: • Mamukashvili-Delau 2023: Effects strong at 6-8 months (SMD=-0.59), fade after • Karyotaki 2021: Guided advantage disappears by 12 months • Ekers 2014: BA effects persist at 6-9 months (SMD=-0.35) • Alber 2023: Internet BA non-significant at 6 months • Cuijpers meta-analyses: 70-75% annual retention typical ESTIMATES: • Conservative: 1 year (minimum demon…" | D="Multiple meta-analyses, see description"
    F  entered values: F=2.5  fmt 0%
[17] A="1.3 Difference between Treatment and Control"
[18] A="Full remission, difference between treatment and control" | C="Calculation"
    F  =F7-F13   <- as written in F18  fmt 0%
        values: F=0.1875
[19] A="Treatment Response, difference between treatment and control" | C="Calculation"
    F  =F8-F14   <- as written in F19  fmt 0%
        values: F=0.1475
[20] A="Partial Response, difference between treatment and control" | C="Calculation"
    F  =F9-F15   <- as written in F20  fmt 0%
        values: F=0.25
[21] A="No Response, difference between treatment and control" | C="Calculation"
    F  =100%-SUM(F18:F20)   <- as written in F21  fmt 0%
        values: F=0.415
[22] A="1.4 Overall Effect size"
[23] A="Effect Size - DALY per year per person treated, on average" | B="Calculation = Percent of people in full remission * 100% decrease in DALY burden of Mod Depression + Percent of people with 50% improvements in symtpoms * 50% decrease in DALY burden of Mod Depression + Percent of people with partial response (25% improvement in symptoms) * 20% decrease in DALY burden of Mod Depression" | C="Calculation" | E="DALY/ Year"
    F  =(F18*F5)+(F19*F5*50%)+(F20*F5*20%)   <- as written in F23  fmt #,##0.000
        values: F=0.12331321
[25] A="Internal validity adjustment [Suggest range 0% to -80%, e.g. -40%]" | B="No internal validity discount applied. Conservative response rates (37% vs potentially higher in well-resourced implementations) and cautious duration assumptions (2 years vs potentially 3-5) already incorporate prudent adjustments. Applying additional research-practice gap discounts would be double-counting. WHO Lebanon trial quality high with ITT analysis." | C="No discount - high-quality RCT evidence"
    F  entered values: F=0  fmt 0%
[26] A="External validity adjustment [Suggest range +40% to -80%, e.g. -10%]" | B="No external validity discount applied. Strong cross-cultural evidence base (13 LMIC countries, g=-0.89), successful India pilot (Kaya Guides), Indonesia RCT, and behavioral activation's delivery-mode robustness support direct application of Lebanon findings to Indian context with proper cultural adaptation. Conservative base assumptions (40% completion vs potentially higher, 2-year duration vs pot…" | C="No discount - effects consistent across 13+ LMICs"
    F  entered values: F=0  fmt 0%
[27] A="Adjusted effect size" | B="=Effect size * (1+Internal validity adjustment) * (1+External validity adjustment)" | C="Calculation"
    F  =F23*(1+F25)*(1+F26)   <- as written in F27  fmt #,##0.00
        values: F=0.12331321
[28]
    F  =F13*F16   <- as written in F28  fmt 0%
        values: F=0.60375
[29] A="Effect 1: Direct depression symptom reduction (primary pathway)"
[30] A="[informed input] Effect duration" | B="Effect duration: 2.5 years average RATIONALE: Effects from behavioral activation and brief psychotherapy persist 2-5 years based on meta-analytic evidence, with gradual decay (approximately 75% retention annually). Conservative estimate of 2.5 years balances: SUPPORTING EVIDENCE: • WHO Step-by-Step Lebanon: effects maintained/strengthening at 3 months - SMD 0.48 at 8 weeks → 0.61 at 3 months - Sug…" | C="Effect duration: 2.5 years (base case) Evidence: • Effects maintained at 3-6 months (multiple studies) • Limited 12-month data shows maintenance • Psychotherapy meta-analyses: ~70-75% retention annually • Conservative estimate: 1 year • Optimistic estimate: 4 years" | D="WHO trials, meta-analytic extrapolation" | E="Years"
    F  entered values: F=2.5  fmt #,##0.0
[31] A="[guess input]"
[32] A="[calculation]" | E="Years"
    F  =F30   <- as written in F32  fmt #,##0.0
        values: F=2.5
[34] A="Interim result"
[35] C="Data input" | E="DALY"
    A  ="Impact per "&'Assumptions & Guidance'!B6&" per year"   <- as written in A35
        values: A=Impact per Person treated per year
[36]
    F  =F28   <- as written in F36  fmt 0%
        values: F=0.60375
[37] A="Timing of effect"
[38] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" | B="Effects realized in year of intervention. Some participants show immediate improvement during 5-week program, with sustained benefits over subsequent months." | C="Effects realized during intervention year" | D="WHO Lebanon trial: effects at 8 weeks post-intervention with maintenance/strengthening at 3 months" | E="Year"
    F  entered values: F=1
[39] A="Delay on impact starting from intervention date [Suggest: 0]" | B="Zero delay - participants begin benefiting during the 5-week intervention period. Effects measured at 8 weeks (post-intervention) and 3 months." | C="No delay - benefits begin during 5-week intervention" | D="WHO Lebanon trial timeline: 5-week intervention, assessment at 8 weeks and 3 months" | E="Year"
    F  entered values: F=0
[40] A="Number of years to reach at-scale delivery/policy implementation" | B="From tractability & counterfactuals tab" | C="Subjective estimation"
    F  ='Tractability & Counterfactuals'!F7   <- as written in F40  fmt #,##0.00
        values: F=5
[41] B="If impact is ongoing -> = impact per year / discount rate If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Total DALYs averted per participant over 2.5-year effect duration"
    A  ="Value of impact in year of intervention (discounted), per "&'Assumptions & Guidance'!B6   <- as written in A41  (pattern 1 of 4 in this row)
        values: A=Value of impact in year of intervention …
    E  ='Assumptions & Guidance'!B7   <- as written in E41  (pattern 2 of 4 in this row)
        values: E=DALY
    F  =F27*F30   <- as written in F41  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: F=0.3082830251
    G  =fv(-'Assumptions & Guidance'!B10,F30,F41)   <- as written in G41  (pattern 4 of 4 in this row)  fmt #,##0.00
        values: G=-0.7626340488
    D  EMPTY (no value, no formula)
[42] B="SUMMARY: Effect Sizes by Evidence Source"
[43] A="Costs/Disbenefits to beneficiaries" | B="Study/Meta-Analysis" | C="N" | D="Setting" | E="Effect Size" | F="Notes"
[44] B="Karyotaki 2021 (JAMA)" | C="8,107" | D="12 countries" | E="g=0.63 guided, 0.34 unguided" | F="IPD network meta-analysis"
    A  ="Health disbenefits per "&$B$25&" per year"   <- as written in A44
        values: A=Health disbenefits per No internal valid…
[45] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" | B="Plessen 2024/25" | C="32,733" | D="Global" | E="g=0.43 pooled" | F="Multiverse meta-analysis"
[46] B="Kim 2023" | C="12,070" | D="LMICs" | E="g=-0.61" | F="Digital interventions"
[47] B="COMPREHENSIVE EVIDENCE SUMMARY TABLE" | C="569" | D="Refugees" | E="SMD=0.48-0.61" | F="Primary trial evidence"
[48] A="Total impact per person per year"
[49] B="Meta-Analysis/Trial" | C="N" | D="Population" | E="Effect Size" | F="Source"
    A  ="Total net "&'Assumptions & Guidance'!B7&" per "&'Assumptions & Guidance'!B6&" per year"   <- as written in A49
        values: A=Total net DALY per Person treated per ye…
[51] B="MAJOR META-ANALYSES:"
[52] B="Karyotaki 2021" | C="8,107" | D="12 countries" | E="g=0.63 guided, 0.34 unguided" | F="JAMA Psychiatry"
[53] B="Plessen 2024/25" | C="32,733" | D="Global" | E="g=0.43 (0.16-0.74)" | F="Multiverse analysis"
[54] B="Kim 2023" | C="12,070" | D="LMICs only" | E="g=-0.61 (-0.78 to -0.44)" | F="Comprehensive review"
[55] B="Fu 2020" | C="~5,000" | D="MICs" | E="SMD=-0.83, NNT=3" | F="Lancet Psychiatry"
[56] B="Mamukashvili-Delau 2023" | C="1,946" | D="Long-term" | E="SMD=-0.43 at 6-8mo" | F="Systematic review"
[57] B="Weisel/Moshe 2021" | C="15,530" | D="Global" | E="g=0.63 guided vs 0.34" | F="Psychological Bulletin"
[59] B="SPECIFIC TRIALS:"
[60] B="WHO Step-by-Step Lebanon" | C="569" | D="Syrian refugees" | E="SMD=0.48-0.61" | F="Cuijpers 2022"
[61] B="Lebanon general population" | C="680" | D="Lebanese" | E="SMD=0.71" | F="Parallel trial"
[62] B="Indonesia GAF-ID" | C="313" | D="Indonesian" | E="ES=0.27 at 6mo" | F="Arjadi et al."
[63] B="Zimbabwe Friendship Bench" | C="573" | D="Zimbabwean" | E="RR=0.28, 3x reduction" | F="Chibanda 2016 JAMA"
[64] B="India HAP" | C="495" | D="Indian" | E="Significant disability reduction" | F="Patel 2017 Lancet"
[65] B="India MANAS" | C="2,796" | D="Indian" | E="RR=1.22 recovery" | F="Patel 2010 BMJ"
[67] B="BEHAVIORAL ACTIVATION:"
[68] B="Ekers 2014" | C="1,524" | D="26 RCTs" | E="SMD=-0.74, NNT=2.5" | F="Meta-analysis"
[69] B="Alber 2023" | C="3,274" | D="Internet BA" | E="SMD=-0.49" | F="12 RCTs"
[70] B="Cuijpers 2023" | C="819" | D="BA trials" | E="g=0.85 (0.56 low bias)" | F="22 RCTs"
[72] B="KEY FINDING:"
[73] B="Guidance nearly doubles effectiveness" | E="85% increase" | F="Consistent across all MAs"
```
