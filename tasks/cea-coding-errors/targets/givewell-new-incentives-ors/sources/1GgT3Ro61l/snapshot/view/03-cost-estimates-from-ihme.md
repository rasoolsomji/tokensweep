# Cost estimates from IHME

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source: Cost estimates are from IHME, Global Malaria Spending 2000-2017. Data collection methods are described in Haakenstad 2019."
[2] C="Against Malaria Foundation (AMF) geographies" | J="Malaria Consortium (MC) geographies"
[3] C="DRC" | D="Guinea" | E="Togo" | F="Uganda" | G="Nigeria (PMI states)" | H="Nigeria (Global Fund states)" | I="Chad" | J="Burkina Faso" | K="Nigeria" | L="Togo" | M="Chad" | N="FCT, Nigeria" | O="Oyo, Nigeria" | P="Mozambique" | Q="AMF mean" | R="MC mean"
[4] B="Total annual malaria spending per capita, 2019 USD" [note]
    C:P  entered values: C=2.36, D=3.56, E=4.26, F=4.48, G=3.46, H=3.46, I=1.8, J=4.69, K=3.46, L=4.26, M=1.8, N=3.46, O=3.46, P=4.3  fmt "$"#,##0.00
    Q  =AVERAGE(C4:I4)   <- as written in Q4  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: Q=3.34
    R  =average(J4:P4)   <- as written in R4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: R=3.632857143
[5] B="Inflation adjustment" [note]
    C:P  entered values: C=1.12, D=1.12, E=1.12, F=1.12, G=1.12, H=1.12, I=1.12, J=1.12, K=1.12, L=1.12, M=1.12, N=1.12, O=1.12, P=1.12
    Q  =AVERAGE(C5:I5)   <- as written in Q5  (pattern 1 of 2 in this row)
        values: Q=1.12
    R  =average(J5:P5)   <- as written in R5  (pattern 2 of 2 in this row)
        values: R=1.12
[6] B="Total annual malaria spending per capita, inflation-adjusted to 2022 USD"
    C:P  =C4*C5   <- as written in C6  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=2.6432, D=3.9872, E=4.7712, F=5.0176, G=3.8752, H=3.8752, I=2.016, J=5.2528, K=3.8752, L=4.7712, M=2.016, N=3.8752, O=3.8752, P=4.816
    Q  =AVERAGE(C6:I6)   <- as written in Q6  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=3.7408
    R  =average(J6:P6)   <- as written in R6  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=4.0688
[7] B="Percentage of total malaria spending from out-of-pocket sources" [note]
    C:P  entered values: C=0.297, D=0.211, E=0.128, F=0.239, G=0.309, H=0.309, I=0.145, J=0.332, K=0.309, L=0.128, M=0.145, N=0.309, O=0.309, P=0.065  fmt 0.0%
    Q  =AVERAGE(C7:I7)   <- as written in Q7  (pattern 1 of 2 in this row)  fmt 0.0%
        values: Q=0.234
    R  =average(J7:P7)   <- as written in R7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: R=0.2281428571
[8] B="Percentage of total malaria spending from prepaid private sources" [note]
    C:F,I:J,L:M  entered values: C=0.042, D=0.069, E=0.039, F=0.015, I=0.031, J=0.044, L=0.039, M=0.031  fmt 0.0%
    G:H,K,N:P  entered values: G=0.007, H=0.007, K=0.007, N=0.007, O=0.007, P=0.007  fmt 0.00%
    Q  =AVERAGE(C8:I8)   <- as written in Q8  (pattern 1 of 2 in this row)  fmt 0.0%
        values: Q=0.03
    R  =average(J8:P8)   <- as written in R8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: R=0.02028571429
[9] B="Percentage of total malaria spending from development assistance" [note]
    C:P  entered values: C=0.566, D=0.553, E=0.647, F=0.56, G=0.134, H=0.134, I=0.621, J=0.24, K=0.134, L=0.647, M=0.621, N=0.134, O=0.134, P=0.713  fmt 0.0%
    Q  =AVERAGE(C9:I9)   <- as written in Q9  (pattern 1 of 2 in this row)  fmt 0.0%
        values: Q=0.4592857143
    R  =average(J9:P9)   <- as written in R9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: R=0.3747142857
[10] B="Percentage of total malaria spending from government sources" [note]
    C:P  entered values: C=0.095, D=0.168, E=0.186, F=0.186, G=0.55, H=0.55, I=0.202, J=0.384, K=0.55, L=0.186, M=0.202, N=0.55, O=0.55, P=0.215  fmt 0.0%
    Q  =AVERAGE(C10:I10)   <- as written in Q10  (pattern 1 of 2 in this row)  fmt 0.0%
        values: Q=0.2767142857
    R  =average(J10:P10)   <- as written in R10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: R=0.3767142857
