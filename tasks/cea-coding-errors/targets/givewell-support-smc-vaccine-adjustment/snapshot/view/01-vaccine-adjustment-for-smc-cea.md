# Vaccine adjustment for SMC CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="--"
[2] I="Burkina Faso" | J="Chad" | K="Cote d'Ivoire" | L:O="DRC" | P="Mozambique" | Q:Y="Nigeria" | Z="South Sudan" | AA="Togo" | AB="Uganda" | AD="Notes"
[3] A="Main calculations" | F="unit" | G="type" | H="Overall" | L="Haut-Katanga" | M="Haut-Lomami" | N="Lualaba" | O="Tanganyika" | P="Nampula" | Q="Bauchi" | R="Borno" | S="FCT (Abuja)" | T="Kebbi" | U="Kogi" | V="Nasarawa" | W="Oyo" | X="Plateau" | Y="Sokoto" | Z="Northern Bahr El Ghazal" | AB="Karamoja"
[4] A="Coverage estimates"
[6] E="Proportion of eligible children that get vaccinated (2025)" | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I:AB  entered values: I=0.6, J=0, K=0.4, L=0.35, M=0.35, N=0.35, O=0.35, P=0.56, Q=0.35, R=0.35, S=0.35, T=0.35, U=0.35, V=0.35, W=0.35, X=0.35, Y=0.35, Z=0.45, AA=0.45, AB=0.56  fmt 0%
[7] E="Proportion of eligible children that get vaccinated (2026)" | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I:Z,AB  entered values: I=0.64, J=0.18, K=0.44, L=0.39, M=0.39, N=0.39, O=0.39, P=0.61, Q=0.39, R=0.39, S=0.39, T=0.39, U=0.39, V=0.39, W=0.39, X=0.39, Y=0.39, Z=0.48, AB=0.61  fmt 0%
    AA  =AA6+3%   <- as written in AA7  fmt 0%
        values: AA=0.48
[8] E="Proportion of eligible children that get vaccinated (2027)" | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I,K:Z,AB  entered values: I=0.67, K=0.48, L=0.42, M=0.42, N=0.42, O=0.42, P=0.65, Q=0.42, R=0.42, S=0.42, T=0.42, U=0.42, V=0.42, W=0.42, X=0.42, Y=0.42, Z=0.52, AB=0.65  fmt 0%
    J  =L6   <- as written in J8  (pattern 1 of 2 in this row)  fmt 0%
        values: J=0.35
    AA  =AA7+3%   <- as written in AA8  (pattern 2 of 2 in this row)  fmt 0%
        values: AA=0.51
[9] E="Proportion of eligible children that get vaccinated (2028)" | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I,K:Z,AB  entered values: I=0.7, K=0.52, L=0.43, M=0.43, N=0.43, O=0.43, P=0.68, Q=0.43, R=0.43, S=0.43, T=0.43, U=0.43, V=0.43, W=0.43, X=0.43, Y=0.43, Z=0.52, AB=0.68  fmt 0%
    J,AA  =J8+3%   <- as written in J9  fmt 0%
        values: J=0.38, AA=0.54
[10] E="Proportion of eligible children that get vaccinated (2029)" | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I,K:Z,AB  entered values: I=0.7, K=0.55, L=0.43, M=0.43, N=0.43, O=0.43, P=0.68, Q=0.43, R=0.43, S=0.43, T=0.43, U=0.43, V=0.43, W=0.43, X=0.43, Y=0.43, Z=0.52, AB=0.68  fmt 0%
    J,AA  =J9+3%   <- as written in J10  fmt 0%
        values: J=0.41, AA=0.57
[11] E="Proportion of eligible children that get vaccinated (2030)" [note] | F="%" | G="calc" | H="-"
    I:AB  =I10   <- as written in I11  fmt 0%
        values: I=0.7, J=0.41, K=0.55, L=0.43, M=0.43, N=0.43, O=0.43, P=0.68, Q=0.43, R=0.43, S=0.43, T=0.43, U=0.43, V=0.43, W=0.43, X=0.43, Y=0.43, Z=0.52, AA=0.57, AB=0.68
