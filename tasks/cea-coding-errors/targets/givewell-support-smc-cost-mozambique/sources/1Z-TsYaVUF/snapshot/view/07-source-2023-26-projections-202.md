# Source 2023-26 projections (202

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source: Malaria Consortium, Room for more funding analysis, 2023"
[2] A="Budget line"
    B,G,I,K  entered values: B=2023, G=2024, I=2025, K=2026
    C:F,H,J  EMPTY (no value, no formula)
[3] B="Actuals Jan-Apr (USD)" | C="Committed funds (USD)" | D="Forecast May-Dec (USD)" | E="Total budget (USD)" | F="%" | G="Budget (USD)" | H="%" | I="Budget (USD)" | J="%" | K="Budget (USD)" | L="%"
[4] A="Burkina Faso"
    B:D  entered values: B=3658367.64, C=0, D=5013153.091  fmt #,##0
    E  =SUM(B4:D4)   <- as written in E4  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=8671520.731
    F  =E4/$E$17   <- as written in F4  (pattern 2 of 8 in this row)  fmt 0%
        values: F=0.1265261482
    G  ='Source Country budgets (2023)'!F14   <- as written in G4  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=9162223.13
    H  =G4/$G$17   <- as written in H4  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.1251370896
    I  ='Source Country budgets (2023)'!F24   <- as written in I4  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=9262377.795
    J  =I4/$I$17   <- as written in J4  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.1086960956
    K  ='Source Country budgets (2023)'!F34   <- as written in K4  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=9988085.095
    L  =K4/$K$17   <- as written in L4  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.1087647744
[5] A="Chad"
    B:D,K  entered values: B=2011292.17, C=0, D=2646017.216, K=0  fmt #,##0
    E  =SUM(B5:D5)   <- as written in E5  (pattern 1 of 7 in this row)  fmt #,##0
        values: E=4657309.386
    F  =E5/$E$17   <- as written in F5  (pattern 2 of 7 in this row)  fmt 0%
        values: F=0.06795479545
    G  =E5*0.6   <- as written in G5  (pattern 3 of 7 in this row)  fmt #,##0
        values: G=2794385.632
    H  =G5/$G$17   <- as written in H5  (pattern 4 of 7 in this row)  fmt 0%
        values: H=0.03816555001
    I  =E5*0.4   <- as written in I5  (pattern 5 of 7 in this row)  fmt #,##0
        values: I=1862923.754
    J  =I5/$I$17   <- as written in J5  (pattern 6 of 7 in this row)  fmt 0%
        values: J=0.02186183106
    L  =K5/$K$17   <- as written in L5  (pattern 7 of 7 in this row)  fmt 0%
        values: L=0
[6] A="Mozambique"
    B:D  entered values: B=2282195.87, C=1479399.3, D=6499838.453  fmt #,##0
    E  =SUM(B6:D6)   <- as written in E6  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=10261433.62
    F  =E6/$E$17   <- as written in F6  (pattern 2 of 8 in this row)  fmt 0%
        values: F=0.1497245652
    G  ='Source Mozambique (2023)'!J10+'Source Mozambique (2023)'!G20   <- as written in G6  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=11748018.96
    H  =G6/$G$17   <- as written in H6  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.1604537327
    I  ='Source Mozambique (2023)'!J20+'Source Mozambique (2023)'!G30   <- as written in I6  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=11478568.89
    J  =I6/$I$17   <- as written in J6  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.1347035987
    K  ='Source Mozambique (2023)'!J30+'Source Mozambique (2023)'!G40   <- as written in K6  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=10210110.88
    L  =K6/$K$17   <- as written in L6  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.1111825136
[7] A="Nigeria"
    B:E  entered values: B=15142015.63, C=0, D=28210117.56, E=35160000  fmt #,##0
    F  =E7/$E$17   <- as written in F7  (pattern 1 of 7 in this row)  fmt 0%
        values: F=0.5130195162
    G  ='Source Country budgets (2023)'!F15+'Source Country budgets (2023)'!F16   <- as written in G7  (pattern 2 of 7 in this row)  fmt #,##0
        values: G=34336013.62
    H  =G7/$G$17   <- as written in H7  (pattern 3 of 7 in this row)  fmt 0%
        values: H=0.4689591981
    I  ='Source Country budgets (2023)'!F25   <- as written in I7  (pattern 4 of 7 in this row)  fmt #,##0
        values: I=39236086.15
    J  =I7/$I$17   <- as written in J7  (pattern 5 of 7 in this row)  fmt 0%
        values: J=0.4604443338
    K  ='Source Country budgets (2023)'!F35   <- as written in K7  (pattern 6 of 7 in this row)  fmt #,##0
        values: K=43326055.77
    L  =K7/$K$17   <- as written in L7  (pattern 7 of 7 in this row)  fmt 0%
        values: L=0.47179701
