# Nigerian net use statistics

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Name" | B="ISO3" | C="ID" | D="Year" | E="Age" | F="Pop" | G="Mean_ITN_coverage_rate" | H="State average" | J="Weighted averages" | L="Global Fund states" | M="PMI states" | N="World Bank states"
[2] A="Abia" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313078, D=2017
    F  entered values: F=4617248.856  fmt #,##0
    G  entered values: G=0.2077368422  fmt 0.0%
    H  =AVERAGE(G2:G6)   <- as written in H2  (pattern 1 of 4 in this row)  fmt 0.000%
        values: H=0.3253756278
    L  =SUMPRODUCT({H12,H52,H77,H87,H92,H97,H102,H117,H132,H137,H147,H172,H177},{F16,F56,F81,F91,F96,F101,F106,F121,F136,F141,F151,F176,F181})/SUM(F16,F56,F81,F91,F96,F101,F106,F121,F136,F141,F151,F176,F181)   <- as written in L2  (pattern 2 of 4 in this row)  fmt 0.00%
        values: L=0.4632413874
    M  =SUMPRODUCT({H17,H27,H37,H47,H57,H107,H127,H152,H157,H167,H182},{F21,F31,F41,F51,F61,F111,F131,F156,F161,F171,F186})/SUM(F21,F31,F41,F51,F61,F111,F131,F156,F161,F171,F186)   <- as written in M2  (pattern 3 of 4 in this row)  fmt 0.00%
        values: M=0.4732932681
    N  =SUMPRODUCT({H2,H22,H42,H67,H122,H142,H162},{F6,F26,F46,F71,F126,F146,F166})/SUM(F6,F26,F46,F71,F126,F146,F166)   <- as written in N2  (pattern 4 of 4 in this row)  fmt 0.00%
        values: N=0.3103451175
    I:K  EMPTY (no value, no formula)
[3] A="Abia" | B="NGA" | E="all_ages" | H="-" | J="Added by GiveWell"
    C:D  entered values: C=10313078, D=2018
    F  entered values: F=4754716.711  fmt #,##0
    G  entered values: G=0.2321710565  fmt 0.0%
[4] A="Abia" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313078, D=2019
    F  entered values: F=4886990.182  fmt #,##0
    G  entered values: G=0.2927439043  fmt 0.0%
[5] A="Abia" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313078, D=2020
    F  entered values: F=5015704.229  fmt #,##0
    G  entered values: G=0.4032671621  fmt 0.0%
[6] A="Abia" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313078, D=2021
    F  entered values: F=5139675.742  fmt #,##0
    G  entered values: G=0.4909591737  fmt 0.0%
[7] A="Abuja" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313058, D=2017
    F  entered values: F=4971398.908  fmt #,##0
    G  entered values: G=0.2124621327  fmt 0.0%
    H  =AVERAGE(G7:G11)   <- as written in H7  fmt 0.000%
        values: H=0.3405654856
[8] A="Abuja" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313058, D=2018
    F  entered values: F=5425816.808  fmt #,##0
    G  entered values: G=0.2679015941  fmt 0.0%
[9] A="Abuja" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313058, D=2019
    F  entered values: F=5898608.048  fmt #,##0
    G  entered values: G=0.3130446229  fmt 0.0%
[10] A="Abuja" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313058, D=2020
    F  entered values: F=6388804.923  fmt #,##0
    G  entered values: G=0.412199372  fmt 0.0%
[11] A="Abuja" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313058, D=2021
    F  entered values: F=6895767.464  fmt #,##0
    G  entered values: G=0.4972197062  fmt 0.0%
[12] A="Adamawa" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315851, D=2017
    F  entered values: F=3523356.759  fmt #,##0
    G  entered values: G=0.3323155316  fmt 0.0%
    H  =AVERAGE(G12:G16)   <- as written in H12  fmt 0.000%
        values: H=0.4051417386
[13] A="Adamawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315851, D=2018
    F  entered values: F=3519437.753  fmt #,##0
    G  entered values: G=0.3813890602  fmt 0.0%
[14] A="Adamawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315851, D=2019
    F  entered values: F=3514816.292  fmt #,##0
    G  entered values: G=0.4011362149  fmt 0.0%
[15] A="Adamawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315851, D=2020
    F  entered values: F=3509909.083  fmt #,##0
    G  entered values: G=0.4228641713  fmt 0.0%
[16] A="Adamawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315851, D=2021
    F  entered values: F=3505241.563  fmt #,##0
    G  entered values: G=0.4880037152  fmt 0.0%
[17] A="Akwa Ibom" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313817, D=2017
    F  entered values: F=2875355.698  fmt #,##0
    G  entered values: G=0.2426246028  fmt 0.0%
    H  =AVERAGE(G17:G21)   <- as written in H17  fmt 0.000%
        values: H=0.3742854586
