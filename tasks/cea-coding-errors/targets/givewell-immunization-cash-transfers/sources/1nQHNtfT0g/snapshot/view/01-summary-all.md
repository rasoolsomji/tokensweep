# Summary_all

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Table 1: Baseline rate Cumulative crude vaccination coverage in 1-year birth cohort against estimated Govt. of Sindh targets in ZM-EIR in Sindh, for 30 districts"
[2] A="Nov 1, 2020 - Apr 30, 2022 for 23 non-intervention (high coverage)districts"
[3] A="Aug 1, 2020-Jul 31, 2022 for 7 intervention (low coverage) districts covering visits up to one month before the roll-out of each district"
[5] A="District" | B="Targeted?" | C="BCG" | F="Penta-1" | I="Penta-2" | L="Penta-3" | O="Measles-1" | R="Measles-2"
[6] C="Live birth cohort" | D="Number vaccinated" | E="%vaccinated" | F="Surviving birth cohort" | G="Number vaccinated" | H="%vaccinated" | I="Surviving birth cohort" | J="Number vaccinated" | K="%vaccinated" | L="Surviving birth cohort" | M="Number vaccinated" | N="%vaccinated" | O="Surviving birth cohort" | P="Number vaccinated" | Q="%vaccinated" | R="Surviving birth cohort" | S="Number vaccinated" | T="%vaccinated"
[7] A="Badin"
    C,G  =IF($A7='Raw data'!$A3,'Raw data'!B3,"Error")   <- as written in C7  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=69628, G=58336
    D  =IF($A7='Raw data'!$A3,'Raw data'!E3,"Error")   <- as written in D7  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=59129
    E,H,K,N,Q,T  =D7/C7   <- as written in E7  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8492129603, H=0.9046865792, K=0.7958965293, N=0.7564454196, Q=0.5149499085, T=0.1096430011
    F,J  =IF($A7='Raw data'!$A3,'Raw data'!C3,"Error")   <- as written in F7  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=64482, J=51321
    I  =F7   <- as written in I7  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=64482
    L  =IF($A7='Raw data'!$A3,'Raw data'!F3,"Error")   <- as written in L7  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=58336
    M  =IF($A7='Raw data'!$A3,'Raw data'!H3,"Error")   <- as written in M7  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44128
    O  =F7   <- as written in O7  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=64482
    P  =IF($A7='Raw data'!$A3,'Raw data'!I3,"Error")   <- as written in P7  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=33205
    R  =F7   <- as written in R7  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=64482
    S  =IF($A7='Raw data'!$A3,'Raw data'!J3,"Error")   <- as written in S7  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=7070
[8] A="Dadu"
    C,G  =IF($A8='Raw data'!$A4,'Raw data'!B4,"Error")   <- as written in C8  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=58914, G=66910
    D  =IF($A8='Raw data'!$A4,'Raw data'!E4,"Error")   <- as written in D8  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=67579
    E,H,K,N,Q,T  =D8/C8   <- as written in E8  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=1.147078793, H=1.226491183, K=1.170949885, N=1.10325549, Q=0.7918026176, T=0.1699783701
    F,J  =IF($A8='Raw data'!$A4,'Raw data'!C4,"Error")   <- as written in F8  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=54554, J=63880
    I  =F8   <- as written in I8  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=54554
    L  =F8   <- as written in L8  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=54554
    M  =IF($A8='Raw data'!$A4,'Raw data'!H4,"Error")   <- as written in M8  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=60187
    O  =F8   <- as written in O8  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=54554
    P  =IF($A8='Raw data'!$A4,'Raw data'!I4,"Error")   <- as written in P8  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=43196
    R  =F8   <- as written in R8  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=54554
    S  =IF($A8='Raw data'!$A4,'Raw data'!J4,"Error")   <- as written in S8  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=9273
[9] A="Ghotki"
    C,G  =IF($A9='Raw data'!$A5,'Raw data'!B5,"Error")   <- as written in C9  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=63886, G=41998
    D  =IF($A9='Raw data'!$A5,'Raw data'!E5,"Error")   <- as written in D9  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=43088
    E,H,K,N,Q,T  =D9/C9   <- as written in E9  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.6744513665, H=0.7099533437, K=0.637568463, N=0.5650145378, Q=0.3827337886, T=0.08595915883
    F,J  =IF($A9='Raw data'!$A5,'Raw data'!C5,"Error")   <- as written in F9  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=59156, J=37716
    I  =F9   <- as written in I9  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=59156
    L  =F9   <- as written in L9  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=59156
    M  =IF($A9='Raw data'!$A5,'Raw data'!H5,"Error")   <- as written in M9  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=33424
    O  =F9   <- as written in O9  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=59156
    P  =IF($A9='Raw data'!$A5,'Raw data'!I5,"Error")   <- as written in P9  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=22641
    R  =F9   <- as written in R9  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=59156
    S  =IF($A9='Raw data'!$A5,'Raw data'!J5,"Error")   <- as written in S9  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5085