[8] A="South Sudan"
    B:D  entered values: B=213220.87, C=111617.5, D=843409.4995  fmt #,##0
    E  =SUM(B8:D8)   <- as written in E8  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=1168247.87
    F  =E8/$E$17   <- as written in F8  (pattern 2 of 8 in this row)  fmt 0%
        values: F=0.01704590321
    G  ='Source Country budgets (2023)'!F17   <- as written in G8  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=986995.3056
    H  =G8/$G$17   <- as written in H8  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.01348032221
    I  ='Source Country budgets (2023)'!F26   <- as written in I8  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=4492646.304
    J  =I8/$I$17   <- as written in J8  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.05272221919
    K  ='Source Country budgets (2023)'!F36   <- as written in K8  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=6738969.455
    L  =K8/$K$17   <- as written in L8  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.07338368524
[9] A="Togo"
    B:D  entered values: B=151009.54, C=0, D=1203289  fmt #,##0
    E  =SUM(B9:D9)   <- as written in E9  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=1354298.54
    F  =E9/$E$17   <- as written in F9  (pattern 2 of 8 in this row)  fmt 0%
        values: F=0.01976056831
    G  ='Source Country budgets (2023)'!F18   <- as written in G9  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=1415919.124
    H  =G9/$G$17   <- as written in H9  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.01933853778
    I  ='Source Country budgets (2023)'!F27   <- as written in I9  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=1702394.96
    J  =I9/$I$17   <- as written in J9  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.0199779894
    K  ='Source Country budgets (2023)'!F37   <- as written in K9  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=1779853.931
    L  =K9/$K$17   <- as written in L9  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.01938163417
[10] A="Uganda"
    B:D  entered values: B=504988.48, C=0, D=1298428.027  fmt #,##0
    E  =SUM(B10:D10)   <- as written in E10  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=1803416.507
    F  =E10/$E$17   <- as written in F10  (pattern 2 of 8 in this row)  fmt 0%
        values: F=0.02631364801
    G  ='Source Country budgets (2023)'!F19   <- as written in G10  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=2331054.217
    H  =G10/$G$17   <- as written in H10  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.03183739756
    I  ='Source Country budgets (2023)'!F28   <- as written in I10  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=4940526.245
    J  =I10/$I$17   <- as written in J10  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.05797819147
    K  ='Source Country budgets (2023)'!F38   <- as written in K10  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=5369116.896
    L  =K10/$K$17   <- as written in L10  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.05846674138
[11] A="Rapid assessments"
    B:D,G,I,K  entered values: B=64329.92, C=0, D=261603.536, G=700000, I=350000, K=0  fmt #,##0
    E  =SUM(B11:D11)   <- as written in E11  (pattern 1 of 5 in this row)  fmt #,##0
        values: E=325933.456
    F  =E11/$E$17   <- as written in F11  (pattern 2 of 5 in this row)  fmt 0%
        values: F=0.004755694651
    H  =G11/$G$17   <- as written in H11  (pattern 3 of 5 in this row)  fmt 0%
        values: H=0.009560557678
    J  =I11/$I$17   <- as written in J11  (pattern 4 of 5 in this row)  fmt 0%
        values: J=0.004107329059
    L  =K11/$K$17   <- as written in L11  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0
[12] A="New countries"
    B:D  entered values: B=0, C=0, D=50000  fmt #,##0
    E  =SUM(B12:D12)   <- as written in E12  (pattern 1 of 8 in this row)  fmt #,##0
        values: E=50000
    F  =E12/$E$17   <- as written in F12  (pattern 2 of 8 in this row)  fmt 0%
        values: F=0.0007295499378
    G  ='Source Country budgets (2023)'!F20+50000   <- as written in G12  (pattern 3 of 8 in this row)  fmt #,##0
        values: G=4327241.961
    H  =G12/$G$17   <- as written in H12  (pattern 4 of 8 in this row)  fmt 0%
        values: H=0.05910120908
    I  ='Source Country budgets (2023)'!F29+'Source Country budgets (2023)'!F30   <- as written in I12  (pattern 5 of 8 in this row)  fmt #,##0
        values: I=5393670.405
    J  =I12/$I$17   <- as written in J12  (pattern 6 of 8 in this row)  fmt 0%
        values: J=0.06329594054
    K  ='Source Country budgets (2023)'!F39+'Source Country budgets (2023)'!F40   <- as written in K12  (pattern 7 of 8 in this row)  fmt #,##0
        values: K=7421050.127
    L  =K12/$K$17   <- as written in L12  (pattern 8 of 8 in this row)  fmt 0%
        values: L=0.08081117005
