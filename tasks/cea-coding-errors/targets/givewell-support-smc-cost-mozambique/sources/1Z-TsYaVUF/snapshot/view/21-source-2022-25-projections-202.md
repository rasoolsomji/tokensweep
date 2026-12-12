# Source 2022-25 projections (202

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Budget line"
    B,G,I,K  entered values: B=2022, G=2023, I=2024, K=2025
    C:F,H,J  EMPTY (no value, no formula)
[2] B="Actuals Jan-Apr (USD)" | C="Committed funds" | D="Forecast May-Dec (USD)" | E="Total budget (USD)" | F="%" | G="Budget (USD)" | H="%" | I="Budget (USD)" | J="%" | K="Budget (USD)" | L="%" | M="Rough guess of 2026 budget (added by GW)"
[3] A="Burkina Faso"
    B:D  entered values: B=3227930.94, C=0, D=5567217.596  fmt #,##0
    E  =SUM(B3:D3)   <- as written in E3  (pattern 1 of 9 in this row)  fmt #,##0
        values: E=8795148.536
    F  =E3/$E$16   <- as written in F3  (pattern 2 of 9 in this row)  fmt 0%
        values: F=0.1049867472
    G  ='Source Country budgets (2022)'!F14   <- as written in G3  (pattern 3 of 9 in this row)  fmt #,##0
        values: G=9330192.162
    H  =G3/$G$16   <- as written in H3  (pattern 4 of 9 in this row)  fmt 0%
        values: H=0.09763908005
    I  ='Source Country budgets (2022)'!F25   <- as written in I3  (pattern 5 of 9 in this row)  fmt #,##0
        values: I=9399595.302
    J  =I3/$I$16   <- as written in J3  (pattern 6 of 9 in this row)  fmt 0%
        values: J=0.07945213201
    K  ='Source Country budgets (2022)'!F36   <- as written in K3  (pattern 7 of 9 in this row)  fmt #,##0
        values: K=9933257.325
    L  =K3/$K$16   <- as written in L3  (pattern 8 of 9 in this row)  fmt 0%
        values: L=0.07286700579
    M  =(K3/I3)*K3   <- as written in M3  (pattern 9 of 9 in this row)  fmt #,##0
        values: M=10497218.01
[4] A="Chad"
    B:D  entered values: B=1905848.48, C=0, D=3425455.966  fmt #,##0
    E  =SUM(B4:D4)   <- as written in E4  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=5331304.446
    F  =E4/$E$16   <- as written in F4  (pattern 2 of 8 in this row)  fmt 0%
        values: F=0.06363921088
    G  ='Source Country budgets (2022)'!F15   <- as written in G4  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=5385150.621
    H  =G4/$G$16   <- as written in H4  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.05635480422
    I  ='Source Country budgets (2022)'!F26   <- as written in I4  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=5439540.642
    J  =I4/$I$16   <- as written in J4  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.04597890519
    K  ='Source Country budgets (2022)'!F37   <- as written in K4  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=5776248.208
    L  =K4/$K$16   <- as written in L4  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.04237259721
[5] A="Mozambique"
    B,D  entered values: B=747223.63, D=4624379.698  fmt #,##0
    C  ='Source Funds in bank (2022)'!B17   <- as written in C5  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=1436310
    E  =SUM(B5:D5)   <- as written in E5  (pattern 2 of 9 in this row)  fmt #,##0
        values: E=6807913.328
    F  =E5/$E$16   <- as written in F5  (pattern 3 of 9 in this row)  fmt 0%
        values: F=0.08126533315
    G  ='Source Mozambique (2022)'!F4   <- as written in G5  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=11201736.88
    H  =G5/$G$16   <- as written in H5  (pattern 5 of 9 in this row)  fmt 0%
        values: H=0.1172245185
    I  ='Source Mozambique (2022)'!F6   <- as written in I5  (pattern 6 of 9 in this row)  fmt #,##0
        values: I=15454051.31
    J  =I5/$I$16   <- as written in J5  (pattern 7 of 9 in this row)  fmt 0%
        values: J=0.1306287436
    K  ='Source Mozambique (2022)'!F8   <- as written in K5  (pattern 8 of 9 in this row)  fmt #,##0
        values: K=16386451.74
    L  =K5/$K$16   <- as written in L5  (pattern 9 of 9 in this row)  fmt 0%
        values: L=0.1202054507
