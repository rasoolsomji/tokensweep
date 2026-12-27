# Non-CMAM benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Somalia Banadir, Gedo, Lower Shabelle" | C="Sources" | D="Notes"
[2] A="Treatment effects"
[3] A="Reduction in malaria mortality from treatment" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column E ("Reduction in mortality risk from treatment"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269" | D="Mortality reduction estimates from this BOTEC might be on the high side, so they are adjusted downward by 25%."
    B  =70%*75%   <- as written in B3  fmt 0%
        values: B=0.525
[4] A="Reduction in diarrhea mortality from treatment" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column E ("Reduction in mortality risk from treatment"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269" | D="Mortality reduction estimates from this BOTEC might be on the high side, so they are adjusted downward by 25%."
    B  =60%*75%   <- as written in B4
        values: B=0.45
[5] A="Reduction in pneumonia mortality from treatment" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column E ("Reduction in mortality risk from treatment"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269" | D="Mortality reduction estimates from this BOTEC might be on the high side, so they are adjusted downward by 25%."
    B  =60%*75%   <- as written in B5  fmt 0%
        values: B=0.45
[6] A="Reduction in mortality from treatment for other under-5 illnesses" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column E ("Reduction in mortality risk from treatment"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269" | D="Mortality reduction estimates from this BOTEC might be on the high side, so they are adjusted downward by 25%."
    B  =60%*75%   <- as written in B6  fmt 0%
        values: B=0.45
[7] A="Reduction in mortality from neonatal care" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column E ("Reduction in mortality risk from treatment"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269" | D="Mortality reduction estimates from this BOTEC might be on the high side, so they are adjusted downward by 25%."
    B  =20%*75%   <- as written in B7  fmt 0%
        values: B=0.15
[8] A="Reduction in mortality from skilled delivery" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column E ("Reduction in mortality risk from treatment"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269" | D="Mortality reduction estimates from this BOTEC might be on the high side, so they are adjusted downward by 25%."
    B  =20%*75%   <- as written in B8  fmt 0%
        values: B=0.15
[10] A="Additional children treated"
[11] A="Total additional children treated for malaria" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell)"
    B  entered values: B=250
[12] A="Total additional children treated for diarrhea" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell)"
    B  entered values: B=4876  fmt #,##0
[13] A="Total additional children treated for pneumonia" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell)"
    B  entered values: B=8180  fmt #,##0
[14] A="Total additional children treated for other illnesses" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell)"
    B  entered values: B=24059  fmt #,##0
[15] A="Total additional skilled delivery, u5" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell)" | D="We divide the total beneficiaries of deliveries in half to count only the under 5s"
    B  =1695/2   <- as written in B15  fmt #,##0
        values: B=847.5
[16] A="Total additional neonatal, u5" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell)" | D="We divide the total beneficiaries of neonatal health services in half to count only the under 5s"
    B  =2152/2   <- as written in B16  fmt #,##0
        values: B=1076