[18] A="Akwa Ibom" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313817, D=2018
    F  entered values: F=2778957.865  fmt #,##0
    G  entered values: G=0.2754014183  fmt 0.0%
[19] A="Akwa Ibom" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313817, D=2019
    F  entered values: F=2689874.876  fmt #,##0
    G  entered values: G=0.3485403067  fmt 0.0%
[20] A="Akwa Ibom" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313817, D=2020
    F  entered values: F=2603483.952  fmt #,##0
    G  entered values: G=0.4609847503  fmt 0.0%
[21] A="Akwa Ibom" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313817, D=2021
    F  entered values: F=2524548.751  fmt #,##0
    G  entered values: G=0.5438762146  fmt 0.0%
[22] A="Anambra" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313334, D=2017
    F  entered values: F=6721548.903  fmt #,##0
    G  entered values: G=0.2316765759  fmt 0.0%
    H  =AVERAGE(G22:G26)   <- as written in H22  fmt 0.000%
        values: H=0.2761278438
[23] A="Anambra" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313334, D=2018
    F  entered values: F=6890546.645  fmt #,##0
    G  entered values: G=0.2049679407  fmt 0.0%
[24] A="Anambra" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313334, D=2019
    F  entered values: F=7059417.364  fmt #,##0
    G  entered values: G=0.2213164231  fmt 0.0%
[25] A="Anambra" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313334, D=2020
    F  entered values: F=7215133.788  fmt #,##0
    G  entered values: G=0.3170791028  fmt 0.0%
[26] A="Anambra" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313334, D=2021
    F  entered values: F=7367363.87  fmt #,##0
    G  entered values: G=0.4055991766  fmt 0.0%
[27] A="Bauchi" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315631, D=2017
    F  entered values: F=6321312.078  fmt #,##0
    G  entered values: G=0.4487370084  fmt 0.0%
    H  =AVERAGE(G27:G31)   <- as written in H27  fmt 0.000%
        values: H=0.5335688317
[28] A="Bauchi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315631, D=2018
    F  entered values: F=6432464.898  fmt #,##0
    G  entered values: G=0.5120100673  fmt 0.0%
[29] A="Bauchi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315631, D=2019
    F  entered values: F=6544637.636  fmt #,##0
    G  entered values: G=0.5391956167  fmt 0.0%
[30] A="Bauchi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315631, D=2020
    F  entered values: F=6661590.888  fmt #,##0
    G  entered values: G=0.5537385343  fmt 0.0%
[31] A="Bauchi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315631, D=2021
    F  entered values: F=6782048.654  fmt #,##0
    G  entered values: G=0.6141629316  fmt 0.0%
[32] A="Bayelsa" | B="NGA" | E="all_ages"
    C:D  entered values: C=10312967, D=2017
    F  entered values: F=985530.7457  fmt #,##0
    G  entered values: G=0.2434359292  fmt 0.0%
    H  =AVERAGE(G32:G36)   <- as written in H32  fmt 0.000%
        values: H=0.3486984959
[33] A="Bayelsa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312967, D=2018
    F  entered values: F=934869.7339  fmt #,##0
    G  entered values: G=0.2656074969  fmt 0.0%
[34] A="Bayelsa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312967, D=2019
    F  entered values: F=886659.8822  fmt #,##0
    G  entered values: G=0.3199304911  fmt 0.0%
[35] A="Bayelsa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312967, D=2020
    F  entered values: F=844101.1112  fmt #,##0
    G  entered values: G=0.4160299978  fmt 0.0%
[36] A="Bayelsa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312967, D=2021
    F  entered values: F=803945.5831  fmt #,##0
    G  entered values: G=0.4984885645  fmt 0.0%
[37] A="Benue" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314912, D=2017
    F  entered values: F=8663444.863  fmt #,##0
    G  entered values: G=0.402440802  fmt 0.0%
    H  =AVERAGE(G37:G41)   <- as written in H37  fmt 0.000%
        values: H=0.4845562588
[38] A="Benue" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314912, D=2018
    F  entered values: F=9073750.399  fmt #,##0
    G  entered values: G=0.4717135332  fmt 0.0%
[39] A="Benue" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314912, D=2019
    F  entered values: F=9478500.12  fmt #,##0
    G  entered values: G=0.4903589859  fmt 0.0%
[40] A="Benue" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314912, D=2020
    F  entered values: F=9877229.632  fmt #,##0
    G  entered values: G=0.4982343911  fmt 0.0%
[41] A="Benue" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314912, D=2021
    F  entered values: F=10269099.82  fmt #,##0
    G  entered values: G=0.5600335815  fmt 0.0%