[6] A="Nigeria"
    B,D  entered values: B=14686374.49, D=29761114.69  fmt #,##0
    C  ='Source Funds in bank (2022)'!B18   <- as written in C6  (pattern 1 of 10 in this row)  fmt #,##0
        values: C=1592590.228
    E  =SUM(B6:D6)   <- as written in E6  (pattern 2 of 10 in this row)  fmt #,##0
        values: E=46040079.41
    F  =E6/$E$16   <- as written in F6  (pattern 3 of 10 in this row)  fmt 0%
        values: F=0.5495755029
    G  ='Source Country budgets (2022)'!F16   <- as written in G6  (pattern 4 of 10 in this row)  fmt #,##0
        values: G=40914011.5
    H  =G6/$G$16   <- as written in H6  (pattern 5 of 10 in this row)  fmt 0%
        values: H=0.4281590749
    I  ='Source Country budgets (2022)'!F27   <- as written in I6  (pattern 6 of 10 in this row)  fmt #,##0
        values: I=44463302
    J  =I6/$I$16   <- as written in J6  (pattern 7 of 10 in this row)  fmt 0%
        values: J=0.3758357702
    K  ='Source Country budgets (2022)'!F38   <- as written in K6  (pattern 8 of 10 in this row)  fmt #,##0
        values: K=50006759.22
    L  =K6/$K$16   <- as written in L6  (pattern 9 of 10 in this row)  fmt 0%
        values: L=0.3668326204
    M  =(K6/I6)*K6   <- as written in M6  (pattern 10 of 10 in this row)  fmt #,##0
        values: M=56241346.34
[7] A="South Sudan"
    B,D  entered values: B=0, D=1120374.685  fmt #,##0
    C  ='Source Funds in bank (2022)'!B19+'Source Funds in bank (2022)'!B20   <- as written in C7  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=33104.78
    E  =SUM(B7:D7)   <- as written in E7  (pattern 2 of 9 in this row)  fmt #,##0
        values: E=1153479.465
    F  =E7/$E$16   <- as written in F7  (pattern 3 of 9 in this row)  fmt 0%
        values: F=0.01376896098
    G  ='Source Country budgets (2022)'!F17   <- as written in G7  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=6600000
    H  =G7/$G$16   <- as written in H7  (pattern 5 of 9 in this row)  fmt 0%
        values: H=0.06906802316
    I  ='Source Country budgets (2022)'!F28   <- as written in I7  (pattern 6 of 9 in this row)  fmt #,##0
        values: I=10000000
    J  =I7/$I$16   <- as written in J7  (pattern 7 of 9 in this row)  fmt 0%
        values: J=0.08452718384
    K  ='Source Country budgets (2022)'!F39   <- as written in K7  (pattern 8 of 9 in this row)  fmt #,##0
        values: K=11250000
    L  =K7/$K$16   <- as written in L7  (pattern 9 of 9 in this row)  fmt 0%
        values: L=0.08252618334
[8] A="Togo"
    B:D  entered values: B=133316, C=0, D=1274285  fmt #,##0
    E  =SUM(B8:D8)   <- as written in E8  (pattern 1 of 9 in this row)  fmt #,##0
        values: E=1407601
    F  =E8/$E$16   <- as written in F8  (pattern 2 of 9 in this row)  fmt 0%
        values: F=0.01680238256
    G  ='Source Country budgets (2022)'!F18   <- as written in G8  (pattern 3 of 9 in this row)  fmt #,##0
        values: G=1478860.801
    H  =G8/$G$16   <- as written in H8  (pattern 4 of 9 in this row)  fmt 0%
        values: H=0.0154760594
    I  ='Source Country budgets (2022)'!F29   <- as written in I8  (pattern 5 of 9 in this row)  fmt #,##0
        values: I=1792045.131
    J  =I8/$I$16   <- as written in J8  (pattern 6 of 9 in this row)  fmt 0%
        values: J=0.01514765283
    K  ='Source Country budgets (2022)'!F40   <- as written in K8  (pattern 7 of 9 in this row)  fmt #,##0
        values: K=1882767.416
    L  =K8/$K$16   <- as written in L8  (pattern 8 of 9 in this row)  fmt 0%
        values: L=0.01381134302
    M  =(K8/I8)*K8   <- as written in M8  (pattern 9 of 9 in this row)  fmt #,##0
        values: M=1978082.516