[10] A="Hyderabad" | B="Yes"
    C,G  =IF($A10='Raw data'!$A6,'Raw data'!B6,"Error")   <- as written in C10  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=83930, G=57507
    D  =IF($A10='Raw data'!$A6,'Raw data'!E6,"Error")   <- as written in D10  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=61280
    E,H,K,N,Q,T  =D10/C10   <- as written in E10  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.7301322531, H=0.7399444144, K=0.6437762166, N=0.5471576726, Q=0.3740317558, T=0.08790756324
    F,J  =IF($A10='Raw data'!$A6,'Raw data'!C6,"Error")   <- as written in F10  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=77718, J=50033
    I  =F10   <- as written in I10  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=77718
    L  =F10   <- as written in L10  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=77718
    M  =IF($A10='Raw data'!$A6,'Raw data'!H6,"Error")   <- as written in M10  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=42524
    O  =F10   <- as written in O10  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=77718
    P  =IF($A10='Raw data'!$A6,'Raw data'!I6,"Error")   <- as written in P10  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=29069
    R  =F10   <- as written in R10  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=77718
    S  =IF($A10='Raw data'!$A6,'Raw data'!J6,"Error")   <- as written in S10  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=6832
[11] A="Jacobabad" | B="Yes"
    C,G  =IF($A11='Raw data'!$A7,'Raw data'!B7,"Error")   <- as written in C11  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=38277, G=24409
    D  =IF($A11='Raw data'!$A7,'Raw data'!E7,"Error")   <- as written in D11  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=26299
    E,H,K,N,Q,T  =D11/C11   <- as written in E11  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.6870705646, H=0.6885278271, K=0.5501114214, N=0.4582945474, Q=0.3466756932, T=0.07700770077
    F,J  =IF($A11='Raw data'!$A7,'Raw data'!C7,"Error")   <- as written in F11  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=35451, J=19502
    I  =F11   <- as written in I11  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=35451
    L  =F11   <- as written in L11  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=35451
    M  =IF($A11='Raw data'!$A7,'Raw data'!H7,"Error")   <- as written in M11  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=16247
    O  =F11   <- as written in O11  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=35451
    P  =IF($A11='Raw data'!$A7,'Raw data'!I7,"Error")   <- as written in P11  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=12290
    R  =F11   <- as written in R11  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=35451
    S  =IF($A11='Raw data'!$A7,'Raw data'!J7,"Error")   <- as written in S11  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=2730
[12] A="Jamshoro"
    C,G  =IF($A12='Raw data'!$A8,'Raw data'!B8,"Error")   <- as written in C12  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=38536, G=29540
    D  =IF($A12='Raw data'!$A8,'Raw data'!E8,"Error")   <- as written in D12  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=31501
    E,H,K,N,Q,T  =D12/C12   <- as written in E12  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8174434295, H=0.827868393, K=0.7343478505, N=0.6754666218, Q=0.4482652318, T=0.1022924724
    F,J  =IF($A12='Raw data'!$A8,'Raw data'!C8,"Error")   <- as written in F12  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=35682, J=26203
    I  =F12   <- as written in I12  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=35682
    L  =F12   <- as written in L12  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=35682
    M  =IF($A12='Raw data'!$A8,'Raw data'!H8,"Error")   <- as written in M12  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=24102
    O  =F12   <- as written in O12  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=35682
    P  =IF($A12='Raw data'!$A8,'Raw data'!I8,"Error")   <- as written in P12  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=15995
    R  =F12   <- as written in R12  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=35682
    S  =IF($A12='Raw data'!$A8,'Raw data'!J8,"Error")   <- as written in S12  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3650
[13] A="Kambar" | B="Yes"
    C,G  =IF($A13='Raw data'!$A9,'Raw data'!B9,"Error")   <- as written in C13  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=51033, G=31609
    D  =IF($A13='Raw data'!$A9,'Raw data'!E9,"Error")   <- as written in D13  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=33787
    E,H,K,N,Q,T  =D13/C13   <- as written in E13  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.6620618031, H=0.6688886067, K=0.5448408668, N=0.4523235145, Q=0.3328889453, T=0.07012866091
    F,J  =IF($A13='Raw data'!$A9,'Raw data'!C9,"Error")   <- as written in F13  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=47256, J=25747
    I  =F13   <- as written in I13  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=47256
    L  =F13   <- as written in L13  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=47256
    M  =IF($A13='Raw data'!$A9,'Raw data'!H9,"Error")   <- as written in M13  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=21375
    O  =F13   <- as written in O13  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=47256
    P  =IF($A13='Raw data'!$A9,'Raw data'!I9,"Error")   <- as written in P13  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=15731
    R  =F13   <- as written in R13  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=47256
    S  =IF($A13='Raw data'!$A9,'Raw data'!J9,"Error")   <- as written in S13  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3314