[18] A="Counterfactual mortality"
[19] A="Mortality rate from untreated malaria" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column D ("Mortality rate, direct + indirect deaths from condition"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269"
    B  entered values: B=0.015  fmt 0.0%
[20] A="Mortality rate from untreated diarrhea" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column D ("Mortality rate, direct + indirect deaths from condition"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269"
    B  entered values: B=0.013  fmt 0.0%
[21] A="Mortality rate from untreated pneumonia" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column D ("Mortality rate, direct + indirect deaths from condition"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269"
    B  entered values: B=0.013  fmt 0.0%
[22] A="Mortality rate from u5 other" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column D ("Mortality rate, direct + indirect deaths from condition"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269"
    B  entered values: B=0.003  fmt 0.00%
[23] A="Mortality rate from u5 deliveries" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column D ("Mortality rate, direct + indirect deaths from condition"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269"
    B  entered values: B=0.03  fmt 0.00%
[24] A="Mortality rate from u5 neonatal" | C="GiveWell, BOTEC of ALIMA's Primary Healthcare and Malnutrition Treatment Program in North Cameroon, June 2025 (public), "Consultation type BOTEC" tab, column D ("Mortality rate, direct + indirect deaths from condition"): https://docs.google.com/spreadsheets/d/12Wv5Ti2HEOxDR1kpnsvcHg5TsNQhMBCwSLus4ywEBu8/edit?gid=2139838269#gid=2139838269"
    B  entered values: B=0.0317  fmt 0.00%
[26] A="Mortality reduction"
[27] A="Mortality reduction from ACT (artemisinin-based combination therapy) for malaria"
    B  =B19*B3   <- as written in B27  fmt 0.00%
        values: B=0.007875
[28] A="Mortality reduction from ORS (oral rehydration solution) for diarrhea"
    B  =B20*B4   <- as written in B28  fmt 0.00%
        values: B=0.00585
[29] A="Mortality reduction from amoxicillin for pneumonia"
    B  =B5*B21   <- as written in B29  fmt 0.00%
        values: B=0.00585
[30] A="Mortality reduction from u5 other"
    B  =B6*B22   <- as written in B30  fmt 0.00%
        values: B=0.00135
[31] A="Mortality reduction from u5 deliveries"
    B  =B8*B23   <- as written in B31  fmt 0.00%
        values: B=0.0045
[32] A="Mortality reduction from u5 neonatal"
    B  =B7*B24   <- as written in B32  fmt 0.00%
        values: B=0.004755
[33] A="Percent that would be treated anyway" | D="We assume this would be the same as for CMAM treatment, and our understanding that the other option for treatment (district health center) is far away and unlikely to provide treatment unless it is NGO-supported."
    B  =Caseload!H25   <- as written in B33  fmt 0%
        values: B=0.2286101717
[35] A="Mortality benefits"
[36] A="u5 deaths averted"
    B  =(B11*B27+B12*B28+B13*B29+B14*B30)*(1-B33)   <- as written in B36  fmt 0
        values: B=85.49004912
[37] A="u5 deaths averted, annualized"
    B  =B36*12/18   <- as written in B37  fmt 0
        values: B=56.99336608
[38] A="<6 mo deaths averted"
    B  =(B15*B31+B16*B32)*(1-B33)   <- as written in B38  fmt 0
        values: B=6.888611448
[39] A="<6 mo deaths averted, annualized"
    B  =B38*12/18   <- as written in B39  fmt 0
        values: B=4.592407632
[40] A="Units of value for u5 death averted" | C="GiveWell, "Moral Weights" (public: https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/moral-weights); exact values from GiveWell's internal moral weights workbook (unpublished)"
    B  entered values: B=118
[41] A="Units of value for <6 month death averted" | C="GiveWell, "Malnutrition treatment CEA, ALIMA Chad (Ngouri), 2025 renewal" (internal GiveWell spreadsheet, unpublished)"
    B  entered values: B=85  fmt 0
[42] A="Total units of value from 6-59 months"
    B  =B40*B37   <- as written in B42  fmt 0
        values: B=6725.217197
[43] A="Total units of value from <6 months"
    B  =B39*B41   <- as written in B43  fmt #,##0
        values: B=390.3546487
[45] A="Supplemental adjustments"
[46] A="Improper treatment"
    B  entered values: B=-0.1  fmt 0%
[47] A="Vaccination catch up" | D="Concern also supports vaccinations at each health facility"
    B  entered values: B=0.2  fmt 0%
[48] A="Other over-5 treatment"
    B  entered values: B=0.1  fmt 0%
[49] A="Development effects" | D="We assume that treatment for other illnesses would have development effects similar to CMAM"
    B  entered values: B=0.17  fmt 0%
[50] A="Total units of value after adjustments"
    B  =(1+sum(B46:B49))*sum(B42,B43)   <- as written in B50  fmt #,##0
        values: B=9748.333429
[52] A="Non-CMAM benefits as a percentage of CMAM benefits"
    B  =B50/'Simple CEA'!B59   <- as written in B52  fmt 0%
        values: B=0.1220373348
[54] A="Sense checks of consultation targets"
[55] A="Number of over-5 non-malaria consultations" | C="Concern Worldwide, "Concern Somalia-GW, Answers to Questions", July 3, 2025 (unpublished, shared with GiveWell)"
    B  entered values: B=73314  fmt #,##0
[56] A="Total consultations, Concern best guess"
    B  =sum(B11:B16,B55)   <- as written in B56  fmt #,##0
        values: B=112602.5
[57] A="Total consultations, annualized, Concern best guess"
    B  =B56*12/18   <- as written in B57  fmt #,##0
        values: B=75068.33333
[58] A="Total consultations in 2024, GW supported health facilities" | C="Concern Worldwide, "Concern Somalia-GW, H+N Services Facilities 3-July-2025" (unpublished)"
    B  entered values: B=137401  fmt #,##0
[59] A="Share of SAM caseload attributable to GW support" | D="See caseload tab for this estimate"
    B  =(Caseload!B2-Caseload!B3)/Caseload!B2   <- as written in B59  fmt 0%
        values: B=0.6782728331
[60] A="Total annual consultations attributable to GW support"
    B  =B59*B58   <- as written in B60  fmt #,##0
        values: B=93195.36554
[61] A="Ratio to Concern's best guess"
    B  =B60/B57   <- as written in B61  fmt 0%
        values: B=1.241473753
```