[42] A="Borno" | B="NGA" | E="all_ages"
    C:D  entered values: C=10316414, D=2017
    F  entered values: F=4565156.886  fmt #,##0
    G  entered values: G=0.473969012  fmt 0.0%
    H  =AVERAGE(G42:G46)   <- as written in H42  fmt 0.000%
        values: H=0.4706501835
[43] A="Borno" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10316414, D=2018
    F  entered values: F=4561849.927  fmt #,##0
    G  entered values: G=0.4771919917  fmt 0.0%
[44] A="Borno" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10316414, D=2019
    F  entered values: F=4559989.49  fmt #,##0
    G  entered values: G=0.4548478594  fmt 0.0%
[45] A="Borno" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10316414, D=2020
    F  entered values: F=4558711.597  fmt #,##0
    G  entered values: G=0.4439824452  fmt 0.0%
[46] A="Borno" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10316414, D=2021
    F  entered values: F=4560696.486  fmt #,##0
    G  entered values: G=0.5032596091  fmt 0.0%
[47] A="Cross River" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314810, D=2017
    F  entered values: F=2687967.418  fmt #,##0
    G  entered values: G=0.4199304367  fmt 0.0%
    H  =AVERAGE(G47:G51)   <- as written in H47  fmt 0.000%
        values: H=0.466374679
[48] A="Cross River" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314810, D=2018
    F  entered values: F=2641443.621  fmt #,##0
    G  entered values: G=0.4269452203  fmt 0.0%
[49] A="Cross River" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314810, D=2019
    F  entered values: F=2596009.565  fmt #,##0
    G  entered values: G=0.4402128951  fmt 0.0%
[50] A="Cross River" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314810, D=2020
    F  entered values: F=2553800.686  fmt #,##0
    G  entered values: G=0.4872548264  fmt 0.0%
[51] A="Cross River" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314810, D=2021
    F  entered values: F=2512717.138  fmt #,##0
    G  entered values: G=0.5575300163  fmt 0.0%
[52] A="Delta" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313483, D=2017
    F  entered values: F=4419244.384  fmt #,##0
    G  entered values: G=0.2133285849  fmt 0.0%
    H  =AVERAGE(G52:G56)   <- as written in H52  fmt 0.000%
        values: H=0.3324341242
[53] A="Delta" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313483, D=2018
    F  entered values: F=4411183.827  fmt #,##0
    G  entered values: G=0.2582061873  fmt 0.0%
[54] A="Delta" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313483, D=2019
    F  entered values: F=4395502.992  fmt #,##0
    G  entered values: G=0.3156282387  fmt 0.0%
[55] A="Delta" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313483, D=2020
    F  entered values: F=4382780.114  fmt #,##0
    G  entered values: G=0.3968842679  fmt 0.0%
[56] A="Delta" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313483, D=2021
    F  entered values: F=4367407.89  fmt #,##0
    G  entered values: G=0.4781233423  fmt 0.0%
[57] A="Ebonyi" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313027, D=2017
    F  entered values: F=3184193.089  fmt #,##0
    G  entered values: G=0.5165459599  fmt 0.0%
    H  =AVERAGE(G57:G61)   <- as written in H57  fmt 0.000%
        values: H=0.5168933432
[58] A="Ebonyi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313027, D=2018
    F  entered values: F=3247328.832  fmt #,##0
    G  entered values: G=0.5209617537  fmt 0.0%
[59] A="Ebonyi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313027, D=2019
    F  entered values: F=3307903.12  fmt #,##0
    G  entered values: G=0.493838332  fmt 0.0%
[60] A="Ebonyi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313027, D=2020
    F  entered values: F=3366114.152  fmt #,##0
    G  entered values: G=0.4954031435  fmt 0.0%
[61] A="Ebonyi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313027, D=2021
    F  entered values: F=3421663.132  fmt #,##0
    G  entered values: G=0.5577175269  fmt 0.0%
[62] A="Edo" | B="NGA" | E="all_ages"
    C:D  entered values: C=10312855, D=2017
    F  entered values: F=3791362.424  fmt #,##0
    G  entered values: G=0.2067114932  fmt 0.0%
    H  =AVERAGE(G62:G66)   <- as written in H62  fmt 0.000%
        values: H=0.3370484139
[63] A="Edo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312855, D=2018
    F  entered values: F=3801309.439  fmt #,##0
    G  entered values: G=0.3279438834  fmt 0.0%
[64] A="Edo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312855, D=2019
    F  entered values: F=3809306.48  fmt #,##0
    G  entered values: G=0.3783954443  fmt 0.0%
