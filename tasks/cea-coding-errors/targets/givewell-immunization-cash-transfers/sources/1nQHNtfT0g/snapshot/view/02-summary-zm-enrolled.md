# Summary_ZM enrolled

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Table 1: Baseline rate Cumulative crude vaccination coverage in 1-year birth cohort against enrolled in ZM-EIR in Sindh, for 30 districts"
[2] A="Nov 1, 2020 - Apr 30, 2022 for 23 non-intervention (high coverage)districts"
[3] A="Aug 1, 2020-Jul 31, 2022 for 7 intervention (low coverage) districts covering visits up to one month before the roll-out of each district"
[5] A="District" | B="Targeted?" | C="BCG" | F="Penta-1" | I="Penta-2" | L="Penta-3" | O="Measles-1" | R="Measles-2"
[6] C="Children enrolled" | D="Number vaccinated" | E="%vaccinated" | F="Children enrolled" | G="Number vaccinated" | H="%vaccinated" | I="Children enrolled" | J="Number vaccinated" | K="%vaccinated" | L="Children enrolled" | M="Number vaccinated" | N="%vaccinated" | O="Children enrolled" | P="Number vaccinated" | Q="%vaccinated" | R="Children enrolled" | S="Number vaccinated" | T="%vaccinated"
[7] A="Badin"
    C:D  =IF($A7='Raw data'!$A3,'Raw data'!D3,"Error")   <- as written in C7  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=64430, D=59129
    E,H,K,N,Q,T  =D7/C7   <- as written in E7  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.9177246624, H=0.9054167313, K=0.7965388794, N=0.6848983393, Q=0.515365513, T=0.1097314915
    F,I  =C7   <- as written in F7  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=64430, I=64430
    G  =IF($A7='Raw data'!$A3,'Raw data'!F3,"Error")   <- as written in G7  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=58336
    J  =IF($A7='Raw data'!$A3,'Raw data'!G3,"Error")   <- as written in J7  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=51321
    L  =F7   <- as written in L7  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=64430
    M  =IF($A7='Raw data'!$A3,'Raw data'!H3,"Error")   <- as written in M7  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44128
    O  =F7   <- as written in O7  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=64430
    P  =IF($A7='Raw data'!$A3,'Raw data'!I3,"Error")   <- as written in P7  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=33205
    R  =F7   <- as written in R7  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=64430
    S  =IF($A7='Raw data'!$A3,'Raw data'!J3,"Error")   <- as written in S7  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=7070
[8] A="Dadu"
    C:D  =IF($A8='Raw data'!$A4,'Raw data'!D4,"Error")   <- as written in C8  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=70381, D=67579
    E,H,K,N,Q,T  =D8/C8   <- as written in E8  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.960188119, H=0.9506827127, K=0.907631321, N=0.8551597732, Q=0.6137451869, T=0.1317543087
    F,I  =C8   <- as written in F8  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=70381, I=70381
    G  =IF($A8='Raw data'!$A4,'Raw data'!F4,"Error")   <- as written in G8  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=66910
    J  =IF($A8='Raw data'!$A4,'Raw data'!G4,"Error")   <- as written in J8  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=63880
    L  =F8   <- as written in L8  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=70381
    M  =IF($A8='Raw data'!$A4,'Raw data'!H4,"Error")   <- as written in M8  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=60187
    O  =F8   <- as written in O8  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=70381
    P  =IF($A8='Raw data'!$A4,'Raw data'!I4,"Error")   <- as written in P8  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=43196
    R  =F8   <- as written in R8  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=70381
    S  =IF($A8='Raw data'!$A4,'Raw data'!J4,"Error")   <- as written in S8  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=9273
[9] A="Ghotki"
    C:D  =IF($A9='Raw data'!$A5,'Raw data'!D5,"Error")   <- as written in C9  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=53465, D=43088
    E,H,K,N,Q,T  =D9/C9   <- as written in E9  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8059104087, H=0.7855232395, K=0.7054334611, N=0.6251566445, Q=0.4234733003, T=0.09510894978
    F,I  =C9   <- as written in F9  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=53465, I=53465
    G  =IF($A9='Raw data'!$A5,'Raw data'!F5,"Error")   <- as written in G9  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=41998
    J  =IF($A9='Raw data'!$A5,'Raw data'!G5,"Error")   <- as written in J9  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=37716
    L  =F9   <- as written in L9  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=53465
    M  =IF($A9='Raw data'!$A5,'Raw data'!H5,"Error")   <- as written in M9  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=33424
    O  =F9   <- as written in O9  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=53465
    P  =IF($A9='Raw data'!$A5,'Raw data'!I5,"Error")   <- as written in P9  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=22641
    R  =F9   <- as written in R9  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=53465
    S  =IF($A9='Raw data'!$A5,'Raw data'!J5,"Error")   <- as written in S9  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5085
