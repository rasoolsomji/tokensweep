# Comparison of 2017 and 2019 GBD

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="SOURCE" | B="2017 data" | C="2019 data from client portal" | I="Calculations"
    J:M  entered values: J=2017, K=2019, L=2017, M=2019
[2] A="ADM0_NAME" | B="ADM1_NAME" | C="year" | D="age_group_name" | E="sex" | F="measure" | G="mean" | I="States" | J="Deaths" | K="Deaths - Number" | L="Probability of death" | M="Deaths - Rate (per 100,000)" | N="2019 probability of deaths approximate"
[3] A="Nigeria" | B="Abia" | D="Under 5" | E="Both" | F="Deaths" | I="Abia"
    C,G  entered values: C=2017, G=8187.285934
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I3&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J3; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=8187.285934, K=6363.997457, L=0.073534, M=1264.086948
    N  =1-((1-(M3/100000))^5)   <- as written in N3  (pattern 2 of 2 in this row)
        values: N=0.06162650329
    H  EMPTY (no value, no formula)
[4] A="Nigeria" | B="Adamawa" | D="Under 5" | E="Both" | F="Deaths" | I="Adamawa"
    C,G  entered values: C=2017, G=17638.82785
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I4&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J4; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=17638.82785, K=13907.73873, L=0.105129, M=2457.694788
    N  =1-((1-(M4/100000))^5)   <- as written in N4  (pattern 2 of 2 in this row)
        values: N=0.1169911117
    H  EMPTY (no value, no formula)
[5] A="Nigeria" | B="Akwa Ibom" | D="Under 5" | E="Both" | F="Deaths" | I="Akwa Ibom"
    C,G  entered values: C=2017, G=11038.9686
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I5&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J5; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=11038.9686, K=3462.225164, L=0.072396, M=1223.997163
    N  =1-((1-(M5/100000))^5)   <- as written in N5  (pattern 2 of 2 in this row)
        values: N=0.05971991469
    H  EMPTY (no value, no formula)
[6] A="Nigeria" | B="Anambra" | D="Under 5" | E="Both" | F="Deaths" | I="Anambra"
    C,G  entered values: C=2017, G=9999.710995
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I6&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J6; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=9999.710995, K=7871.751135, L=0.064302, M=1006.968781
    N  =1-((1-(M6/100000))^5)   <- as written in N6  (pattern 2 of 2 in this row)
        values: N=0.04934461214
    H  EMPTY (no value, no formula)
[7] A="Nigeria" | B="Bauchi" | D="Under 5" | E="Both" | F="Deaths" | I="Bauchi"
    C,G  entered values: C=2017, G=45554.85234
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I7&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J7; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=45554.85234, K=50343.16943, L=0.14164, M=3581.529029
    N  =1-((1-(M7/100000))^5)   <- as written in N7  (pattern 2 of 2 in this row)
        values: N=0.1667003484
    H  EMPTY (no value, no formula)
[8] A="Nigeria" | B="Bayelsa" | D="Under 5" | E="Both" | F="Deaths" | I="Bayelsa"
    C,G  entered values: C=2017, G=6099.813911
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I8&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J8; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=6099.813911, K=1177.106256, L=0.092808, M=1174.778835
    N  =1-((1-(M8/100000))^5)   <- as written in N8  (pattern 2 of 2 in this row)
        values: N=0.05737495461
    H  EMPTY (no value, no formula)
[9] A="Nigeria" | B="Benue" | D="Under 5" | E="Both" | F="Deaths" | I="Benue"
    C,G  entered values: C=2017, G=20644.65398
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I9&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J9; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=20644.65398, K=26884.78566, L=0.079959, M=1771.778908
    N  =1-((1-(M9/100000))^5)   <- as written in N9  (pattern 2 of 2 in this row)
        values: N=0.08550487361
    H  EMPTY (no value, no formula)
[10] A="Nigeria" | B="Borno" | D="Under 5" | E="Both" | F="Deaths" | I="Borno"
    C,G  entered values: C=2017, G=24748.69307
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I10&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J10; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=24748.69307, K=16309.24135, L=0.093126, M=1701.532823
    N  =1-((1-(M10/100000))^5)   <- as written in N10  (pattern 2 of 2 in this row)
        values: N=0.08223027253
    H  EMPTY (no value, no formula)