[13] A="Malaria mortality"
[15] E="Size of target population (arbitrary)" | F="#" | G="input"
    H  entered values: H=100000  fmt #,##0
[16] E="Share of u5 malaria mortality for children aged 0-5 months" | F="%" | G="input" | I:P="-" | R:AB="-" | AD="Month by month mortality breakdown from Carneiro et al 2010"
    H  entered values: H=0.212  fmt 0%
[17] E="Share of u5 malaria mortality for children aged 6-18 months" | F="%" | G="input" | I:P="-" | R:AB="-" | AD="Month by month mortality breakdown from Carneiro et al 2010"
    H  entered values: H=0.416  fmt 0%
[18] E="Share of u5 malaria mortality for children aged 19-30 months" | F="%" | G="input" | I:P="-" | R:AB="-" | AD="Month by month mortality breakdown from Carneiro et al 2010"
    H  entered values: H=0.201  fmt 0%
[19] E="Share of u5 malaria mortality for children aged 31-42 months" | F="%" | G="input" | I:P="-" | R:AB="-" | AD="Month by month mortality breakdown from Carneiro et al 2010"
    H  entered values: H=0.099  fmt 0%
[20] E="Share of u5 malaria mortality for children aged 43 - 54 months" | F="%" | G="input" | I:P="-" | R:AB="-" | AD="Month by month mortality breakdown from Carneiro et al 2010"
    H  entered values: H=0.055  fmt 0%
[21] E="Share of u5 malaria mortality for children aged 55-60 months" | F="%" | G="input" | I:P="-" | R:AB="-" | AD="Month by month mortality breakdown from Carneiro et al 2010"
    H  entered values: H=0.018  fmt 0%
[22] E="Total malaria-attributable mortality rate (including direct and indirect malaria deaths) for children under 5" | F="%" | G="input" | H="-" | AD="GiveWell, SMC CEA, 2025 version 1"
    I:AB  entered values: I=0.0084, J=0.0042, K=0.0043, L=0.0036, M=0.0042, N=0.0053, O=0.0063, P=0.0058, Q=0.0074, R=0.0037, S=0.0028, T=0.0063, U=0.0043, V=0.0036, W=0.0042, X=0.0038, Y=0.0066, Z=0.0054, AA=0.0032, AB=0.005  fmt 0.00%
[23] E="Annual number of deaths due to malaria in under-5 cohort" | F="#" | G="calc" | H="-"
    I:AB  =$H15*I22   <- as written in I23  fmt #,##0
        values: I=840, J=420, K=430, L=360, M=420, N=530, O=630, P=580, Q=740, R=370, S=280, T=630, U=430, V=360, W=420, X=380, Y=660, Z=540, AA=320, AB=500
[25] E="Of total malaria deaths, number that occurs among children aged..."
[26] E="...0-5 months" | F="#" | G="calc" | H="-"
    I:AB  =$H16*I$23   <- as written in I26  fmt #,##0
        values: I=178.08, J=89.04, K=91.16, L=76.32, M=89.04, N=112.36, O=133.56, P=122.96, Q=156.88, R=78.44, S=59.36, T=133.56, U=91.16, V=76.32, W=89.04, X=80.56, Y=139.92, Z=114.48, AA=67.84, AB=106
[27] E="...6-18 months" | F="#" | G="calc" | H="-"
    I:AB  =$H17*I$23   <- as written in I27  fmt #,##0
        values: I=349.44, J=174.72, K=178.88, L=149.76, M=174.72, N=220.48, O=262.08, P=241.28, Q=307.84, R=153.92, S=116.48, T=262.08, U=178.88, V=149.76, W=174.72, X=158.08, Y=274.56, Z=224.64, AA=133.12, AB=208
