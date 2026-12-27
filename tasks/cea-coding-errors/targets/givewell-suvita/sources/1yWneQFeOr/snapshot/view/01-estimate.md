# Estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This spreadsheet is an update to previous reasoning we have published (see reasoning here and original values here). We update these values when investigating grants to these locations. New rows and columns are highlighed in orange."
[2] B="Burkina Faso" | C="Chad (SMC)" | D="Chad (LLINs)" | E="Reasoning" | F="DRC" [note] | G="Guinea" | H="Malawi" | I="Nigeria (AMF LLINs, PMI states)" | J="Reasoning" | K="Nigeria (AMF LLINs, GF states)" | L="Reasoning" | M="Nigeria (SMC, overall)" | N="Nigeria (SMC, first $15m)" | O="Nigeria (SMC, last $10m)" | P="Reasoning" | Q="Nigeria (SMC, Oyo)" [note] | R="Nigeria (SMC, FCT)" [note] | S="Uganda" | T="Togo" | U="Reasoning"
[3] A="Priors"
[4] A="Probability that Global Fund [and PMI] spending would replace AMF costs" | B:C="-" | E="Calculation" | F="N/A" | J="Calculation" | L="Calculation" | M:R="-" | U="Calculation"
    D  =sum(D8:D11)   <- as written in D4  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.2
    G:H,S:T  entered values: G=0.2, H=0.2, S=0.2, T=0.2  fmt 0%
    I,K  =sum(I8:I10)   <- as written in I4  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.15, K=0.2
[5] A="Probability that Global Fund [and PMI] spending would replace Malaria Consortium costs" | D:I="-" | K="-" | P="Calculation" | Q:R="N/A" | S:T="-"
    B:C,M  entered values: B=0.25, C=0.25, M=0.25  fmt 0%
    N:O  =SUM(N8:N11)   <- as written in N5  fmt 0%
        values: N=0.25, O=0.25
    J,L  EMPTY (no value, no formula)
[7] A="Considerations that were informally informing priors, with guess of contribution to priors"
[8] A="Global funding gaps are relatively small (though GiveWell-funded SMC is a large portion of overall SMC)" | E="Copied from other AMF adjustments" | F="N/A" | J="Copied from other countries for nets." | L="Copied from other countries for nets." | P="Copied from previous adjustment. There was a large reduction in the Nigeria gap from 2019 to 2020 (https://www.givewell.org/charities/malaria-consortium#GlobalNeed), but this was already captured in our prior." | Q:R="N/A" | U="Copied from other countries for nets."
    B:D,G:I,K,M:O,S:T  entered values: B=0.3, C=0.3, D=0.4, G=0.4, H=0.4, I=0.4, K=0.4, M=0.3, N=0.3, O=0.3, S=0.4, T=0.4  fmt 0%
[9] A="Surveys show major gaps in LLIN coverage" | B:C="-" | E="Copied from other AMF adjustments" | F="N/A" | J="This is -5% compared to other countries. WHO’s World Malaria Report 2019 reports that roughly 57% of the population at risk for malaria in sub-Saharan Africa had access to ITNs in 2018; in Nigeria this figure was a bit lower, under 50%. (https://www.who.int/publications/i/item/9789241565721)" | L="Copied from other countries for nets." | M:O="-" | Q:R="N/A" | U="Copied from other countries for nets."
    D,G:I,K,S:T  entered values: D=-0.1, G=-0.1, H=-0.1, I=-0.15, K=-0.1, S=-0.1, T=-0.1  fmt 0%
    P  EMPTY (no value, no formula)
[10] A="AMF as funder of last resort" | B:C="-" | E="Copied from other AMF adjustments" | F="N/A" | J="Copied from other countries." | L="Copied from other countries." | M:O="-" | Q:R="N/A" | U="Copied from other countries."
    D,G:I,K,S:T  entered values: D=-0.1, G=-0.1, H=-0.1, I=-0.1, K=-0.1, S=-0.1, T=-0.1  fmt 0%
    P  EMPTY (no value, no formula)
[11] A="Other funders taking over philanthropically-funded areas in SMC" | D:I="-" | K="-" | P="Copied from previous adjustment." | Q:R="N/A" | S:T="-"
    B:C,M:O  entered values: B=-0.05, C=-0.05, M=-0.05, N=-0.05, O=-0.05  fmt 0%
    J,L  EMPTY (no value, no formula)
