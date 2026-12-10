# LLINs estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This spreadsheet is an update to previous reasoning we have published (see reasoning here and original values here). We update these values when investigating grants to these locations."
[2] B="Chad" | C="Reasoning" | D="DRC" [note] | E="Guinea" | F="Malawi" | G="Nigeria (PMI states)" | H="Reasoning" | I="Nigeria (GF states)" | J="Reasoning" | K="Uganda" | L="Togo" | M="Reasoning"
[3] A="Priors"
[4] A="Probability that Global Fund [and PMI] spending would replace AMF costs" | C="Calculation" | D="N/A" | H="Calculation" | J="Calculation" | M="Calculation"
    B,G,I  =sum(B7:B9)   <- as written in B4  fmt 0%
        values: B=0.2, G=0.15, I=0.2
    E:F,K:L  entered values: E=0.2, F=0.2, K=0.2, L=0.2  fmt 0%
[6] A="Considerations that were informally informing priors, with guess of contribution to priors"
[7] A="Global funding gaps are relatively small" | C="Copied from other AMF adjustments" | D="N/A" | H="Copied from other countries for nets." | J="Copied from other countries for nets." | M="Copied from other countries for nets."
    B,E:G,I,K:L  entered values: B=0.4, E=0.4, F=0.4, G=0.4, I=0.4, K=0.4, L=0.4  fmt 0%
[8] A="Surveys show major gaps in LLIN coverage" | C="Copied from other AMF adjustments" | D="N/A" | H="This is -5% compared to other countries. WHO’s World Malaria Report 2019 reports that roughly 57% of the population at risk for malaria in sub-Saharan Africa had access to ITNs in 2018; in Nigeria this figure was a bit lower, under 50%. (https://www.who.int/publications/i/item/9789241565721)" | J="Copied from other countries for nets." | M="Copied from other countries for nets."
    B,E:G,I,K:L  entered values: B=-0.1, E=-0.1, F=-0.1, G=-0.15, I=-0.1, K=-0.1, L=-0.1  fmt 0%
[9] A="AMF as funder of last resort" | C="Copied from other AMF adjustments" | D="N/A" | H="Copied from other countries." | J="Copied from other countries." | M="Copied from other countries."
    B,E:G,I,K:L  entered values: B=-0.1, E=-0.1, F=-0.1, G=-0.1, I=-0.1, K=-0.1, L=-0.1  fmt 0%
[11] A="Newly added considerations, with percentage point update on priors"
[12] A="Malaria funding has been increasing" | C="Copied from other Chad adjustment" | D="N/A" | H="AMF's support will go to states where PMI works. PMI funding has stayed about the same since 2017 (https://www.pmi.gov/about/pmi-annual-report-2020). However, there have been periodic increases in PMI's funding, and the new Biden administration has signaled renewed commitment to international engagement, leading us to believe that a funding increase is possible." | J="From this document, pg. 4" | M="This is -10% compared to previous Togo adjustment. We've learned that a large part of the increase in the Global Fund malaria allocation is going to health systems strengthening work and is highly unlikely to be reallocated to malaria needs."
    B,E:G,I,K:L  entered values: B=0.15, E=0.05, F=0.1, G=0.1, I=0.1, K=0.1, L=0.2  fmt 0%
[13] A="Global Fund allocations are more dynamic than we realized" | C="There will be a gap left over after AMF's funding, which could suggest that we should weigh this consideration less heavily than we would if we were fully filling a gap. However, we would expect that with additional funding, the Global Fund would also prioritize covering the areas that will be covered due to AMF's funding. We think these considerations roughly cancel each other out and have copied…" | D="N/A" | H="AMF's support will go to states where PMI works. We don't expect these states to receive Global Fund funding." | J="This is -5% compared to other countries. AMF's support will go to states where the Global Fund works, where a mis-quantification during the country application process has left a funding gap for 2022-23. Our understanding from the NMEP is that the Global Fund will reallocate funding to fill the 2023 gap but cannot do so in time to fill the 2022 gap. We have also heard that the first round of Globa…" | M="This is +5% compared to previous Togo adjustment. We have heard that the first round of Global Fund portfolio optimization is set to occur in early 2022 and that the 2023 LLIN campaign gaps will be a high priority."
    B,E:G,I,K:L  entered values: B=0.15, E=0.15, F=0.15, G=0, I=0.1, K=0.15, L=0.2  fmt 0%
