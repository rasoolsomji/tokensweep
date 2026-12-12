# Source 2021-24 projections

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Budget line" [note]
    B,G,J,M  entered values: B=2021, G=2022, J=2023, M=2024
    C:F,H:I,K:L  EMPTY (no value, no formula)
[2] B="Target population" | C="Actuals Jan-Mar (USD)" | D="Actuals Apr + Forecast May-Dec (USD)" | E="Total budget (USD)" | F="%" | G="Target population" | H="Budget (USD)" | I="%" | J="Target population" | K="Budget (USD)" | L="%" | M="Target population" | N="Budget (USD)" | O="%" | P="Assumed population growth rate"
[3] A="Burkina Faso"
    B:E,G  entered values: B=2020000, C=343304.066, D=8452627.934, E=8795932, G=2090000  fmt #,##0
    F  =E3/$E$15   <- as written in F3  (pattern 1 of 9 in this row)  fmt 0%
        values: F=0.1481967933
    H  ='Source Workings'!F4   <- as written in H3  (pattern 2 of 9 in this row)  fmt #,##0
        values: H=9550091.525
    I  =H3/$H$15   <- as written in I3  (pattern 3 of 9 in this row)  fmt 0%
        values: I=0.1507097116
    J  =G3*(1+P3)   <- as written in J3  (pattern 4 of 9 in this row)  fmt #,##0
        values: J=2163150
    K  ='Source Workings'!F5   <- as written in K3  (pattern 5 of 9 in this row)  fmt #,##0
        values: K=9884344.728
    L  =K3/$K$15   <- as written in L3  (pattern 6 of 9 in this row)  fmt 0%
        values: L=0.1341594845
    M  =J3*(1+P3)   <- as written in M3  (pattern 7 of 9 in this row)  fmt #,##0
        values: M=2238860.25
    N  ='Source Workings'!F6   <- as written in N3  (pattern 8 of 9 in this row)  fmt #,##0
        values: N=9941483.821
    O  =N3/$N$15   <- as written in O3  (pattern 9 of 9 in this row)  fmt 0%
        values: O=0.117958352
    P  entered values: P=0.035  fmt 0.0%
[4] A="Chad"
    B:E,G  entered values: B=1080000, C=1488280.998, D=3495685.28, E=4983966.278, G=1120000  fmt #,##0
    F  =E4/$E$15   <- as written in F4  (pattern 1 of 9 in this row)  fmt 0%
        values: F=0.0839715246
    H  ='Source Workings'!F12   <- as written in H4  (pattern 2 of 9 in this row)  fmt #,##0
        values: H=5034157.622
    I  =H4/$H$15   <- as written in I4  (pattern 3 of 9 in this row)  fmt 0%
        values: I=0.07944389237
    J  =G4*(1+P4)   <- as written in J4  (pattern 4 of 9 in this row)  fmt #,##0
        values: J=1159200
    K  ='Source Workings'!F13   <- as written in K4  (pattern 5 of 9 in this row)  fmt #,##0
        values: K=5163985.138
    L  =K4/$K$15   <- as written in L4  (pattern 6 of 9 in this row)  fmt 0%
        values: L=0.07009039073
    M  =J4*(1+P4)   <- as written in M4  (pattern 7 of 9 in this row)  fmt #,##0
        values: M=1199772
    N  ='Source Workings'!F14   <- as written in N4  (pattern 8 of 9 in this row)  fmt #,##0
        values: N=5488697.258
    O  =N4/$N$15   <- as written in O4  (pattern 9 of 9 in this row)  fmt 0%
        values: O=0.06512485406
    P  entered values: P=0.035  fmt 0.0%