[28] E="...19-30 months" | F="#" | G="calc" | H="-"
    I:AB  =$H18*I$23   <- as written in I28  fmt #,##0
        values: I=168.84, J=84.42, K=86.43, L=72.36, M=84.42, N=106.53, O=126.63, P=116.58, Q=148.74, R=74.37, S=56.28, T=126.63, U=86.43, V=72.36, W=84.42, X=76.38, Y=132.66, Z=108.54, AA=64.32, AB=100.5
[29] E="...31-42 months" | F="#" | G="calc" | H="-"
    I:AB  =$H19*I$23   <- as written in I29  fmt #,##0
        values: I=83.16, J=41.58, K=42.57, L=35.64, M=41.58, N=52.47, O=62.37, P=57.42, Q=73.26, R=36.63, S=27.72, T=62.37, U=42.57, V=35.64, W=41.58, X=37.62, Y=65.34, Z=53.46, AA=31.68, AB=49.5
[30] E="...43-54 months" | F="#" | G="calc" | H="-"
    I:AB  =$H20*I$23   <- as written in I30  fmt #,##0
        values: I=46.2, J=23.1, K=23.65, L=19.8, M=23.1, N=29.15, O=34.65, P=31.9, Q=40.7, R=20.35, S=15.4, T=34.65, U=23.65, V=19.8, W=23.1, X=20.9, Y=36.3, Z=29.7, AA=17.6, AB=27.5
[31] E="...55-60 months" | F="#" | G="calc" | H="-"
    I:AB  =$H21*I$23   <- as written in I31  fmt #,##0
        values: I=15.12, J=7.56, K=7.74, L=6.48, M=7.56, N=9.54, O=11.34, P=10.44, Q=13.32, R=6.66, S=5.04, T=11.34, U=7.74, V=6.48, W=7.56, X=6.84, Y=11.88, Z=9.72, AA=5.76, AB=9
[33] A="Vaccine efficacy over time"
[35] E="Estimated mortality reduction, months 0-12 after primary series" | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I:AB  entered values: I=0.5, J=0.66, K=0.66, L=0.66, M=0.66, N=0.66, O=0.66, P=0.66, Q=0.66, R=0.66, S=0.66, T=0.66, U=0.66, V=0.66, W=0.66, X=0.66, Y=0.66, Z=0.66, AA=0.66, AB=0.66  fmt 0%
[36] E="Estimated mortality reduction, months 13-24 after primary series" [note] | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I:AB  entered values: I=0.32, J=0.42, K=0.42, L=0.42, M=0.42, N=0.42, O=0.42, P=0.42, Q=0.42, R=0.42, S=0.42, T=0.42, U=0.42, V=0.42, W=0.42, X=0.42, Y=0.42, Z=0.42, AA=0.42, AB=0.42  fmt 0%
[37] E="Estimated mortality reduction, months 25-36 after primary series" [note] | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I:AB  entered values: I=0.23, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3, V=0.3, W=0.3, X=0.3, Y=0.3, Z=0.3, AA=0.3, AB=0.3  fmt 0%
[38] E="Estimated mortality reduction, months 37-48 after primary series" [note] | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I:AB  entered values: I=0.16, J=0.22, K=0.22, L=0.22, M=0.22, N=0.22, O=0.22, P=0.22, Q=0.22, R=0.22, S=0.22, T=0.22, U=0.22, V=0.22, W=0.22, X=0.22, Y=0.22, Z=0.22, AA=0.22, AB=0.22  fmt 0%
[39] E="Estimated mortality reduction, months 49-60 after primary series" [note] | F="%" | G="input" | H="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt 0%
[41] A="Deaths averted by age cohort"
[43]
    E  entered values: E=2025
[44] E="Malaria deaths averted among children aged 6-18 months" | F="#" | G="calc" | H="-"
    I:AB  =I6*I$27*I35   <- as written in I44  fmt #,##0
        values: I=104.832, J=0, K=47.22432, L=34.59456, M=40.36032, N=50.93088, O=60.54048, P=89.177088, Q=71.11104, R=35.55552, S=26.90688, T=60.54048, U=41.32128, V=34.59456, W=40.36032, X=36.51648, Y=63.42336, Z=66.71808, AA=39.53664, AB=76.8768
