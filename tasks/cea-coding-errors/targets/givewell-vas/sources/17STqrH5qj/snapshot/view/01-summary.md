# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="Cost per output: "&B3&""   <- as written in A1
        values: A=Cost per output: Helen Keller Internatio…
[3] A="Organization:" | B="Helen Keller International"
[4] A="Estimated costs for years:" | B="2025-2027"
[5] A="Source data from years:" | B="2022-R1 2023"
[7] A="Calculated cost per supplement" | C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Kenya" | I="Madagascar" | J="Mali" | K="Niger" | L="Adamawa" | M="Akwa-Ibom" | N="Anambra" | O="Benue" | P="Delta" | Q="Ebonyi" | R="Edo" | S="Ekiti" | T="Imo" | U="Kogi" | V="Nasarawa" | W="Ogun" | X="Osun" | Y="Rivers" | Z="Taraba" | AA="Kaduna" | AB="Niger" | AC="Plateau" | AD="Sokoto" | AE="Kebbi" | AF="FCT (Abuja)" [note] | AG="Nigeria-national"
[8] A="Estimated cost per supplement (2022 to mid-2023), including other actors" | I="-"
    C  ='Burkina Faso'!C51   <- as written in C8  (pattern 1 of 17 in this row)  fmt "$"#,##0.00
        values: C=1.523852259
    D  =Cameroon!C26   <- as written in D8  (pattern 2 of 17 in this row)  fmt "$"#,##0.00
        values: D=1.214433509
    E  ='Cote dIvoire'!C26   <- as written in E8  (pattern 3 of 17 in this row)  fmt "$"#,##0.00
        values: E=0.7404785679
    F  =DRC!C26   <- as written in F8  (pattern 4 of 17 in this row)  fmt "$"#,##0.00
        values: F=0.7152587547
    G  =Guinea!C26   <- as written in G8  (pattern 5 of 17 in this row)  fmt "$"#,##0.00
        values: G=1.457324186
    H  =Kenya!C26   <- as written in H8  (pattern 6 of 17 in this row)  fmt "$"#,##0.00
        values: H=0.9933075892
    J  =Mali!C26   <- as written in J8  (pattern 7 of 17 in this row)  fmt "$"#,##0.00
        values: J=0.7511075091
    K  =Niger!C26   <- as written in K8  (pattern 8 of 17 in this row)  fmt "$"#,##0.00
        values: K=0.4646364897
    L  =Adamawa!$C$26   <- as written in L8  (pattern 9 of 17 in this row)  fmt "$"#,##0.00
        values: L=0.9143911621
    M  ='Akwa-Ibom'!$C$26   <- as written in M8  (pattern 10 of 17 in this row)  fmt "$"#,##0.00
        values: M=0.8337103623
    N,P,R,T:U,W:Y,AA:AE,AG  ='Nigeria (national)'!$C$26   <- as written in N8  (pattern 11 of 17 in this row)  fmt "$"#,##0.00
        values: N=0.8743207886, P=0.8743207886, R=0.8743207886, T=0.8743207886, U=0.8743207886, W=0.8743207886, X=0.8743207886, Y=0.8743207886, AA=0.8743207886, AB=0.8743207886, AC=0.8743207886, AD=0.8743207886, AE=0.8743207886, AG=0.8743207886
    O  =Benue!$C$26   <- as written in O8  (pattern 12 of 17 in this row)  fmt "$"#,##0.00
        values: O=0.9402417705
    Q  =Ebonyi!$C$26   <- as written in Q8  (pattern 13 of 17 in this row)  fmt "$"#,##0.00
        values: Q=0.8766938697
    S  =Ekiti!$C$26   <- as written in S8  (pattern 14 of 17 in this row)  fmt "$"#,##0.00
        values: S=1.039293599
    V  =Nasarawa!$C$26   <- as written in V8  (pattern 15 of 17 in this row)  fmt "$"#,##0.00
        values: V=0.6837005912
    Z  =Taraba!$C$26   <- as written in Z8  (pattern 16 of 17 in this row)  fmt "$"#,##0.00
        values: Z=1.018702615
    AF  ='FCT (Abuja)'!$C$26   <- as written in AF8  (pattern 17 of 17 in this row)  fmt "$"#,##0.00
        values: AF=0.7687200924
