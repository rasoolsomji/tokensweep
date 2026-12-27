# Age of death due to respiratory

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: https://vizhub.healthdata.org/gbd-results?params=gbd-api-2021-permalink/7bf063be19ca024a68bdeb10f30133ed" | S="Average age of death for chronic respiratory diseases, excluding deaths amongst under 5s:"
    T  =AVERAGE.WEIGHTED(Q4:Q21,N4:N21)   <- Google-only formula recovered from the export wrapper, as in T1; the stored result is all the export keeps  fmt 0
        values: T=72.72851171
[2] A="measure_id" | B="measure_name" | C="location_id" | D="location_name" | E="sex_id" | F="sex_name" | G="age_id" | H="age_name" | I="cause_id" | J="cause_name" | K="metric_id" | L="metric_name" | M="year" | N="val" | O="upper" | P="lower" | Q="average age" | S="Average age of death for respiratory infections and tuberculosis, excluding deaths amongst under 5s:"
    T  =AVERAGE.WEIGHTED(Q23:Q40,N23:N40)   <- Google-only formula recovered from the export wrapper, as in T2; the stored result is all the export keeps  fmt 0
        values: T=65.52842762
[3] B="Deaths" | D="India" | F="Both" | H="<5 years" | J="Chronic respiratory diseases" | L="Number" | S="Average age of death for all respiratory diseases, excluding deaths amongst under 5s:"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=1, I=508, K=1, M=2021, N=1160.62949, O=2096.6345, P=753.155508
    Q  =average(0,4)   <- as written in Q3  (pattern 1 of 2 in this row)
        values: Q=2
    T  =AVERAGE.WEIGHTED(Q4:Q21,N4:N21,Q23:Q40,N23:N40)   <- Google-only formula recovered from the export wrapper, as in T3; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0
        values: T=68.11276175
    R  EMPTY (no value, no formula)
[4] B="Deaths" | D="India" | F="Both" | H="5-9 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=6, I=508, K=1, M=2021, N=148.168079, O=222.177226, P=103.205277
    Q  =average(5,9)   <- as written in Q4
        values: Q=7
[5] B="Deaths" | D="India" | F="Both" | H="10-14 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=7, I=508, K=1, M=2021, N=316.913985, O=427.58242, P=251.30839
    Q  =average(10,14)   <- as written in Q5
        values: Q=12
[6] B="Deaths" | D="India" | F="Both" | H="15-19 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=8, I=508, K=1, M=2021, N=1001.18388, O=1292.05076, P=839.005881
    Q  =average(15,19)   <- as written in Q6
        values: Q=17
[7] B="Deaths" | D="India" | F="Both" | H="20-24 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=9, I=508, K=1, M=2021, N=1573.44225, O=1957.706, P=1324.68383
    Q  =average(20,24)   <- as written in Q7
        values: Q=22
[8] B="Deaths" | D="India" | F="Both" | H="25-29 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=10, I=508, K=1, M=2021, N=2100.43722, O=2568.57797, P=1803.07766
    Q  =average(25,29)   <- as written in Q8
        values: Q=27
[9] B="Deaths" | D="India" | F="Both" | H="30-34 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=11, I=508, K=1, M=2021, N=3595.97889, O=4328.51477, P=3107.32501
    Q  =average(30,34)   <- as written in Q9
        values: Q=32
[10] B="Deaths" | D="India" | F="Both" | H="35-39 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=12, I=508, K=1, M=2021, N=6107.98456, O=7172.34552, P=5321.77429
    Q  =average(35,39)   <- as written in Q10
        values: Q=37
[11] B="Deaths" | D="India" | F="Both" | H="40-44 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=13, I=508, K=1, M=2021, N=11690.996, O=13692.9835, P=10200.9765
    Q  =average(40,44)   <- as written in Q11
        values: Q=42
[12] B="Deaths" | D="India" | F="Both" | H="45-49 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=14, I=508, K=1, M=2021, N=20303.4474, O=23614.5853, P=17203.7635
    Q  =average(45,49)   <- as written in Q12
        values: Q=47
[13] B="Deaths" | D="India" | F="Both" | H="50-54 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=15, I=508, K=1, M=2021, N=37968.6649, O=43497.9152, P=32950.8637
    Q  =average(50,54)   <- as written in Q13
        values: Q=52
[14] B="Deaths" | D="India" | F="Both" | H="55-59 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=16, I=508, K=1, M=2021, N=72772.6689, O=86085.4645, P=62635.8721
    Q  =average(55,59)   <- as written in Q14
        values: Q=57
[15] B="Deaths" | D="India" | F="Both" | H="60-64 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=17, I=508, K=1, M=2021, N=114868.422, O=134498.239, P=100086.775
    Q  =average(60,64)   <- as written in Q15
        values: Q=62
[16] B="Deaths" | D="India" | F="Both" | H="65-69 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=18, I=508, K=1, M=2021, N=172242.118, O=196960.012, P=151892.816
    Q  =average(65,69)   <- as written in Q16
        values: Q=67
[17] B="Deaths" | D="India" | F="Both" | H="70-74 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=19, I=508, K=1, M=2021, N=240701.732, O=275446.047, P=206582.01
    Q  =average(70,74)   <- as written in Q17
        values: Q=72
[18] B="Deaths" | D="India" | F="Both" | H="75-79 years" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=20, I=508, K=1, M=2021, N=230351.604, O=262835.302, P=196185.197
    Q  =average(75,79)   <- as written in Q18
        values: Q=77
