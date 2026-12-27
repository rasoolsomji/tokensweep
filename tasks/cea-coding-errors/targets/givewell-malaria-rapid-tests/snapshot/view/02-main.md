# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="type" | C="Nigeria" | D="Comments"
[2] A="Overall CE (pulled from below)"
    C  =C155   <- as written in C2  fmt 0
        values: C=13.54545547
[3] A="Costs per person reached"
[4] A="Total grant budget" | B="input" | D="Includes 8% CHAI overhead on top of commodity costs."
    C  entered values: C=842000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[5] A="Budget for RDTs" | B="calc" | D="$750,000 in test costs plus $30,000 for shipping and customs clearance = $780,000. Source: CHAI, Malaria case management commodity shortages and mitigation opportunities, July 7 (unpublished)."
    C  =C4/1.08   <- as written in C5  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=779629.6296
[6] A="Cost per mRDT, unadjusted" | B="input" | D="CHAI plans to purchase 3 million RDTs with the $780,000 in commodity funding. Source: CHAI, Malaria case management commodity shortages and mitigation opportunities, July 7 (unpublished)."
    C  entered values: C=0.26  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
[7] A="Adjustment for wastage/inefficiencies" | B="input" | D="GiveWell guesstimate"
    C  entered values: C=0.15  fmt 0%
[8] A="Cost per mRDT, adjusted" | B="calc"
    C  =C6*(1+C7)   <- as written in C8  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
        values: C=0.299
[9] A="Cost per ACT treatment" | B="input" | D="GiveWell guesstimate. Rough average of AL treatment costs from Global Fund Antimalarial medicines Reference Price List"
    C  entered values: C=0.45  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
[10] A="Total number of fever cases reached with mRDTs" | B="calc"
    C  =C5/C8   <- as written in C10  fmt #,##0
        values: C=2607456.955
[12] A="Program composition"
[13] A="Malaria prevalence"
[14] A="... among children under 5" | B="input" | D="Source: GBD 2021"
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C1, 'GBD 2021'!F:F="Rate")/100000   <- Google-only formula recovered from the export wrapper, as in C14; the stored result is all the export keeps  fmt 0%
        values: C=0.25212744
[15] A="... among people over the age of 14" | B="input" | D="Source: GBD 2021. There's no data for the 5+ age group in the client portal, so I calculated their prevalence by giving 30% weight to the the 5-14 group, 10% to the 15-19 group and the remaining 60% to the 20+ group."
    C  =(0.3* FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="5 to 14", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C1, 'GBD 2021'!F:F="Rate") + 0.1*FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="15 to 19", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C1, 'GBD 2021'!F:F="Rate") + 0.6*FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="20 and above", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C1, 'GBD 2021'!F:F="Rate"))/100000   <- Google-only formula recovered from the export wrapper, as in C15; the stored result is all the export keeps  fmt 0%
        values: C=0.205041078
[16] A="Adjustment for higher malaria prevalence in treatment-seeking population" | B="input" | D="Source: GiveWell guesstimate. It seems plausible that prevalence would be significantly higher in the treatment-seeking population than in the population at large, but the magnitude of the difference is highly uncertain. We looked at three sources to triangulate this: - , test positivity was 41% in the control and 48% in the treatment group, suggesting that true prevalence was close to 45% (see he…"
    C  entered values: C=0.5  fmt 0%
[18] A="Program composition"
[19] A="% of children under 5" | B="input" | D="Source: Results from implementer pilot (shared with GiveWell, unpublished). Note: This seems to be lower than the share of under 5s in the population at large (~19% according to city-facts.com - total population estimated at 8m, of which 1.5m are under 5.)"
    C  entered values: C=0.14  fmt 0%
[20] A="% of children aged 5-14" | B="input" | D="Results from Kaduna pilot. This seems to be lower than what the population at large looks like (~27%, according to city-facts.com)"
    C  entered values: C=0.11  fmt 0%
[21] A="% of people over the age of 14" | B="calc"
    C  =1-sum(C19:C20)   <- as written in C21  fmt 0%
        values: C=0.75
[23] A="Number of malaria cases seeking treatment in PMRs"
[24] A="number of children under 5" | B="calc"
    C  =C19*C$10   <- as written in C24  fmt #,##0
        values: C=365043.9737