[10] A="Hyderabad" | B="Yes"
    C:D  =IF($A10='Raw data'!$A6,'Raw data'!D6,"Error")   <- as written in C10  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=66417, D=61280
    E,H,K,N,Q,T  =D10/C10   <- as written in E10  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.9226553443, H=0.8658475993, K=0.7533161691, N=0.6402577653, Q=0.4376740895, T=0.1028652303
    F,I  =C10   <- as written in F10  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=66417, I=66417
    G  =IF($A10='Raw data'!$A6,'Raw data'!F6,"Error")   <- as written in G10  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=57507
    J  =IF($A10='Raw data'!$A6,'Raw data'!G6,"Error")   <- as written in J10  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=50033
    L  =F10   <- as written in L10  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=66417
    M  =IF($A10='Raw data'!$A6,'Raw data'!H6,"Error")   <- as written in M10  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=42524
    O  =F10   <- as written in O10  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=66417
    P  =IF($A10='Raw data'!$A6,'Raw data'!I6,"Error")   <- as written in P10  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=29069
    R  =F10   <- as written in R10  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=66417
    S  =IF($A10='Raw data'!$A6,'Raw data'!J6,"Error")   <- as written in S10  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=6832
[11] A="Jacobabad" | B="Yes"
    C:D  =IF($A11='Raw data'!$A7,'Raw data'!D7,"Error")   <- as written in C11  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=35596, D=26299
    E,H,K,N,Q,T  =D11/C11   <- as written in E11  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.7388189684, H=0.685723115, K=0.5478705473, N=0.4564276885, Q=0.3452635128, T=0.07669401056
    F,I  =C11   <- as written in F11  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=35596, I=35596
    G  =IF($A11='Raw data'!$A7,'Raw data'!F7,"Error")   <- as written in G11  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=24409
    J  =IF($A11='Raw data'!$A7,'Raw data'!G7,"Error")   <- as written in J11  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=19502
    L  =F11   <- as written in L11  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=35596
    M  =IF($A11='Raw data'!$A7,'Raw data'!H7,"Error")   <- as written in M11  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=16247
    O  =F11   <- as written in O11  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=35596
    P  =IF($A11='Raw data'!$A7,'Raw data'!I7,"Error")   <- as written in P11  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=12290
    R  =F11   <- as written in R11  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=35596
    S  =IF($A11='Raw data'!$A7,'Raw data'!J7,"Error")   <- as written in S11  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=2730
[12] A="Jamshoro"
    C:D  =IF($A12='Raw data'!$A8,'Raw data'!D8,"Error")   <- as written in C12  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=36646, D=31501
    E,H,K,N,Q,T  =D12/C12   <- as written in E12  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8596026851, H=0.8060907057, K=0.7150302898, N=0.6576979752, Q=0.4364732849, T=0.09960159363
    F,I  =C12   <- as written in F12  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=36646, I=36646
    G  =IF($A12='Raw data'!$A8,'Raw data'!F8,"Error")   <- as written in G12  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=29540
    J  =IF($A12='Raw data'!$A8,'Raw data'!G8,"Error")   <- as written in J12  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=26203
    L  =F12   <- as written in L12  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=36646
    M  =IF($A12='Raw data'!$A8,'Raw data'!H8,"Error")   <- as written in M12  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=24102
    O  =F12   <- as written in O12  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=36646
    P  =IF($A12='Raw data'!$A8,'Raw data'!I8,"Error")   <- as written in P12  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=15995
    R  =F12   <- as written in R12  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=36646
    S  =IF($A12='Raw data'!$A8,'Raw data'!J8,"Error")   <- as written in S12  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3650
[13] A="Kambar" | B="Yes"
    C:D  =IF($A13='Raw data'!$A9,'Raw data'!D9,"Error")   <- as written in C13  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=41182, D=33787
    E,H,K,N,Q,T  =D13/C13   <- as written in E13  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8204312564, H=0.7675440727, K=0.6252003302, N=0.5190374435, Q=0.381987276, T=0.0804720509
    F,I  =C13   <- as written in F13  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=41182, I=41182
    G  =IF($A13='Raw data'!$A9,'Raw data'!F9,"Error")   <- as written in G13  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=31609
    J  =IF($A13='Raw data'!$A9,'Raw data'!G9,"Error")   <- as written in J13  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=25747
    L  =F13   <- as written in L13  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=41182
    M  =IF($A13='Raw data'!$A9,'Raw data'!H9,"Error")   <- as written in M13  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=21375
    O  =F13   <- as written in O13  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=41182
    P  =IF($A13='Raw data'!$A9,'Raw data'!I9,"Error")   <- as written in P13  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=15731
    R  =F13   <- as written in R13  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=41182
    S  =IF($A13='Raw data'!$A9,'Raw data'!J9,"Error")   <- as written in S13  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3314
[14] A="Karachi Central" | B="Yes"
    C:D  =IF($A14='Raw data'!$A10,'Raw data'!D10,"Error")   <- as written in C14  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=72516, D=58652
    E,H,K,N,Q,T  =D14/C14   <- as written in E14  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8088146064, H=0.7848474819, K=0.6909371725, N=0.6092724364, Q=0.3808952507, T=0.08287826135
    F,I  =C14   <- as written in F14  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=72516, I=72516
    G  =IF($A14='Raw data'!$A10,'Raw data'!F10,"Error")   <- as written in G14  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=56914
    J  =IF($A14='Raw data'!$A10,'Raw data'!G10,"Error")   <- as written in J14  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=50104
    L  =F14   <- as written in L14  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=72516
    M  =IF($A14='Raw data'!$A10,'Raw data'!H10,"Error")   <- as written in M14  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44182
    O  =F14   <- as written in O14  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=72516
    P  =IF($A14='Raw data'!$A10,'Raw data'!I10,"Error")   <- as written in P14  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=27621
    R  =F14   <- as written in R14  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=72516
    S  =IF($A14='Raw data'!$A10,'Raw data'!J10,"Error")   <- as written in S14  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=6010