[65] A="Edo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312855, D=2020
    F  entered values: F=3814858.465  fmt #,##0
    G  entered values: G=0.3577804093  fmt 0.0%
[66] A="Edo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312855, D=2021
    F  entered values: F=3819171.443  fmt #,##0
    G  entered values: G=0.4144108391  fmt 0.0%
[67] A="Ekiti" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314343, D=2017
    F  entered values: F=1917125.909  fmt #,##0
    G  entered values: G=0.2189513924  fmt 0.0%
    H  =AVERAGE(G67:G71)   <- as written in H67  fmt 0.000%
        values: H=0.257677265
[68] A="Ekiti" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314343, D=2018
    F  entered values: F=1868157.856  fmt #,##0
    G  entered values: G=0.24213243  fmt 0.0%
[69] A="Ekiti" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314343, D=2019
    F  entered values: F=1821783  fmt #,##0
    G  entered values: G=0.2437846941  fmt 0.0%
[70] A="Ekiti" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314343, D=2020
    F  entered values: F=1777387.852  fmt #,##0
    G  entered values: G=0.2602112542  fmt 0.0%
[71] A="Ekiti" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314343, D=2021
    F  entered values: F=1735484.833  fmt #,##0
    G  entered values: G=0.3233065544  fmt 0.0%
[72] A="Enugu" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315516, D=2017
    F  entered values: F=4780551.535  fmt #,##0
    G  entered values: G=0.2365004438  fmt 0.0%
    H  =AVERAGE(G72:G76)   <- as written in H72  fmt 0.000%
        values: H=0.3148104188
[73] A="Enugu" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315516, D=2018
    F  entered values: F=4874472.529  fmt #,##0
    G  entered values: G=0.2352028914  fmt 0.0%
[74] A="Enugu" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315516, D=2019
    F  entered values: F=4962785.362  fmt #,##0
    G  entered values: G=0.2633891682  fmt 0.0%
[75] A="Enugu" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315516, D=2020
    F  entered values: F=5043547.338  fmt #,##0
    G  entered values: G=0.3743046605  fmt 0.0%
[76] A="Enugu" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315516, D=2021
    F  entered values: F=5119759.888  fmt #,##0
    G  entered values: G=0.46465493  fmt 0.0%
[77] A="Gombe" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313923, D=2017
    F  entered values: F=3122520.43  fmt #,##0
    G  entered values: G=0.3343433161  fmt 0.0%
    H  =AVERAGE(G77:G81)   <- as written in H77  fmt 0.000%
        values: H=0.4340004882
[78] A="Gombe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313923, D=2018
    F  entered values: F=3171995.188  fmt #,##0
    G  entered values: G=0.3910507292  fmt 0.0%
[79] A="Gombe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313923, D=2019
    F  entered values: F=3222797.629  fmt #,##0
    G  entered values: G=0.4324661654  fmt 0.0%
[80] A="Gombe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313923, D=2020
    F  entered values: F=3272938.98  fmt #,##0
    G  entered values: G=0.4723797718  fmt 0.0%
[81] A="Gombe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313923, D=2021
    F  entered values: F=3324419.056  fmt #,##0
    G  entered values: G=0.5397624588  fmt 0.0%
[82] A="Imo" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315365, D=2017
    F  entered values: F=9261761.614  fmt #,##0
    G  entered values: G=0.1702422982  fmt 0.0%
    H  =AVERAGE(G82:G86)   <- as written in H82  fmt 0.000%
        values: H=0.268881847
[83] A="Imo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315365, D=2018
    F  entered values: F=9804007.422  fmt #,##0
    G  entered values: G=0.2068204005  fmt 0.0%
[84] A="Imo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315365, D=2019
    F  entered values: F=10347340.91  fmt #,##0
    G  entered values: G=0.2579318213  fmt 0.0%
[85] A="Imo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315365, D=2020
    F  entered values: F=10890498.49  fmt #,##0
    G  entered values: G=0.3177637104  fmt 0.0%
[86] A="Imo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315365, D=2021
    F  entered values: F=11432289.71  fmt #,##0
    G  entered values: G=0.3916510048  fmt 0.0%
[87] A="Jigawa" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315654, D=2017
    F  entered values: F=5355708.899  fmt #,##0
    G  entered values: G=0.650476674  fmt 0.0%
    H  =AVERAGE(G87:G91)   <- as written in H87  fmt 0.000%
        values: H=0.7146142356
[88] A="Jigawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315654, D=2018
    F  entered values: F=5406599.146  fmt #,##0
    G  entered values: G=0.7914119092  fmt 0.0%
[89] A="Jigawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315654, D=2019
    F  entered values: F=5461705.891  fmt #,##0
    G  entered values: G=0.7832043645  fmt 0.0%