[9] A="HKI only cost per supplement, 2022 to mid-2023" | I="-" | N="-" | P="-" | R="-" | T:U="-" | W:Y="-"
    C  ='Burkina Faso'!$C$46   <- as written in C9  (pattern 1 of 18 in this row)  fmt "$"#,##0.00
        values: C=0.6803395316
    D  =Cameroon!$C$23   <- as written in D9  (pattern 2 of 18 in this row)  fmt "$"#,##0.00
        values: D=0.7804968179
    E  ='Cote dIvoire'!$C$23   <- as written in E9  (pattern 3 of 18 in this row)  fmt "$"#,##0.00
        values: E=0.448728359
    F  =DRC!$C$23   <- as written in F9  (pattern 4 of 18 in this row)  fmt "$"#,##0.00
        values: F=0.4310744898
    G  =Guinea!$C$23   <- as written in G9  (pattern 5 of 18 in this row)  fmt "$"#,##0.00
        values: G=0.9505202915
    H  =Kenya!$C$23   <- as written in H9  (pattern 6 of 18 in this row)  fmt "$"#,##0.00
        values: H=0.6257086739
    J  =Mali!$C$23   <- as written in J9  (pattern 7 of 18 in this row)  fmt "$"#,##0.00
        values: J=0.4561686179
    K  =Niger!$C$23   <- as written in K9  (pattern 8 of 18 in this row)  fmt "$"#,##0.00
        values: K=0.2556389043
    L  =Adamawa!C23   <- as written in L9  (pattern 9 of 18 in this row)  fmt "$"#,##0.00
        values: L=0.5704671749
    M  ='Akwa-Ibom'!C23   <- as written in M9  (pattern 10 of 18 in this row)  fmt "$"#,##0.00
        values: M=0.5139906151
    O  =Benue!C23   <- as written in O9  (pattern 11 of 18 in this row)  fmt "$"#,##0.00
        values: O=0.5885626008
    Q  =Ebonyi!C23   <- as written in Q9  (pattern 12 of 18 in this row)  fmt "$"#,##0.00
        values: Q=0.5440790703
    S  =Ekiti!C23   <- as written in S9  (pattern 13 of 18 in this row)  fmt "$"#,##0.00
        values: S=0.6578988807
    V  =Nasarawa!C23   <- as written in V9  (pattern 14 of 18 in this row)  fmt "$"#,##0.00
        values: V=0.4089837753
    Z  =Taraba!C23   <- as written in Z9  (pattern 15 of 18 in this row)  fmt "$"#,##0.00
        values: Z=0.6434851917
    AA:AE  =AVERAGE.WEIGHTED({$L$9:$Z$9,$AF$9},{$L$27:$Z$27,$AF$27})   <- Google-only formula recovered from the export wrapper, as in AA9; the stored result is all the export keeps  (pattern 16 of 18 in this row)  fmt "$"#,##0.00
        values: AA=0.5438464112, AB=0.5438464112, AC=0.5438464112, AD=0.5438464112, AE=0.5438464112
    AF  ='FCT (Abuja)'!C23   <- as written in AF9  (pattern 17 of 18 in this row)  fmt "$"#,##0.00
        values: AF=0.4684974262
    AG  ='Nigeria (national)'!$C$23   <- as written in AG9  (pattern 18 of 18 in this row)  fmt "$"#,##0.00
        values: AG=0.5424179135