[25] A="number of children aged 5-14" | B="calc"
    C  =C20*C$10   <- as written in C25  fmt #,##0
        values: C=286820.2651
[26] A="number of people over the age of 14" | B="calc"
    C  =C21*C$10   <- as written in C26  fmt #,##0
        values: C=1955592.716
[28] A="Number of true malaria cases seeking treatment at facilities"
[29] A="... among children under 5" | B="calc"
    C  =C14*(1+C$16)*C24   <- as written in C29  fmt #,##0
        values: C=138056.4039
[30] A="... among people over the age of 5" | B="calc"
    C  =C15*(1+C$16)*SUM(C25:C26)   <- as written in C30  fmt #,##0
        values: C=689680.1626
[32] A="Number of true non-malaria cases"
[33] A="... among children under 5" | B="calc"
    C  =C24-C29   <- as written in C33  fmt #,##0
        values: C=226987.5699
[34] A="... among people over 5" | B="calc"
    C  =sum(C25:C26)-C30   <- as written in C34  fmt #,##0
        values: C=1552732.819
[36] A="Counterfactual treatment scenario"
[37] A="Rate of presumptive treatment of febrile cases with ACTs" | B="input" | D="GiveWell guesstimate informed by Bruxvoort et al. 2017 figure 2 left-hand panel (without mRDT interventions column). The rates of presumptive ACT treatment range from 20-100%. We guess that 70-90% of febrile cases are given presumptive malaria treatment in government facilities and that the highest rates of presumptive treatment occur in rural settings with limited healthcare access and higher per…"
    C  entered values: C=0.7  fmt 0%
[38] A="Rate of presumptive treatment of febrile cases with antibiotics" | B="input" | D="GiveWell guesstimate informed by Bruxvoort et al. 2017 figure 3 left-hand panel (without mRDT interventions column)."
    C  entered values: C=0.4  fmt 0%
[40] A="Estimated effectiveness of ACTs used in program, for malaria cases" | B="input" | D="Source: Our CEA of RDT/ACT subsidy programs"
    C  entered values: C=0.84  fmt 0%
[41] A="Estimated effectiveness of ACTs used in program, for non-malaria cases" | B="input" | D="GiveWell guesstimate"
    C  entered values: C=0  fmt 0%
[43] A="Rate of non-malaria febrile illness treatment" | B="input" | D="We use the rate of antibiotic prescribing as a stand-in for the overall rate of non-malaria febrile treatment as we think that most of the time febrile patients treated for conditions other than malaria will receive antibiotics. This is a highly uncertain guess. There are other drugs beyond antibiotics that can and do get used for febrile cases (ex. antipyretics) but the results from Bruxvoort et …"
    C  =C38   <- as written in C43  fmt 0%
        values: C=0.4
[44] A="Efficacy of non-malaria febrile illness treatment (relative mortality reduction)" | B="input" | D="GiveWell guesstimate. There will be a lot of variation in how efficacious treaments are for the range of potential non-malaria conditions but this is meant to be a central estimate. We think most non-malarial patients who get some treatment will get empirical treatment that's partially effective rather than targeted treatment that's highly effective. There are real benefits for the minority who ne…"
    C  entered values: C=0.1  fmt 0%
[46] A="RDT use scenario"
[48] A="Rate of ACT treatment for patients with positive mRDT" | B="input" | D="Simple average of panel B, figure 1 in Burchett et al. 2017 (Adherence to positive mRDT results (% of patients with a positive mRDT who did receive ACTs) based on 24 cases from 9 studies."
    C  =AVERAGE(0.44,0.44,0.65,0.66,0.69,0.74,0.76,0.76,0.77,0.77,0.78,0.79,0.81,0.85,0.85,0.87,0.89,0.93,0.94,0.98,0.98,0.98,1,1)   <- as written in C48  fmt 0%
        values: C=0.8054166667
[49] A="Rate of ACT treatment for patients with negative mRDT" | B="input" | D="Simple average of panel C, figure 1 in Burchett et al. 2017 (Adherence to negative mRDT results (% of patients with a negative mRDT who did NOT receive ACTs) based on 28 cases from 10 studies."
    C  =1-AVERAGE(0.27,0.47,0.49,0.5,0.54,0.56,0.57,0.65,0.65,0.7,0.76,0.77,0.77,0.77,0.81,0.82,0.85,0.87,0.9,0.9,0.92,0.95,0.96,0.97,0.97,0.99,0.99,0.99,1)   <- as written in C49  fmt 0%
        values: C=0.2289655172