[15] A="Karachi East" | B="Yes"
    C:D  =IF($A15='Raw data'!$A11,'Raw data'!D11,"Error")   <- as written in C15  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=69845, D=56625
    E,H,K,N,Q,T  =D15/C15   <- as written in E15  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8107237454, H=0.7925406257, K=0.6794759825, N=0.582632973, Q=0.3797265373, T=0.07676999069
    F,I  =C15   <- as written in F15  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=69845, I=69845
    G  =IF($A15='Raw data'!$A11,'Raw data'!F11,"Error")   <- as written in G15  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=55355
    J  =IF($A15='Raw data'!$A11,'Raw data'!G11,"Error")   <- as written in J15  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=47458
    L  =F15   <- as written in L15  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=69845
    M  =IF($A15='Raw data'!$A11,'Raw data'!H11,"Error")   <- as written in M15  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=40694
    O  =F15   <- as written in O15  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=69845
    P  =IF($A15='Raw data'!$A11,'Raw data'!I11,"Error")   <- as written in P15  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=26522
    R  =F15   <- as written in R15  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=69845
    S  =IF($A15='Raw data'!$A11,'Raw data'!J11,"Error")   <- as written in S15  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5362
[16] A="Karachi South"
    C:D  =IF($A16='Raw data'!$A12,'Raw data'!D12,"Error")   <- as written in C16  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=51093, D=42116
    E,H,K,N,Q,T  =D16/C16   <- as written in E16  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8243007848, H=0.7579511871, K=0.6695437731, N=0.6112774744, Q=0.358796704, T=0.07654668937
    F,I  =C16   <- as written in F16  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=51093, I=51093
    G  =IF($A16='Raw data'!$A12,'Raw data'!F12,"Error")   <- as written in G16  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=38726
    J  =IF($A16='Raw data'!$A12,'Raw data'!G12,"Error")   <- as written in J16  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=34209
    L  =F16   <- as written in L16  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=51093
    M  =IF($A16='Raw data'!$A12,'Raw data'!H12,"Error")   <- as written in M16  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=31232
    O  =F16   <- as written in O16  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=51093
    P  =IF($A16='Raw data'!$A12,'Raw data'!I12,"Error")   <- as written in P16  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=18332
    R  =F16   <- as written in R16  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=51093
    S  =IF($A16='Raw data'!$A12,'Raw data'!J12,"Error")   <- as written in S16  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3911
[17] A="Karachi West" | B="Yes"
    C:D  =IF($A17='Raw data'!$A13,'Raw data'!D13,"Error")   <- as written in C17  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=73140, D=62035
    E,H,K,N,Q,T  =D17/C17   <- as written in E17  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8481678972, H=0.7867514356, K=0.6554689636, N=0.5909625376, Q=0.3838802297, T=0.05620727372
    F,I  =C17   <- as written in F17  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=73140, I=73140
    G  =IF($A17='Raw data'!$A13,'Raw data'!F13,"Error")   <- as written in G17  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=57543
    J  =IF($A17='Raw data'!$A13,'Raw data'!G13,"Error")   <- as written in J17  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=47941
    L  =F17   <- as written in L17  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=73140
    M  =IF($A17='Raw data'!$A13,'Raw data'!H13,"Error")   <- as written in M17  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=43223
    O  =F17   <- as written in O17  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=73140
    P  =IF($A17='Raw data'!$A13,'Raw data'!I13,"Error")   <- as written in P17  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=28077
    R  =F17   <- as written in R17  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=73140
    S  =IF($A17='Raw data'!$A13,'Raw data'!J13,"Error")   <- as written in S17  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=4111
[18] A="Kashmore"
    C:D  =IF($A18='Raw data'!$A14,'Raw data'!D14,"Error")   <- as written in C18  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=45820, D=38490
    E,H,K,N,Q,T  =D18/C18   <- as written in E18  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8400261894, H=0.7689655172, K=0.5840026189, N=0.4388913138, Q=0.4198821475, T=0.08714535137
    F,I  =C18   <- as written in F18  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=45820, I=45820
    G  =IF($A18='Raw data'!$A14,'Raw data'!F14,"Error")   <- as written in G18  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=35234
    J  =IF($A18='Raw data'!$A14,'Raw data'!G14,"Error")   <- as written in J18  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=26759
    L  =F18   <- as written in L18  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=45820
    M  =IF($A18='Raw data'!$A14,'Raw data'!H14,"Error")   <- as written in M18  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=20110
    O  =F18   <- as written in O18  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=45820
    P  =IF($A18='Raw data'!$A14,'Raw data'!I14,"Error")   <- as written in P18  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=19239
    R  =F18   <- as written in R18  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=45820
    S  =IF($A18='Raw data'!$A14,'Raw data'!J14,"Error")   <- as written in S18  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3993
