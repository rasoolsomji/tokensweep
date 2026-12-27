# Outputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="IFA Supplementation CEA Outputs Summary"
[3] B="Total Impact Y1-Y3" | G="EA Incremental Impact Y1-Y3"
[4] B="Rajasthan" | C="MP" | D="Jharkhand" | E="Haryana" | F="Total" | G="Rajasthan" | H="MP" | I="Jharkhand" | J="Haryana" | K="Total"
[5] A="Evidence Action Model"
[6] A="Cost per DALY averted"
    B:K  =B9/B12   <- as written in B6  fmt "$"#,##0
        values: B=75.97207374, C=59.96647371, D=229.1198848, E=57.40280193, F=74.6784196, G=94.3327019, H=64.81298147, I=255.6088684, J=111.4672095, K=100.7513976
[7] A="Cost per anemia case averted"
    B:K  =B9/B11   <- as written in B7  fmt "$"#,##0.00
        values: B=2.870479925, C=2.253723, D=6.20504368, E=2.096074742, F=2.73516171, G=3.589162349, H=2.440361683, I=6.586998395, J=4.086917964, K=3.604584832
[8] A="Cost per person treated"
    B:K  =B9/B10   <- as written in B8  fmt "$"#,##0.00
        values: B=0.3793420852, C=0.4093974396, D=0.5294207911, E=0.4231013119, F=0.4179197903, G=0.4497142928, H=0.4407280618, I=0.6106099563, J=0.7778530021, K=0.516850929
[9] A="Total cost"
    B  =SUM(Costs!B27:D27)   <- as written in B9  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: B=8073546.443
    C  =SUM(Costs!B50:D50)   <- as written in C9  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: C=9638005.011
    D  =SUM(Costs!B73:D73)   <- as written in D9  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: D=4672802.754
    E  =SUM(Costs!B96:D96)   <- as written in E9  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: E=3065891.972
    F,K  =SUM(B9:E9)   <- as written in F9  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: F=25450246.18, K=8964001.875
    G  =SUM(Costs!H27:J27)   <- as written in G9  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: G=2385906.726
    H  =SUM(Costs!H50:J50)   <- as written in H9  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: H=2726091.782
    I  =SUM(Costs!H73:J73)   <- as written in I9  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: I=2557638.672
    J  =SUM(Costs!H96:J96)   <- as written in J9  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: J=1294364.695
[10] A="Number of people treated"
    B:E  =SUM(Calculations!C54:C56)   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=21283023.31, C=23541927.92, D=8826254.715, E=7246236.033
    F,K  =SUM(B10:E10)   <- as written in F10  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=60897441.98, K=17343495.72
    G:J  =SUM(Calculations!C62:C64)   <- as written in G10  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=5305383.36, H=6185428.2, I=4188661.92, J=1664022.24
[11] A="# of anemia cases averted"
    B  =SUM(Impact!B177:D179,Impact!B182:D184,Impact!B187:D189,Impact!B192:D194)   <- as written in B11  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=2812612.056
    C  =SUM(Impact!G177:I179,Impact!G182:I184,Impact!G187:I189,Impact!G192:I194)   <- as written in C11  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=4276481.632
    D  =SUM(Impact!L177:N179,Impact!L182:N184,Impact!L187:N189,Impact!L192:N194)   <- as written in D11  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=753065.2473
    E  =SUM(Impact!Q177:S179,Impact!Q182:S184,Impact!Q187:S189,Impact!Q192:S194)   <- as written in E11  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=1462682.561
    F,K  =SUM(B11:E11)   <- as written in F11  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=9304841.496, K=2486833.378
    G  =SUM(Impact!B219:D221,Impact!B224:D226,Impact!B229:D231,Impact!B234:D236)   <- as written in G11  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=664753.0799
    H  =SUM(Impact!G219:I221,Impact!G224:I226,Impact!G229:I231,Impact!G234:I236)   <- as written in H11  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=1117085.144
    I  =SUM(Impact!L219:N221,Impact!L224:N226,Impact!L229:N231,Impact!L234:N236)   <- as written in I11  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=388285.9109
    J  =SUM(Impact!Q219:S221,Impact!Q224:S226,Impact!Q229:S231,Impact!Q234:S236)   <- as written in J11  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=316709.2431
[12] A="DALYs averted"
    B  =SUM(Impact!B214:D214)   <- as written in B12  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=106269.9232
    C  =SUM(Impact!G214:I214)   <- as written in C12  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=160723.2244
    D  =SUM(Impact!L214:N214)   <- as written in D12  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=20394.57534
    E  =SUM(Impact!Q214:S214)   <- as written in E12  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=53410.14496
    F,K  =SUM(B12:E12)   <- as written in F12  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=340797.8679, K=88971.48907
    G  =SUM(Impact!B256:D256)   <- as written in G12  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=25292.46675
    H  =SUM(Impact!G256:I256)   <- as written in H12  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=42060.89151
    I  =SUM(Impact!L256:N256)   <- as written in I12  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=10006.06391
    J  =SUM(Impact!Q256:S256)   <- as written in J12  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=11612.06691