[11] A="Nigeria" | B="Cross River" | D="Under 5" | E="Both" | F="Deaths" | I="Cross River"
    C,G  entered values: C=2017, G=8686.205306
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I11&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J11; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=8686.205306, K=3564.610216, L=0.070402, M=1124.20271
    N  =1-((1-(M11/100000))^5)   <- as written in N11  (pattern 2 of 2 in this row)
        values: N=0.05496043211
    H  EMPTY (no value, no formula)
[12] A="Nigeria" | B="Delta" | D="Under 5" | E="Both" | F="Deaths" | I="Delta"
    C,G  entered values: C=2017, G=11259.33503
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I12&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J12; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=11259.33503, K=7861.21423, L=0.068533, M=1546.205875
    N  =1-((1-(M12/100000))^5)   <- as written in N12  (pattern 2 of 2 in this row)
        values: N=0.0749562222
    H  EMPTY (no value, no formula)
[13] A="Nigeria" | B="Ebonyi" | D="Under 5" | E="Both" | F="Deaths" | I="Ebonyi"
    C,G  entered values: C=2017, G=7756.096472
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I13&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J13; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=7756.096472, K=7938.591477, L=0.076996, M=1814.277484
    N  =1-((1-(M13/100000))^5)   <- as written in N13  (pattern 2 of 2 in this row)
        values: N=0.08748145045
    H  EMPTY (no value, no formula)
[14] A="Nigeria" | B="Edo" | D="Under 5" | E="Both" | F="Deaths" | I="Edo"
    C,G  entered values: C=2017, G=8388.049505
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I14&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J14; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=8388.049505, K=5408.39386, L=0.060017, M=1286.059774
    N  =1-((1-(M14/100000))^5)   <- as written in N14  (pattern 2 of 2 in this row)
        values: N=0.06267017331
    H  EMPTY (no value, no formula)
[15] A="Nigeria" | B="Ekiti" | D="Under 5" | E="Both" | F="Deaths" | I="Ekiti"
    C,G  entered values: C=2017, G=5553.152484
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I15&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J15; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=5553.152484, K=2631.649859, L=0.064636, M=1405.186606
    N  =1-((1-(M15/100000))^5)   <- as written in N15  (pattern 2 of 2 in this row)
        values: N=0.06831233261
    H  EMPTY (no value, no formula)
[16] A="Nigeria" | B="Enugu" | D="Under 5" | E="Both" | F="Deaths" | I="Enugu"
    C,G  entered values: C=2017, G=8527.749645
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I16&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J16; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=8527.749645, K=5108.295659, L=0.066955, M=895.0929451
    N  =1-((1-(M16/100000))^5)   <- as written in N16  (pattern 2 of 2 in this row)
        values: N=0.04396059524
    H  EMPTY (no value, no formula)
[17] A="Nigeria" | B="FCT (Abuja)" | D="Under 5" | E="Both" | F="Deaths" | I="FCT (Abuja)"
    C,G  entered values: C=2017, G=5548.743638
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I17&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=5548.743638, K=9123.288757, L=0.082347, M=1397.643861
    N  =1-((1-(M17/100000))^5)   <- as written in N17  (pattern 2 of 2 in this row)
        values: N=0.06795589612
    H  EMPTY (no value, no formula)
[18] A="Nigeria" | B="Gombe" | D="Under 5" | E="Both" | F="Deaths" | I="Gombe"
    C,G  entered values: C=2017, G=19268.80063
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I18&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J18; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=19268.80063, K=20021.33911, L=0.120465, M=3063.162263
    N  =1-((1-(M18/100000))^5)   <- as written in N18  (pattern 2 of 2 in this row)
        values: N=0.1440581905
    H  EMPTY (no value, no formula)
[19] A="Nigeria" | B="Imo" | D="Under 5" | E="Both" | F="Deaths" | I="Imo"
    C,G  entered values: C=2017, G=10623.5795
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I19&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J19; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=10623.5795, K=11380.79524, L=0.071273, M=1006.944899
    N  =1-((1-(M19/100000))^5)   <- as written in N19  (pattern 2 of 2 in this row)
        values: N=0.04934346542
    H  EMPTY (no value, no formula)
