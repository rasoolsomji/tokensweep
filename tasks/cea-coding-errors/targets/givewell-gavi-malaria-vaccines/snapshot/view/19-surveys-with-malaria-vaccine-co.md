# Surveys with malaria vaccine co

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="ISO3" | B="Year" | C="Source" | D="Country" | E="Admin1" [note] | F="Reporting" | G="Vaccine_ID" | H="Mean" | I="Lower" | J="Upper" | K="n (sample)" | L="Dropout" | M="Relative dropout"
[2] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="bcg"
    B  entered values: B=2025
    H:J  entered values: H=0.828, I=0.821, J=0.835  fmt 0%
    K  entered values: K=4735  fmt #,##0
[3] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="vpo0"
    B  entered values: B=2025
    H:J  entered values: H=0.769, I=0.761, J=0.776  fmt 0%
    K  entered values: K=4735  fmt #,##0
[4] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="penta1" | N="Average"
    B  entered values: B=2025
    H:J  entered values: H=0.863, I=0.847, J=0.861  fmt 0%
    K  entered values: K=4735  fmt #,##0
[5] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="penta2" | O="Malvac1 relative to Penta3"
    B  entered values: B=2025
    H:J  entered values: H=0.78, I=0.764, J=0.781  fmt 0%
    K  entered values: K=4735  fmt #,##0
    L  =H5/H4   <- as written in L5  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.9038238702
    N  =AVERAGE(M20,M43,M53)   <- as written in N5  (pattern 2 of 2 in this row)  fmt 0%
        values: N=1.124539814
    M  EMPTY (no value, no formula)
[6] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="penta3" | O="Malvac1 relative to Penta3/Measles1"
    B  entered values: B=2025
    H:J  entered values: H=0.643, I=0.626, J=0.647  fmt 0%
    K  entered values: K=4735  fmt #,##0
    L  =H6/H5   <- as written in L6  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.8243589744
    N  =AVERAGE(M21,M44,M54)   <- as written in N6  (pattern 2 of 2 in this row)  fmt 0%
        values: N=1.015065639
    M  EMPTY (no value, no formula)
[7] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="vpo1" | O="Malvac dropout relative to Penta"
    B  entered values: B=2025
    H:J  entered values: H=0.854, I=0.836, J=0.848  fmt 0%
    K  entered values: K=4735  fmt #,##0
    N  =AVERAGE(M22,M45,O54)   <- as written in N7  fmt 0%
        values: N=-0.1711227283
    L:M  EMPTY (no value, no formula)
[8] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="vpo2" | O="Malvac dropout relative to Penta"
    B  entered values: B=2025
    H:J  entered values: H=0.787, I=0.759, J=0.775  fmt 0%
    K  entered values: K=4735  fmt #,##0
    N  =AVERAGE(M23,M46,O55)   <- as written in N8  fmt 0%
        values: N=-0.19590958
    L:M  EMPTY (no value, no formula)
[9] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="vpo3" | O="Malvac dropout relative to Measles"
    B  entered values: B=2025
    H:J  entered values: H=0.65, I=0.62, J=0.64  fmt 0%
    K  entered values: K=4735  fmt #,##0
    N  =AVERAGE(M47)   <- as written in N9  fmt 0%
        values: N=-0.06279961649
    L:M  EMPTY (no value, no formula)
[10] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="pcv1" | O="Malvac4 dropout relative to Malvac3"
    B  entered values: B=2025
    H:J  entered values: H=0.843, I=0.836, J=0.85  fmt 0%
    K  entered values: K=4735  fmt #,##0
    N  =AVERAGE(M25,M48,O56)   <- as written in N10  fmt 0%
        values: N=-0.3723005147
    L:M  EMPTY (no value, no formula)
[11] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="pcv2"
    B  entered values: B=2025
    H:J  entered values: H=0.757, I=0.749, J=0.766  fmt 0%
    K  entered values: K=4735  fmt #,##0
[12] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="pcv3"
    B  entered values: B=2025
    H:J  entered values: H=0.623, I=0.612, J=0.633  fmt 0%
    K  entered values: K=4735  fmt #,##0
[13] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="rota1"
    B  entered values: B=2025
    H:J  entered values: H=0.82, I=0.812, J=0.827  fmt 0%
    K  entered values: K=4735  fmt #,##0
[14] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="rota2"
    B  entered values: B=2025
    H:J  entered values: H=0.716, I=0.706, J=0.725  fmt 0%
    K  entered values: K=4735  fmt #,##0