[14] A="Karachi Central" | B="Yes"
    C,G  =IF($A14='Raw data'!$A10,'Raw data'!B10,"Error")   <- as written in C14  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=115324, G=56914
    D  =IF($A14='Raw data'!$A10,'Raw data'!E10,"Error")   <- as written in D14  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=58652
    E,H,K,N,Q,T  =D14/C14   <- as written in E14  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.5085845097, H=0.5329225814, K=0.4691561482, N=0.4137046331, Q=0.2586332821, T=0.05627551594
    F,J  =IF($A14='Raw data'!$A10,'Raw data'!C10,"Error")   <- as written in F14  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=106796, J=50104
    I  =F14   <- as written in I14  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=106796
    L  =F14   <- as written in L14  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=106796
    M  =IF($A14='Raw data'!$A10,'Raw data'!H10,"Error")   <- as written in M14  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44182
    O  =F14   <- as written in O14  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=106796
    P  =IF($A14='Raw data'!$A10,'Raw data'!I10,"Error")   <- as written in P14  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=27621
    R  =F14   <- as written in R14  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=106796
    S  =IF($A14='Raw data'!$A10,'Raw data'!J10,"Error")   <- as written in S14  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=6010
[15] A="Karachi East" | B="Yes"
    C,G  =IF($A15='Raw data'!$A11,'Raw data'!B11,"Error")   <- as written in C15  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=99474, G=55355
    D  =IF($A15='Raw data'!$A11,'Raw data'!E11,"Error")   <- as written in D15  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=56625
    E,H,K,N,Q,T  =D15/C15   <- as written in E15  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.5692442246, H=0.6009336156, K=0.5152038213, N=0.4417738696, Q=0.2879227053, T=0.05820984639
    F,J  =IF($A15='Raw data'!$A11,'Raw data'!C11,"Error")   <- as written in F15  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=92115, J=47458
    I  =F15   <- as written in I15  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=92115
    L  =F15   <- as written in L15  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=92115
    M  =IF($A15='Raw data'!$A11,'Raw data'!H11,"Error")   <- as written in M15  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=40694
    O  =F15   <- as written in O15  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=92115
    P  =IF($A15='Raw data'!$A11,'Raw data'!I11,"Error")   <- as written in P15  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=26522
    R  =F15   <- as written in R15  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=92115
    S  =IF($A15='Raw data'!$A11,'Raw data'!J11,"Error")   <- as written in S15  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5362
[16] A="Karachi South"
    C,G  =IF($A16='Raw data'!$A12,'Raw data'!B12,"Error")   <- as written in C16  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=80860, G=38726
    D  =IF($A16='Raw data'!$A12,'Raw data'!E12,"Error")   <- as written in D16  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=42116
    E,H,K,N,Q,T  =D16/C16   <- as written in E16  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.5208508533, H=0.5171603323, K=0.4568387596, N=0.4170828771, Q=0.2448118373, T=0.05222884004
    F,J  =IF($A16='Raw data'!$A12,'Raw data'!C12,"Error")   <- as written in F16  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=74882, J=34209
    I  =F16   <- as written in I16  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=74882
    L  =F16   <- as written in L16  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=74882
    M  =IF($A16='Raw data'!$A12,'Raw data'!H12,"Error")   <- as written in M16  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=31232
    O  =F16   <- as written in O16  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=74882
    P  =IF($A16='Raw data'!$A12,'Raw data'!I12,"Error")   <- as written in P16  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=18332
    R  =F16   <- as written in R16  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=74882
    S  =IF($A16='Raw data'!$A12,'Raw data'!J12,"Error")   <- as written in S16  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3911
[17] A="Karachi West" | B="Yes"
    C,G  =IF($A17='Raw data'!$A13,'Raw data'!B13,"Error")   <- as written in C17  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=96910, G=57543
    D  =IF($A17='Raw data'!$A13,'Raw data'!E13,"Error")   <- as written in D17  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=62035
    E,H,K,N,Q,T  =D17/C17   <- as written in E17  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.6401300175, H=0.6412119321, K=0.5342151302, N=0.4816416131, Q=0.3128670284, T=0.04580960765
    F,J  =IF($A17='Raw data'!$A13,'Raw data'!C13,"Error")   <- as written in F17  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=89741, J=47941
    I  =F17   <- as written in I17  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=89741
    L  =F17   <- as written in L17  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=89741
    M  =IF($A17='Raw data'!$A13,'Raw data'!H13,"Error")   <- as written in M17  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=43223
    O  =F17   <- as written in O17  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=89741
    P  =IF($A17='Raw data'!$A13,'Raw data'!I13,"Error")   <- as written in P17  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=28077
    R  =F17   <- as written in R17  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=89741
    S  =IF($A17='Raw data'!$A13,'Raw data'!J13,"Error")   <- as written in S17  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=4111
[18] A="Kashmore"
    C,G  =IF($A18='Raw data'!$A14,'Raw data'!B14,"Error")   <- as written in C18  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=42002, G=35234
    D  =IF($A18='Raw data'!$A14,'Raw data'!E14,"Error")   <- as written in D18  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=38490
    E,H,K,N,Q,T  =D18/C18   <- as written in E18  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.9163849341, H=0.9058515014, K=0.6879627725, N=0.517019745, Q=0.4946266968, T=0.102658371
    F,J  =IF($A18='Raw data'!$A14,'Raw data'!C14,"Error")   <- as written in F18  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=38896, J=26759
    I  =F18   <- as written in I18  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=38896
    L  =F18   <- as written in L18  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=38896
    M  =IF($A18='Raw data'!$A14,'Raw data'!H14,"Error")   <- as written in M18  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=20110
    O  =F18   <- as written in O18  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=38896
    P  =IF($A18='Raw data'!$A14,'Raw data'!I14,"Error")   <- as written in P18  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=19239
    R  =F18   <- as written in R18  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=38896
    S  =IF($A18='Raw data'!$A14,'Raw data'!J14,"Error")   <- as written in S18  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3993
