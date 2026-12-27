# Costing

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costing"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="India" | H="Nigeria" | I="Lesotho" | J="Eswatini" | K="Zambia" | L="Mozambique" | M="Tanzania" | N="Malawi" | O="Ethiopia" | P="Kenya"
[3] A="Fixed costs"
[4] A="Total Year 1 fixed costs" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G4:P4)   <- as written in F4  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=206388
    G:P  =$F$7+G10   <- as written in G4  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=206880, H=202680, I=209640, J=215220, K=202200, L=209340, M=205980, N=209280, O=199620, P=203040
[5] A="One-off costs" | C="Calculation" | E="2023 USD"
    F:P  =F6   <- as written in F5  fmt [$$]#,##0
        values: F=7775137.106, G=55565432.58, H=9014816.749, I=91097.09556, J=49344.2601, K=831260.997, L=1351273.584, M=2679772.895, N=842648.134, O=5143190.187, P=2182534.581
[6] A="Lab set up" | B="Initial equipment, training, calibration, and facility prep for compounding" [note] | C="Data input" | D="https://iahpc.org/what-we-do/communication/pallinews/2024/december-5/improved-access-to-morphine-in-sierra-leone/?utm_source=chatgpt.com" | E="2023 USD"
    F  =AVERAGE(G6:P6)   <- as written in F6  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=7775137.106
    G:P  =G24*3   <- as written in G6  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=55565432.58, H=9014816.749, I=91097.09556, J=49344.2601, K=831260.997, L=1351273.584, M=2679772.895, N=842648.134, O=5143190.187, P=2182534.581
[7] A="Year 1 fixed costs" | C="Data input" | E="2023 USD" | G:L="-" | N:P="-"
    F  entered values: F=145000  fmt [$$]#,##0
[8] A="Total fixed costs at scale" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G8:P8)   <- as written in F8  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=341388
    G:P  =$F$9+G10   <- as written in G8  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=341880, H=337680, I=344640, J=350220, K=337200, L=344340, M=340980, N=344280, O=334620, P=338040
[9] A="Annual fixed costs at scale" | C="Data input" | E="2023 USD" | G:P="-"
    F  entered values: F=280000  fmt [$$]#,##0
[10] A="Additional fixed costs" | C="Data input" | E="2023 USD"
    F  =AVERAGE(G10:P10)   <- as written in F10  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=61388
    G:P  =$F$13+G12   <- as written in G10  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=61880, H=57680, I=64640, J=70220, K=57200, L=64340, M=60980, N=64280, O=54620, P=58040
[11] A="Median salary in host country" | B="Medium Skill occupation average salary in 2023 USD" | C="Data input" | D="Data from the ILO" | E="2023 USD"
    F  =AVERAGE(G11:P11)   <- as written in F11  (pattern 1 of 11 in this row)  fmt [$$]#,##0
        values: F=2277.6
    G  =198*12   <- as written in G11  (pattern 2 of 11 in this row)  fmt [$$]#,##0
        values: G=2376
    H  =128*12   <- as written in H11  (pattern 3 of 11 in this row)  fmt [$$]#,##0
        values: H=1536
    I  =244*12   <- as written in I11  (pattern 4 of 11 in this row)  fmt [$$]#,##0
        values: I=2928
    J  =337*12   <- as written in J11  (pattern 5 of 11 in this row)  fmt [$$]#,##0
        values: J=4044
    K  =120*12   <- as written in K11  (pattern 6 of 11 in this row)  fmt [$$]#,##0
        values: K=1440
    L  =239*12   <- as written in L11  (pattern 7 of 11 in this row)  fmt [$$]#,##0
        values: L=2868
    M  =183*12   <- as written in M11  (pattern 8 of 11 in this row)  fmt [$$]#,##0
        values: M=2196
    N  =238*12   <- as written in N11  (pattern 9 of 11 in this row)  fmt [$$]#,##0
        values: N=2856
    O  =77*12   <- as written in O11  (pattern 10 of 11 in this row)  fmt [$$]#,##0
        values: O=924
    P  =134*12   <- as written in P11  (pattern 11 of 11 in this row)  fmt [$$]#,##0
        values: P=1608
[12] A="Salary for 5 people [standard policy intervention assumption]" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G12:P12)   <- as written in F12  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=11388
    G:P  =G11*5   <- as written in G12  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=11880, H=7680, I=14640, J=20220, K=7200, L=14340, M=10980, N=14280, O=4620, P=8040
[13] A="Overheads for 5 people" | B="Assumes $10,000 in overheads per person" | C="Subjective estimation" | E="2023 USD" | G:P="-"
    F  entered values: F=50000  fmt [$$]#,##0
[15]
    A  ="Variable costs"   <- as written in A15
        values: A=Variable costs
[16] A="Total variable costs (ongoing training & morphine compounding)" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G16:P16)   <- as written in F16  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=8460133.58
    G:P  =sum(G24,G19)   <- as written in G16  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=60460796.46, H=9809030.098, I=99122.83046, J=53691.53317, K=904495.828, L=1470321.985, M=2915863.263, N=916886.1818, O=5596309.803, P=2374817.813