[15] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="rota3"
    B  entered values: B=2025
    H:J  entered values: H=0.537, I=0.527, J=0.548  fmt 0%
    K  entered values: K=4735  fmt #,##0
[16] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="vpi"
    B  entered values: B=2025
    H:J  entered values: H=0.744, I=0.735, J=0.752  fmt 0%
    K  entered values: K=4735  fmt #,##0
[17] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="MCV1"
    B  entered values: B=2025
    H:J  entered values: H=0.599, I=0.589, J=0.608  fmt 0%
    K  entered values: K=4735  fmt #,##0
[18] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Card" | G="MCV2"
    B  entered values: B=2025
    H:J  entered values: H=0.079, I=0.074, J=0.085  fmt 0%
    K  entered values: K=4735  fmt #,##0
    L  =H18/H17   <- as written in L18  fmt 0%
        values: L=0.1318864775
[19] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="vaa"
    B  entered values: B=2025
    H:J  entered values: H=0.61, I=0.574, J=0.593  fmt 0%
    K  entered values: K=4735  fmt #,##0
[20] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="vpi2" | N="Malvac1 relative to Penta3"
    B  entered values: B=2025
    H:J  entered values: H=0.244, I=0.234, J=0.254  fmt 0%
    K  entered values: K=4735  fmt #,##0
    M  =H21/H6   <- as written in M20  fmt 0%
        values: M=0.8553654743
    L  EMPTY (no value, no formula)
[21] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac1" | N="Malvac1 relative to Penta3/Measles1"
    B  entered values: B=2025
    H  entered values: H=0.55  fmt 0%
    M  =H21/AVERAGE(H6,H17)   <- as written in M21  fmt 0%
        values: M=0.885668277
    I:L  EMPTY (no value, no formula)
[22] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac2" | N="Malvac dropout relative to Penta"
    B  entered values: B=2025
    H  entered values: H=0.41  fmt 0%
    L  =H22/H21   <- as written in L22  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.7454545455
    M  =L22/L5-1   <- as written in M22  (pattern 2 of 2 in this row)  fmt 0%
        values: M=-0.1752214452
    I:K  EMPTY (no value, no formula)
[23] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac3" | N="Malvac dropout relative to Penta"
    B  entered values: B=2025
    H  entered values: H=0.284  fmt 0%
    L  =H23/H22   <- as written in L23  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.6926829268
    M  =L23/L6-1   <- as written in M23  (pattern 2 of 2 in this row)  fmt 0%
        values: M=-0.1597314418
    I:K  EMPTY (no value, no formula)
[24] A="COD" | C="ECV2025 vaccination coverage survey, Kinshasa School of Public Health (final report, Lusamba Dikassa et al., November 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac4" | N="Measles2 was only introduced recently in DRC (late 2025) so likely not getting picked up in this survey"
    B  entered values: B=2025
    H  entered values: H=0.082  fmt 0%
    L  =H24/H23   <- as written in L24  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.2887323944
    M  =L24/L18-1   <- as written in M24  (pattern 2 of 2 in this row)  fmt 0%
        values: M=1.189249421
    I:K  EMPTY (no value, no formula)
[25] A="COD" | C="Kongo-centrale baseline vaccination coverage survey, University of Kinshasa and Biostat Global Consulting (preliminary unweighted results, September 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="penta1" | N="Malvac4 relative to Malvac3"
    B  entered values: B=2026
    H  entered values: H=0.887  fmt 0%
    M  =L24/L23-1   <- as written in M25  fmt 0%
        values: M=-0.5831680222
    I:L  EMPTY (no value, no formula)
[26] A="COD" | C="Kongo-centrale baseline vaccination coverage survey, University of Kinshasa and Biostat Global Consulting (preliminary unweighted results, September 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="penta2"
    B  entered values: B=2026
    H  entered values: H=0.75  fmt 0%
    L  =H26/H25   <- as written in L26  fmt 0%
        values: L=0.8455467869
    I:K  EMPTY (no value, no formula)
[27] A="COD" | C="Kongo-centrale baseline vaccination coverage survey, University of Kinshasa and Biostat Global Consulting (preliminary unweighted results, September 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="penta3"
    B  entered values: B=2026
    H  entered values: H=0.53  fmt 0%
    L  =H27/H26   <- as written in L27  fmt 0%
        values: L=0.7066666667
    I:K  EMPTY (no value, no formula)