[45] E="Malaria deaths averted among children aged 19-30 months" | F="#" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[46] E="Malaria deaths averted among children aged 31-42 months" | F="#" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[47] E="Malaria deaths averted among children aged 43-54 months" | F="#" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[48] E="Malaria deaths averted among children aged 55-60 months" | F="#" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[49] E="Overall number of deaths averted" | F="#" | G="calc" | H="-"
    I:AB  =sum(I44:I48)   <- as written in I49  fmt #,##0
        values: I=104.832, J=0, K=47.22432, L=34.59456, M=40.36032, N=50.93088, O=60.54048, P=89.177088, Q=71.11104, R=35.55552, S=26.90688, T=60.54048, U=41.32128, V=34.59456, W=40.36032, X=36.51648, Y=63.42336, Z=66.71808, AA=39.53664, AB=76.8768
[51]
    E  entered values: E=2026
[52] E="Malaria deaths averted among children aged 6-18 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I7*I$27*I35   <- as written in I52  fmt #,##0
        values: I=111.8208, J=20.756736, K=51.946752, L=38.548224, M=44.972928, N=56.751552, O=67.459392, P=97.139328, Q=79.238016, R=39.619008, S=29.981952, T=67.459392, U=46.043712, V=38.548224, W=44.972928, X=40.689792, Y=70.671744, Z=71.165952, AA=42.172416, AB=83.7408
[53] E="Malaria deaths averted among children aged 19-30 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I6*I$27*I36   <- as written in I53  fmt #,##0
        values: I=67.09248, J=0, K=30.05184, L=22.01472, M=25.68384, N=32.41056, O=38.52576, P=56.749056, Q=45.25248, R=22.62624, S=17.12256, T=38.52576, U=26.29536, V=22.01472, W=25.68384, X=23.23776, Y=40.36032, Z=42.45696, AA=25.15968, AB=48.9216
[54] E="Malaria deaths averted among children aged 31-42 months" | F="ppts" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[55] E="Malaria deaths averted among children aged 43-54 months" | F="ppts" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[56] E="Malaria deaths averted among children aged 55-60 months" | F="ppts" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[57] E="Overall number of deaths averted" | F="#" | G="calc" | H="-"
    I:AB  =sum(I52:I56)   <- as written in I57  fmt #,##0
        values: I=178.91328, J=20.756736, K=81.998592, L=60.562944, M=70.656768, N=89.162112, O=105.985152, P=153.888384, Q=124.490496, R=62.245248, S=47.104512, T=105.985152, U=72.339072, V=60.562944, W=70.656768, X=63.927552, Y=111.032064, Z=113.622912, AA=67.332096, AB=132.6624
[59]
    E  entered values: E=2027
[60] E="Malaria deaths averted among children aged 6-18 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I8*I$27*I35   <- as written in I60  fmt #,##0
        values: I=117.0624, J=40.36032, K=56.669184, L=41.513472, M=48.432384, N=61.117056, O=72.648576, P=103.50912, Q=85.333248, R=42.666624, S=32.288256, T=72.648576, U=49.585536, V=41.513472, W=48.432384, X=43.819776, Y=76.108032, Z=77.096448, AA=44.808192, AB=89.232
[61] E="Malaria deaths averted among children aged 19-30 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I7*I$28*I36   <- as written in I61  fmt #,##0
        values: I=34.578432, J=6.382152, K=15.972264, L=11.852568, M=13.827996, N=17.449614, O=20.741994, P=29.867796, Q=24.363612, R=12.181806, S=9.218664, T=20.741994, U=14.157234, V=11.852568, W=13.827996, X=12.511044, Y=21.729708, Z=21.881664, AA=12.966912, AB=25.7481
