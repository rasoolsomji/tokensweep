# External validity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="Helen Keller International" | Q="Malaria Consortium" | AG="Nutrition International"
[2] I="Burkina Faso" | J="Cameroon" | K="Côte d'Ivoire" | L="DRC" | M="Guinea" | N="Kenya" | O="Madagascar" | P="Mali" | Q="Niger" | R:AF="Nigeria" | AG="Angola" | AH="Chad" | AI="Togo" | AJ="Uganda"
[3] H="All locations" | R="Borno" | S="Bauchi" | T="Kaduna" | U="Kano" | V="Kebbi" | W="Jigawa" | X="Niger" | Y="FCT (Abuja)" | Z="Plateau" | AA="Kogi" | AB="Oyo" | AC="Sokoto" | AD="Osun" | AE="Rivers" | AF="Taraba"
[4] E="Final cost-effectiveness estimate (pulled from "Main calcs" sheet for visibility)" | G="main"
    F,H:AJ  ='Main CEA'!F147   <- as written in F4
        values: F=xcash, H=-, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!, N=#REF!, O=#REF!, P=#REF!, Q=#REF!, R=#REF!, S=54.32367013, T=14.29778312, U=45.78740799, V=50.7373673, W=58.31615359, X=10.09075407, Y=4.750277822, Z=6.141128308, AA=3.410820803, AB=2.800386128, AC=87.72428732, AD=#REF!, AE=#REF!, AF=#REF!, AG=#REF!, AH=#REF!, AI=#REF!, AJ=#REF!
[5] A="Vitamin A deficiency prevalence for Nigerian states"
[7] C="Vitamin A deficiency prevalence in Nigeria according to the latest national survey"
[8] E="Vitamin A deficiency prevalence in Nigeria according to the latest national survey" | F="%" | G="input"
    H:AJ  =Inputs!H64   <- as written in H8  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.295, S=0.295, T=0.295, U=0.295, V=0.295, W=0.295, X=0.295, Y=0.295, Z=0.295, AA=0.295, AB=0.295, AC=0.295, AD=0.295, AE=0.295, AF=0.295, AG=-, AH=-, AI=-, AJ=-
[9] E="Year of latest national vitamin A deficiency survey in Nigeria" | F="year" | G="input"
    H:AJ  =Inputs!H65   <- as written in H9  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=2001, S=2001, T=2001, U=2001, V=2001, W=2001, X=2001, Y=2001, Z=2001, AA=2001, AB=2001, AC=2001, AD=2001, AE=2001, AF=2001, AG=-, AH=-, AI=-, AJ=-
[11] C="National data on health proxies for vitamin A deficiency according to DHS surveys"
[12] E="National proportion of people under age 5 who were experiencing stunting in 2003" | F="%" | G="input"
    H:AJ  =Inputs!H68   <- as written in H12  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.383, S=0.383, T=0.383, U=0.383, V=0.383, W=0.383, X=0.383, Y=0.383, Z=0.383, AA=0.383, AB=0.383, AC=0.383, AD=0.383, AE=0.383, AF=0.383, AG=-, AH=-, AI=-, AJ=-
[13] E="National proportion of people age 6-9 months who were experiencing stunting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H69   <- as written in H13  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.247, S=0.247, T=0.247, U=0.247, V=0.247, W=0.247, X=0.247, Y=0.247, Z=0.247, AA=0.247, AB=0.247, AC=0.247
[14] E="National proportion of people age 10-11 months who were experiencing stunting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H70   <- as written in H14  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.362, S=0.362, T=0.362, U=0.362, V=0.362, W=0.362, X=0.362, Y=0.362, Z=0.362, AA=0.362, AB=0.362, AC=0.362
[15] E="National proportion of people age 12-23 months who were experiencing stunting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H71   <- as written in H15  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.494, S=0.494, T=0.494, U=0.494, V=0.494, W=0.494, X=0.494, Y=0.494, Z=0.494, AA=0.494, AB=0.494, AC=0.494
[16] E="National proportion of people age 24-35 months who were experiencing stunting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H72   <- as written in H16  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.433, S=0.433, T=0.433, U=0.433, V=0.433, W=0.433, X=0.433, Y=0.433, Z=0.433, AA=0.433, AB=0.433, AC=0.433
[17] E="National proportion of people age 36-47 months who were experiencing stunting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H73   <- as written in H17  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.439, S=0.439, T=0.439, U=0.439, V=0.439, W=0.439, X=0.439, Y=0.439, Z=0.439, AA=0.439, AB=0.439, AC=0.439
[18] E="National proportion of people age 48-59 months who were experiencing stunting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H74   <- as written in H18  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.413, S=0.413, T=0.413, U=0.413, V=0.413, W=0.413, X=0.413, Y=0.413, Z=0.413, AA=0.413, AB=0.413, AC=0.413
[19] E="National proportion of people under age 5 who were experiencing wasting in 2003" | F="%" | G="input"
    H:AJ  =Inputs!H75   <- as written in H19  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.092, S=0.092, T=0.092, U=0.092, V=0.092, W=0.092, X=0.092, Y=0.092, Z=0.092, AA=0.092, AB=0.092, AC=0.092, AD=0.092, AE=0.092, AF=0.092, AG=-, AH=-, AI=-, AJ=-
[20] E="National proportion of people age 6-9 months who were experiencing wasting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H76   <- as written in H20  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.142, S=0.142, T=0.142, U=0.142, V=0.142, W=0.142, X=0.142, Y=0.142, Z=0.142, AA=0.142, AB=0.142, AC=0.142
[21] E="National proportion of people age 10-11 months who were experiencing wasting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H77   <- as written in H21  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.098, S=0.098, T=0.098, U=0.098, V=0.098, W=0.098, X=0.098, Y=0.098, Z=0.098, AA=0.098, AB=0.098, AC=0.098
[22] E="National proportion of people age 12-23 months who were experiencing wasting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H78   <- as written in H22  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.15, S=0.15, T=0.15, U=0.15, V=0.15, W=0.15, X=0.15, Y=0.15, Z=0.15, AA=0.15, AB=0.15, AC=0.15
[23] E="National proportion of people age 24-35 months who were experiencing wasting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H79   <- as written in H23  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.059, S=0.059, T=0.059, U=0.059, V=0.059, W=0.059, X=0.059, Y=0.059, Z=0.059, AA=0.059, AB=0.059, AC=0.059
[24] E="National proportion of people age 36-47 months who were experiencing wasting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H80   <- as written in H24  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.08, S=0.08, T=0.08, U=0.08, V=0.08, W=0.08, X=0.08, Y=0.08, Z=0.08, AA=0.08, AB=0.08, AC=0.08
[25] E="National proportion of people age 48-59 months who were experiencing wasting in 2003" | F="%" | G="input"
    H:AC  =Inputs!H81   <- as written in H25  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.064, S=0.064, T=0.064, U=0.064, V=0.064, W=0.064, X=0.064, Y=0.064, Z=0.064, AA=0.064, AB=0.064, AC=0.064
[26] E="Number of children 6-9 months surveyed in Nigeria DHS 2003" | F="%" | G="input"
    H:AC  =Inputs!H82   <- as written in H26  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=425, S=425, T=425, U=425, V=425, W=425, X=425, Y=425, Z=425, AA=425, AB=425, AC=425
[27] E="Number of children 10-11 months surveyed in Nigeria DHS 2003" | F="%" | G="input"
    H:AC  =Inputs!H83   <- as written in H27  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=179, S=179, T=179, U=179, V=179, W=179, X=179, Y=179, Z=179, AA=179, AB=179, AC=179
[28] E="Number of children 12-23 months surveyed in Nigeria DHS 2003" | F="%" | G="input"
    H:AC  =Inputs!H84   <- as written in H28  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=889, S=889, T=889, U=889, V=889, W=889, X=889, Y=889, Z=889, AA=889, AB=889, AC=889
[29] E="Number of children 24-35 months surveyed in Nigeria DHS 2003" | F="%" | G="input"
    H:AC  =Inputs!H85   <- as written in H29  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=972, S=972, T=972, U=972, V=972, W=972, X=972, Y=972, Z=972, AA=972, AB=972, AC=972
[30] E="Number of children 36-47 months surveyed in Nigeria DHS 2003" | F="%" | G="input"
    H:AC  =Inputs!H86   <- as written in H30  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=985, S=985, T=985, U=985, V=985, W=985, X=985, Y=985, Z=985, AA=985, AB=985, AC=985
[31] E="Number of children 48-59 months surveyed in Nigeria DHS 2003" | F="%" | G="input"
    H:AC  =Inputs!H87   <- as written in H31  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=812, S=812, T=812, U=812, V=812, W=812, X=812, Y=812, Z=812, AA=812, AB=812, AC=812
[32] E="National proportion of people age 6-59 months who were experiencing stunting in 2003" | F="%" | G="calc" | H="-"
    R:AC  =average.weighted(R13:R18,R26:R31)   <- Google-only formula recovered from the export wrapper, as in R32; the stored result is all the export keeps  fmt 0%
        values: R=0.4217705303, S=0.4217705303, T=0.4217705303, U=0.4217705303, V=0.4217705303, W=0.4217705303, X=0.4217705303, Y=0.4217705303, Z=0.4217705303, AA=0.4217705303, AB=0.4217705303, AC=0.4217705303
[33] E="National proportion of people age 6-59 months who were experiencing wasting in 2003" | F="%" | G="calc" | H="-"
    R:AC  =average.weighted(R20:R25,R26:R31)   <- Google-only formula recovered from the export wrapper, as in R33; the stored result is all the export keeps  fmt 0%
        values: R=0.09370201783, S=0.09370201783, T=0.09370201783, U=0.09370201783, V=0.09370201783, W=0.09370201783, X=0.09370201783, Y=0.09370201783, Z=0.09370201783, AA=0.09370201783, AB=0.09370201783, AC=0.09370201783