[90] A="Jigawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315654, D=2020
    F  entered values: F=5522636.275  fmt #,##0
    G  entered values: G=0.6615161179  fmt 0.0%
[91] A="Jigawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315654, D=2021
    F  entered values: F=5589193.955  fmt #,##0
    G  entered values: G=0.6864621122  fmt 0.0%
[92] A="Kaduna" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315174, D=2017
    F  entered values: F=9334228.613  fmt #,##0
    G  entered values: G=0.4672352496  fmt 0.0%
    H  =AVERAGE(G92:G96)   <- as written in H92  fmt 0.000%
        values: H=0.5493949928
[93] A="Kaduna" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315174, D=2018
    F  entered values: F=9583769.98  fmt #,##0
    G  entered values: G=0.5039486653  fmt 0.0%
[94] A="Kaduna" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315174, D=2019
    F  entered values: F=9830114.747  fmt #,##0
    G  entered values: G=0.5316946453  fmt 0.0%
[95] A="Kaduna" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315174, D=2020
    F  entered values: F=10074487.93  fmt #,##0
    G  entered values: G=0.5877412248  fmt 0.0%
[96] A="Kaduna" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315174, D=2021
    F  entered values: F=10317623.93  fmt #,##0
    G  entered values: G=0.6563551792  fmt 0.0%
[97] A="Kano" | B="NGA" | E="all_ages"
    C:D  entered values: C=10312921, D=2017
    F  entered values: F=14956801.6  fmt #,##0
    G  entered values: G=0.5340328371  fmt 0.0%
    H  =AVERAGE(G97:G101)   <- as written in H97  fmt 0.000%
        values: H=0.6310539101
[98] A="Kano" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312921, D=2018
    F  entered values: F=15431829.99  fmt #,##0
    G  entered values: G=0.6377214714  fmt 0.0%
[99] A="Kano" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312921, D=2019
    F  entered values: F=15908679.31  fmt #,##0
    G  entered values: G=0.6570934271  fmt 0.0%
[100] A="Kano" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312921, D=2020
    F  entered values: F=16392386.62  fmt #,##0
    G  entered values: G=0.6381015453  fmt 0.0%
[101] A="Kano" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312921, D=2021
    F  entered values: F=16881861.67  fmt #,##0
    G  entered values: G=0.6883202694  fmt 0.0%
[102] A="Katsina" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314910, D=2017
    F  entered values: F=8835779.377  fmt #,##0
    G  entered values: G=0.5480046156  fmt 0.0%
    H  =AVERAGE(G102:G106)   <- as written in H102  fmt 0.000%
        values: H=0.6142058989
[103] A="Katsina" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314910, D=2018
    F  entered values: F=9075908.147  fmt #,##0
    G  entered values: G=0.6506742909  fmt 0.0%
[104] A="Katsina" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314910, D=2019
    F  entered values: F=9322181.108  fmt #,##0
    G  entered values: G=0.6507455596  fmt 0.0%
[105] A="Katsina" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314910, D=2020
    F  entered values: F=9572099.064  fmt #,##0
    G  entered values: G=0.5885867421  fmt 0.0%
[106] A="Katsina" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314910, D=2021
    F  entered values: F=9828293.756  fmt #,##0
    G  entered values: G=0.6330182861  fmt 0.0%
[107] A="Kebbi" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314662, D=2017
    F  entered values: F=4564245.513  fmt #,##0
    G  entered values: G=0.5107967398  fmt 0.0%
    H  =AVERAGE(G107:G111)   <- as written in H107  fmt 0.000%
        values: H=0.6227349195
[108] A="Kebbi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314662, D=2018
    F  entered values: F=4650962.814  fmt #,##0
    G  entered values: G=0.702151163  fmt 0.0%
[109] A="Kebbi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314662, D=2019
    F  entered values: F=4738135.577  fmt #,##0
    G  entered values: G=0.7101072605  fmt 0.0%
[110] A="Kebbi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314662, D=2020
    F  entered values: F=4826325.751  fmt #,##0
    G  entered values: G=0.5814901044  fmt 0.0%
[111] A="Kebbi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314662, D=2021
    F  entered values: F=4915995.605  fmt #,##0
    G  entered values: G=0.6091293296  fmt 0.0%
[112] A="Kogi" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315316, D=2017
    F  entered values: F=3162338.274  fmt #,##0
    G  entered values: G=0.2416519456  fmt 0.0%
    H  =AVERAGE(G112:G116)   <- as written in H112  fmt 0.000%
        values: H=0.3922240772
[113] A="Kogi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315316, D=2018
    F  entered values: F=3129810.223  fmt #,##0
    G  entered values: G=0.4075025649  fmt 0.0%
