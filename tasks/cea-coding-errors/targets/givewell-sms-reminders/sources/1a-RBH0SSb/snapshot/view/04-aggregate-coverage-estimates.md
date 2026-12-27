# Aggregate coverage estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="What is this? This tab aggregates the results from the Rapid Assessments and MICS tabs to come up with aggregate vaccine coverage estimates for each state"
[3] B="Baseline coverage estimates by state and vaccine type"
[4] B="Rules:" | C="1. If we don't have rapid assessment data for a given state, we use the MICS data from that state"
[5] C="2. If we have rapid assessment data for a given state and have surveyed <60% of the state, we take the midpoint between the rapid assessment data and the MICS data for that state"
[6] C="3. If we have rapid assessment data for a given state and have surveyed >60% of the state, we use rapid assessment data from that state"
[7] B="Exceptions:" | C="4. For estimating coverage of the measles vaccine, we use MICS data for all states. We think the rapid assessments may systematically underestimate coverage of the measles vaccine as they only survey children through 12 months, whereas MICS surveys 12-23 month olds. The first dose of the measles vaccine is recommended to be administered at 9 months, though some infants may receive it later. Thus, …" [note]
[8] C="5. For PCV, use the coverage estimates for the Penta vaccine according to the rules above, and apply an adjustment based on the ratio of PCV coverage to Penta coverage observed in the MICs data." [note]
[9] C="6. Assume steady-state rotavirus coverage is the same as PCV coverage, as these vaccines are administered at the same time" [note]
[11] C="Weight on MICS data"
    D  entered values: D=0.5  fmt 0%
[12] C="Weight on rapid assessment data"
    D  =1-D11   <- as written in D12  fmt 0%
        values: D=0.5
[15] F="Rapid assessment coverage estimates" | P="MICS coverage estimates" | AC="GiveWell coverage estimates" [note]
[16] C="State" | F="BCG" | G="Measles" | H="PENTA 1" | I="PENTA 2" | J="PENTA 3" | K="PCV 1 (estimated based on PENTA 1)" | L="PCV 2 (estimated based on PENTA 2)" | M="PCV 3 (estimated based on PENTA3)" | N="Rota 1 (estimated based on PCV 1)" | O="Rota 2 (estimated based on PCV 2)" | P="BCG" | Q="Measles" | R="PENTA 1" | S="PENTA 2" | T="PENTA 3" | U="PCV 1" | V="PCV 2" | W="PCV 3" | X="Ratio PCV1 to PENTA1" | Y="Ratio PCV2 to PENTA2" | Z="Ratio PCV3 to PENTA3" | AA="Rota 1 (estimated based on PCV 1)" | AB="Rota 2 (estimated based on PCV 2)" | AC="BCG" | AD="Measles" | AE="PENTA 1" | AF="PENTA 2" | AG="PENTA 3" | AH="PCV 1" | AI="PCV 2" | AJ="PCV 3" | AK="Rota 1" | AL="Rota 2"
    D:E  ='Rapid Assessments'!P69   <- as written in D16
        values: D=Do we have rapid assessment data?, E=Were >60% of LGAs surveyed?
[17] C="Abia"
    D:E  ='Rapid Assessments'!P70   <- as written in D17  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H70   <- as written in F17  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H17="N/A", "N/A",H17*X17)   <- as written in K17  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K17   <- as written in N17  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K11   <- as written in P17  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8984017961, Q=0.7435391661, R=0.8755694853, S=0.8537298836, T=0.7445318752, U=0.8815257403, V=0.8447955011, W=0.6601515961
    X:Z  =U17/R17   <- as written in X17  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1.006802721, Y=0.9895348837, Z=0.8866666667
    AA:AB  =U17   <- as written in AA17  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.8815257403, AB=0.8447955011
    AC,AE:AJ  =IF($D17=0,P17,IF($E17=1,F17,($D$11*F17)+($D$12*P17)))   <- as written in AC17  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.8984017961, AE=0.8755694853, AF=0.8537298836, AG=0.7445318752, AH=0.8815257403, AI=0.8447955011, AJ=0.6601515961
    AD  =Q17   <- as written in AD17  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7435391661
    AK:AL  =IF($D17=0,AA17,IF($E17=1,N17,($D$11*N17)+($D$12*AA17)))   <- as written in AK17  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.8815257403, AL=0.8447955011
[18] C="Adamawa"
    D:E  ='Rapid Assessments'!P71   <- as written in D18  (pattern 1 of 10 in this row)
        values: D=1, E=0
    F:J  ='Rapid Assessments'!H71   <- as written in F18  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.7391801983, G=0.4732869522, H=0.7370011205, I=0.6575722679, J=0.5815923021
    K:M  =IF(H18="N/A", "N/A",H18*X18)   <- as written in K18  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.734053116, L=0.6605343052, M=0.5805132811
    N:O  =K18   <- as written in N18  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.734053116, O=0.6605343052
    P:W  =MICS!K12   <- as written in P18  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8299048636, Q=0.6085307194, R=0.7445318752, S=0.6611443052, T=0.535070241, U=0.7415537477, V=0.6641224327, W=0.5340775318
    X:Z  =U18/R18   <- as written in X18  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.996, Y=1.004504505, Z=0.9981447124
    AA:AB  =U18   <- as written in AA18  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7415537477, AB=0.6641224327
    AC,AE:AJ  =IF($D18=0,P18,IF($E18=1,F18,($D$11*F18)+($D$12*P18)))   <- as written in AC18  (pattern 8 of 10 in this row)  fmt 0%
        values: AC=0.7845425309, AE=0.7407664979, AF=0.6593582866, AG=0.5583312716, AH=0.7378034319, AI=0.6623283689, AJ=0.5572954065
    AD  =Q18   <- as written in AD18  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6085307194
    AK:AL  =IF($D18=0,AA18,IF($E18=1,N18,($D$11*N18)+($D$12*AA18)))   <- as written in AK18  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.7378034319, AL=0.6623283689
[19] C="Akwa Ibom"
    D:E  ='Rapid Assessments'!P72   <- as written in D19  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H72   <- as written in F19  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H19="N/A", "N/A",H19*X19)   <- as written in K19  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K19   <- as written in N19  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K13   <- as written in P19  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.849759047, Q=0.7147506002, R=0.855715302, S=0.8169996444, T=0.7256704011, U=0.8368538278, V=0.8100506803, W=0.6998599627
    X:Z  =U19/R19   <- as written in X19  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9779582367, Y=0.9914945322, Z=0.9644322845
    AA:AB  =U19   <- as written in AA19  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.8368538278, AB=0.8100506803
    AC,AE:AJ  =IF($D19=0,P19,IF($E19=1,F19,($D$11*F19)+($D$12*P19)))   <- as written in AC19  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.849759047, AE=0.855715302, AF=0.8169996444, AG=0.7256704011, AH=0.8368538278, AI=0.8100506803, AJ=0.6998599627
    AD  =Q19   <- as written in AD19  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7147506002
    AK:AL  =IF($D19=0,AA19,IF($E19=1,N19,($D$11*N19)+($D$12*AA19)))   <- as written in AK19  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.8368538278, AL=0.8100506803
[20] C="Anambra"
    D:E  ='Rapid Assessments'!P73   <- as written in D20  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H73   <- as written in F20  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H20="N/A", "N/A",H20*X20)   <- as written in K20  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K20   <- as written in N20  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K14   <- as written in P20  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8378465369, Q=0.6661078511, R=0.8229558994, S=0.7485027119, T=0.7306339469, U=0.8229558994, V=0.7445318752, W=0.7306339469
    X:Z  =U20/R20   <- as written in X20  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1, Y=0.9946949602, Z=1
    AA:AB  =U20   <- as written in AA20  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.8229558994, AB=0.7445318752
    AC,AE:AJ  =IF($D20=0,P20,IF($E20=1,F20,($D$11*F20)+($D$12*P20)))   <- as written in AC20  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.8378465369, AE=0.8229558994, AF=0.7485027119, AG=0.7306339469, AH=0.8229558994, AI=0.7445318752, AJ=0.7306339469
    AD  =Q20   <- as written in AD20  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6661078511
    AK:AL  =IF($D20=0,AA20,IF($E20=1,N20,($D$11*N20)+($D$12*AA20)))   <- as written in AK20  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.8229558994, AL=0.7445318752
[21] C="Bauchi"
    D:E  ='Rapid Assessments'!P74   <- as written in D21  (pattern 1 of 10 in this row)
        values: D=1, E=1
    F:J  ='Rapid Assessments'!H74   <- as written in F21  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.5296892963, G=0.3385972551, H=0.4777387618, I=0.4301897475, J=0.3355310417
    K:M  =IF(H21="N/A", "N/A",H21*X21)   <- as written in K21  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.4687035133, L=0.4347662342, M=0.3355310417
    N:O  =K21   <- as written in N21  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.4687035133, O=0.4347662342
    P:W  =MICS!K15   <- as written in P21  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.487420201, Q=0.3057544234, R=0.4199159776, S=0.3732586468, T=0.3107179693, U=0.4119743043, V=0.3772294835, W=0.3107179693
    X:Z  =U21/R21   <- as written in X21  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9810874704, Y=1.010638298, Z=1
    AA:AB  =U21   <- as written in AA21  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.4119743043, AB=0.3772294835
    AC,AE:AJ  =IF($D21=0,P21,IF($E21=1,F21,($D$11*F21)+($D$12*P21)))   <- as written in AC21  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.5296892963, AE=0.4777387618, AF=0.4301897475, AG=0.3355310417, AH=0.4687035133, AI=0.4347662342, AJ=0.3355310417
    AD  =Q21   <- as written in AD21  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.3057544234
    AK:AL  =IF($D21=0,AA21,IF($E21=1,N21,($D$11*N21)+($D$12*AA21)))   <- as written in AK21  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.4687035133, AL=0.4347662342
[22] C="Bayelsa"
    D:E  ='Rapid Assessments'!P75   <- as written in D22  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H75   <- as written in F22  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H22="N/A", "N/A",H22*X22)   <- as written in K22  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K22   <- as written in N22  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K16   <- as written in P22  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7832475328, Q=0.6591588869, R=0.7693496044, S=0.7544589669, T=0.6968818352, U=0.7653787678, V=0.7455245844, W=0.6601515961
    X:Z  =U22/R22   <- as written in X22  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9948387097, Y=0.9881578947, Z=0.9472934473
    AA:AB  =U22   <- as written in AA22  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7653787678, AB=0.7455245844
    AC,AE:AJ  =IF($D22=0,P22,IF($E22=1,F22,($D$11*F22)+($D$12*P22)))   <- as written in AC22  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.7832475328, AE=0.7693496044, AF=0.7544589669, AG=0.6968818352, AH=0.7653787678, AI=0.7455245844, AJ=0.6601515961
    AD  =Q22   <- as written in AD22  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6591588869
    AK:AL  =IF($D22=0,AA22,IF($E22=1,N22,($D$11*N22)+($D$12*AA22)))   <- as written in AK22  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7653787678, AL=0.7455245844