[62] E="Malaria deaths averted among children aged 31-42 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I6*I$29*I37   <- as written in I62  fmt #,##0
        values: I=11.47608, J=0, K=5.1084, L=3.7422, M=4.3659, N=5.50935, O=6.54885, P=9.64656, Q=7.6923, R=3.84615, S=2.9106, T=6.54885, U=4.46985, V=3.7422, W=4.3659, X=3.9501, Y=6.8607, Z=7.2171, AA=4.2768, AB=8.316
[63] E="Malaria deaths averted among children aged 43-54 months" | F="ppts" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[64] E="Malaria deaths averted among children aged 55-60 months" | F="ppts" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[65] E="Overall number of deaths averted" | F="#" | G="calc" | H="-"
    I:AB  =sum(I60:I64)   <- as written in I65  fmt #,##0
        values: I=163.116912, J=46.742472, K=77.749848, L=57.10824, M=66.62628, N=84.07602, O=99.93942, P=143.023476, Q=117.38916, R=58.69458, S=44.41752, T=99.93942, U=68.21262, V=57.10824, W=66.62628, X=60.28092, Y=104.69844, Z=106.195212, AA=62.051904, AB=123.2961
[67]
    E  entered values: E=2028
[68] E="Malaria deaths averted among children aged 6-18 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I9*I$27*I35   <- as written in I68  fmt #,##0
        values: I=122.304, J=43.819776, K=61.391616, L=42.501888, M=49.585536, N=62.572224, O=74.378304, P=108.286464, Q=87.364992, R=43.682496, S=33.057024, T=74.378304, U=50.766144, V=42.501888, W=49.585536, X=44.863104, Y=77.920128, Z=77.096448, AA=47.443968, AB=93.3504
[69] E="Malaria deaths averted among children aged 19-30 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I8*I$28*I36   <- as written in I69  fmt #,##0
        values: I=36.199296, J=12.40974, K=17.424288, L=12.764304, M=14.891688, N=18.791892, O=22.337532, P=31.82634, Q=26.237736, R=13.118868, S=9.927792, T=22.337532, U=15.246252, V=12.764304, W=14.891688, X=13.473432, Y=23.401224, Z=23.705136, AA=13.777344, AB=27.4365
[70] E="Malaria deaths averted among children aged 31-42 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I7*I$29*I37   <- as written in I70  fmt #,##0
        values: I=12.241152, J=2.24532, K=5.61924, L=4.16988, M=4.86486, N=6.13899, O=7.29729, P=10.50786, Q=8.57142, R=4.28571, S=3.24324, T=7.29729, U=4.98069, V=4.16988, W=4.86486, X=4.40154, Y=7.64478, Z=7.69824, AA=4.56192, AB=9.0585
[71] E="Malaria deaths averted among children aged 43-54 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I6*I$30*I38   <- as written in I71  fmt #,##0
        values: I=4.4352, J=0, K=2.0812, L=1.5246, M=1.7787, N=2.24455, O=2.66805, P=3.93008, Q=3.1339, R=1.56695, S=1.1858, T=2.66805, U=1.82105, V=1.5246, W=1.7787, X=1.6093, Y=2.7951, Z=2.9403, AA=1.7424, AB=3.388
[72] E="Malaria deaths averted among children aged 55-60 months" | F="ppts" | G="calc" | H="-"
    I:AB  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0  fmt #,##0
[73] E="Overall number of deaths averted" | F="#" | G="calc" | H="-"
    I:AB  =sum(I68:I72)   <- as written in I73  fmt #,##0
        values: I=175.179648, J=58.474836, K=86.516344, L=60.960672, M=71.120784, N=89.747656, O=106.681176, P=154.550744, Q=125.308048, R=62.654024, S=47.413856, T=106.681176, U=72.814136, V=60.960672, W=71.120784, X=64.347376, Y=111.761232, Z=111.440124, AA=67.525632, AB=133.2334
[75]
    E  entered values: E=2029
