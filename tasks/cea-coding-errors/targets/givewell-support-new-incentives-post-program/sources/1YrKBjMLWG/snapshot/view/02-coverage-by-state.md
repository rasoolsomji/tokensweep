# Coverage by State

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] H="Coverage data by Cohort" | I="Weighted 3/15" | T="Aggregated Coverage for State by Total Population of Cohort LGAs Survey count is also averaged, along with the Vaccine numbers" | AE="Aggregated Coverage for State by Population Selected for Survey"
[2] A="State" | B="Cohort" | C="Total Population of Cohort LGAs" | D="Population Selected for Survey" | E="Survey" | F="Start Date" | G="End Date" [note] | I="Surveys" [note] | J="BCG" | K="PENTA1" | L="PENTA2" | M="PENTA3" | N="MEASLES" | O="Vitamin A" | P="% Surveys with Scar Reports" [note] | Q="BCG Scar Presence" | R="Incentive Awareness" | T="Surveys" | U="BCG" | V="PENTA1" | W="PENTA2" | X="PENTA3" | Y="MEASLES" | Z="Vitamin A" | AA="% Surveys with Scar Reports" [note] | AB="BCG Scar Presence" | AC="Incentive Awareness" | AE="Surveys" | AF="BCG" | AG="PENTA1" | AH="PENTA2" | AI="PENTA3" | AJ="MEASLES" | AK="Vitamin A" | AL="% Surveys with Scar Reports" [note] | AM="BCG Scar Presence" | AN="Incentive Awareness"
[3] A="Adamawa" | E="Baseline"
    B  entered values: B=18
    C:D  entered values: C=1322205.819, D=1322205.819  fmt 0
    F  =_xlfn.XLOOKUP(B3&E3, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F3  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44910
    G  entered values: G=45114  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B3&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I3  (pattern 2 of 4 in this row)  fmt #
        values: I=424
    J:R  entered values: J=0.804892417, K=0.777996298, L=0.675839432, M=0.574635818, N=0.455430901, O=0.661667037, P=0.878959614, Q=0.779048505, R=0.116022145  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I3:I5,$C3:$C5)   <- Google-only formula recovered from the export wrapper, as in T3; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=545.3272356, U=0.8902492296, V=0.8611205942, W=0.7903911572, X=0.6962143629, Y=0.5883752184, Z=0.7604558475, AA=0.8732596048, AB=0.8398275326, AC=0.08617064426
    AE:AN  =AVERAGE.WEIGHTED(I3:I5,$D3:$D5)   <- Google-only formula recovered from the export wrapper, as in AE3; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=545.3199489, AF=0.8902454083, AG=0.8611177428, AH=0.7903871894, AI=0.6962094767, AJ=0.5883705211, AK=0.7604516611, AL=0.8732608364, AM=0.8398243023, AN=0.08617129917
    H,S,AD  EMPTY (no value, no formula)