[20] A="Nigeria" | B="Jigawa" | D="Under 5" | E="Both" | F="Deaths" | I="Jigawa"
    C,G  entered values: C=2017, G=52693.19858
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I20&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J20; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=52693.19858, K=43278.62978, L=0.166348, M=3985.71256
    N  =1-((1-(M20/100000))^5)   <- as written in N20  (pattern 2 of 2 in this row)
        values: N=0.1840203724
    H  EMPTY (no value, no formula)
[21] A="Nigeria" | B="Kaduna" | D="Under 5" | E="Both" | F="Deaths" | I="Kaduna"
    C,G  entered values: C=2017, G=42046.01165
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I21&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J21; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=42046.01165, K=32146.25426, L=0.106536, M=2090.257456
    N  =1-((1-(M21/100000))^5)   <- as written in N21  (pattern 2 of 2 in this row)
        values: N=0.1002340731
    H  EMPTY (no value, no formula)
[22] A="Nigeria" | B="Kano" | D="Under 5" | E="Both" | F="Deaths" | I="Kano"
    C,G  entered values: C=2017, G=103546.875
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I22&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J22; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=103546.875, K=117659.4451, L=0.161219, M=3437.177164
    N  =1-((1-(M22/100000))^5)   <- as written in N22  (pattern 2 of 2 in this row)
        values: N=0.1604438151
    H  EMPTY (no value, no formula)
[23] A="Nigeria" | B="Katsina" | D="Under 5" | E="Both" | F="Deaths" | I="Katsina"
    C,G  entered values: C=2017, G=58997.57906
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I23&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J23; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=58997.57906, K=65610.59865, L=0.141121, M=3363.615297
    N  =1-((1-(M23/100000))^5)   <- as written in N23  (pattern 2 of 2 in this row)
        values: N=0.1572410561
    H  EMPTY (no value, no formula)
[24] A="Nigeria" | B="Kebbi" | D="Under 5" | E="Both" | F="Deaths" | I="Kebbi"
    C,G  entered values: C=2017, G=29888.84671
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I24&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=29888.84671, K=31281.76706, L=0.131954, M=3302.283284
    N  =1-((1-(M24/100000))^5)   <- as written in N24  (pattern 2 of 2 in this row)
        values: N=0.154563299
    H  EMPTY (no value, no formula)
[25] A="Nigeria" | B="Kogi" | D="Under 5" | E="Both" | F="Deaths" | I="Kogi"
    C,G  entered values: C=2017, G=16273.7761
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I25&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J25; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=16273.7761, K=3662.544731, L=0.078738, M=1097.602879
    N  =1-((1-(M25/100000))^5)   <- as written in N25  (pattern 2 of 2 in this row)
        values: N=0.05368856263
    H  EMPTY (no value, no formula)
[26] A="Nigeria" | B="Kwara" | D="Under 5" | E="Both" | F="Deaths" | I="Kwara"
    C,G  entered values: C=2017, G=10165.01277
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I26&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J26; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=10165.01277, K=3309.956355, L=0.071507, M=890.4354289
    N  =1-((1-(M26/100000))^5)   <- as written in N26  (pattern 2 of 2 in this row)
        values: N=0.04373592486
    H  EMPTY (no value, no formula)
[27] A="Nigeria" | B="Lagos" | D="Under 5" | E="Both" | F="Deaths" | I="Lagos"
    C,G  entered values: C=2017, G=25036.2474
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I27&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J27; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=25036.2474, K=7413.401889, L=0.061506, M=1142.997445
    N  =1-((1-(M27/100000))^5)   <- as written in N27  (pattern 2 of 2 in this row)
        values: N=0.05585827656
    H  EMPTY (no value, no formula)
[28] A="Nigeria" | B="Nasarawa" | D="Under 5" | E="Both" | F="Deaths" | I="Nasarawa"
    C,G  entered values: C=2017, G=12540.05134
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I28&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J28; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=12540.05134, K=13333.45365, L=0.102791, M=1763.388791
    N  =1-((1-(M28/100000))^5)   <- as written in N28  (pattern 2 of 2 in this row)
        values: N=0.08511425105
    H  EMPTY (no value, no formula)