[34] E="National proportion of people under age 5 who were experiencing stunting in 2018" | F="%" | G="input"
    H:AJ  =Inputs!H88   <- as written in H34  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.368, S=0.368, T=0.368, U=0.368, V=0.368, W=0.368, X=0.368, Y=0.368, Z=0.368, AA=0.368, AB=0.368, AC=0.368, AD=0.368, AE=0.368, AF=0.368, AG=-, AH=-, AI=-, AJ=-
[35] E="National proportion of people age 6-8 months who were experiencing stunting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H89   <- as written in H35  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.212, S=0.212, T=0.212, U=0.212, V=0.212, W=0.212, X=0.212, Y=0.212, Z=0.212, AA=0.212, AB=0.212, AC=0.212
[36] E="National proportion of people age 9-11 months who were experiencing stunting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H90   <- as written in H36  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.257, S=0.257, T=0.257, U=0.257, V=0.257, W=0.257, X=0.257, Y=0.257, Z=0.257, AA=0.257, AB=0.257, AC=0.257
[37] E="National proportion of people age 12-17 months who were experiencing stunting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H91   <- as written in H37  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.359, S=0.359, T=0.359, U=0.359, V=0.359, W=0.359, X=0.359, Y=0.359, Z=0.359, AA=0.359, AB=0.359, AC=0.359
[38] E="National proportion of people age 18-23 months who were experiencing stunting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H92   <- as written in H38  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.421, S=0.421, T=0.421, U=0.421, V=0.421, W=0.421, X=0.421, Y=0.421, Z=0.421, AA=0.421, AB=0.421, AC=0.421
[39] E="National proportion of people age 24-35 months who were experiencing stunting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H93   <- as written in H39  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.472, S=0.472, T=0.472, U=0.472, V=0.472, W=0.472, X=0.472, Y=0.472, Z=0.472, AA=0.472, AB=0.472, AC=0.472
[40] E="National proportion of people age 36-47 months who were experiencing stunting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H94   <- as written in H40  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.427, S=0.427, T=0.427, U=0.427, V=0.427, W=0.427, X=0.427, Y=0.427, Z=0.427, AA=0.427, AB=0.427, AC=0.427
[41] E="National proportion of people age 48-59 months who were experiencing stunting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H95   <- as written in H41  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.35, S=0.35, T=0.35, U=0.35, V=0.35, W=0.35, X=0.35, Y=0.35, Z=0.35, AA=0.35, AB=0.35, AC=0.35
[42] E="National proportion of people under age 5 who were experiencing wasting in 2018" | F="%" | G="input"
    H:AJ  =Inputs!H96   <- as written in H42  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.068, S=0.068, T=0.068, U=0.068, V=0.068, W=0.068, X=0.068, Y=0.068, Z=0.068, AA=0.068, AB=0.068, AC=0.068, AD=0.068, AE=0.068, AF=0.068, AG=-, AH=-, AI=-, AJ=-
[43] E="National proportion of people age 6-8 months who were experiencing wasting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H97   <- as written in H43  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.124, S=0.124, T=0.124, U=0.124, V=0.124, W=0.124, X=0.124, Y=0.124, Z=0.124, AA=0.124, AB=0.124, AC=0.124
[44] E="National proportion of people age 9-11 months who were experiencing wasting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H98   <- as written in H44  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.147, S=0.147, T=0.147, U=0.147, V=0.147, W=0.147, X=0.147, Y=0.147, Z=0.147, AA=0.147, AB=0.147, AC=0.147
[45] E="National proportion of people age 12-17 months who were experiencing wasting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H99   <- as written in H45  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.137, S=0.137, T=0.137, U=0.137, V=0.137, W=0.137, X=0.137, Y=0.137, Z=0.137, AA=0.137, AB=0.137, AC=0.137
[46] E="National proportion of people age 18-23 months who were experiencing wasting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H100   <- as written in H46  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.081, S=0.081, T=0.081, U=0.081, V=0.081, W=0.081, X=0.081, Y=0.081, Z=0.081, AA=0.081, AB=0.081, AC=0.081
[47] E="National proportion of people age 24-35 months who were experiencing wasting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H101   <- as written in H47  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.053, S=0.053, T=0.053, U=0.053, V=0.053, W=0.053, X=0.053, Y=0.053, Z=0.053, AA=0.053, AB=0.053, AC=0.053
[48] E="National proportion of people age 36-47 months who were experiencing wasting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H102   <- as written in H48  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.031, S=0.031, T=0.031, U=0.031, V=0.031, W=0.031, X=0.031, Y=0.031, Z=0.031, AA=0.031, AB=0.031, AC=0.031
[49] E="National proportion of people age 48-59 months who were experiencing wasting in 2018" | F="%" | G="input"
    H:AC  =Inputs!H103   <- as written in H49  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=0.039, S=0.039, T=0.039, U=0.039, V=0.039, W=0.039, X=0.039, Y=0.039, Z=0.039, AA=0.039, AB=0.039, AC=0.039
[50] E="Number of children 6-8 months surveyed in Nigeria DHS 2018" | F="%" | G="input"
    H:AC  =Inputs!H104   <- as written in H50  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=702, S=702, T=702, U=702, V=702, W=702, X=702, Y=702, Z=702, AA=702, AB=702, AC=702
[51] E="Number of children 9-11 months surveyed in Nigeria DHS 2018" | F="%" | G="input"
    H:AC  =Inputs!H105   <- as written in H51  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=605, S=605, T=605, U=605, V=605, W=605, X=605, Y=605, Z=605, AA=605, AB=605, AC=605
[52] E="Number of children 12-17 months surveyed in Nigeria DHS 2018" | F="%" | G="input"
    H:AC  =Inputs!H106   <- as written in H52  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=1471, S=1471, T=1471, U=1471, V=1471, W=1471, X=1471, Y=1471, Z=1471, AA=1471, AB=1471, AC=1471
[53] E="Number of children 18-23 months surveyed in Nigeria DHS 2018" | F="%" | G="input"
    H:AC  =Inputs!H107   <- as written in H53  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=1156, S=1156, T=1156, U=1156, V=1156, W=1156, X=1156, Y=1156, Z=1156, AA=1156, AB=1156, AC=1156
[54] E="Number of children 24-35 months surveyed in Nigeria DHS 2018" | F="%" | G="input"
    H:AC  =Inputs!H108   <- as written in H54  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=2444, S=2444, T=2444, U=2444, V=2444, W=2444, X=2444, Y=2444, Z=2444, AA=2444, AB=2444, AC=2444
[55] E="Number of children 36-47 months surveyed in Nigeria DHS 2018" | F="%" | G="input"
    H:AC  =Inputs!H109   <- as written in H55  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=2533, S=2533, T=2533, U=2533, V=2533, W=2533, X=2533, Y=2533, Z=2533, AA=2533, AB=2533, AC=2533
[56] E="Number of children 48-59 months surveyed in Nigeria DHS 2018" | F="%" | G="input"
    H:AC  =Inputs!H110   <- as written in H56  fmt #,##0.0
        values: H=-, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=2544, S=2544, T=2544, U=2544, V=2544, W=2544, X=2544, Y=2544, Z=2544, AA=2544, AB=2544, AC=2544
[57] E="National proportion of people age 6-59 months who were experiencing stunting in 2018" | F="%" | G="calc" | H="-"
    R:AC  =average.weighted(R35:R41,R50:R56)   <- Google-only formula recovered from the export wrapper, as in R57; the stored result is all the export keeps  fmt 0%
        values: R=0.3880081187, S=0.3880081187, T=0.3880081187, U=0.3880081187, V=0.3880081187, W=0.3880081187, X=0.3880081187, Y=0.3880081187, Z=0.3880081187, AA=0.3880081187, AB=0.3880081187, AC=0.3880081187
[58] E="National proportion of people age 6-59 months who were experiencing wasting in 2018" | F="%" | G="calc" | H="-"
    R:AC  =average.weighted(R43:R49,R50:R56)   <- Google-only formula recovered from the export wrapper, as in R58; the stored result is all the export keeps  fmt 0%
        values: R=0.06795434308, S=0.06795434308, T=0.06795434308, U=0.06795434308, V=0.06795434308, W=0.06795434308, X=0.06795434308, Y=0.06795434308, Z=0.06795434308, AA=0.06795434308, AB=0.06795434308, AC=0.06795434308
[59] E="National proportion of 6-59-month-olds who were experiencing anemia in 2018" | F="%" | G="input"
    H:AJ  =Inputs!H111   <- as written in H59  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.679, S=0.679, T=0.679, U=0.679, V=0.679, W=0.679, X=0.679, Y=0.679, Z=0.679, AA=0.679, AB=0.679, AC=0.679, AD=0.679, AE=0.679, AF=0.679, AG=-, AH=-, AI=-, AJ=-
[61] C="National data on economic proxies for vitamin A deficiency according to the World Bank"
[62] E="National proportion of the population below the international poverty line in 2003" | F="%" | G="input"
    H:AJ  =Inputs!H114   <- as written in H62  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.559, S=0.559, T=0.559, U=0.559, V=0.559, W=0.559, X=0.559, Y=0.559, Z=0.559, AA=0.559, AB=0.559, AC=0.559, AD=0.559, AE=0.559, AF=0.559, AG=-, AH=-, AI=-, AJ=-