[5] A="Mozambique*"
    B:E,G,J,M  entered values: B=110000, C=307166.036, D=1648571.776, E=1955737.812, G=1030000, J=2000000, M=2070000  fmt #,##0
    F  =E5/$E$15   <- as written in F5  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0.03295092235
    H  ='Source Workings'!F19*0.5+'Source Workings'!F20*0.5   <- as written in H5  (pattern 2 of 7 in this row)  fmt #,##0
        values: H=5797498
    I  =H5/$H$15   <- as written in I5  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.09149014428
    K  ='Source Workings'!F20*0.5+'Source Workings'!F21*0.5   <- as written in K5  (pattern 4 of 7 in this row)  fmt #,##0
        values: K=10120000
    L  =K5/$K$15   <- as written in L5  (pattern 5 of 7 in this row)  fmt 0%
        values: L=0.1373580162
    N  ='Source Workings'!F21*0.5+'Source Workings'!F22*0.5   <- as written in N5  (pattern 6 of 7 in this row)  fmt #,##0
        values: N=12210000
    O  =N5/$N$15   <- as written in O5  (pattern 7 of 7 in this row)  fmt 0%
        values: O=0.1448749003
[6] A="Nigeria"
    B:E,G,J,M  entered values: B=6080000, C=743758.364, D=24087141.64, E=24830900, G=7000000, J=7210000, M=7440000  fmt #,##0
    F  =E6/$E$15   <- as written in F6  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0.4183592773
    H  ='Source Workings'!F28   <- as written in H6  (pattern 2 of 7 in this row)  fmt #,##0
        values: H=29802099.31
    I  =H6/$H$15   <- as written in I6  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.4703060468
    K  ='Source Workings'!F29   <- as written in K6  (pattern 4 of 7 in this row)  fmt #,##0
        values: K=31680327.29
    L  =K6/$K$15   <- as written in L6  (pattern 5 of 7 in this row)  fmt 0%
        values: L=0.4299947538
    N  ='Source Workings'!F30   <- as written in N6  (pattern 6 of 7 in this row)  fmt #,##0
        values: N=32690934.12
    O  =N6/$N$15   <- as written in O6  (pattern 7 of 7 in this row)  fmt 0%
        values: O=0.3878866357
[7] A="Togo"
    B:E,G,J,M  entered values: B=490000, C=116517.198, D=1070684.802, E=1187202, G=500000, J=510000, M=530000  fmt #,##0
    F  =E7/$E$15   <- as written in F7  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0.02000237489
    H  ='Source Workings'!F36   <- as written in H7  (pattern 2 of 7 in this row)  fmt #,##0
        values: H=1311430.612
    I  =H7/$H$15   <- as written in I7  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.02069564766
    K  ='Source Workings'!F37   <- as written in K7  (pattern 4 of 7 in this row)  fmt #,##0
        values: K=1337659.224
    L  =K7/$K$15   <- as written in L7  (pattern 5 of 7 in this row)  fmt 0%
        values: L=0.01815595034
    N  ='Source Workings'!F38   <- as written in N7  (pattern 6 of 7 in this row)  fmt #,##0
        values: N=1326516.449
    O  =N7/$N$15   <- as written in O7  (pattern 7 of 7 in this row)  fmt 0%
        values: O=0.01573947078
[8] A="Uganda"
    B:E,G,J,M  entered values: B=75000, C=270354.84, D=790771.6, E=1061126.44, G=125000, J=350000, M=360000  fmt #,##0
    F  =E8/$E$15   <- as written in F8  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0.01787821185
    H  ='Source Workings'!F44   <- as written in H8  (pattern 2 of 7 in this row)  fmt #,##0
        values: H=1768544.067
    I  =H8/$H$15   <- as written in I8  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.02790934155
    K  ='Source Workings'!F45   <- as written in K8  (pattern 4 of 7 in this row)  fmt #,##0
        values: K=2625000
    L  =K8/$K$15   <- as written in L8  (pattern 5 of 7 in this row)  fmt 0%
        values: L=0.03562893206
    N  ='Source Workings'!F46   <- as written in N8  (pattern 6 of 7 in this row)  fmt #,##0
        values: N=2700000
    O  =N8/$N$15   <- as written in O8  (pattern 7 of 7 in this row)  fmt 0%
        values: O=0.03203621874