[29] A="Nigeria" | B="Niger" | D="Under 5" | E="Both" | F="Deaths" | I="Niger"
    C,G  entered values: C=2017, G=28295.7996
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I29&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J29; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=28295.7996, K=45040.57729, L=0.108364, M=2170.846264
    N  =1-((1-(M29/100000))^5)   <- as written in N29  (pattern 2 of 2 in this row)
        values: N=0.1039309368
    H  EMPTY (no value, no formula)
[30] A="Nigeria" | B="Ogun" | D="Under 5" | E="Both" | F="Deaths" | I="Ogun"
    C,G  entered values: C=2017, G=12924.41113
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I30&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J30; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=12924.41113, K=20448.01213, L=0.07668, M=1354.029628
    N  =1-((1-(M30/100000))^5)   <- as written in N30  (pattern 2 of 2 in this row)
        values: N=0.06589274228
    H  EMPTY (no value, no formula)
[31] A="Nigeria" | B="Ondo" | D="Under 5" | E="Both" | F="Deaths" | I="Ondo"
    C,G  entered values: C=2017, G=8671.20762
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I31&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J31; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=8671.20762, K=5121.106938, L=0.06596, M=1231.517213
    N  =1-((1-(M31/100000))^5)   <- as written in N31  (pattern 2 of 2 in this row)
        values: N=0.0600777889
    H  EMPTY (no value, no formula)
[32] A="Nigeria" | B="Osun" | D="Under 5" | E="Both" | F="Deaths" | I="Osun"
    C,G  entered values: C=2017, G=9894.780025
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I32&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J32; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=9894.780025, K=4522.234854, L=0.066811, M=929.9922997
    N  =1-((1-(M32/100000))^5)   <- as written in N32  (pattern 2 of 2 in this row)
        values: N=0.04564273535
    H  EMPTY (no value, no formula)
[33] A="Nigeria" | B="Oyo" | D="Under 5" | E="Both" | F="Deaths" | I="Oyo"
    C,G  entered values: C=2017, G=16356.43017
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I33&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J33; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=16356.43017, K=6581.703937, L=0.067892, M=927.9676449
    N  =1-((1-(M33/100000))^5)   <- as written in N33  (pattern 2 of 2 in this row)
        values: N=0.04554521224
    H  EMPTY (no value, no formula)
[34] A="Nigeria" | B="Plateau" | D="Under 5" | E="Both" | F="Deaths" | I="Plateau"
    C,G  entered values: C=2017, G=18433.48578
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I34&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J34; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=18433.48578, K=19288.09672, L=0.099526, M=1274.367772
    N  =1-((1-(M34/100000))^5)   <- as written in N34  (pattern 2 of 2 in this row)
        values: N=0.06211493975
    H  EMPTY (no value, no formula)
[35] A="Nigeria" | B="Rivers" | D="Under 5" | E="Both" | F="Deaths" | I="Rivers"
    C,G  entered values: C=2017, G=13485.89894
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I35&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J35; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=13485.89894, K=6707.239581, L=0.075817, M=1560.88469
    N  =1-((1-(M35/100000))^5)   <- as written in N35  (pattern 2 of 2 in this row)
        values: N=0.0756456064
    H  EMPTY (no value, no formula)
[36] A="Nigeria" | B="Sokoto" | D="Under 5" | E="Both" | F="Deaths" | I="Sokoto"
    C,G  entered values: C=2017, G=33235.21012
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I36&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J36; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=33235.21012, K=53849.62524, L=0.132241, M=3952.769459
    N  =1-((1-(M36/100000))^5)   <- as written in N36  (pattern 2 of 2 in this row)
        values: N=0.182619573
    H  EMPTY (no value, no formula)
[37] A="Nigeria" | B="Taraba" | D="Under 5" | E="Both" | F="Deaths" | I="Taraba"
    C,G  entered values: C=2017, G=14277.60482
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I37&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J37; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=14277.60482, K=34193.94716, L=0.098925, M=2711.975471
    N  =1-((1-(M37/100000))^5)   <- as written in N37  (pattern 2 of 2 in this row)
        values: N=0.1284407333
    H  EMPTY (no value, no formula)
[38] A="Nigeria" | B="Yobe" | D="Under 5" | E="Both" | F="Deaths" | I="Yobe"
    C,G  entered values: C=2017, G=15528.5591
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I38&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J38; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=15528.5591, K=23657.21977, L=0.104391, M=2731.724901
    N  =1-((1-(M38/100000))^5)   <- as written in N38  (pattern 2 of 2 in this row)
        values: N=0.1293250051
    H  EMPTY (no value, no formula)