[19] A="Kemari"
    C:D  =IF($A19='Raw data'!$A15,'Raw data'!D15,"Error")   <- as written in C19  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=47372, D=38829
    E,H,K,N,Q,T  =D19/C19   <- as written in E19  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8196614034, H=0.7830786118, K=0.6570759098, N=0.5689436798, Q=0.3675800051, T=0.06400405303
    F,I  =C19   <- as written in F19  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=47372, I=47372
    G  =IF($A19='Raw data'!$A15,'Raw data'!F15,"Error")   <- as written in G19  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=37096
    J  =IF($A19='Raw data'!$A15,'Raw data'!G15,"Error")   <- as written in J19  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=31127
    L  =F19   <- as written in L19  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=47372
    M  =IF($A19='Raw data'!$A15,'Raw data'!H15,"Error")   <- as written in M19  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=26952
    O  =F19   <- as written in O19  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=47372
    P  =IF($A19='Raw data'!$A15,'Raw data'!I15,"Error")   <- as written in P19  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=17413
    R  =F19   <- as written in R19  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=47372
    S  =IF($A19='Raw data'!$A15,'Raw data'!J15,"Error")   <- as written in S19  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3032
[20] A="Khairpur"
    C:D  =IF($A20='Raw data'!$A16,'Raw data'!D16,"Error")   <- as written in C20  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=94606, D=87499
    E,H,K,N,Q,T  =D20/C20   <- as written in E20  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.9248779147, H=0.9051540071, K=0.867080312, N=0.8257932901, Q=0.5875525865, T=0.1299389045
    F,I  =C20   <- as written in F20  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=94606, I=94606
    G  =IF($A20='Raw data'!$A16,'Raw data'!F16,"Error")   <- as written in G20  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=85633
    J  =IF($A20='Raw data'!$A16,'Raw data'!G16,"Error")   <- as written in J20  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=82031
    L  =F20   <- as written in L20  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=94606
    M  =IF($A20='Raw data'!$A16,'Raw data'!H16,"Error")   <- as written in M20  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=78125
    O  =F20   <- as written in O20  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=94606
    P  =IF($A20='Raw data'!$A16,'Raw data'!I16,"Error")   <- as written in P20  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=55586
    R  =F20   <- as written in R20  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=94606
    S  =IF($A20='Raw data'!$A16,'Raw data'!J16,"Error")   <- as written in S20  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=12293
[21] A="Korangi"
    C:D  =IF($A21='Raw data'!$A17,'Raw data'!D17,"Error")   <- as written in C21  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=65098, D=57232
    E,H,K,N,Q,T  =D21/C21   <- as written in E21  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8791667947, H=0.8477218962, K=0.7500230422, N=0.6781314326, Q=0.4087068727, T=0.09259885096
    F,I  =C21   <- as written in F21  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=65098, I=65098
    G  =IF($A21='Raw data'!$A17,'Raw data'!F17,"Error")   <- as written in G21  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=55185
    J  =IF($A21='Raw data'!$A17,'Raw data'!G17,"Error")   <- as written in J21  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=48825
    L  =F21   <- as written in L21  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=65098
    M  =IF($A21='Raw data'!$A17,'Raw data'!H17,"Error")   <- as written in M21  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44145
    O  =F21   <- as written in O21  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=65098
    P  =IF($A21='Raw data'!$A17,'Raw data'!I17,"Error")   <- as written in P21  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=26606
    R  =F21   <- as written in R21  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=65098
    S  =IF($A21='Raw data'!$A17,'Raw data'!J17,"Error")   <- as written in S21  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=6028
[22] A="Larkana"
    C:D  =IF($A22='Raw data'!$A18,'Raw data'!D18,"Error")   <- as written in C22  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=67273, D=59931
    E,H,K,N,Q,T  =D22/C22   <- as written in E22  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8908626046, H=0.8535668099, K=0.7412037519, N=0.644196037, Q=0.3858605979, T=0.08722667341
    F,I  =C22   <- as written in F22  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=67273, I=67273
    G  =IF($A22='Raw data'!$A18,'Raw data'!F18,"Error")   <- as written in G22  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=57422
    J  =IF($A22='Raw data'!$A18,'Raw data'!G18,"Error")   <- as written in J22  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=49863
    L  =F22   <- as written in L22  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=67273
    M  =IF($A22='Raw data'!$A18,'Raw data'!H18,"Error")   <- as written in M22  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=43337
    O  =F22   <- as written in O22  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=67273
    P  =IF($A22='Raw data'!$A18,'Raw data'!I18,"Error")   <- as written in P22  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=25958
    R  =F22   <- as written in R22  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=67273
    S  =IF($A22='Raw data'!$A18,'Raw data'!J18,"Error")   <- as written in S22  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5868