[76] E="Malaria deaths averted among children aged 6-18 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I10*I$27*I35   <- as written in I76  fmt #,##0
        values: I=122.304, J=47.279232, K=64.93344, L=42.501888, M=49.585536, N=62.572224, O=74.378304, P=108.286464, Q=87.364992, R=43.682496, S=33.057024, T=74.378304, U=50.766144, V=42.501888, W=49.585536, X=44.863104, Y=77.920128, Z=77.096448, AA=50.079744, AB=93.3504
[77] E="Malaria deaths averted among children aged 19-30 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I9*I$28*I36   <- as written in I77  fmt #,##0
        values: I=37.82016, J=13.473432, K=18.876312, L=13.068216, M=15.246252, N=19.239318, O=22.869378, P=33.295248, Q=26.862444, R=13.431222, S=10.164168, T=22.869378, U=15.609258, V=13.068216, W=15.246252, X=13.794228, Y=23.958396, Z=23.705136, AA=14.587776, AB=28.7028
[78] E="Malaria deaths averted among children aged 31-42 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I8*I$29*I37   <- as written in I78  fmt #,##0
        values: I=12.814956, J=4.3659, K=6.13008, L=4.49064, M=5.23908, N=6.61122, O=7.85862, P=11.1969, Q=9.23076, R=4.61538, S=3.49272, T=7.85862, U=5.36382, V=4.49064, W=5.23908, X=4.74012, Y=8.23284, Z=8.33976, AA=4.84704, AB=9.6525
[79] E="Malaria deaths averted among children aged 43-54 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I7*I$30*I38   <- as written in I79  fmt #,##0
        values: I=4.73088, J=0.91476, K=2.28932, L=1.69884, M=1.98198, N=2.50107, O=2.97297, P=4.28098, Q=3.49206, R=1.74603, S=1.32132, T=2.97297, U=2.02917, V=1.69884, W=1.98198, X=1.79322, Y=3.11454, Z=3.13632, AA=1.85856, AB=3.6905
[80] E="Malaria deaths averted among children aged 55-60 months" | F="ppts" | G="calc" | H="-"
    I:AB  =-I6*I$31*I39   <- as written in I80  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0
[81] E="Overall number of deaths averted" | F="#" | G="calc" | H="-"
    I:AB  =sum(I76:I80)   <- as written in I81  fmt #,##0
        values: I=177.669996, J=66.033324, K=92.229152, L=61.759584, M=72.052848, N=90.923832, O=108.079272, P=157.059592, Q=126.950256, R=63.475128, S=48.035232, T=108.079272, U=73.768392, V=61.759584, W=72.052848, X=65.190672, Y=113.225904, Z=112.277664, AA=71.37312, AB=135.3962
[83]
    E  entered values: E=2030
[84] E="Malaria deaths averted among children aged 6-18 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I11*I$27*I35   <- as written in I84  fmt #,##0
        values: I=122.304, J=47.279232, K=64.93344, L=42.501888, M=49.585536, N=62.572224, O=74.378304, P=108.286464, Q=87.364992, R=43.682496, S=33.057024, T=74.378304, U=50.766144, V=42.501888, W=49.585536, X=44.863104, Y=77.920128, Z=77.096448, AA=50.079744, AB=93.3504
[85] E="Malaria deaths averted among children aged 19-30 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I10*I$28*I36   <- as written in I85  fmt #,##0
        values: I=37.82016, J=14.537124, K=19.96533, L=13.068216, M=15.246252, N=19.239318, O=22.869378, P=33.295248, Q=26.862444, R=13.431222, S=10.164168, T=22.869378, U=15.609258, V=13.068216, W=15.246252, X=13.794228, Y=23.958396, Z=23.705136, AA=15.398208, AB=28.7028