[63] E="National proportion of the population below the international poverty line in 2018" | F="%" | G="input"
    H:AJ  =Inputs!H115   <- as written in H63  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.391, S=0.391, T=0.391, U=0.391, V=0.391, W=0.391, X=0.391, Y=0.391, Z=0.391, AA=0.391, AB=0.391, AC=0.391, AD=0.391, AE=0.391, AF=0.391, AG=-, AH=-, AI=-, AJ=-
[65] C="National data on economic proxies for vitamin A deficiency according to a 2019 NBS survey"
[66] E="National proportion of the population below Nigeria's poverty line in 2019" | F="%" | G="input"
    H:AJ  =Inputs!H118   <- as written in H66  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.4009, S=0.4009, T=0.4009, U=0.4009, V=0.4009, W=0.4009, X=0.4009, Y=0.4009, Z=0.4009, AA=0.4009, AB=0.4009, AC=0.4009, AD=0.4009, AE=0.4009, AF=0.4009, AG=-, AH=-, AI=-, AJ=-
[68] C="Change in proxies for vitamin A deficiency over time"
[69] E="Change in rates of stunting among people under age 5 between 2003 and 2018" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AC  =(R57-R32)/R32   <- as written in R69  (pattern 1 of 2 in this row)  fmt 0%
        values: R=-0.0800492427, S=-0.0800492427, T=-0.0800492427, U=-0.0800492427, V=-0.0800492427, W=-0.0800492427, X=-0.0800492427, Y=-0.0800492427, Z=-0.0800492427, AA=-0.0800492427, AB=-0.0800492427, AC=-0.0800492427
    AD:AF  =(AD34-AD12)/AD12   <- as written in AD69  (pattern 2 of 2 in this row)  fmt 0%
        values: AD=-0.03916449086, AE=-0.03916449086, AF=-0.03916449086
[70] E="Change in rates of wasting among people under age 5 between 2003 and 2018" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AC  =(R58-R33)/R33   <- as written in R70  (pattern 1 of 2 in this row)  fmt 0%
        values: R=-0.2747825004, S=-0.2747825004, T=-0.2747825004, U=-0.2747825004, V=-0.2747825004, W=-0.2747825004, X=-0.2747825004, Y=-0.2747825004, Z=-0.2747825004, AA=-0.2747825004, AB=-0.2747825004, AC=-0.2747825004
    AD:AF  =(AD42-AD19)/AD19   <- as written in AD70  (pattern 2 of 2 in this row)  fmt 0%
        values: AD=-0.2608695652, AE=-0.2608695652, AF=-0.2608695652
[71] E="Change in poverty rates between 2003 and 2018 according to World Bank data" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =(R63-R62)/R62   <- as written in R71  fmt 0%
        values: R=-0.3005366726, S=-0.3005366726, T=-0.3005366726, U=-0.3005366726, V=-0.3005366726, W=-0.3005366726, X=-0.3005366726, Y=-0.3005366726, Z=-0.3005366726, AA=-0.3005366726, AB=-0.3005366726, AC=-0.3005366726, AD=-0.3005366726, AE=-0.3005366726, AF=-0.3005366726
[72] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input"
    H:AK  =Inputs!H121   <- as written in H72  fmt 0%
        values: H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=
[73] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input"
    H:AK  =Inputs!H122   <- as written in H73  fmt 0%
        values: H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=
[74] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input"
    H:AK  =Inputs!H123   <- as written in H74  fmt 0%
        values: H=0.3333333333, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=
[76] C="Approximated change in vitamin A deficiency prevalence over time"
[77] E="Estimated change in vitamin A deficiency prevalence between 2003 and 2018" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =SUMPRODUCT(R69:R71,$H72:$H74)   <- as written in R77  fmt 0%
        values: R=-0.2184561386, S=-0.2184561386, T=-0.2184561386, U=-0.2184561386, V=-0.2184561386, W=-0.2184561386, X=-0.2184561386, Y=-0.2184561386, Z=-0.2184561386, AA=-0.2184561386, AB=-0.2184561386, AC=-0.2184561386, AD=-0.2001902429, AE=-0.2001902429, AF=-0.2001902429
[78] E="Year of early data points for vitamin A deficiency proxies" | F="year" | G="input"
    H:AJ  =Inputs!H126   <- as written in H78  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=2003, S=2003, T=2003, U=2003, V=2003, W=2003, X=2003, Y=2003, Z=2003, AA=2003, AB=2003, AC=2003, AD=2003, AE=2003, AF=2003, AG=-, AH=-, AI=-, AJ=-
[79] E="Year of late data points for vitamin A deficiency proxies" | F="year" | G="input"
    H:AJ  =Inputs!H127   <- as written in H79  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=2018, S=2018, T=2018, U=2018, V=2018, W=2018, X=2018, Y=2018, Z=2018, AA=2018, AB=2018, AC=2018, AD=2018, AE=2018, AF=2018, AG=-, AH=-, AI=-, AJ=-
[80] E="Years between early and late data points for vitamin A deficiency proxies" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R79-R78   <- as written in R80  fmt #,##0
        values: R=15, S=15, T=15, U=15, V=15, W=15, X=15, Y=15, Z=15, AA=15, AB=15, AC=15, AD=15, AE=15, AF=15
[81] E="Approximated average change in vitamin A deficiency per year" | F="ppt" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R77/R80   <- as written in R81  fmt 0.00%
        values: R=-0.01456374257, S=-0.01456374257, T=-0.01456374257, U=-0.01456374257, V=-0.01456374257, W=-0.01456374257, X=-0.01456374257, Y=-0.01456374257, Z=-0.01456374257, AA=-0.01456374257, AB=-0.01456374257, AC=-0.01456374257, AD=-0.01334601619, AE=-0.01334601619, AF=-0.01334601619
[82] E="Expected year of the grantee's VAS campaign" | F="year" | G="input"
    H:AJ  =Inputs!H128   <- as written in H82  fmt #,##0.0
        values: H=-, I=2022, J=2022, K=2022, L=2022, M=-, N=2022, O=2022, P=2022, Q=-, R=2024, S=2024, T=2024, U=2024, V=2024, W=2024, X=2024, Y=2024, Z=2024, AA=2024, AB=2024, AC=2024, AD=2022, AE=2022, AF=2022, AG=2022, AH=2022, AI=2022, AJ=2022
[83] E="Years between the latest national vitamin A deficiency survey in Nigeria and the grantee's VAS campaign" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R82-R9   <- as written in R83  fmt #,##0
        values: R=23, S=23, T=23, U=23, V=23, W=23, X=23, Y=23, Z=23, AA=23, AB=23, AC=23, AD=21, AE=21, AF=21
[84] E="Approximated change in vitamin A deficiency since the latest national survey in Nigeria" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R81*R83   <- as written in R84  fmt 0%
        values: R=-0.3349660791, S=-0.3349660791, T=-0.3349660791, U=-0.3349660791, V=-0.3349660791, W=-0.3349660791, X=-0.3349660791, Y=-0.3349660791, Z=-0.3349660791, AA=-0.3349660791, AB=-0.3349660791, AC=-0.3349660791, AD=-0.2802663401, AE=-0.2802663401, AF=-0.2802663401
[86] C="National vitamin A deficiency prevalence at the time of upcoming campaigns"
[87] E="Estimated national vitamin A deficiency prevalence at the time of a grantee campaign" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R8*(1+R84)   <- as written in R87  fmt 0%
        values: R=0.1961850067, S=0.1961850067, T=0.1961850067, U=0.1961850067, V=0.1961850067, W=0.1961850067, X=0.1961850067, Y=0.1961850067, Z=0.1961850067, AA=0.1961850067, AB=0.1961850067, AC=0.1961850067, AD=0.2123214297, AE=0.2123214297, AF=0.2123214297
[89] C="State-level data on health proxies for vitamin A deficiency according to DHS surveys"
[90] E="State-level proportion of people under age 5 who were experiencing stunting in 2018" | F="%" | G="input"
    H:AJ  =Inputs!H131   <- as written in H90  fmt 0%
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.451, S=0.547, T=0.481, U=0.569, V=0.661, W=0.64, X=0.282, Y=0.212, Z=0.447, AA=0.2, AB=0.345, AC=0.548, AD=0.237, AE=0.168, AF=0.419, AG=-, AH=-, AI=-, AJ=-
[91] E="State-level proportion of people age 6-59 months who were experiencing stunting in 2018" [note] | F="%" | G="calc" | H="-"
    R:AC  =R90*(R57/R34)   <- as written in R91  fmt 0%
        values: R=0.4755208194, S=0.5767403286, T=0.5071519161, U=0.5999364662, V=0.6969384959, W=0.6747967282, X=0.2973323084, Y=0.2235264162, Z=0.4713033399, AA=0.2108739776, AB=0.3637576113, AC=0.5777946985
[92] E="State-level proportion of people under age 5 who were experiencing wasting in 2018" | F="%" | G="input"
    H:AJ  =Inputs!H132   <- as written in H92  fmt 0%
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.16, S=0.085, T=0.048, U=0.064, V=0.123, W=0.096, X=0.047, Y=0.03, Z=0.024, AA=0.039, AB=0.039, AC=0.179, AD=0.045, AE=0.064, AF=0.053, AG=-, AH=-, AI=-, AJ=-
[93] E="State-level proportion of people age 6-59 months who were experiencing wasting in 2018" [note] | F="%" | G="calc" | H="-"
    R:AC  =R92*(R58/R42)   <- as written in R93  fmt 0%
        values: R=0.159892572, S=0.08494292885, T=0.04796777159, U=0.06395702878, V=0.1229174147, W=0.09593554317, X=0.04696844301, Y=0.02997985724, Z=0.02398388579, AA=0.03897381441, AB=0.03897381441, AC=0.1788798149