[114] A="Kogi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315316, D=2019
    F  entered values: F=3096590.155  fmt #,##0
    G  entered values: G=0.4523501663  fmt 0.0%
[115] A="Kogi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315316, D=2020
    F  entered values: F=3064340.409  fmt #,##0
    G  entered values: G=0.4039578515  fmt 0.0%
[116] A="Kogi" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315316, D=2021
    F  entered values: F=3032892.541  fmt #,##0
    G  entered values: G=0.4556578579  fmt 0.0%
[117] A="Kwara" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314245, D=2017
    F  entered values: F=2995372.328  fmt #,##0
    G  entered values: G=0.2433548106  fmt 0.0%
    H  =AVERAGE(G117:G121)   <- as written in H117  fmt 0.000%
        values: H=0.3165176982
[118] A="Kwara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314245, D=2018
    F  entered values: F=3032094.614  fmt #,##0
    G  entered values: G=0.3041772187  fmt 0.0%
[119] A="Kwara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314245, D=2019
    F  entered values: F=3068643.263  fmt #,##0
    G  entered values: G=0.3265492533  fmt 0.0%
[120] A="Kwara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314245, D=2020
    F  entered values: F=3099312.812  fmt #,##0
    G  entered values: G=0.3248059849  fmt 0.0%
[121] A="Kwara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314245, D=2021
    F  entered values: F=3129073.293  fmt #,##0
    G  entered values: G=0.3837012236  fmt 0.0%
[122] A="Lagos" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313859, D=2017
    F  entered values: F=6696364.937  fmt #,##0
    G  entered values: G=0.1717288102  fmt 0.0%
    H  =AVERAGE(G122:G126)   <- as written in H122  fmt 0.000%
        values: H=0.1797999176
[123] A="Lagos" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313859, D=2018
    F  entered values: F=6483299.452  fmt #,##0
    G  entered values: G=0.1491691102  fmt 0.0%
[124] A="Lagos" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313859, D=2019
    F  entered values: F=6283620.6  fmt #,##0
    G  entered values: G=0.1397964642  fmt 0.0%
[125] A="Lagos" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313859, D=2020
    F  entered values: F=6095812.259  fmt #,##0
    G  entered values: G=0.1889713888  fmt 0.0%
[126] A="Lagos" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313859, D=2021
    F  entered values: F=5920185.226  fmt #,##0
    G  entered values: G=0.2493338146  fmt 0.0%
[127] A="Nassarawa" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314878, D=2017
    F  entered values: F=4780061.185  fmt #,##0
    G  entered values: G=0.4125168702  fmt 0.0%
    H  =AVERAGE(G127:G131)   <- as written in H127  fmt 0.000%
        values: H=0.4850767012
[128] A="Nassarawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314878, D=2018
    F  entered values: F=5098919.626  fmt #,##0
    G  entered values: G=0.5282620977  fmt 0.0%
[129] A="Nassarawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314878, D=2019
    F  entered values: F=5422734.293  fmt #,##0
    G  entered values: G=0.5198928669  fmt 0.0%
[130] A="Nassarawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314878, D=2020
    F  entered values: F=5750610.922  fmt #,##0
    G  entered values: G=0.4582664009  fmt 0.0%
[131] A="Nassarawa" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314878, D=2021
    F  entered values: F=6082488.183  fmt #,##0
    G  entered values: G=0.5064452706  fmt 0.0%
[132] A="Niger" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315577, D=2017
    F  entered values: F=9411399.429  fmt #,##0
    G  entered values: G=0.3158530051  fmt 0.0%
    H  =AVERAGE(G132:G136)   <- as written in H132  fmt 0.000%
        values: H=0.410064735
[133] A="Niger" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315577, D=2018
    F  entered values: F=9990054.485  fmt #,##0
    G  entered values: G=0.3391007065  fmt 0.0%
[134] A="Niger" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315577, D=2019
    F  entered values: F=10576098.84  fmt #,##0
    G  entered values: G=0.3782546553  fmt 0.0%
[135] A="Niger" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315577, D=2020
    F  entered values: F=11167561.66  fmt #,##0
    G  entered values: G=0.4670557991  fmt 0.0%
[136] A="Niger" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315577, D=2021
    F  entered values: F=11764436.17  fmt #,##0
    G  entered values: G=0.550059509  fmt 0.0%
[137] A="Ogun" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313043, D=2017
    F  entered values: F=10376155.41  fmt #,##0
    G  entered values: G=0.2860906196  fmt 0.0%
    H  =AVERAGE(G137:G141)   <- as written in H137  fmt 0.000%
        values: H=0.2694676412
[138] A="Ogun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313043, D=2018
    F  entered values: F=11106058.31  fmt #,##0
    G  entered values: G=0.3049245662  fmt 0.0%