[39] A="Nigeria" | B="Zamfara" | D="Under 5" | E="Both" | F="Deaths" | I="Zamfara"
    C,G  entered values: C=2017, G=37221.12646
    J:M  =QUERY($A$3:$G$150, "SELECT G WHERE B = '"&$I39&"' AND C = "&J$1&" AND F = '"&J$2&"'")   <- Google-only formula recovered from the export wrapper, as in J39; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: J=37221.12646, K=36631.32515, L=0.162008, M=4339.468897
    N  =1-((1-(M39/100000))^5)   <- as written in N39  (pattern 2 of 2 in this row)
        values: N=0.1989420431
    H  EMPTY (no value, no formula)
[40] A="Nigeria" | B="Abia" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.073534
[41] A="Nigeria" | B="Adamawa" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.105129
[42] A="Nigeria" | B="Akwa Ibom" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.072396
[43] A="Nigeria" | B="Anambra" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.064302
[44] A="Nigeria" | B="Bauchi" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.14164
[45] A="Nigeria" | B="Bayelsa" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.092808
[46] A="Nigeria" | B="Benue" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.079959
[47] A="Nigeria" | B="Borno" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.093126
[48] A="Nigeria" | B="Cross River" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.070402
[49] A="Nigeria" | B="Delta" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.068533
[50] A="Nigeria" | B="Ebonyi" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.076996
[51] A="Nigeria" | B="Edo" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.060017
[52] A="Nigeria" | B="Ekiti" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.064636
[53] A="Nigeria" | B="Enugu" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.066955
[54] A="Nigeria" | B="FCT (Abuja)" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.082347
[55] A="Nigeria" | B="Gombe" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.120465
[56] A="Nigeria" | B="Imo" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.071273
[57] A="Nigeria" | B="Jigawa" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.166348
[58] A="Nigeria" | B="Kaduna" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.106536
[59] A="Nigeria" | B="Kano" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.161219
[60] A="Nigeria" | B="Katsina" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.141121
[61] A="Nigeria" | B="Kebbi" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.131954
[62] A="Nigeria" | B="Kogi" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.078738
[63] A="Nigeria" | B="Kwara" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.071507
[64] A="Nigeria" | B="Lagos" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.061506
[65] A="Nigeria" | B="Nasarawa" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.102791
[66] A="Nigeria" | B="Niger" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.108364
[67] A="Nigeria" | B="Ogun" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.07668
[68] A="Nigeria" | B="Ondo" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.06596
[69] A="Nigeria" | B="Osun" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.066811
[70] A="Nigeria" | B="Oyo" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.067892
[71] A="Nigeria" | B="Plateau" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.099526
[72] A="Nigeria" | B="Rivers" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.075817
[73] A="Nigeria" | B="Sokoto" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.132241
[74] A="Nigeria" | B="Taraba" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.098925
[75] A="Nigeria" | B="Yobe" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.104391
[76] A="Nigeria" | B="Zamfara" | D="Under 5" | E="Both" | F="Probability of death"
    C,G  entered values: C=2017, G=0.162008