[94] E="State-level proportion of 6-59-month-olds who were experiencing anemia in 2018" | F="%" | G="input"
    H:AJ  =Inputs!H133   <- as written in H94  fmt 0%
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.712, S=0.757, T=0.484, U=0.729, V=0.808, W=0.819, X=0.75, Y=0.588, Z=0.553, AA=0.636, AB=0.65, AC=0.796, AD=0.576, AE=0.789, AF=0.709, AG=-, AH=-, AI=-, AJ=-
[96] C="State-level data on economic proxies for vitamin A deficiency according to a 2019 NBS survey" [note]
[97] E="State-level proportion of the population below Nigeria's poverty line in 2019" | F="%" | G="input"
    H:AJ  =Inputs!H136   <- as written in H97  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.5505, S=0.615, T=0.435, U=0.5508, V=0.5017, W=0.8702, X=0.6611, Y=0.3866, Z=0.5505, AA=0.285, AB=0.0983, AC=0.8773, AD=0.085, AE=0.239, AF=0.877, AG=-, AH=-, AI=-, AJ=-
[99] C="Adjustment for variation in vitamin A deficiency prevalence across states"
[100] E="Ratio of state-level rates of stunting to the national rate of stunting" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AC  =R91/R57   <- as written in R100  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: R=1.225543478, S=1.486413043, T=1.307065217, U=1.546195652, V=1.796195652, W=1.739130435, X=0.7663043478, Y=0.5760869565, Z=1.214673913, AA=0.5434782609, AB=0.9375, AC=1.489130435
    AD:AF  =AD90/AD34   <- as written in AD100  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: AD=0.6440217391, AE=0.4565217391, AF=1.138586957
[101] E="Ratio of state-level rates of wasting to the national rate of wasting" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AC  =R93/R58   <- as written in R101  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: R=2.352941176, S=1.25, T=0.7058823529, U=0.9411764706, V=1.808823529, W=1.411764706, X=0.6911764706, Y=0.4411764706, Z=0.3529411765, AA=0.5735294118, AB=0.5735294118, AC=2.632352941
    AD:AF  =AD92/AD42   <- as written in AD101  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: AD=0.6617647059, AE=0.9411764706, AF=0.7794117647
[102] E="Ratio of state-level anemia rates to the national anemia rate" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R94/R59   <- as written in R102  fmt #,##0.00
        values: R=1.048600884, S=1.114874816, T=0.7128129602, U=1.073637703, V=1.189985272, W=1.206185567, X=1.104565538, Y=0.8659793814, Z=0.8144329897, AA=0.9366715758, AB=0.9572901325, AC=1.172312224, AD=0.8483063328, AE=1.162002946, AF=1.044182622
[103] E="Ratio of state-level poverty rates to the national poverty rate" | F="#" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R97/R66   <- as written in R103  fmt #,##0.00
        values: R=1.373160389, S=1.534048391, T=1.085058618, U=1.373908705, V=1.251434273, W=2.170616114, X=1.649039661, Y=0.9643302569, Z=1.373160389, AA=0.7109004739, AB=0.2451983038, AC=2.188326266, AD=0.2120229484, AE=0.5961586431, AF=2.18757795
[104] E="Weight placed on change in rates of stunting as a proxy for changes in vitamin A deficiency" | F="%" | G="input"
    H:AJ  =Inputs!H139   <- as written in H104  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[105] E="Weight placed on change in rates of wasting as a proxy for changes in vitamin A deficiency" | F="%" | G="input"
    H:AJ  =Inputs!H140   <- as written in H105  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[106] E="Weight placed on change in rates of anemia as a proxy for changes in vitamin A deficiency" | F="%" | G="input"
    H:AJ  =Inputs!H141   <- as written in H106  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[107] E="Weight placed on change in poverty rates as a proxy for changes in vitamin A deficiency" | F="%" | G="input"
    H:AJ  =Inputs!H142   <- as written in H107  fmt #,##0.0
        values: H=-, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=-, AH=-, AI=-, AJ=-
[108] E="Overall adjustment for variation in vitaman A deficiency prevalence across states" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =SUMPRODUCT(R100:R103,R104:R107)-1   <- as written in R108  fmt 0%
        values: R=0.5000614819, S=0.3463340626, T=-0.04729521283, U=0.2337296327, V=0.5116096817, W=0.6319242054, X=0.05277150418, Y=-0.2881067336, Z=-0.06119788292, AA=-0.3088550694, AB=-0.321620538, AC=0.8705304664, AD=-0.4084710684, AE=-0.2110350504, AF=0.2874398231
[110] C="Estimated state-level vitamin A deficiency prevalence"
[111] E="Final estimated vitamin A deficiency prevalence rate among people under age 5" | F="%" | G="calc" | H:Q="-" | AG:AJ="-"
    R:AF  =R87*(1+R108)   <- as written in R111  fmt 0%
        values: R=0.2942895718, S=0.264130557, T=0.186906395, U=0.2420392562, V=0.2965551555, W=0.3201590611, X=0.2065379846, Y=0.1396627852, Z=0.1841788996, AA=0.1355922728, AB=0.1330878793, AC=0.366970032, AD=0.1255942684, AE=0.1675141661, AF=0.2733510639
[113] A="Vitamin A deficiency prevalence for countries other than Nigeria"
[115] C="Vitamin A deficiency prevalence based on the latest in-country surveys"
[116] E="Vitamin A deficiency prevalence found in most recent survey of people under age 5" | F="%" | G="input" | H="-"
    I:AJ  =Inputs!I145   <- as written in I116  fmt 0%
        values: I=0.245, J=0.35, K=0.24, L=0.61, M=-, N=0.09, O=0.42, P=0.771, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[117] E="Year of most recent vitamin A deficiency survey of people under age 5" | F="year" | G="input" | H="-"
    I:AJ  =Inputs!I146   <- as written in I117  fmt @
        values: I=2010, J=2009, K=2007, L=1999, M=-, N=2011, O=2000, P=1997, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[118] E="Expected year of the grantee's VAS campaign" | F="year" | G="input" | H="-"
    I:AJ  =Inputs!I128   <- as written in I118  fmt @
        values: I=2022, J=2022, K=2022, L=2022, M=-, N=2022, O=2022, P=2022, Q=-, R=2024, S=2024, T=2024, U=2024, V=2024, W=2024, X=2024, Y=2024, Z=2024, AA=2024, AB=2024, AC=2024, AD=2022, AE=2022, AF=2022, AG=2022, AH=2022, AI=2022, AJ=2022
[119] E="Years between the most recent vitamin A deficiency survey and the grantee's VAS campaign" | F="year" | G="calc" | H="-"
    I:AJ  =IFERROR(I118-I117,"-")   <- as written in I119
        values: I=12, J=13, K=15, L=23, M=-, N=11, O=22, P=25, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[120] E="Expected change in vitamin A deficiency per year" [note] | F="ppt" | G="feed" | I:AJ="-"
    H  =R81   <- as written in H120  fmt 0.00%
        values: H=-0.01456374257
[121] E="Estimated change in baseline vitamin A deficiency since the most recent survey" | F="%" | G="calc" | H="-"
    I:AJ  =IFERROR(I119*$H120,"-")   <- as written in I121  fmt 0%
        values: I=-0.1747649109, J=-0.1893286534, K=-0.2184561386, L=-0.3349660791, M=-, N=-0.1602011683, O=-0.3204023366, P=-0.3640935643, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[122] E="Estimated vitamin A deficiency prevalence at the time of the grantee's VAS campaign" | F="%" | G="calc" | H="-"
    I:AJ  =IFERROR(I116*(1+I121),"-")   <- as written in I122  fmt 0%
        values: I=0.2021825968, J=0.2837349713, K=0.1875705267, L=0.4056706917, M=-, N=0.07558189485, O=0.2854310186, P=0.4902838619, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[124] C="Vitamin A deficiency prevalence based on estimates from GBD 2017"
[125] E="Vitamin A deficiency prevalence rate among 6-59-month-olds, derived from GBD 2017" | F="%" | G="input"
    H:AJ  =Inputs!H147   <- as written in H125  fmt 0
        values: H=-, I=0.3068667, J=0.3083889, K=0.3005, L=0.328, M=0.2774778, N=0.3636778, O=0.2654, P=0.3055222, Q=0.3227778, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0.2644151, AH=0.2928463, AI=0.2635964, AJ=0.2343924
[127] C="Weighting for vitamin A deficiency prevalence rates from different sources"
[128] E="Weight assigned to vitamin A deficiency rates found in the most recent surveys" | F="%" | G="input"
    H:AJ  =Inputs!H150   <- as written in H128  fmt "$"#,##0
        values: H=-, I=0.25, J=0.5, K=0.5, L=0.5, M=0, N=0.5, O=0.5, P=0.25, Q=0, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0, AH=0, AI=0, AJ=0
[129] E="Weight assigned to vitamin A deficiency rates from GBD 2017" | F="%" | G="input"
    H:AJ  =Inputs!H151   <- as written in H129  fmt #,##0.0
        values: H=-, I=0.75, J=0.5, K=0.5, L=0.5, M=1, N=0.5, O=0.5, P=0.75, Q=1, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=1, AH=1, AI=1, AJ=1