[10] A="HKI only estimated cost per supplement, FY25" [note] | I="-" | N="-" | P="-" | R="-" | T:U="-" | W:Y="-"
    C:D,F:H,J:L  ='Forward-looking adjustment (202'!C9   <- as written in C10  (pattern 1 of 8 in this row)  fmt "$"#,##0.00
        values: C=0.9706846594, D=0.8681858182, F=0.379828243, G=1.142130447, H=0.8395481202, J=0.8094669185, K=0.4222878354, L=0.6524469106
    E  ='Forward-looking adjustment (202'!E35   <- as written in E10  (pattern 2 of 8 in this row)  fmt "$"#,##0.00
        values: E=0.8430348829
    M,S,AF  =M9*(M11+1)   <- as written in M10  (pattern 3 of 8 in this row)  fmt "$"#,##0.00
        values: M=0.472718358, S=0.6050711229, AF=0.4308781669
    O  ='Forward-looking adjustment (202'!M9   <- as written in O10  (pattern 4 of 8 in this row)  fmt "$"#,##0.00
        values: O=0.6426890321
    Q  ='Forward-looking adjustment (202'!N9   <- as written in Q10  (pattern 5 of 8 in this row)  fmt "$"#,##0.00
        values: Q=0.9583872328
    V  ='Forward-looking adjustment (202'!O9   <- as written in V10  (pattern 6 of 8 in this row)  fmt "$"#,##0.00
        values: V=0.4733835421
    Z:AE  ='Forward-looking adjustment (202'!P9   <- as written in Z10  (pattern 7 of 8 in this row)  fmt "$"#,##0.00
        values: Z=0.6604249507, AA=0.1708235144, AB=0.3348476313, AC=0.5089773734, AD=0.5517042927, AE=0.6070945478
    AG  =AVERAGE.WEIGHTED('Forward-looking adjustment (202'!L9:U9,'Forward-looking adjustment (202'!L5:U5)   <- Google-only formula recovered from the export wrapper, as in AG10; the stored result is all the export keeps  (pattern 8 of 8 in this row)  fmt "$"#,##0.00
        values: AG=0.4988630101
[11] A="% change from 2022-3 to estimated 2025" | I="-" | N="-" | P="-" | R="-" | T:U="-" | W:Y="-" | AA:AE="-"
    C:H,J:L,O,Q,V,Z,AG  =(C10-C9)/C9   <- as written in C11  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.4267650406, D=0.1123502343, E=0.878719867, F=-0.1188802585, G=0.2015844976, H=0.3417556048, J=0.7744905871, K=0.6518919004, L=0.1437063152, O=0.09196376252, Q=0.7614852052, V=0.157462889, Z=0.0263250177, AG=-0.08029768612
    M  =AG11   <- as written in M11  (pattern 2 of 4 in this row)  fmt 0.00%
        values: M=-0.08029768612
    S  =AG11   <- as written in S11  (pattern 3 of 4 in this row)  fmt 0.00%
        values: S=-0.08029768612
    AF  =AG11   <- as written in AF11  (pattern 4 of 4 in this row)  fmt 0.00%
        values: AF=-0.08029768612
[12] A="Average 2022 to mid-2023 and FY 25 HKI only cost per supplement" | I="-" | N="-" | P="-" | R="-" | T:U="-" | W:Y="-"
    C:H,J:M,O,Q,S,V,Z:AG  =Average(C9:C10)   <- as written in C12  fmt "$"#,##0.00
        values: C=0.8255120955, D=0.824341318, E=0.6458816209, F=0.4054513664, G=1.046325369, H=0.732628397, J=0.6328177682, K=0.3389633698, L=0.6114570428, M=0.4933544866, O=0.6156258164, Q=0.7512331515, S=0.6314850018, V=0.4411836587, Z=0.6519550712, AA=0.3573349628, AB=0.4393470212, AC=0.5264118923, AD=0.5477753519, AE=0.5754704795, AF=0.4496877965, AG=0.5206404618
[13] A="Total adjusted cost per supplement" | I="-"
    C:H,J:M,O,Q,S,V,Z:AG  =C12/C18   <- as written in C13  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.849015695, D=1.282654454, E=1.065815182, F=0.6727436819, G=1.604211168, H=1.163041807, J=1.041970357, K=0.6160828719, L=0.9800930544, M=0.8002378559, O=0.983475856, Q=1.210488575, S=0.9975671633, V=0.7375293263, Z=1.032111297, AA=0.5759864833, AB=0.7081813202, AC=0.8485207611, AD=0.8829564175, AE=0.9275980585, AF=0.7248495654, AG=0.8392178205
    N,P,R,T:U,W:Y  =$AG$13   <- as written in N13  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: N=0.8392178205, P=0.8392178205, R=0.8392178205, T=0.8392178205, U=0.8392178205, W=0.8392178205, X=0.8392178205, Y=0.8392178205
    AI  =MEDIAN(C13:AG13)   <- as written in AI13  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: AI=0.8392178205
    AH  EMPTY (no value, no formula)