[86] E="Malaria deaths averted among children aged 31-42 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I9*I$29*I37   <- as written in I86  fmt #,##0
        values: I=13.38876, J=4.74012, K=6.64092, L=4.59756, M=5.36382, N=6.76863, O=8.04573, P=11.71368, Q=9.45054, R=4.72527, S=3.57588, T=8.04573, U=5.49153, V=4.59756, W=5.36382, X=4.85298, Y=8.42886, Z=8.33976, AA=5.13216, AB=10.098
[87] E="Malaria deaths averted among children aged 43-54 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I8*I$30*I8   <- as written in I87  fmt #,##0
        values: I=20.73918, J=2.82975, K=5.44896, L=3.49272, M=4.07484, N=5.14206, O=6.11226, P=13.47775, Q=7.17948, R=3.58974, S=2.71656, T=6.11226, U=4.17186, V=3.49272, W=4.07484, X=3.68676, Y=6.40332, Z=8.03088, AA=4.57776, AB=11.61875
[88] E="Malaria deaths averted among children aged 55-60 months" | F="ppts" | G="calc" | H="-"
    I:AB  =I7*I$31*I9   <- as written in I88  fmt #,##0
        values: I=6.77376, J=0.517104, K=1.770912, L=1.086696, M=1.267812, N=1.599858, O=1.901718, P=4.330512, Q=2.233764, R=1.116882, S=0.845208, T=1.901718, U=1.297998, V=1.086696, W=1.267812, X=1.147068, Y=1.992276, Z=2.426112, AA=1.492992, AB=3.7332
[89] E="Overall number of deaths averted" | F="#" | G="calc" | H="-"
    I:AB  =sum(I84:I88)   <- as written in I89  fmt #,##0
        values: I=201.02586, J=69.90333, K=98.759562, L=64.74708, M=75.53826, N=95.32209, O=113.30739, P=171.103654, Q=133.09122, R=66.54561, S=50.35884, T=113.30739, U=77.33679, V=64.74708, W=75.53826, X=68.34414, Y=118.70298, Z=119.598336, AA=76.680864, AB=147.50315
[91] A="Outcomes"
[93] C="Mortality reduction among people under age 5 (treated population)"
[94] E="Beginning of malaria control program our grant would fund" | F="#" | G="input" | H="-"
    I:AB  entered values: I=2025, J=2026, K=2025, L=2025, M=2025, N=2025, O=2025, P=2025, Q=2025, R=2025, S=2025, T=2025, U=2025, V=2025, W=2025, X=2025, Y=2025, Z=2025, AA=2025, AB=2025  fmt 0
[95] E="End of malaria control program our grant would fund" | F="#" | G="input" | H="-"
    I:AB  entered values: I=2027, J=2027, K=2027, L=2027, M=2027, N=2027, O=2027, P=2027, Q=2027, R=2027, S=2027, T=2027, U=2027, V=2027, W=2027, X=2027, Y=2027, Z=2027, AA=2027, AB=2027  fmt 0
[96] E="Malaria deaths that would occur in 0-5 years cohort during the time the program runs (in the absence of malaria vaccines)" | F="#" | G="calc" | H="-"
    I:AB  =(I95-I94+1)*I23   <- as written in I96  fmt #,##0
        values: I=2520, J=840, K=1290, L=1080, M=1260, N=1590, O=1890, P=1740, Q=2220, R=1110, S=840, T=1890, U=1290, V=1080, W=1260, X=1140, Y=1980, Z=1620, AA=960, AB=1500
[97] E="Malaria deaths that were averted during grant period due to malaria vaccines" | F="#" | G="calc" | H="-"
    I,K:AB  =SUM(I49,I57,I65)   <- as written in I97  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=446.862192, K=206.97276, L=152.265744, M=177.643368, N=224.169012, O=266.465052, P=386.088948, Q=312.990696, R=156.495348, S=118.428912, T=266.465052, U=181.872972, V=152.265744, W=177.643368, X=160.724952, Y=279.153864, Z=286.536204, AA=168.92064, AB=332.8353
    J  =SUM(J57,J65)   <- as written in J97  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=67.499208
