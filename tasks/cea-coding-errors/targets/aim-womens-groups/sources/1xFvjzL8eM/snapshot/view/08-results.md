# Results

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Results Sheet" | B="Median Result" | C="Ajeya" | D="Andrew" | E="Chelsea" | F="Chris" | G="Elie" | H="Holden" | I="Isabel" | J="Josh" | K="Natalie" | L="Rebecca" | M="Sophie" | N="Tim" | O="Anyone"
[2] A="Charity vs. cash" [note]
[3] A="GiveDirectly vs Cash"
    B  =median(C3:O3)   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=1
    C:O  =iferror(C19/C$19," ")   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=
[4] A="Deworm the World vs Cash"
    B  =median(C4:O4)   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=10.08266493
    C:O  =iferror(C20/C$19," ")   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=8.881668134, D=6.620893064, E=11.28366173, F=16.41628357, G=11.73275421, H=6.945188333, I=21.77362207, J=8.426291925, K=12.54421354, L=4.501748761, M=2.536880168, N=14.98294134, O=
[5] A="Schistosomiasis Control Initiative vs Cash"
    B  =median(C5:O5)   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=7.881173297
    C:O  =iferror(C21/C$19," ")   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=10.87512476, D=6.161923014, E=10.25406807, F=7.209324169, G=6.816999348, H=14.19214724, I=11.85559592, J=5.128575003, K=8.553022425, L=2.354341324, M=1.779661855, N=10.34849243, O=
[6] A="Sightsavers vs Cash"
    B  =median(C6:O6)   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=4.892412467
    C:O  =iferror(C22/C$19," ")   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=, D=2.445623324, E=4.854099237, F=4.892412467, G=5.105035185, H=6.421614934, I=, J=, K=6.065149634, L=2.242802936, M=0.706077044, N=5.598460216, O=
[7] A="Against Malaria Foundation vs Cash"
    B  =median(C7:O7)   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=3.697103437
    C:O  =iferror(C23/C$19," ")   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=2.828892634, D=3.815692565, E=9.602313705, F=2.396529317, G=4.418850997, H=10.62467996, I=3.93648861, J=3.418015264, K=3.979415262, L=3.001212276, M=2.733877205, N=3.578514308, O=
[8] A="Malaria Consortium vs Cash"
    B  =median(C8:O8)   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=5.20519946
    C:O  =iferror(C24/C$19," ")   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=4.129219183, D=5.038364873, E=8.724852187, F=3.447271889, G=6.214079147, H=7.101892736, I=5.068787635, J=5.967591292, K=5.18575989, L=5.22463903, M=5.439254392, N=4.318868111, O=