[23] A="Malir"
    C:D  =IF($A23='Raw data'!$A19,'Raw data'!D19,"Error")   <- as written in C23  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=49930, D=40613
    E,H,K,N,Q,T  =D23/C23   <- as written in E23  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8133987583, H=0.7465852193, K=0.6116963749, N=0.517844983, Q=0.3306829561, T=0.06669337072
    F,I  =C23   <- as written in F23  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=49930, I=49930
    G  =IF($A23='Raw data'!$A19,'Raw data'!F19,"Error")   <- as written in G23  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=37277
    J  =IF($A23='Raw data'!$A19,'Raw data'!G19,"Error")   <- as written in J23  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=30542
    L  =F23   <- as written in L23  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=49930
    M  =IF($A23='Raw data'!$A19,'Raw data'!H19,"Error")   <- as written in M23  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=25856
    O  =F23   <- as written in O23  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=49930
    P  =IF($A23='Raw data'!$A19,'Raw data'!I19,"Error")   <- as written in P23  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=16511
    R  =F23   <- as written in R23  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=49930
    S  =IF($A23='Raw data'!$A19,'Raw data'!J19,"Error")   <- as written in S23  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3330
[24] A="Matiari"
    C:D  =IF($A24='Raw data'!$A20,'Raw data'!D20,"Error")   <- as written in C24  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=25837, D=16081
    E,H,K,N,Q,T  =D24/C24   <- as written in E24  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.6224019817, H=0.6299880017, K=0.5707706003, N=0.5762278902, Q=0.3974532647, T=0.09265781631
    F,I  =C24   <- as written in F24  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=25837, I=25837
    G  =IF($A24='Raw data'!$A20,'Raw data'!F20,"Error")   <- as written in G24  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=16277
    J  =IF($A24='Raw data'!$A20,'Raw data'!G20,"Error")   <- as written in J24  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=14747
    L  =F24   <- as written in L24  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=25837
    M  =IF($A24='Raw data'!$A20,'Raw data'!H20,"Error")   <- as written in M24  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=14888
    O  =F24   <- as written in O24  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=25837
    P  =IF($A24='Raw data'!$A20,'Raw data'!I20,"Error")   <- as written in P24  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=10269
    R  =F24   <- as written in R24  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=25837
    S  =IF($A24='Raw data'!$A20,'Raw data'!J20,"Error")   <- as written in S24  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=2394
[25] A="Mirpurkhas"
    C:D  =IF($A25='Raw data'!$A21,'Raw data'!D21,"Error")   <- as written in C25  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=54273, D=45257
    E,H,K,N,Q,T  =D25/C25   <- as written in E25  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8338768817, H=0.8431079911, K=0.7341587898, N=0.6351224366, Q=0.4606526265, T=0.110238977
    F,I  =C25   <- as written in F25  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=54273, I=54273
    G  =IF($A25='Raw data'!$A21,'Raw data'!F21,"Error")   <- as written in G25  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=45758
    J  =IF($A25='Raw data'!$A21,'Raw data'!G21,"Error")   <- as written in J25  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=39845
    L  =F25   <- as written in L25  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=54273
    M  =IF($A25='Raw data'!$A21,'Raw data'!H21,"Error")   <- as written in M25  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=34470
    O  =F25   <- as written in O25  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=54273
    P  =IF($A25='Raw data'!$A21,'Raw data'!I21,"Error")   <- as written in P25  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=25001
    R  =F25   <- as written in R25  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=54273
    S  =IF($A25='Raw data'!$A21,'Raw data'!J21,"Error")   <- as written in S25  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5983
[26] A="Naushero Feroz"
    C:D  =IF($A26='Raw data'!$A22,'Raw data'!D22,"Error")   <- as written in C26  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=57631, D=53236
    E,H,K,N,Q,T  =D26/C26   <- as written in E26  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.9237389599, H=0.90817442, K=0.8559108813, N=0.7774982214, Q=0.5257413545, T=0.1628463848
    F,I  =C26   <- as written in F26  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=57631, I=57631
    G  =IF($A26='Raw data'!$A22,'Raw data'!F22,"Error")   <- as written in G26  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=52339
    J  =IF($A26='Raw data'!$A22,'Raw data'!G22,"Error")   <- as written in J26  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=49327
    L  =F26   <- as written in L26  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=57631
    M  =IF($A26='Raw data'!$A22,'Raw data'!H22,"Error")   <- as written in M26  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=44808
    O  =F26   <- as written in O26  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=57631
    P  =IF($A26='Raw data'!$A22,'Raw data'!I22,"Error")   <- as written in P26  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=30299
    R  =F26   <- as written in R26  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=57631
    S  =IF($A26='Raw data'!$A22,'Raw data'!J22,"Error")   <- as written in S26  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=9385
[27] A="Sanghar"
    C:D  =IF($A27='Raw data'!$A23,'Raw data'!D23,"Error")   <- as written in C27  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=72122, D=59591
    E,H,K,N,Q,T  =D27/C27   <- as written in E27  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8262527384, H=0.8513213721, K=0.7638445967, N=0.6455727795, Q=0.5235434403, T=0.1438396051
    F,I  =C27   <- as written in F27  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=72122, I=72122
    G  =IF($A27='Raw data'!$A23,'Raw data'!F23,"Error")   <- as written in G27  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=61399
    J  =IF($A27='Raw data'!$A23,'Raw data'!G23,"Error")   <- as written in J27  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=55090
    L  =F27   <- as written in L27  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=72122
    M  =IF($A27='Raw data'!$A23,'Raw data'!H23,"Error")   <- as written in M27  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=46560
    O  =F27   <- as written in O27  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=72122
    P  =IF($A27='Raw data'!$A23,'Raw data'!I23,"Error")   <- as written in P27  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=37759
    R  =F27   <- as written in R27  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=72122
    S  =IF($A27='Raw data'!$A23,'Raw data'!J23,"Error")   <- as written in S27  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=10374