[9] A="New country"
    B:E,G,J,M  entered values: B=0, C=0, D=0, E=0, G=0, J=150000, M=1000000  fmt #,##0
    F  =E9/$E$15   <- as written in F9  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0
    H  ='Source Workings'!F52   <- as written in H9  (pattern 2 of 7 in this row)  fmt #,##0
        values: H=200000
    I  =H9/$H$15   <- as written in I9  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.003156194078
    K  ='Source Workings'!F53   <- as written in K9  (pattern 4 of 7 in this row)  fmt #,##0
        values: K=1350000
    L  =K9/$K$15   <- as written in L9  (pattern 5 of 7 in this row)  fmt 0%
        values: L=0.01832345077
    N  ='Source Workings'!F54   <- as written in N9  (pattern 6 of 7 in this row)  fmt #,##0
        values: N=6750000
    O  =N9/$N$15   <- as written in O9  (pattern 7 of 7 in this row)  fmt 0%
        values: O=0.08009054684
[10] A="Above-country"
    C:E  entered values: C=206291.58, D=733821.021, E=940112.601  fmt #,##0
    F  =E10/$E$15   <- as written in F10  (pattern 1 of 5 in this row)  fmt 0.0%
        values: F=0.01583933036
    H,K,N  =SUM(H3:H9)*0.02   <- as written in H10  (pattern 2 of 5 in this row)  fmt #,##0
        values: H=1069276.423, K=1243226.328, N=1422152.633
    I  =H10/$H$15   <- as written in I10  (pattern 3 of 5 in this row)  fmt 0.0%
        values: I=0.01687421957
    L  =K10/$K$15   <- as written in L10  (pattern 4 of 5 in this row)  fmt 0.0%
        values: L=0.01687421957
    O  =N10/$N$15   <- as written in O10  (pattern 5 of 5 in this row)  fmt 0.0%
        values: O=0.01687421957
    G,J,M  EMPTY (no value, no formula)
[11] A="Research"
    C:E  entered values: C=220349.0849, D=1207383.915, E=1427733  fmt #,##0
    F  =E11/$E$15   <- as written in F11  (pattern 1 of 5 in this row)  fmt 0.0%
        values: F=0.02405492133
    H,K,N  =SUM(H3:H10)*0.03   <- as written in H11  (pattern 2 of 5 in this row)  fmt #,##0
        values: H=1635992.927, K=1902136.281, N=2175893.529
    I  =H11/$H$15   <- as written in I11  (pattern 3 of 5 in this row)  fmt 0.0%
        values: I=0.02581755594
    L  =K11/$K$15   <- as written in L11  (pattern 4 of 5 in this row)  fmt 0.0%
        values: L=0.02581755594
    O  =N11/$N$15   <- as written in O11  (pattern 5 of 5 in this row)  fmt 0.0%
        values: O=0.02581755594
    G,J,M  EMPTY (no value, no formula)
[12] A="External relations"
    C:E  entered values: C=30833.18, D=264096.82, E=294930  fmt #,##0
    F  =E12/$E$15   <- as written in F12  (pattern 1 of 5 in this row)  fmt 0.0%
        values: F=0.004969078916
    H,K,N  =SUM(H3:H10)*0.0075   <- as written in H12  (pattern 2 of 5 in this row)  fmt #,##0
        values: H=408998.2317, K=475534.0703, N=543973.3821
    I  =H12/$H$15   <- as written in I12  (pattern 3 of 5 in this row)  fmt 0.0%
        values: I=0.006454388985
    L  =K12/$K$15   <- as written in L12  (pattern 4 of 5 in this row)  fmt 0.0%
        values: L=0.006454388985
    O  =N12/$N$15   <- as written in O12  (pattern 5 of 5 in this row)  fmt 0.0%
        values: O=0.006454388985
    G,J,M  EMPTY (no value, no formula)