[9] A="Uganda"
    B,D  entered values: B=541298.66, D=1039086.491  fmt #,##0
    C  ='Source Funds in bank (2022)'!B21   <- as written in C9  (pattern 1 of 9 in this row)  fmt #,##0
        values: C=3447.19
    E  =SUM(B9:D9)   <- as written in E9  (pattern 2 of 9 in this row)  fmt #,##0
        values: E=1583832.341
    F  =E9/$E$16   <- as written in F9  (pattern 3 of 9 in this row)  fmt 0%
        values: F=0.01890603723
    G  ='Source Country budgets (2022)'!F19   <- as written in G9  (pattern 4 of 9 in this row)  fmt #,##0
        values: G=1603091.283
    H  =G9/$G$16   <- as written in H9  (pattern 5 of 9 in this row)  fmt 0%
        values: H=0.01677611301
    I  ='Source Country budgets (2022)'!F30   <- as written in I9  (pattern 6 of 9 in this row)  fmt #,##0
        values: I=4695784.456
    J  =I9/$I$16   <- as written in J9  (pattern 7 of 9 in this row)  fmt 0%
        values: J=0.0396921436
    K  ='Source Country budgets (2022)'!F41   <- as written in K9  (pattern 8 of 9 in this row)  fmt #,##0
        values: K=4617130.067
    L  =K9/$K$16   <- as written in L9  (pattern 9 of 9 in this row)  fmt 0%
        values: L=0.03386969977
[10] A="Côte d'Ivoire"
    B:D  entered values: B=0, C=0, D=100000  fmt #,##0
    E  =SUM(B10:D10)   <- as written in E10  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=100000
    F  =E10/$E$16   <- as written in F10  (pattern 2 of 8 in this row)  fmt 0.0%
        values: F=0.001193689303
    G  ='Source Country budgets (2022)'!F20   <- as written in G10  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=3750000
    H  =G10/$G$16   <- as written in H10  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.03924319498
    I  ='Source Country budgets (2022)'!F31   <- as written in I10  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=5625000
    J  =I10/$I$16   <- as written in J10  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.04754654091
    K  ='Source Country budgets (2022)'!F42   <- as written in K10  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=8648437.5
    L  =K10/$K$16   <- as written in L10  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.06344200344
[11] A="New country"
    B:D,G  entered values: B=0, C=0, D=0, G=0  fmt #,##0
    E  =SUM(B11:D11)   <- as written in E11  (pattern 1 of 7 in this row)  fmt #,##0
        values: E=0
    F  =E11/$E$16   <- as written in F11  (pattern 2 of 7 in this row)  fmt 0%
        values: F=0
    H  =G11/$G$16   <- as written in H11  (pattern 3 of 7 in this row)  fmt 0%
        values: H=0
    I  ='Source Country budgets (2022)'!F32   <- as written in I11  (pattern 4 of 7 in this row)  fmt #,##0
        values: I=2500000
    J  =I11/$I$16   <- as written in J11  (pattern 5 of 7 in this row)  fmt 0%
        values: J=0.02113179596
    K  ='Source Country budgets (2022)'!F43   <- as written in K11  (pattern 6 of 7 in this row)  fmt #,##0
        values: K=6000000
    L  =K11/$K$16   <- as written in L11  (pattern 7 of 7 in this row)  fmt 0%
        values: L=0.04401396445
[12] A="Above-country"
    B:C  entered values: B=206950.34, C=0  fmt #,##0
    D  =679840.458033333   <- as written in D12  (pattern 1 of 7 in this row)  fmt #,##0
        values: D=679840.458
    E  =SUM(B12:D12)   <- as written in E12  (pattern 2 of 7 in this row)  fmt #,##0
        values: E=886790.798
    F  =E12/$E$16   <- as written in F12  (pattern 3 of 7 in this row)  fmt 0%
        values: F=0.01058552689
    G,I,K  =SUM(G3:G11)*0.015   <- as written in G12  (pattern 4 of 7 in this row)  fmt #,##0
        values: G=1203945.649, I=1490539.783, K=1717515.772
    H  =G12/$G$16   <- as written in H12  (pattern 5 of 7 in this row)  fmt 0%
        values: H=0.01259911302
    J  =I12/$I$16   <- as written in J12  (pattern 6 of 7 in this row)  fmt 0%
        values: J=0.01259911302
    L  =K12/$K$16   <- as written in L12  (pattern 7 of 7 in this row)  fmt 0%
        values: L=0.01259911302