[131] C="Estimated vitamin A deficiency prevalence"
[132] E="Estimated vitamin A deficiency prevalence rate among people under age 5" | F="%" | G="calc" | H="-"
    I:AJ  =IFERROR(SUMPRODUCT({I122,I125},{I128,I129}),"-")   <- as written in I132  fmt 0%
        values: I=0.2806956742, J=0.2960619357, K=0.2440352634, L=0.3668353459, M=0.2774778, N=0.2196298474, O=0.2754155093, P=0.3517126155, Q=0.3227778, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0.2644151, AH=0.2928463, AI=0.2635964, AJ=0.2343924
[134] A="External validity adjustment implied by vitamin A deficiency prevalence"
[136] C="Final vitamin A deficiency prevalence estimate"
[137] E="Vitamin A deficiency prevalence among people under age 5" | F="%" | G="feed"
    H  =IF(H132<>"-",H132,H111)   <- as written in H137  (pattern 1 of 2 in this row)  fmt 0
        values: H=-
    I:AJ  =IF(I111<>"-",I111,I132)   <- as written in I137  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2806956742, J=0.2960619357, K=0.2440352634, L=0.3668353459, M=0.2774778, N=0.2196298474, O=0.2754155093, P=0.3517126155, Q=0.3227778, R=0.2942895718, S=0.264130557, T=0.186906395, U=0.2420392562, V=0.2965551555, W=0.3201590611, X=0.2065379846, Y=0.1396627852, Z=0.1841788996, AA=0.1355922728, AB=0.1330878793, AC=0.366970032, AD=0.1255942684, AE=0.1675141661, AF=0.2733510639, AG=0.2644151, AH=0.2928463, AI=0.2635964, AJ=0.2343924
[139] C="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017"
[140] E="Vitamin A deficiency prevalence in the populations studied by trials from Imdad et al. 2017" | F="%" | G="input"
    H:AJ  =Inputs!H154   <- as written in H140  fmt 0%
        values: H=0.5891852, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[141] E="External validity adjustment based on vitamin A deficiency prevalence" | F="%" | G="calc" | H="-"
    I:AJ  =(I137/$H140)-1   <- as written in I141  fmt 0%
        values: I=-0.5235866851, J=-0.4975061566, K=-0.5858089046, L=-0.3773853351, M=-0.5290482517, N=-0.6272312213, O=-0.5325484935, P=-0.4030525283, Q=-0.4521624101, R=-0.5005143174, S=-0.5517019826, T=-0.6827714019, U=-0.5891966462, V=-0.4966690347, W=-0.4566070888, X=-0.649451506, Y=-0.7629560532, Z=-0.6874006686, AA=-0.7698647678, AB=-0.7741153728, AC=-0.3771567378, AD=-0.7868339727, AE=-0.7156850409, AF=-0.5360523926, AG=-0.5512190394, AH=-0.5029639237, AI=-0.5526085856, AJ=-0.6021753432
[143] A="Proportion of mortalities that are susceptible to prevention through VAS"
[145] C="Total mortalities among the VAS-eligible population"
[146] E="Total mortalities per year among 6-59-month-olds" | F="#" | G="supp" | H="-"
    I:AJ  ='Counterfactual mortality'!I18   <- as written in I146  fmt #,##0
        values: I=57983.4023, J=33551.65714, K=28845.16993, L=80861.24407, M=25322.36252, N=20728.38328, O=21313.16769, P=58690.86799, Q=75849.7141, R=7741.236473, S=28661.05124, T=16003.28872, U=65260.64152, V=17688.87552, W=25588.18681, X=21922.55756, Y=3754.939528, Z=7986.514442, AA=1506.621248, AB=2379.842075, AC=31322.64149, AD=1649.6976, AE=3106.059161, AF=17894.09276, AG=27006.60975, AH=47719.7717, AI=7407.886057, AJ=39499.75416
[148] C="Proportion of post-neo-natal mortalities that are among 1-5-month-olds"
[149] E="Proportion of post-neonatal mortalities that are among 1-5-month-olds" | F="$" | G="supp"
    H:AJ  ='Counterfactual mortality'!H16   <- as written in H149  fmt 0%
        values: H=0.4545454545, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[151] C="Measles mortalities per year among people under five"
[152] E="Measles mortalities per year among people under age 5" | F="#" | G="input"
    H:AJ  =Inputs!H157   <- as written in H152  fmt #,##0
        values: H=-, I=2083.452176, J=1942.618027, K=188.8174766, L=3123.420902, M=995.7713051, N=369.2190891, O=1935.712929, P=2443.818724, Q=9653.753707, R=207.2461873, S=579.1864062, T=164.2639571, U=829.3746167, V=389.2271019, W=485.0961699, X=320.4482868, Y=17.17852421, Z=68.863039, AA=12.10947664, AB=14.70428928, AC=579.2007556, AD=6.787061154, AE=9.668580475, AF=168.8162065, AG=931.9152524, AH=2382.051646, AI=48.89229568, AJ=3759.250822
[153] E="Early neonatal measles mortalities per year (babies under 7 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H158   <- as written in H153  fmt #,##0
        values: H=-, I=0, J=0, K=0, L=213.1905408, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[154] E="Late neonatal measles mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H159   <- as written in H154  fmt #,##0
        values: H=-, I=0, J=0, K=0, L=43.47452123, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0
[155] E="Post-neonatal measles mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H160   <- as written in H155  fmt #,##0
        values: H=-, I=615.9703476, J=528.3430129, K=51.67506087, L=940.0679784, M=252.3160467, N=111.3914527, O=606.3633556, P=674.5752946, Q=2535.959019, R=43.07579025, S=97.60125819, T=31.85696374, U=137.622802, V=69.54205506, W=76.43008061, X=66.91322288, Y=3.961216656, Z=15.35767337, AA=2.477968916, AB=3.96545684, AC=100.4456821, AD=1.659767365, AE=2.107528809, AF=32.08340466, AG=258.3427183, AH=624.7785238, AI=12.52153691, AJ=1053.356701
[156] E="Estimated measles mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I155*$H$149   <- as written in I156  fmt #,##0
        values: I=279.9865216, J=240.155915, K=23.48866403, L=427.3036265, M=114.6891121, N=50.6324785, O=275.6197071, P=306.6251339, Q=1152.708645, R=19.57990466, S=44.36420827, T=14.48043806, U=62.55581909, V=31.61002503, W=34.74094573, X=30.41510131, Y=1.800553025, Z=6.980760623, AA=1.126349507, AB=1.802480382, AC=45.65712823, AD=0.7544397114, AE=0.9579676405, AF=14.58336575, AG=117.4285083, AH=283.9902381, AI=5.691607686, AJ=478.7985005
[157] E="Measles mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I152-SUM(I153:I154,I156)   <- as written in I157  fmt #,##0
        values: I=1803.465654, J=1702.462112, K=165.3288126, L=2439.452213, M=881.082193, N=318.5866106, O=1660.093222, P=2137.19359, Q=8501.045062, R=187.6662826, S=534.8221979, T=149.783519, U=766.8187976, V=357.6170769, W=450.3552242, X=290.0331855, Y=15.37797118, Z=61.88227838, AA=10.98312713, AB=12.9018089, AC=533.5436274, AD=6.032621443, AE=8.710612835, AF=154.2328407, AG=814.4867441, AH=2098.061408, AI=43.20068799, AJ=3280.452322
[159] C="Diarrheal disease mortalities per year among people under five"
[160] E="Diarrheal disease mortalities per year among people under age 5" | F="#" | G="input"
    H:AJ  =Inputs!H163   <- as written in H160  fmt #,##0
        values: H=-, I=9151.731106, J=13471.72799, K=3977.855075, L=18979.54673, M=2792.805045, N=7847.490696, O=10970.43312, P=6474.097551, Q=22975.32483, R=2343.985392, S=10838.59819, T=4668.894586, U=26312.02747, V=5897.697688, W=10111.64371, X=6089.348895, Y=957.4569507, Z=2051.705485, AA=358.9317813, AB=426.4343775, AC=11416.75972, AD=331.6713724, AE=698.5771604, AF=4971.836451, AG=7087.81383, AH=25058.80896, AI=4191.828969, AJ=4492.678036
[161] E="Early neonatal diarrheal disease mortalities per year (babies under 7 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H164   <- as written in H161  fmt #,##0
        values: H=-, I=138.9292767, J=290.1973452, K=108.5208194, L=725.0958856, M=61.52402053, N=637.9846233, O=315.1634272, P=196.5409199, Q=284.0441729, R=50.35999502, S=133.5378408, T=70.47472552, U=259.4532749, V=82.08236412, W=110.1431725, X=114.2281227, Y=28.7332815, Z=52.98624723, AA=11.53787961, AB=22.73425724, AC=141.2841795, AD=17.17300355, AE=20.83510073, AF=70.61424279, AG=127.5268529, AH=584.7971654, AI=141.5992773, AJ=149.9941463
[162] E="Late neonatal diarrheal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H165   <- as written in H162  fmt #,##0
        values: H=-, I=420.1399361, J=626.5421438, K=245.0759705, L=1156.690402, M=145.2444333, N=865.1332422, O=772.3839288, P=337.493752, Q=846.965731, R=103.4326751, S=365.3474735, T=165.4257004, U=727.3964979, V=216.62302, W=310.8621079, X=257.7342737, Y=51.6407719, Z=99.31545074, AA=17.78068877, AB=26.60039011, AC=391.4521998, AD=20.56695412, AE=33.96682009, AF=182.2070996, AG=245.947013, AH=1175.762003, AI=203.8362527, AJ=257.4193881