[13] A="Above-country"
    B:D  entered values: B=271878.11, C=0, D=594992.6767  fmt #,##0
    E  =SUM(B13:D13)   <- as written in E13  (pattern 1 of 6 in this row)  fmt #,##0
        values: E=866870.7867
    F  =E13/$E$17   <- as written in F13  (pattern 2 of 6 in this row)  fmt 0%
        values: F=0.01264851057
    G,I,K  =SUM(G4:G12)*0.0175   <- as written in G13  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=1186532.409, I=1377585.904, K=1484581.738
    H  =G13/$G$17   <- as written in H13  (pattern 4 of 6 in this row)  fmt 0%
        values: H=0.01620558791
    J  =I13/$I$17   <- as written in J13  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.01616628176
    L  =K13/$K$17   <- as written in L13  (pattern 6 of 6 in this row)  fmt 0%
        values: L=0.01616628176
[14] A="Digital"
    B:D,G  entered values: B=18032.29, C=0, D=296480.01, G=500000  fmt #,##0
    E  =SUM(B14:D14)   <- as written in E14  (pattern 1 of 6 in this row)  fmt #,##0
        values: E=314512.3
    F  =E14/$E$17   <- as written in F14  (pattern 2 of 6 in this row)  fmt 0.0%
        values: F=0.004589048578
    H  =G14/$G$17   <- as written in H14  (pattern 3 of 6 in this row)  fmt 0.0%
        values: H=0.00682896977
    I,K  =SUM(I4:I12)*0.01   <- as written in I14  (pattern 4 of 6 in this row)  fmt #,##0
        values: I=787191.945, K=848332.4216
    J  =I14/$I$17   <- as written in J14  (pattern 5 of 6 in this row)  fmt 0.0%
        values: J=0.009237875289
    L  =K14/$K$17   <- as written in L14  (pattern 6 of 6 in this row)  fmt 0.0%
        values: L=0.009237875289
[15] A="Research"
    B:D  entered values: B=582646.43, C=0, D=3046396.759  fmt #,##0
    E  =SUM(B15:D15)   <- as written in E15  (pattern 1 of 6 in this row)  fmt #,##0
        values: E=3629043.189
    F  =E15/$E$17   <- as written in F15  (pattern 2 of 6 in this row)  fmt 0.0%
        values: F=0.05295136465
    G,I,K  =SUM(G4:G12)*0.05   <- as written in G15  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=3390092.598, I=3935959.725, K=4241662.108
    H  =G15/$G$17   <- as written in H15  (pattern 4 of 6 in this row)  fmt 0.0%
        values: H=0.04630167973
    J  =I15/$I$17   <- as written in J15  (pattern 5 of 6 in this row)  fmt 0.0%
        values: J=0.04618937644
    L  =K15/$K$17   <- as written in L15  (pattern 6 of 6 in this row)  fmt 0.0%
        values: L=0.04618937644
[16] A="External relations"
    B:D  entered values: B=96263.87, C=0, D=176554.1213  fmt #,##0
    E  =SUM(B16:D16)   <- as written in E16  (pattern 1 of 6 in this row)  fmt #,##0
        values: E=272817.9913
    F  =E16/$E$17   <- as written in F16  (pattern 2 of 6 in this row)  fmt 0.0%
        values: F=0.003980686972
    G,I,K  =SUM(G4:G12)*0.005   <- as written in G16  (pattern 3 of 6 in this row)  fmt #,##0
        values: G=339009.2598, I=393595.9725, K=424166.2108
    H  =G16/$G$17   <- as written in H16  (pattern 4 of 6 in this row)  fmt 0.0%
        values: H=0.004630167973
    J  =I16/$I$17   <- as written in J16  (pattern 5 of 6 in this row)  fmt 0.0%
        values: J=0.004618937644
    L  =K16/$K$17   <- as written in L16  (pattern 6 of 6 in this row)  fmt 0.0%
        values: L=0.004618937644
