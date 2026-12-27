# Source Targeted children

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Evidence Action, GiveWell grant investigation plan, March 2022 (unpublished)"
[3] B="2022-23 State Targets" | D="Children 6 -59 months" | E="Children 5-9 years: government schools" | F="Children 5-9 years: private schools" | G="Children 5-9 years: out of school boys and girls" | H="Children 10-19 years: government schools" | I="Children 10-19 years: private schools" | J="Children 10-19 years: out of school girls" | K="Total"
[4] B="Rajasthan" | C="Estimate"
    D:E,G:H,J:K  entered values: D=7989806, E=4213081, G=1372617, H=4786522, J=139610, K=18501636  fmt #,##0
    F,I  EMPTY (no value, no formula)
[5] C="Source" | D="Census extrapolation by NHM" | E="UDISE 2020-21 enrollment data" | G="Extrapolation based on census and UDISE 2020-21 enrollment data" | H="UDISE 2020-21 enrollment data" | J="ICDS dept"
[6] B="Haryana" | C="Estimate"
    D:F,H:K  entered values: D=2428263, E=957811, F=1540761, H=1280139, I=1823442, J=7365, K=8037781  fmt #,##0
    G  EMPTY (no value, no formula)
[7] C="Source" | D="AMB dashboard 2022" | E:F="UDISE 2021-22 enrollment data" | H:I="UDISE 2021-22 enrollment data" | J="AMB dashboard 2022"
[8] B="Jharkhand" | C="Estimate"
    D:F,H:K  entered values: D=3699571, E=2641412, F=1162167, H=2111539, I=945629, J=1645736, K=12206054  fmt #,##0
    G  EMPTY (no value, no formula)
[9] C="Source" | D="Census extrapolation" | E:F="UDISE 2019-20 enrollment data" | H:I="UDISE 2019-20 enrollment data" | J="RBSK cell agreed target"
[10] B="Madhya Pradesh" | C="Estimate"
    D:F,H:K  entered values: D=7284616, E=4167545, F=154485, H=4985967, I=154243, J=743617, K=17490473  fmt #,##0
    G  EMPTY (no value, no formula)
[11] C="Source" | D="ICDS dept" | E="UDISE 2019-20 enrollment data" | F="UDISE 2019-20 enrollment data for private school pilot districts" | H:I="UDISE 2019-20 enrollment data" | J="ICDS dept"
[12] B="Uttarakhand" | C="Estimate"
    D:E,H,J:K  entered values: D=1049603, E=533778, H=728671, J=61203, K=2373255  fmt #,##0
    F:G,I  EMPTY (no value, no formula)
[13] C="Source" | D="AMB dashboard 2022" | E="UDISE 2019-20 enrollment data" | H="UDISE 2019-20 enrollment data" | J="AMB dashboard 2020"
[14] B="Total"
    D:K  entered values: D=22451859, E=12513627, F=2857413, G=1372617, H=13892838, I=2923314, J=2597531, K=58609199  fmt #,##0
[16] A="GW calcs"
[17] B="Proportion of targeted children in the 0-14 age bracket" [note]
    C  =(sum(D14:G14)+sum(H14:J14)*(5/10))/K14   <- as written in C17  fmt 0%
        values: C=0.8343802395
[18] B="Proportion of targeted children in the 15+ age bracket" [note]
    C  =(sum(H14:J14)*(5/10))/K14   <- as written in C18  fmt 0%
        values: C=0.1656197605
[20] B="Number of targeted children aged 5-19, assuming 35% of children 5-19 attend private school" | D="“Advocating for the expansion of states’ IFA programs to include private school children is another area that we’re tackling. In India, ~35% of children 5-19 years attend private schools, but IFA delivery to private schools hasn’t been a priority for state governments given the challenges faced with outreach to private schools.” Evidence Action, GiveWell grant investigation plan, March 2022, (unpu…"
    C  =sum(E14,G14,H14,J14)/(1-0.35)   <- as written in C20  fmt #,##0
        values: C=46733250.77
[21] B="Proportion of targeted children in the 5-19 age bracket"
    C  =sum(E14:J14)/K14   <- as written in C21  fmt 0.00%
        values: C=0.6169226097
[22] B="Number of targeted children, assuming 35% of children 5-19 attend private school"
    C  =C20/C21   <- as written in C22  fmt #,##0
        values: C=75752209.49
[23] B="Percent increase in target population, assuming 35% of children 5-19 attend private school"
    C  =C22/K14   <- as written in C23  fmt 0.00%
        values: C=1.292496925
[25] B="Children <3 years as a % of all children 6-59 months" [note]
    C  =(3*12-6)/54   <- as written in C25  fmt 0%
        values: C=0.5555555556
[26] B="Children <3 years as a % of all children targeted"
    C  =D14/K14*C25   <- as written in C26  fmt 0%
        values: C=0.2128207724
[28] B="Percentage of children in each state"
[29] B="Haryana"
    C  =K6/K14   <- as written in C29  fmt 0%
        values: C=0.1371419698
[30] B="Jharkhand"
    C  =K8/K14   <- as written in C30  fmt 0%
        values: C=0.208261744
[31] B="Madhya Pradesh"
    C  =K10/K14   <- as written in C31  fmt 0%
        values: C=0.2984253888
[32] B="Rajasthan"
    C  =K4/K14   <- as written in C32  fmt 0%
        values: C=0.3156780218
[33] B="Uttarakhand"
    C  =K12/K14   <- as written in C33  fmt 0%
        values: C=0.04049287553
```