[16] A="Cost per supplement to use in CEA" | B="Weighted average" | C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Kenya" | I="Madagascar" [note] | J="Mali" | K="Niger" | L="Adamawa" | M="Akwa-Ibom" | N="Anambra" [note] | O="Benue" | P="Delta" [note] | Q="Ebonyi" | R="Edo" [note] | S="Ekiti" | T="Imo" [note] | U="Kogi" [note] | V="Nasarawa" | W="Ogun" [note] | X="Osun" [note] | Y="Rivers" [note] | Z="Taraba" | AA="Kaduna" [note] | AB="Niger" [note] | AC="Plateau" [note] | AD="Sokoto" [note] | AE="Kebbi" [note] | AF="FCT (Abuja)" [note] | AG="Nigeria-national"
[17] A="Total cost per child covered per supplementation round"
    B  =AVERAGE.WEIGHTED({C17:H17,J17:K17,AG17},{$C$27:$H$27,$J$27:$K$27,$AG$27})   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: B=0.9531706748
    C:H,J:AE,AG  =C13   <- as written in C17  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: C=1.849015695, D=1.282654454, E=1.065815182, F=0.6727436819, G=1.604211168, H=1.163041807, J=1.041970357, K=0.6160828719, L=0.9800930544, M=0.8002378559, N=0.8392178205, O=0.983475856, P=0.8392178205, Q=1.210488575, R=0.8392178205, S=0.9975671633, T=0.8392178205, U=0.8392178205, V=0.7375293263, W=0.8392178205, X=0.8392178205, Y=0.8392178205, Z=1.032111297, AA=0.5759864833, AB=0.7081813202, AC=0.8485207611, AD=0.8829564175, AE=0.9275980585, AG=0.8392178205
    I  =B17   <- as written in I17  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: I=0.9531706748
    AF  =$AG17   <- as written in AF17  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: AF=0.8392178205
    AI  =average(C17:H17,J17:AF17)   <- as written in AI17  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: AI=0.94942213
    AH  EMPTY (no value, no formula)
[18] A="Percentage of costs covered by Helen Keller International"
    B  =AVERAGE.WEIGHTED({C18:H18,J18:K18,AG18},{$C$27:$H$27,$J$27:$K$27,$AG$27})   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  (pattern 1 of 18 in this row)  fmt 0%
        values: B=0.6030046108
    C  ='Burkina Faso'!C54   <- as written in C18  (pattern 2 of 18 in this row)  fmt 0%
        values: C=0.4464602965
    D  =Cameroon!C29   <- as written in D18  (pattern 3 of 18 in this row)  fmt 0%
        values: D=0.6426838621
    E  ='Cote dIvoire'!C29   <- as written in E18  (pattern 4 of 18 in this row)  fmt 0%
        values: E=0.6059977675
    F  =DRC!C29   <- as written in F18  (pattern 5 of 18 in this row)  fmt 0%
        values: F=0.6026832764
    G  =Guinea!C29   <- as written in G18  (pattern 6 of 18 in this row)  fmt 0%
        values: G=0.652236682
    H  =Kenya!C29   <- as written in H18  (pattern 7 of 18 in this row)  fmt 0%
        values: H=0.6299243867
    I  =B18   <- as written in I18  (pattern 8 of 18 in this row)  fmt 0%
        values: I=0.6030046108
    J  =Mali!C29   <- as written in J18  (pattern 9 of 18 in this row)  fmt 0%
        values: J=0.6073279954
    K  =Niger!C29   <- as written in K18  (pattern 10 of 18 in this row)  fmt 0%
        values: K=0.5501911923
    L  =Adamawa!C29   <- as written in L18  (pattern 11 of 18 in this row)  fmt 0%
        values: L=0.6238765187
    M  ='Akwa-Ibom'!C29   <- as written in M18  (pattern 12 of 18 in this row)  fmt 0%
        values: M=0.6165098076
    N,P,R,T:U,W:Y,AA:AG  ='Nigeria (national)'!$C$29   <- as written in N18  (pattern 13 of 18 in this row)  fmt 0%
        values: N=0.6203877576, P=0.6203877576, R=0.6203877576, T=0.6203877576, U=0.6203877576, W=0.6203877576, X=0.6203877576, Y=0.6203877576, AA=0.6203877576, AB=0.6203877576, AC=0.6203877576, AD=0.6203877576, AE=0.6203877576, AF=0.6203877576, AG=0.6203877576
    O  =Benue!C29   <- as written in O18  (pattern 14 of 18 in this row)  fmt 0%
        values: O=0.6259694254
    Q  =Ebonyi!C29   <- as written in Q18  (pattern 15 of 18 in this row)  fmt 0%
        values: Q=0.6206032562
    S  =Ekiti!C29   <- as written in S18  (pattern 16 of 18 in this row)  fmt 0%
        values: S=0.6330250484
    V  =Nasarawa!C29   <- as written in V18  (pattern 17 of 18 in this row)  fmt 0%
        values: V=0.5981913436
    Z  =Taraba!C29   <- as written in Z18  (pattern 18 of 18 in this row)  fmt 0%
        values: Z=0.631671287