[14] A="Other funders are taking AMF into account" | C="This is -5% compared to other countries. AMF has not supported distributions in Chad before, so it seems less likely that the Global Fund took funding from AMF into account prior to recent discussions." | D="N/A" | H="This is -5% compared to other countries. AMF has not supported distributions in Nigeria before, so it seems less likely that PMI took funding from AMF into account prior to recent discussions." | J="This is -5% compared to other countries. AMF has not supported distributions in Global-Fund supported states in Nigeria before, so it seems unlikely that the NMEP/Global Fund took funding from AMF into account prior to recent discussions. Additionally, our understanding is that this gap is the result of a mis-quantification during the country application process—in other words, the Global Fund did…" | M="This is +5% compared to previous Togo adjustment. AMF's support is mentioned in Togo's most recent application to the Global Fund (https://data.theglobalfund.org/investments/documents/TGO)."
    B,E:G,I,K:L  entered values: B=0.1, E=0.15, F=0.15, G=0.1, I=0.1, K=0.15, L=0.2  fmt 0%
[15] A="More funding leads to more room for funding" | C="Copied from other AMF adjustments" | D="N/A" | H="Copied from other countries." | J="Copied from other countries." | M="Copied from other countries."
    B,E:G,I,K:L  entered values: B=-0.15, E=-0.15, F=-0.15, G=-0.15, I=-0.15, K=-0.15, L=-0.15  fmt 0%
[16] A="AMF is relatively thoughtful about crowding out others, but less so for DRC" | C="Copied from other AMF adjustments; our impression from our conversations with AMF and from the materials they have shared is that they are being similarly thoughtful about the gap in Chad." | D="N/A" | H="We've set this at 0% because we have not thought deeply about this consideration for this particular opportunity." | J="We've set this at 0% because we have not thought deeply about this consideration for this particular opportunity." | M="Copied from other countries. AMF has shared a detailed gap analysis spreadsheet with us for Togo."
    B,E:G,I,K:L  entered values: B=-0.05, E=-0.05, F=-0.05, G=0, I=0, K=-0.05, L=-0.05  fmt 0%
[17] A="DRC may be relatively underfunded" | B:C="-" | D="N/A" | G="-" | I="-" | L="-"
    E:F,K  entered values: E=0, F=0, K=0  fmt 0%
    H,J  EMPTY (no value, no formula)
[18] A="Nigeria may be relatively underfunded" | B:F="-" | H="Copied from other Nigeria column. Malaria Consortium notes that for LLINs in Nigeria, "Although a number of ITN distribution campaigns have been implemented over the past decade, the coverage level remains low in some areas and varies greatly between states. Resource constraint is the main challenge as large number of ITNs are required to cover the country, which is the most populous in Africa. IT…" | J="Copied from other Nigeria column. Malaria Consortium notes that for LLINs in Nigeria, "Although a number of ITN distribution campaigns have been implemented over the past decade, the coverage level remains low in some areas and varies greatly between states. Resource constraint is the main challenge as large number of ITNs are required to cover the country, which is the most populous in Africa. IT…" | K:L="-"
    G,I  entered values: G=-0.15, I=-0.15  fmt 0%
[19] A="Impact on net spending 2021-23, under AMF proposal" | B:F="-" | H="If AMF commits funding, PMI will spend roughly the same amount in 2021-23 on net distributions as it would have under the counterfactual (source is an unpublished budget shared by AMF); the effect of AMF's funding in that time period will be to increase the number of nets delivered." | J="N/A; the Global Fund malaria allocation to Nigeria has already been made for the 2021-23 period." | K:L="-"
    G,I  entered values: G=0, I=0  fmt 0%
[20] A="Impact on net spending 2024, under AMF proposal" | B:F="-" | H="If 2024 distributions are moved up to 2023, funding that PMI would have spent in 2024 is freed up (source is an unpublished budget shared by AMF). It is possible that some amount of the freed-up funding may be spent on less cost-effective uses." | J="N/A; 2024 is after the current Global Fund grant cycle." | K:L="-"
    G,I  entered values: G=0.15, I=0  fmt 0%
[22] A="New values"
[23] A="Probability that Global Fund and PMI spending would replace AMF costs" | C="Calculation" | H="Calculation" | J="Calculation" | M="Calculation"
    B  =sum(B4,B12:B16)   <- as written in B23  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.4
    D  entered values: D=0.25  fmt 0%
    E:F,K:L  =sum(E4,E12:E17)   <- as written in E23  (pattern 2 of 3 in this row)  fmt 0%
        values: E=0.35, F=0.4, K=0.4, L=0.6
    G,I  =sum(G4,G12:G20)   <- as written in G23  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.2, I=0.2
```
