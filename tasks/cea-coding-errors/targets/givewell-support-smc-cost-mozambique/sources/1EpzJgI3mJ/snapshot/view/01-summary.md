# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria Consortium's cost per seasonal malaria chemoprevention (SMC) cycle administered"
[2] A="One of the inputs that GiveWell uses to estimate the overall cost-effectiveness of Malaria Consortium's seasonal malaria chemoprevention (SMC) program in the future is the average cost per SMC cycle administered in previous campaigns. To generate this estimate, we take into account (1) previous years’ spending on the program and (2) estimates of the number of children reached from program monitori…"
[3] A="Organization:" | B="Malaria Consortium"
[5] A="Summary"
[6] A="Source data from years: 2023"
[7] B="Per-country analysis"
[8] B="Burkina Faso" | C="Chad" | D="Mozambique" | E="Nigeria" | F="South Sudan" | G="Togo" | H="Uganda"
[9] A="Cost per SMC cycle administered"
    B:H  ='Per-country analysis (2023)'!F24   <- as written in B9  fmt "$"#,##0.00
        values: B=1.641704462, C=1.355259087, D=2.984880193, E=1.090601738, F=8.493794883, G=1.932601748, H=4.094048058
[10] A="Fraction of costs covered by governments"
    B:H  ='Per-country analysis (2023)'!F7/'Per-country analysis (2023)'!F8   <- as written in B10  fmt 0%
        values: B=0.1054647501, C=0.1054647501, D=0.1054647501, E=0.1039113288, F=0.1054647501, G=0.05912626233, H=0.1054647501
[11] A="Fraction of costs covered by Malaria Consortium"
    B:H  ='Per-country analysis (2023)'!F5/'Per-country analysis (2023)'!F8   <- as written in B11  fmt 0%
        values: B=0.8945352499, C=0.8945352499, D=0.8945352499, E=0.8813593776, F=0.8945352499, G=0.5014995608, H=0.8945352499
[12] A="Fraction of costs covered by other philanthropic actors"
    B:H  ='Per-country analysis (2023)'!F6/'Per-country analysis (2023)'!F8   <- as written in B12  fmt 0%
        values: B=0, C=0, D=0, E=0.01472929354, F=0, G=0.4393741769, H=0
[13] A="Number of SMC cycles per year"
    B  =average.weighted('Coverage Analysis'!B11,'Coverage Analysis'!B3*'Coverage Analysis'!B10,'Coverage Analysis'!C11,'Coverage Analysis'!C3*'Coverage Analysis'!C10)   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=4.31227476
    C:D  ='Coverage Analysis'!D11   <- as written in C13  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: C=4, D=4
    E  =average.weighted('Coverage Analysis'!F11,'Coverage Analysis'!F3*'Coverage Analysis'!F10,'Coverage Analysis'!G11,'Coverage Analysis'!G3*'Coverage Analysis'!G10)   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: E=4.556606856
    F:H  ='Coverage Analysis'!H11   <- as written in F13  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: F=4, G=4, H=5
[15] B="Nigerian per-state analysis"
[16] B="Bauchi" | C="Borno" | D="FCT" | E="Kebbi" | F="Kogi" | G="Nasarawa" | H="Oyo" | I="Plateau" | J="Sokoto"
[17] A="Cost per SMC cycle administered"
    B:J  ='Nigeria per-state analysis (202'!F24   <- as written in B17  fmt "$"#,##0.00
        values: B=0.8840677613, C=0.7385642864, D=1.517719219, E=1.128102043, F=1.361738318, G=1.151472109, H=1.808511626, I=1.246180439, J=0.9918210265
[18] A="Fraction of costs covered by governments"
    B:J  ='Nigeria per-state analysis (202'!F7/'Nigeria per-state analysis (202'!F8   <- as written in B18  fmt 0%
        values: B=0.09619472066, C=0.1054647484, D=0.1054647484, E=0.1054647484, F=0.1054647484, G=0.1054647484, H=0.1054647484, I=0.1054647484, J=0.1054647484
[19] A="Fraction of costs covered by Malaria Consortium"
    B:J  ='Nigeria per-state analysis (202'!F5/'Nigeria per-state analysis (202'!F8   <- as written in B19  fmt 0%
        values: B=0.8159083484, C=0.8945352516, D=0.8945352516, E=0.8945352516, F=0.8945352516, G=0.8945352516, H=0.8945352516, I=0.8945352516, J=0.8945352516
[20] A="Fraction of costs covered by other philanthropic actors"
    B:J  ='Nigeria per-state analysis (202'!F6/'Nigeria per-state analysis (202'!F8   <- as written in B20  fmt 0%
        values: B=0.08789693097, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0
[21] A="Number of SMC cycles per year"
    B:J  ='Coverage Analysis'!L11   <- as written in B21  fmt #,##0.0
        values: B=5, C=4, D=5, E=4, F=5, G=5, H=5, I=5, J=4
```
