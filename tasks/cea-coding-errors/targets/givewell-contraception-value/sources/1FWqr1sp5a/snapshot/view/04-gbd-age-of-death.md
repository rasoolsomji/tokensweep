# GBD_Age of death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:"
    B  =hyperlink("http://ihmeuw.org/4lpg","IHME, October 2018")   <- as written in B1
        values: B=IHME, October 2018
[2] A="Location" | B="Year" | C="Age" | D="Sex" | E="Cause of death or injury" | F="Measure" | G="Value" | H="Lower bound" | I="Upper bound" | K="% all" | L="% (under 5)" | M="% (over 5)"
[3] A="Global" | C="0-6 days" | D="Both" | E="Malaria" | F="Deaths" | J="0-6 days"
    B,G:I  entered values: B=2016, G=0, H=0, I=0
    K  =G3/sum($G$3:$G$25)   <- as written in K3  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0
    L  =G3/sum($G$3:$G$6)   <- as written in L3  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0
[4] A="Global" | C="7-27 days" | D="Both" | E="Malaria" | F="Deaths" | J="7-27 days"
    B,G:I  entered values: B=2016, G=15353.35, H=10668.34, I=21438.19
    K  =G4/sum($G$3:$G$25)   <- as written in K4  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.02133738734
    L  =G4/sum($G$3:$G$6)   <- as written in L4  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.02970289942
[5] A="Global" | C="28-364 days" | D="Both" | E="Malaria" | F="Deaths" | J="28-364 days"
    B,G:I  entered values: B=2016, G=167252.6, H=123165.8, I=217405.4
    K  =G5/sum($G$3:$G$25)   <- as written in K5  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.2324400545
    L  =G5/sum($G$3:$G$6)   <- as written in L5  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.3235702408
[6] A="Global" | C="1-4 years" | D="Both" | E="Malaria" | F="Deaths" | J="1-4 years"
    B,G:I  entered values: B=2016, G=334291.4, H=261388, I=410256.5
    K  =G6/sum($G$3:$G$25)   <- as written in K6  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.4645829794
    L  =G6/sum($G$3:$G$6)   <- as written in L6  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.6467268598
[7] A="Global" | C="5-9 years" | D="Both" | E="Malaria" | F="Deaths" | J="5-9 years"
    B,G:I  entered values: B=2016, G=44179.5, H=33565.93, I=57134.58
    K  =G7/sum($G$3:$G$25)   <- as written in K7  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.06139865919
    M  =G7/sum($G$7:$G$25)   <- as written in M7  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.2180043709
    L  EMPTY (no value, no formula)
[8] A="Global" | C="10-14 years" | D="Both" | E="Malaria" | F="Deaths" | J="10-14 years"
    B,G:I  entered values: B=2016, G=22721.3, H=16915.9, I=29457.57
    K  =G8/sum($G$3:$G$25)   <- as written in K8  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.03157702905
    M  =G8/sum($G$7:$G$25)   <- as written in M8  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.1121185779
    L  EMPTY (no value, no formula)
[9] A="Global" | C="15-19 years" | D="Both" | E="Malaria" | F="Deaths" | J="15-19 years"
    B,G:I  entered values: B=2016, G=11530.86, H=9091.799, I=14888.17
    K  =G9/sum($G$3:$G$25)   <- as written in K9  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01602506464
    M  =G9/sum($G$7:$G$25)   <- as written in M9  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.05689919261
    L  EMPTY (no value, no formula)
[10] A="Global" | C="20-24 years" | D="Both" | E="Malaria" | F="Deaths" | J="20-24 years"
    B,G:I  entered values: B=2016, G=12127.19, H=9621.312, I=15363.65
    K  =G10/sum($G$3:$G$25)   <- as written in K10  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01685381694
    M  =G10/sum($G$7:$G$25)   <- as written in M10  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.05984179147
    L  EMPTY (no value, no formula)
[11] A="Global" | C="25-29 years" | D="Both" | E="Malaria" | F="Deaths" | J="25-29 years"
    B,G:I  entered values: B=2016, G=9257.846, H=7392.181, I=11908.24
    K  =G11/sum($G$3:$G$25)   <- as written in K11  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01286613319
    M  =G11/sum($G$7:$G$25)   <- as written in M11  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04568297271
    L  EMPTY (no value, no formula)
[12] A="Global" | C="30-34 years" | D="Both" | E="Malaria" | F="Deaths" | J="30-34 years"
    B,G:I  entered values: B=2016, G=8940.143, H=7017.671, I=11477.91
    K  =G12/sum($G$3:$G$25)   <- as written in K12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01242460402
    M  =G12/sum($G$7:$G$25)   <- as written in M12  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04411526274
    L  EMPTY (no value, no formula)
[13] A="Global" | C="35-39 years" | D="Both" | E="Malaria" | F="Deaths" | J="35-39 years"
    B,G:I  entered values: B=2016, G=9969.17, H=7773.289, I=12796.09
    K  =G13/sum($G$3:$G$25)   <- as written in K13  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01385469893
    M  =G13/sum($G$7:$G$25)   <- as written in M13  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.0491930111
    L  EMPTY (no value, no formula)