[19] A="Percentage of total costs covered by Nutrition International (vitamin A capsule procurement)"
    B  =AVERAGE.WEIGHTED({C19:H19,J19:K19,AG19},{$C$27:$H$27,$J$27:$K$27,$AG$27})   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  (pattern 1 of 18 in this row)  fmt 0%
        values: B=0.09188702484
    C  ='Burkina Faso'!C55   <- as written in C19  (pattern 2 of 18 in this row)  fmt 0%
        values: C=0.04567807549
    D  =Cameroon!C30   <- as written in D19  (pattern 3 of 18 in this row)  fmt 0%
        values: D=0.05731613794
    E  ='Cote dIvoire'!C30   <- as written in E19  (pattern 4 of 18 in this row)  fmt 0%
        values: E=0.09400223255
    F  =DRC!C30   <- as written in F19  (pattern 5 of 18 in this row)  fmt 0%
        values: F=0.0973167236
    G  =Guinea!C30   <- as written in G19  (pattern 6 of 18 in this row)  fmt 0%
        values: G=0.04776331801
    H  =Kenya!C30   <- as written in H19  (pattern 7 of 18 in this row)  fmt 0%
        values: H=0.07007561332
    I  =B19   <- as written in I19  (pattern 8 of 18 in this row)  fmt 0%
        values: I=0.09188702484
    J  =Mali!C30   <- as written in J19  (pattern 9 of 18 in this row)  fmt 0%
        values: J=0.09267200459
    K  =Niger!C30   <- as written in K19  (pattern 10 of 18 in this row)  fmt 0%
        values: K=0.1498088077
    L  =Adamawa!C30   <- as written in L19  (pattern 11 of 18 in this row)  fmt 0%
        values: L=0.0761234813
    M  ='Akwa-Ibom'!C30   <- as written in M19  (pattern 12 of 18 in this row)  fmt 0%
        values: M=0.08349019237
    N,P,R,T:U,W:Y,AA:AG  ='Nigeria (national)'!$C$30   <- as written in N19  (pattern 13 of 18 in this row)  fmt 0%
        values: N=0.07961224237, P=0.07961224237, R=0.07961224237, T=0.07961224237, U=0.07961224237, W=0.07961224237, X=0.07961224237, Y=0.07961224237, AA=0.07961224237, AB=0.07961224237, AC=0.07961224237, AD=0.07961224237, AE=0.07961224237, AF=0.07961224237, AG=0.07961224237
    O  =Benue!C30   <- as written in O19  (pattern 14 of 18 in this row)  fmt 0%
        values: O=0.0740305746
    Q  =Ebonyi!C30   <- as written in Q19  (pattern 15 of 18 in this row)  fmt 0%
        values: Q=0.07939674376
    S  =Ekiti!C30   <- as written in S19  (pattern 16 of 18 in this row)  fmt 0%
        values: S=0.06697495165
    V  =Nasarawa!C30   <- as written in V19  (pattern 17 of 18 in this row)  fmt 0%
        values: V=0.1018086564
    Z  =Taraba!C30   <- as written in Z19  (pattern 18 of 18 in this row)  fmt 0%
        values: Z=0.06832871295
