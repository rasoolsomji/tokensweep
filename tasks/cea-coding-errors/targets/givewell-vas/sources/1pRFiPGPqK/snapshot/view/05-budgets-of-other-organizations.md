# Budgets of other organizations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="2022 VAS budgets of other organizations"
[3] A="Source: Helen Keller Intl, GiveWell Annual Report: Coverage Data, October 2023, Summary sheet (cell notes added by GiveWell)"
[4] N="GiveWell analysis - proportion of total funding that comes from "Other" (excluding UNICEF)"
[5] C="Spending by MoH" | E="Spending by Helen keller" | G="Spending by UNICEF" | I="Spending by Other" | K="Spending by global fund (World Banque)" | M="Other partners"
[6] C="National" | D="Sub National" | E="National" | F="Sub National" | G="National" | H="Sub National" | I="National" | J="Sub National" | K="National" | L="Sub National"
[7] A="Burkina Faso" | B="Round 1" | M="USAID, per diem CHV, PRSS, data validation meeting"
    C,E:F,H:I  entered values: C=573918, E=9133, F=175245, H=290084, I=98164  fmt "$"#,##0
    L  entered values: L=221521  fmt #,##0
    N  =SUM(I7:J7)/SUM(C7:F7,I7:L7)   <- as written in N7  fmt 0.00%
        values: N=0.09106282949
    D,G,J:K  EMPTY (no value, no formula)
[8] B="Round 2" | M="USAID, per diem CHV, PRSS, data validation meeting"
    C,E:F,H:I  entered values: C=573918, E=18981, F=160466, H=290084, I=98164  fmt "$"#,##0
    L  entered values: L=221521  fmt #,##0
    N  =SUM(I8:J8)/SUM(C8:F8,I8:L8)   <- as written in N8  fmt 0.00%
        values: N=0.09148129165
    D,G,J:K  EMPTY (no value, no formula)
[9] A="Cameroun" | B="Round 1" | C="No direct funding for activity implementation." | M="WHO, polio campaign"
    F,H:I  entered values: F=218299, H=9667.67, I=57972  fmt "$"#,##0
    N  =SUM(I9:J9)/SUM(C9:F9,I9:L9)   <- as written in N9  fmt 0.00%
        values: N=0.2098374422
    G,J:L  EMPTY (no value, no formula)
[10] B="Round 2" | C="No direct funding for activity implementation."
    E:F,H  entered values: E=40833, F=704104, H=585004  fmt "$"#,##0
    N  =SUM(I10:J10)/SUM(C10:F10,I10:L10)   <- as written in N10  fmt 0.00%
        values: N=0
    G,I:M  EMPTY (no value, no formula)
[11] B="Routine" | C="No direct funding for activity implementation."
    F  entered values: F=269303  fmt "$"#,##0
    N  =SUM(I11:J11)/SUM(C11:F11,I11:L11)   <- as written in N11  fmt 0.00%
        values: N=0
[12] A="Cote d'Ivoire" | B="Round 1" | C="No direct funding for activity implementation." | M="Nutrition International, 9 health districts"
    E:J  entered values: E=47871, F=797321, G=65824, H=43946, I=22787, J=61053  fmt "$"#,##0
    N  =SUM(I12:J12)/SUM(C12:F12,I12:L12)   <- as written in N12  fmt 0.00%
        values: N=0.09024446951
    K:L  EMPTY (no value, no formula)
[13] B="Round 2" | C="No direct funding for activity implementation."
    E:F  entered values: E=127597, F=466868  fmt "$"#,##0
    N  =SUM(I13:J13)/SUM(C13:F13,I13:L13)   <- as written in N13  fmt 0.00%
        values: N=0
    G:M  EMPTY (no value, no formula)
[14] A="DRC" | B="Round 1" | C="No direct funding for activity implementation."
    E:H  entered values: E=22240, F=398461, G=34500, H=447162  fmt "$"#,##0
    N  =SUM(I14:J14)/SUM(C14:F14,I14:L14)   <- as written in N14  fmt 0.00%
        values: N=0
    I:M  EMPTY (no value, no formula)
[15] B="Round 2" | C="No direct funding for activity implementation."
    E:H  entered values: E=56096, F=797488, G=18650, H=305921  fmt "$"#,##0
    N  =SUM(I15:J15)/SUM(C15:F15,I15:L15)   <- as written in N15  fmt 0.00%
        values: N=0
    I:M  EMPTY (no value, no formula)