[23] C="Benue"
    D:E  ='Rapid Assessments'!P76   <- as written in D23  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H76   <- as written in F23  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H23="N/A", "N/A",H23*X23)   <- as written in K23  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K23   <- as written in N23  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K17   <- as written in P23  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8110433894, Q=0.6750422336, R=0.8021090069, S=0.7395683294, T=0.6234213569, U=0.7822548236, V=0.7058162177, W=0.558895261
    X:Z  =U23/R23   <- as written in X23  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9752475248, Y=0.9543624161, Z=0.8964968153
    AA:AB  =U23   <- as written in AA23  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7822548236, AB=0.7058162177
    AC,AE:AJ  =IF($D23=0,P23,IF($E23=1,F23,($D$11*F23)+($D$12*P23)))   <- as written in AC23  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.8110433894, AE=0.8021090069, AF=0.7395683294, AG=0.6234213569, AH=0.7822548236, AI=0.7058162177, AJ=0.558895261
    AD  =Q23   <- as written in AD23  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6750422336
    AK:AL  =IF($D23=0,AA23,IF($E23=1,N23,($D$11*N23)+($D$12*AA23)))   <- as written in AK23  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7822548236, AL=0.7058162177
[24] C="Borno"
    D:E  ='Rapid Assessments'!P77   <- as written in D24  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H77   <- as written in F24  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H24="N/A", "N/A",H24*X24)   <- as written in K24  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K24   <- as written in N24  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K18   <- as written in P24  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.6432755402, Q=0.3841784476, R=0.5747786077, S=0.4496972527, T=0.2988054593, U=0.535070241, V=0.3752440651, W=0.3027762959
    X:Z  =U24/R24   <- as written in X24  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9309153713, Y=0.8344370861, Z=1.013289037
    AA:AB  =U24   <- as written in AA24  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.535070241, AB=0.3752440651
    AC,AE:AJ  =IF($D24=0,P24,IF($E24=1,F24,($D$11*F24)+($D$12*P24)))   <- as written in AC24  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.6432755402, AE=0.5747786077, AF=0.4496972527, AG=0.2988054593, AH=0.535070241, AI=0.3752440651, AJ=0.3027762959
    AD  =Q24   <- as written in AD24  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.3841784476
    AK:AL  =IF($D24=0,AA24,IF($E24=1,N24,($D$11*N24)+($D$12*AA24)))   <- as written in AK24  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.535070241, AL=0.3752440651
[25] C="Cross River"
    D:E  ='Rapid Assessments'!P78   <- as written in D25  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H78   <- as written in F25  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H25="N/A", "N/A",H25*X25)   <- as written in K25  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K25   <- as written in N25  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K19   <- as written in P25  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9242122345, Q=0.7901964969, R=0.9242122345, S=0.9113070153, T=0.7445318752, U=0.9242122345, V=0.9113070153, W=0.7266631102
    X:Z  =U25/R25   <- as written in X25  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1, Y=1, Z=0.976
    AA:AB  =U25   <- as written in AA25  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.9242122345, AB=0.9113070153
    AC,AE:AJ  =IF($D25=0,P25,IF($E25=1,F25,($D$11*F25)+($D$12*P25)))   <- as written in AC25  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9242122345, AE=0.9242122345, AF=0.9113070153, AG=0.7445318752, AH=0.9242122345, AI=0.9113070153, AJ=0.7266631102
    AD  =Q25   <- as written in AD25  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7901964969
    AK:AL  =IF($D25=0,AA25,IF($E25=1,N25,($D$11*N25)+($D$12*AA25)))   <- as written in AK25  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.9242122345, AL=0.9113070153
[26] C="Delta"
    D:E  ='Rapid Assessments'!P79   <- as written in D26  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H79   <- as written in F26  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H26="N/A", "N/A",H26*X26)   <- as written in K26  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K26   <- as written in N26  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K20   <- as written in P26  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8289121544, Q=0.7266631102, R=0.8040944253, S=0.7494954211, T=0.6939037077, U=0.7862256603, V=0.7286485286, W=0.6879474527
    X:Z  =U26/R26   <- as written in X26  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9777777778, Y=0.9721854305, Z=0.991416309
    AA:AB  =U26   <- as written in AA26  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7862256603, AB=0.7286485286
    AC,AE:AJ  =IF($D26=0,P26,IF($E26=1,F26,($D$11*F26)+($D$12*P26)))   <- as written in AC26  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.8289121544, AE=0.8040944253, AF=0.7494954211, AG=0.6939037077, AH=0.7862256603, AI=0.7286485286, AJ=0.6879474527
    AD  =Q26   <- as written in AD26  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7266631102
    AK:AL  =IF($D26=0,AA26,IF($E26=1,N26,($D$11*N26)+($D$12*AA26)))   <- as written in AK26  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7862256603, AL=0.7286485286
[27] C="Ebonyi"
    D:E  ='Rapid Assessments'!P80   <- as written in D27  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H80   <- as written in F27  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H27="N/A", "N/A",H27*X27)   <- as written in K27  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K27   <- as written in N27  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K21   <- as written in P27  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9857602028, Q=0.9162705611, R=0.9837747845, S=0.9827820753, T=0.9798039478, U=0.9847674937, V=0.9827820753, W=0.9798039478
    X:Z  =U27/R27   <- as written in X27  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1.001009082, Y=1, Z=1
    AA:AB  =U27   <- as written in AA27  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.9847674937, AB=0.9827820753
    AC,AE:AJ  =IF($D27=0,P27,IF($E27=1,F27,($D$11*F27)+($D$12*P27)))   <- as written in AC27  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9857602028, AE=0.9837747845, AF=0.9827820753, AG=0.9798039478, AH=0.9847674937, AI=0.9827820753, AJ=0.9798039478
    AD  =Q27   <- as written in AD27  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.9162705611
    AK:AL  =IF($D27=0,AA27,IF($E27=1,N27,($D$11*N27)+($D$12*AA27)))   <- as written in AK27  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.9847674937, AL=0.9827820753
[28] C="Edo"
    D:E  ='Rapid Assessments'!P81   <- as written in D28  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H81   <- as written in F28  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H28="N/A", "N/A",H28*X28)   <- as written in K28  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K28   <- as written in N28  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K22   <- as written in P28  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9162705611, Q=0.7921819153, R=0.915277852, S=0.9013799236, T=0.8209704811, U=0.8884747045, V=0.8487663378, W=0.7683568953
    X:Z  =U28/R28   <- as written in X28  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9707158351, Y=0.9416299559, Z=0.9359129383
    AA:AB  =U28   <- as written in AA28  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.8884747045, AB=0.8487663378
    AC,AE:AJ  =IF($D28=0,P28,IF($E28=1,F28,($D$11*F28)+($D$12*P28)))   <- as written in AC28  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9162705611, AE=0.915277852, AF=0.9013799236, AG=0.8209704811, AH=0.8884747045, AI=0.8487663378, AJ=0.7683568953
    AD  =Q28   <- as written in AD28  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7921819153
    AK:AL  =IF($D28=0,AA28,IF($E28=1,N28,($D$11*N28)+($D$12*AA28)))   <- as written in AK28  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.8884747045, AL=0.8487663378
[29] C="Ekiti"
    D:E  ='Rapid Assessments'!P82   <- as written in D29  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H82   <- as written in F29  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H29="N/A", "N/A",H29*X29)   <- as written in K29  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K29   <- as written in N29  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K23   <- as written in P29  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9827820753, Q=0.9381101628, R=0.939102872, S=0.9361247445, T=0.8428100828, U=0.9490299637, V=0.8884747045, W=0.8239486086
    X:Z  =U29/R29   <- as written in X29  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1.010570825, Y=0.9490986214, Z=0.9776207303
    AA:AB  =U29   <- as written in AA29  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.9490299637, AB=0.8884747045
    AC,AE:AJ  =IF($D29=0,P29,IF($E29=1,F29,($D$11*F29)+($D$12*P29)))   <- as written in AC29  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9827820753, AE=0.939102872, AF=0.9361247445, AG=0.8428100828, AH=0.9490299637, AI=0.8884747045, AJ=0.8239486086
    AD  =Q29   <- as written in AD29  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.9381101628
    AK:AL  =IF($D29=0,AA29,IF($E29=1,N29,($D$11*N29)+($D$12*AA29)))   <- as written in AK29  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.9490299637, AL=0.8884747045
[30] C="Enugu"
    D:E  ='Rapid Assessments'!P83   <- as written in D30  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H83   <- as written in F30  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H30="N/A", "N/A",H30*X30)   <- as written in K30  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K30   <- as written in N30  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K24   <- as written in P30  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9837747845, Q=0.7901964969, R=0.9778185295, S=0.9599497645, T=0.9013799236, U=0.9778185295, V=0.9520080912, W=0.8993945053
    X:Z  =U30/R30   <- as written in X30  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1, Y=0.9917269907, Z=0.9977973568
    AA:AB  =U30   <- as written in AA30  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.9778185295, AB=0.9520080912
    AC,AE:AJ  =IF($D30=0,P30,IF($E30=1,F30,($D$11*F30)+($D$12*P30)))   <- as written in AC30  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9837747845, AE=0.9778185295, AF=0.9599497645, AG=0.9013799236, AH=0.9778185295, AI=0.9520080912, AJ=0.8993945053
    AD  =Q30   <- as written in AD30  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7901964969
    AK:AL  =IF($D30=0,AA30,IF($E30=1,N30,($D$11*N30)+($D$12*AA30)))   <- as written in AK30  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.9778185295, AL=0.9520080912