[13] A="Research"
    B:C  entered values: B=386911.68, C=0  fmt #,##0
    D  =1692381.75619941+369346.797133333   <- as written in D13  (pattern 1 of 7 in this row)  fmt #,##0
        values: D=2061728.553
    E  =SUM(B13:D13)   <- as written in E13  (pattern 2 of 7 in this row)  fmt #,##0
        values: E=2448640.233
    F  =E13/$E$16   <- as written in F13  (pattern 3 of 7 in this row)  fmt 0%
        values: F=0.02922915653
    G,I,K  =SUM(G3:G11)*0.045   <- as written in G13  (pattern 4 of 7 in this row)  fmt #,##0
        values: G=3611836.946, I=4471619.348, K=5152547.316
    H  =G13/$G$16   <- as written in H13  (pattern 5 of 7 in this row)  fmt 0%
        values: H=0.03779733907
    J  =I13/$I$16   <- as written in J13  (pattern 6 of 7 in this row)  fmt 0%
        values: J=0.03779733907
    L  =K13/$K$16   <- as written in L13  (pattern 7 of 7 in this row)  fmt 0%
        values: L=0.03779733907
[14] A="External relations"
    B:D  entered values: B=50078.83, C=0, D=193250.4179  fmt #,##0
    E  =SUM(B14:D14)   <- as written in E14  (pattern 1 of 6 in this row)  fmt #,##0
        values: E=243329.2479
    F  =E14/$E$16   <- as written in F14  (pattern 2 of 6 in this row)  fmt 0.0%
        values: F=0.002904595203
    G,I,K  =SUM(G3:G11)*0.003   <- as written in G14  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=240789.1297, I=298107.9565, K=343503.1544
    H  =G14/$G$16   <- as written in H14  (pattern 4 of 6 in this row)  fmt 0.0%
        values: H=0.002519822604
    J  =I14/$I$16   <- as written in J14  (pattern 5 of 6 in this row)  fmt 0.0%
        values: J=0.002519822604
    L  =K14/$K$16   <- as written in L14  (pattern 6 of 6 in this row)  fmt 0.0%
        values: L=0.002519822604
[15] A="Management fee (12%)"
    B:D,G,I,K  =SUM(B3:B14)*0.12   <- as written in B15  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=2626311.966, C=367854.2638, D=5981608.026, G=10238353.8, I=12675550.31, K=14605754.13
    E  =SUM(B15:D15)   <- as written in E15  (pattern 2 of 6 in this row)  fmt #,##0
        values: E=8975774.256
    F  =E15/$E$16   <- as written in F15  (pattern 3 of 6 in this row)  fmt 0%
        values: F=0.1071428571
    H  =G15/$G$16   <- as written in H15  (pattern 4 of 6 in this row)  fmt 0%
        values: H=0.1071428571
    J  =I15/$I$16   <- as written in J15  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.1071428571
    L  =K15/$K$16   <- as written in L15  (pattern 6 of 6 in this row)  fmt 0%
        values: L=0.1071428571
[16] A="Total"
    B:E,G,I,K  =SUM(B3:B15)   <- as written in B16  fmt #,##0
        values: B=24512245.02, C=3433306.462, D=55828341.58, E=83773893.06, G=95557968.76, I=118305136.2, K=136320371.8
    F,H,J  EMPTY (no value, no formula)
[17] A="Sahel renewal (added by GW)"
    G,I,K,M  =G3+G6+G8   <- as written in G17  fmt #,##0
        values: G=51723064.46, I=55654942.43, K=61822783.96, M=68716646.87
    H,J,L  EMPTY (no value, no formula)
[19] A="Assumptions"
    B,G,I,K  entered values: B=2022, G=2023, I=2024, K=2025
    C:F,H,J  EMPTY (no value, no formula)