[15] B="Total Impact (Y1)" | G="EA Incremental Impact (Y1)"
[16] B="Rajasthan" | C="MP" | D="Jharkhand" | E="Haryana" | F="Total" | G="Rajasthan" | H="MP" | I="Jharkhand" | J="Haryana" | K="Total"
[17] A="Evidence Action Model: Additional Model Outputs"
[18] A="Cost per DALY averted (excluding teacher time)"
    B:K  =B21/B24   <- as written in B18  fmt "$"#,##0
        values: B=82.05605812, C=65.19227297, D=279.6576309, E=61.19883638, F=80.69059783, G=135.2984431, H=89.01637876, I=353.8263323, J=169.3932643, K=142.4810823
[19] A="Cost per anemia case averted (excluding teacher time)"
    B:K  =B21/B23   <- as written in B19  fmt "$"#,##0.00
        values: B=3.096881734, C=2.449312206, D=7.726876005, E=2.233364524, F=2.967922868, G=5.147823267, H=3.3516767, I=9.131841966, J=6.21076259, K=5.098416013
[20] A="Cost per person treated (excluding teacher time)"
    B:K  =B21/B22   <- as written in B20  fmt "$"#,##0.00
        values: B=0.4128739608, C=0.4453944136, D=0.6374412112, E=0.4547956606, F=0.4590476826, G=0.6450111405, H=0.6053110841, I=0.8465151029, J=1.182079104, K=0.7310470346
[21] A="Total cost"
    B  =Costs!B27   <- as written in B21  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: B=2503146.975
    C  =Costs!B50   <- as written in C21  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: C=2959461.999
    D  =Costs!B73   <- as written in D21  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: D=1356234.496
    E  =Costs!B96   <- as written in E21  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: E=951365.2718
    F,K  =SUM(B21:E21)   <- as written in F21  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: F=7770208.742, K=2465343.828
    G  =Costs!H27   <- as written in G21  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: G=665394.989
    H  =Costs!H50   <- as written in H21  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: H=728021.0485
    I  =Costs!H73   <- as written in I21  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: I=689454.4176
    J  =Costs!H96   <- as written in J21  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: J=382473.3731
[22] A="Number of people treated (Y1)"
    B:E  =Calculations!C54   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6062738.784, C=6644587.155, D=2127622.865, E=2091852.131
    F,K  =SUM(B22:E22)   <- as written in F22  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=16926800.94, K=3372346.39
    G:J  =Calculations!C62   <- as written in G22  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=1031602.32, H=1202722.15, I=814462.04, J=323559.88
[23] A="# of anemia cases averted (Y1)"
    B  =SUM(Impact!B177:B179,Impact!B182:B184,Impact!B187:B189,Impact!B192:B194)   <- as written in B23  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=808279.8087
    C  =SUM(Impact!G177:G179,Impact!G182:G184,Impact!G187:G189,Impact!G192:G194)   <- as written in C23  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=1208282.877
    D  =SUM(Impact!L177:L179,Impact!L182:L184,Impact!L187:L189,Impact!L192:L194)   <- as written in D23  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=175521.7109
    E  =SUM(Impact!Q177:Q179,Impact!Q182:Q184,Impact!Q187:Q189,Impact!Q192:Q194)   <- as written in E23  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=425978.5009
    F,K  =SUM(B23:E23)   <- as written in F23  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=2618062.897, K=483550.9346
    G  =SUM(Impact!B219:B221,Impact!B224:B226,Impact!B229:B231,Impact!B234:B236)   <- as written in G23  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=129257.5433
    H  =SUM(Impact!G219:G221,Impact!G224:G226,Impact!G229:G231,Impact!G234:G236)   <- as written in H23  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=217211.0003
    I  =SUM(Impact!L219:L221,Impact!L224:L226,Impact!L229:L231,Impact!L234:L236)   <- as written in I23  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=75500.03823
    J  =SUM(Impact!Q219:Q221,Impact!Q224:Q226,Impact!Q229:Q231,Impact!Q234:Q236)   <- as written in J23  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=61582.35282
[24] A="DALYs averted (Y1)"
    B  =Impact!B214   <- as written in B24  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=30505.32809
    C  =Impact!G214   <- as written in C24  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=45395.90145
    D  =Impact!L214   <- as written in D24  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=4849.624491
    E  =Impact!Q214   <- as written in E24  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=15545.47975
    F,K  =SUM(B24:E24)   <- as written in F24  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=96296.33379, K=17302.95552
    G  =Impact!B256   <- as written in G24  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=4917.979645
    H  =Impact!G256   <- as written in H24  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=8178.506682
    I  =Impact!L256   <- as written in I24  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=1948.56729
    J  =Impact!Q256   <- as written in J24  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=2257.901899