[20] A="Percentage of total costs covered by other philanthropic actors"
    B  =AVERAGE.WEIGHTED({C20:H20,J20:K20,AG20},{$C$27:$H$27,$J$27:$K$27,$AG$27})   <- Google-only formula recovered from the export wrapper, as in B20; the stored result is all the export keeps  (pattern 1 of 18 in this row)  fmt 0%
        values: B=0.001827508939
    C  ='Burkina Faso'!C56   <- as written in C20  (pattern 2 of 18 in this row)  fmt 0%
        values: C=0.07436215472
    D  =Cameroon!C31   <- as written in D20  (pattern 3 of 18 in this row)  fmt 0%
        values: D=0
    E  ='Cote dIvoire'!C31   <- as written in E20  (pattern 4 of 18 in this row)  fmt 0%
        values: E=0
    F  =DRC!C31   <- as written in F20  (pattern 5 of 18 in this row)  fmt 0%
        values: F=0
    G  =Guinea!C31   <- as written in G20  (pattern 6 of 18 in this row)  fmt 0%
        values: G=0
    H  =Kenya!C31   <- as written in H20  (pattern 7 of 18 in this row)  fmt 0%
        values: H=0
    I  =B20   <- as written in I20  (pattern 8 of 18 in this row)  fmt 0%
        values: I=0.001827508939
    J  =Mali!C31   <- as written in J20  (pattern 9 of 18 in this row)  fmt 0%
        values: J=0
    K  =Niger!C31   <- as written in K20  (pattern 10 of 18 in this row)  fmt 0%
        values: K=0
    L  =Adamawa!C31   <- as written in L20  (pattern 11 of 18 in this row)  fmt 0%
        values: L=0
    M  ='Akwa-Ibom'!C31   <- as written in M20  (pattern 12 of 18 in this row)  fmt 0%
        values: M=0
    N,P,R,T:U,W:Y,AA:AG  ='Nigeria (national)'!$C$31   <- as written in N20  (pattern 13 of 18 in this row)  fmt 0%
        values: N=0, P=0, R=0, T=0, U=0, W=0, X=0, Y=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    O  =Benue!C31   <- as written in O20  (pattern 14 of 18 in this row)  fmt 0%
        values: O=0
    Q  =Ebonyi!C31   <- as written in Q20  (pattern 15 of 18 in this row)  fmt 0%
        values: Q=0
    S  =Ekiti!C31   <- as written in S20  (pattern 16 of 18 in this row)  fmt 0%
        values: S=0
    V  =Nasarawa!C31   <- as written in V20  (pattern 17 of 18 in this row)  fmt 0%
        values: V=0
    Z  =Taraba!C31   <- as written in Z20  (pattern 18 of 18 in this row)  fmt 0%
        values: Z=0
[21] A="Government financial costs as a percentage of total costs"
    B  =AVERAGE.WEIGHTED({C21:H21,J21:K21,AG21},{$C$27:$H$27,$J$27:$K$27,$AG$27})   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  (pattern 1 of 18 in this row)  fmt 0%
        values: B=0.003280855453
    C  ='Burkina Faso'!C57   <- as written in C21  (pattern 2 of 18 in this row)  fmt 0%
        values: C=0.1334994733
    D  =Cameroon!C32   <- as written in D21  (pattern 3 of 18 in this row)  fmt 0%
        values: D=0
    E  ='Cote dIvoire'!C32   <- as written in E21  (pattern 4 of 18 in this row)  fmt 0%
        values: E=0
    F  =DRC!C32   <- as written in F21  (pattern 5 of 18 in this row)  fmt 0%
        values: F=0
    G  =Guinea!C32   <- as written in G21  (pattern 6 of 18 in this row)  fmt 0%
        values: G=0
    H  =Kenya!C32   <- as written in H21  (pattern 7 of 18 in this row)  fmt 0%
        values: H=0
    I  =B21   <- as written in I21  (pattern 8 of 18 in this row)  fmt 0%
        values: I=0.003280855453
    J  =Mali!C32   <- as written in J21  (pattern 9 of 18 in this row)  fmt 0%
        values: J=0
    K  =Niger!C32   <- as written in K21  (pattern 10 of 18 in this row)  fmt 0%
        values: K=0
    L  =Adamawa!C32   <- as written in L21  (pattern 11 of 18 in this row)  fmt 0%
        values: L=0
    M  ='Akwa-Ibom'!C32   <- as written in M21  (pattern 12 of 18 in this row)  fmt 0%
        values: M=0
    N,P,R,T:U,W:Y,AA:AG  ='Nigeria (national)'!$C$32   <- as written in N21  (pattern 13 of 18 in this row)  fmt 0%
        values: N=0, P=0, R=0, T=0, U=0, W=0, X=0, Y=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0
    O  =Benue!C32   <- as written in O21  (pattern 14 of 18 in this row)  fmt 0%
        values: O=0
    Q  =Ebonyi!C32   <- as written in Q21  (pattern 15 of 18 in this row)  fmt 0%
        values: Q=0
    S  =Ekiti!C32   <- as written in S21  (pattern 16 of 18 in this row)  fmt 0%
        values: S=0
    V  =Nasarawa!C32   <- as written in V21  (pattern 17 of 18 in this row)  fmt 0%
        values: V=0
    Z  =Taraba!C32   <- as written in Z21  (pattern 18 of 18 in this row)  fmt 0%
        values: Z=0