[28] A="Shaheed Benazirabad"
    C:D  =IF($A28='Raw data'!$A24,'Raw data'!D24,"Error")   <- as written in C28  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=57367, D=51898
    E,H,K,N,Q,T  =D28/C28   <- as written in E28  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.9046664459, H=0.8534523332, K=0.7968169854, N=0.7455854411, Q=0.5429776701, T=0.1512542054
    F,I  =C28   <- as written in F28  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=57367, I=57367
    G  =IF($A28='Raw data'!$A24,'Raw data'!F24,"Error")   <- as written in G28  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=48960
    J  =IF($A28='Raw data'!$A24,'Raw data'!G24,"Error")   <- as written in J28  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=45711
    L  =F28   <- as written in L28  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=57367
    M  =IF($A28='Raw data'!$A24,'Raw data'!H24,"Error")   <- as written in M28  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=42772
    O  =F28   <- as written in O28  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=57367
    P  =IF($A28='Raw data'!$A24,'Raw data'!I24,"Error")   <- as written in P28  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=31149
    R  =F28   <- as written in R28  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=57367
    S  =IF($A28='Raw data'!$A24,'Raw data'!J24,"Error")   <- as written in S28  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=8677
[29] A="Shikarpur"
    C:D  =IF($A29='Raw data'!$A25,'Raw data'!D25,"Error")   <- as written in C29  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=45737, D=38900
    E,H,K,N,Q,T  =D29/C29   <- as written in E29  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8505149004, H=0.8583641253, K=0.7202702407, N=0.6298620373, Q=0.5105713099, T=0.101733826
    F,I  =C29   <- as written in F29  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=45737, I=45737
    G  =IF($A29='Raw data'!$A25,'Raw data'!F25,"Error")   <- as written in G29  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=39259
    J  =IF($A29='Raw data'!$A25,'Raw data'!G25,"Error")   <- as written in J29  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=32943
    L  =F29   <- as written in L29  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=45737
    M  =IF($A29='Raw data'!$A25,'Raw data'!H25,"Error")   <- as written in M29  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=28808
    O  =F29   <- as written in O29  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=45737
    P  =IF($A29='Raw data'!$A25,'Raw data'!I25,"Error")   <- as written in P29  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=23352
    R  =F29   <- as written in R29  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=45737
    S  =IF($A29='Raw data'!$A25,'Raw data'!J25,"Error")   <- as written in S29  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=4653
[30] A="Sujawal" | B="Yes"
    C:D  =IF($A30='Raw data'!$A26,'Raw data'!D26,"Error")   <- as written in C30  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=25093, D=22495
    E,H,K,N,Q,T  =D30/C30   <- as written in E30  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8964651496, H=0.8909257562, K=0.7710516877, N=0.6377874308, Q=0.4387677838, T=0.06324472961
    F,I  =C30   <- as written in F30  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=25093, I=25093
    G  =IF($A30='Raw data'!$A26,'Raw data'!F26,"Error")   <- as written in G30  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=22356
    J  =IF($A30='Raw data'!$A26,'Raw data'!G26,"Error")   <- as written in J30  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=19348
    L  =F30   <- as written in L30  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=25093
    M  =IF($A30='Raw data'!$A26,'Raw data'!H26,"Error")   <- as written in M30  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=16004
    O  =F30   <- as written in O30  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=25093
    P  =IF($A30='Raw data'!$A26,'Raw data'!I26,"Error")   <- as written in P30  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=11010
    R  =F30   <- as written in R30  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=25093
    S  =IF($A30='Raw data'!$A26,'Raw data'!J26,"Error")   <- as written in S30  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=1587
[31] A="Sukkur"
    C:D  =IF($A31='Raw data'!$A27,'Raw data'!D27,"Error")   <- as written in C31  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=49318, D=43173
    E,H,K,N,Q,T  =D31/C31   <- as written in E31  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8754004623, H=0.8219919705, K=0.681637536, N=0.5614582911, Q=0.4118171864, T=0.08520215743
    F,I  =C31   <- as written in F31  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=49318, I=49318
    G  =IF($A31='Raw data'!$A27,'Raw data'!F27,"Error")   <- as written in G31  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=40539
    J  =IF($A31='Raw data'!$A27,'Raw data'!G27,"Error")   <- as written in J31  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=33617
    L  =F31   <- as written in L31  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=49318
    M  =IF($A31='Raw data'!$A27,'Raw data'!H27,"Error")   <- as written in M31  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=27690
    O  =F31   <- as written in O31  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=49318
    P  =IF($A31='Raw data'!$A27,'Raw data'!I27,"Error")   <- as written in P31  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=20310
    R  =F31   <- as written in R31  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=49318
    S  =IF($A31='Raw data'!$A27,'Raw data'!J27,"Error")   <- as written in S31  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=4202