[19] A="Kemari"
    C,G  =IF($A19='Raw data'!$A15,'Raw data'!B15,"Error")   <- as written in C19  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=72206, G=37096
    D  =IF($A19='Raw data'!$A15,'Raw data'!E15,"Error")   <- as written in D19  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=38829
    E,H,K,N,Q,T  =D19/C19   <- as written in E19  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.5377530953, H=0.5547977985, K=0.46552704, N=0.4030868629, Q=0.2604241445, T=0.0453457765
    F,J  =IF($A19='Raw data'!$A15,'Raw data'!C15,"Error")   <- as written in F19  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=66864, J=31127
    I  =F19   <- as written in I19  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=66864
    L  =F19   <- as written in L19  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=66864
    M  =IF($A19='Raw data'!$A15,'Raw data'!H15,"Error")   <- as written in M19  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=26952
    O  =F19   <- as written in O19  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=66864
    P  =IF($A19='Raw data'!$A15,'Raw data'!I15,"Error")   <- as written in P19  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=17413
    R  =F19   <- as written in R19  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=66864
    S  =IF($A19='Raw data'!$A15,'Raw data'!J15,"Error")   <- as written in S19  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3032
[20] A="Khairpur"
    C,G  =IF($A20='Raw data'!$A16,'Raw data'!B16,"Error")   <- as written in C20  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=92422, G=85633
    D  =IF($A20='Raw data'!$A16,'Raw data'!E16,"Error")   <- as written in D20  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=87499
    E,H,K,N,Q,T  =D20/C20   <- as written in E20  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.9467334617, H=1.000642689, K=0.9585524317, N=0.91290986, Q=0.6495360957, T=0.1436467316
    F,J  =IF($A20='Raw data'!$A16,'Raw data'!C16,"Error")   <- as written in F20  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=85578, J=82031
    I  =F20   <- as written in I20  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=85578
    L  =F20   <- as written in L20  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=85578
    M  =IF($A20='Raw data'!$A16,'Raw data'!H16,"Error")   <- as written in M20  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=78125
    O  =F20   <- as written in O20  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=85578
    P  =IF($A20='Raw data'!$A16,'Raw data'!I16,"Error")   <- as written in P20  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=55586
    R  =F20   <- as written in R20  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=85578
    S  =IF($A20='Raw data'!$A16,'Raw data'!J16,"Error")   <- as written in S20  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=12293
[21] A="Korangi"
    C,G  =IF($A21='Raw data'!$A17,'Raw data'!B17,"Error")   <- as written in C21  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=81920, G=55185
    D  =IF($A21='Raw data'!$A17,'Raw data'!E17,"Error")   <- as written in D21  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=57232
    E,H,K,N,Q,T  =D21/C21   <- as written in E21  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.6986328125, H=0.7274968361, K=0.643653765, N=0.5819579203, Q=0.350743514, T=0.07946635731
    F,J  =IF($A21='Raw data'!$A17,'Raw data'!C17,"Error")   <- as written in F21  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=75856, J=48825
    I  =F21   <- as written in I21  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=75856
    L  =F21   <- as written in L21  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=75856
    M  =IF($A21='Raw data'!$A17,'Raw data'!H17,"Error")   <- as written in M21  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44145
    O  =F21   <- as written in O21  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=75856
    P  =IF($A21='Raw data'!$A17,'Raw data'!I17,"Error")   <- as written in P21  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=26606
    R  =F21   <- as written in R21  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=75856
    S  =IF($A21='Raw data'!$A17,'Raw data'!J17,"Error")   <- as written in S21  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=6028
[22] A="Larkana"
    C,G  =IF($A22='Raw data'!$A18,'Raw data'!B18,"Error")   <- as written in C22  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=58438, G=57422
    D  =IF($A22='Raw data'!$A18,'Raw data'!E18,"Error")   <- as written in D22  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=59931
    E,H,K,N,Q,T  =D22/C22   <- as written in E22  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=1.025548445, H=1.061130207, K=0.921443619, N=0.8008463614, Q=0.4796910227, T=0.1084377425
    F,J  =IF($A22='Raw data'!$A18,'Raw data'!C18,"Error")   <- as written in F22  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=54114, J=49863
    I  =F22   <- as written in I22  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=54114
    L  =F22   <- as written in L22  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=54114
    M  =IF($A22='Raw data'!$A18,'Raw data'!H18,"Error")   <- as written in M22  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=43337
    O  =F22   <- as written in O22  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=54114
    P  =IF($A22='Raw data'!$A18,'Raw data'!I18,"Error")   <- as written in P22  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=25958
    R  =F22   <- as written in R22  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=54114
    S  =IF($A22='Raw data'!$A18,'Raw data'!J18,"Error")   <- as written in S22  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5868