[19] B="Deaths" | D="India" | F="Both" | H="80-84" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=30, I=508, K=1, M=2021, N=224670.914, O=255212.877, P=191734.202
    Q  =average(80,84)   <- as written in Q19
        values: Q=82
[20] B="Deaths" | D="India" | F="Both" | H="85-89" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=31, I=508, K=1, M=2021, N=127038.149, O=149175.924, P=105575.59
    Q  =average(85,89)   <- as written in Q20
        values: Q=87
[21] B="Deaths" | D="India" | F="Both" | H="90-94" | J="Chronic respiratory diseases" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=32, I=508, K=1, M=2021, N=49451.8275, O=60203.4595, P=39780.1453
    Q  =average(90,94)   <- as written in Q21
        values: Q=92
[22] B="Deaths" | D="India" | F="Both" | H="<5 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=1, I=956, K=1, M=2021, N=113436.221, O=144253.334, P=87907.4239
    Q  =average(0,4)   <- as written in Q22
        values: Q=2
[23] B="Deaths" | D="India" | F="Both" | H="5-9 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=6, I=956, K=1, M=2021, N=6636.42036, O=7890.51211, P=5307.26795
    Q  =average(5,9)   <- as written in Q23
        values: Q=7
[24] B="Deaths" | D="India" | F="Both" | H="10-14 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=7, I=956, K=1, M=2021, N=8381.44246, O=9690.92232, P=7149.14591
    Q  =average(10,14)   <- as written in Q24
        values: Q=12
[25] B="Deaths" | D="India" | F="Both" | H="15-19 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=8, I=956, K=1, M=2021, N=13846.2262, O=15280.5345, P=12716.4162
    Q  =average(15,19)   <- as written in Q25
        values: Q=17
[26] B="Deaths" | D="India" | F="Both" | H="20-24 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=9, I=956, K=1, M=2021, N=21540.5187, O=23932.8672, P=19777.1455
    Q  =average(20,24)   <- as written in Q26
        values: Q=22
[27] B="Deaths" | D="India" | F="Both" | H="25-29 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=10, I=956, K=1, M=2021, N=33627.2748, O=37241.8696, P=31279.3509
    Q  =average(25,29)   <- as written in Q27
        values: Q=27
[28] B="Deaths" | D="India" | F="Both" | H="30-34 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=11, I=956, K=1, M=2021, N=51211.6881, O=56142.6077, P=47704.8914
    Q  =average(30,34)   <- as written in Q28
        values: Q=32
[29] B="Deaths" | D="India" | F="Both" | H="35-39 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=12, I=956, K=1, M=2021, N=68712.8771, O=74773.6159, P=64179.8613
    Q  =average(35,39)   <- as written in Q29
        values: Q=37
[30] B="Deaths" | D="India" | F="Both" | H="40-44 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=13, I=956, K=1, M=2021, N=94427.4829, O=102132.935, P=88746.1441
    Q  =average(40,44)   <- as written in Q30
        values: Q=42
[31] B="Deaths" | D="India" | F="Both" | H="45-49 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=14, I=956, K=1, M=2021, N=112339.399, O=121311.153, P=105541.771
    Q  =average(45,49)   <- as written in Q31
        values: Q=47
[32] B="Deaths" | D="India" | F="Both" | H="50-54 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=15, I=956, K=1, M=2021, N=132932.546, O=143040.518, P=125007.691
    Q  =average(50,54)   <- as written in Q32
        values: Q=52
[33] B="Deaths" | D="India" | F="Both" | H="55-59 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=16, I=956, K=1, M=2021, N=169998.448, O=183199.415, P=159628.881
    Q  =average(55,59)   <- as written in Q33
        values: Q=57
[34] B="Deaths" | D="India" | F="Both" | H="60-64 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=17, I=956, K=1, M=2021, N=227649.078, O=242259.564, P=214830.236
    Q  =average(60,64)   <- as written in Q34
        values: Q=62
[35] B="Deaths" | D="India" | F="Both" | H="65-69 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=18, I=956, K=1, M=2021, N=293759.297, O=313162.995, P=278011.241
    Q  =average(65,69)   <- as written in Q35
        values: Q=67
[36] B="Deaths" | D="India" | F="Both" | H="70-74 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=19, I=956, K=1, M=2021, N=332828.631, O=354165.596, P=316139.626
    Q  =average(70,74)   <- as written in Q36
        values: Q=72
[37] B="Deaths" | D="India" | F="Both" | H="75-79 years" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=20, I=956, K=1, M=2021, N=281918.472, O=299276.788, P=266974.912
    Q  =average(75,79)   <- as written in Q37
        values: Q=77
[38] B="Deaths" | D="India" | F="Both" | H="80-84" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=30, I=956, K=1, M=2021, N=254850.11, O=269558.067, P=241059.343
    Q  =average(80,84)   <- as written in Q38
        values: Q=82
[39] B="Deaths" | D="India" | F="Both" | H="85-89" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=31, I=956, K=1, M=2021, N=158572.935, O=167138.732, P=149911.53
    Q  =average(85,89)   <- as written in Q39
        values: Q=87
[40] B="Deaths" | D="India" | F="Both" | H="90-94" | J="Respiratory infections and tuberculosis" | L="Number"
    A,C,E,G,I,K,M:P  entered values: A=1, C=163, E=3, G=32, I=956, K=1, M=2021, N=88824.7028, O=93789.9417, P=84173.112
    Q  =average(90,94)   <- as written in Q40
        values: Q=92
```