[163] E="Post-neonatal diarrheal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H166   <- as written in H163  fmt #,##0
        values: H=-, I=4166.392215, J=6046.204418, K=1429.618315, L=10035.0135, M=1141.932824, N=3915.73998, O=5187.831972, P=2834.217454, Q=8339.273184, R=1199.554378, S=4742.818115, T=2453.804642, U=11944.06692, V=2613.800858, W=4211.531484, X=3190.1675, Y=544.9193174, Z=1185.128544, AA=190.850842, AB=248.4759716, AC=5011.235413, AD=189.1959992, AE=381.2421014, AF=2509.647553, AG=3774.418903, AH=10890.02466, AI=1665.837634, AJ=2144.982486
[164] E="Estimated diarrheal disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I163*$H$149   <- as written in I164  fmt #,##0
        values: I=1893.814643, J=2748.274735, K=649.8265068, L=4561.369773, M=519.0603745, N=1779.881809, O=2358.105442, P=1288.280661, Q=3790.57872, R=545.25199, S=2155.826416, T=1115.365746, U=5429.121327, V=1188.091299, W=1914.332493, X=1450.076136, Y=247.6905988, Z=538.6947927, AA=86.75038273, AB=112.9436235, AC=2277.834279, AD=85.99818145, AE=173.2918643, AF=1140.748888, AG=1715.644956, AH=4950.011209, AI=757.1989245, AJ=974.9920391
[165] E="Diarrheal disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I160-SUM(I161:I162,I164)   <- as written in I165  fmt #,##0
        values: I=6698.84725, J=9806.713766, K=2974.431778, L=12536.39067, M=2066.976217, N=4564.491021, O=7524.780322, P=4651.782218, Q=18053.73621, R=1644.940732, S=8183.88646, T=3317.628414, U=19896.05637, V=4410.901005, W=7776.305937, X=4267.310362, Y=629.3922985, Z=1360.708994, AA=242.8628302, AB=264.1561067, AC=8606.189062, AD=207.9332333, AE=470.4833753, AF=3578.266221, AG=4998.695008, AH=18348.23858, AI=3089.194514, AJ=3110.272463
[167] C="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under five"
[168] E="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among people under age 5" | F="#" | G="input"
    H:AJ  =Inputs!H169   <- as written in H168  fmt #,##0
        values: H=-, I=78851.1003, J=55800.17046, K=57297.85472, L=146985.756, M=38803.1646, N=47856.04109, O=42879.61451, P=94761.37082, Q=106319.1525, R=14171.81568, S=43920.55722, T=27966.72765, U=101708.0077, V=27192.3979, W=37447.9678, X=39198.77153, Y=8092.06495, Z=17028.16581, AA=3246.562606, AB=5984.806648, AC=47109.96135, AD=4113.554881, AE=6066.608993, AF=29686.59996, AG=49719.73799, AH=76345.82075, AI=13360.25023, AJ=79959.29327
[169] E="Early neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies under 7 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H170   <- as written in H169  fmt #,##0
        values: H=-, I=17929.3449, J=15658.22488, K=23250.27761, L=47864.25272, M=10088.26102, N=18877.20305, O=14513.51656, P=29206.62819, Q=21199.59032, R=5030.929427, S=11160.63, T=9094.253381, U=27197.40292, V=7073.969968, W=8902.169964, X=13035.73616, Y=3251.104423, Z=6916.122354, AA=1368.3101, AB=2809.690085, AC=11417.1731, AD=1899.627952, AE=2126.167861, AF=8648.943249, AG=18925.60143, AH=18123.89347, AI=4718.378935, AJ=31086.85527
[170] E="Late neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H171   <- as written in H170  fmt #,##0
        values: H=-, I=5905.479894, J=4182.320652, K=4753.388392, L=9506.047935, M=3198.653959, N=4696.948493, O=3458.453559, P=6125.073722, Q=6872.931093, R=977.8481346, S=3113.036548, T=2006.280263, U=7512.837031, V=1902.989132, W=2641.072807, X=2892.813771, Y=606.3793029, Z=1248.613228, AA=226.9085233, AB=423.3992357, AC=3361.557426, AD=297.0060283, AE=414.2474273, AF=2181.283881, AG=2795.793939, AH=5382.394896, AI=736.6961144, AJ=6358.738547
[171] E="Post-neonatal communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H172   <- as written in H171  fmt #,##0
        values: H=-, I=24032.13734, J=16398.31882, K=10424.87457, L=44514.11916, M=10131.7027, N=13397.36514, O=13528.25622, P=23752.01117, Q=26673.13569, R=3591.84511, S=11588.01189, T=7403.713901, U=27417.55284, V=7073.795656, W=9661.172854, X=10444.08646, Y=2125.338329, Z=4349.820707, AA=767.0200692, AB=1313.853291, AC=12232.47873, AD=939.8690807, AE=1620.889213, AF=8194.253746, AG=14268.30019, AH=24356.01256, AI=3250.455847, AJ=21122.08707
[172] E="Estimated communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I171*$H$149   <- as written in I172  fmt #,##0
        values: I=10923.69879, J=7453.781282, K=4738.57935, L=20233.69053, M=4605.319409, N=6089.711427, O=6149.207373, P=10796.36871, Q=12124.15259, R=1632.656868, S=5267.278132, T=3365.3245, U=12462.52402, V=3215.361662, W=4391.442206, X=4747.312027, Y=966.0628768, Z=1977.19123, AA=348.645486, AB=597.2060414, AC=5560.217605, AD=427.2132185, AE=736.7678241, AF=3724.660794, AG=6485.590995, AH=11070.9148, AI=1477.47993, AJ=9600.948668
[173] E="Communicable, maternal, maternal, neonatal, and nutritional disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I168-SUM(I169:I170,I172)   <- as written in I173  fmt #,##0
        values: I=44092.57672, J=28505.84365, K=24555.60937, L=69381.76482, M=20910.93021, N=18192.17812, O=18758.43702, P=48633.30019, Q=66122.4785, R=6530.38125, S=24379.61254, T=13500.86951, U=54535.24373, V=15000.07714, W=21513.28282, X=18522.90957, Y=3268.518347, Z=6886.238998, AA=1302.698497, AB=2154.511286, AC=26771.01322, AD=1489.707682, AE=2789.425881, AF=15131.71204, AG=21512.75163, AH=41768.61758, AI=6427.69525, AJ=32912.75078
[175] C="Maternal and neonatal disease mortalities per year among people under five"
[176] E="Maternal and neonatal disease mortalities per year among people under age 5" | F="#" | G="input"
    H:AJ  =Inputs!H175   <- as written in H176  fmt #,##0
        values: H=-, I=19280.88532, J=15687.77267, K=23029.54205, L=42976.46898, M=10932.30342, N=18316.72304, O=12503.65652, P=32005.72789, Q=22545.62864, R=4655.107971, S=10850.70221, T=8687.011006, U=26702.00323, V=6793.957632, W=8732.954057, X=12404.36807, Y=2992.078746, Z=6369.39095, AA=1209.444206, AB=2461.091144, AC=11161.83233, AD=1641.275026, AE=1884.805775, AF=8412.074946, AG=18188.84425, AH=17347.00226, AI=4517.930813, AJ=30954.60232
[177] E="Early neonatal maternal and neonatal disease mortalities per year (babies under 7 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H176   <- as written in H177  fmt #,##0
        values: H=-, I=15502.6788, J=13371.45288, K=20270.83575, L=39188.56776, M=8793.836189, N=15618.10382, O=10818.30135, P=26429.7996, Q=18489.44217, R=4173.886447, S=9296.383603, T=7659.016969, U=22758.93075, V=5856.248019, W=7387.643989, X=10926.59018, Y=2720.953489, Z=5761.549878, AA=1116.024653, AB=2312.090072, AC=9492.849925, AD=1541.522823, AE=1729.804881, AF=7301.674866, AG=16249.79464, AH=14735.82198, AI=4133.021645, AJ=26328.24175
[178] E="Late neonatal maternal and neonatal disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H177   <- as written in H178  fmt #,##0
        values: H=-, I=2871.548327, J=1993.632276, K=2448.882897, L=2774.750799, M=1682.633262, N=2147.990078, O=1190.442477, P=3900.950649, Q=3507.607149, R=444.6813372, S=1451.495134, T=955.3725939, U=3693.291576, V=872.0518252, W=1252.466538, X=1372.471085, Y=251.2604963, Z=564.0537355, AA=86.7536971, AB=137.7051286, AC=1562.090176, AD=92.99284229, AE=144.3570176, AF=1030.86687, AG=1368.346182, AH=2253.178095, AI=318.3604065, AJ=3460.287761
[179] E="Post-neonatal maternal and neonatal disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H178   <- as written in H179  fmt #,##0
        values: H=-, I=795.514825, J=274.2068971, K=241.1186002, L=914.4215202, M=382.6165192, N=503.5382165, O=438.4947609, P=1466.084547, Q=421.2773139, R=29.50325728, S=70.74402415, T=57.3160454, U=170.2840425, V=46.42751383, W=61.26772746, X=84.15835745, Y=17.35430674, Z=38.03641771, AA=5.609303214, AB=10.242501, AC=73.14405876, AD=6.023461456, AE=8.99197252, AF=60.96617863, AG=517.050853, AH=297.4094461, AI=54.21432658, AJ=1067.196919
[180] E="Estimated maternal and neonatal disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I179*$H$149   <- as written in I180  fmt #,##0
        values: I=361.5976477, J=124.6394987, K=109.5993637, L=415.6461455, M=173.9165996, N=228.8810075, O=199.3158004, P=666.4020668, Q=191.4896881, R=13.41057149, S=32.15637461, T=26.05274791, U=77.4018375, V=21.10341538, W=27.84896703, X=38.25379884, Y=7.888321245, Z=17.28928078, AA=2.549683279, AB=4.655682273, AC=33.24729944, AD=2.737937025, AE=4.087260236, AF=27.71189938, AG=235.023115, AH=135.1861119, AI=24.64287572, AJ=485.0895086