[139] A="Ogun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313043, D=2019
    F  entered values: F=11845300.12  fmt #,##0
    G  entered values: G=0.2562619261  fmt 0.0%
[140] A="Ogun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313043, D=2020
    F  entered values: F=12587318.65  fmt #,##0
    G  entered values: G=0.2266117818  fmt 0.0%
[141] A="Ogun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313043, D=2021
    F  entered values: F=13335223.11  fmt #,##0
    G  entered values: G=0.2734493125  fmt 0.0%
[142] A="Ondo" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315731, D=2017
    F  entered values: F=3648565.133  fmt #,##0
    G  entered values: G=0.2830792914  fmt 0.0%
    H  =AVERAGE(G142:G146)   <- as written in H142  fmt 0.000%
        values: H=0.3652943683
[143] A="Ondo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315731, D=2018
    F  entered values: F=3680525.988  fmt #,##0
    G  entered values: G=0.4287387182  fmt 0.0%
[144] A="Ondo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315731, D=2019
    F  entered values: F=3707960.913  fmt #,##0
    G  entered values: G=0.4251084781  fmt 0.0%
[145] A="Ondo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315731, D=2020
    F  entered values: F=3735301.715  fmt #,##0
    G  entered values: G=0.325170149  fmt 0.0%
[146] A="Ondo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315731, D=2021
    F  entered values: F=3758514.779  fmt #,##0
    G  entered values: G=0.364375205  fmt 0.0%
[147] A="Osun" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313126, D=2017
    F  entered values: F=4437040.13  fmt #,##0
    G  entered values: G=0.2863976184  fmt 0.0%
    H  =AVERAGE(G147:G151)   <- as written in H147  fmt 0.000%
        values: H=0.2945278592
[148] A="Osun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313126, D=2018
    F  entered values: F=4482077.116  fmt #,##0
    G  entered values: G=0.2884096925  fmt 0.0%
[149] A="Osun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313126, D=2019
    F  entered values: F=4520665.039  fmt #,##0
    G  entered values: G=0.2676714903  fmt 0.0%
[150] A="Osun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313126, D=2020
    F  entered values: F=4559957.967  fmt #,##0
    G  entered values: G=0.2830929219  fmt 0.0%
[151] A="Osun" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313126, D=2021
    F  entered values: F=4594427.803  fmt #,##0
    G  entered values: G=0.347067573  fmt 0.0%
[152] A="Oyo" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313522, D=2017
    F  entered values: F=6083426.655  fmt #,##0
    G  entered values: G=0.3739751806  fmt 0.0%
    H  =AVERAGE(G152:G156)   <- as written in H152  fmt 0.000%
        values: H=0.3332995763
[153] A="Oyo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313522, D=2018
    F  entered values: F=6055243.844  fmt #,##0
    G  entered values: G=0.368752112  fmt 0.0%
[154] A="Oyo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313522, D=2019
    F  entered values: F=6025175.374  fmt #,##0
    G  entered values: G=0.3088894234  fmt 0.0%
[155] A="Oyo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313522, D=2020
    F  entered values: F=5991929.112  fmt #,##0
    G  entered values: G=0.2809167786  fmt 0.0%
[156] A="Oyo" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313522, D=2021
    F  entered values: F=5958569.182  fmt #,##0
    G  entered values: G=0.333964387  fmt 0.0%
[157] A="Plateau" | B="NGA" | E="all_ages"
    C:D  entered values: C=10313750, D=2017
    F  entered values: F=10113664  fmt #,##0
    G  entered values: G=0.3906548423  fmt 0.0%
    H  =AVERAGE(G157:G161)   <- as written in H157  fmt 0.000%
        values: H=0.4243469724
[158] A="Plateau" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313750, D=2018
    F  entered values: F=10942866.71  fmt #,##0
    G  entered values: G=0.3687391275  fmt 0.0%
[159] A="Plateau" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313750, D=2019
    F  entered values: F=11791759.84  fmt #,##0
    G  entered values: G=0.3776290319  fmt 0.0%
[160] A="Plateau" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313750, D=2020
    F  entered values: F=12656645.01  fmt #,##0
    G  entered values: G=0.4522082937  fmt 0.0%
[161] A="Plateau" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10313750, D=2021
    F  entered values: F=13536429.53  fmt #,##0
    G  entered values: G=0.5325035664  fmt 0.0%
[162] A="Rivers" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315660, D=2017
    F  entered values: F=4473930.65  fmt #,##0
    G  entered values: G=0.2608843702  fmt 0.0%
    H  =AVERAGE(G162:G166)   <- as written in H162  fmt 0.000%
        values: H=0.334886079
