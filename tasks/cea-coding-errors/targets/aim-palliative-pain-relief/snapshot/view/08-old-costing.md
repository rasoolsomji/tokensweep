# OLD - Costing

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costing"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" [note] | G="Lesotho" | H="Eswatini" | I="Zambia" | J="Zimbabwe" | K="Namibia" | L="Mozambique"
[3] A="Fixed costs"
[4] A="Ongoing fixed costs (annual)"
[5] A="2 x co-founder salaries" | B="2 staff at $36000 each, used AIM's Big Costing Sheet" | C="Subjective estimation" | D="https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60/edit?gid=23421584#gid=23421584" | E="2023 USD" | G:L="-"
    F  entered values: F=72000  fmt [$$]#,##0
[6] A="Monitoring & Evaluation" | B="used AIM's Big Costing Sheet" | C="Subjective estimation" | D="https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60/edit?gid=23421584#gid=23421584" | E="2023 USD" | G:L="-"
    F  entered values: F=26640  fmt [$$]#,##0
[7] A="Program management overhead (e.g. travel, additional workshops)" | B="assume 20% of direct costs (gives wiggle room)" | C="Subjective estimation" | E="2023 USD" | G:L="-"
    F  =SUM(F5:F6)*20%   <- as written in F7  fmt [$$]#,##0
        values: F=19728
[8] A="Annual fixed costs" | B="sum of initial & at scale ongoing fixed costs" | C="Calculation" | E="2023 USD" | G:L="-"
    F  =SUM(F5:F7)   <- as written in F8  fmt [$$]#,##0
        values: F=118368
[10] A="One-off fixed costs" [note]
[11] A="Lab set up" [note] | B="Initial equipment, training, calibration, and facility prep for compounding" [note] | C="Data input" | D="https://iahpc.org/what-we-do/communication/pallinews/2024/december-5/improved-access-to-morphine-in-sierra-leone/?utm_source=chatgpt.com" | E="2023 USD"
    F  =AVERAGE(G11:L11)   <- as written in F11  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:L  =G34*3   <- as written in G11  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=95622.18005, H=51795.34753, I=872552.393, J=#REF!, K=#REF!, L=1418395.671
[12] A="Training curriculum creation (adapt existing materials, translations)" [note] | B="To reduce double-counting w/ongoing training costs, I'm using a one-off 10k line item for creation of new material based on previous material available" | C="Subjective estimation" | E="2023 USD"
    F:L  entered values: F=10000, G=10000, H=10000, I=10000, J=10000, K=10000, L=10000  fmt [$$]#,##0
[13] A="Total Policy reform efforts" [note] | B="sum of below line items" | C="Calculation" | D="https://africanpalliativecare.org/sites/default/files/2023-10/APCA-Annual-Report-2018-2019.pdf https://www.africanpalliativecare.org/sites/default/files/2025-03/APCA%20Annual%20Report%202023%202024.pdf#page=29.19" | E="2023 USD"
    F  =average(G13:L13)   <- as written in F13  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:L  =SUM(G14:G18)   <- as written in G13  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=72915.10309, H=64149.73659, I=228301.1457, J=#REF!, K=#REF!, L=337469.8012
[14] A="Needs assessment & evidence gathering" | B="Situation analysis, stakeholder mapping, data on opioid access and palliative-care coverage" [note] | C="Calculation" | D="https://africanpalliativecare.org/sites/default/files/2023-10/APCA-Annual-Report-2018-2019.pdf" | E="2023 USD"
    F  =average(G14:L14)   <- as written in F14  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=2003.716059
    G:L  =(26342/11)*'Assumptions & Guidance'!$B$73*0.7   <- as written in G14  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=2003.716059, H=2003.716059, I=2003.716059, J=2003.716059, K=2003.716059, L=2003.716059
[15] A="Policy drafting & technical assistance" | B="Consultant/legal expert support, drafting national opioid policy recommendations" [note] | C="Calculation" | D="https://africanpalliativecare.org/sites/default/files/2023-10/APCA-Annual-Report-2018-2019.pdf" | E="2023 USD"
    F  =average(G15:L15)   <- as written in F15  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=25120.08209
    G:L  =(330243/11)*'Assumptions & Guidance'!$B$73*0.7   <- as written in G15  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=25120.08209, H=25120.08209, I=25120.08209, J=25120.08209, K=25120.08209, L=25120.08209