[22] A="In-kind government costs as a percentage of total costs"
    B  =AVERAGE.WEIGHTED({C22:H22,J22:K22,AG22},{$C$27:$H$27,$J$27:$K$27,$AG$27})   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  (pattern 1 of 18 in this row)  fmt 0%
        values: B=0.3
    C  ='Burkina Faso'!C58   <- as written in C22  (pattern 2 of 18 in this row)  fmt 0%
        values: C=0.3
    D  =Cameroon!C33   <- as written in D22  (pattern 3 of 18 in this row)  fmt 0%
        values: D=0.3
    E  ='Cote dIvoire'!C33   <- as written in E22  (pattern 4 of 18 in this row)  fmt 0%
        values: E=0.3
    F  =DRC!C33   <- as written in F22  (pattern 5 of 18 in this row)  fmt 0%
        values: F=0.3
    G  =Guinea!C33   <- as written in G22  (pattern 6 of 18 in this row)  fmt 0%
        values: G=0.3
    H  =Kenya!C33   <- as written in H22  (pattern 7 of 18 in this row)  fmt 0%
        values: H=0.3
    I  =B22   <- as written in I22  (pattern 8 of 18 in this row)  fmt 0%
        values: I=0.3
    J  =Mali!C33   <- as written in J22  (pattern 9 of 18 in this row)  fmt 0%
        values: J=0.3
    K  =Niger!C33   <- as written in K22  (pattern 10 of 18 in this row)  fmt 0%
        values: K=0.3
    L  =Adamawa!C33   <- as written in L22  (pattern 11 of 18 in this row)  fmt 0%
        values: L=0.3
    M  ='Akwa-Ibom'!C33   <- as written in M22  (pattern 12 of 18 in this row)  fmt 0%
        values: M=0.3
    N,P,R,T:U,W:Y,AA:AG  ='Nigeria (national)'!$C$33   <- as written in N22  (pattern 13 of 18 in this row)  fmt 0%
        values: N=0.3, P=0.3, R=0.3, T=0.3, U=0.3, W=0.3, X=0.3, Y=0.3, AA=0.3, AB=0.3, AC=0.3, AD=0.3, AE=0.3, AF=0.3, AG=0.3
    O  =Benue!C33   <- as written in O22  (pattern 14 of 18 in this row)  fmt 0%
        values: O=0.3
    Q  =Ebonyi!C33   <- as written in Q22  (pattern 15 of 18 in this row)  fmt 0%
        values: Q=0.3
    S  =Ekiti!C33   <- as written in S22  (pattern 16 of 18 in this row)  fmt 0%
        values: S=0.3
    V  =Nasarawa!C33   <- as written in V22  (pattern 17 of 18 in this row)  fmt 0%
        values: V=0.3
    Z  =Taraba!C33   <- as written in Z22  (pattern 18 of 18 in this row)  fmt 0%
        values: Z=0.3