[28] A="COD" | C="Kongo-centrale baseline vaccination coverage survey, University of Kinshasa and Biostat Global Consulting (preliminary unweighted results, September 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac1" | N="Malvac1 relative to Penta3"
    B  entered values: B=2026
    H  entered values: H=0.62  fmt 0%
    M  =H28/H27   <- as written in M28  fmt 0%
        values: M=1.169811321
    I:L  EMPTY (no value, no formula)
[29] A="COD" | C="Kongo-centrale baseline vaccination coverage survey, University of Kinshasa and Biostat Global Consulting (preliminary unweighted results, September 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac2" | N="Malvac dropout relative to Penta"
    B  entered values: B=2026
    H  entered values: H=0.52  fmt 0%
    L  =H29/H28   <- as written in L29  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.8387096774
    M  =L29/L26-1   <- as written in M29  (pattern 2 of 2 in this row)  fmt 0%
        values: M=-0.008086021505
    I:K  EMPTY (no value, no formula)
[30] A="COD" | C="Kongo-centrale baseline vaccination coverage survey, University of Kinshasa and Biostat Global Consulting (preliminary unweighted results, September 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac3" | N="Malvac dropout relative to Penta"
    B  entered values: B=2026
    H  entered values: H=0.43  fmt 0%
    L  =H30/H29   <- as written in L30  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.8269230769
    M  =L30/L27-1   <- as written in M30  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.1701741655
    I:K  EMPTY (no value, no formula)
[31] A="COD" | C="Kongo-centrale baseline vaccination coverage survey, University of Kinshasa and Biostat Global Consulting (preliminary unweighted results, September 2026)" | D="Democratic Republic of the Congo" | E="Kongo-Central" | F="Caregiver report or card" | G="Malvac4" | N="Malvac4 relative to Malvac3"
    B  entered values: B=2026
    H  entered values: H=0.2  fmt 0%
    L  =H31/H30   <- as written in L31  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.4651162791
    M  =L31/L30-1   <- as written in M31  (pattern 2 of 2 in this row)  fmt 0%
        values: M=-0.4375338021
    I:K  EMPTY (no value, no formula)
[32] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="BCG"
    B  entered values: B=2025
    H  entered values: H=0.856  fmt 0%
[33] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Penta1"
    B  entered values: B=2025
    H  entered values: H=0.768  fmt 0%
[34] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Penta2"
    B  entered values: B=2025
    H  entered values: H=0.596  fmt 0%
    L  =H34/H33   <- as written in L34  fmt 0%
        values: L=0.7760416667
    I:K  EMPTY (no value, no formula)
[35] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Penta3"
    B  entered values: B=2025
    H  entered values: H=0.42  fmt 0%
    L  =H35/H34   <- as written in L35  fmt 0%
        values: L=0.7046979866
    I:K  EMPTY (no value, no formula)
[36] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="PCV1"
    B  entered values: B=2025
    H  entered values: H=0.093  fmt 0%
[37] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="PCV2"
    B  entered values: B=2025
    H  entered values: H=0.042  fmt 0%
[38] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="PCV3"
    B  entered values: B=2025
    H  entered values: H=0.025  fmt 0%
[39] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Rota1"
    B  entered values: B=2025
    H  entered values: H=0.07  fmt 0%
[40] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Rota2"
    B  entered values: B=2025
    H  entered values: H=0.031  fmt 0%
[41] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Rota3"
    B  entered values: B=2025
    H  entered values: H=0.018  fmt 0%
[42] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="MCV1"
    B  entered values: B=2025
    H  entered values: H=0.595  fmt 0%
[43] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="MCV2" | N="Malvac1 relative to Penta3"
    B  entered values: B=2025
    H  entered values: H=0.196  fmt 0%
    L  =H43/H42   <- as written in L43  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.3294117647
    M  =H44/H35   <- as written in M43  (pattern 2 of 2 in this row)  fmt 0%
        values: M=1.14047619
    I:K  EMPTY (no value, no formula)
[44] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Malvac1" | N="Malvac1 relative to Penta3/Measles1"
    B  entered values: B=2025
    H  entered values: H=0.479  fmt 0%
    M  =H44/AVERAGE(H42,H35)   <- as written in M44  fmt 0%
        values: M=0.9438423645
    I:L  EMPTY (no value, no formula)