[18] A="Training"
[19] A="Total ongoing training costs per country (additional)" | B="All patients treated" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G19:P19)   <- as written in F19  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=5868421.211
    G:P  =G21*$F$20   <- as written in G19  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=41938985.6, H=6804091.181, I=68757.13194, J=37243.44647, K=627408.8289, L=1019897.457, M=2022605.631, N=636003.4704, O=3881913.074, P=1647306.286
[20] A="Ongoing training needs on a per trainee basis" | B="Averaging $383 & $369 per trainee from APCA reports, and applying 30% discount as we're not focusing on a multi-country intervention, assuming many materials already created can be reused (see note)" [note] | C="Calculation" | D="https://africanpalliativecare.org/sites/default/files/2023-10/APCA-Annual-Report-2018-2019.pdf https://www.africanpalliativecare.org/sites/default/files/2025-03/APCA%20Annual%20Report%202023%202024.pdf#page=29.19" | E="2023 USD" | G:P="-"
    F  =AVERAGE(383*'Assumptions & Guidance'!B73,369)*(1-30%)   <- as written in F20  fmt [$$]#,##0
        values: F=289.3818684
[21] A="Estimated additional trainees per country" | B="Based on total need & Patient caseload per health worker" [note] | C="Calculation" | D="https://docs.google.com/spreadsheets/d/11tqiwSQGSxXtQm2v5-DQ0WIwYTi8tkgDRSl-8NpKyxI/edit?gid=724868774#gid=724868774 https://www.liebertpub.com/doi/full/10.1089/jpm.2019.0314" | E="Count"
    F  =average(G21:P21)   <- as written in F21  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=20279.16
    G:P  =Reach!G11/60   <- as written in G21  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=144926.1, H=23512.5, I=237.6, J=128.7, K=2168.1, L=3524.4, M=6989.4, N=2197.8, O=13414.5, P=5692.5
[23] A="Opioid provision"
[24] A="Total opioid cost per country" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G24:P24)   <- as written in F24  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=2591712.369
    G:P  =$F$25*Reach!G11   <- as written in G24  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=18521810.86, H=3004938.916, I=30365.69852, J=16448.0867, K=277086.999, L=450424.5281, M=893257.6315, N=280882.7113, O=1714396.729, P=727511.5271
[25] A="Opioid cost per patient plus admin overheads (reconstitution, transport, storage, some wastage)" | B="Assumes 30% overhead." | C="Calculation" | E="2023 USD" | G:P="-"
    F  =F28*(1+30%)   <- as written in F25  fmt [$$]#,##0.00
        values: F=2.130029358
[26] A="Opioid costs for 90 days of pain relief (USD, 2015 expressed in 2023 USD)" | B="HLI & previous ARP fellows reference MSH, but the MSH reference = 404 error." | C="Data input" | D="https://www.happierlivesinstitute.org/report/pain-relief/" | E="2023 USD" | G:P="-"
    F  =(34/365)*90*'Assumptions & Guidance'!B70   <- as written in F26  fmt [$$]#,##0.00
        values: F=10.53311221
[27] A="Opioid cost per day per patient" | C="Calculation" | E="2023 USD" | G:P="-"
    F  =F26/90   <- as written in F27  fmt [$$]#,##0.00
        values: F=0.1170345801
[28] A="Opioid cost per patient for average treatment" | C="Calculation" | E="2023 USD" | G:P="-"
    F  =F27*Effects!$F$5   <- as written in F28  fmt [$$]#,##0.00
        values: F=1.638484121
[30] A="Total costs - at scale"
[31] A="Total" | C="Calculation" | E="2023 USD"
    F:P  =SUM(F32,F34)   <- as written in F31  fmt [$$]#,##0
        values: F=8478103.925, G=58671886.52, H=9776489.422, I=410874.6595, J=372482.1313, K=1180976.053, L=1734122.18, M=3126133.901, N=1199863.168, O=5707194.544, P=2601016.67
[32] A="Total fixed costs - at scale" | B="To add delay -> * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G32:P32)   <- as written in F32  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=1579941.986
    G:P  =(G8+G33)*(1-'Assumptions & Guidance'!$B$13)^'Tractability & Counterfactuals'!$F$9   <- as written in G32  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=9373803.81, H=1778474.09, I=330052.6099, J=328703.521, K=443474.8498, L=535261.7763, M=748618.6069, N=452259.2084, O=1144116.323, P=664655.063
[33] A="Initial fixed/set up costs, Annualized" | B="Year 1 - no delay divided years to scale" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G33:P33)   <- as written in F33  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=1596305.021
    G:P  =(G5+G4)/'Tractability & Counterfactuals'!$F$9   <- as written in G33  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=11154462.52, H=1843499.35, I=60147.41911, J=52912.85202, K=206692.1994, L=312122.7168, M=577150.5789, N=210385.6268, O=1068562.037, P=477114.9162
[34] A="Total variable cost - at scale" | B="= variable cost * reach (from reach) * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G34:P34)   <- as written in F34  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: F=6898161.939
    G:P  =G16* (1-'Assumptions & Guidance'!$B$13)^'Tractability & Counterfactuals'!$F$9   <- as written in G34  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: G=49298082.71, H=7998015.332, I=80822.04967, J=43778.61024, K=737501.2032, L=1198860.403, M=2377515.294, N=747603.9594, O=4563078.221, P=1936361.607
```
