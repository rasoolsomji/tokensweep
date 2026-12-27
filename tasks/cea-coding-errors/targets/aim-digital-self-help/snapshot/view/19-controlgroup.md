# ControlGroup

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Purpose of this tab: This was an attempt to see the overall effects in both treatment and control groups, measured in partial remission vs response vs full remision. However, this was not used in the final analysis due to incomplete data. Instead, we used the PHQ-9 to DALY conversion scale in tab "Conversion DW PHQ-9""
[2] A="Study/Country" | B="Population" | C="N (T/C)" | D="Measure" | E="Control Remission" | F="Control Response" | G="Treatment Remission" | H="Treatment Response" | I="Source" | J="Full citation"
[3] A="Cuijpers 2022 Lebanon" | B="Syrian refugees" | C="283/286" | D="PHQ-9" | I="PLOS Med 2022" | J="Cuijpers P, Heim E, Abi Ramia J, et al. Effects of a WHO-guided digital health intervention for depression in Syrian refugees in Lebanon: A randomized controlled trial. PLOS Medicine. 2022;19(6):e1004025."
    E:H  entered values: E=0.049, F=0.133, G=0.208, H=0.371  fmt 0.00%
[4] A="Williams 2013 UK" | B="Primary care" | C="101/102" | D="BDI-II" | E="36.4%*" | G="50.0%*" | I="PLOS One 2013" | J="Williams C, Wilson P, Morrison J, et al. Guided Self-Help Cognitive Behavioural Therapy for Depression in Primary Care: A Randomised Controlled Trial. PLOS One. 2013;8(1):e52735."
    F,H  entered values: F=0.245, H=0.426  fmt 0.00%
[5] A="Burchert 2024 Egypt" | B="Syrian refugees" | C="266/272" | D="HSCL-25" | E="15.8%**" | F:H="NR" | I="PLOS Med 2024" | J="Burchert S, Alkneme MS, Alsaod A, Cuijpers P, Heim E, Hessling J, et al. (2024) Effects of a self-guided digital mental health self-help intervention for Syrian refugees in Egypt: A pragmatic randomized controlled trial. PLoS Med 21(9): e1004460. https://doi.org/10.1371/journal.pmed.1004460"
[6] A="Rahman 2019 Pakistan" | B="Women" | C="306/306" | D="HADS" | E="NR" [note] | F="NR" | G:H="ES=0.58***" | I="Lancet 2019" | J="Rahman A, Khan MN, Hamdani SU, et al. Effectiveness of a brief group psychological intervention for women in a post-conflict setting in Pakistan: a single-blind, cluster, randomised controlled trial. The Lancet. 2019;393(10182):1733-1744."
[7] A="Heim 2021 Lebanon" | B="Mixed" | C="69/69" | D="PHQ-9" | E:H="NR" | J="Heim E, et al. Step-by-step: Feasibility randomised controlled trial of a mobile-based intervention for depression among populations affected by adversity in Lebanon. 2021."
    I  entered values: I=2021
[8] A="Additional Meta-Analysis Source" | E="NR = No remission rates reported" | J="Karyotaki E, et al. Internet-Based Cognitive Behavioral Therapy for Depression: A Systematic Review and Individual Patient Data Network Meta-analysis. JAMA Psychiatry. 2021;78(4):361-371."
    I  entered values: I=2021
[9] A="GBD Disability Weights:" | I="GBD 2019" | J="Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2019 (GBD 2019) Disability Weights. Seattle, United States of America: Institute for Health Metrics and Evaluation (IHME), 2020."
[11] A="Table 1: Multi-Country Control & Treatment Group Outcomes"
[13] A="Country/Study" | B="Full Remission in the Control group" | C="Response (>50%) - Percent of people in Control group that had treatment response (defined as >50% improvement in symptoms)" | D="Partial Response (>25%) - Percent of people in Control group that had partial response (defined as >25% improvement in symptoms?)" [note] | E="No Response - Percent of people in Control group with no response (no improvements in symptoms)" [note] | F="Notes"
[14] A="Lebanon (Cuijpers 2022)" | D="NOT REPORTED" | E="NOT REPORTED*" [note] | F="PHQ-9 based"
    B:C  entered values: B=0.049, C=0.133  fmt 0.00%
[15] A="UK (Williams 2013)" | B="36.4%**" [note] | D:E="NOT REPORTED" | F="BDI-II based, different timepoints"
    C  entered values: C=0.245  fmt 0.00%
[16] A="Egypt (Burchert 2024)" | B="15.8%***" [note] | C:E="NOT REPORTED" | F="HSCL-25 based"
[17] A="Lebanon (Heim 2021)" | B:E="NOT REPORTED" | F="High dropout prevented analysis"
[18] A="Pakistan (Rahman 2019)" | B:E="NOT REPORTED" | F="Only effect sizes reported"
[20] A="Table 2: Control Group Remission Rates by Region"
[22] A="Data Available" | B="Lebanon (Cuijpers)" | C="UK (Williams)" | D="Egypt (Burchert)"
[23] A="Remission/Recovery" | B="YES (4.9%)" | C="YES (36.4%)" | D="YES (15.8%)"
[24] A="Response (>50%)" | B="YES (13.3%)" | C="YES (24.5%)" | D="NO"
[25] A="Partial (>25%)" | B:D="NO"
[26] A="Mean Score Change" | B="YES" | C="NOT VERIFIED" | D="NO (different scale)"
[27] A="Dropout Rate" | B="YES (46.5%)" | C="NOT REPORTED" | D="YES (27%)"
[29] A="Table 3. Data Availability by Top 3 Relevant Papers"
[31] A="Conclusion: Use Cuijpers 2022 (4.9% control remission) for base case as it's the most relevant LMIC trial with complete data."
```