[51] A="Rate of antibiotic prescribing to patients with positive mRDT" | B="input" | D="Hopkins et al. 2017 "Antibiotics were prescribed to 40% (35 505/89 719) of patients with a positive test result and to 69% (39 400/57 080) of those with a negative result.""
    C  entered values: C=0.4  fmt 0%
[52] A="Rate of antibiotic prescribing to patients with negative mRDT" | B="input" | D="Hopkins et al. 2017 "Antibiotics were prescribed to 40% (35 505/89 719) of patients with a positive test result and to 69% (39 400/57 080) of those with a negative result.""
    C  entered values: C=0.69  fmt 0%
[54] A="Estimated effectiveness of ACTs used in program, for treating malaria cases" | B="input" | D="Source: Our CEA of RDT/ACT subsidy programs"
    C  entered values: C=0.84  fmt 0%
[55] A="Estimated effectiveness of ACTs used in program, for non-malaria cases" | B="input" | D="GiveWell guesstimate."
    C  entered values: C=0  fmt 0%
[57] A="Rate of non-malaria febrile illness treatment" | B="input" | D="GiveWell guesstimate. We use the rate of antibiotic prescribing as a stand-in for the overall rate of non-malaria febrile treatment. This is a highly uncertain guess. There are other drugs beyond antibiotics that can and do get used for febrile cases (ex. antipyretics) but the results from Bruxvoort et al. 2017 suggest the rates of use of other medications is low (see section 'Prescription of othe…"
    C  =C52   <- as written in C57  fmt 0%
        values: C=0.69
[58] A="Efficacy of non-malaria febrile illness treatment (relative mortality reduction)" | B="input" | D="GiveWell guesstimate. There will be a lot of variation in how efficacious treaments are for the range of potential non-malaria conditions but this is meant to be a central estimate. We think most non-malarial patients who get some treatment will get empirical treatment that's partially effective rather than targeted treatment that's highly effective. There are real benefits for the minority who ne…"
    C  entered values: C=0.1  fmt 0%
[60] A="Burden and Outcomes"
[61] A="Malaria burden"
[62] A="Empirical case-fatality rate, IHME estimates"
[63] A="... among children under 5" | B="input" | D="GBD 2021"
    C  =CFRs!B79   <- as written in C63  fmt 0.00%
        values: C=0.00416674549
[64] A="... among people over 5" | B="input" | D="GBD 2021"
    C  =CFRs!B99   <- as written in C64  fmt 0.00%
        values: C=0.00247017228
[65] A="Empirical case-fatality rate, WHO estimates"
[66] A="... among children under 5" | B="input" | D="World Malaria Report 2024, West Africa"
    C  =CFRs!B80   <- as written in C66  fmt 0.00%
        values: C=0.004548540376
[67] A="... among people over 5" | B="input" | D="World Malaria Report 2024, West Africa"
    C  =CFRs!B100   <- as written in C67  fmt 0.00%
        values: C=0.00132336417
[68] A="Weight on IHME estimates" | B="input" | D="GiveWell guesstimate. We place more weight on IHME because it's state-specific, while WHO data is for all of West Africa"
    C  entered values: C=0.7  fmt 0%
[69] A="Weight on WHO estimates" | B="input" | D="GiveWell guesstimate."
    C  =1-C68   <- as written in C69  fmt 0%
        values: C=0.3
[70] A="Adjustment for indirect deaths" | B="input" | D="GiveWell guesstimate. We think that malaria control interventions have a larger impact on all-cause mortality than on malaria-specific mortality. For example, malaria can increase the risk of mortality associated with malnutrition or other infectious diseases. We're very uncertain what the exact magnitude of this adjustment should be. For our ITN CEA we use 0.75 as our baseline (more on that here)…"
    C  entered values: C=0.5
