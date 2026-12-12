# From 2020 Source 2020-23 Projec

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Budget line" [note] | B="2020*" | G="2021**" | J="2022***"
    M  entered values: M=2023
[2] B="Target population" | C="Actuals Jan-Mar (USD)" | D="Forecast Apr-Dec (USD)" | E="Total budget (USD)" | F="%" | G="Target population" | H="Budget (USD)" | I="%" | J="Target population" | K="Budget (USD)" | L="%" | M="Target population" | N="Budget (USD)" | O="%" | Q="Average cost per child, 2021-23 (added by GiveWell)"
[3] A="Burkina Faso"
    B:E,G:H,J:K,M:N  entered values: B=1624300, C=188331.69, D=5679410.229, E=5867741.919, G=1830183.158, H=7190691.051, J=1888749.019, K=7201455.786, M=1949188.988, N=7578192.845  fmt #,##0
    F,I,L,O  entered values: F=0.1768632603, I=0.1614378743, L=0.1295669614, O=0.1064703571  fmt 0%
    Q  =(H3+K3+N3)/(G3+J3+M3)   <- as written in Q3  fmt "$"#,##0.00
        values: Q=3.876123858
    P  EMPTY (no value, no formula)
[4] A="Chad"
    B:E,G:H,J:K,M:N  entered values: B=964894.2088, C=236311.58, D=4948334.885, E=5184646.465, G=1063678.487, H=5103731.924, J=1197716.199, K=6058183.145, M=1236043.117, N=6252045.006  fmt #,##0
    F,I,L,O  entered values: F=0.1562736551, I=0.1145836508, L=0.108997459, O=0.08783854911  fmt 0%
    Q  =(H4+K4+N4)/(G4+J4+M4)   <- as written in Q4  fmt "$"#,##0.00
        values: Q=4.979062116
    P  EMPTY (no value, no formula)
[5] A="Mozambique"
    B:E,G:H,J:K,M:N  entered values: B=71943.58999, C=0, D=340256.6667, E=340256.6667, G=743648.3, H=1836518.124, J=1515957.749, K=4609596.34, M=1561436.481, N=6403441.915  fmt #,##0
    F,I,L,O  entered values: F=0.01025588791, I=0.04123158399, L=0.08293481329, O=0.0899656107  fmt 0%
[6] A="Nigeria"
    B:E,G:H,J:K,M:N  entered values: B=3906163.73, C=701938.65, D=14461730.35, E=15163669, G=5139557.457, H=19142182.09, J=6044023.296, K=23589717.74, M=6237432.041, N=24831480.48  fmt #,##0
    F,I,L,O  entered values: F=0.4570575826, I=0.4297602503, L=0.4244208586, O=0.3488716437  fmt 0%
    Q  =(H6+K6+N6)/(G6+J6+M6)   <- as written in Q6  fmt "$"#,##0.00
        values: Q=3.87826937
    P  EMPTY (no value, no formula)
[7] A="Togo"
    B:E,G:H,J:K,M:N  entered values: B=476356.7799, C=2353, D=247647, E=250000, G=490647.4833, H=1887381.295, J=505366.9078, K=1750000, M=520527.9151, N=1802500  fmt #,##0
    F,I,L,O  entered values: F=0.007535405557, I=0.04237351071, L=0.03148560363, O=0.02532435141  fmt 0%
    Q  =(H7+K7+N7)/(G7+J7+M7)   <- as written in Q7  fmt "$"#,##0.00
        values: Q=3.587029042
    P  EMPTY (no value, no formula)
[8] A="Uganda"
    C:E,G:H,J:K,M:N  entered values: C=0, D=0, E=0, G=80000, H=502400, J=250000, K=1020000, M=1500000, N=6242400  fmt #,##0
    F,I,L,O  entered values: F=0, I=0.01127935931, L=0.01835160897, O=0.08770304091  fmt 0%
[9] A="New country"
    C:E,H,K,M:N  entered values: C=0, D=0, E=0, H=0, K=0, M=1000000, N=4200000  fmt #,##0
    F,I,L,O  entered values: F=0, I=0, L=0, O=0.05900819746  fmt 0%
    G,J  EMPTY (no value, no formula)
[10] A="Above-country"
    C:E,H,K,N  entered values: C=234908, D=1812628.06, E=2047536.06, H=2659625.521, K=3538316.241, N=4248804.82  fmt #,##0
    F,I,L,O  entered values: F=0.06171605842, I=0.05971113032, L=0.06366058439, O=0.05969388423  fmt 0%
    G,J,M  EMPTY (no value, no formula)