[23] A="Malir"
    C,G  =IF($A23='Raw data'!$A19,'Raw data'!B19,"Error")   <- as written in C23  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=73134, G=37277
    D  =IF($A23='Raw data'!$A19,'Raw data'!E19,"Error")   <- as written in D23  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=40613
    E,H,K,N,Q,T  =D23/C23   <- as written in E23  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.5553231055, H=0.5504252554, K=0.4509774969, N=0.3817848916, Q=0.243798358, T=0.04917016124
    F,J  =IF($A23='Raw data'!$A19,'Raw data'!C19,"Error")   <- as written in F23  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=67724, J=30542
    I  =F23   <- as written in I23  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=67724
    L  =F23   <- as written in L23  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=67724
    M  =IF($A23='Raw data'!$A19,'Raw data'!H19,"Error")   <- as written in M23  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=25856
    O  =F23   <- as written in O23  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=67724
    P  =IF($A23='Raw data'!$A19,'Raw data'!I19,"Error")   <- as written in P23  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=16511
    R  =F23   <- as written in R23  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=67724
    S  =IF($A23='Raw data'!$A19,'Raw data'!J19,"Error")   <- as written in S23  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3330
[24] A="Matiari"
    C,G  =IF($A24='Raw data'!$A20,'Raw data'!B20,"Error")   <- as written in C24  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=29564, G=16277
    D  =IF($A24='Raw data'!$A20,'Raw data'!E20,"Error")   <- as written in D24  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=16081
    E,H,K,N,Q,T  =D24/C24   <- as written in E24  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.5439385739, H=0.5945284535, K=0.5386441668, N=0.5437942874, Q=0.3750821828, T=0.08744247206
    F,J  =IF($A24='Raw data'!$A20,'Raw data'!C20,"Error")   <- as written in F24  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=27378, J=14747
    I  =F24   <- as written in I24  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=27378
    L  =F24   <- as written in L24  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=27378
    M  =IF($A24='Raw data'!$A20,'Raw data'!H20,"Error")   <- as written in M24  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=14888
    O  =F24   <- as written in O24  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=27378
    P  =IF($A24='Raw data'!$A20,'Raw data'!I20,"Error")   <- as written in P24  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=10269
    R  =F24   <- as written in R24  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=27378
    S  =IF($A24='Raw data'!$A20,'Raw data'!J20,"Error")   <- as written in S24  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=2394
[25] A="Mirpurkhas"
    C,G  =IF($A25='Raw data'!$A21,'Raw data'!B21,"Error")   <- as written in C25  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=57626, G=45758
    D  =IF($A25='Raw data'!$A21,'Raw data'!E21,"Error")   <- as written in D25  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=45257
    E,H,K,N,Q,T  =D25/C25   <- as written in E25  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.785357304, H=0.8575337331, K=0.7467203898, N=0.6459895052, Q=0.4685344828, T=0.1121251874
    F,J  =IF($A25='Raw data'!$A21,'Raw data'!C21,"Error")   <- as written in F25  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=53360, J=39845
    I  =F25   <- as written in I25  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=53360
    L  =F25   <- as written in L25  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=53360
    M  =IF($A25='Raw data'!$A21,'Raw data'!H21,"Error")   <- as written in M25  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=34470
    O  =F25   <- as written in O25  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=53360
    P  =IF($A25='Raw data'!$A21,'Raw data'!I21,"Error")   <- as written in P25  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=25001
    R  =F25   <- as written in R25  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=53360
    S  =IF($A25='Raw data'!$A21,'Raw data'!J21,"Error")   <- as written in S25  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5983
[26] A="Naushero Feroz"
    C,G  =IF($A26='Raw data'!$A22,'Raw data'!B22,"Error")   <- as written in C26  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=61782, G=52339
    D  =IF($A26='Raw data'!$A22,'Raw data'!E22,"Error")   <- as written in D26  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=53236
    E,H,K,N,Q,T  =D26/C26   <- as written in E26  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8616749215, H=0.9148895259, K=0.8622395469, N=0.7832470983, Q=0.5296287233, T=0.1640504825
    F,J  =IF($A26='Raw data'!$A22,'Raw data'!C22,"Error")   <- as written in F26  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=57208, J=49327
    I  =F26   <- as written in I26  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=57208
    L  =F26   <- as written in L26  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=57208
    M  =IF($A26='Raw data'!$A22,'Raw data'!H22,"Error")   <- as written in M26  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44808
    O  =F26   <- as written in O26  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=57208
    P  =IF($A26='Raw data'!$A22,'Raw data'!I22,"Error")   <- as written in P26  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=30299
    R  =F26   <- as written in R26  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=57208
    S  =IF($A26='Raw data'!$A22,'Raw data'!J22,"Error")   <- as written in S26  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=9385