[16] A="Guinea" | B="Round 1" | C="No direct funding for activity implementation."
    E:H  entered values: E=23200, F=597715, G=9995, H=313774  fmt "$"#,##0
    N  =SUM(I16:J16)/SUM(C16:F16,I16:L16)   <- as written in N16  fmt 0.00%
        values: N=0
    I:M  EMPTY (no value, no formula)
[17] B="Round 2" | C="No direct funding for activity implementation."
    E:H  entered values: E=21276, F=526014, G=35365, H=229639  fmt "$"#,##0
    N  =SUM(I17:J17)/SUM(C17:F17,I17:L17)   <- as written in N17  fmt 0.00%
        values: N=0
    I:M  EMPTY (no value, no formula)
[18] A="Kenya" | B="Round 1" | C="No direct funding for activity implementation."
    E:F  entered values: E=1594, F=352344  fmt "$"#,##0
    N  =SUM(I18:J18)/SUM(C18:F18,I18:L18)   <- as written in N18  fmt 0.00%
        values: N=0
    G:M  EMPTY (no value, no formula)
[19] B="Round 2" | C="No direct funding for activity implementation."
    E:F  entered values: E=1593, F=595942  fmt "$"#,##0
    N  =SUM(I19:J19)/SUM(C19:F19,I19:L19)   <- as written in N19  fmt 0.00%
        values: N=0
    G:M  EMPTY (no value, no formula)
[20] A="Niger" | B="Round 1" | C="No direct funding for activity implementation." | M="WHO, Polio campaign"
    E:J  entered values: E=22642, F=294309, G=201268, H=54962, I=130596, J=1669393  fmt "$"#,##0
    N  =SUM(I20:J20)/SUM(C20:F20,I20:L20)   <- as written in N20  fmt 0.00%
        values: N=0.8502787042
    K:L  EMPTY (no value, no formula)
[21] B="Round 2" | C="No direct funding for activity implementation." | M="GAVI, measles campaign"
    E:F,J  entered values: E=132305, F=1321435, J=3120684  fmt "$"#,##0
    N  =SUM(I21:J21)/SUM(C21:F21,I21:L21)   <- as written in N21  fmt 0.00%
        values: N=0.6822026117
    G:I,K:L  EMPTY (no value, no formula)
[22] A="Nigeria" | B="Round 1" | C="No direct funding for activity implementation."
    F  entered values: F=3147199  fmt "$"#,##0
    N  =SUM(I22:J22)/SUM(C22:F22,I22:L22)   <- as written in N22  fmt 0.00%
        values: N=0
[23] B="Round 2" | C="No direct funding for activity implementation."
    F  entered values: F=2777658  fmt "$"#,##0
    N  =SUM(I23:J23)/SUM(C23:F23,I23:L23)   <- as written in N23  fmt 0.00%
        values: N=0
[24] A="Mali" | B="Round 1" | C="No direct funding for activity implementation."
    E:J  entered values: E=51640, F=487016, G=26994, H=134284, I=33304, J=272643  fmt "$"#,##0
    N  =SUM(I24:J24)/SUM(C24:F24,I24:L24)   <- as written in N24  fmt 0.00%
        values: N=0.362237643
    K:M  EMPTY (no value, no formula)
[25] B="Round 2" | C="No direct funding for activity implementation."
    F,H  entered values: F=511579, H=535739  fmt "$"#,##0
    N  =SUM(I25:J25)/SUM(C25:F25,I25:L25)   <- as written in N25  fmt 0.00%
        values: N=0
    G,I:M  EMPTY (no value, no formula)
[27] A="2023 R1 VAS budgets of other organizations"
[28] A="Source: Helen Keller Intl, GiveWell Annual Report: Coverage Data, October 2023, Summary sheet (cell notes added by GiveWell)"
[30] C="Spending by MoH" | E="Spending by Helen keller" | G="Spending by UNICEF" | I="Spending by Other" | K="Spending by global fund (World Banque)" | M="Other partners"
[31] C="National" | D="Sub National" | E="National" | F="Sub National" | G="National" | H="Sub National" | I="National" | J="Sub National" | K="National" | L="Sub National"
[32] A="Burkina Faso" | B="Round 1" | M="USAID, per diem CHV, PRSS, data validation meeting"
    C,E:F,H:I  entered values: C=573918, E=26677, F=204106, H=421621, I=98164  fmt "$"#,##0
    L  entered values: L=221521  fmt #,##0
    N  =SUM(I32:J32)/SUM(C32:F32,I32:L32)   <- as written in N32  fmt 0.00%
        values: N=0.08730453777
    D,G,J:K  EMPTY (no value, no formula)