[13] A="Management fee (12%)"
    C:D,H,K,N  =SUM(C3:C12)*0.12   <- as written in C13  (pattern 1 of 6 in this row)  fmt #,##0
        values: C=447222.6416, D=5010094.174, H=6789370.646, K=7893865.567, N=9029958.144
    E  =C13+D13   <- as written in E13  (pattern 2 of 6 in this row)  fmt #,##0
        values: E=5457316.816
    F  =E13/$E$15   <- as written in F13  (pattern 3 of 6 in this row)  fmt 0%
        values: F=0.09194669219
    I  =H13/$H$15   <- as written in I13  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.1071428571
    L  =K13/$K$15   <- as written in L13  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.1071428571
    O  =N13/$N$15   <- as written in O13  (pattern 6 of 6 in this row)  fmt 0%
        values: O=0.1071428571
    G,J,M  EMPTY (no value, no formula)
[14] A="Borno (incl. management fee)**"
    B:E,G:H,J:K,M:N  entered values: B=2250000, C=0, D=8418095.193, E=8418095.193, G=0, H=0, J=0, K=0, M=0, N=0  fmt #,##0
    F  =E14/$E$15   <- as written in F14  (pattern 1 of 4 in this row)  fmt 0%
        values: F=0.1418308729
    I  =H14/$H$15   <- as written in I14  (pattern 2 of 4 in this row)  fmt 0%
        values: I=0
    L  =K14/$K$15   <- as written in L14  (pattern 3 of 4 in this row)  fmt 0%
        values: L=0
    O  =N14/$N$15   <- as written in O14  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0
[15] A="Total"
    B:E,G:H,J:K,M:N  =SUM(B3:B14)   <- as written in B15  fmt #,##0
        values: B=12105000, C=4174077.988, D=55178974.15, E=59353052.14, G=11865000, H=63367459.36, J=13542350, K=73676078.63, M=14838632.25, N=84279609.34
    F,I,L  EMPTY (no value, no formula)
[16] B="*Due to local seasonality patterns, annual SMC campaign costs in Mozambique do not align with the calendar year. With the exception of the 2021 budget, which is based on a detailed forecast, an even split between calendar years is assumed for the purpose of the budget projections. Target population and assumptions refer to the calendar year at the time of the start of the campaign. **Borno budget …"
[19] A="Assumptions"
    B,G,J,M  entered values: B=2021, G=2022, J=2023, M=2024
    C:F,H:I,K:L  EMPTY (no value, no formula)