[17] A="Sub-total"
    B:E,G,I,K  =SUM(B4:B16)   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=24996240.82, C=1591016.8, D=50140279.95, E=68535404.38, G=73217486.22, I=85213528.05, K=91831984.64
    F,H,J,L  =SUM(F2:F16)   <- as written in F17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=1, H=1, J=1, L=1
[18] A="Management fee (12%)"
    B:E,G,I,K  =B17*0.12   <- as written in B18  fmt #,##0
        values: B=2999548.898, C=190922.016, D=6016833.593, E=8224248.526, G=8786098.346, I=10225623.37, K=11019838.16
    F,H,J  EMPTY (no value, no formula)
[19] A="Total"
    B:E,G,I,K  =B17+B18   <- as written in B19  fmt #,##0
        values: B=27995789.72, C=1781938.816, D=56157113.54, E=76759652.91, G=82003584.56, I=95439151.41, K=102851822.8
    F,H,J  EMPTY (no value, no formula)
[20] A="Sahel renewal (added by GW)"
    E,G,I,K  =E4+E7+E9   <- as written in E20  fmt #,##0
        values: E=45185819.27, G=44914155.87, I=50200858.91, K=55093994.8
    F,H,J  EMPTY (no value, no formula)
[22] A="Assumptions"
    B,G,I,K  entered values: B=2022, G=2023, I=2024, K=2025
    C:F,H,J  EMPTY (no value, no formula)