[27] B="Total Impact (Y2)" | G="EA Incremental Impact (Y2)"
[28] B="Rajasthan" | C="MP" | D="Jharkhand" | E="Haryana" | F="Total" | G="Rajasthan" | H="MP" | I="Jharkhand" | J="Haryana" | K="Total"
[29] A="Evidence Action Model: Additional Model Outputs"
[30] A="Cost per DALY averted (excluding teacher time)"
    B:K  =B33/B36   <- as written in B30  fmt "$"#,##0
        values: B=76.11698774, C=60.01438216, D=229.8749876, E=57.58628767, F=74.82014584, G=94.44927699, H=64.8721277, I=256.9572578, J=111.6465576, K=101.0140858
[31] A="Cost per anemia case averted (excluding teacher time)"
    B:K  =B33/B35   <- as written in B31  fmt "$"#,##0.00
        values: B=2.875955262, C=2.255523545, D=6.225493436, E=2.10277476, F=2.740352556, G=3.593597788, H=2.442588678, I=6.631764955, J=4.09349372, K=3.614597985
[32] A="Cost per person treated (excluding teacher time)"
    B:K  =B33/B34   <- as written in B32  fmt "$"#,##0.00
        values: B=0.3800656666, C=0.4097245156, D=0.5311655856, E=0.4244537382, F=0.4187129271, G=0.4502700437, H=0.4411302559, I=0.6147597838, J=0.7791045494, K=0.5182866858
[33] A="Total cost"
    B  =Costs!C27   <- as written in B33  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: B=2696315.481
    C  =Costs!C50   <- as written in C33  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: C=3215235.004
    D  =Costs!C73   <- as written in D33  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: D=1562734.251
    E  =Costs!C96   <- as written in E33  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: E=1025230.657
    F,K  =SUM(B33:E33)   <- as written in F33  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: F=8499515.393, K=2996300.972
    G  =Costs!I27   <- as written in G33  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: G=796285.0658
    H  =Costs!I50   <- as written in H33  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: H=909526.5083
    I  =Costs!I73   <- as written in I33  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: I=858340.2988
    J  =Costs!I96   <- as written in J33  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: J=432149.0992
[34] A="Number of people treated (Y2)"
    B:E  =Calculations!C55   <- as written in B34  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=7094341.104, C=7847309.305, D=2942084.905, E=2415412.011
    F,K  =SUM(B34:E34)   <- as written in F34  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=20299147.33, K=5781165.24
    G:J  =Calculations!C63   <- as written in G34  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=1768461.12, H=2061809.4, I=1396220.64, J=554674.08
[35] A="# of anemia cases averted (Y2)"
    B  =SUM(Impact!C177:C179,Impact!C182:C184,Impact!C187:C189,Impact!C192:C194)   <- as written in B35  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=937537.352
    C  =SUM(Impact!H177:H179,Impact!H182:H184,Impact!H187:H189,Impact!H192:H194)   <- as written in C35  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=1425493.877
    D  =SUM(Impact!M177:M179,Impact!M182:M184,Impact!M187:M189,Impact!M192:M194)   <- as written in D35  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=251021.7491
    E  =SUM(Impact!R177:R179,Impact!R182:R184,Impact!R187:R189,Impact!R192:R194)   <- as written in E35  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=487560.8537
    F,K  =SUM(B35:E35)   <- as written in F35  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=3101613.832, K=828944.4594
    G  =SUM(Impact!C219:C221,Impact!C224:C226,Impact!C229:C231,Impact!C234:C236)   <- as written in G35  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=221584.36
    H  =SUM(Impact!H219:H221,Impact!H224:H226,Impact!H229:H231,Impact!H234:H236)   <- as written in H35  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=372361.7147
    I  =SUM(Impact!M219:M221,Impact!M224:M226,Impact!M229:M231,Impact!M234:M236)   <- as written in I35  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=129428.637
    J  =SUM(Impact!R219:R221,Impact!R224:R226,Impact!R229:R231,Impact!R234:R236)   <- as written in J35  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=105569.7477
[36] A="DALYs averted (Y2)"
    B  =Impact!C214   <- as written in B36  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=35423.30774
    C  =Impact!H214   <- as written in C36  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=53574.40814
    D  =Impact!M214   <- as written in D36  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=6798.191782
    E  =Impact!R214   <- as written in E36  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=17803.38165
    F,K  =SUM(B36:E36)   <- as written in F36  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=113599.2893, K=29662.20946
    G  =Impact!C256   <- as written in G36  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=8430.822249
    H  =Impact!H256   <- as written in H36  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=14020.29717
    I  =Impact!M256   <- as written in I36  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=3340.401069
    J  =Impact!R256   <- as written in J36  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=3870.68897