[98] E="Relative reduction in under 5 malaria mortality due to vaccines over grant period" | F="%" | G="calc" | H="-"
    I:AB  =-I97/I96   <- as written in I98  fmt 0%
        values: I=-0.1773262667, J=-0.0803562, K=-0.160444, L=-0.1409868, M=-0.1409868, N=-0.1409868, O=-0.1409868, P=-0.2218902, Q=-0.1409868, R=-0.1409868, S=-0.1409868, T=-0.1409868, U=-0.1409868, V=-0.1409868, W=-0.1409868, X=-0.1409868, Y=-0.1409868, Z=-0.1768742, AA=-0.175959, AB=-0.2218902
[100] A="Adjustments affecting under-5 lives saved"
[102] C="Supplemental charity-level adjustments"
[103] D="Risk of wastage"
[104] E="Double treatment" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=0  fmt 0%
[105] E="Ineffective goods" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=0  fmt 0%
[106] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=-0.05  fmt 0%
[107] D="Quality of monitoring and evaluation"
[108] E="Incomplete or unrepresentative monitoring results" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=0  fmt 0%
[109] E="Biased monitoring results" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=-0.05  fmt 0%
[110] D="Confidence in funds being used for intended purpose"
[111] E="Within-org fungibility" | F="%" | G="input" | I:AB="-"
    H  entered values: H=-0.05  fmt 0%
[113] D="Total supplemental charity-level adjustment" | F="%" | G="calc" | I:AB="-"
    H  =SUM($H104:$H111)   <- as written in H113  fmt 0%
        values: H=-0.15
[115] C="Supplemental intervention-level adjustments"
[116] D="Adjustments affecting under-5 lives saved"
[117] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=-0.1  fmt 0%
[118] E="Drug resistance" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=0  fmt 0%
[119] E="Subnational adjustments" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=0  fmt 0%
[120] E="Marginal funding goes to lower priority areas" | F="%" | G="input" | I:AB="-" | AD="GiveWell, CEA of malaria vaccines (RTS,S and R21), 2024 (unpublished)"
    H  entered values: H=0  fmt 0%
[122] D="Total supplemental intervention-level adjustment" | F="%" | G="calc" | I:AB="-"
    H  =SUM(H117:H120)   <- as written in H122  fmt 0%
        values: H=-0.1
[124] A="Final mortalities averted by vaccinations per 1,000 children targeted"
[126] C="Mortalities averted by malaria vaccines after supplemental adjustments"
[127] E="Malaria-attributable mortality rate reduction among children targeted for malaria vaccines (relative to baseline)" | F="%" | G="calc" | H="-"
    I:AB  =I98*(1+$H113)*(1+$H122)   <- as written in I127  fmt 0%
        values: I=-0.135654594, J=-0.061472493, K=-0.12273966, L=-0.107854902, M=-0.107854902, N=-0.107854902, O=-0.107854902, P=-0.169746003, Q=-0.107854902, R=-0.107854902, S=-0.107854902, T=-0.107854902, U=-0.107854902, V=-0.107854902, W=-0.107854902, X=-0.107854902, Y=-0.107854902, Z=-0.135308763, AA=-0.134608635, AB=-0.169746003
[128] E="Malaria-attributable mortality rate reduction among children targeted for malaria vaccines (absolute)" | F="ppts" | G="calc" | H="-"
    I:AB  =I127*I22   <- as written in I128  fmt 0.00%
        values: I=-0.00113949859, J=-0.0002581844706, K=-0.000527780538, L=-0.0003882776472, M=-0.0004529905884, N=-0.0005716309806, O=-0.0006794858826, P=-0.0009845268174, Q=-0.0007981262748, R=-0.0003990631374, S=-0.0003019937256, T=-0.0006794858826, U=-0.0004637760786, V=-0.0003882776472, W=-0.0004529905884, X=-0.0004098486276, Y=-0.0007118423532, Z=-0.0007306673202, AA=-0.000430747632, AB=-0.000848730015
```