[33] A="Cameroun" | B="Round 1" | C="No direct funding for activity implementation."
    F  entered values: F=892983  fmt "$"#,##0
    N  =SUM(I33:J33)/SUM(C33:F33,I33:L33)   <- as written in N33  fmt 0.00%
        values: N=0
[34] A="Cote d'Ivoire" | B="Round 1" | C="No direct funding for activity implementation." | M="Fund from MUSKOKA, superision of national level in 6 districts"
    E:H,J  entered values: E=188323, F=734930, G=9643, H=63027, J=8225  fmt "$"#,##0
    N  =SUM(I34:J34)/SUM(C34:F34,I34:L34)   <- as written in N34  fmt 0.00%
        values: N=0.008830052884
    I,K:L  EMPTY (no value, no formula)
[35] A="DRC" | B="Round 1" | C="No direct funding for activity implementation."
    E:H  entered values: E=20482, F=844892, G=71993, H=41587  fmt "$"#,##0
    N  =SUM(I35:J35)/SUM(C35:F35,I35:L35)   <- as written in N35  fmt 0.00%
        values: N=0
    I:M  EMPTY (no value, no formula)
[36] A="Guinea" | B="Round 1" | C="No direct funding for activity implementation."
    E:H  entered values: E=43245, F=570286, G=2072, H=250670  fmt "$"#,##0
    N  =SUM(I36:J36)/SUM(C36:F36,I36:L36)   <- as written in N36  fmt 0.00%
        values: N=0
    I:M  EMPTY (no value, no formula)
[37] A="Kenya" | B="Round 1" | C="No direct funding for activity implementation." | M="Nutrition International and Vtamin Angels"
    E:G,I  entered values: E=106565, F=301306, G=30478, I=6618  fmt "$"#,##0
    N  =SUM(I37:J37)/SUM(C37:F37,I37:L37)   <- as written in N37  fmt 0.00%
        values: N=0.01596664809
    H,J:L  EMPTY (no value, no formula)
[38] A="Niger" | B="Round 1" | C="No direct funding for activity implementation." | M="local contribution, UNICEF and WHO provided funding exclusively for the polio campaign."
    E:J,L  entered values: E=34582, F=313913, G=132314, H=1016318, I=52230, J=1370115, L=2829  fmt "$"#,##0
    N  =SUM(I38:J38)/SUM(C38:F38,I38:L38)   <- as written in N38  fmt 0.00%
        values: N=0.8019224557
    K  EMPTY (no value, no formula)
[39] A="Nigeria" | B="Round 1" | C="No direct funding for activity implementation."
    F  entered values: F=1511567  fmt "$"#,##0
    N  =SUM(I39:J39)/SUM(C39:F39,I39:L39)   <- as written in N39  fmt 0.00%
        values: N=0
[40] A="Mali" | B="Round 1" | C="No direct funding for activity implementation." | H="Not yet available"
[43] A="2023 R2-2024 R1 VAS budgets of other organizations"
[44] A="Source: Helen Keller Intl, Program database annual report, October 2024 (see note below)"
[46] C="Spending by MoH" | E="Spending by Other"
[47] C="National" | D="Sub National" | E="National" | F="Sub National"
[48] A="Burkina Faso" | B="R2 2023"
    C,E  entered values: C=573918, E=249415.5  fmt "$"#,##0
[49] B="R1 2024"
    C,E  entered values: C=573918, E=249415.5  fmt "$"#,##0
[50] A="Cameroon" | B="R2 2023" | C="No direct funding for activity implementation."
[51] B="R1 2024"
[52] A="Cote d'Ivoire" | B="R2 2023" | C="No direct funding for activity implementation."
[53] B="R1 2024"
[54] A="DRC" | B="R2 2023" | C="No direct funding for activity implementation."
[55] B="R1 2024"
[56] A="Guinea" | B="R2 2023" | C="No direct funding for activity implementation."
[57] B="R1 2024"
[58] A="Kenya" | B="R2 2023" | C="No direct funding for activity implementation."
[59] B="R1 2024"
[60] A="Mali" | B="R2 2023" | C="No direct funding for activity implementation."
[61] B="R1 2024"
[62] A="Niger" | B="R2 2023" | C="No direct funding for activity implementation."
[63] B="R1 2024"
[64] A="Nigeria" | B="R2 2023" | C="No direct funding for activity implementation."
[65] B="R1 2024"
```