[4] A="Adamawa" | E="Baseline"
    B  entered values: B=23
    C:D  entered values: C=1761649.132, D=1761204.64  fmt 0
    F  =_xlfn.XLOOKUP(B4&E4, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F4  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45064
    G  entered values: G=45231  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B4&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I4  (pattern 2 of 2 in this row)  fmt #
        values: I=614
    J:R  entered values: J=0.926263073, K=0.887992894, L=0.827784933, M=0.742264009, N=0.632644228, O=0.799910285, P=0.861652536, Q=0.870271149, R=0.079998495  fmt 0.00%
    H  EMPTY (no value, no formula)
[5] A="Adamawa" | E="Baseline"
    B  entered values: B=29
    C:D  entered values: C=1105668.76, D=1105668.76  fmt 0
    F  =_xlfn.XLOOKUP(B5&E5, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F5  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45211
    G  entered values: G=45274  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B5&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I5  (pattern 2 of 2 in this row)  fmt #
        values: I=581
    J:R  entered values: J=0.934942107, K=0.917708848, L=0.867797925, M=0.768232804, N=0.676822402, O=0.815729422, P=0.884936698, Q=0.864004225, R=0.060306961  fmt 0.00%
    H  EMPTY (no value, no formula)
[6] A="Bauchi" | E="Baseline"
    B  entered values: B=8
    C:D  entered values: C=2434220.298, D=2367749.881  fmt 0
    F  =_xlfn.XLOOKUP(B6&E6, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F6  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44687
    G  entered values: G=44746  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B6&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I6  (pattern 2 of 4 in this row)  fmt #
        values: I=418
    J:R  entered values: J=0.406514883, K=0.316673933, L=0.272118923, M=0.202906114, N=0.201260467, O=0.412528161, P=0.77139042, Q=0.325189007, R=0.165627831  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I6:I8,$C6:$C8)   <- Google-only formula recovered from the export wrapper, as in T6; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=382.224509, U=0.5520788102, V=0.4930724952, W=0.4471307279, X=0.3540432096, Y=0.3525504815, Z=0.5017669164, AA=0.790197773, AB=0.4985690557, AC=0.1398597512
    AE:AN  =AVERAGE.WEIGHTED(I6:I8,$D6:$D8)   <- Google-only formula recovered from the export wrapper, as in AE6; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=381.8850064, AF=0.552833795, AG=0.4938581848, AH=0.4479075305, AI=0.3546147066, AJ=0.353158764, AK=0.5022114852, AL=0.7903283531, AM=0.4993249717, AN=0.139700866
    H,S,AD  EMPTY (no value, no formula)
[7] A="Bauchi" | E="Baseline"
    B  entered values: B=10
    C:D  entered values: C=2500361.901, D=2448812.761  fmt 0
    F  =_xlfn.XLOOKUP(B7&E7, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F7  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44749
    G  entered values: G=44839  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B7&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I7  (pattern 2 of 2 in this row)  fmt #
        values: I=408
    J:R  entered values: J=0.596670221, K=0.577944439, L=0.531982182, M=0.451022684, N=0.440988403, O=0.533465555, P=0.788076796, Q=0.585885067, R=0.137987819  fmt 0.00%
    H  EMPTY (no value, no formula)
[8] A="Bauchi" | E="Baseline"
    B  entered values: B=13
    C:D  entered values: C=2014416.365, D=1995886.871  fmt 0
    F  =_xlfn.XLOOKUP(B8&E8, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F8  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44819
    G  entered values: G=44905  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B8&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I8  (pattern 2 of 2 in this row)  fmt #
        values: I=307
    J:R  entered values: J=0.672629857, K=0.600886545, L=0.553294453, M=0.416303031, N=0.425597155, O=0.570257584, P=0.815557203, Q=0.599701875, R=0.111045115  fmt 0.00%
    H  EMPTY (no value, no formula)
[9] A="Gombe" | E="Baseline"
    B  entered values: B=12
    C:D  entered values: C=2119882.01, D=2119882.01  fmt 0
    F  =_xlfn.XLOOKUP(B9&E9, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F9  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44788
    G  entered values: G=44840  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B9&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I9  (pattern 2 of 4 in this row)  fmt #
        values: I=323
    J:R  entered values: J=0.680912754, K=0.62258797, L=0.590691661, M=0.466115534, N=0.455454728, O=0.451956504, P=0.832767379, Q=0.62382147, R=0.152234765  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I9:I10,$C9:$C10)   <- Google-only formula recovered from the export wrapper, as in T9; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=305.9715682, U=0.7283714579, V=0.6763681547, W=0.6331657127, X=0.5015122401, Y=0.4885715237, Z=0.5431546021, AA=0.8133931428, AB=0.6675053067, AC=0.1391460013
    AE:AN  =AVERAGE.WEIGHTED(I9:I10,$D9:$D10)   <- Google-only formula recovered from the export wrapper, as in AE9; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=305.9715682, AF=0.7283714579, AG=0.6763681547, AH=0.6331657127, AI=0.5015122401, AJ=0.4885715237, AK=0.5431546021, AL=0.8133931428, AM=0.6675053067, AN=0.1391460013
    H,S,AD  EMPTY (no value, no formula)
[10] A="Gombe" | E="Baseline"
    B  entered values: B=15
    C:D  entered values: C=1129073.991, D=1129073.991  fmt 0
    F  =_xlfn.XLOOKUP(B10&E10, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F10  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44889
    G  entered values: G=44938  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B10&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I10  (pattern 2 of 2 in this row)  fmt #
        values: I=274
    J:R  entered values: J=0.817477091, K=0.777342623, L=0.71291246, M=0.567970985, N=0.550749645, O=0.714382714, P=0.777017232, Q=0.749523474, R=0.114571319  fmt 0.00%
    H  EMPTY (no value, no formula)
[11] A="Jigawa" | E="Baseline"
    B  entered values: B=1
    C:D  entered values: C=1149628.559, D=856978.5857  fmt 0
    F  =_xlfn.XLOOKUP(B11&E11, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F11  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44462
    G  entered values: G=44538  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B11&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I11  (pattern 2 of 4 in this row)  fmt #
        values: I=440
    J:R  entered values: J=0.514126278, K=0.450517478, L=0.420817876, M=0.306095763, N=0.284157537, O=0.544981718, P=0.850475767, Q=0.404000774, R=0.297644251  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I11:I14,$C11:$C14)   <- Google-only formula recovered from the export wrapper, as in T11; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=434.9552145, U=0.6013910908, V=0.5698160298, W=0.5107789223, X=0.3899133705, Y=0.3665002206, Z=0.5386745525, AA=0.8273628343, AB=0.4551427661, AC=0.2468588176
    AE:AN  =AVERAGE.WEIGHTED(I11:I14,$D11:$D14)   <- Google-only formula recovered from the export wrapper, as in AE11; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=434.339755, AF=0.6016839053, AG=0.5701796994, AH=0.5105380108, AI=0.3900549318, AJ=0.3678527422, AK=0.5384063164, AL=0.8264787966, AM=0.4549647715, AN=0.2457279775
    H,S,AD  EMPTY (no value, no formula)
[12] A="Jigawa" | E="Baseline"
    B  entered values: B=3
    C:D  entered values: C=955089.3014, D=767821.1338  fmt 0
    F  =_xlfn.XLOOKUP(B12&E12, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F12  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44508
    G  entered values: G=44624  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B12&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I12  (pattern 2 of 2 in this row)  fmt #
        values: I=462
    J:R  entered values: J=0.477747413, K=0.466949114, L=0.428902109, M=0.347281887, N=0.297870215, O=0.453537407, P=0.810926081, Q=0.344854142, R=0.253786061  fmt 0.00%
    H  EMPTY (no value, no formula)
[13] A="Jigawa" | E="Baseline"
    B  entered values: B=7
    C:D  entered values: C=1888111.207, D=1537220.535  fmt 0
    F  =_xlfn.XLOOKUP(B13&E13, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F13  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44602
    G  entered values: G=44680  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B13&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I13  (pattern 2 of 2 in this row)  fmt #
        values: I=408
    J:R  entered values: J=0.674473286, K=0.639348998, L=0.553213707, M=0.422900637, N=0.438924895, O=0.569659667, P=0.811294801, Q=0.506764835, R=0.211124631  fmt 0.00%
    H  EMPTY (no value, no formula)
[14] A="Jigawa" | E="Baseline"
    B  entered values: B=11
    C:D  entered values: C=873885.9219, D=635526.3601  fmt 0
    F  =_xlfn.XLOOKUP(B14&E14, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F14  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44712
    G  entered values: G=44817  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B14&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I14  (pattern 2 of 2 in this row)  fmt #
        values: I=457
    J:R  entered values: J=0.693423198, K=0.688950729, L=0.62692665, M=0.475499326, N=0.393352061, O=0.556479322, P=0.849637496, Q=0.531424545, R=0.249684813  fmt 0.00%
    H  EMPTY (no value, no formula)
[15] A="Kaduna" | E="Baseline"
    B  entered values: B=17
    C:D  entered values: C=2194458.434, D=2133554.018  fmt 0
    F  =_xlfn.XLOOKUP(B15&E15, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F15  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44867
    G  entered values: G=44950  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B15&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I15  (pattern 2 of 4 in this row)  fmt #
        values: I=355
    J:R  entered values: J=0.637738971, K=0.597299913, L=0.507020465, M=0.409361313, N=0.322980903, O=0.445943835, P=0.734299987, Q=0.579400764, R=0.106397065  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I15:I17,$C15:$C17)   <- Google-only formula recovered from the export wrapper, as in T15; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=461.1677423, U=0.7737795663, V=0.7426636294, W=0.6701563267, X=0.5767117722, Y=0.5370904137, Z=0.6320122463, AA=0.7697430412, AB=0.7404512317, AC=0.08557132714
    AE:AN  =AVERAGE.WEIGHTED(I15:I17,$D15:$D17)   <- Google-only formula recovered from the export wrapper, as in AE15; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=461.9155201, AF=0.7748314988, AG=0.7437871927, AH=0.6714160579, AI=0.5780000043, AJ=0.5387179554, AK=0.6334356773, AL=0.7700409066, AM=0.7416712831, AN=0.08541113416
    H,S,AD  EMPTY (no value, no formula)
[16] A="Kaduna" | E="Baseline"
    B  entered values: B=22
    C:D  entered values: C=1869964.459, D=1864450.958  fmt 0
    F  =_xlfn.XLOOKUP(B16&E16, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F16  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44994
    G  entered values: G=45153  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B16&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I16  (pattern 2 of 2 in this row)  fmt #
        values: I=410
    J:R  entered values: J=0.912646748, K=0.890044316, L=0.832941369, M=0.73488386, N=0.694464788, O=0.788493422, P=0.857826583, Q=0.849744247, R=0.066148602  fmt 0.00%
    H  EMPTY (no value, no formula)
[17] A="Kaduna" | E="Baseline"
    B  entered values: B=28
    C:D  entered values: C=2992404.638, D=2978462.004  fmt 0
    F  =_xlfn.XLOOKUP(B17&E17, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F17  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45020
    G  entered values: G=45227  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B17&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I17  (pattern 2 of 2 in this row)  fmt #
        values: I=571
    J:R  entered values: J=0.786765356, K=0.757166343, L=0.688065878, M=0.60059472, N=0.59576227, O=0.670678527, P=0.740691227, Q=0.790258835, R=0.082436253  fmt 0.00%
    H  EMPTY (no value, no formula)
[18] A="Kano" | E="Baseline"
    B  entered values: B=14
    C:D  entered values: C=2288479.886, D=2133357.617  fmt 0
    F  =_xlfn.XLOOKUP(B18&E18, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F18  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44840
    G  entered values: G=44889  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B18&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I18  (pattern 2 of 4 in this row)  fmt #
        values: I=347
    J:R  entered values: J=0.593106567, K=0.550353329, L=0.485859348, M=0.346369627, N=0.273360202, O=0.438959398, P=0.855231921, Q=0.493294681, R=0.158905127  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I18:I23,$C18:$C23)   <- Google-only formula recovered from the export wrapper, as in T18; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=423.1057976, U=0.6135525291, V=0.5631185801, W=0.4859655932, X=0.36887057, Y=0.3269908271, Z=0.4651454169, AA=0.8649492278, AB=0.5357274886, AC=0.1594476355
    AE:AN  =AVERAGE.WEIGHTED(I18:I23,$D18:$D23)   <- Google-only formula recovered from the export wrapper, as in AE18; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=424.0859027, AF=0.6163846407, AG=0.5656370986, AH=0.4877747934, AI=0.3704158364, AJ=0.3289359738, AK=0.466947446, AL=0.8650681553, AM=0.5389265199, AN=0.1590158933
    H,S,AD  EMPTY (no value, no formula)
[19] A="Kano" | E="Baseline"
    B  entered values: B=16
    C:D  entered values: C=3583480.406, D=3399478.316  fmt 0
    F  =_xlfn.XLOOKUP(B19&E19, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F19  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44866
    G  entered values: G=44910  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B19&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I19  (pattern 2 of 2 in this row)  fmt #
        values: I=341
    J:R  entered values: J=0.603285494, K=0.571324321, L=0.514210926, M=0.369829938, N=0.359646921, O=0.429509988, P=0.916717669, Q=0.511686558, R=0.275416738  fmt 0.00%
    H  EMPTY (no value, no formula)
[20] A="Kano" | E="Baseline"
    B  entered values: B=19
    C:D  entered values: C=1924705.009, D=1862872.19  fmt 0
    F  =_xlfn.XLOOKUP(B20&E20, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F20  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44918
    G  entered values: G=44965  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B20&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I20  (pattern 2 of 2 in this row)  fmt #
        values: I=348
    J:R  entered values: J=0.531364652, K=0.487561231, L=0.454231402, M=0.376182337, N=0.221421036, O=0.443373343, P=0.839187746, Q=0.470462048, R=0.119612364  fmt 0.00%
    H  EMPTY (no value, no formula)
[21] A="Kano" | E="Baseline"
    B  entered values: B=26
    C:D  entered values: C=4538190.18, D=4525110.288  fmt 0
    F  =_xlfn.XLOOKUP(B21&E21, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F21  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44993
    G  entered values: G=45086  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B21&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I21  (pattern 2 of 2 in this row)  fmt #
        values: I=495
    J:R  entered values: J=0.791889688, K=0.724786125, L=0.599547301, M=0.460497957, N=0.449460548, O=0.588896353, P=0.863154653, Q=0.729078577, R=0.129932342  fmt 0.00%
    H  EMPTY (no value, no formula)
[22] A="Kano" | E="Baseline"
    B  entered values: B=30
    C:D  entered values: C=2246543.539, D=2200610.627  fmt 0
    F  =_xlfn.XLOOKUP(B22&E22, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F22  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45086
    G  entered values: G=45171  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B22&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I22  (pattern 2 of 2 in this row)  fmt #
        values: I=505
    J:R  entered values: J=0.470277378, K=0.408655659, L=0.335271691, M=0.263773101, N=0.243083492, O=0.364754776, P=0.845997419, Q=0.395931613, R=0.104356853  fmt 0.00%
    H  EMPTY (no value, no formula)
[23] A="Kano" | E="Baseline"
    B  entered values: B=31
    C:D  entered values: C=1209731.064, D=1068763.217  fmt 0
    F  =_xlfn.XLOOKUP(B23&E23, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F23  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45147
    G  entered values: G=45216  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B23&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I23  (pattern 2 of 2 in this row)  fmt #
        values: I=508
    J:R  entered values: J=0.410462128, K=0.363539618, L=0.306744372, M=0.248402155, N=0.196062087, O=0.37707338, P=0.812896423, Q=0.325322923, R=0.093358167  fmt 0.00%
    H  EMPTY (no value, no formula)
[24] A="Katsina" | E="Baseline"
    B  entered values: B=2
    C:D  entered values: C=1341222.111, D=839659.7927  fmt 0
    F  =_xlfn.XLOOKUP(B24&E24, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F24  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44463
    G  entered values: G=44598  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B24&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I24  (pattern 2 of 4 in this row)  fmt #
        values: I=382
    J:R  entered values: J=0.476291889, K=0.409722183, L=0.391230238, M=0.300251775, N=0.266691117, O=0.320194881, P=0.798011688, Q=0.354776926, R=0.169469066  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I24:I25,$C24:$C25)   <- Google-only formula recovered from the export wrapper, as in T24; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=395.7137235, U=0.4236314444, V=0.3916155852, W=0.3739699177, X=0.2962840029, Y=0.2629315735, Z=0.359111155, AA=0.7876707852, AB=0.3468708056, AC=0.1555224745
    AE:AN  =AVERAGE.WEIGHTED(I24:I25,$D24:$D25)   <- Google-only formula recovered from the export wrapper, as in AE24; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=392.1619711, AF=0.4372701081, AG=0.3963050594, AH=0.3784402124, AI=0.2973116264, AJ=0.2639052673, AK=0.3490321293, AL=0.7903490021, AM=0.348918432, AN=0.159134538
    H,S,AD  EMPTY (no value, no formula)
[25] A="Katsina" | E="Baseline"
    B  entered values: B=5
    C:D  entered values: C=1497048.289, D=538741.1889  fmt 0
    F  =_xlfn.XLOOKUP(B25&E25, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F25  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44602
    G  entered values: G=44707  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B25&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I25  (pattern 2 of 2 in this row)  fmt #
        values: I=408
    J:R  entered values: J=0.37645237, K=0.375393684, L=0.358506206, M=0.292729232, N=0.259563357, O=0.393976675, P=0.778406256, Q=0.339787625, R=0.143027569  fmt 0.00%
    H  EMPTY (no value, no formula)
[26] A="Kebbi" | E="Baseline"
    B  entered values: B=20
    C:D  entered values: C=991975.8425, D=991975.8425  fmt 0
    F  =_xlfn.XLOOKUP(B26&E26, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F26  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44924
    G  entered values: G=44970  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B26&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I26  (pattern 2 of 4 in this row)  fmt #
        values: I=331
    J:R  entered values: J=0.28114904, K=0.25978728, L=0.209176963, M=0.144469362, N=0.125876673, O=0.434036195, P=0.822026769, Q=0.268082722, R=0.092685775  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I26:I28,$C26:$C28)   <- Google-only formula recovered from the export wrapper, as in T26; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=416.5207348, U=0.4004461079, V=0.337879452, W=0.2427631617, X=0.1543315076, Y=0.2325640672, Z=0.4625396607, AA=0.6752937577, AB=0.3684478448, AC=0.09224938674
    AE:AN  =AVERAGE.WEIGHTED(I26:I28,$D26:$D28)   <- Google-only formula recovered from the export wrapper, as in AE26; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=415.8214115, AF=0.400168251, AG=0.3376051285, AH=0.2424956664, AI=0.1541464001, AJ=0.232395361, AK=0.4626092781, AL=0.6752961159, AM=0.3686604366, AN=0.09192617035
    H,S,AD  EMPTY (no value, no formula)
[27] A="Kebbi" | E="Baseline"
    B  entered values: B=24
    C:D  entered values: C=2521439.396, D=2516020.639  fmt 0
    F  =_xlfn.XLOOKUP(B27&E27, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F27  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45099
    G  entered values: G=45209  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B27&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P,,,-1)   <- as written in I27  (pattern 2 of 2 in this row)  fmt #
        values: I=423
    J:R  entered values: J=0.438237878, K=0.358808311, L=0.245602293, M=0.150773375, N=0.269649361, O=0.477174515, P=0.614822589, Q=0.418638263, R=0.078748206  fmt 0.00%
    H  EMPTY (no value, no formula)
[28] A="Kebbi" | E="Baseline"
    B  entered values: B=25
    C:D  entered values: C=1079052.009, D=1029616.2  fmt 0
    F  =_xlfn.XLOOKUP(B28&E28, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F28  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44996
    G  entered values: G=45114  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B28&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I28  (pattern 2 of 2 in this row)  fmt #
        values: I=480
    J:R  entered values: J=0.421807591, K=0.360765002, L=0.267004811, M=0.171712158, N=0.243984274, O=0.454545469, P=0.681705668, Q=0.343432998, R=0.123396655  fmt 0.00%
    H  EMPTY (no value, no formula)
[29] A="Kebbi" | E="Control"
    B  entered values: B=24
    F  =_xlfn.XLOOKUP(B29&E29, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F29  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44825
    G  entered values: G=44936  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B27&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P,,,1)   <- as written in I29  (pattern 2 of 2 in this row)  fmt #
        values: I=387
    J:R  entered values: J=0.400520013, K=0.326365866, L=0.310807054, M=0.211616421, N=0.214543762, O=0.439120302, P=0.825359147, Q=0.313302418, R=0.051827768  fmt 0.00%
    C:D,H  EMPTY (no value, no formula)
[30] A="Niger" | E="Baseline"
    B:D  entered values: B=32, C=1320452, D=1320452
    F  =_xlfn.XLOOKUP(B30&E30, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F30  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45314
    G  entered values: G=45355  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B30&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P,,,1)   <- as written in I30  (pattern 2 of 4 in this row)  fmt #
        values: I=398
    J:R  entered values: J=0.5692570731, K=0.465920996, L=0.3938306644, M=0.3278211824, N=0.3135258545, O=0.5532593108, P=0.7717331944, Q=0.4519765434, R=0.1661923288  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I30:I32,$C30:$C32)   <- Google-only formula recovered from the export wrapper, as in T30; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=428.3357293, U=0.6645086589, V=0.6285427226, W=0.5276395686, X=0.3906072319, Y=0.3552884978, Z=0.5429772795, AA=0.8272152355, AB=0.5672045447, AC=0.1834399673
    AE:AN  =AVERAGE.WEIGHTED(I30:I32,$D30:$D32)   <- Google-only formula recovered from the export wrapper, as in AE30; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=428.3357293, AF=0.6645086589, AG=0.6285427226, AH=0.5276395686, AI=0.3906072319, AJ=0.3552884978, AK=0.5429772795, AL=0.8272152355, AM=0.5672045447, AN=0.1834399673
    H,S,AD  EMPTY (no value, no formula)
[31] A="Niger" | E="Baseline"
    B  entered values: B=34
    C:D  entered values: C=1456497, D=1456497  fmt 0
    F  entered values: F=45358  fmt yyyy-mm-dd
    G  entered values: G=45442  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B31&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P,,,1)   <- as written in I31  fmt #
        values: I=449
    J:R  entered values: J=0.7582340827, K=0.7510011742, L=0.6534978559, M=0.4955038154, N=0.4465861058, O=0.5725375443, P=0.8204429451, Q=0.710078346, R=0.1724476585  fmt 0.00%
    H  EMPTY (no value, no formula)
[32] A="Niger" | E="Baseline"
    B  entered values: B=36
    C:D  entered values: C=1494451, D=1494451  fmt 0
    F  entered values: F=45419  fmt yyyy-mm-dd
    G  entered values: G=45504  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B32&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P,,,1)   <- as written in I32  fmt #
        values: I=435
    J:R  entered values: J=0.657324983, K=0.6528819729, L=0.5232071834, M=0.3438505336, N=0.3032097569, O=0.5050828515, P=0.882837797, Q=0.5297712543, R=0.2093926037  fmt 0.00%
    H  EMPTY (no value, no formula)
[33] A="Sokoto" | E="Baseline"
    B  entered values: B=4
    C:D  entered values: C=1943201.371, D=1943201.371  fmt 0
    F  =_xlfn.XLOOKUP(B33&E33, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F33  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44551
    G  entered values: G=44665  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B33&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I33  (pattern 2 of 4 in this row)  fmt #
        values: I=407
    J:R  entered values: J=0.46922355, K=0.371843254, L=0.361849444, M=0.254576454, N=0.23507552, O=0.404468112, P=0.661840951, Q=0.483022045, R=0.200543952  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I33:I35,$C33:$C35)   <- Google-only formula recovered from the export wrapper, as in T33; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=395.6247035, U=0.3337016733, V=0.2568369502, W=0.2458538876, X=0.1770531963, Y=0.1897209986, Z=0.3525006608, AA=0.6334883811, AB=0.3264826493, AC=0.1328321241
    AE:AN  =AVERAGE.WEIGHTED(I33:I35,$D33:$D35)   <- Google-only formula recovered from the export wrapper, as in AE33; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=395.5366684, AF=0.3339089527, AG=0.2569572768, AH=0.2459753903, AI=0.1771059151, AJ=0.1897615629, AK=0.3524196534, AL=0.6334458813, AM=0.3268022477, AN=0.1329588529
    H,S,AD  EMPTY (no value, no formula)
[34] A="Sokoto" | E="Baseline"
    B  entered values: B=6
    C:D  entered values: C=1418158.692, D=1418158.692  fmt 0
    F  =_xlfn.XLOOKUP(B34&E34, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F34  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44637
    G  entered values: G=44718  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B34&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I34  (pattern 2 of 2 in this row)  fmt #
        values: I=352
    J:R  entered values: J=0.214021317, K=0.137574398, L=0.125610376, M=0.087618811, N=0.140494088, O=0.25549366, P=0.581103295, Q=0.213775551, R=0.080412781  fmt 0.00%
    H  EMPTY (no value, no formula)
[35] A="Sokoto" | E="Baseline"
    B  entered values: B=9
    C:D  entered values: C=1093111.655, D=1082357.018  fmt 0
    F  =_xlfn.XLOOKUP(B35&E35, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F35  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44718
    G  entered values: G=44825  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B35&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I35  (pattern 2 of 2 in this row)  fmt #
        values: I=432
    J:R  entered values: J=0.248055748, K=0.207119081, L=0.195650102, M=0.155270289, N=0.172960225, O=0.385972172, P=0.651048904, Q=0.194427505, R=0.080468974  fmt 0.00%
    H  EMPTY (no value, no formula)
[36] A="Taraba" | E="Baseline"
    B  entered values: B=21
    C:D  entered values: C=937714.5093, D=937714.5093  fmt 0
    F  =_xlfn.XLOOKUP(B36&E36, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F36  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45078
    G  entered values: G=45189  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B36&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I36  (pattern 2 of 4 in this row)  fmt #
        values: I=408
    J:R  entered values: J=0.713408779, K=0.697189128, L=0.60566386, M=0.509508058, N=0.466129817, O=0.675283958, P=0.713096468, Q=0.757036918, R=0.057365719  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I36:I37,$C36:$C37)   <- Google-only formula recovered from the export wrapper, as in T36; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=413.9171748, U=0.7636265782, V=0.7278585349, W=0.659585768, X=0.5581433762, Y=0.5085520005, Z=0.7509334389, AA=0.7933241671, AB=0.7815592957, AC=0.1139477586
    AE:AN  =AVERAGE.WEIGHTED(I36:I37,$D36:$D37)   <- Google-only formula recovered from the export wrapper, as in AE36; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=413.9171748, AF=0.7636265782, AG=0.7278585349, AH=0.659585768, AI=0.5581433762, AJ=0.5085520005, AK=0.7509334389, AL=0.7933241671, AM=0.7815592957, AN=0.1139477586
    H,S,AD  EMPTY (no value, no formula)
[37] A="Taraba" | E="Baseline"
    B  entered values: B=27
    C:D  entered values: C=1359014.99, D=1359014.99  fmt 0
    F  =_xlfn.XLOOKUP(B37&E37, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F37  (pattern 1 of 2 in this row)  fmt yyyy"-"mm"-"dd
        values: F=45141
    G  entered values: G=45236  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B37&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I37  (pattern 2 of 2 in this row)  fmt #
        values: I=418
    J:R  entered values: J=0.798276644, K=0.749020294, L=0.696791653, M=0.591701537, N=0.537823125, O=0.803131256, P=0.848680935, Q=0.798479631, R=0.152989123  fmt 0.00%
    H  EMPTY (no value, no formula)
[38] A="Zamfara" | E="Baseline"
    B  entered values: B=6
    C:D  entered values: C=537886.4296, D=392571.4708  fmt 0
    F  =_xlfn.XLOOKUP(B38&E38, 'Survey Dates'!B:B&'Survey Dates'!C:C,{'Survey Dates'!E:E,'Survey Dates'!F:F})   <- as written in F38  (pattern 1 of 4 in this row)  fmt yyyy"-"mm"-"dd
        values: F=44637
    G  entered values: G=44718  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B38&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I38  (pattern 2 of 4 in this row)  fmt #
        values: I=352
    J:R  entered values: J=0.214021317, K=0.137574398, L=0.125610376, M=0.087618811, N=0.140494088, O=0.25549366, P=0.581103295, Q=0.213775551, R=0.080412781  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I38,$C38)   <- Google-only formula recovered from the export wrapper, as in T38; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: T=352, U=0.214021317, V=0.137574398, W=0.125610376, X=0.087618811, Y=0.140494088, Z=0.25549366, AA=0.581103295, AB=0.213775551, AC=0.080412781
    AE:AN  =AVERAGE.WEIGHTED(I38,$D38)   <- Google-only formula recovered from the export wrapper, as in AE38; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AE=352, AF=0.214021317, AG=0.137574398, AH=0.125610376, AI=0.087618811, AJ=0.140494088, AK=0.25549366, AL=0.581103295, AM=0.213775551, AN=0.080412781
    H,S,AD  EMPTY (no value, no formula)
[39] A="Yobe" | E="Baseline"
    B  entered values: B=33
    C:D  entered values: C=1385872, D=1361833  fmt 0
    F  entered values: F=45262  fmt yyyy-mm-dd
    G  entered values: G=45398  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B39&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I39  (pattern 1 of 3 in this row)  fmt #
        values: I=471
    J:R  entered values: J=0.6471620224, K=0.6311540031, L=0.5093885119, M=0.4052108679, N=0.3930456986, O=0.5461772668, P=0.906611597, Q=0.5976778211, R=0.1702821539  fmt 0.00%
    T:AC  =AVERAGE.WEIGHTED(I39:I40,$C39:$C40)   <- Google-only formula recovered from the export wrapper, as in T39; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0
        values: T=468.4769769, U=0.6277632389, V=0.58985232, W=0.4776553187, X=0.379113793, Y=0.3495245201, Z=0.5287997347, AA=0.8862833815, AB=0.5677710618, AC=0.165871073
    AE:AN  =AVERAGE.WEIGHTED(I39:I40,$D39:$D40)   <- Google-only formula recovered from the export wrapper, as in AE39; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0
        values: AE=468.5333969, AF=0.6281970357, AG=0.5907759107, AH=0.4783649383, AI=0.3796973773, AJ=0.3504977432, AK=0.5291883321, AL=0.8867379623, AM=0.5684398385, AN=0.1659697138
    H,S,AD  EMPTY (no value, no formula)
[40] A="Yobe" | E="Baseline"
    B  entered values: B=35
    C:D  entered values: C=1005640, D=950672  fmt 0
    F  entered values: F=45371  fmt yyyy-mm-dd
    G  entered values: G=45442  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B40&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:P)   <- as written in I40  fmt #
        values: I=465
    J:R  entered values: J=0.6010297849, K=0.5329344903, L=0.4339238205, M=0.3431494265, N=0.2895480049, O=0.5048517661, P=0.8582690776, Q=0.5265565712, R=0.1597921644  fmt 0.00%
    H  EMPTY (no value, no formula)
```