[71] A="Case-fatality rate (at population level, incl indirect deaths)"
[72] A="... among children under 5" | B="calc" | D="This calculation assumes that incidence and disease mortality are relatively stable and most deaths occur the same year that people get infected (which seems true for malaria). This number already accounts for the fact that some people with malaria already do receive effective treatment (which would be reflected in IHME's malaria mortality estimates), and therefore should not be confused with an u…"
    C  =(C63*C$68+C66*C$69)*(1+C$70)   <- as written in C72  fmt 0.00%
        values: C=0.006421925933
[73] A="... among people over 5" | B="calc" | D="Note: IHME data suggests that CFRs are generally much higher for very old people (see here), but incidence is quite low for these older groups. This "average" CFR for the entire over 5 group thus implicitly assumes that older infected individuals are not disproportionally likely to seek care for their infection."
    C  =(C64*C$68+C67*C$69)*(1+C$70)   <- as written in C73  fmt 0.00%
        values: C=0.003189194771
[74] A="Current treatment levels"
[75] A="Average efficacy of real-world ACTs" | B="input" | D="GiveWell guesstimate based on Rathmes et al 2020, Fig 1"
    C  entered values: C=0.75  fmt 0%
[76] A="Share of malaria cases with access to effective treatment" | B="input" | D="Source: MAP data explorer."
    C  entered values: C=0.4756  fmt 0%
[77] A="Untreated case-fatality rate (incl. indirect deaths)"
[78] A="... among children under 5" | B="calc" | D="Calculation sense-checked with data here. Nigeria (1.13% for under 5s) itself seems to be close to the average in SSA (1.19%). CFRs are a major source of uncertainty for this grant."
    C  =C72/(1-C$76*C$75)   <- as written in C78  fmt 0.00%
        values: C=0.009982785533
[79] A="... among people over 5" | B="calc"
    C  =C73/(1-C$76*C$75)   <- as written in C79  fmt 0.00%
        values: C=0.004957554439
[81] A="Malaria deaths averted (counterfactual scenario)"
[82] A="... among children under 5" | B="calc"
    C  =C29*C78*C37*C40   <- as written in C82  fmt #,##0
        values: C=810.3742332
[83] A="... among people over 5" | B="calc"
    C  =C30*C79*C37*C40   <- as written in C83  fmt #,##0
        values: C=2010.446648
[85] A="Malaria deaths averted (RDT use scenario)"
[86] A="... among children under 5" | B="calc"
    C  =C29*C78*C48*C54   <- as written in C86  fmt #,##0
        values: C=932.4127338
[87] A="... among people over 5" | B="calc"
    C  =C30*C79*C48*C54   <- as written in C87  fmt #,##0
        values: C=2313.210339
[89] A="Malaria deaths counterfactually averted"
[90] A="... among children under 5" | B="calc"
    C  =C86-C82   <- as written in C90  fmt #,##0
        values: C=122.0385006
[91] A="... among people over 5" | B="calc"
    C  =C87-C83   <- as written in C91  fmt #,##0
        values: C=302.7636916
[93] A="Non-malaria disease burden"
[94] A="CFR of non-malaria cases"
[95] A="CFR among under 5s" | B="calc" | D="GiveWell guesstimate. We are highly unsure what the precise CFR is for the relevant non-malaria febrile illnesses that patients may present with. We believe that the non-malaria illnesses likely have a lower CFR than malaria, but this is speculative. We also think that the under-5 and over-5 CFRs would be different but haven't attempted to estimate the differences here."
    C  entered values: C=0.0025  fmt 0.00%
[96] A="CFR among over 5s" | B="calc" | D="GiveWell guesstimate. We are highly unsure what the precise CFR is for the relevant non-malaria febrile illnesses that patients may present with. We believe that the non-malaria illnesses likely have a lower CFR than malaria, but this is speculative. We also think that the under-5 and over-5 CFRs would be different but haven't attempted to estimate the differences here."
    C  entered values: C=0.0025  fmt 0.00%
[98] A="Non-malaria deaths averted (counterfactual)"
[99] A="... among children under 5" | B="calc"
    C  =C33*C95*C43*C44   <- as written in C99  fmt #,##0
        values: C=22.69875699
[100] A="... among people over 5" | B="calc"
    C  =C34*C96*C43*C44   <- as written in C100  fmt #,##0
        values: C=155.2732819
[102] A="Non-malaria deaths averted (RDT use scenario)"
[103] A="... among children under 5" | B="calc"
    C  =C33*C95*C57*C58   <- as written in C103  fmt #,##0
        values: C=39.1553558
