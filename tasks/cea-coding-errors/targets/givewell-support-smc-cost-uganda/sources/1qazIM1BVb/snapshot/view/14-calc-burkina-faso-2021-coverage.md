# Calc Burkina Faso 2021 coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Estimating Burkina Faso coverage for 2021"
[2] A="Since there were no nationally representative post-round surveys in Burkina Faso in 2021, we estimate person-months of coverage using past coverage rates from 2018-2020 and the target population for 2021. We could have included coverage rate data from earlier years (2015-2017), but we assume that 2021 rates would be more similar to more recent coverage rates."
[3] A="Target population, Burkina Faso"
[4] C="Source: "Coverage" sheet"
    A  entered values: A=2018
    B  ='Source Coverage, 2017-2022'!B111   <- as written in B4  fmt #,##0
        values: B=892245
[5] C="Source: "Coverage" sheet"
    A  entered values: A=2019
    B  ='Source Coverage, 2017-2022'!B172   <- as written in B5  fmt #,##0
        values: B=1323841
[6] C="Source: "Coverage" sheet"
    A  entered values: A=2020
    B  ='Source Coverage, 2017-2022'!B226   <- as written in B6  fmt #,##0
        values: B=1624300
[7] C="Source: "Coverage" sheet"
    A  entered values: A=2021
    B  ='Source Coverage, 2017-2022'!B280   <- as written in B7  fmt #,##0
        values: B=2021753
[9] A="Person-months of coverage from post-round surveys"
[10] C="Source: "Coverage" sheet"
    A  entered values: A=2018
    B  ='Source Coverage, 2017-2022'!B125   <- as written in B10  fmt #,##0
        values: B=3171667.402
[11] C="Source: "Coverage" sheet"
    A  entered values: A=2019
    B  ='Source Coverage, 2017-2022'!B186   <- as written in B11  fmt #,##0
        values: B=4743322.303
[12] C="Source: "Coverage" sheet"
    A  entered values: A=2020
    B  ='Source Coverage, 2017-2022'!B254   <- as written in B12  fmt #,##0
        values: B=6279543.8
[14] A="2021, target population for 5 cycles and 4 cycles"
[15] A="Target population for districts with 5 cycles" | C="Source: Malaria Consortium, 2021 SMC coverage report, Burkina Faso, Chad, Mozambique, Nigeria, Togo, and Uganda, Table 9: Administrative coverage by country, cycle and age group (tally sheet method), row "Burkina Faso""
    B  entered values: B=673359  fmt #,##0
[16] A="Target population for districts with 4 cycles" | C="Calculation"
    B  =B7-B15   <- as written in B16  fmt #,##0
        values: B=1348394
[18] A="Months of coverage per person"
[19] C="Calculation"
    A  entered values: A=2018
    B  =B10/B4   <- as written in B19  fmt 0.0
        values: B=3.554704595
[20] C="Calculation"
    A  entered values: A=2019
    B  =B11/B5   <- as written in B20  fmt 0.0
        values: B=3.583
[21] C="Calculation"
    A  entered values: A=2020
    B  =B12/B6   <- as written in B21  fmt 0.0
        values: B=3.866
[22] A="Average months of coverage per person, 2017-2020 (4 cycle)" | C="Calculation"
    B  =AVERAGE.WEIGHTED(B19:B21,B4:B6)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  fmt 0.0
        values: B=3.696121563
[23] A="Estimated months of coverage per person for 5 cycle districts, 2021" | C="Calculation. Here we use the rough assumption that months of coverage would be proportional in 5 cycle districts as to 4 cycle districts."
    B  =B22/4*5   <- as written in B23  fmt 0.0
        values: B=4.620151954
[25] A="Person-months coverage 2021"
[26] A="5 cycle districts" | C="Calculation"
    B  =B15*B23   <- as written in B26  fmt #,##0
        values: B=3111020.899
[27] A="4 cycles districts" | C="Calculation"
    B  =B22*B16   <- as written in B27  fmt #,##0
        values: B=4983828.139
[28] A="Total" | C="Calculation"
    B  =sum(B26:B27)   <- as written in B28  fmt #,##0
        values: B=8094849.038
```