[181] E="Maternal and neonatal mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I176-SUM(I177:I178,I180)   <- as written in I181  fmt #,##0
        values: I=545.0605453, J=198.0480153, K=200.2240393, L=597.5042755, M=281.9173694, N=321.7481345, O=295.5968926, P=1008.575574, Q=357.0896329, R=23.12961531, S=70.66709839, T=46.56869519, U=172.3790665, V=44.55437242, W=64.99456297, X=67.05300616, Y=11.97643945, Z=26.49805572, AA=4.116172621, AB=6.640261127, AC=73.64492956, AD=4.021423685, AE=6.556616164, AF=51.82131062, AG=335.680313, AH=222.8160731, AI=41.90588578, AJ=680.9833004
[183] C="Nutritional deficiency mortalities per year among people under five"
[184] E="Nutritional deficiency mortalities per year among people under age 5" | F="#" | G="input"
    H:AJ  =Inputs!H181   <- as written in H184  fmt #,##0
        values: H=-, I=3240.766172, J=511.8589187, K=405.2707627, L=3209.696883, M=1366.196343, N=2228.863407, O=2713.235172, P=12360.99778, Q=2170.903038, R=84.0183422, S=283.4612247, T=167.9798931, U=342.4262389, V=227.8693983, W=296.5496381, X=273.6193869, Y=44.20051437, Z=87.80935572, AA=14.90612651, AB=14.88482043, AC=346.5626622, AD=12.07559408, AE=27.24434138, AF=217.9004706, AG=1856.458748, AH=1797.586184, AI=94.18087009, AJ=2544.791322
[185] E="Early neonatal nutritional deficiency mortalities per year (babies under 7 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H182   <- as written in H185  fmt #,##0
        values: H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0, AH=0, AI=0, AJ=0
[186] E="Late neonatal nutritional deficiency mortalities per year (babies between 7 and 27 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H183   <- as written in H186  fmt #,##0
        values: H=-, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=0, AH=0, AI=0, AJ=0
[187] E="Post-neonatal nutritional deficiency mortalities per year (babies between 28 and 364 days old)" | F="#" | G="input"
    H:AJ  =Inputs!H184   <- as written in H187  fmt #,##0
        values: H=-, I=1314.619861, J=227.6493195, K=142.2047, L=1750.771129, M=474.3186015, N=1018.345263, O=1197.536301, P=3615.922396, Q=666.9676364, R=44.76249135, S=110.2005594, T=86.98691166, U=145.6032295, V=93.88567595, W=106.2661656, X=144.1114765, Y=28.70016176, Z=56.01502102, AA=8.749991978, AB=9.711264527, AC=134.390905, AD=8.016956106, AE=16.93959217, AF=108.4879973, AG=905.6977597, AH=756.7462721, AI=35.94181968, AJ=1087.170306
[188] E="Estimated nutritional deficiency mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I187*$H$149   <- as written in I188  fmt #,##0
        values: I=597.5544823, J=103.4769634, K=64.6385, L=795.8050586, M=215.5993643, N=462.8842105, O=544.3346823, P=1643.601089, Q=303.1671075, R=20.34658698, S=50.09116336, T=39.5395053, U=66.18328614, V=42.67530725, W=48.30280255, X=65.50521659, Y=13.04552807, Z=25.46137319, AA=3.977269081, AB=4.414211149, AC=61.086775, AD=3.644070957, AE=7.699814623, AF=49.31272605, AG=411.6807999, AH=343.9755782, AI=16.33719076, AJ=494.1683209
[189] E="Nutritional deficiency mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I184-SUM(I185:I186,I188)   <- as written in I189  fmt #,##0
        values: I=2643.21169, J=408.3819553, K=340.6322627, L=2413.891824, M=1150.596979, N=1765.979197, O=2168.90049, P=10717.39669, Q=1867.735931, R=63.67175522, S=233.3700613, T=128.4403878, U=276.2429528, V=185.1940911, W=248.2468356, X=208.1141703, Y=31.1549863, Z=62.34798253, AA=10.92885743, AB=10.47060928, AC=285.4758872, AD=8.431523123, AE=19.54452676, AF=168.5877446, AG=1444.777948, AH=1453.610606, AI=77.84367933, AJ=2050.623001
[191] C="Infectious disease mortalities per year among people under five"
[192] E="Infectious disease mortalities per year among people under age 5" | F="#" | G="calc" | H="-"
    I:AJ  =I168-SUM(I176,I184)   <- as written in I192  fmt #,##0
        values: I=56329.44881, J=39600.53887, K=33863.04191, L=100799.5901, M=26504.66484, N=27310.45464, O=27662.72282, P=50394.64515, Q=81602.62082, R=9432.689367, S=32786.39379, T=19111.73675, U=74663.57823, V=20170.57087, W=28418.4641, X=26520.78407, Y=5055.78569, Z=10570.9655, AA=2022.212273, AB=3508.830684, AC=35601.56636, AD=2460.204261, AE=4154.558877, AF=21056.62454, AG=29674.43499, AH=57201.23231, AI=8748.138547, AJ=46459.89963
[193] E="Early neonatal infectious disease mortalities per year (babies under 7 days old)" | F="#" | G="calc" | H="-"
    I:AJ  =I169-SUM(I177,I185)   <- as written in I193  fmt #,##0
        values: I=2426.6661, J=2286.772, K=2979.44186, L=8675.68496, M=1294.424831, N=3259.09923, O=3695.21521, P=2776.82859, Q=2710.14815, R=857.04298, S=1864.246397, T=1435.236412, U=4438.47217, V=1217.721949, W=1514.525975, X=2109.14598, Y=530.150934, Z=1154.572476, AA=252.285447, AB=497.600013, AC=1924.323175, AD=358.105129, AE=396.36298, AF=1347.268383, AG=2675.80679, AH=3388.07149, AI=585.35729, AJ=4758.61352
[194] E="Late neonatal infectious disease mortalities per year (babies between 7 and 27 days old)" | F="#" | G="calc" | H="-"
    I:AJ  =I170-SUM(I178,I186)   <- as written in I194  fmt #,##0
        values: I=3033.931567, J=2188.688376, K=2304.505495, L=6731.297136, M=1516.020697, N=2548.958415, O=2268.011082, P=2224.123073, Q=3365.323944, R=533.1667974, S=1661.541414, T=1050.907669, U=3819.545455, V=1030.937307, W=1388.606269, X=1520.342686, Y=355.1188066, Z=684.5594925, AA=140.1548262, AB=285.6941071, AC=1799.46725, AD=204.013186, AE=269.8904097, AF=1150.417011, AG=1427.447757, AH=3129.216801, AI=418.3357079, AJ=2898.450786
[195] E="Post-neonatal infectious disease mortalities per year (babies between 28 and 364 days old)" | F="#" | G="calc" | H="-"
    I:AJ  =I171-SUM(I179,I187)   <- as written in I195  fmt #,##0
        values: I=21922.00265, J=15896.4626, K=10041.55127, L=41848.92651, M=9274.767579, N=11875.48166, O=11892.22516, P=18670.00423, Q=25584.89074, R=3517.579361, S=11407.06731, T=7259.410944, U=27101.66557, V=6933.482466, W=9493.638961, X=10215.81663, Y=2079.283861, Z=4255.769268, AA=752.660774, AB=1293.899525, AC=12024.94377, AD=925.8286631, AE=1594.957648, AF=8024.79957, AG=12845.55158, AH=23301.85684, AI=3160.299701, AJ=18967.71985
[196] E="Estimated infectious disease mortalities per year among 1-5-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I195*$H$149   <- as written in I196  fmt #,##0
        values: I=9964.546661, J=7225.66482, K=4564.341486, L=19022.23932, M=4215.803445, N=5397.946209, O=5405.55689, P=8486.365558, Q=11629.49579, R=1598.89971, S=5185.030594, T=3299.732247, U=12318.93889, V=3151.582939, W=4315.290437, X=4643.553012, Y=945.1290275, Z=1934.440576, AA=342.1185336, AB=588.1361479, AC=5465.88353, AD=420.8312105, AE=724.9807492, AF=3647.636168, AG=5838.887081, AH=10591.75311, AI=1436.499864, AJ=8621.690839
[197] E="Infectious disease mortalities per year among 6-59-month-olds" | F="#" | G="calc" | H="-"
    I:AJ  =I192-SUM(I193:I194,I196)   <- as written in I197  fmt #,##0
        values: I=40904.30448, J=27899.41368, K=24014.75307, L=66370.36872, M=19478.41586, N=16104.45079, O=16293.93964, P=36907.32793, Q=63897.65294, R=6443.57988, S=24075.57538, T=13325.86042, U=54086.62171, V=14770.32867, W=21200.04142, X=18247.7424, Y=3225.386922, Z=6797.392959, AA=1287.653467, AB=2137.400416, AC=26411.8924, AD=1477.254735, AE=2763.324738, AF=14911.30298, AG=19732.29336, AH=40092.19091, AI=6307.945685, AJ=30181.14448