[77] A="Nigeria" | B="Abia" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=6363.997457
[78] A="Nigeria" | B="Adamawa" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=13907.73873
[79] A="Nigeria" | B="Akwa Ibom" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=3462.225164
[80] A="Nigeria" | B="Anambra" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=7871.751135
[81] A="Nigeria" | B="Bauchi" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=50343.16943
[82] A="Nigeria" | B="Bayelsa" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=1177.106256
[83] A="Nigeria" | B="Benue" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=26884.78566
[84] A="Nigeria" | B="Borno" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=16309.24135
[85] A="Nigeria" | B="Cross River" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=3564.610216
[86] A="Nigeria" | B="Delta" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=7861.21423
[87] A="Nigeria" | B="Ebonyi" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=7938.591477
[88] A="Nigeria" | B="Edo" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=5408.39386
[89] A="Nigeria" | B="Ekiti" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=2631.649859
[90] A="Nigeria" | B="Enugu" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=5108.295659
[91] A="Nigeria" | B="FCT (Abuja)" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=9123.288757
[92] A="Nigeria" | B="Gombe" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=20021.33911
[93] A="Nigeria" | B="Imo" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=11380.79524
[94] A="Nigeria" | B="Jigawa" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=43278.62978
[95] A="Nigeria" | B="Kaduna" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=32146.25426
[96] A="Nigeria" | B="Kano" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=117659.4451
[97] A="Nigeria" | B="Katsina" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=65610.59865
[98] A="Nigeria" | B="Kebbi" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=31281.76706
[99] A="Nigeria" | B="Kogi" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=3662.544731
[100] A="Nigeria" | B="Kwara" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=3309.956355
[101] A="Nigeria" | B="Lagos" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=7413.401889
[102] A="Nigeria" | B="Nasarawa" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=13333.45365
[103] A="Nigeria" | B="Niger" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=45040.57729
[104] A="Nigeria" | B="Ogun" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=20448.01213
[105] A="Nigeria" | B="Ondo" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=5121.106938
[106] A="Nigeria" | B="Osun" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=4522.234854
[107] A="Nigeria" | B="Oyo" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=6581.703937
[108] A="Nigeria" | B="Plateau" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=19288.09672
[109] A="Nigeria" | B="Rivers" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=6707.239581
[110] A="Nigeria" | B="Sokoto" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=53849.62524
[111] A="Nigeria" | B="Taraba" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=34193.94716
[112] A="Nigeria" | B="Yobe" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=23657.21977
[113] A="Nigeria" | B="Zamfara" | D="Under 5" | E="Both" | F="Deaths - Number"
    C,G  entered values: C=2019, G=36631.32515
[114] A="Nigeria" | B="Abia" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1264.086948
[115] A="Nigeria" | B="Adamawa" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=2457.694788
[116] A="Nigeria" | B="Akwa Ibom" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1223.997163
[117] A="Nigeria" | B="Anambra" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1006.968781
[118] A="Nigeria" | B="Bauchi" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=3581.529029
[119] A="Nigeria" | B="Bayelsa" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1174.778835
[120] A="Nigeria" | B="Benue" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1771.778908
[121] A="Nigeria" | B="Borno" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1701.532823
[122] A="Nigeria" | B="Cross River" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1124.20271
[123] A="Nigeria" | B="Delta" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1546.205875
[124] A="Nigeria" | B="Ebonyi" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1814.277484
[125] A="Nigeria" | B="Edo" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1286.059774
[126] A="Nigeria" | B="Ekiti" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1405.186606
[127] A="Nigeria" | B="Enugu" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=895.0929451
[128] A="Nigeria" | B="FCT (Abuja)" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1397.643861
[129] A="Nigeria" | B="Gombe" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=3063.162263
[130] A="Nigeria" | B="Imo" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1006.944899
[131] A="Nigeria" | B="Jigawa" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=3985.71256
[132] A="Nigeria" | B="Kaduna" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=2090.257456
[133] A="Nigeria" | B="Kano" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=3437.177164
[134] A="Nigeria" | B="Katsina" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=3363.615297
[135] A="Nigeria" | B="Kebbi" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=3302.283284
[136] A="Nigeria" | B="Kogi" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1097.602879
[137] A="Nigeria" | B="Kwara" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=890.4354289
[138] A="Nigeria" | B="Lagos" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1142.997445
[139] A="Nigeria" | B="Nasarawa" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1763.388791
[140] A="Nigeria" | B="Niger" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=2170.846264
[141] A="Nigeria" | B="Ogun" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1354.029628
[142] A="Nigeria" | B="Ondo" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1231.517213
[143] A="Nigeria" | B="Osun" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=929.9922997
[144] A="Nigeria" | B="Oyo" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=927.9676449
[145] A="Nigeria" | B="Plateau" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1274.367772
[146] A="Nigeria" | B="Rivers" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=1560.88469
[147] A="Nigeria" | B="Sokoto" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=3952.769459
[148] A="Nigeria" | B="Taraba" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=2711.975471
[149] A="Nigeria" | B="Yobe" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=2731.724901
[150] A="Nigeria" | B="Zamfara" | D="Under 5" | E="Both" | F="Deaths - Rate (per 100,000)"
    C,G  entered values: C=2019, G=4339.468897
```