[27] A="Sanghar"
    C,G  =IF($A27='Raw data'!$A23,'Raw data'!B23,"Error")   <- as written in C27  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=79066, G=61399
    D  =IF($A27='Raw data'!$A23,'Raw data'!E23,"Error")   <- as written in D27  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=59591
    E,H,K,N,Q,T  =D27/C27   <- as written in E27  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.7536867933, H=0.8386237605, K=0.7524517169, N=0.6359439451, Q=0.5157346956, T=0.1416942115
    F,J  =IF($A27='Raw data'!$A23,'Raw data'!C23,"Error")   <- as written in F27  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=73214, J=55090
    I  =F27   <- as written in I27  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=73214
    L  =F27   <- as written in L27  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=73214
    M  =IF($A27='Raw data'!$A23,'Raw data'!H23,"Error")   <- as written in M27  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=46560
    O  =F27   <- as written in O27  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=73214
    P  =IF($A27='Raw data'!$A23,'Raw data'!I23,"Error")   <- as written in P27  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=37759
    R  =F27   <- as written in R27  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=73214
    S  =IF($A27='Raw data'!$A23,'Raw data'!J23,"Error")   <- as written in S27  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=10374
[28] A="Shaheed Benazirabad"
    C,G  =IF($A28='Raw data'!$A24,'Raw data'!B24,"Error")   <- as written in C28  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=61568, G=48960
    D  =IF($A28='Raw data'!$A24,'Raw data'!E24,"Error")   <- as written in D28  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=51898
    E,H,K,N,Q,T  =D28/C28   <- as written in E28  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8429378898, H=0.858706328, K=0.8017223236, N=0.7501753894, Q=0.5463203311, T=0.1521853515
    F,J  =IF($A28='Raw data'!$A24,'Raw data'!C24,"Error")   <- as written in F28  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=57016, J=45711
    I  =F28   <- as written in I28  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=57016
    L  =F28   <- as written in L28  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=57016
    M  =IF($A28='Raw data'!$A24,'Raw data'!H24,"Error")   <- as written in M28  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=42772
    O  =F28   <- as written in O28  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=57016
    P  =IF($A28='Raw data'!$A24,'Raw data'!I24,"Error")   <- as written in P28  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=31149
    R  =F28   <- as written in R28  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=57016
    S  =IF($A28='Raw data'!$A24,'Raw data'!J24,"Error")   <- as written in S28  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=8677
[29] A="Shikarpur"
    C,G  =IF($A29='Raw data'!$A25,'Raw data'!B25,"Error")   <- as written in C29  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=46790, G=39259
    D  =IF($A29='Raw data'!$A25,'Raw data'!E25,"Error")   <- as written in D29  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=38900
    E,H,K,N,Q,T  =D29/C29   <- as written in E29  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8313742253, H=0.9061302682, K=0.7603517518, N=0.6649125237, Q=0.5389835203, T=0.1073950976
    F,J  =IF($A29='Raw data'!$A25,'Raw data'!C25,"Error")   <- as written in F29  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=43326, J=32943
    I  =F29   <- as written in I29  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=43326
    L  =F29   <- as written in L29  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=43326
    M  =IF($A29='Raw data'!$A25,'Raw data'!H25,"Error")   <- as written in M29  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=28808
    O  =F29   <- as written in O29  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=43326
    P  =IF($A29='Raw data'!$A25,'Raw data'!I25,"Error")   <- as written in P29  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=23352
    R  =F29   <- as written in R29  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=43326
    S  =IF($A29='Raw data'!$A25,'Raw data'!J25,"Error")   <- as written in S29  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=4653
[30] A="Sujawal" | B="Yes"
    C,G  =IF($A30='Raw data'!$A26,'Raw data'!B26,"Error")   <- as written in C30  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=30108, G=22356
    D  =IF($A30='Raw data'!$A26,'Raw data'!E26,"Error")   <- as written in D30  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=22495
    E,H,K,N,Q,T  =D30/C30   <- as written in E30  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.7471436163, H=0.8016351119, K=0.6937751004, N=0.5738668962, Q=0.3947934596, T=0.05690619621
    F,J  =IF($A30='Raw data'!$A26,'Raw data'!C26,"Error")   <- as written in F30  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=27888, J=19348
    I  =F30   <- as written in I30  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=27888
    L  =F30   <- as written in L30  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=27888
    M  =IF($A30='Raw data'!$A26,'Raw data'!H26,"Error")   <- as written in M30  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=16004
    O  =F30   <- as written in O30  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=27888
    P  =IF($A30='Raw data'!$A26,'Raw data'!I26,"Error")   <- as written in P30  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=11010
    R  =F30   <- as written in R30  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=27888
    S  =IF($A30='Raw data'!$A26,'Raw data'!J26,"Error")   <- as written in S30  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=1587
[31] A="Sukkur"
    C,G  =IF($A31='Raw data'!$A27,'Raw data'!B27,"Error")   <- as written in C31  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=57328, G=40539
    D  =IF($A31='Raw data'!$A27,'Raw data'!E27,"Error")   <- as written in D31  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=43173
    E,H,K,N,Q,T  =D31/C31   <- as written in E31  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.7530874965, H=0.7636476661, K=0.6332554723, N=0.5216064499, Q=0.382586746, T=0.07915457936
    F,J  =IF($A31='Raw data'!$A27,'Raw data'!C27,"Error")   <- as written in F31  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=53086, J=33617
    I  =F31   <- as written in I31  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=53086
    L  =F31   <- as written in L31  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=53086
    M  =IF($A31='Raw data'!$A27,'Raw data'!H27,"Error")   <- as written in M31  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=27690
    O  =F31   <- as written in O31  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=53086
    P  =IF($A31='Raw data'!$A27,'Raw data'!I27,"Error")   <- as written in P31  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=20310
    R  =F31   <- as written in R31  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=53086
    S  =IF($A31='Raw data'!$A27,'Raw data'!J27,"Error")   <- as written in S31  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=4202