[104] A="... among people over 5" | B="calc"
    C  =C34*C96*C57*C58   <- as written in C104  fmt #,##0
        values: C=267.8464113
[106] A="Non-malaria deaths counterfactually averted"
[107] A="... among children under 5"
    C  =C103-C99   <- as written in C107  fmt #,##0
        values: C=16.45659881
[108] A="... among people over 5"
    C  =C104-C100   <- as written in C108  fmt #,##0
        values: C=112.5731294
[110] A="Net deaths averted by mRDTs (malaria and non-malaria)"
[111] A="... among children under 5" | B="calc"
    C  =C107+C90   <- as written in C111  fmt #,##0
        values: C=138.4950994
[112] A="... among people over 5" | B="calc"
    C  =C108+C91   <- as written in C112  fmt #,##0
        values: C=415.3368209
[114] A="Moral weights"
[115] A="Moral weight for averting the death of"
[116] A="... children under 5" | B="input" | D="Source: GiveWell's moral weights and discount rate. See more on how we derive these figures here."
    C  entered values: C=116.2526158  fmt 0
[117] A="... people over the age of 5" | B="input" | D="Source: GiveWell's moral weights and discount rate. See more on how we derive these figures here."
    C  entered values: C=73.19140463  fmt 0
[118] A="Total units of value for under 5 deaths averted" | B="calc"
    C  =C116*C111   <- as written in C118  fmt #,##0
        values: C=16100.41758
[119] A="Total units of value for over 5 deaths averted" | B="calc"
    C  =C117*C112   <- as written in C119  fmt #,##0
        values: C=30399.08532
[120] A="Cost per death averted" | B="calc"
    C  =C4/SUM(C111:C112)   <- as written in C120  fmt "$"#,##0
        values: C=1520.316849
[121] A="Units of value generated per dollar spent" | B="calc"
    C  =SUM(C118,C119)/C4   <- as written in C121  fmt 0.0000
        values: C=0.05522506282
[122] A="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | B="input" | D="Source: GiveWell standard input. See more on this parameter here."
    C  entered values: C=0.0033545  fmt 0.000
[123] A="Initial cost-effectiveness estimate" | B="calc" | D="Note: We measure cost-effectiveness in multiples of our benchmark. See on how we assess cost-effectiveness here."
    C  =C121/C122   <- as written in C123  fmt 0
        values: C=16.46297893
[125] A="% of units of value coming from"
[126] A="...malaria deaths averted" | B="calc"
    C  =(C90*C116+C91*C117)/(C118+C119)   <- as written in C126  fmt 0%
        values: C=0.7816641579
[127] A="...non-malaria deaths averted" | B="calc"
    C  =(C107*C116+C108*C117)/(C118+C119)   <- as written in C127  fmt 0%
        values: C=0.2183358421
[129] A="Income effects"
[130] A="Number of cases counterfactually treated among children under 5" | B="feed"
    C  =(C48-C37)*C29   <- as written in C130  fmt #,##0
        values: C=14553.44591
[131] A="Number of cases counterfactually treated among children aged 5-14" | B="feed"
    C  =C25*C15*(1+C16)*(C48-C37)   <- as written in C131  fmt #,##0
        values: C=9299.321184
[132] A="Increase in annual income per malaria case averted among people under age 15" | B="input" | D="Source: GiveWell's CEA of insecticide-treated net (ITN) distributions. See more on how we derived these estimates here."
    C  entered values: C=0.0058088  fmt 0.00%
[133] A="Adjusted increase in ln(income) per malaria case averted among people under age 15" | B="calc"
    C  =ln(1+C132)-ln(1)   <- as written in C133  fmt 0.000
        values: C=0.005791993972
[134] A="Average number of years between getting treated and the beginning of long-term benefits" | B="input" | D="Source: GiveWell's CEA of insecticide-treated net (ITN) distributions. See more on how we derived these estimates here."
    C  entered values: C=10
[135] A="Discount rate for future benefits" | B="input" | D="Source: GiveWell's CEA of insecticide-treated net (ITN) distributions. See more on how we derived these estimates here."
    C  entered values: C=0.04  fmt 0%