[11] A="Research"
    C:E,H,K,N  entered values: C=80019.04, D=579308.97, E=659328.01, H=1197359.57, K=1526868.59, N=1593301.807  fmt #,##0
    F,I,L  entered values: F=0.0198732158, I=0.02688186468, L=0.02747107385  fmt 0.0%
    O  entered values: O=0.02238520659  fmt 0%
    G,J,M  EMPTY (no value, no formula)
[12] A="Communications & advocacy"
    C:E,H,K,N  entered values: C=7463.74, D=101424.8, E=108888.54, H=249339.8926, K=331717.1476, N=398325.4518  fmt #,##0
    F,I,L  entered values: F=0.003282077238, I=0.005597918467, L=0.005968179786  fmt 0.0%
    O  entered values: O=0.005596301647  fmt 0%
    G,J,M  EMPTY (no value, no formula)
[13] A="Management fee (12%)"
    C:E,H,K,N  entered values: C=174159.084, D=3380488.915, E=3554647.999, H=4772307.536, K=5955102.599, N=7626059.079  fmt #,##0
    F,I,L,O  entered values: F=0.1071428571, I=0.1071428571, L=0.1071428571, O=0.1071428571  fmt 0%
    G,J,M  EMPTY (no value, no formula)
[14] A="Total"
    B:E,G:H,J:K,N  entered values: B=7043658.309, C=1625484.784, D=31551229.87, E=33176714.66, G=9347714.886, H=44541537, J=11151813.17, K=55580957.59, N=71176551.4  fmt #,##0
    M  =SUM(M3:M13)   <- as written in M14  fmt #,##0
        values: M=14004628.54
    F,I,L  EMPTY (no value, no formula)
[15] B="*Assumption: SMC will be implemented with COVID-19 related emhanced safety measures in place" | G="**Assumption: COVID-19 related enhanced safety measures will still be required, but 10-20% cost reduction due to longer lead time, application of lessons learned etc." | J="***Assumption: COVID-19 related enhanced safety measures will no longer be needed"
[18] A="Assumptions"
    B,G,J,M  entered values: B=2020, G=2021, J=2022, M=2023
    C:F,H:I,K:L  EMPTY (no value, no formula)