[14] A="Global" | C="40-44 years" | D="Both" | E="Malaria" | F="Deaths" | J="40-44 years"
    B,G:I  entered values: B=2016, G=9156.486, H=7173.767, I=11837.82
    K  =G14/sum($G$3:$G$25)   <- as written in K14  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01272526768
    M  =G14/sum($G$7:$G$25)   <- as written in M14  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04518281035
    L  EMPTY (no value, no formula)
[15] A="Global" | C="45-49 years" | D="Both" | E="Malaria" | F="Deaths" | J="45-49 years"
    B,G:I  entered values: B=2016, G=8199.826, H=6464.382, I=10466.94
    K  =G15/sum($G$3:$G$25)   <- as written in K15  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01139574513
    M  =G15/sum($G$7:$G$25)   <- as written in M15  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04046215798
    L  EMPTY (no value, no formula)
[16] A="Global" | C="50-54 years" | D="Both" | E="Malaria" | F="Deaths" | J="50-54 years"
    B,G:I  entered values: B=2016, G=8561.925, H=6674.714, I=11051.52
    K  =G16/sum($G$3:$G$25)   <- as written in K16  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01189897385
    M  =G16/sum($G$7:$G$25)   <- as written in M16  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04224894064
    L  EMPTY (no value, no formula)
[17] A="Global" | C="55-59 years" | D="Both" | E="Malaria" | F="Deaths" | J="55-59 years"
    B,G:I  entered values: B=2016, G=8989.405, H=7028.335, I=11513.44
    K  =G17/sum($G$3:$G$25)   <- as written in K17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.0124930661
    M  =G17/sum($G$7:$G$25)   <- as written in M17  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04435834678
    L  EMPTY (no value, no formula)
[18] A="Global" | C="60-64 years" | D="Both" | E="Malaria" | F="Deaths" | J="60-64 years"
    B,G:I  entered values: B=2016, G=12001.5, H=9337.083, I=15533.77
    K  =G18/sum($G$3:$G$25)   <- as written in K18  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.0166791387
    M  =G18/sum($G$7:$G$25)   <- as written in M18  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.05922157238
    L  EMPTY (no value, no formula)
[19] A="Global" | C="65-69 years" | D="Both" | E="Malaria" | F="Deaths" | J="65-69 years"
    B,G:I  entered values: B=2016, G=10963.24, H=8421.621, I=14430.29
    K  =G19/sum($G$3:$G$25)   <- as written in K19  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01523621219
    M  =G19/sum($G$7:$G$25)   <- as written in M19  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.05409826365
    L  EMPTY (no value, no formula)
[20] A="Global" | C="70-74 years" | D="Both" | E="Malaria" | F="Deaths" | J="70-74 years"
    B,G:I  entered values: B=2016, G=9755.818, H=7415.982, I=12961.38
    K  =G20/sum($G$3:$G$25)   <- as written in K20  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01355819202
    M  =G20/sum($G$7:$G$25)   <- as written in M20  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04814022262
    L  EMPTY (no value, no formula)
[21] A="Global" | C="75-79 years" | D="Both" | E="Malaria" | F="Deaths" | J="75-79 years"
    B,G:I  entered values: B=2016, G=7764.908, H=5921.376, I=10241.36
    K  =G21/sum($G$3:$G$25)   <- as written in K21  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.01079131588
    M  =G21/sum($G$7:$G$25)   <- as written in M21  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.03831604892
    L  EMPTY (no value, no formula)
[22] A="Global" | C="80-84" | D="Both" | E="Malaria" | F="Deaths" | J="80-84"
    B,G:I  entered values: B=2016, G=4310.779, H=3277.383, I=5635.515
    K  =G22/sum($G$3:$G$25)   <- as written in K22  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.005990924539
    M  =G22/sum($G$7:$G$25)   <- as written in M22  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.02127160026
    L  EMPTY (no value, no formula)
[23] A="Global" | C="85-89" | D="Both" | E="Malaria" | F="Deaths" | J="85-89"
    B,G:I  entered values: B=2016, G=3173.979, H=2363.636, I=4228.088
    K  =G23/sum($G$3:$G$25)   <- as written in K23  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.004411051617
    M  =G23/sum($G$7:$G$25)   <- as written in M23  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.0156620445
    L  EMPTY (no value, no formula)
[24] A="Global" | C="90-94" | D="Both" | E="Malaria" | F="Deaths" | J="90-94"
    B,G:I  entered values: B=2016, G=637.6521, H=445.7164, I=855.5621
    K  =G24/sum($G$3:$G$25)   <- as written in K24  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.0008861798791
    M  =G24/sum($G$7:$G$25)   <- as written in M24  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.003146503353
    L  EMPTY (no value, no formula)
[25] A="Global" | C="95+ years" | D="Both" | E="Malaria" | F="Deaths" | J="95+ years"
    B,G:I  entered values: B=2016, G=412.6666, H=238.4588, I=872.7163
    K  =G25/sum($G$3:$G$25)   <- as written in K25  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.0005735052667
    M  =G25/sum($G$7:$G$25)   <- as written in M25  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.002036309205
    L  EMPTY (no value, no formula)
[27] A="Global Burden of Disease Study 2016. Global Burden of Disease Study 2016 (GBD 2016) Results. Seattle, United States: Institute for Health Metrics and Evaluation (IHME), 2016."
[28] A="Available from from https://http://vizhub.healthdata.org/gbd-compare/"
[29] A="For terms and conditions of use, please visit http://www.healthdata.org/about/terms-and-conditions"
```