[20] B="- Country budgets include SPAQ, COVID-19 commodities and international freight costs, as well as SMC implementation and Malaria Consortium operational costs at country level - Basic COVID-19 commodities (face masks, hand sanitiser) are assumed to be required throughout the forecasting period - Above-country budgets include global staff and travel, cross-cutting costs such as M&E software licenses …"
[21] A="Burkina Faso" | B="- 27 health districts in 6 regions - Malaria Consortium will procure SPAQ for 2 additional health districts (target population: 100,000) that are otherwise supported by UNICEF - 11 health districts (30% of the target population) implement 5 cycles" | G="- As in 2021, assuming population growth of 3.5% - Roll-out of a digital platform (50% of the target population)" | J="- Decrease of Malaria Consortium's support for SMC, resulting in a 20% reduction in target population reached - Other funders have the capacity to fill the gap, so Burkina Faso maintains 100% geographical coverage - Roll-out of a digital platform (50% of the target population)" | M="- As in 2023, assuming population growth of 3.5%"
[22] A="Chad" | B="- 26 health districts in 6 regions" | G="- As in 2021, assuming population growth of 3.5%" | J="- Decrease of Malaria Consortium's support for SMC, resulting in a 20% reduction in target population reached - Other funders have the capacity to fill the gap, so Chad maintains 100% geographical coverage - Roll-out of a digital platform (25% of the target population)" | M="- As in 2023, assuming population growth of 3.5% - Roll-out of a digital platform (50% of the target population)"
[23] A="Mozambique" | B="- Remaining costs from 2020/21 campaign (2 districts, target population 70,000) - 50% of 2021/22 campaign costs (4 districts)" | G="- 50% of 2021/22 campaign costs (4 districts) - Transition from research to at-scale implementation in 2022/23 campaign, assuming phase 2 research results are positive - Expansion to all of Nampula province (approximate target population 1,030,000), assuming eligibility has been confirmed" | J="- Expansion to another eligible province (total target population estimated at 2,000,000) - Other donors will support other provinces that are considered eligible" | M="- As in 2023, assuming population growth of 3.5%"
[24] A="Nigeria" | B="- 101 LGAs in 6 states (Bauchi, Kebbi, Kogi, Nasarawa, Plateau, Sokoto) - 3 states (Kogi, Nasarawa, Plateau; 46% of the total target population) implement 5 cycles - Phase 2 of Reveal geospatial platform testing - 2 additional LGAs in Bauchi generally supported by KOICA, but some activities (e.g. state-level training, household surveys), will be co-funded using philanthropic funding - One-off supp…" | G="- Expansion to an additional 12 LGAs (additional target population 690,000) to cover the entire state of Kogi - 10 LGAs in a fourth state (target population 1,070,000) will implement 5 cycles (55% of the total target population) - Population growth differs by state, but generally between 2.7% and 3.4% - Roll-out of a digital platform (25% of the target population)" | J="- As in 2022, assuming average population growth of 3.2% - Roll-out of a digital platform (50% of the target population)" | M="- As in 2023, assuming average population growth of 3.2% - Roll-out of a digital platform (25% of the target population)"
[25] A="Togo" | B="- Malaria Consortium covers operational costs in 7 districts in 1 region (target population 190,000) - We also cover some planning, training and M&E costs in an additional 12 districts in 2 regions (target population 300,000) - Cost of SPAQ covered by Global Fund (2 regions) and UNICEF (1 region)" | G="- As in 2021, assuming population growth of 3% - Roll-out of a digital platform (50% of the target population)" | J="- As in 2022, assuming population growth of 3% - Roll-out of a digital platform (50% of the target population)" | M="- As in 2023, assuming population growth of 3%"
[26] A="Uganda" | B="- 2 districts (target population 75,000) - All districts implement 5 cycles" | G="- 4 districts, assuming similar phase 2 research design as in Mozambique 2021/22" | J="- Expension to Karamoja region, assuming phase 2 research results are positive and eligibility has been confirmed (estimated target population 350,000)" | M="- As in 2023, assuming population growth of 3.5%"
[27] A="New country" | B="- Assuming results from the research in Mozambique and Uganda remain positive, will develop an internal strategy for exploring the use of SMC in East & Southern Africa, including identifying priority countries for a potential expansion" | G="- We will initiate discussions with malaria programmes in priority countries - Some costs for scoping visits, determining eligible areas, establishing a presence in-country etc." | J="- Roll-out of SMC in a new country in East & Southern Africa - Target population assumed at 150,000" | M="- Further scale up, assumed to target population of 1,000,000"
[28] A="Above-country" | B="- Limited travel costs due to COVID-19 restrictions" | G="- Total above-country budget assumed at 2% of country budgets" | J="- Total above-country budget assumed at 2% of country budgets" | M="- Total above-country budget assumed at 2% of country budgets"
[29] A="Research" | B="- Few remaining costs relating to 2019 studies (5 cycles Burkina Faso, age eligibility Chad, vitamin A supplementation Nigeria) - Some outstanding costs relating to 2020 COVID-19 IPC measures adherence study (Burkina Faso, Chad, Nigeria) & Reveal pilot (Nigeria) - Some outstanding costs from the philanthropically supported phase 1 research in Mozambique - Co-funding arrangement with Bill & Melinda…" | G="- Phase 2 research in Uganda, including determining eligible areas - Follow-up research in Mozambique, most likely on resistance and its impact on effectiveness of SMC - Further research studies to be determined - Total research budget assumed at 3% of country and above-country budgets" | J="- Total research budget assumed at 3% of country and above-country budgets - Likely to include continued research on the effectiveness of SMC in East & Southern Africa, including a new country" | M="- Total research budget assumed at 3% of country and above-country budgets"
[30] A="External relations" | B="- Limited activities due to COVID-19 restrictions" | G="- Total external relations budget assumed at 0.75% of country and above-country budgets" | J="- Total external relations budget assumed at 0.75% of country and above-country budgets" | M="- Total external relations budget assumed at 0.75% of country and above-country budgets"
```