[23] A="General assumptions" | B="- Country budgets include SMC medicines, COVID-19 commodities and international freight costs, as well as SMC implementation costs (except those specifically relating to digitalisation) and Malaria Consortium operational costs at country level - Rapid assessment costs include all project costs that are not specifically related to research, i.e. commodities and SMC implementation, project managemen…"
[24] A="Burkina Faso" | B="- 27 health districts in 6 regions fully supported with philanthropic funding (2.07m children) - 11 health districts (30% of the target population) implementing 5 cycles - Malaria Consortium has procured SPAQ for 2 additional health districts (target population: 110,000, 4 cycles) that are otherwise supported by UNICEF - Around $175,000 relate to payments for the 2022 SMC round that were delayed i…" | G="- Scope and scale as in 2023" | I="- Scope and scale as in 2024" | K="- Scope and scale as in 2025"
[25] A="Chad" | B="- 27 health districts in 6 regions fully supported with philanthropic funding (1.24m children) - 4 cycles - Around $55,000 relate to a payment for a household survey conducted in 2022 where payment was delayed into 2023" | G="- 60% of 2023 budget (2-year transition phase following GiveWell's exit grant announcement)" | I="- 40% of 2023 budget (2-year transition phase following GiveWell's exit grant announcement)" | K="- Philanthropic funding no longer available"
[26] A="Mozambique" | B="- 23 districts fully supported with philanthropic funding in both the 2022/23 round (1.29m children, Jan-May 23, 4 cycles) and the 2023/24 round (1.50m children, Jan-Apr 2024, 4 cycles) - 2023 projections include 1% of SMC medicines/freight costs relating to the 2022/23 round and 100% of SMC medicines/freight costs relating to the 2023/24 round - For other commodities, 64% of the costs relating to…" | G="- Remaining costs of the 2023/24 round - Continued philanthropic support for 23 districts in Nampula in the 2024/25 round (1.54m children), while Global Fund and other donors cover other eligible provinces - Same cost split over the calendar years as in 2023 - Introduction of a 5th cycle in 2024/25 round" | I="- Same scope and scale as in 2024 (3% population growth)" | K="- Scope and scale as in 2025 (3% population growth) but not including portion of 2026/27 campaign cost that will only be incurred in 2027"
[27] A="Nigeria" | B="- 152 LGAs in 9 states (Bauchi, Borno, FCT, Kebbi, Kogi, Nasarawa, Oyo, Plateau, Sokoto) fully supported with philanthropic funding (10.90m children) - 81 LGAs implementing 5 cycles (56% of the target population) - 2 LGAs in Bauchi co-funded by KOICA through SMC Impact project (300,000 children; 5 cycles; KOICA covers the majority of costs but around $40,000 of philanthropic will be used to fund i…" | G="- Borno (27 LGAs, 2.11m children, 4 cycles) covered by World Bank loan - Scope and scale in remaining states as in 2023, including co-funding for SMC Impact LGAs" | I="- KOICA funding for 2 SMC Impact LGAs (310,000 children, 5 cycles) no longer available; all costs to be covered by philanthropic funding - Scope and scale in remaining states as in 2024" | K="- Scope and scale as in 2025"
[28] A="South Sudan" | B="- 60,000 children in 2 counties - 5 cycles - Includes cost of procuring AL as firstline antimalarial in intervention districts - Actuals January-April primarily reflect closing out costs relating to 2022 SMC round as continued funding for SMC in South Sudan was only secured in April" | G="- Scope and scale as in 2023" | I="- Scale-up to approx. 50% of children in Northern Bahr el Ghazal region (estimated target population 500,000 children) - 5 cycles" | K="- Scale-up to all counties in Northern Bahr-el-Ghazal (estimated target population 1,000,000) - 5 cycles"
[29] A="Togo" | B="- 12 districts in 2 regions co-funded with the Global Fund (310,000 children), with philanthropic funding covering planning, training and M&E costs - 7 districts in 1 region co-funded with UNICEF (190,000 children), with philanthropic funding covering the majority of SMC implementation costs - Cost of SPAQ is covered by Global Fund and UNICEF - 4 cycles" | G="- Scope and scale as in 2023" | I="- Introduction of 5 cycles for 60% of the target population - Otherwise, scope and scale as in 2024" | K="- Scope and scale as in 2025"
[30] A="Uganda" | B="- 190,000 children in 5 districts - 5 cycles - Global Fund funding SMC in the remaining 4 districts of Karamoja" | G="- No Global Fund funding available - Philanthropic funding to cover SMC in all 9 districts of Karamoja (100,000 additional children, 5 cycles)" | I="- Scope and scale as in 2024 - Global Fund to cover additional eligible regions" | K="- Scope and scale as in 2025"
[31] A="Rapid assessments" | B="- 2 assessments (Mozambique and 1 other country) - 5,000 children per country, 1 cycle" | G="- Estimated at $700,000 as full-size team will be in place during the entire year - Expecting additional assessments in at least 3 locations, but implementation costs will be low given the limited scale" | I="- Estimated at $350,00 assuming project will wind down over the course of the year" | K="- Project no longer active"
[32] A="New countries" | B="- Setting up costs in a new Sahelian country (e.g. Cameroon)" | G="- Estimated target population 1,000,000 where SMC has been delivered before - 50% receiving 4 cycles, 50% receiving 5 cycles - plus $50,000 setting up costs in another country (e.g. Côte d'Ivoire)" | I="- Scale and scope in country 1 as in 2024 - Estimated target population 100,000 in country 2, with 50% receiving 4 cycles and 50% receiving 5 cycles" | K="- Scale and scope in country 1 as in 2023 - Estimated target population 500,000 in country 2, with 50% receiving 4 cycles and 50% receiving 5 cycles"
[33] A="Above-country" | B="- No COVID-19 travel restrictions" | G="- Total above-country budget estimated at 1.75% of country budgets" | I="- Total above-country budget estimated at 1.75% of country budgets" | K="- Total above-country budget estimated at 1.75% of country budgets"
[34] A="Digital" | B="- Few costs relating to 2022 pilot in Chad - $210,000 in support of roll-out of digital tools in Nigeria and $10,000 for Uganda - $90,000 eGov pilot project in Mozambique" | G="- eGov pilots in Mozambique and Nigeria, estimated at $500,000" | I="- Further roll-out of eGov, estimated at 1% of country budgets" | K="- Further roll-out of eGov, estimated at 1% of country budgets"
[35] A="Research" | B="- Few remaining costs relating to studies conducted in previous years - xx for ongoing SMC implementation studies in Mozambique, Uganda and South Sudan, as well as chemoprevention efficacy study in Burkina Faso - $380,000 rapid assessments research costs - New studies: Chemoprevention efficacy of SPAQ & effectiveness of SMC (Nigeria); SMC among nomadic populations (Chad); integrating SMC into rout…" | G="- Total research budget estimated at 5% of country budgets - Does not include potential studies outside the scope of the current SMC research (e.g. on seasonal vaccination)" | I="- Total research budget estimated at 5% of country budgets" | K="- Total research budget estimated at 5% of country budgets"
[36] A="External relations" | B="- No COVID-19 travel restrictions" | G="- Total external relations costs estimated at 0.5% of country budgets" | I="- Total external relations costs estimated at 0.3% of country budgets" | K="- Total external relations costs estimated at 0.3% of country budgets"
```