[163] A="Rivers" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315660, D=2018
    F  entered values: F=4385640.833  fmt #,##0
    G  entered values: G=0.2211252544  fmt 0.0%
[164] A="Rivers" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315660, D=2019
    F  entered values: F=4298489.907  fmt #,##0
    G  entered values: G=0.2673690414  fmt 0.0%
[165] A="Rivers" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315660, D=2020
    F  entered values: F=4215112.621  fmt #,##0
    G  entered values: G=0.414035367  fmt 0.0%
[166] A="Rivers" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315660, D=2021
    F  entered values: F=4134510.242  fmt #,##0
    G  entered values: G=0.5110163622  fmt 0.0%
[167] A="Sokoto" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315512, D=2017
    F  entered values: F=6204570.565  fmt #,##0
    G  entered values: G=0.4361467792  fmt 0.0%
    H  =AVERAGE(G167:G171)   <- as written in H167  fmt 0.000%
        values: H=0.5052842861
[168] A="Sokoto" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315512, D=2018
    F  entered values: F=6420981.407  fmt #,##0
    G  entered values: G=0.5129228659  fmt 0.0%
[169] A="Sokoto" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315512, D=2019
    F  entered values: F=6641189.294  fmt #,##0
    G  entered values: G=0.5243409905  fmt 0.0%
[170] A="Sokoto" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315512, D=2020
    F  entered values: F=6866582.431  fmt #,##0
    G  entered values: G=0.4990806769  fmt 0.0%
[171] A="Sokoto" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315512, D=2021
    F  entered values: F=7097741.027  fmt #,##0
    G  entered values: G=0.5539301183  fmt 0.0%
[172] A="Taraba" | B="NGA" | E="all_ages"
    C:D  entered values: C=10315664, D=2017
    F  entered values: F=6556575.66  fmt #,##0
    G  entered values: G=0.2748065005  fmt 0.0%
    H  =AVERAGE(G172:G176)   <- as written in H172  fmt 0.000%
        values: H=0.3145348087
[173] A="Taraba" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315664, D=2018
    F  entered values: F=7027684.634  fmt #,##0
    G  entered values: G=0.2404183466  fmt 0.0%
[174] A="Taraba" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315664, D=2019
    F  entered values: F=7510436.377  fmt #,##0
    G  entered values: G=0.262450161  fmt 0.0%
[175] A="Taraba" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315664, D=2020
    F  entered values: F=8005021.177  fmt #,##0
    G  entered values: G=0.3564114615  fmt 0.0%
[176] A="Taraba" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10315664, D=2021
    F  entered values: F=8510436.859  fmt #,##0
    G  entered values: G=0.4385875739  fmt 0.0%
[177] A="Yobe" | B="NGA" | E="all_ages"
    C:D  entered values: C=10314496, D=2017
    F  entered values: F=3817513.398  fmt #,##0
    G  entered values: G=0.4462001544  fmt 0.0%
    H  =AVERAGE(G177:G181)   <- as written in H177  fmt 0.000%
        values: H=0.4564769695
[178] A="Yobe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314496, D=2018
    F  entered values: F=3933444.151  fmt #,##0
    G  entered values: G=0.4383930473  fmt 0.0%
[179] A="Yobe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314496, D=2019
    F  entered values: F=4050288.301  fmt #,##0
    G  entered values: G=0.4325148449  fmt 0.0%
[180] A="Yobe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314496, D=2020
    F  entered values: F=4168445.073  fmt #,##0
    G  entered values: G=0.450265084  fmt 0.0%
[181] A="Yobe" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10314496, D=2021
    F  entered values: F=4289173.865  fmt #,##0
    G  entered values: G=0.515011717  fmt 0.0%
[182] A="Zamfara" | B="NGA" | E="all_ages"
    C:D  entered values: C=10312979, D=2017
    F  entered values: F=3854713.377  fmt #,##0
    G  entered values: G=0.4172996558  fmt 0.0%
    H  =AVERAGE(G182:G186)   <- as written in H182  fmt 0.000%
        values: H=0.4877073821
[183] A="Zamfara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312979, D=2018
    F  entered values: F=3876705.554  fmt #,##0
    G  entered values: G=0.4470551603  fmt 0.0%
[184] A="Zamfara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312979, D=2019
    F  entered values: F=3900504.263  fmt #,##0
    G  entered values: G=0.4750077022  fmt 0.0%
[185] A="Zamfara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312979, D=2020
    F  entered values: F=3926873.371  fmt #,##0
    G  entered values: G=0.5150300701  fmt 0.0%
[186] A="Zamfara" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10312979, D=2021
    F  entered values: F=3956280.139  fmt #,##0
    G  entered values: G=0.5841443221  fmt 0.0%
```