[10] A="Outcome metric" [note] | B="Cost per outcome as good as: averting the death of an individual under 5 — AMF" | P="← Select outcome"
[11] A="Against Malaria Foundation"
    B  =median(C11:O11)   <- as written in B11  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5686.324367
    C:O  =iferror(index('Moral weights'!$A$1:$ZX$88,match(CONCATENATE("Value assigned to ",mid($B$10, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(C$1,'Moral weights'!$A$1:$ZX$1,0))/C23*10000," ")   <- as written in C11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=6328.788214, D=4647.785613, E=2757.290776, F=10589.67652, G=4520.067253, H=2261.9359, I=4800.262488, J=7082.115861, K=5043.860521, L=8369.901055, M=9596.445438, N=6481.739626, O=
[12] A="Deworm the World"
    B  =median(C12:O12)   <- as written in B12  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2181.105655
    C:O  =iferror(index('Moral weights'!$A$1:$ZX$88,match(CONCATENATE("Value assigned to ",mid($B$10, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(C$1,'Moral weights'!$A$1:$ZX$1,0))/C20*10000," ")   <- as written in C12  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2015.777002, D=2678.569316, E=2346.434309, F=1545.93274, G=1702.371269, H=3460.287017, I=867.8472762, J=2872.7678, K=1600.069663, L=5580.020372, M=10341.64079, N=1548.09376, O=
[13] A="Schistosomiasis Control Initiative"
    B  =median(C13:O13)   <- as written in B13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2730.059013
    C:O  =iferror(index('Moral weights'!$A$1:$ZX$88,match(CONCATENATE("Value assigned to ",mid($B$10, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(C$1,'Moral weights'!$A$1:$ZX$1,0))/C21*10000," ")   <- as written in C13  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1646.276503, D=2878.08221, E=2582.035816, F=3520.228755, G=2929.955346, H=1693.355108, I=1593.86156, J=4719.981691, K=2346.727804, L=10669.58709, M=14741.84737, N=2241.389087, O=
[14] A="GiveDirectly"
    B  =median(C14:O14)   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=23613.67151
    C:O  =iferror(index('Moral weights'!$A$1:$ZX$88,match(CONCATENATE("Value assigned to ",mid($B$10, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(C$1,'Moral weights'!$A$1:$ZX$1,0))/C19*10000," ")   <- as written in C14  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=17903.46236, D=17734.52101, E=26476.37101, F=25378.47024, G=19973.50368, H=24032.34502, I=18896.17861, J=24206.78011, K=20071.61554, L=25119.84979, M=26235.50343, N=23194.99799, O=
[15] A="Sightsavers"
    B  =median(C15:O15)   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5187.31207
    C:O  =iferror(index('Moral weights'!$A$1:$ZX$88,match(CONCATENATE("Value assigned to ",mid($B$10, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(C$1,'Moral weights'!$A$1:$ZX$1,0))/C22*10000," ")   <- as written in C15  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=, D=7251.534131, E=5454.435461, F=5187.31207, G=3912.510485, H=3742.414527, I=, J=, K=3309.335589, L=11200.20372, M=37156.71491, N=4143.103121, O=
[16] A="Malaria Consortium"
    B  =median(C16:O16)   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3963.449544
    C:O  =iferror(index('Moral weights'!$A$1:$ZX$88,match(CONCATENATE("Value assigned to ",mid($B$10, 30,1000)),'Moral weights'!$A$1:$A$88,0),match(C$1,'Moral weights'!$A$1:$ZX$1,0))/C24*10000," ")   <- as written in C16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=4335.798505, D=3519.896128, E=3034.5925, F=7361.899804, G=3214.233873, H=3383.935228, I=3727.948371, J=4056.373657, K=3870.525432, L=4807.958914, M=4823.363929, N=5370.619661, O=
[18] A="Total units of value per $10,000 donated" [note]
[19] A="GiveDirectly"
    B  =median(C19:O19)   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0
        values: B=15.47379765
    C:O  =index(Cash!$A$1:$AAK$98,match($A$18,Cash!$A$1:$A$98,0),match(C$1,Cash!$A$1:$AAK$1,0))   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0
        values: C=20.40266308, D=20.5970215, E=13.79638888, F=14.39323596, G=18.28814395, H=15.19944518, I=19.33080323, J=15.08991732, K=18.19874987, L=14.54142097, M=13.92305322, N=15.74815012, O=n/a
[20] A="Deworm the World"
    B  =median(C20:O20)   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0
        values: B=168.4417339
    C:O  =index(Deworming!$A$1:$ZW$108,match(CONCATENATE($A$18," — DtW"),Deworming!$A$1:$A$108,0),match(C$1,Deworming!$A$1:$ZW$1,0))   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0
        values: C=181.2096825, D=136.3706768, E=155.6737852, F=236.2834431, G=214.570298, H=105.5630093, I=420.901604, J=127.1520485, K=228.2890045, L=65.46182383, M=35.32111759, N=235.9536096, O=n/a
[21] A="Schistosomiasis Control Initiative"
    B  =median(C21:O21)   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0
        values: B=134.1931857
    C:O  =index(Deworming!$A$1:$ZW$108,match(CONCATENATE($A$18," — SCI"),Deworming!$A$1:$A$108,0),match(C$1,Deworming!$A$1:$ZW$1,0))   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0
        values: C=221.8815065, D=126.9172608, E=141.4691106, F=103.7655039, G=124.6702654, H=215.7127639, I=229.178192, J=77.38977278, K=155.6543157, L=34.2354683, M=24.77832672, N=162.9696123, O=n/a
[22] A="Sightsavers"
    B  =median(C22:O22)   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0
        values: B=70.41764706
    C:O  =index(Deworming!$A$1:$ZW$108,match(CONCATENATE($A$18," — Sightsavers"),Deworming!$A$1:$A$108,0),match(C$1,Deworming!$A$1:$ZW$1,0))   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0
        values: C=n/a, D=50.3725562, E=66.96904073, F=70.41764706, G=93.36161832, H=97.60498413, I=n/a, J=n/a, K=110.3781411, L=32.61354165, M=9.830748262, N=88.16539195, O=n/a
[23] A="Against Malaria Foundation"
    B  =median(C23:O23)   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0
        values: B=65.06866314
    C:O  =index('Bed Nets'!$A$1:$AAK$103,match($A$18,'Bed Nets'!$A$1:$A$103,0),match(C$1,'Bed Nets'!$A$1:$AAK$1,0))   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0
        values: C=57.71694331, D=78.59190181, E=132.477254, F=34.49381195, G=80.81258312, H=161.4892405, I=76.09548675, J=51.57756774, K=72.42038297, L=43.64189112, M=38.06391782, N=56.35498054, O=n/a
[24] A="Malaria Consortium"
    B  =median(C24:O24)   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0
        values: B=92.21240316
    C:O  =index(SMC!$A$1:$AAK$103,match($A$18,SMC!$A$1:$A$103,0),match(C$1,SMC!$A$1:$AAK$1,0))   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0
        values: C=84.24706779, D=103.7753096, E=120.3714537, F=49.61739772, G=113.643974, H=107.9448293, I=97.9837364, J=90.05045921, K=94.3743471, L=75.97367555, M=75.73102838, N=68.01418338, O=n/a
[26] A="Contribution of each outcome to overall cost-effectiveness"
[27] A="Cash"
[28] A="Percent of cash's cost-effectiveness coming from short-term consumption increases" [note]
    B  =median(C28:O28)   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4938134516
    C:O  =index(Cash!$A$1:$AAK$98,match($A$28,Cash!$A$1:$A$98,0),match(C$1,Cash!$A$1:$AAK$1,0))   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3950273133, D=0.4041317804, E=0.5885115964, F=0.6542288664, G=0.4468274271, H=0.4572109598, I=0.4348044806, J=0.5448936324, K=0.4590625381, L=0.6035989888, M=0.583157639, N=0.5285643651, O=
[29] A="Percent of cash's cost-effectiveness coming from investment returns in the future" [note]
    B  =median(C29:O29)   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5061865484
    C:O  =index(Cash!$A$1:$AAK$98,match($A$29,Cash!$A$1:$A$98,0),match(C$1,Cash!$A$1:$AAK$1,0))   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6049726867, D=0.5958682196, E=0.4114884036, F=0.3457711336, G=0.5531725729, H=0.5427890402, I=0.5651955194, J=0.4551063676, K=0.5409374619, L=0.3964010112, M=0.416842361, N=0.4714356349, O=
[31] A="Deworming"
[32] A="Percent of cost-effectiveness coming from eventual income & consumption gains — DtW" [note]
    B  =median(C32:O32)   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.980289271
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$32,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9816405691, D=0.9649508286, E=0.9805636178, F=0.9808895688, G=0.9800149242, H=0.9850183173, I=0.9871044742, J=0.9653673621, K=0.9715670826, L=0.96329072, M=0.8540986426, N=0.9846207538, O=
[33] A="Percent of cost-effectiveness coming from eventual income & consumption gains — SCI" [note]
    B  =median(C33:O33)   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9766700684
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$33,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9784704232, D=0.9591803461, E=0.9766755255, F=0.9798693623, G=0.9766646114, H=0.9824917922, I=0.9848632396, J=0.9595032219, K=0.9667165113, L=0.9572590241, M=0.8332316815, N=0.981955741, O=
[34] A="Percent of cost-effectiveness coming from eventual income & consumption gains — Sightsavers" [note]
    B  =median(C34:O34)   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9765707757
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$34,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0%
        values: C=, D=0.9612075477, E=0.9784505579, F=0.9808895688, G=0.9765707757, H=0.9833813498, I=, J=, K=0.9647097048, L=0.9593776021, M=0.8404735065, N=0.982941099, O=
[36] A="Percent of cost-effectiveness coming from short-term health effects — DtW" [note]
    B  =median(C36:O36)   <- as written in B36  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01971072905
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$36,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.01835943091, D=0.0350491714, E=0.01943638225, F=0.01911043117, G=0.01998507585, H=0.01498168268, I=0.01289552581, J=0.03463263794, K=0.02843291739, L=0.03670928004, M=0.1459013574, N=0.0153792462, O=
[37] A="Percent of cost-effectiveness coming from short-term health effects — SCI" [note]
    B  =median(C37:O37)   <- as written in B37  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02332993158
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$37,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.02152957681, D=0.04081965387, E=0.02332447454, F=0.02013063768, G=0.02333538861, H=0.01750820782, I=0.0151367604, J=0.04049677812, K=0.03328348869, L=0.04274097591, M=0.1667683185, N=0.01804425898, O=
[38] A="Percent of cost-effectiveness coming from short-term health effects — Sightsavers" [note]
    B  =median(C38:O38)   <- as written in B38  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02342922426
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$38,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C38  (pattern 2 of 2 in this row)  fmt 0%
        values: C=, D=0.0387924523, E=0.02154944214, F=0.01911043117, G=0.02342922426, H=0.01661865016, I=, J=, K=0.03529029523, L=0.04062239794, M=0.1595264935, N=0.01705890099, O=
[40] A="Bednets"
[41] A="Percent of bed nets' cost-effectiveness coming from under 5 mortality reduction" [note]
    B  =median(C41:O41)   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6571395571
    C:O  =index('Bed Nets'!$A$1:$AAK$103,match($A$41,'Bed Nets'!$A$1:$A$103,0),match(C$1,'Bed Nets'!$A$1:$AAK$1,0))   <- as written in C41  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.703069782, D=0.6595460436, E=0.3009804227, F=0.6547330706, G=0.4930550346, H=0.2869917863, I=0.5511780094, J=0.7318674508, K=0.550191111, L=0.8168948265, M=0.95496925, N=0.6798431769, O=
[42] A="Percent of bed nets' cost-effectiveness coming from age 5 and over mortality reduction" [note]
    B  =median(C42:O42)   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1080508815
    C:O  =index('Bed Nets'!$A$1:$AAK$103,match($A$42,'Bed Nets'!$A$1:$A$103,0),match(C$1,'Bed Nets'!$A$1:$AAK$1,0))   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1412551545, D=0.105363488, E=0.06010260293, F=0.1315437293, G=0.09906067205, H=0.02883004657, I=0.110738275, J=0.1470409517, K=0.1326479944, L=0.08206198581, M=0.01918647799, N=0.1365886509, O=
[43] A="Percent of bed nets' cost-effectiveness coming from development effects" [note]
    B  =median(C43:O43)   <- as written in B43  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2244068343
    C:O  =index('Bed Nets'!$A$1:$AAK$103,match($A$43,'Bed Nets'!$A$1:$A$103,0),match(C$1,'Bed Nets'!$A$1:$AAK$1,0))   <- as written in C43  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1556750635, D=0.2350904684, E=0.6389169743, F=0.2137232001, G=0.4078842933, H=0.6841781672, I=0.3380837156, J=0.1210915975, K=0.3171608946, L=0.1010431877, M=0.025844272, N=0.1835681722, O=
[45] A="SMC"
[46] A="Percent of SMC's cost-effectiveness coming from mortality reduction" [note]
    B  =median(C46:O46)   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9058164061
    C:O  =index(SMC!$A$1:$AAK$103,match($A$46,SMC!$A$1:$A$103,0),match(C$1,SMC!$A$1:$AAK$1,0))   <- as written in C46  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9597801852, D=0.918092445, E=0.6765051146, F=0.8935403671, G=0.8485493302, H=0.5368041152, I=0.8857517519, J=0.9637848262, K=0.8658566257, L=0.9680088245, M=0.9932172537, N=0.9284157841, O=
[47] A="Percent of SMC's cost-effectiveness coming from development effects" [note]
    B  =median(C47:O47)   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.09418359393
    C:O  =index(SMC!$A$1:$AAK$103,match($A$47,SMC!$A$1:$A$103,0),match(C$1,SMC!$A$1:$AAK$1,0))   <- as written in C47  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.04021981484, D=0.08190755495, E=0.3234948854, F=0.1064596329, G=0.1514506698, H=0.4631958848, I=0.1142482481, J=0.03621517385, K=0.1341433743, L=0.03199117548, M=0.006782746338, N=0.07158421585, O=
[49] A="Intuition checks"
[50] A="Aggregate adjustment to Lengeler 2004 summary effect" [note]
    B  =median(C50:O50)   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2184213559
    C:O  =index('Bed Nets'!$A$1:$AAK$103,match($A$50,'Bed Nets'!$A$1:$A$103,0),match(C$1,'Bed Nets'!$A$1:$AAK$1,0))   <- as written in C50  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2224449072, D=0.2841473629, E=0.2185748945, F=0.1609420517, G=0.2184213559, H=0.2540585245, I=0.2299172168, J=0.2069254951, K=0.2184213559, L=0.1954296343, M=0.1992615879, N=0.2184213559, O=
[51] A="Aggregate adjustment to Baird development effect — DtW"
    B  =median(C51:O51)   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.007529855769
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$51,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.008846622688, D=0.007348413462, E=0.004601982, F=0.005933203872, G=0.008789931662, H=0.00988021978, I=0.0160366635, J=0.0072573, K=0.007711298077, L=0.003201923077, M=0.001728235065, N=0.00818225, O=
[52] A="Aggregate adjustment to Baird development effect — SCI"
    B  =median(C52:O52)   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.008531481175
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$52,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C52  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.01309347537, D=0.01067307692, E=0.004639890176, F=0.004303152, G=0.007990846966, H=0.01976043956, I=0.01549717, J=0.005164998341, K=0.009072115385, L=0.003569449468, M=0.002328111897, N=0.0099005225, O=
[53] A="Aggregate adjustment to Baird development effect — Sightsavers"
    B  =median(C53:O53)   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.005354174202
    C:O  =index(Deworming!$A$1:$AAK$102,match($A$53,Deworming!$A$1:$A$102,0),match(C$1,Deworming!$A$1:$AAK$1,0))   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=, D=0.005354174202, E=0.004307066513, F=0.004303152, G=0.007990846963, H=0.01317362637, I=, J=, K=0.009072115385, L=0.003557692308, M=0.001093935643, N=0.0099005225, O=
```