[32] A="Tando Allahyar"
    C:D  =IF($A32='Raw data'!$A28,'Raw data'!D28,"Error")   <- as written in C32  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=29602, D=26440
    E,H,K,N,Q,T  =D32/C32   <- as written in E32  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.893182893, H=0.8605837443, K=0.7734612526, N=0.690527667, Q=0.4592595095, T=0.1341463415
    F,I  =C32   <- as written in F32  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=29602, I=29602
    G  =IF($A32='Raw data'!$A28,'Raw data'!F28,"Error")   <- as written in G32  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=25475
    J  =IF($A32='Raw data'!$A28,'Raw data'!G28,"Error")   <- as written in J32  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=22896
    L  =F32   <- as written in L32  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=29602
    M  =IF($A32='Raw data'!$A28,'Raw data'!H28,"Error")   <- as written in M32  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=20441
    O  =F32   <- as written in O32  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=29602
    P  =IF($A32='Raw data'!$A28,'Raw data'!I28,"Error")   <- as written in P32  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=13595
    R  =F32   <- as written in R32  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=29602
    S  =IF($A32='Raw data'!$A28,'Raw data'!J28,"Error")   <- as written in S32  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3971
[33] A="Tando Muhammad Khan"
    C:D  =IF($A33='Raw data'!$A29,'Raw data'!D29,"Error")   <- as written in C33  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=22012, D=19732
    E,H,K,N,Q,T  =D33/C33   <- as written in E33  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8964201345, H=0.8259131383, K=0.7508631655, N=0.7228330002, Q=0.5377067054, T=0.1277030711
    F,I  =C33   <- as written in F33  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=22012, I=22012
    G  =IF($A33='Raw data'!$A29,'Raw data'!F29,"Error")   <- as written in G33  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=18180
    J  =IF($A33='Raw data'!$A29,'Raw data'!G29,"Error")   <- as written in J33  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=16528
    L  =F33   <- as written in L33  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=22012
    M  =IF($A33='Raw data'!$A29,'Raw data'!H29,"Error")   <- as written in M33  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=15911
    O  =F33   <- as written in O33  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=22012
    P  =IF($A33='Raw data'!$A29,'Raw data'!I29,"Error")   <- as written in P33  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=11836
    R  =F33   <- as written in R33  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=22012
    S  =IF($A33='Raw data'!$A29,'Raw data'!J29,"Error")   <- as written in S33  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=2811
[34] A="Tharparkar"
    C:D  =IF($A34='Raw data'!$A30,'Raw data'!D30,"Error")   <- as written in C34  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=65357, D=55872
    E,H,K,N,Q,T  =D34/C34   <- as written in E34  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8548739997, H=0.8415471946, K=0.7848585461, N=0.7290726319, Q=0.581345533, T=0.1452025032
    F,I  =C34   <- as written in F34  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=65357, I=65357
    G  =IF($A34='Raw data'!$A30,'Raw data'!F30,"Error")   <- as written in G34  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=55001
    J  =IF($A34='Raw data'!$A30,'Raw data'!G30,"Error")   <- as written in J34  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=51296
    L  =F34   <- as written in L34  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=65357
    M  =IF($A34='Raw data'!$A30,'Raw data'!H30,"Error")   <- as written in M34  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=47650
    O  =F34   <- as written in O34  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=65357
    P  =IF($A34='Raw data'!$A30,'Raw data'!I30,"Error")   <- as written in P34  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=37995
    R  =F34   <- as written in R34  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=65357
    S  =IF($A34='Raw data'!$A30,'Raw data'!J30,"Error")   <- as written in S34  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=9490
[35] A="Thatta"
    C:D  =IF($A35='Raw data'!$A31,'Raw data'!D31,"Error")   <- as written in C35  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=36172, D=31842
    E,H,K,N,Q,T  =D35/C35   <- as written in E35  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8802941502, H=0.8681300453, K=0.7670850382, N=0.6460245494, Q=0.4399535552, T=0.09288952781
    F,I  =C35   <- as written in F35  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=36172, I=36172
    G  =IF($A35='Raw data'!$A31,'Raw data'!F31,"Error")   <- as written in G35  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=31402
    J  =IF($A35='Raw data'!$A31,'Raw data'!G31,"Error")   <- as written in J35  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=27747
    L  =F35   <- as written in L35  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=36172
    M  =IF($A35='Raw data'!$A31,'Raw data'!H31,"Error")   <- as written in M35  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=23368
    O  =F35   <- as written in O35  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=36172
    P  =IF($A35='Raw data'!$A31,'Raw data'!I31,"Error")   <- as written in P35  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=15914
    R  =F35   <- as written in R35  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=36172
    S  =IF($A35='Raw data'!$A31,'Raw data'!J31,"Error")   <- as written in S35  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=3360