[31] C="FCT"
    D:E  ='Rapid Assessments'!P84   <- as written in D31  (pattern 1 of 12 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H84   <- as written in F31  (pattern 2 of 12 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H31="N/A", "N/A",H31*X31)   <- as written in K31  (pattern 3 of 12 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K31   <- as written in N31  (pattern 4 of 12 in this row)
        values: N=N/A, O=N/A
    P:Q  =MICS!K25   <- as written in P31  (pattern 5 of 12 in this row)  fmt 0.0%
        values: P=0.945059127, Q=0.8884747045
    R:T  =MICS!K25   <- as written in R31  (pattern 6 of 12 in this row)  fmt 0.0%
        values: R=0.945059127, S=0.8884747045, T=0.8984017961
    U:W  =MICS!L25   <- as written in U31  (pattern 7 of 12 in this row)  fmt 0.0%
        values: U=0.8884747045, V=0.8984017961, W=0.8656423936
    X:Z  =U31/R31   <- as written in X31  (pattern 8 of 12 in this row)  fmt 0%
        values: X=0.9401260504, Y=1.011173184, Z=0.9635359116
    AA:AB  =U31   <- as written in AA31  (pattern 9 of 12 in this row)  fmt 0.0%
        values: AA=0.8884747045, AB=0.8984017961
    AC,AE:AJ  =IF($D31=0,P31,IF($E31=1,F31,($D$11*F31)+($D$12*P31)))   <- as written in AC31  (pattern 10 of 12 in this row)  fmt 0.0%
        values: AC=0.945059127, AE=0.945059127, AF=0.8884747045, AG=0.8984017961, AH=0.8884747045, AI=0.8984017961, AJ=0.8656423936
    AD  =Q31   <- as written in AD31  (pattern 11 of 12 in this row)  fmt 0.0%
        values: AD=0.8884747045
    AK:AL  =IF($D31=0,AA31,IF($E31=1,N31,($D$11*N31)+($D$12*AA31)))   <- as written in AK31  (pattern 12 of 12 in this row)  fmt 0.0%
        values: AK=0.8884747045, AL=0.8984017961
[32] C="Gombe"
    D:E  ='Rapid Assessments'!P85   <- as written in D32  (pattern 1 of 10 in this row)
        values: D=1, E=1
    F:J  ='Rapid Assessments'!H85   <- as written in F32  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.6786471243, G=0.4373447168, H=0.6301772314, I=0.5894673218, J=0.4648869934
    K:M  =IF(H32="N/A", "N/A",H32*X32)   <- as written in K32  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.606923459, L=0.5376586705, M=0.4514297384
    N:O  =K32   <- as written in N32  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.606923459, O=0.5376586705
    P:W  =MICS!K26   <- as written in P32  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.5856984085, Q=0.3643242643, R=0.5380483685, S=0.5082670935, T=0.3772294835, U=0.5181941852, V=0.463595181, W=0.3663096826
    X:Z  =U32/R32   <- as written in X32  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.963099631, Y=0.912109375, Z=0.9710526316
    AA:AB  =U32   <- as written in AA32  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.5181941852, AB=0.463595181
    AC,AE:AJ  =IF($D32=0,P32,IF($E32=1,F32,($D$11*F32)+($D$12*P32)))   <- as written in AC32  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.6786471243, AE=0.6301772314, AF=0.5894673218, AG=0.4648869934, AH=0.606923459, AI=0.5376586705, AJ=0.4514297384
    AD  =Q32   <- as written in AD32  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.3643242643
    AK:AL  =IF($D32=0,AA32,IF($E32=1,N32,($D$11*N32)+($D$12*AA32)))   <- as written in AK32  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.606923459, AL=0.5376586705
[33] C="Imo"
    D:E  ='Rapid Assessments'!P86   <- as written in D33  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H86   <- as written in F33  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H33="N/A", "N/A",H33*X33)   <- as written in K33  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K33   <- as written in N33  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K27   <- as written in P33  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9400955811, Q=0.7475100028, R=0.9341393261, S=0.9252049436, T=0.8815257403, U=0.9281830711, V=0.9053507603, W=0.8487663378
    X:Z  =U33/R33   <- as written in X33  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9936238045, Y=0.9785407725, Z=0.9628378378
    AA:AB  =U33   <- as written in AA33  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.9281830711, AB=0.9053507603
    AC,AE:AJ  =IF($D33=0,P33,IF($E33=1,F33,($D$11*F33)+($D$12*P33)))   <- as written in AC33  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9400955811, AE=0.9341393261, AF=0.9252049436, AG=0.8815257403, AH=0.9281830711, AI=0.9053507603, AJ=0.8487663378
    AD  =Q33   <- as written in AD33  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7475100028
    AK:AL  =IF($D33=0,AA33,IF($E33=1,N33,($D$11*N33)+($D$12*AA33)))   <- as written in AK33  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.9281830711, AL=0.9053507603
[34] C="Jigawa"
    D:E  ='Rapid Assessments'!P87   <- as written in D34  (pattern 1 of 10 in this row)
        values: D=1, E=1
    F:J  ='Rapid Assessments'!H87   <- as written in F34  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.5817966533, G=0.3604212432, H=0.5491004244, I=0.4926189747, J=0.3759795521
    K:M  =IF(H34="N/A", "N/A",H34*X34)   <- as written in K34  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.5419460215, L=0.4847580337, M=0.3721273025
    N:O  =K34   <- as written in N34  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.5419460215, O=0.4847580337
    P:W  =MICS!K28   <- as written in P34  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.630370321, Q=0.5549244244, R=0.6095234285, S=0.5598879702, T=0.4844420735, U=0.6015817552, V=0.5509535877, W=0.4794785277
    X:Z  =U34/R34   <- as written in X34  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.986970684, Y=0.9840425532, Z=0.9897540984
    AA:AB  =U34   <- as written in AA34  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.6015817552, AB=0.5509535877
    AC,AE:AJ  =IF($D34=0,P34,IF($E34=1,F34,($D$11*F34)+($D$12*P34)))   <- as written in AC34  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.5817966533, AE=0.5491004244, AF=0.4926189747, AG=0.3759795521, AH=0.5419460215, AI=0.4847580337, AJ=0.3721273025
    AD  =Q34   <- as written in AD34  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.5549244244
    AK:AL  =IF($D34=0,AA34,IF($E34=1,N34,($D$11*N34)+($D$12*AA34)))   <- as written in AK34  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.5419460215, AL=0.4847580337
[35] C="Kaduna"
    D:E  ='Rapid Assessments'!P88   <- as written in D35  (pattern 1 of 10 in this row)
        values: D=1, E=0
    F:J  ='Rapid Assessments'!H88   <- as written in F35  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.6048099234, G=0.3033981293, H=0.5711870434, I=0.4831567049, J=0.3921685391
    K:M  =IF(H35="N/A", "N/A",H35*X35)   <- as written in K35  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.5664664893, L=0.4700787791, M=0.3837138276
    N:O  =K35   <- as written in N35  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.5664664893, O=0.4700787791
    P:W  =MICS!K29   <- as written in P35  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7753058594, Q=0.5628660977, R=0.7207068552, S=0.6601515961, T=0.5986036277, U=0.7147506002, V=0.642282831, W=0.5856984085
    X:Z  =U35/R35   <- as written in X35  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9917355372, Y=0.9729323308, Z=0.9784411277
    AA:AB  =U35   <- as written in AA35  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7147506002, AB=0.642282831
    AC,AE:AJ  =IF($D35=0,P35,IF($E35=1,F35,($D$11*F35)+($D$12*P35)))   <- as written in AC35  (pattern 8 of 10 in this row)  fmt 0%
        values: AC=0.6900578914, AE=0.6459469493, AF=0.5716541505, AG=0.4953860834, AH=0.6406085448, AI=0.5561808051, AJ=0.4847061181
    AD  =Q35   <- as written in AD35  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.5628660977
    AK:AL  =IF($D35=0,AA35,IF($E35=1,N35,($D$11*N35)+($D$12*AA35)))   <- as written in AK35  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.6406085448, AL=0.5561808051
[36] C="Kano"
    D:E  ='Rapid Assessments'!P89   <- as written in D36  (pattern 1 of 10 in this row)
        values: D=1, E=0
    F:J  ='Rapid Assessments'!H89   <- as written in F36  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.5573398627, G=0.2696664222, H=0.51270857, I=0.4630672901, J=0.3527496514
    K:M  =IF(H36="N/A", "N/A",H36*X36)   <- as written in K36  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.508039093, L=0.4591262919, M=0.3319507333
    N:O  =K36   <- as written in N36  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.508039093, O=0.4591262919
    P:W  =MICS!K30   <- as written in P36  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.5986036277, Q=0.4020472126, R=0.5449973327, S=0.4665733085, T=0.4209086868, U=0.5400337868, V=0.4626024718, W=0.3960909576
    X:Z  =U36/R36   <- as written in X36  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9908925319, Y=0.9914893617, Z=0.9410377358
    AA:AB  =U36   <- as written in AA36  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.5400337868, AB=0.4626024718
    AC,AE:AJ  =IF($D36=0,P36,IF($E36=1,F36,($D$11*F36)+($D$12*P36)))   <- as written in AC36  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.5779717452, AE=0.5288529513, AF=0.4648202993, AG=0.3868291691, AH=0.5240364399, AI=0.4608643819, AJ=0.3640208455
    AD  =Q36   <- as written in AD36  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.4020472126
    AK:AL  =IF($D36=0,AA36,IF($E36=1,N36,($D$11*N36)+($D$12*AA36)))   <- as written in AK36  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.5240364399, AL=0.4608643819
[37] C="Katsina"
    D:E  ='Rapid Assessments'!P90   <- as written in D37  (pattern 1 of 10 in this row)
        values: D=1, E=0
    F:J  ='Rapid Assessments'!H90   <- as written in F37  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.4325522172, G=0.2807241537, H=0.4097080317, I=0.3886425048, J=0.3137183059
    K:M  =IF(H37="N/A", "N/A",H37*X37)   <- as written in K37  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.4004316234, L=0.3661245914, M=0.2977278097
    N:O  =K37   <- as written in N37  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.4004316234, O=0.3661245914
    P:W  =MICS!K31   <- as written in P37  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.564851516, Q=0.433813906, R=0.5261358585, S=0.4626024718, T=0.4089961768, U=0.5142233485, V=0.4357993243, W=0.3881492843
    X:Z  =U37/R37   <- as written in X37  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9773584906, Y=0.9420600858, Z=0.9490291262
    AA:AB  =U37   <- as written in AA37  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.5142233485, AB=0.4357993243
    AC,AE:AJ  =IF($D37=0,P37,IF($E37=1,F37,($D$11*F37)+($D$12*P37)))   <- as written in AC37  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.4987018666, AE=0.4679219451, AF=0.4256224883, AG=0.3613572413, AH=0.457327486, AI=0.4009619579, AJ=0.342938547
    AD  =Q37   <- as written in AD37  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.433813906
    AK:AL  =IF($D37=0,AA37,IF($E37=1,N37,($D$11*N37)+($D$12*AA37)))   <- as written in AK37  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.457327486, AL=0.4009619579
[38] C="Kebbi"
    D:E  ='Rapid Assessments'!P91   <- as written in D38  (pattern 1 of 10 in this row)
        values: D=1, E=0
    F:J  ='Rapid Assessments'!H91   <- as written in F38  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.2473467916, G=0.1324209771, H=0.2432164755, I=0.1991113313, J=0.1383403223
    K:M  =IF(H38="N/A", "N/A",H38*X38)   <- as written in K38  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.2436252427, L=0.1939971704, M=0.1353274659
    N:O  =K38   <- as written in N38  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.2436252427, O=0.1939971704
    P:W  =MICS!K32   <- as written in P38  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.6313630302, Q=0.6273921935, R=0.5906619544, S=0.5797421535, T=0.546982751, U=0.5916546635, V=0.564851516, W=0.535070241
    X:Z  =U38/R38   <- as written in X38  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1.001680672, Y=0.9743150685, Z=0.9782214156
    AA:AB  =U38   <- as written in AA38  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.5916546635, AB=0.564851516
    AC,AE:AJ  =IF($D38=0,P38,IF($E38=1,F38,($D$11*F38)+($D$12*P38)))   <- as written in AC38  (pattern 8 of 10 in this row)  fmt 0%
        values: AC=0.4393549109, AE=0.416939215, AF=0.3894267424, AG=0.3426615366, AH=0.4176399531, AI=0.3794243432, AJ=0.3351988535
    AD  =Q38   <- as written in AD38  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6273921935
    AK:AL  =IF($D38=0,AA38,IF($E38=1,N38,($D$11*N38)+($D$12*AA38)))   <- as written in AK38  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.4176399531, AL=0.3794243432
[39] C="Kogi"
    D:E  ='Rapid Assessments'!P92   <- as written in D39  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H92   <- as written in F39  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H39="N/A", "N/A",H39*X39)   <- as written in K39  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K39   <- as written in N39  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K33   <- as written in P39  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9162705611, Q=0.7177287277, R=0.855715302, S=0.7346047836, T=0.6273921935, U=0.8408246644, V=0.7137578911, W=0.6164723927
    X:Z  =U39/R39   <- as written in X39  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9825986079, Y=0.9716216216, Z=0.9825949367
    AA:AB  =U39   <- as written in AA39  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.8408246644, AB=0.7137578911
    AC,AE:AJ  =IF($D39=0,P39,IF($E39=1,F39,($D$11*F39)+($D$12*P39)))   <- as written in AC39  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9162705611, AE=0.855715302, AF=0.7346047836, AG=0.6273921935, AH=0.8408246644, AI=0.7137578911, AJ=0.6164723927
    AD  =Q39   <- as written in AD39  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7177287277
    AK:AL  =IF($D39=0,AA39,IF($E39=1,N39,($D$11*N39)+($D$12*AA39)))   <- as written in AK39  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.8408246644, AL=0.7137578911