[11] B="Check: Sum %" [note]
    C:P  =SUM(C7:C10)   <- as written in C11  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=1, D=1.001, E=1, F=1, G=1, H=1, I=0.999, J=1, K=1, L=1, M=0.999, N=1, O=1, P=1
    Q  =AVERAGE(C11:I11)   <- as written in Q11  (pattern 2 of 3 in this row)  fmt 0.0%
        values: Q=1
    R  =average(J11:P11)   <- as written in R11  (pattern 3 of 3 in this row)  fmt 0.0%
        values: R=0.9998571429
[12] B="Annual direct cost of malaria treatment incurred by households, per capita (2022 USD)" [note]
    C:P  =C6*(C7+C8)   <- as written in C12  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.8960448, D=1.116416, E=0.7967904, F=1.2744704, G=1.2245632, H=1.2245632, I=0.354816, J=1.9750528, K=1.2245632, L=0.7967904, M=0.354816, N=1.2245632, O=1.2245632, P=0.346752
    Q  =AVERAGE(C12:I12)   <- as written in Q12  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=0.983952
    R  =average(J12:P12)   <- as written in R12  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=1.0210144
[13] B="Indirect cost (from lost income) as a percentage of total household cost" [note]
    C:P  =AVERAGE(85%,85%,46%)   <- as written in C13  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.72, D=0.72, E=0.72, F=0.72, G=0.72, H=0.72, I=0.72, J=0.72, K=0.72, L=0.72, M=0.72, N=0.72, O=0.72, P=0.72
    Q  =AVERAGE(C13:I13)   <- as written in Q13  (pattern 2 of 3 in this row)  fmt 0%
        values: Q=0.72
    R  =average(J13:P13)   <- as written in R13  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.72
[14] B="Annual indirect cost of malaria treatment incurred by households, per capita (2022 USD)"
    C:P  =C12*(C13/(1-C13))   <- as written in C14  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=2.3041152, D=2.870784, E=2.0488896, F=3.2772096, G=3.1488768, H=3.1488768, I=0.912384, J=5.0787072, K=3.1488768, L=2.0488896, M=0.912384, N=3.1488768, O=3.1488768, P=0.891648
    Q  =AVERAGE(C14:I14)   <- as written in Q14  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=2.530162286
    R  =average(J14:P14)   <- as written in R14  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=2.6254656
[15] B="Total annual cost of malaria treatment incurred by households, per capita (2022 USD)"
    C:P  =C12+C14   <- as written in C15  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=3.20016, D=3.9872, E=2.84568, F=4.55168, G=4.37344, H=4.37344, I=1.2672, J=7.05376, K=4.37344, L=2.84568, M=1.2672, N=4.37344, O=4.37344, P=1.2384
    Q  =AVERAGE(C15:I15)   <- as written in Q15  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=3.514114286
    R  =average(J15:P15)   <- as written in R15  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=3.64648
[16] B="Total annual cost of malaria treatment incurred by the medical system, per capita (2022 USD)"
    C:P  =C6-C12   <- as written in C16  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.7471552, D=2.870784, E=3.9744096, F=3.7431296, G=2.6506368, H=2.6506368, I=1.661184, J=3.2777472, K=2.6506368, L=3.9744096, M=1.661184, N=2.6506368, O=2.6506368, P=4.469248
    Q  =AVERAGE(C16:I16)   <- as written in Q16  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=2.756848
    R  =average(J16:P16)   <- as written in R16  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=3.0477856
[17] B="Total annual development assistance cost of malaria treatment per capita"
    C:P  =C6*C9   <- as written in C17  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.4960512, D=2.2049216, E=3.0869664, F=2.809856, G=0.5192768, H=0.5192768, I=1.251936, J=1.260672, K=0.5192768, L=3.0869664, M=1.251936, N=0.5192768, O=0.5192768, P=3.433808
    Q  =AVERAGE(C17:I17)   <- as written in Q17  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1.6983264
    R  =average(J17:P17)   <- as written in R17  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=1.5130304
[18] B="Total annual government cost of malaria treatment per capita"
    C:P  =C6*C10   <- as written in C18  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.251104, D=0.6698496, E=0.8874432, F=0.9332736, G=2.13136, H=2.13136, I=0.407232, J=2.0170752, K=2.13136, L=0.8874432, M=0.407232, N=2.13136, O=2.13136, P=1.03544
    Q  =AVERAGE(C18:I18)   <- as written in Q18  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1.0588032
    R  =average(J18:P18)   <- as written in R18  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=1.5344672
```