[13] A="Newly added considerations, with percentage point update on priors"
[14] A="Malaria funding has been increasing" | E="Copied from other Chad adjustment" | F="N/A" | J="AMF's support will go to states where PMI works. PMI funding has stayed about the same since 2017 (https://www.pmi.gov/about/pmi-annual-report-2020). However, there have been periodic increases in PMI's funding, and the new Biden administration has signaled renewed commitment to international engagement, leading us to believe that a funding increase is possible." | L="From this document, pg. 4" | P="Copied from previous adjustment, with a slight increase for the last $10m to account for the possibility of increased PMI funding. Reasoning: PMI funding has stayed about the same since 2017 (https://www.pmi.gov/about/pmi-annual-report-2020). However, there have been periodic increases in PMI's funding, and the new Biden administration has signaled renewed commitment to international engagement, l…" | Q:R="N/A" | U="This is -10% compared to previous Togo adjustment. We've learned that a large part of the increase in the Global Fund malaria allocation is going to health systems strengthening work and is highly unlikely to be reallocated to malaria needs."
    B:D,G:I,K,M:O,S:T  entered values: B=0.2, C=0.15, D=0.15, G=0.05, H=0.1, I=0.1, K=0.1, M=0, N=0.1, O=0.15, S=0.1, T=0.2  fmt 0%
[15] A="Global Fund allocations are more dynamic than we realized" | E="There will be a gap left over after AMF's funding, which could suggest that we should weigh this consideration less heavily than we would if we were fully filling a gap. However, we would expect that with additional funding, the Global Fund would also prioritize covering the areas that will be covered due to AMF's funding. We think these considerations roughly cancel each other out and have copied…" | F="N/A" | J="AMF's support will go to states where PMI works. We don't expect these states to receive Global Fund funding." | L="This is -5% compared to other countries. AMF's support will go to states where the Global Fund works, where a mis-quantification during the country application process has left a funding gap for 2022-23. Our understanding from the NMEP is that the Global Fund will reallocate funding to fill the 2023 gap but cannot do so in time to fill the 2022 gap. We have also heard that the first round of Globa…" | P="Copied from previous adjustment, with a slight decrease for the first $15m and a substantial increase for the last $10m. Reasoning: we weigh this consideration more heavily for a situation that requires less funding from the Global Fund." | Q:R="N/A" | U="This is +5% compared to previous Togo adjustment. We have heard that the first round of Global Fund portfolio optimization is set to occur in early 2022 and that the 2023 LLIN campaign gaps will be a high priority."
    B:D,G:I,K,M:O,S:T  entered values: B=0.15, C=0.15, D=0.15, G=0.15, H=0.15, I=0, K=0.1, M=0.05, N=0.1, O=0.3, S=0.15, T=0.2  fmt 0%
[16] A="Other funders are taking AMF and Malaria Consortium in account" | E="This is -5% compared to other countries. AMF has not supported distributions in Chad before, so it seems less likely that the Global Fund took funding from AMF into account prior to recent discussions." | F="N/A" | J="This is -5% compared to other countries. AMF has not supported distributions in Nigeria before, so it seems less likely that PMI took funding from AMF into account prior to recent discussions." | L="This is -5% compared to other countries. AMF has not supported distributions in Global-Fund supported states in Nigeria before, so it seems unlikely that the NMEP/Global Fund took funding from AMF into account prior to recent discussions. Additionally, our understanding is that this gap is the result of a mis-quantification during the country application process—in other words, the Global Fund did…" | P="Copied from previous adjustment. No difference between tranches because all room for more funding is in areas Malaria Consortium will have supported since 2021 (https://docs.google.com/spreadsheets/d/12dIOJZSHmkdTlNEFISBZXLC5OjjSmAtr_z1CkY0X2bA/edit#gid=1729841067)." | Q:R="N/A" | U="This is +5% compared to previous Togo adjustment. AMF's support is mentioned in Togo's most recent application to the Global Fund (https://data.theglobalfund.org/investments/documents/TGO)."
    B:D,G:I,K,M:O,S:T  entered values: B=0.15, C=0.15, D=0.1, G=0.15, H=0.15, I=0.1, K=0.1, M=0.2, N=0.15, O=0.15, S=0.15, T=0.2  fmt 0%
[17] A="More funding leads to more room for funding" | E="Copied from other AMF adjustments" | F="N/A" | J="Copied from other countries." | L="Copied from other countries." | P="Copied from previous adjustment, with a slight decrease for the last $10m. Reasoning: We weight this consideration more heavily for Nigeria, where room for more funding includes newly-eligible areas and the addition of 5th cycle (https://docs.google.com/spreadsheets/d/12dIOJZSHmkdTlNEFISBZXLC5OjjSmAtr_z1CkY0X2bA/edit#gid=1729841067). We also weigh this consideration more heavily for the "end" of a…" | Q:R="N/A" | U="Copied from other countries."
    B:D,G:I,K,M:O,S:T  entered values: B=-0.15, C=-0.15, D=-0.15, G=-0.15, H=-0.15, I=-0.15, K=-0.15, M=-0.1, N=-0.15, O=-0.2, S=-0.15, T=-0.15  fmt 0%