[32] A="Tando Allahyar"
    C,G  =IF($A32='Raw data'!$A28,'Raw data'!B28,"Error")   <- as written in C32  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=32444, G=25475
    D  =IF($A32='Raw data'!$A28,'Raw data'!E28,"Error")   <- as written in D32  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=26440
    E,H,K,N,Q,T  =D32/C32   <- as written in E32  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8149426704, H=0.8479230462, K=0.7620822793, N=0.6803687924, Q=0.4525029956, T=0.1321728132
    F,J  =IF($A32='Raw data'!$A28,'Raw data'!C28,"Error")   <- as written in F32  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=30044, J=22896
    I  =F32   <- as written in I32  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=30044
    L  =F32   <- as written in L32  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=30044
    M  =IF($A32='Raw data'!$A28,'Raw data'!H28,"Error")   <- as written in M32  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=20441
    O  =F32   <- as written in O32  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=30044
    P  =IF($A32='Raw data'!$A28,'Raw data'!I28,"Error")   <- as written in P32  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=13595
    R  =F32   <- as written in R32  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=30044
    S  =IF($A32='Raw data'!$A28,'Raw data'!J28,"Error")   <- as written in S32  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3971
[33] A="Tando Muhammad Khan"
    C,G  =IF($A33='Raw data'!$A29,'Raw data'!B29,"Error")   <- as written in C33  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=26004, G=18180
    D  =IF($A33='Raw data'!$A29,'Raw data'!E29,"Error")   <- as written in D33  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=19732
    E,H,K,N,Q,T  =D33/C33   <- as written in E33  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.7588063375, H=0.7549206877, K=0.6863217341, N=0.6607009385, Q=0.491487418, T=0.1167261855
    F,J  =IF($A33='Raw data'!$A29,'Raw data'!C29,"Error")   <- as written in F33  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=24082, J=16528
    I  =F33   <- as written in I33  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=24082
    L  =F33   <- as written in L33  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=24082
    M  =IF($A33='Raw data'!$A29,'Raw data'!H29,"Error")   <- as written in M33  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=15911
    O  =F33   <- as written in O33  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=24082
    P  =IF($A33='Raw data'!$A29,'Raw data'!I29,"Error")   <- as written in P33  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=11836
    R  =F33   <- as written in R33  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=24082
    S  =IF($A33='Raw data'!$A29,'Raw data'!J29,"Error")   <- as written in S33  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=2811
[34] A="Tharparkar"
    C,G  =IF($A34='Raw data'!$A30,'Raw data'!B30,"Error")   <- as written in C34  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=64386, G=55001
    D  =IF($A34='Raw data'!$A30,'Raw data'!E30,"Error")   <- as written in D34  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=55872
    E,H,K,N,Q,T  =D34/C34   <- as written in E34  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8677662846, H=0.922525998, K=0.860382422, N=0.7992284468, Q=0.6372861456, T=0.1591747736
    F,J  =IF($A34='Raw data'!$A30,'Raw data'!C30,"Error")   <- as written in F34  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=59620, J=51296
    I  =F34   <- as written in I34  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=59620
    L  =F34   <- as written in L34  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=59620
    M  =IF($A34='Raw data'!$A30,'Raw data'!H30,"Error")   <- as written in M34  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=47650
    O  =F34   <- as written in O34  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=59620
    P  =IF($A34='Raw data'!$A30,'Raw data'!I30,"Error")   <- as written in P34  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=37995
    R  =F34   <- as written in R34  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=59620
    S  =IF($A34='Raw data'!$A30,'Raw data'!J30,"Error")   <- as written in S34  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=9490
[35] A="Thatta"
    C,G  =IF($A35='Raw data'!$A31,'Raw data'!B31,"Error")   <- as written in C35  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=37846, G=31402
    D  =IF($A35='Raw data'!$A31,'Raw data'!E31,"Error")   <- as written in D35  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=31842
    E,H,K,N,Q,T  =D35/C35   <- as written in E35  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8413570787, H=0.8959201141, K=0.7916405136, N=0.6667047076, Q=0.4540370899, T=0.09586305278
    F,J  =IF($A35='Raw data'!$A31,'Raw data'!C31,"Error")   <- as written in F35  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=35050, J=27747
    I  =F35   <- as written in I35  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=35050
    L  =F35   <- as written in L35  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=35050
    M  =IF($A35='Raw data'!$A31,'Raw data'!H31,"Error")   <- as written in M35  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=23368
    O  =F35   <- as written in O35  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=35050
    P  =IF($A35='Raw data'!$A31,'Raw data'!I31,"Error")   <- as written in P35  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=15914
    R  =F35   <- as written in R35  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=35050
    S  =IF($A35='Raw data'!$A31,'Raw data'!J31,"Error")   <- as written in S35  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3360