[20] A="General assumptions" | B="- Country budgets include SMC medicines, COVID-19 commodities and international freight costs, as well as SMC implementation and Malaria Consortium operational costs at country level - Basic COVID-19 commodities (face masks, hand sanitiser) are assumed to be required throughout the forecasting period - Above-country budgets include global staff and travel, cross-cutting costs such as M&E software …"
[21] A="Burkina Faso" | B="- 27 health districts in 6 regions fully supported with philanthropic funding (2.00m children) - 11 health districts (30% of the target population) will implement 5 cycles - Malaria Consortium has procured SPAQ for 2 additional health districts (target population: 110,000) that are otherwise supported by UNICEF" | G="- Geographical reach as in 2022: 2.07m children in 27 health districts fully supported with philantropic funding - 11 health districts (30% of the target population) implementing 5 cycles - Procurement of SPAQ for 2 health districts otherwise supported by UNICEF (110,000 children)" | I="- 2 health districts where Malaria Consortium supported procurement of SPAQ with philanthropic funding in previous years fully covered by UNICEF - Remaining health districts as in 2023, assuming 3.1% population growth - 2.14m children in 27 health districts fully supported with philantropic funding - 11 health districts (32% of the target population implementing 5 cycles)" | K="- As in 2024, assuming population growth of 3.1% - 2.20m children in 27 health districts fully supported with philantropic funding - 11 health districts (32% of the target population) implementing 5 cycles"
[22] A="Chad" | B="- 27 health districts in 6 regions fully supported with philanthropic funding (1.12m children) - 1 district was created as a new administrative unit in 2022, but the geographical coverage remained unchanged compared with 2021 - includes small pilot project testing a digital tool for collecting administrative data" | G="- Geographical reach as in 2022: 1.24m children in 27 health districts" | I="- As in 2023, assuming population growth of 3.6% - 1.29m children in 27 health districts" | K="- As in 2024, assuming population growth of 3.6% - 1.34m children in 27 health districts"
[23] A="Mozambique" | B="- Remaining costs relating to the 2021/22 campaign (4 districts, 110,000 children, SMC distribution stated in January 2022) - Approx. 70% of costs relating to the 2022/23 campaign, which will involve scale up to all 23 districts in Nampula province (1.23m children; SMC distribution expected to start in December 2022) - All non-research costs fully covered by philanthropic funding, including testin…" | G="- Approx. 30% of costs relating 2022/23 campaign (23 districts, 1.23m children) - Expansion to 1 additional province in Mozambique for the 2023/24 campaign (estimated additional target population 1m) plus population growth of 2.9% in Nampula - Approx. 70% of costs relating to the 2023/24 campaign (2.32m children)" | I="- Approx. 30% of costs relating to 2023/24 campaign (2.32m children) - Expansion to 1 additional province in Mozambique for the 2024/25 campaign (estimated additional target population 1m) plus population growth of 2.9% in provinces covered in 2023/24 - Approx. 70% of costs relating to the 2024/25 campaign (3.39m children) - Other donors expected to support other provinces that are considered elig…" | K="- Approx. 30% of costs relating to 2024/25 campaign (3.39m children)# - 2024/25 as in previous season, assuming population growth of 2.9% - Approx. 70% of costs relating to the 2025/26 campaign (3.48m children)"
[24] A="Nigeria" | B="- 152 LGAs in 9 states (Bauchi, Borno, FCT, Kebbi, Kogi, Nasarawa, Oyo, Plateau, Sokoto) fully supported with philanthropic funding (10.48m children) - 2 LGAs in Bauchi co-funded by KOICA through SMC Impact project (280,000 children; KOICA covers the majority of costs for 4 cycles, with philanthropic funding covering the cost of adding a 5th cycle) - 83 LGAs will implement 5 cycles (56% of the tar…" | G="- Borno to be covered by World Bank loan - 2 SMC Impact LGAs in Bauchi fully covered by KOICA funding - Remaining states/LGAs as in 2022: 125 LGAs in 8 states fully supported with philanthropic funding (8.84m children) - 81 LGAs implementing 5 cycles (70% of the target population)" | I="- As in 2023, assuming average population growth of 3.5% (growth rate differs by state, but is generally between 2.7% and 3.4%, except for FCT, where it is around 10%) - 125 LGAs in 8 states fully supported with philanthropic funding (9.15m children) - 81 LGAs implementing 5 cycles (70% of the target population)" | K="- SMC Impact project ends in 2024 and 2 KOICA-funded LGAs in Bauchi will revert to philanthropic funding - 127 LGAs in 8 states fully supported with philanthropic funding (9.79m children) - 83 LGAs implementing 5 cycles (71% of the target population)"
[25] A="South Sudan" | B="- 20,000 children in 1 county - 5 cycles - Cost of setting up project team and office" | G="- Scale-up to 5 counties in Aweil (estimated target population 440,000) - 5 cycles" | I="- Scale-up to Northern Bahr el Ghazal region (estimated target population 1,000,000 children) - 5 cycles" | K="- Scale-up to 2 regions (estimated target population 1.5m children) - 5 cycles"
[26] A="Togo" | B="- 12 districts in 2 regions co-funded with the Global Fund (310,000 children), with philanthropic funding covering planning, training and M&E costs - 7 districts in 1 region co-funded with UNICEF (190,000 children), with philanthropic funding covering the majority of SMC implementation costs - Cost of SPAQ is covered by Global Fund and UNICEF" | G="- As in 2022, assuming population growth of 2.5% - 320,000 children in 12 districts, co-funded by the Global Fund - 200,000 children in 7 districts, co-funded by UNICEF" | I="- As in 2023, assuming population growth of 2.5% - 320,000 children in 12 districts, co-funded by the Global Fund - 200,000 children in 7 districts, co-funded by UNICEF - 12 districts (61% of the target population) implementing 5 cycles" | K="- As in 2024, assuming population growth of 2.5% - 330,000 children in 12 districts, co-funded by the Global Fund - 210,000 children in 7 districts, co-funded by UNICEF - 12 districts (61% of the target population) implementing 5 cycles"
[27] A="Uganda" | B="- 130,000 children in 5 districts receiving SPAQ - 10,000 children in 2 districts receiving DP - 5 cycles in all districts - All non-research costs fully covered by philanthropic funding" | G="- 5 districts in Karamoja (190,000 children) - 5 cycles - Assuming Global Fund will cover the remaining 3 districts in Karamoja" | I="- 9 districts in Karamoja and expansion to 1 additional region (estimated total target population 750,000 children) - 5 cycles - Other donors expected to support other regions that are considered eligible" | K="- As in 2024, assuming population growth of 3.5% - Total target population 780,000 children - 5 cycles"
[28] A="Côte d'Ivoire" | B="- We have contacted the national malaria programme in Côte d'Ivoire to discuss the possibility of supporting the phased scale-up of SMC as of 2023 - Assuming agreement can be reached, some costs will be incurred in 2022 for establishing a presence in the country" | G="- Scale-up to an estimated target population of 500,000 children - 5 cycles" | I="- Scale-up to an estimated target population of 1m children - 5 cycles" | K="- Scale-up to an estimated target population of 1.5m children - 5 cycles"
[29] A="New country" | B="-" | G="-" | I="- Phased scale-up in a new country in east & southern Africa identified through the rapid assessments (e.g. DRC) - Estimated target population 250,000 children - 5 cycles" | K="- Scale-up to an estimated target population of 1m children"
[30] A="Above-country" | B="- Ability to travel and hold in-person meetings resumes in the second half of the year" | G="- Total above-country budget estimated at 1.5% of country budgets" | I="- Total above-country budget estimated at 1.5% of country budgets" | K="- Total above-country budget estimated at 1.5% of country budgets"
[31] A="Research" | B="- Few remaining costs relating to studies conducted in previous years - SMC implementation studies in Mozambique and Uganda co-funded by the Bill & Melinda Gates Foundation - New studies: SMC implementatio study (South Sudan); chemoprevention efficacy studies (Burkina Faso, Nigeria); SMC among nomadic populations (Chad); SMC & iCCM (Togo); rapid assessements induction phase - Ability to travel and…" | G="- Total research budget estimated at 4.5% of country budgets - Includes rapid assessments" | I="- Total research budget estimated at 4.5% of country budgets - Includes rapid assessments phase-out" | K="- Total research budget estimated at 4.5% of country budgets"
[32] A="External relations" | B="- Ability to travel and hold in-person meetings resumes in the second half of the year" | G="- Total external relations costs estimated at 0.3% of country budgets" | I="- Total external relations costs estimated at 0.3% of country budgets" | K="- Total external relations costs estimated at 0.3% of country budgets"
```