[40] C="Kwara"
    D:E  ='Rapid Assessments'!P93   <- as written in D40  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H93   <- as written in F40  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H40="N/A", "N/A",H40*X40)   <- as written in K40  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K40   <- as written in N40  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K34   <- as written in P40  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7177287277, Q=0.6373192852, R=0.6581661777, S=0.636326576, T=0.546982751, U=0.6313630302, V=0.6025744644, W=0.5281212768
    X:Z  =U40/R40   <- as written in X40  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9592760181, Y=0.9469578783, Z=0.9655172414
    AA:AB  =U40   <- as written in AA40  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.6313630302, AB=0.6025744644
    AC,AE:AJ  =IF($D40=0,P40,IF($E40=1,F40,($D$11*F40)+($D$12*P40)))   <- as written in AC40  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.7177287277, AE=0.6581661777, AF=0.636326576, AG=0.546982751, AH=0.6313630302, AI=0.6025744644, AJ=0.5281212768
    AD  =Q40   <- as written in AD40  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6373192852
    AK:AL  =IF($D40=0,AA40,IF($E40=1,N40,($D$11*N40)+($D$12*AA40)))   <- as written in AK40  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.6313630302, AL=0.6025744644
[41] C="Lagos"
    D:E  ='Rapid Assessments'!P94   <- as written in D41  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H94   <- as written in F41  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H41="N/A", "N/A",H41*X41)   <- as written in K41  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K41   <- as written in N41  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K35   <- as written in P41  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9371174536, Q=0.8567080111, R=0.9172632703, S=0.8944309595, T=0.8408246644, U=0.9172632703, V=0.879540322, W=0.7931746244
    X:Z  =U41/R41   <- as written in X41  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1, Y=0.9833518313, Z=0.9433293979
    AA:AB  =U41   <- as written in AA41  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.9172632703, AB=0.879540322
    AC,AE:AJ  =IF($D41=0,P41,IF($E41=1,F41,($D$11*F41)+($D$12*P41)))   <- as written in AC41  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9371174536, AE=0.9172632703, AF=0.8944309595, AG=0.8408246644, AH=0.9172632703, AI=0.879540322, AJ=0.7931746244
    AD  =Q41   <- as written in AD41  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.8567080111
    AK:AL  =IF($D41=0,AA41,IF($E41=1,N41,($D$11*N41)+($D$12*AA41)))   <- as written in AK41  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.9172632703, AL=0.879540322
[42] C="Nasarawa"
    D:E  ='Rapid Assessments'!P95   <- as written in D42  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H95   <- as written in F42  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H42="N/A", "N/A",H42*X42)   <- as written in K42  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K42   <- as written in N42  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K36   <- as written in P42  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7862256603, Q=0.5618733885, R=0.7137578911, S=0.642282831, T=0.5360629502, U=0.7038307994, V=0.6293776119, W=0.5033035477
    X:Z  =U42/R42   <- as written in X42  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9860917942, Y=0.9799072643, Z=0.9388888889
    AA:AB  =U42   <- as written in AA42  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7038307994, AB=0.6293776119
    AC,AE:AJ  =IF($D42=0,P42,IF($E42=1,F42,($D$11*F42)+($D$12*P42)))   <- as written in AC42  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.7862256603, AE=0.7137578911, AF=0.642282831, AG=0.5360629502, AH=0.7038307994, AI=0.6293776119, AJ=0.5033035477
    AD  =Q42   <- as written in AD42  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.5618733885
    AK:AL  =IF($D42=0,AA42,IF($E42=1,N42,($D$11*N42)+($D$12*AA42)))   <- as written in AK42  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7038307994, AL=0.6293776119
[43] C="Niger"
    D:E  ='Rapid Assessments'!P96   <- as written in D43  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H96   <- as written in F43  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H43="N/A", "N/A",H43*X43)   <- as written in K43  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K43   <- as written in N43  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K37   <- as written in P43  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.6621370144, Q=0.5420192052, R=0.6164723927, S=0.493376456, T=0.3911274118, U=0.570807771, V=0.4943691652, W=0.3931128301
    X:Z  =U43/R43   <- as written in X43  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9259259259, Y=1.002012072, Z=1.005076142
    AA:AB  =U43   <- as written in AA43  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.570807771, AB=0.4943691652
    AC,AE:AJ  =IF($D43=0,P43,IF($E43=1,F43,($D$11*F43)+($D$12*P43)))   <- as written in AC43  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.6621370144, AE=0.6164723927, AF=0.493376456, AG=0.3911274118, AH=0.570807771, AI=0.4943691652, AJ=0.3931128301
    AD  =Q43   <- as written in AD43  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.5420192052
    AK:AL  =IF($D43=0,AA43,IF($E43=1,N43,($D$11*N43)+($D$12*AA43)))   <- as written in AK43  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.570807771, AL=0.4943691652
[44] C="Ogun"
    D:E  ='Rapid Assessments'!P97   <- as written in D44  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H97   <- as written in F44  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H44="N/A", "N/A",H44*X44)   <- as written in K44  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K44   <- as written in N44  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K38   <- as written in P44  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7177287277, Q=0.5559171335, R=0.6621370144, S=0.5757713169, T=0.409988886, U=0.642282831, V=0.5618733885, W=0.3931128301
    X:Z  =U44/R44   <- as written in X44  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9700149925, Y=0.975862069, Z=0.9588377724
    AA:AB  =U44   <- as written in AA44  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.642282831, AB=0.5618733885
    AC,AE:AJ  =IF($D44=0,P44,IF($E44=1,F44,($D$11*F44)+($D$12*P44)))   <- as written in AC44  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.7177287277, AE=0.6621370144, AF=0.5757713169, AG=0.409988886, AH=0.642282831, AI=0.5618733885, AJ=0.3931128301
    AD  =Q44   <- as written in AD44  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.5559171335
    AK:AL  =IF($D44=0,AA44,IF($E44=1,N44,($D$11*N44)+($D$12*AA44)))   <- as written in AK44  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.642282831, AL=0.5618733885
[45] C="Ondo"
    D:E  ='Rapid Assessments'!P98   <- as written in D45  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H98   <- as written in F45  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H45="N/A", "N/A",H45*X45)   <- as written in K45  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K45   <- as written in N45  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K39   <- as written in P45  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7455245844, Q=0.6551880502, R=0.7286485286, S=0.6770276519, T=0.6214359385, U=0.7157433094, V=0.6512172136, W=0.6055525919
    X:Z  =U45/R45   <- as written in X45  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9822888283, Y=0.9618768328, Z=0.9744408946
    AA:AB  =U45   <- as written in AA45  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7157433094, AB=0.6512172136
    AC,AE:AJ  =IF($D45=0,P45,IF($E45=1,F45,($D$11*F45)+($D$12*P45)))   <- as written in AC45  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.7455245844, AE=0.7286485286, AF=0.6770276519, AG=0.6214359385, AH=0.7157433094, AI=0.6512172136, AJ=0.6055525919
    AD  =Q45   <- as written in AD45  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6551880502
    AK:AL  =IF($D45=0,AA45,IF($E45=1,N45,($D$11*N45)+($D$12*AA45)))   <- as written in AK45  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7157433094, AL=0.6512172136