[45] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Malvac2" | N="Malvac relative to Penta"
    B  entered values: B=2025
    H  entered values: H=0.282  fmt 0%
    L  =H45/H44   <- as written in L45  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.5887265136
    M  =L45/L34-1   <- as written in M45  (pattern 2 of 2 in this row)  fmt 0%
        values: M=-0.2413725463
    I:K  EMPTY (no value, no formula)
[46] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Malvac3" | N="Malvac relative to Penta"
    B  entered values: B=2025
    H  entered values: H=0.149  fmt 0%
    L  =H46/H45   <- as written in L46  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.5283687943
    M  =L46/L35-1   <- as written in M46  (pattern 2 of 2 in this row)  fmt 0%
        values: M=-0.2502195204
    I:K  EMPTY (no value, no formula)
[47] A="SSD" | C="South Sudan baseline vaccination coverage survey of Malaria Consortium's program, Asante Research Institute and Biostat Global Consulting (preliminary results)" | D:E="South Sudan" | F="Caregiver report or card" | G="Malvac4" | N="Malvac relative to Penta"
    B  entered values: B=2025
    H  entered values: H=0.046  fmt 0%
    L  =H47/H46   <- as written in L47  (pattern 1 of 2 in this row)  fmt 0%
        values: L=0.3087248322
    M  =L47/L43-1   <- as written in M47  (pattern 2 of 2 in this row)  fmt 0%
        values: M=-0.06279961649
    I:K  EMPTY (no value, no formula)
[48] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="Penta1" | N="Malvac 3 - > Malvac 4 dropout difference"
    B  entered values: B=2026
    H  entered values: H=0.56  fmt 0%
    M  =L47/L46-1   <- as written in M48  fmt 0.00%
        values: M=-0.4157019954
    I:L  EMPTY (no value, no formula)
[49] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="Penta2"
    B  entered values: B=2026
    H  entered values: H=0.51  fmt 0%
    L  =H49/H48   <- as written in L49  fmt 0%
        values: L=0.9107142857
    I:K  EMPTY (no value, no formula)
[50] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="Penta3"
    B  entered values: B=2026
    H  entered values: H=0.45  fmt 0%
    L  =H50/H49   <- as written in L50  fmt 0%
        values: L=0.8823529412
    I:K  EMPTY (no value, no formula)
[51] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="MCV1"
    B  entered values: B=2026
    H  entered values: H=0.57  fmt 0%
[52] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="MCV2"
    B  entered values: B=2026
    H  entered values: H=0.46  fmt 0%
[53] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="Malvac1" | N="Malvac1 relative to Penta3"
    B  entered values: B=2026
    H  entered values: H=0.62  fmt 0%
    M  =H53/H50   <- as written in M53  fmt 0%
        values: M=1.377777778
    I:L  EMPTY (no value, no formula)
[54] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="Malvac2" | N="Malvac1 relative to Penta3/Measles1"
    B  entered values: B=2026
    H  entered values: H=0.51  fmt 0%
    M  =H53/AVERAGE(H50,H51)   <- as written in M54  (pattern 1 of 2 in this row)  fmt 0%
        values: M=1.215686275
    O  =M55/L49-1   <- as written in O54  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.09677419355
    I:L  EMPTY (no value, no formula)
[55] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="Malvac3" | N="% who complete dose 1, who complete dose 2" | P="Malvac relative to Penta"
    B  entered values: B=2026
    H  entered values: H=0.37  fmt 0%
    M  =H54/H53   <- as written in M55  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.8225806452
    O  =M56/L50-1   <- as written in O55  (pattern 2 of 2 in this row)  fmt 0%
        values: O=-0.1777777778
    I:L  EMPTY (no value, no formula)
[56] A="NGA" | C="Kebbi baseline vaccination coverage survey of PATH's program, Innovations for Poverty Action and Biostat Global Consulting (preliminary unweighted results)" | D="Nigeria" | E="Kebbi" | F="Caregiver report or card" | G="Malvac4" | N="% who complete dose 2, who complete dose 3" | P="Malvac 3 - > Malvac 4 dropout difference"
    B  entered values: B=2026
    H  entered values: H=0.26  fmt 0%
    L  =H56/H55   <- as written in L56  (pattern 1 of 3 in this row)  fmt 0%
        values: L=0.7027027027
    M  =H55/H54   <- as written in M56  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0.7254901961
    O  =M56/M55-1   <- as written in O56  (pattern 3 of 3 in this row)  fmt 0%
        values: O=-0.1180315263
    I:K  EMPTY (no value, no formula)
```