[199] C="Proportion of mortalities that are susceptible to prevention through VAS under different assumptions"
[200] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease" | F="%" | G="calc" | H="-"
    I:AJ  =SUM(I157,I165)/I146   <- as written in I200  fmt 0%
        values: I=0.1466335635, J=0.3430285374, K=0.1088487466, L=0.1852042107, M=0.1164211438, N=0.2355744569, O=0.4309483075, P=0.1156734606, Q=0.3500973152, R=0.2367331138, S=0.3042005886, T=0.2166687106, U=0.3166207792, V=0.269577231, W=0.3215023097, X=0.2078837533, Y=0.1717125575, Z=0.1781241721, AA=0.1684869091, AB=0.1164186139, AC=0.2917931648, AD=0.1297000461, AE=0.1542771606, AF=0.2085883376, AG=0.2152503334, AH=0.4284660061, AI=0.422846029, AJ=0.1617915078
[201] E="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease" | F="%" | G="calc" | H="-"
    I:AJ  =I197/I146   <- as written in I201  fmt 0%
        values: I=0.7054485053, J=0.8315360865, K=0.8325398368, L=0.8207933168, M=0.769217953, N=0.7769274899, O=0.7645010761, P=0.6288427688, Q=0.8424244402, R=0.8323708883, S=0.8400101999, T=0.8326951199, U=0.8287785786, V=0.8350066491, W=0.8285089357, X=0.8323728812, Y=0.8589717351, Z=0.8511088296, AA=0.8546630205, AB=0.8981269967, AC=0.8432204676, AD=0.8954700157, AE=0.889656183, AF=0.833308689, AG=0.7306468138, AH=0.8401589001, AI=0.8515176444, AJ=0.7640843627
[203] A="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[205] C="Proportion of mortalities that are susceptible to prevention through VAS for populations studied by trials from Imdad et al. 2017"
[206] E="Proportion of mortalities among 6-59-month-olds attributed to measles or diarrheal disease for the populations studied by trials from Imdad et al. 2017" | F="%" | G="input"
    H:AJ  =Inputs!H187   <- as written in H206  fmt 0%
        values: H=0.3367407, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[207] E="Proportion of mortalities among 6-59-month-olds attributed to any infectious disease for the populations studied by trials from Imdad et al. 2017" | F="%" | G="input"
    H:AJ  =Inputs!H188   <- as written in H207  fmt 0%
        values: H=0.7512944, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[209] C="External validity adjustment implied by the proportion of mortalities that are susceptible to prevention through VAS"
[210] E="External validity adjustment based on the proportion of mortalities attributed to measles or diarrheal disease" | F="%" | G="calc" | H="-"
    I:AJ  =(I200/$H206)-1   <- as written in I210  fmt 0%
        values: I=-0.5645505176, J=0.01867263864, K=-0.6767579727, L=-0.4500094266, M=-0.6542706485, N=-0.3004277271, O=0.2797630565, P=-0.6564910014, Q=0.03966439233, R=-0.2969869287, S=-0.09663254653, T=-0.3565710632, U=-0.05974900214, V=-0.199451593, W=-0.0452525944, X=-0.3826592587, Y=-0.4900748335, Z=-0.4710346208, AA=-0.4996538608, AB=-0.6542781616, AC=-0.1334781784, AD=-0.614837036, AE=-0.5418517553, AF=-0.3805668944, AG=-0.3607831385, AH=0.272391505, AI=0.2557021738, AJ=-0.5195368192
[211] E="External validity adjustment based on the proportion of mortalities attributed to any infectious disease" | F="%" | G="calc" | H="-"
    I:AJ  =(I201/$H207)-1   <- as written in I211  fmt 0%
        values: I=-0.06102254289, J=0.1068045848, K=0.1081406128, L=0.09250557013, M=0.02385689682, N=0.03411856915, O=0.0175785632, P=-0.1629875469, Q=0.1212973771, R=0.1079157363, S=0.1180839361, T=0.1083473002, U=0.1031342421, V=0.1114240291, W=0.1027753378, X=0.1079183888, Y=0.1433224248, Z=0.1328566133, AA=0.1375873699, AB=0.1954394931, AC=0.1223569184, AD=0.1919029554, AE=0.1841645339, AF=0.1091639829, AG=-0.02748268346, AH=0.1182818614, AI=0.1334007606, AJ=0.01702390263
[212] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to measles and diarrheal disease" | F="%" | G="input"
    H:AJ  =Inputs!H191   <- as written in H212  fmt 0%
        values: H=0.8, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[213] E="Weight placed on the assumption that VAS-susceptible mortalities are best approximated by mortalities attributed to any infectious disease" | F="%" | G="input"
    H:AJ  =Inputs!H192   <- as written in H213  fmt 0%
        values: H=0.2, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[214] E="External validity adjustment based on the proportion of mortalities that are susceptible to prevention through VAS" | F="%" | G="calc" | H="-"
    I:AJ  =SUMPRODUCT(I210:I211,$H212:$H213)   <- as written in I214  fmt 0%
        values: I=-0.4638449226, J=0.03629902787, K=-0.5197782556, L=-0.3415064272, M=-0.5186451394, N=-0.2335184679, O=0.2273261578, P=-0.5577903105, Q=0.05599098929, R=-0.2160063957, S=-0.05368925, T=-0.2635873905, U=-0.02717235328, V=-0.1372764686, W=-0.01564700796, X=-0.2845437292, Y=-0.3633953818, Z=-0.350256374, AA=-0.3722056147, AB=-0.4843346307, AC=-0.08231115901, AD=-0.4534890377, AE=-0.3966484974, AF=-0.282620719, AG=-0.2941230475, AH=0.2415695763, AI=0.2312418912, AJ=-0.4122246748
[216] A="Final external validity adjustment"
[218] C="External validity adjustments attributed to different proxies"
[219] E="External validity adjustment based on vitamin A deficiency prevalence" | F="%" | G="feed"
    H:AJ  =H141   <- as written in H219
        values: H=-, I=-0.5235866851, J=-0.4975061566, K=-0.5858089046, L=-0.3773853351, M=-0.5290482517, N=-0.6272312213, O=-0.5325484935, P=-0.4030525283, Q=-0.4521624101, R=-0.5005143174, S=-0.5517019826, T=-0.6827714019, U=-0.5891966462, V=-0.4966690347, W=-0.4566070888, X=-0.649451506, Y=-0.7629560532, Z=-0.6874006686, AA=-0.7698647678, AB=-0.7741153728, AC=-0.3771567378, AD=-0.7868339727, AE=-0.7156850409, AF=-0.5360523926, AG=-0.5512190394, AH=-0.5029639237, AI=-0.5526085856, AJ=-0.6021753432
[220] E="External validity adjustment based on the proportion of mortalities that are susceptible to prevention through VAS" | F="%" | G="feed"
    H:AJ  =H214   <- as written in H220  fmt #,##0.0
        values: H=-, I=-0.4638449226, J=0.03629902787, K=-0.5197782556, L=-0.3415064272, M=-0.5186451394, N=-0.2335184679, O=0.2273261578, P=-0.5577903105, Q=0.05599098929, R=-0.2160063957, S=-0.05368925, T=-0.2635873905, U=-0.02717235328, V=-0.1372764686, W=-0.01564700796, X=-0.2845437292, Y=-0.3633953818, Z=-0.350256374, AA=-0.3722056147, AB=-0.4843346307, AC=-0.08231115901, AD=-0.4534890377, AE=-0.3966484974, AF=-0.282620719, AG=-0.2941230475, AH=0.2415695763, AI=0.2312418912, AJ=-0.4122246748
[221]
    M  =((1+M219)*((1+M220)*(1+H223)-H223))-1   <- as written in M221  fmt 0%
        values: M=-0.7122408781
[222] C="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality"
[223] E="Adjustment for non-independence of changes in rates of vitamin A deficiency and child mortality" | F="%" | G="input"
    H:AJ  =Inputs!H195   <- as written in H223  fmt 0%
        values: H=-0.25, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-
[224] E="External validity adjustment to account for the proportion of mortalities that are susceptible to prevention through VAS, adjusted for non-independence of proxies" | F="%" | G="calc" | H="-"
    I:AJ  =IF(I220<0,I220*(1+$H223),I220)   <- as written in I224  fmt 0%
        values: I=-0.347883692, J=0.03629902787, K=-0.3898336917, L=-0.2561298204, M=-0.3889838546, N=-0.1751388509, O=0.2273261578, P=-0.4183427329, Q=0.05599098929, R=-0.1620047968, S=-0.0402669375, T=-0.1976905429, U=-0.02037926496, V=-0.1029573514, W=-0.01173525597, X=-0.2134077969, Y=-0.2725465364, Z=-0.2626922805, AA=-0.279154211, AB=-0.363250973, AC=-0.06173336926, AD=-0.3401167783, AE=-0.2974863731, AF=-0.2119655392, AG=-0.2205922856, AH=0.2415695763, AI=0.2312418912, AJ=-0.3091685061
[226] C="Final external validity adjustment"
[227] E="External validity adjustment" | F="%" | G="calc" | H="-"
    I:AJ  =(1+I219)*(1+I224)-1   <- as written in I227  fmt 0%
        values: I=-0.689323108, J=-0.4792661185, K=-0.7472745484, L=-0.5368555174, M=-0.7122408781, N=-0.6925175169, O=-0.4262845386, P=-0.652781165, Q=-0.4214884414, R=-0.5814333939, S=-0.5697535709, T=-0.7454844957, U=-0.5975685166, V=-0.5484906578, W=-0.4629839437, X=-0.7242612878, Y=-0.8275615599, Z=-0.7695180999, AA=-0.834107987, AB=-0.8561681834, AC=-0.4156069509, AD=-0.8593353151, AE=-0.8002648669, AF=-0.6343932974, AG=-0.6502166573, AH=-0.3828951294, AI=-0.4491529488, AJ=-0.725170198
```