[25] A="Outputs" | B="Overall" | C="Burkina Faso" | D="Cameroon" | E="Cote d'Ivoire" | F="DRC" | G="Guinea" | H="Kenya" | I="Madagascar" [note] | J="Mali" | K="Niger" | L="Adamawa" | M="Akwa-Ibom" | N="Anambra" | O="Benue" | P="Delta" | Q="Ebonyi" | R="Edo" | S="Ekiti" | T="Imo" | U="Kogi" | V="Nasarawa" | W="Ogun" | X="Osun" | Y="Rivers" | Z="Taraba" | AA="Kaduna" | AB="Niger" | AC="Plateau" | AD="Sokoto" | AE="Kebbi" | AF="FCT (Abuja)" | AG="Nigeria-national"
[26] A="Total estimated supplements delivered, 2022 to R1 2023" | I="-" | P="-" | R="-" | T:U="-" | W:Y="-" | AA:AE="-"
    B  =sum(D26:L26)   <- as written in B26  (pattern 1 of 18 in this row)  fmt #,##0
        values: B=64310333.89
    C  ='Burkina Faso'!C30   <- as written in C26  (pattern 2 of 18 in this row)  fmt #,##0
        values: C=2637738.297
    D  =Cameroon!C20   <- as written in D26  (pattern 3 of 18 in this row)  fmt #,##0
        values: D=7570579.971
    E  ='Cote dIvoire'!C20   <- as written in E26  (pattern 4 of 18 in this row)  fmt #,##0
        values: E=10193950.64
    F  =DRC!C20   <- as written in F26  (pattern 5 of 18 in this row)  fmt #,##0
        values: F=12759236.43
    G  =Guinea!C20   <- as written in G26  (pattern 6 of 18 in this row)  fmt #,##0
        values: G=3161583.527
    H  =Kenya!C20   <- as written in H26  (pattern 7 of 18 in this row)  fmt #,##0
        values: H=7851336.948
    J  =Mali!C20   <- as written in J26  (pattern 8 of 18 in this row)  fmt #,##0
        values: J=5392648.24
    K  =Niger!C20   <- as written in K26  (pattern 9 of 18 in this row)  fmt #,##0
        values: K=15060760.99
    L  =Adamawa!C20   <- as written in L26  (pattern 10 of 18 in this row)  fmt #,##0
        values: L=2320237.141
    M  ='Akwa-Ibom'!C20   <- as written in M26  (pattern 11 of 18 in this row)  fmt #,##0
        values: M=2056482.869
    O  =Benue!C20   <- as written in O26  (pattern 12 of 18 in this row)  fmt #,##0
        values: O=3110821.169
    Q  =Ebonyi!C20   <- as written in Q26  (pattern 13 of 18 in this row)  fmt #,##0
        values: Q=1042478.01
    S  =Ekiti!C20   <- as written in S26  (pattern 14 of 18 in this row)  fmt #,##0
        values: S=1181285.258
    V  =Nasarawa!C20   <- as written in V26  (pattern 15 of 18 in this row)  fmt #,##0
        values: V=2900134.799
    Z  =Taraba!C20   <- as written in Z26  (pattern 16 of 18 in this row)  fmt #,##0
        values: Z=1663664.784
    AF  ='FCT (Abuja)'!C20   <- as written in AF26  (pattern 17 of 18 in this row)  fmt #,##0
        values: AF=939960.306
    AG  ='Nigeria (national)'!$C$20   <- as written in AG26  (pattern 18 of 18 in this row)  fmt #,##0
        values: AG=15215064.34
    N  EMPTY (no value, no formula)
[27] A="Number of supplements effectively covered by Helen Keller International, 2022 to R1 2023" | I="-" | P="-" | R="-" | T:U="-" | W:Y="-" | AA:AE="-"
    B  =sum(D27:L27)   <- as written in B27  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=38749574.45
    C:H,J:M,O,Q,S,V,Z,AF:AG  =C18*C26   <- as written in C27  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1177645.422, D=4865489.574, E=6177511.331, F=7689778.417, G=2062100.75, H=4945748.612, J=3275106.246, K=8286298.047, L=1447541.47, M=1267841.858, O=1947278.939, Q=646965.2478, S=747783.1572, V=1734835.532, Z=1050889.276, AF=583139.8665, AG=9439239.646
    N  EMPTY (no value, no formula)
[29] A="Explanatory notes (2022 edition, not updated for 2024)"
```