[46] C="Osun"
    D:E  ='Rapid Assessments'!P99   <- as written in D46  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H99   <- as written in F46  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H46="N/A", "N/A",H46*X46)   <- as written in K46  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K46   <- as written in N46  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K40   <- as written in P46  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.9232195253, Q=0.7981381703, R=0.9073361786, S=0.8755694853, T=0.8090579711, U=0.8993945053, V=0.8219631903, W=0.6839766161
    X:Z  =U46/R46   <- as written in X46  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9912472648, Y=0.9387755102, Z=0.845398773
    AA:AB  =U46   <- as written in AA46  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.8993945053, AB=0.8219631903
    AC,AE:AJ  =IF($D46=0,P46,IF($E46=1,F46,($D$11*F46)+($D$12*P46)))   <- as written in AC46  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.9232195253, AE=0.9073361786, AF=0.8755694853, AG=0.8090579711, AH=0.8993945053, AI=0.8219631903, AJ=0.6839766161
    AD  =Q46   <- as written in AD46  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7981381703
    AK:AL  =IF($D46=0,AA46,IF($E46=1,N46,($D$11*N46)+($D$12*AA46)))   <- as written in AK46  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.8993945053, AL=0.8219631903
[47] C="Oyo"
    D:E  ='Rapid Assessments'!P100   <- as written in D47  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H100   <- as written in F47  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H47="N/A", "N/A",H47*X47)   <- as written in K47  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K47   <- as written in N47  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K41   <- as written in P47  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8189850628, Q=0.606545301, R=0.7504881303, S=0.6373192852, T=0.564851516, U=0.7455245844, V=0.6214359385, W=0.5658442252
    X:Z  =U47/R47   <- as written in X47  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9933862434, Y=0.9750778816, Z=1.001757469
    AA:AB  =U47   <- as written in AA47  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7455245844, AB=0.6214359385
    AC,AE:AJ  =IF($D47=0,P47,IF($E47=1,F47,($D$11*F47)+($D$12*P47)))   <- as written in AC47  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.8189850628, AE=0.7504881303, AF=0.6373192852, AG=0.564851516, AH=0.7455245844, AI=0.6214359385, AJ=0.5658442252
    AD  =Q47   <- as written in AD47  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.606545301
    AK:AL  =IF($D47=0,AA47,IF($E47=1,N47,($D$11*N47)+($D$12*AA47)))   <- as written in AK47  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7455245844, AL=0.6214359385
[48] C="Plateau"
    D:E  ='Rapid Assessments'!P101   <- as written in D48  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H101   <- as written in F48  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H48="N/A", "N/A",H48*X48)   <- as written in K48  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K48   <- as written in N48  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K42   <- as written in P48  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8706059395, Q=0.6978745444, R=0.7941673336, S=0.7733204411, T=0.6492317952, U=0.7802694053, V=0.6819911977, W=0.6055525919
    X:Z  =U48/R48   <- as written in X48  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9825, Y=0.8818998716, Z=0.9327217125
    AA:AB  =U48   <- as written in AA48  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7802694053, AB=0.6819911977
    AC,AE:AJ  =IF($D48=0,P48,IF($E48=1,F48,($D$11*F48)+($D$12*P48)))   <- as written in AC48  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.8706059395, AE=0.7941673336, AF=0.7733204411, AG=0.6492317952, AH=0.7802694053, AI=0.6819911977, AJ=0.6055525919
    AD  =Q48   <- as written in AD48  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6978745444
    AK:AL  =IF($D48=0,AA48,IF($E48=1,N48,($D$11*N48)+($D$12*AA48)))   <- as written in AK48  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7802694053, AL=0.6819911977
[49] C="Rivers"
    D:E  ='Rapid Assessments'!P102   <- as written in D49  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H102   <- as written in F49  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H49="N/A", "N/A",H49*X49)   <- as written in K49  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K49   <- as written in N49  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K43   <- as written in P49  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.8964163778, Q=0.8398319553, R=0.8894674136, S=0.8646496845, T=0.7753058594, U=0.8884747045, V=0.8467809195, W=0.7832475328
    X:Z  =U49/R49   <- as written in X49  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9988839286, Y=0.9793340987, Z=1.010243278
    AA:AB  =U49   <- as written in AA49  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.8884747045, AB=0.8467809195
    AC,AE:AJ  =IF($D49=0,P49,IF($E49=1,F49,($D$11*F49)+($D$12*P49)))   <- as written in AC49  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.8964163778, AE=0.8894674136, AF=0.8646496845, AG=0.7753058594, AH=0.8884747045, AI=0.8467809195, AJ=0.7832475328
    AD  =Q49   <- as written in AD49  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.8398319553
    AK:AL  =IF($D49=0,AA49,IF($E49=1,N49,($D$11*N49)+($D$12*AA49)))   <- as written in AK49  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.8884747045, AL=0.8467809195
[50] C="Sokoto"
    D:E  ='Rapid Assessments'!P103   <- as written in D50  (pattern 1 of 10 in this row)
        values: D=1, E=1
    F:J  ='Rapid Assessments'!H103   <- as written in F50  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=0.3297393031, G=0.1928631225, H=0.2531093988, I=0.2362743887, J=0.1697053572
    K:M  =IF(H50="N/A", "N/A",H50*X50)   <- as written in K50  (pattern 3 of 10 in this row)  fmt 0%
        values: K=0.1915897533, L=0.1823421913, M=0.1475698758
    N:O  =K50   <- as written in N50  (pattern 4 of 10 in this row)  fmt 0%
        values: N=0.1915897533, O=0.1823421913
    P:W  =MICS!K44   <- as written in P50  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.3345429893, Q=0.1896074509, R=0.2859002401, S=0.1826584867, T=0.1141615542, U=0.2164105984, V=0.1409647017, W=0.0992709167
    X:Z  =U50/R50   <- as written in X50  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.7569444444, Y=0.7717391304, Z=0.8695652174
    AA:AB  =U50   <- as written in AA50  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.2164105984, AB=0.1409647017
    AC,AE:AJ  =IF($D50=0,P50,IF($E50=1,F50,($D$11*F50)+($D$12*P50)))   <- as written in AC50  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.3297393031, AE=0.2531093988, AF=0.2362743887, AG=0.1697053572, AH=0.1915897533, AI=0.1823421913, AJ=0.1475698758
    AD  =Q50   <- as written in AD50  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.1896074509
    AK:AL  =IF($D50=0,AA50,IF($E50=1,N50,($D$11*N50)+($D$12*AA50)))   <- as written in AK50  (pattern 10 of 10 in this row)  fmt 0%
        values: AK=0.1915897533, AL=0.1823421913
[51] C="Taraba"
    D:E  ='Rapid Assessments'!P104   <- as written in D51  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H104   <- as written in F51  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H51="N/A", "N/A",H51*X51)   <- as written in K51  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K51   <- as written in N51  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K45   <- as written in P51  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7058162177, Q=0.6492317952, R=0.7097870544, S=0.6482390861, T=0.5201796035, U=0.7028380902, V=0.6144869744, W=0.5003254202
    X:Z  =U51/R51   <- as written in X51  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9902097902, Y=0.9479326187, Z=0.9618320611
    AA:AB  =U51   <- as written in AA51  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7028380902, AB=0.6144869744
    AC,AE:AJ  =IF($D51=0,P51,IF($E51=1,F51,($D$11*F51)+($D$12*P51)))   <- as written in AC51  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.7058162177, AE=0.7097870544, AF=0.6482390861, AG=0.5201796035, AH=0.7028380902, AI=0.6144869744, AJ=0.5003254202
    AD  =Q51   <- as written in AD51  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.6492317952
    AK:AL  =IF($D51=0,AA51,IF($E51=1,N51,($D$11*N51)+($D$12*AA51)))   <- as written in AK51  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7028380902, AL=0.6144869744
[52] C="Yobe"
    D:E  ='Rapid Assessments'!P105   <- as written in D52  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H105   <- as written in F52  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H52="N/A", "N/A",H52*X52)   <- as written in K52  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K52   <- as written in N52  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K46   <- as written in P52  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.7465172936, Q=0.7078016361, R=0.7326193652, S=0.7068089269, T=0.6373192852, U=0.7147506002, V=0.6760349427, W=0.6263994844
    X:Z  =U52/R52   <- as written in X52  (pattern 6 of 10 in this row)  fmt 0%
        values: X=0.9756097561, Y=0.9564606742, Z=0.9828660436
    AA:AB  =U52   <- as written in AA52  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.7147506002, AB=0.6760349427
    AC,AE:AJ  =IF($D52=0,P52,IF($E52=1,F52,($D$11*F52)+($D$12*P52)))   <- as written in AC52  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.7465172936, AE=0.7326193652, AF=0.7068089269, AG=0.6373192852, AH=0.7147506002, AI=0.6760349427, AJ=0.6263994844
    AD  =Q52   <- as written in AD52  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.7078016361
    AK:AL  =IF($D52=0,AA52,IF($E52=1,N52,($D$11*N52)+($D$12*AA52)))   <- as written in AK52  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.7147506002, AL=0.6760349427
[53] C="Zamfara"
    D:E  ='Rapid Assessments'!P106   <- as written in D53  (pattern 1 of 10 in this row)
        values: D=0, E=0
    F:J  ='Rapid Assessments'!H106   <- as written in F53  (pattern 2 of 10 in this row)  fmt 0.0%
        values: F=N/A, G=N/A, H=N/A, I=N/A, J=N/A
    K:M  =IF(H53="N/A", "N/A",H53*X53)   <- as written in K53  (pattern 3 of 10 in this row)
        values: K=N/A, L=N/A, M=N/A
    N:O  =K53   <- as written in N53  (pattern 4 of 10 in this row)
        values: N=N/A, O=N/A
    P:W  =MICS!K47   <- as written in P53  (pattern 5 of 10 in this row)  fmt 0.0%
        values: P=0.5042962568, Q=0.4566462168, R=0.4467191251, S=0.350426336, T=0.2461918734, U=0.4556535077, V=0.3524117543, W=0.2660460568
    X:Z  =U53/R53   <- as written in X53  (pattern 6 of 10 in this row)  fmt 0%
        values: X=1.02, Y=1.005665722, Z=1.080645161
    AA:AB  =U53   <- as written in AA53  (pattern 7 of 10 in this row)  fmt 0.0%
        values: AA=0.4556535077, AB=0.3524117543
    AC,AE:AJ  =IF($D53=0,P53,IF($E53=1,F53,($D$11*F53)+($D$12*P53)))   <- as written in AC53  (pattern 8 of 10 in this row)  fmt 0.0%
        values: AC=0.5042962568, AE=0.4467191251, AF=0.350426336, AG=0.2461918734, AH=0.4556535077, AI=0.3524117543, AJ=0.2660460568
    AD  =Q53   <- as written in AD53  (pattern 9 of 10 in this row)  fmt 0.0%
        values: AD=0.4566462168
    AK:AL  =IF($D53=0,AA53,IF($E53=1,N53,($D$11*N53)+($D$12*AA53)))   <- as written in AK53  (pattern 10 of 10 in this row)  fmt 0.0%
        values: AK=0.4556535077, AL=0.3524117543