[39] B="Total Impact (Y3)" | G="EA Incremental Impact (Y3)"
[40] B="Rajasthan" | C="MP" | D="Jharkhand" | E="Haryana" | F="Total" | G="Rajasthan" | H="MP" | I="Jharkhand" | J="Haryana" | K="Total"
[41] A="Evidence Action Model: Additional Model Outputs"
[42] A="Cost per DALY averted (excluding teacher time)"
    B:K  =B45/B48   <- as written in B42  fmt "$"#,##0
        values: B=71.24423074, C=56.08331232, D=200.5124403, E=54.29842213, F=70.13265553, G=77.38216724, H=54.80512643, I=214.0817259, J=87.48870588, K=83.37689978
[43] A="Cost per anemia case averted (excluding teacher time)"
    B:K  =B45/B47   <- as written in B43  fmt "$"#,##0.00
        values: B=2.694129865, C=2.108295931, D=5.37126181, E=1.983628368, F=2.560697386, G=2.944229896, H=2.063542326, I=5.507521706, J=3.207751996, K=2.982409768
[44] A="Cost per person treated (excluding teacher time)"
    B:K  =B45/B46   <- as written in B44  fmt "$"#,##0.00
        values: B=0.3536923452, C=0.3826846377, D=0.4668739755, E=0.3977025271, F=0.3878302804, G=0.368905649, H=0.3726746803, I=0.510543253, J=0.6105235148, K=0.4276390572
[45] A="Total cost"
    B  =Costs!D27   <- as written in B45  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: B=2874083.987
    C  =Costs!D50   <- as written in C45  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: C=3463308.008
    D  =Costs!D73   <- as written in D45  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: D=1753834.007
    E  =Costs!D96   <- as written in E45  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: E=1089296.043
    F,K  =sum(B45:E45)   <- as written in F45  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: F=9180522.045, K=3502357.074
    G  =Costs!J27   <- as written in G45  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: G=924226.6711
    H  =Costs!J50   <- as written in H45  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: H=1088544.225
    I  =Costs!J73   <- as written in I45  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: I=1009843.956
    J  =Costs!J96   <- as written in J45  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: J=479742.2226
[46] A="Number of people treated (Y3)"
    B:E  =Calculations!C56   <- as written in B46  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=8125943.424, C=9050031.455, D=3756546.945, E=2738971.891
    F,K  =sum(B46:E46)   <- as written in F46  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=23671493.72, K=8189984.09
    G:J  =Calculations!C64   <- as written in G46  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=2505319.92, H=2920896.65, I=1977979.24, J=785788.28
[47] A="# of anemia cases averted (Y3)"
    B  =SUM(Impact!D177:D179,Impact!D182:D184,Impact!D187:D189,Impact!D192:D194)   <- as written in B47  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=1066794.895
    C  =SUM(Impact!I177:I179,Impact!I182:I184,Impact!I187:I189,Impact!I192:I194)   <- as written in C47  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=1642704.878
    D  =SUM(Impact!N177:N179,Impact!N182:N184,Impact!N187:N189,Impact!N192:N194)   <- as written in D47  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=326521.7873
    E  =SUM(Impact!S177:S179,Impact!S182:S184,Impact!S187:S189,Impact!S192:S194)   <- as written in E47  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=549143.2065
    F,K  =sum(B47:E47)   <- as written in F47  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=3585164.767, K=1174337.984
    G  =SUM(Impact!D219:D221,Impact!D224:D226,Impact!D229:D231,Impact!D234:D236)   <- as written in G47  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=313911.1766
    H  =SUM(Impact!I219:I221,Impact!I224:I226,Impact!I229:I231,Impact!I234:I236)   <- as written in H47  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=527512.4292
    I  =SUM(Impact!N219:N221,Impact!N224:N226,Impact!N229:N231,Impact!N234:N236)   <- as written in I47  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=183357.2357
    J  =SUM(Impact!S219:S221,Impact!S224:S226,Impact!S229:S231,Impact!S234:S236)   <- as written in J47  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=149557.1426
[48] A="DALYs averted (Y3)"
    B  =Impact!D214   <- as written in B48  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=40341.28738
    C  =Impact!I214   <- as written in C48  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=61752.91482
    D  =Impact!N214   <- as written in D48  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=8746.759072
    E  =Impact!S214   <- as written in E48  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=20061.28355
    F,K  =sum(B48:E48)   <- as written in F48  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=130902.2448, K=42006.3241
    G  =Impact!D256   <- as written in G48  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=11943.66485
    H  =Impact!I256   <- as written in H48  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=19862.08766
    I  =Impact!N256   <- as written in I48  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=4717.095546
    J  =Impact!S256   <- as written in J48  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=5483.476041
```