[19] A="Burkina Faso" | B="- Philanthropic funding will be used to continue to support the 23 health districts covered in 2019. - Target population is based on micro-planning, including more accurate population figures for the urban districts in Ouagadougou. - World Bank has stopped funding SMC, but districts have been taken over by Global Fund (2020 only). - Procurement of items required for safe implementation of SMC duri…" | G="- SMC funders and implementers will swap health districts to achieve greater geographical coherence. In this process, the districts previously funded by the World Bank were split between funders. - In effect, the number of health districts fully supported by Malaria Consortium will increase from 23 to 27, a target population increase of 110,000. - Malaria Consortium has agreed to a request from UN…" | J="- No changes in implementation districts compared with 2021. - 3.2% population growth" | M="- No changes in implementation districts compared with 2022. - 3.2% population growth"
[20] A="Chad" | B="- Philanthropic funding will be used to continue to support the 20 health districts covered in 2019, assuming a 3.2% population increase. - Procurement of items required for safe implementation of SMC during COVID-19 pandemic is estimated at $360,000." | G="- Philanthropic funding will be used to continue to implement in the 20 health districts supported in 2020, assuming a 3.2% population increase. - Philanthropic funding will be used to expand to 2 health districts not previously reached by SMC, in a region where Malaria Consortium already operates (70,000 additional children)." | J="- Philanthropic funding will be used to continue to implement in 2021 implementation districts, assuming 3.2% population growth. - Philanthropic funding will be used to expand to 2 health districts not previously reached by SMC (100,000 additional children). - Chad will start varying the number of cycles by district depending on seasonality patterns, resulting in 50% of districts supported by Mala…" | M="- No changes in implementation districts compared with 2022. - 3.2% population growth"
[21] A="Nigeria" | B="- Philanthropic funding will be used to continue to implement in Sokoto and 18 LGAs of Jigawa. - DFID will fully fund the remaining 9 LGAs in Jigawa, where previously philanthropic funding had been used or there had been a co-funding arrangement with philanthropic funding. - Philanthropic funding will be used to expand to Kebbi state and 10 LGAs of Bauchi (1.6m children). - Global Fund will fully …" | G="- Philanthropic funding will be used to continue to implement in Kebbi and Sokoto. - In Bauchi, philanthropic funding will be used to expand to an additional 8 LGAS not reached by SMC in 2020 (an additional 590,000 children). 2 additional LGAs in this state will be supported by KOICA, the Korean development agency, which means the entire state of Bauchi will be reached by SMC. - Global Fund will t…" | J="- Philanthropic funding will continue to be used in all areas supported in 2021, assuming an average of 3.2% population growth. - Philanthropic funding will be used to expand to Gombe, a state not previously reached by SMC (740,000 additional children). - Nigeria will start varying the number of cycles by district depending on seasonality patterns, resulting in 40% of areas supported by Malaria Co…" | M="- No changes in implementation districts compared with 2022. - 3.2% population growth"
[22] A="Mozambique" | B="- SMC will be implemented as part of a research study testing the feasibility and efficacy of SMC in 2 districts of Nampula province between November 2020 and February 2021, coinciding with the rainy season. - Note that the only SMC implementation and operational costs are included in the country budget line, including $18,000 for items required for safe implementation of SMC during the COVID-19 p…" | G="- Assumption: research concludes that SMC is feasible and efficacious; the national malaria programme supports further scale-up of the programme. - Intervention will be scaled up to all of Nampula province, most likely with a research component alongside SMC implementation. - Note that SMC implementation in Mozambique does not align with the calendar year, i.e. the 2021 budget includes costs of th…" | J="- SMC is confirmed to be efficatious and is adopted as a malaria intervention by the Ministry of Health. - Philanthropic funding is used to continue to support SMC in Nampula, assuming 3% population growth. - Philanthropic funding is used to expand to 1 additional eligible provine (e.g. Zambezia), adding an estimated 750,000 children. - Note that SMC implementation in Mozambique does not align wit…" | M="- No changes in implementation districts compared with 2022. - 3% population growth"
[23] A="Togo" | B="- Agreement to support the SMC programme in Togo was reached with the national malaria programme in February. However, the subsequent emergence of COVID-19 has affected our ability to formally register as an NGO and establish a presence in-country. - It has not yet been possible to determine the scope of support in light of the COVID-19 related delays. - We are currently recruiting a Country Direc…" | G="- Philanthropic funding will be used to support operational and M&E costs for all eligible children, assuming population growth of 3%. - Global Fund and UNICEF will procure SPAQ. - Cost of establishing Malaria Consortium office in Lome and field office in the north of the country." | J="- 2021 arrangement will continue, with 3% population growth. - Non-COVID-19 related costs are expected to remain stable, as population growth will be counterbalanced by lower operational costs (offices establised etc.)." | M="- 2021 arrangement will continue, with 3% population growth."
[24] A="Uganda" | B="-" | G="- It is likely that 2021 will see a research study exploring efficacy of SMC in Uganda (modelled on the Mozambique study) - Scope and scale of SMC implementation (most likely July - October) for the study have not yet been discussed. - Estimated operational costs have been included on the country line, while research cost have been included on the research line below." | J="- Assumption: research concludes that SMC is efficacious; the national malaria programme supports further scale-up of the programme. - Intervention will be scaled up to reach around 250,000 children." | M="- SMC is confirmed to be efficatious and is adopted as a malaria intervention by the Ministry of Health. - Intervention will be scaled up to reach around 1,500,000 children."
[25] A="New country" | B="-" | G="-" | J="-" | M="- Philanthropic funding will be used to support SMC in a new country, for example where geographical eligibility criteria have been revised and coverage gaps remain."
[26] A="Above-country" | B="- This line primarily covers international freight costs, international travel, and global staff costs. - It also covers costs of programme-level initiatives such as the development of a spatial intelligence tool for use in SMC. - Compared with the forecast submitted in January 20, staff costs have gone up due to the increased need for senior support in response to COVID-19, while international tr…" | G="- 8% of non-COVID related country-level costs, resulting in a similar share of the overall budget compared with 2020." | J="- 8% of country-level costs." | M="- 8% of country-level costs."
[27] A="Research" | B="- This line includes some implemetation, data analysis, dissemination costs relating to the 3 studies that started in 2019. - Forecast also includes costs of three new studies: assessing feasibility and efficacy of SMC in Mozambique, piloting a spatial intelligence tool in Nigeria, and a multi-country study assessing the quality of implementing inhanced safety measures during the COVID-19 pandemic…" | G="- 3% of non-COVID related country-level costs, resulting in a similar share of the overall budget compared with 2020. - Plus 25% ($200,000) of cost of global resistance markers study (assuming co-funding arrangements with other funders will be found and costs will be incurred over 2-year period)." | J="- 3% of country-level costs. - Plus 25% ($200,000) of cost of global resistance markers study (assuming co-funding arrangements with other funders will be found and costs will be incurred over 2-year period)." | M="- 3% of country-level costs."
[28] A="Communications & advocacy" | B="- This line includes communications & advocacy staff costs, stakeholder engagements, publications and training costs. - Expenditure on this line is expected to be lower than forecast in January, as COVID-19 has led to fewer communications and advocacy opportunities." | G="- 0.75% of non-COVID related country-level costs, resulting in a similar share of the overall budget compared with 2020." | J="- 0.75% of country-level costs" | M="- 0.75% of country-level costs"
```