[55] B="Contribution of different vaccines to overall effect size"
[56] B="Source:" | C="GiveWell, New Incentives CEA supplemental information, 2023 (unpublished)" [note]
[57] B="Notes:" | C="We want to aggregate coverage estimates for individual vaccine doses to a single estimate of baseline coverage, such that greater weight is given to vaccine doses which contribute more to the primary benefit of New Incentives' program (averting under 5 deaths from vaccine-preventable diseases). To do this, we use the below table which reports the contribution of each vaccine dose to the primary pr…"
[59] C="Percent contribution to under 5 mortality reduction, with Penta aggregated"
[60] E="Abia" | F="Adamawa" | G="Akwa Ibom" | H="Anambra" | I="Bauchi" | J="Bayelsa" | K="Benue" | L="Borno" | M="Cross River" | N="Delta" | O="Ebonyi" | P="Edo" | Q="Ekiti" | R="Enugu" | S="Federal Capital Territory" | T="Gombe" | U="Imo" | V="Jigawa" | W="Kaduna" | X="Kano" | Y="Katsina" | Z="Kebbi" | AA="Kogi" | AB="Kwara" | AC="Lagos" | AD="Nasarawa" | AE="Niger" | AF="Ogun" | AG="Ondo" | AH="Osun" | AI="Oyo" | AJ="Plateau" | AK="Rivers" | AL="Sokoto" | AM="Taraba" | AN="Yobe" | AO="Zamfara"
[61]
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1dAJuUo9qUJXqwQX5_CqTfLqmJiyn5pcoyfJbZh15c8Q/edit#gid=1089704248", "'Vaccination coverage at time of IHME data'!A119:AM128")   <- Google-only formula recovered from the export wrapper, as in C61; the stored result is all the export keeps  fmt 0.000
        values: C=BCG
    E:AO  entered values: E=0.1568904998, F=0.1955014249, G=0.1383991873, H=0.1324236456, I=0.2423249954, J=0.1110318011, K=0.1572405611, L=0.168909383, M=0.1721329469, N=0.1542819825, O=0.1971224346, P=0.1998691949, Q=0.2012236409, R=0.1868982887, S=0.1869125011, T=0.1815755006, U=0.1927538886, V=0.2606549507, W=0.1570543594, X=0.1698611121, Y=0.2234663985, Z=0.2175189614, AA=0.1296174444, AB=0.1242660164, AC=0.1503784521, AD=0.1651989993, AE=0.1557762367, AF=0.1411560794, AG=0.1536276766, AH=0.182133123, AI=0.1166378055, AJ=0.1982220645, AK=0.1573929091, AL=0.2274729616, AM=0.1599648497, AN=0.2147011622, AO=0.2694450449  fmt 0.000
    D  EMPTY (no value, no formula)
[62] C="Measles1"
    E:AO  entered values: E=0.03010308046, F=0.03746899051, G=0.05601512883, H=0.03915282765, I=0.06550141045, J=0.06632501725, K=0.04049054023, L=0.08350115966, M=0.06171469619, N=0.04667963774, O=0.04460704379, P=0.05573272641, Q=0.07178448269, R=0.0549028286, S=0.04403507994, T=0.05215475569, U=0.04009086591, V=0.07006125195, W=0.06196333626, X=0.03732747123, Y=0.0876299321, Z=0.08790597132, AA=0.06983880815, AB=0.1026481638, AC=0.05644812635, AD=0.05522576421, AE=0.05853691823, AF=0.05077294814, AG=0.05553455419, AH=0.06369047941, AI=0.06713810353, AJ=0.05600386699, AK=0.04857631201, AL=0.07048676245, AM=0.04099399752, AN=0.08862497305, AO=0.08112434132  fmt 0.000
[63] C="Penta1"
    E:AO  entered values: E=0.05221154408, F=0.05440291428, G=0.07718914594, H=0.08950273934, I=0.05628796134, J=0.08036703117, K=0.06393999653, L=0.08192194225, M=0.07680886169, N=0.0667807812, O=0.06596184075, P=0.06594656272, Q=0.05898741577, R=0.0799274214, S=0.06668803321, T=0.06722783031, U=0.06674518269, V=0.05604464004, W=0.06992394982, X=0.05675467748, Y=0.06230500006, Z=0.07131744613, AA=0.1265978757, AB=0.08097489187, AC=0.0699659767, AD=0.07188258338, AE=0.06730750034, AF=0.07437025612, AG=0.06218503547, AH=0.07098867024, AI=0.09502504322, AJ=0.06180904529, AK=0.06346659709, AL=0.06065252572, AM=0.05661101027, AN=0.07143040619, AO=0.06304599931  fmt 0.000
[64] C="Penta2"
    E:AO  entered values: E=0.08204671212, F=0.08549029387, G=0.1212972293, H=0.1406471618, I=0.08845251068, J=0.126291049, K=0.1004771374, L=0.1287344807, M=0.1206996398, N=0.1049412276, O=0.1036543212, P=0.1036303128, Q=0.09269451049, R=0.1256002336, S=0.1047954808, T=0.1056437333, U=0.1048852871, V=0.08807014863, W=0.1098804926, X=0.08918592176, Y=0.09790785723, Z=0.1120702725, AA=0.1989395189, AB=0.1272462587, AC=0.1099465348, AD=0.1129583453, AE=0.1057689291, AF=0.1168675453, AG=0.09771934145, AH=0.1115536247, AI=0.1493250679, AJ=0.09712849975, AK=0.09973322399, AL=0.09531111185, AM=0.088960159, AN=0.1122477812, AO=0.09907228464  fmt 0.000
[65] C="Penta3"
    E:AO  entered values: E=0.01491758402, F=0.01554368979, G=0.0220540417, H=0.02557221124, I=0.01608227467, J=0.02296200891, K=0.01826857044, L=0.02340626921, M=0.02194538905, N=0.0190802232, O=0.01884624021, P=0.01884187506, Q=0.01685354736, R=0.02283640612, S=0.01905372378, T=0.01920795152, U=0.0190700522, V=0.0160127543, W=0.01997827138, X=0.01621562214, Y=0.01780142859, Z=0.02037641318, AA=0.03617082162, AB=0.02313568339, AC=0.01999027906, AD=0.02053788097, AE=0.01923071438, AF=0.02124864461, AG=0.01776715299, AH=0.02028247721, AI=0.02715001235, AJ=0.01765972723, AK=0.01813331345, AL=0.01732929306, AM=0.01617457436, AN=0.02040868748, AO=0.01801314266  fmt 0.000
[66] C="PCV1"
    E:AO  entered values: E=0.1541440432, F=0.1495337569, G=0.1536747337, H=0.1621258862, I=0.1198055052, J=0.126254003, K=0.139575417, L=0.1012919151, M=0.1501047222, N=0.1543580551, O=0.1536491697, P=0.1635143324, Q=0.1507483882, R=0.1451888336, S=0.1549095319, T=0.1406578687, U=0.1597223334, V=0.1148173535, W=0.1481471325, X=0.1440151332, Y=0.1087314722, Z=0.1122334473, AA=0.1212395442, AB=0.1331743332, AC=0.1449041188, AD=0.1451709228, AE=0.1447542243, AF=0.1482873598, AG=0.1662570408, AH=0.144820498, AI=0.148059987, AJ=0.1442646774, AK=0.1576039004, AL=0.1124343256, AM=0.1547950208, AN=0.1120933664, AO=0.09618021332  fmt 0.000
[67] C="PCV2"
    E:AO  entered values: E=0.2422263537, F=0.234981618, G=0.2414888672, H=0.2547692497, I=0.1882657938, J=0.1983991476, K=0.2193327981, L=0.1591730094, M=0.2358788491, N=0.2425626581, O=0.2414486953, P=0.2569510938, Q=0.2368903242, R=0.2281538814, S=0.2434292644, T=0.2210337936, U=0.2509922382, V=0.1804272698, W=0.2328026368, X=0.2263094951, Y=0.1708637421, Z=0.1763668458, AA=0.1905192838, AB=0.2092739521, AC=0.2277064723, AD=0.2281257358, AE=0.2274709238, AF=0.2330229939, AG=0.2612610641, AH=0.2275750683, AI=0.2326656938, AJ=0.2267016359, AK=0.2476632721, AL=0.1766825116, AM=0.2432493184, AN=0.1761467186, AO=0.1511403352  fmt 0.000
[68] C="PCV3"
    E:AO  entered values: E=0.04404115521, F=0.04272393055, G=0.04390706676, H=0.04632168176, I=0.03423014433, J=0.03607257229, K=0.03987869056, L=0.02894054716, M=0.04288706347, N=0.04410230147, O=0.04389976278, P=0.04671838069, Q=0.04307096804, R=0.0414825239, S=0.04425986626, T=0.04018796248, U=0.0456349524, V=0.03280495815, W=0.04232775214, X=0.04114718092, Y=0.03106613493, Z=0.03206669923, AA=0.03463986978, AB=0.03804980948, AC=0.04140117679, AD=0.04147740651, AE=0.04135834979, AF=0.04236781708, AG=0.04750201166, AH=0.04137728515, AI=0.04230285343, AJ=0.04121847925, AK=0.04502968584, AL=0.03212409302, AM=0.04422714881, AN=0.0320266761, AO=0.02748006095  fmt 0.000
[69] C="Rota1"
    E:AO  entered values: E=0.1899061733, F=0.156700374, G=0.1240784095, H=0.09306190724, I=0.1606919935, J=0.1974527643, K=0.1876768454, L=0.1905030995, M=0.1001536569, N=0.1421311631, O=0.1111889179, P=0.07547619295, Q=0.108584714, R=0.09775814518, S=0.1155290408, T=0.1464640132, U=0.1020894196, V=0.1539406719, W=0.1342337589, X=0.1863058781, Y=0.1701938291, Z=0.1446223517, AA=0.07857130848, AB=0.1370462574, AC=0.1523700336, AD=0.1355090075, AE=0.1528267729, AF=0.1461204023, AG=0.1174242043, AH=0.1169419579, AI=0.1034411182, AJ=0.1334432032, AK=0.1380406681, AL=0.1763804529, AM=0.1657703329, AN=0.1464721945, AO=0.165323791  fmt 0.000