[136] A="Discounted increase in ln(income) per malaria case averted among people under age 15" | B="calc"
    C  =C133/(1+C135)^C134   <- as written in C136  fmt 0.000
        values: C=0.003912863593
[137] A="Expected number of years long-term benefits of receivign proper treatment will last" | B="input" | D="Source: GiveWell's CEA of insecticide-treated net (ITN) distributions. See more on how we derived these estimates here."
    C  entered values: C=40
[138] A="Present value of individual lifetime benefits per malaria case averted among people under age 15" | B="calc"
    C  =pv(C135,C137,-C136,0,1)   <- as written in C138  fmt #,##0.00
        values: C=0.08054428131
[139] A="Multiplier for resource sharing within households" | B="input" | D="Source: GiveWell's CEA of insecticide-treated net (ITN) distributions. See more on how we derived these estimates here."
    C  entered values: C=2
[140] A="Present value of total lifetime benefits per malaria case averted among people under age 15" | B="calc"
    C  =C138*C139   <- as written in C140  fmt 0.00
        values: C=0.1610885626
[141] A="Present value of increase in units of annual ln(income) among people under age 5" | B="calc"
    C  =C130*C$140   <- as written in C141  fmt #,##0
        values: C=2344.393683
[142] A="Present value of increase in units of annual ln(income) among people age 5 to 14" | B="calc"
    C  =C131*C$140   <- as written in C142  fmt #,##0
        values: C=1498.014283
[143] A="Total present value of increase in units of annual ln(income) among people under age 15" | B="calc"
    C  =sum(C141:C142)   <- as written in C143  fmt #,##0
        values: C=3842.407966
[144] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | B="input" | D="Source: GiveWell's moral weights and discount rate. See more on how we derive these figures here."
    C  =1/ln(2)   <- as written in C144  fmt 0.00
        values: C=1.442695041
[145] A="Units of value for long-term income increases" | B="calc"
    C  =C144*C143   <- as written in C145  fmt #,##0
        values: C=5543.422917
[147] A="Supplemental adjustments"
[148] A="Adjustment for income effects" | B="calc"
    C  =C145/SUM(C118:C119)   <- as written in C148  fmt 0%
        values: C=0.1192146705
[149] A="Adjustment for additional program benefits and downsides" | B="supp" | D="Source: GW adjustments. For this analysis, we've averaged the adjustments used in our cost-effectiveness models of other programs rather than attempting to model them directly."
    C  ='GW adjustments'!B26   <- as written in C149  fmt 0%
        values: C=0.3918541667
[150] A="Adjustment for grantee-level factors" | B="supp" | D="We use a -40% adjustment here because CHAI told us they believe there's a 60% chance they can make the delivery of RDT happen in time for the September resupply cycle, which implies a 40% probability that this doesn't happen in time. We think this probability of success captures the most relevant grantee-level factors."
    C  entered values: C=-0.4  fmt 0%
[151] A="Adjustment for leverage" | B="supp" | D="Source: GW adjustments. For this analysis, we've averaged the adjustments used in our cost-effectiveness models of other programs rather than attempting to model them directly."
    C  ='GW adjustments'!B28   <- as written in C151  fmt 0%
        values: C=-0.03002236165
[152] A="Adjustment for funging" | B="supp" | D="Source: GW adjustments. For this analysis, we've averaged the adjustments used in our cost-effectiveness models of other programs rather than attempting to model them directly."
    C  ='GW adjustments'!B29   <- as written in C152  fmt 0%
        values: C=-0.1681534213
[153] A="Adjustment for preserving ACT stocks" | B="supp" | D="Source: ACT stock savings. We've taken two distinct approaches to estimate the value of preserving ACT stocks through RDT usage. Both are highly speculative and it's unclear which approach is more valid so we've taken the average of the adjustments the two approaches imply."
    C  =average('ACT stock savings'!$C24,'ACT stock savings'!$C57)   <- as written in C153  fmt 0%
        values: C=0.09786172196
[155] A="Final CE estimate" | B="calc" | D="Note: We measure cost-effectiveness in multiples of our benchmark. See on how we assess cost-effectiveness here."
    C  =C123*(1+C148)*(1+C149)*(1+C150)*(1+SUM(C151:C152))*(1+C153)   <- as written in C155  fmt 0
        values: C=13.54545547
```