[18] A="AMF is relatively thoughtful about crowding out others, but less so for DRC" | B:C="-" | E="Copied from other AMF adjustments; our impression from our conversations with AMF and from the materials they have shared is that they are being similarly thoughtful about the gap in Chad." | F="N/A" | J="We've set this at 0% because we have not thought deeply about this consideration for this particular opportunity." | L="We've set this at 0% because we have not thought deeply about this consideration for this particular opportunity." | M:O="-" | Q:R="N/A" | U="Copied from other countries. AMF has shared a detailed gap analysis spreadsheet with us for Togo."
    D,G:I,K,S:T  entered values: D=-0.05, G=-0.05, H=-0.05, I=0, K=0, S=-0.05, T=-0.05  fmt 0%
    P  EMPTY (no value, no formula)
[19] A="DRC may be relatively underfunded" | B:E="-" | F="N/A" | I="-" | K="-" | M:O="-" | Q:R="N/A" | T="-"
    G:H,S  entered values: G=0, H=0, S=0  fmt 0%
    J,L,P  EMPTY (no value, no formula)
[20] A="Nigeria may be relatively underfunded" | D:H="-" | J="Copied from other Nigeria column. Malaria Consortium notes that for LLINs in Nigeria, "Although a number of ITN distribution campaigns have been implemented over the past decade, the coverage level remains low in some areas and varies greatly between states. Resource constraint is the main challenge as large number of ITNs are required to cover the country, which is the most populous in Africa. IT…" | L="Copied from other Nigeria column. Malaria Consortium notes that for LLINs in Nigeria, "Although a number of ITN distribution campaigns have been implemented over the past decade, the coverage level remains low in some areas and varies greatly between states. Resource constraint is the main challenge as large number of ITNs are required to cover the country, which is the most populous in Africa. IT…" | P="Copied from previous adjustment, with a slight increase for the last $10m. Reasoning: we weigh this consideration less heavily for a situation that requires less funding from the Global Fund." | Q:R="N/A" | S:T="-"
    B:C,I,K,M:O  entered values: B=0, C=0, I=-0.15, K=-0.15, M=-0.15, N=-0.15, O=-0.1  fmt 0%
[21] A="Impact on net spending 2021-23, under AMF proposal" | B:H="-" | J="If AMF commits funding, PMI will spend roughly the same amount in 2021-23 on net distributions as it would have under the counterfactual (source is an unpublished budget shared by AMF); the effect of AMF's funding in that time period will be to increase the number of nets delivered." | L="N/A; the Global Fund malaria allocation to Nigeria has already been made for the 2021-23 period." | M:O="-" | Q:R="N/A" | S:T="-"
    I,K  entered values: I=0, K=0  fmt 0%
[22] A="Impact on net spending 2024, under AMF proposal" | B:H="-" | J="If 2024 distributions are moved up to 2023, funding that PMI would have spent in 2024 is freed up (source is an unpublished budget shared by AMF). It is possible that some amount of the freed-up funding may be spent on less cost-effective uses." | L="N/A; 2024 is after the current Global Fund grant cycle." | M:O="-" | Q:R="N/A" | S:T="-"
    I,K  entered values: I=0.15, K=0  fmt 0%
[24] A="New values"
[25] A="Probability that Global Fund and PMI spending would replace AMF costs" | B:C="-" | E="Calculation" | J="Calculation" | L="Calculation" | M:O="-" | U="Calculation"
    D  =sum(D4,D14:D18)   <- as written in D25  (pattern 1 of 3 in this row)  fmt 0%
        values: D=0.4
    F  entered values: F=0.25  fmt 0%
    G:H,S:T  =sum(G4,G14:G19)   <- as written in G25  (pattern 2 of 3 in this row)  fmt 0%
        values: G=0.35, H=0.4, S=0.4, T=0.6
    I,K  =sum(I4,I14:I22)   <- as written in I25  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.2, K=0.2
    P:R  EMPTY (no value, no formula)
[26] A="Probability that Global Fund and PMI spending would replace Malaria Consortium costs" | D:I="-" | K="-" | P="Calculation" | S="-" | U="Calculation"
    B:C,M  =sum(B5,B14:B17,B20)   <- as written in B26  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.6, C=0.55, M=0.25
    N:O  =SUM(N5,N14:N22)   <- as written in N26  (pattern 2 of 3 in this row)  fmt 0%
        values: N=0.3, O=0.55
    Q:R  entered values: Q=0.3, R=0.2  fmt 0%
    T  =sum(B5,T14:T17,T20)   <- as written in T26  (pattern 3 of 3 in this row)  fmt 0%
        values: T=0.7
    J,L  EMPTY (no value, no formula)
```