[70] C="Rota2"
    E:AO  entered values: E=0.03351285412, F=0.02765300717, G=0.02189618991, H=0.01642268951, I=0.02835741062, J=0.03484460546, K=0.0331194433, L=0.03361819403, M=0.01767417475, N=0.02508196996, O=0.01962157375, P=0.01331932817, Q=0.01916200836, R=0.01725143739, S=0.02038747779, T=0.02584659056, U=0.01801577993, V=0.02716600093, W=0.02368831039, X=0.03287750791, Y=0.03003420514, Z=0.02552159148, AA=0.01386552503, AB=0.02418463366, AC=0.02688882946, AD=0.02391335426, AE=0.02696943051, AF=0.02578595334, AG=0.02072191841, AH=0.02063681611, AI=0.01825431498, AJ=0.02354880056, AK=0.0243601179, AL=0.03112596227, AM=0.02925358817, AN=0.02584803433, AO=0.02917478665  fmt 0.000
[72] D="Average" | E="Minimum" | F="Maximum" | G="Range"
[73] C="BCG"
    D  =AVERAGE(E61:AO61)   <- as written in D73  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.1770280671
    E  =MIN(E61:AO61)   <- as written in E73  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.1110318011
    F  =MAX(E61:AO61)   <- as written in F73  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.2694450449
    G  =F73-E73   <- as written in G73  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.1584132438
[74] C="Measles1"
    D  =AVERAGE(E62:AO62)   <- as written in D74  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.05948087444
    E  =MIN(E62:AO62)   <- as written in E74  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.03010308046
    F  =MAX(E62:AO62)   <- as written in F74  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1026481638
    G  =F74-E74   <- as written in G74  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.07254508335
[75] C="Penta1"
    D  =AVERAGE(E63:AO63)   <- as written in D75  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.06982584689
    E  =MIN(E63:AO63)   <- as written in E75  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.05221154408
    F  =MAX(E63:AO63)   <- as written in F75  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1265978757
    G  =F75-E75   <- as written in G75  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.07438633158
[76] C="Penta2"
    D  =AVERAGE(E64:AO64)   <- as written in D76  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.1097263308
    E  =MIN(E64:AO64)   <- as written in E76  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.08204671212
    F  =MAX(E64:AO64)   <- as written in F76  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1989395189
    G  =F76-E76   <- as written in G76  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.1168928068
[77] C="Penta3"
    D  =AVERAGE(E65:AO65)   <- as written in D77  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.01995024197
    E  =MIN(E65:AO65)   <- as written in E77  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.01491758402
    F  =MAX(E65:AO65)   <- as written in F77  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.03617082162
    G  =F77-E77   <- as written in G77  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.0212532376
[78] C="PCV1"
    D  =AVERAGE(E66:AO66)   <- as written in D78  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.1400335829
    E  =MIN(E66:AO66)   <- as written in E78  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.09618021332
    F  =MAX(E66:AO66)   <- as written in F78  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1662570408
    G  =F78-E78   <- as written in G78  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.07007682748
[79] C="PCV2"
    D  =AVERAGE(E67:AO67)   <- as written in D79  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.2200527731
    E  =MIN(E67:AO67)   <- as written in E79  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.1511403352
    F  =MAX(E67:AO67)   <- as written in F79  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.2612610641
    G  =F79-E79   <- as written in G79  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.1101207289
[80] C="PCV3"
    D  =AVERAGE(E68:AO68)   <- as written in D80  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.04000959511
    E  =MIN(E68:AO68)   <- as written in E80  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.02748006095
    F  =MAX(E68:AO68)   <- as written in F80  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.04750201166
    G  =F80-E80   <- as written in G80  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.02002195071
[81] C="Rota1"
    D  =AVERAGE(E69:AO69)   <- as written in D81  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.1393087845
    E  =MIN(E69:AO69)   <- as written in E81  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.07547619295
    F  =MAX(E69:AO69)   <- as written in F81  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.1974527643
    G  =F81-E81   <- as written in G81  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.1219765713
[82] C="Rota2"
    D  =AVERAGE(E70:AO70)   <- as written in D82  (pattern 1 of 4 in this row)  fmt 0.000
        values: D=0.02458390314
    E  =MIN(E70:AO70)   <- as written in E82  (pattern 2 of 4 in this row)  fmt 0.000
        values: E=0.01331932817
    F  =MAX(E70:AO70)   <- as written in F82  (pattern 3 of 4 in this row)  fmt 0.000
        values: F=0.03484460546
    G  =F82-E82   <- as written in G82  (pattern 4 of 4 in this row)  fmt 0.000
        values: G=0.02152527729
[84] B="Aggregate baseline coverage estimates by state"
[85] B="Note:" | C="States highlighted in yellow represent those for which GiveWell has provided funding"
[87] C="State" | D="Region" | E="BCG" | F="Measles" | G="PENTA 1" | H="PENTA 2" | I="PENTA 3" | J="PCV 1" | K="PCV 2" | L="PCV 3" | M="Rota 1" | N="Rota 2" | O="Aggregate vaccine coverage"
[88] C="Abia" | D="South East"
    E:N  =AC17   <- as written in E88  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8984017961, F=0.7435391661, G=0.8755694853, H=0.8537298836, I=0.7445318752, J=0.8815257403, K=0.8447955011, L=0.6601515961, M=0.8815257403, N=0.8447955011
    O  =SUMPRODUCT((E88:N88),TRANSPOSE(E61:E70))   <- as written in O88  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.8555069107
[89] C="Adamawa" | D="North East"
    E:N  =AC18   <- as written in E89  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.7845425309, F=0.6085307194, G=0.7407664979, H=0.6593582866, I=0.5583312716, J=0.7378034319, K=0.6623283689, L=0.5572954065, M=0.7378034319, N=0.6623283689
    O  =SUMPRODUCT((E89:N89),TRANSPOSE(F61:F70))   <- as written in O89  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7052281384
[90] C="Akwa Ibom" | D="South Central"
    E:N  =AC19   <- as written in E90  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.849759047, F=0.7147506002, G=0.855715302, H=0.8169996444, I=0.7256704011, J=0.8368538278, K=0.8100506803, L=0.6998599627, M=0.8368538278, N=0.8100506803
    O  =SUMPRODUCT((E90:N90),TRANSPOSE(G61:G70))   <- as written in O90  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.815321324
[91] C="Anambra" | D="South East"
    E:N  =AC20   <- as written in E91  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8378465369, F=0.6661078511, G=0.8229558994, H=0.7485027119, I=0.7306339469, J=0.8229558994, K=0.7445318752, L=0.7306339469, M=0.8229558994, N=0.7445318752
    O  =SUMPRODUCT((E91:N91),TRANSPOSE(H61:H70))   <- as written in O91  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.78040975
[92] C="Bauchi" | D="North East"
    E:N  =AC21   <- as written in E92  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.5296892963, F=0.3057544234, G=0.4777387618, H=0.4301897475, I=0.3355310417, J=0.4687035133, K=0.4347662342, L=0.3355310417, M=0.4687035133, N=0.4347662342
    O  =SUMPRODUCT((E92:N92),TRANSPOSE(I61:I70))   <- as written in O92  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4558586028
[93] C="Bayelsa" | D="South Central"
    E:N  =AC22   <- as written in E93  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7832475328, F=0.6591588869, G=0.7693496044, H=0.7544589669, I=0.6968818352, J=0.7653787678, K=0.7455245844, L=0.6601515961, M=0.7653787678, N=0.7455245844
    O  =SUMPRODUCT((E93:N93),TRANSPOSE(J61:J70))   <- as written in O93  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7492582786
[94] C="Benue" | D="North Central"
    E:N  =AC23   <- as written in E94  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8110433894, F=0.6750422336, G=0.8021090069, H=0.7395683294, I=0.6234213569, J=0.7822548236, K=0.7058162177, L=0.558895261, M=0.7822548236, N=0.7058162177
    O  =SUMPRODUCT((E94:N94),TRANSPOSE(K61:K70))   <- as written in O94  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7483148732
[95] C="Borno" | D="North East"
    E:N  =AC24   <- as written in E95  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.6432755402, F=0.3841784476, G=0.5747786077, H=0.4496972527, I=0.2988054593, J=0.535070241, K=0.3752440651, L=0.3027762959, M=0.535070241, N=0.3752440651
    O  =SUMPRODUCT((E95:N95),TRANSPOSE(L61:L70))   <- as written in O95  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4899441591
[96] C="Cross River" | D="South Central"
    E:N  =AC25   <- as written in E96  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9242122345, F=0.7901964969, G=0.9242122345, H=0.9113070153, I=0.7445318752, J=0.9242122345, K=0.9113070153, L=0.7266631102, M=0.9242122345, N=0.9113070153
    O  =SUMPRODUCT((E96:N96),TRANSPOSE(M61:M70))   <- as written in O96  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.8986962241
[97] C="Delta" | D="South Central"
    E:N  =AC26   <- as written in E97  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8289121544, F=0.7266631102, G=0.8040944253, H=0.7494954211, I=0.6939037077, J=0.7862256603, K=0.7286485286, L=0.6879474527, M=0.7862256603, N=0.7286485286
    O  =SUMPRODUCT((E97:N97),TRANSPOSE(N61:N70))   <- as written in O97  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7658638041
[98] C="Ebonyi" | D="South East"
    E:N  =AC27   <- as written in E98  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9857602028, F=0.9162705611, G=0.9837747845, H=0.9827820753, I=0.9798039478, J=0.9847674937, K=0.9827820753, L=0.9798039478, M=0.9847674937, N=0.9827820753
    O  =SUMPRODUCT((E98:N98),TRANSPOSE(O61:O70))   <- as written in O98  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.9808066788
[99] C="Edo" | D="South Central"
    E:N  =AC28   <- as written in E99  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9162705611, F=0.7921819153, G=0.915277852, H=0.9013799236, I=0.8209704811, J=0.8884747045, K=0.8487663378, L=0.7683568953, M=0.8884747045, N=0.8487663378
    O  =SUMPRODUCT((E99:N99),TRANSPOSE(P61:P70))   <- as written in O99  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.8741529149
[100] C="Ekiti" | D="South West"
    E:N  =AC29   <- as written in E100  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9827820753, F=0.9381101628, G=0.939102872, H=0.9361247445, I=0.8428100828, J=0.9490299637, K=0.8884747045, L=0.8239486086, M=0.9490299637, N=0.8884747045
    O  =SUMPRODUCT((E100:N100),TRANSPOSE(Q61:Q70))   <- as written in O100  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.9305731255