[16] A="Stakeholder consultations & workshops" [note] | B="Meetings with Ministry of Health, Narcotics Board, civil-society groups" | C="Calculation" | D="https://africanpalliativecare.org/sites/default/files/2023-10/APCA-Annual-Report-2018-2019.pdf" | E="2023 USD"
    F  =average(G16:L16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=12560.04105
    G:L  =(330243/11)*'Assumptions & Guidance'!$B$73*0.5*0.7   <- as written in G16  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=12560.04105, H=12560.04105, I=12560.04105, J=12560.04105, K=12560.04105, L=12560.04105
[17] A="Awareness & advocacy materials" | B="Policy briefs, infographics, translation of WHO guidance" | C="Calculation" | D="https://africanpalliativecare.org/sites/default/files/2023-10/APCA-Annual-Report-2018-2019.pdf" | E="2023 USD"
    F  =average(G17:L17)   <- as written in F17  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=3475.05004
    G:L  =(45685/11)*'Assumptions & Guidance'!$B$73*0.7   <- as written in G17  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=3475.05004, H=3475.05004, I=3475.05004, J=3475.05004, K=3475.05004, L=3475.05004
[18] A="Setup contingency (one-off, 20%) overhead" [note] | B="Logistics, project management, travel. assume 20% of direct costs (gives wiggle room)" | C="Calculation" | D="https://www.africanpalliativecare.org/sites/default/files/2025-03/APCA%20Annual%20Report%202023%202024.pdf#page=29.19" | E="2023 USD"
    F  =average(G18:L18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:L  =SUM(G14:G17,G12,G11)*0.2   <- as written in G18  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=29756.21386, H=20990.84735, I=185142.2564, J=#REF!, K=#REF!, L=294310.912
[19] A="Total one-off fixed costs per country" | B="sum of all one-off fixed costs" | C="Calculation" | D="rows above" | E="2023 USD"
    F  =average(G19:L19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:L  =G11+G12+G13   <- as written in G19  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=178537.2831, H=125945.0841, I=1110853.539, J=#REF!, K=#REF!, L=1765865.472
[21]
    A  ="Variable costs (per "&'Assumptions & Guidance'!B5&")"   <- as written in A21
        values: A=Variable costs (per Country)
[22] A="Training"
[23] A="Ongoing training needs on a per trainee basis" [note] | B="averaging $383 & $369 per trainee from APCA reports, and applying 30% discount as we're not focusing on a multi-country intervention, assuming many materials already created can be reused (see note)" | C="Calculation" | D="https://africanpalliativecare.org/sites/default/files/2023-10/APCA-Annual-Report-2018-2019.pdf https://www.africanpalliativecare.org/sites/default/files/2025-03/APCA%20Annual%20Report%202023%202024.pdf#page=29.19" | E="2023 USD" | G:L="-"
    F  entered values: F=263.2  fmt [$$]#,##0
[24] A="Estimated additional trainees per country" | B="Based on total need & Patient caseload per health worker" [note] | C="Calculation" | D="https://docs.google.com/spreadsheets/d/11tqiwSQGSxXtQm2v5-DQ0WIwYTi8tkgDRSl-8NpKyxI/edit?gid=724868774#gid=724868774 https://www.liebertpub.com/doi/full/10.1089/jpm.2019.0314" | E="Real Number"
    F  =average(G24:M24)   <- as written in F24  (pattern 1 of 4 in this row)  fmt #,##0
        values: F=#REF!
    G:I  =Reach!I11/16   <- as written in G24  (pattern 2 of 4 in this row)  fmt #,##0
        values: G=891, H=482.625, I=8130.375
    J:K  =#REF!/16   <- as written in J24  (pattern 3 of 4 in this row)  fmt #,##0
        values: J=#REF!, K=#REF!
    L  =Reach!L11/16   <- as written in L24  (pattern 4 of 4 in this row)  fmt #,##0
        values: L=13216.5
[25] A="Total ongoing training costs per country (additional)" | B="all patients treated" | E="2023 USD"
    F  =average(G25:M25)   <- as written in F25  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:L  =G24*$F$23   <- as written in G25  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=234511.2, H=127026.9, I=2139914.7, J=#REF!, K=#REF!, L=3478582.8
[28] A="Opioid provision"
[29] A="Opioid costs for 90 days of pain relief (USD, 2015 expressed in 2023 USD)" | B="HLI & previous ARP fellows reference MSH, but the MSH reference = 404 error." | C="Data input" | D="https://www.happierlivesinstitute.org/wp-content/uploads/2023/02/Pain-relief_-a-shallow-cause-exploration-MASTER-1.pdf" | E="2023 USD" | G:L="-"
    F  entered values: F=10.05120511  fmt [$$]#,##0.00
[30] A="Adjusted to include penalty for not bulk buying (challenge highlighted from expert interview)" [note] | B="assume 10% penalty - wild guess" | C="Subjective estimation" | D="see expert interview w/Dr. Connor" | E="% multiplier" | G:L="-"
    F  entered values: F=11.05632562  fmt [$$]#,##0.00
[31] A="Opioid cost per day per patient" | C="Calculation" | E="2023 USD" | G:L="-"
    F  entered values: F=0.1228480625  fmt [$$]#,##0.00
[32] A="Opioid cost per patient for 14 days treatment" | C="Calculation" | E="2023 USD" | G:L="-"
    F  entered values: F=1.719872875  fmt [$$]#,##0.00
[33] A="Opioid cost per patient plus admin overheads (reconstitution, transport, storage, some wastage)" | B="Assumes 30% overhead. Change as necessary - wild guess. Captures staff costing." | C="Subjective estimation" | E="2023 USD" | G:L="-"
    F  entered values: F=2.235834737  fmt [$$]#,##0.00
[34] A="Total opioid cost per country" [note] | C="Calculation" | E="2023 USD"
    F  =average(G34:L34)   <- as written in F34  (pattern 1 of 4 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:I  =$F$33*Reach!I11   <- as written in G34  (pattern 2 of 4 in this row)  fmt [$$]#,##0
        values: G=31874.06002, H=17265.11584, I=290850.7977
    J:K  =$F$33*#REF!   <- as written in J34  (pattern 3 of 4 in this row)  fmt [$$]#,##0
        values: J=#REF!, K=#REF!
    L  =$F$33*Reach!L11   <- as written in L34  (pattern 4 of 4 in this row)  fmt [$$]#,##0
        values: L=472798.5569
[36] A="Total variable costs (ongoing training & morphine compounding)" | C="Calculation" | E="2023 USD"
    F  =average(G36:L36)   <- as written in F36  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:L  =sum(G34,G25)   <- as written in G36  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=266385.26, H=144292.0158, I=2430765.498, J=#REF!, K=#REF!, L=3951381.357
[38] A="Total costs - at scale"
[39] A="Total initial fixed costs" | B="Year 1 - no delay" | C="Calculation" | E="2023 USD"
    F:L  =F19   <- as written in F39  fmt [$$]#,##0
        values: F=#REF!, G=178537.2831, H=125945.0841, I=1110853.539, J=#REF!, K=#REF!, L=1765865.472
[40] A="Total fixed costs - at scale" | B="To add delay -> * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD" | G:L="-"
    F  =sum(F8)* ((1-'Assumptions & Guidance'!B13)^'Tractability & Counterfactuals'!F9)   <- as written in F40  fmt [$$]#,##0
        values: F=96514.03547
[41] A="Total variable cost - at scale" | B="= variable cost * reach (from reach) * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =average(G41:L41)   <- as written in F41  (pattern 1 of 2 in this row)
        values: F=#REF!
    G:L  =G36* (1-'Assumptions & Guidance'!$B$13)^'Tractability & Counterfactuals'!$F$9   <- as written in G41  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=217203.2681, H=117651.7702, I=1981979.821, J=#REF!, K=#REF!, L=3221848.476
[42] A="Total" | B="Sum above" | C="Calculation" | E="2023 USD"
    F  =SUM(F39:F41)   <- as written in F42  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=#REF!
    G:L  =SUM(G39,$F$40,G41)   <- as written in G42  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=492254.5867, H=340110.8898, I=3189347.395, J=#REF!, K=#REF!, L=5084227.984
```