[36] A="Umerkot"
    C,G  =IF($A36='Raw data'!$A32,'Raw data'!B32,"Error")   <- as written in C36  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=41392, G=34885
    D  =IF($A36='Raw data'!$A32,'Raw data'!E32,"Error")   <- as written in D36  (pattern 2 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: D=34122
    E,H,K,N,Q,T  =D36/C36   <- as written in E36  (pattern 3 of 11 in this row)  fmt 0.0%
        values: E=0.8243621956, H=0.910075133, K=0.8022800793, N=0.6925023479, Q=0.4977564437, T=0.1536836064
    F,J  =IF($A36='Raw data'!$A32,'Raw data'!C32,"Error")   <- as written in F36  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=38332, J=30753
    I  =F36   <- as written in I36  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: I=38332
    L  =F36   <- as written in L36  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=38332
    M  =IF($A36='Raw data'!$A32,'Raw data'!H32,"Error")   <- as written in M36  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=26545
    O  =F36   <- as written in O36  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=38332
    P  =IF($A36='Raw data'!$A32,'Raw data'!I32,"Error")   <- as written in P36  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=19080
    R  =F36   <- as written in R36  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=38332
    S  =IF($A36='Raw data'!$A32,'Raw data'!J32,"Error")   <- as written in S36  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5891
[37] A="Total"
    C:D,F:G,I:J,L:M,O:P,R:S  =SUM(C7:C36)   <- as written in C37  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=1842798, D=1363324, F=1706469, G=1318524, I=1706469, J=1163109, L=1700323, M=1029758, O=1706469, P=721561, R=1706469, S=164670
    E,H,K,N,Q,T  =D37/C37   <- as written in E37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.7398119599, H=0.7726621462, K=0.6815881214, N=0.6056249313, Q=0.4228386217, T=0.0964975045
[39] A="Averages by high risk vs. non high risk"
[40] A="High risk"
    C:D,F:G,I:J,L:M,O:P,R:S  =SUMIF($B7:$B36,"Yes",C7:C36)   <- as written in C40  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=515056, D=321173, F=476965, G=305693, I=476965, J=260133, L=476965, M=224249, O=476965, P=150320, R=476965, S=29946
    E,H,K,N,Q,T  =D40/C40   <- as written in E40  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: E=0.6235690876, H=0.6409128552, K=0.5453922196, N=0.4701581877, Q=0.3151593932, T=0.06278448104
[41] A="Non high risk"
    C:D,F:G,I:J,L:M,O:P,R:S  =SUMIF($B7:$B36,"",C7:C36)   <- as written in C41  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1327742, D=1042151, F=1229504, G=1012831, I=1229504, J=902976, L=1223358, M=805509, O=1229504, P=571241, R=1229504, S=134724
    E,H,K,N,Q,T  =D41/C41   <- as written in E41  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: E=0.7849047481, H=0.8237720251, K=0.7344229868, N=0.658440947, Q=0.4646109325, T=0.109575894
[42] A="Sum check"
    C:D,F:G,I:J,L:M,O:P,R:S  =IF(C40+C41=SUM(C7:C36),"Good","Error")   <- as written in C42  fmt #,##0
        values: C=Good, D=Good, F=Good, G=Good, I=Good, J=Good, L=Good, M=Good, O=Good, P=Good, R=Good, S=Good
    E,H,K,N,Q  EMPTY (no value, no formula)
[43] A="Share of cohort in high risk"
    C,F,I,L,O,R  =C40/(C40+C41)   <- as written in C43  fmt 0.00%
        values: C=0.2794967218, F=0.2795040519, I=0.2795040519, L=0.2805143493, O=0.2795040519, R=0.2795040519
    D:E,G:H,J:K,M:N,P:Q  EMPTY (no value, no formula)
[44] A="Sindh average"
    C:T  =C37   <- as written in C44  fmt #,##0
        values: C=1842798, D=1363324, E=0.7398119599, F=1706469, G=1318524, H=0.7726621462, I=1706469, J=1163109, K=0.6815881214, L=1700323, M=1029758, N=0.6056249313, O=1706469, P=721561, Q=0.4228386217, R=1706469, S=164670, T=0.0964975045
[46] A="Input into CEA"
[48] A="All infants"
[49] B="High coverage" | C="Low coverage"
[50] A="BCG"
    B  =E41   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.7849047481
    C  =E40   <- as written in C50  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.6235690876
[51] A="PCV1"
    B  =H41   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.8237720251
    C  =H40   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.6409128552
[52] A="PCV2"
    B  =K41   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.7344229868
    C  =K40   <- as written in C52  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.5453922196
[53] A="PCV3"
    B  =N41   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.658440947
    C  =N40   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.4701581877
[54] A="MCV1"
    B  =Q41   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.4646109325
    C  =Q40   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.3151593932
[55] A="MCV2"
    B  =T41   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.109575894
    C  =T40   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.06278448104
[58] A="*Note: Kemari was officially separated from Karachi West in Jan 2021."
```