[101] C="Enugu" | D="South East"
    E:N  =AC30   <- as written in E101  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9837747845, F=0.7901964969, G=0.9778185295, H=0.9599497645, I=0.9013799236, J=0.9778185295, K=0.9520080912, L=0.8993945053, M=0.9778185295, N=0.9520080912
    O  =SUMPRODUCT((E101:N101),TRANSPOSE(R61:R70))   <- as written in O101  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.9550536137
[102] C="FCT" | D="South Central"
    E:N  =AC31   <- as written in E102  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.945059127, F=0.8884747045, G=0.945059127, H=0.8884747045, I=0.8984017961, J=0.8884747045, K=0.8984017961, L=0.8656423936, M=0.8884747045, N=0.8984017961
    O  =SUMPRODUCT((E102:N102),TRANSPOSE(S61:S70))   <- as written in O102  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.9046220703
[103] C="Gombe" | D="North East"
    E:N  =AC32   <- as written in E103  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.6786471243, F=0.3643242643, G=0.6301772314, H=0.5894673218, I=0.4648869934, J=0.606923459, K=0.5376586705, L=0.4514297384, M=0.606923459, N=0.5376586705
    O  =SUMPRODUCT((E103:N103),TRANSPOSE(T61:T70))   <- as written in O103  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.5809358639
[104] C="Imo" | D="South East"
    E:N  =AC33   <- as written in E104  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9400955811, F=0.7475100028, G=0.9341393261, H=0.9252049436, I=0.8815257403, J=0.9281830711, K=0.9053507603, L=0.8487663378, M=0.9281830711, N=0.9053507603
    O  =SUMPRODUCT((E104:N104),TRANSPOSE(U61:U70))   <- as written in O104  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.9126650923
[105] C="Jigawa" | D="North West"
    E:N  =AC34   <- as written in E105  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.5817966533, F=0.5549244244, G=0.5491004244, H=0.4926189747, I=0.3759795521, J=0.5419460215, K=0.4847580337, L=0.3721273025, M=0.5419460215, N=0.4847580337
    O  =SUMPRODUCT((E105:N105),TRANSPOSE(V61:V70))   <- as written in O105  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.529198977
[106] C="Kaduna" | D="North West"
    E:N  =AC35   <- as written in E106  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.6900578914, F=0.5628660977, G=0.6459469493, H=0.5716541505, I=0.4953860834, J=0.6406085448, K=0.5561808051, L=0.4847061181, M=0.6406085448, N=0.5561808051
    O  =SUMPRODUCT((E106:N106),TRANSPOSE(W61:W70))   <- as written in O106  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6051988944
[107] C="Kano" | D="North West"
    E:N  =AC36   <- as written in E107  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.5779717452, F=0.4020472126, G=0.5288529513, H=0.4648202993, I=0.3868291691, J=0.5240364399, K=0.4608643819, L=0.3640208455, M=0.5240364399, N=0.4608643819
    O  =SUMPRODUCT((E107:N107),TRANSPOSE(X61:X70))   <- as written in O107  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4984540467
[108] C="Katsina" | D="North West"
    E:N  =AC37   <- as written in E108  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.4987018666, F=0.433813906, G=0.4679219451, H=0.4256224883, I=0.3613572413, J=0.457327486, K=0.4009619579, L=0.342938547, M=0.457327486, N=0.4009619579
    O  =SUMPRODUCT((E108:N108),TRANSPOSE(Y61:Y70))   <- as written in O108  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4454829472
[109] C="Kebbi" | D="North West"
    E:N  =AC38   <- as written in E109  (pattern 1 of 2 in this row)  fmt 0%
        values: E=0.4393549109, F=0.6273921935, G=0.416939215, H=0.3894267424, I=0.3426615366, J=0.4176399531, K=0.3794243432, L=0.3351988535, M=0.4176399531, N=0.3794243432
    O  =SUMPRODUCT((E109:N109),TRANSPOSE(Z61:Z70))   <- as written in O109  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4257033106
[110] C="Kogi" | D="North Central"
    E:N  =AC39   <- as written in E110  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9162705611, F=0.7177287277, G=0.855715302, H=0.7346047836, I=0.6273921935, J=0.8408246644, K=0.7137578911, L=0.6164723927, M=0.8408246644, N=0.7137578911
    O  =SUMPRODUCT((E110:N110),TRANSPOSE(AA61:AA70))   <- as written in O110  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7812986068
[111] C="Kwara" | D="North Central"
    E:N  =AC40   <- as written in E111  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7177287277, F=0.6373192852, G=0.6581661777, H=0.636326576, I=0.546982751, J=0.6313630302, K=0.6025744644, L=0.5281212768, M=0.6313630302, N=0.6025744644
    O  =SUMPRODUCT((E111:N111),TRANSPOSE(AB61:AB70))   <- as written in O111  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6329072623
[112] C="Lagos" | D="South West"
    E:N  =AC41   <- as written in E112  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9371174536, F=0.8567080111, G=0.9172632703, H=0.8944309595, I=0.8408246644, J=0.9172632703, K=0.879540322, L=0.7931746244, M=0.9172632703, N=0.879540322
    O  =SUMPRODUCT((E112:N112),TRANSPOSE(AC61:AC70))   <- as written in O112  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.8980508168
[113] C="Nasarawa" | D="North Central"
    E:N  =AC42   <- as written in E113  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7862256603, F=0.5618733885, G=0.7137578911, H=0.642282831, I=0.5360629502, J=0.7038307994, K=0.6293776119, L=0.5033035477, M=0.7038307994, N=0.6293776119
    O  =SUMPRODUCT((E113:N113),TRANSPOSE(AD61:AD70))   <- as written in O113  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6728358097
[114] C="Niger" | D="North Central"
    E:N  =AC43   <- as written in E114  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.6621370144, F=0.5420192052, G=0.6164723927, H=0.493376456, I=0.3911274118, J=0.570807771, K=0.4943691652, L=0.3931128301, M=0.570807771, N=0.4943691652
    O  =SUMPRODUCT((E114:N114),TRANSPOSE(AE61:AE70))   <- as written in O114  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.54797963
[115] C="Ogun" | D="South West"
    E:N  =AC44   <- as written in E115  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7177287277, F=0.5559171335, G=0.6621370144, H=0.5757713169, I=0.409988886, J=0.642282831, K=0.5618733885, L=0.3931128301, M=0.642282831, N=0.5618733885
    O  =SUMPRODUCT((E115:N115),TRANSPOSE(AF61:AF70))   <- as written in O115  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6059475566
[116] C="Ondo" | D="South West"
    E:N  =AC45   <- as written in E116  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7455245844, F=0.6551880502, G=0.7286485286, H=0.6770276519, I=0.6214359385, J=0.7157433094, K=0.6512172136, L=0.6055525919, M=0.7157433094, N=0.6512172136
    O  =SUMPRODUCT((E116:N116),TRANSPOSE(AG61:AG70))   <- as written in O116  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6888697559
[117] C="Osun" | D="South West"
    E:N  =AC46   <- as written in E117  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9232195253, F=0.7981381703, G=0.9073361786, H=0.8755694853, I=0.8090579711, J=0.8993945053, K=0.8219631903, L=0.6839766161, M=0.8993945053, N=0.8219631903
    O  =SUMPRODUCT((E117:N117),TRANSPOSE(AH61:AH70))   <- as written in O117  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.8652257388
[118] C="Oyo" | D="South West"
    E:N  =AC47   <- as written in E118  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8189850628, F=0.606545301, G=0.7504881303, H=0.6373192852, I=0.564851516, J=0.7455245844, K=0.6214359385, L=0.5658442252, M=0.7455245844, N=0.6214359385
    O  =SUMPRODUCT((E118:N118),TRANSPOSE(AI61:AI70))   <- as written in O118  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6854333533
[119] C="Plateau" | D="North Central"
    E:N  =AC48   <- as written in E119  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8706059395, F=0.6978745444, G=0.7941673336, H=0.7733204411, I=0.6492317952, J=0.7802694053, K=0.6819911977, L=0.6055525919, M=0.7802694053, N=0.6819911977
    O  =SUMPRODUCT((E119:N119),TRANSPOSE(AJ61:AJ70))   <- as written in O119  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7596359298
[120] C="Rivers" | D="South Central"
    E:N  =AC49   <- as written in E120  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.8964163778, F=0.8398319553, G=0.8894674136, H=0.8646496845, I=0.7753058594, J=0.8884747045, K=0.8467809195, L=0.7832475328, M=0.8884747045, N=0.8467809195
    O  =SUMPRODUCT((E120:N120),TRANSPOSE(AK61:AK70))   <- as written in O120  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.8669164826
[121] C="Sokoto" | D="North West"
    E:N  =AC50   <- as written in E121  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.3297393031, F=0.1896074509, G=0.2531093988, H=0.2362743887, I=0.1697053572, J=0.1915897533, K=0.1823421913, L=0.1475698758, M=0.1915897533, N=0.1823421913
    O  =SUMPRODUCT((E121:N121),TRANSPOSE(AL61:AL70))   <- as written in O121  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2271505171
[122] C="Taraba" | D="North East"
    E:N  =AC51   <- as written in E122  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7058162177, F=0.6492317952, G=0.7097870544, H=0.6482390861, I=0.5201796035, J=0.7028380902, K=0.6144869744, L=0.5003254202, M=0.7028380902, N=0.6144869744
    O  =SUMPRODUCT((E122:N122),TRANSPOSE(AM61:AM70))   <- as written in O122  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.6606662843
[123] C="Yobe" | D="North East"
    E:N  =AC52   <- as written in E123  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.7465172936, F=0.7078016361, G=0.7326193652, H=0.7068089269, I=0.6373192852, J=0.7147506002, K=0.6760349427, L=0.6263994844, M=0.7147506002, N=0.6760349427
    O  =SUMPRODUCT((E123:N123),TRANSPOSE(AN61:AN70))   <- as written in O123  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.7091098086
[124] C="Zamfara" | D="North West"
    E:N  =AC53   <- as written in E124  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.5042962568, F=0.4566462168, G=0.4467191251, H=0.350426336, I=0.2461918734, J=0.4556535077, K=0.3524117543, L=0.2660460568, M=0.4556535077, N=0.3524117543
    O  =SUMPRODUCT((E124:N124),TRANSPOSE(AO61:AO70))   <- as written in O124  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4302526789
```