[36] A="Umerkot"
    C:D  =IF($A36='Raw data'!$A32,'Raw data'!D32,"Error")   <- as written in C36  (pattern 1 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: C=39488, D=34122
    E,H,K,N,Q,T  =D36/C36   <- as written in E36  (pattern 2 of 11 in this row)  fmt 0.0%
        values: E=0.8641106159, H=0.8834329417, K=0.7787935575, N=0.6722295381, Q=0.483184765, T=0.1491845624
    F,I  =C36   <- as written in F36  (pattern 3 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: F=39488, I=39488
    G  =IF($A36='Raw data'!$A32,'Raw data'!F32,"Error")   <- as written in G36  (pattern 4 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: G=34885
    J  =IF($A36='Raw data'!$A32,'Raw data'!G32,"Error")   <- as written in J36  (pattern 5 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: J=30753
    L  =F36   <- as written in L36  (pattern 6 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: L=39488
    M  =IF($A36='Raw data'!$A32,'Raw data'!H32,"Error")   <- as written in M36  (pattern 7 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: M=26545
    O  =F36   <- as written in O36  (pattern 8 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: O=39488
    P  =IF($A36='Raw data'!$A32,'Raw data'!I32,"Error")   <- as written in P36  (pattern 9 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: P=19080
    R  =F36   <- as written in R36  (pattern 10 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: R=39488
    S  =IF($A36='Raw data'!$A32,'Raw data'!J32,"Error")   <- as written in S36  (pattern 11 of 11 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: S=5891
[37] A="Total"
    B:D,F:G,I:J,L:M,O:P,R:S  =SUM(B7:B36)   <- as written in B37  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: B=0, C=1584819, D=1363324, F=1584819, G=1318524, I=1584819, J=1163109, L=1584819, M=1029758, O=1584819, P=721561, R=1584819, S=164670
    E,H,K,N,Q,T  =D37/C37   <- as written in E37  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.8602395605, H=0.8319713481, K=0.7339065218, N=0.6497637901, Q=0.4552955259, T=0.1039046099
[39] A="Averages by high risk vs. non high risk"
[40] A="High risk"
    C:D,F:G,I:J,L:M,O:P,R:S  =SUMIF($B7:$B36,"Yes",C7:C36)   <- as written in C40  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=383789, D=321173, F=383789, G=305693, I=383789, J=260133, L=383789, M=224249, O=383789, P=150320, R=383789, S=29946
    E,H,K,N,Q,T  =D40/C40   <- as written in E40  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: E=0.8368478513, H=0.7965131882, K=0.6778021256, N=0.5843028331, Q=0.3916735498, T=0.07802724935
[41] A="Non high risk"
    C:D,F:G,I:J,L:M,O:P,R:S  =SUMIF($B7:$B36,"",C7:C36)   <- as written in C41  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=1201030, D=1042151, F=1201030, G=1012831, I=1201030, J=902976, L=1201030, M=805509, O=1201030, P=571241, R=1201030, S=134724
    E,H,K,N,Q,T  =D41/C41   <- as written in E41  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: E=0.8677143785, H=0.8433019991, K=0.7518346752, N=0.6706818314, Q=0.4756259211, T=0.1121737176
[42] A="Sum check"
    C:D,F:G,I:J,L:M,O:P,R:S  =IF(C40+C41=SUM(C7:C36),"Good","Error")   <- as written in C42  fmt #,##0
        values: C=Good, D=Good, F=Good, G=Good, I=Good, J=Good, L=Good, M=Good, O=Good, P=Good, R=Good, S=Good
    E,H,K,N,Q  EMPTY (no value, no formula)
[43] A="Share of cohort in high risk"
    C,F,I,L,O,R  =C40/(C40+C41)   <- as written in C43  fmt 0.00%
        values: C=0.2421658246, F=0.2421658246, I=0.2421658246, L=0.2421658246, O=0.2421658246, R=0.2421658246
    D:E,G:H,J:K,M:N,P:Q  EMPTY (no value, no formula)
[44] A="Sindh average"
    C:T  =C37   <- as written in C44  fmt #,##0
        values: C=1584819, D=1363324, E=0.8602395605, F=1584819, G=1318524, H=0.8319713481, I=1584819, J=1163109, K=0.7339065218, L=1584819, M=1029758, N=0.6497637901, O=1584819, P=721561, Q=0.4552955259, R=1584819, S=164670, T=0.1039046099
[46] A="Input into CEA"
[48] A="All infants"
[49] B="High coverage" | C="Low coverage"
[50] A="BCG"
    B  =E41   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.8677143785
    C  =E40   <- as written in C50  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.8368478513
[51] A="PCV1"
    B  =H41   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.8433019991
    C  =H40   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.7965131882
[52] A="PCV2"
    B  =K41   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.7518346752
    C  =K40   <- as written in C52  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.6778021256
[53] A="PCV3"
    B  =N41   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.6706818314
    C  =N40   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.5843028331
[54] A="MCV1"
    B  =Q41   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.4756259211
    C  =Q40   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.3916735498
[55] A="MCV2"
    B  =T41   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.1121737176
    C  =T40   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: C=0.07802724935
[58] A="For non targeted districts (n=23)-Numerator includes vaccinated between Feb-Aug 2022"
[59] A="For targeted districts (n=7)-Numerator includes children vaccinated one month before the roll out in each district"
```
