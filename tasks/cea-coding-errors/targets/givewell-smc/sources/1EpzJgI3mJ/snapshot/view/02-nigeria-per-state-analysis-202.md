# Nigeria per-state analysis (202

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Nigeria per-state analysis, 2023"
[3] A="Costs"
[4] E="Overall" | F="Bauchi" | G="Borno" | H="FCT" | I="Kebbi" | J="Kogi" | K="Nasarawa" | L="Oyo" | M="Plateau" | N="Sokoto" | O="Notes"
[5] B="Total spending by Malaria Consortium (including research and overheads)" | O="See "2023 Nigeria costs by state" sheet"
    F:N  ='Source 2023 Nigeria costs by st'!B56   <- as written in F5  fmt "$"#,##0
        values: F=5822465.859, G=4742278.741, H=4235673.023, I=4076998.862, J=5380018.162, K=3646345.677, L=1849843.41, M=4203232.835, N=3575895.121
[6] B="Total spending by other philanthropic actors" | O="See "2023 Nigeria costs by state" sheet"
    F:N  ='Source 2023 Nigeria costs by st'!B57   <- as written in F6  fmt "$"#,##0
        values: F=627248, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[7] B="Total spending by governments" | O="See "2023 Nigeria costs by state" sheet"
    F:N  ='Source 2023 Nigeria costs by st'!B58   <- as written in F7  fmt "$"#,##0
        values: F=686462.4905, G=559109.5859, H=499381.3142, I=480673.8004, J=634298.3807, K=429900.2511, L=218094.5573, M=495556.6507, N=421594.206
[8] B="Total spending" | O="Calculation"
    F:N  =sum(F5:F7)   <- as written in F8  fmt "$"#,##0
        values: F=7136176.349, G=5301388.327, H=4735054.337, I=4557672.662, J=6014316.542, K=4076245.928, L=2067937.967, M=4698789.486, N=3997489.327
[9] B="Total reported target population" | O="Malaria Consortium, 2023 SMC Philanthropy Report, Table 3"
    F:N  ='Coverage Analysis'!L3   <- as written in F9  fmt #,##0
        values: F=2083940, G=2343824, H=914993, I=1372522, J=1179873, K=929052, L=307166, M=1000660, N=1367383
[10] B="Cost per child targeted covered by Malaria Consortium" | O="Calculation"
    F:N  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=2.793970008, G=2.02330838, H=4.629186259, I=2.97044336, J=4.559828186, K=3.92480257, L=6.022292212, M=4.200460531, N=2.61513791
[11] B="Cost per child targeted covered by other philanthropic actors" | O="Calculation"
    F:N  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=0.3009913913, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[12] B="Cost per child targeted covered by governments" | O="Calculation"
    F:N  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=0.3294060724, G=0.2385458916, H=0.5457761034, I=0.3502120916, J=0.5375988608, K=0.4627300206, L=0.7100218035, M=0.495229799, N=0.3083219595
[13] B="Overall cost per child targeted per round" | O="Calculation"
    F:N  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=3.424367472, G=2.261854272, H=5.174962363, I=3.320655452, J=5.097427047, K=4.38753259, L=6.732314015, M=4.69569033, N=2.92345987
[14] B="Overall cost per child targeted per cycle" | O="Calculation"
    F:N  =F13/Summary!B21   <- as written in F14  fmt "$"#,##0.00
        values: F=0.6848734944, G=0.565463568, H=1.034992473, I=0.830163863, J=1.019485409, K=0.8775065181, L=1.346462803, M=0.939138066, N=0.7308649674
[15] A="Coverage"
[17] B="Total person-months of coverage"
    F:N  ='Coverage Analysis'!L20   <- as written in F17  fmt #,##0
        values: F=10113360.82, G=8993252.688, H=3908850.096, I=5061861.136, J=5533604.37, K=4435294.248, L=1432622.224, M=4724115.86, N=5049745.419
[18] B="Adjustment for dose adherence" | O="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[19] B="Adjustment for self-report bias" | O="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are somewhat overstated so, we apply a 15% discount. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consorti…" [note]
    E  entered values: E=0.85  fmt 0%
[20] B="Adjusted total person-months of coverage"
    F:N  =$E$18*$E$19*F17   <- as written in F20  fmt #,##0
        values: F=8071978.938, G=7177964.633, H=3119848.704, I=4040124.466, J=4416646.328, K=3540030.104, L=1143447.428, M=3770553.074, N=4030454.306
[22] A="Cost per output"
[24] B="Cost per SMC cycle administered (total costs / total person-months of coverage)" | O="Calculation"
    F:N  =F8/F20   <- as written in F24  fmt "$"#,##0.00
        values: F=0.8840677613, G=0.7385642864, H=1.517719219, I=1.128102043, J=1.361738318, K=1.151472109, L=1.808511626, M=1.246180439, N=0.9918210265
[25] B="Cost per: equivalent child treated with 4 cycles" | O="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    F:N  =F24*4   <- as written in F25  fmt "$"#,##0.00
        values: F=3.536271045, G=2.954257146, H=6.070876874, I=4.512408171, J=5.446953273, K=4.605888434, L=7.234046502, M=4.984721757, N=3.967284106
[26] B="Cost per: equivalent child treated with 5 cycles" | O="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    F:N  =F24*5   <- as written in F26  fmt "$"#,##0.00
        values: F=4.420338806, G=3.692821432, H=7.588596093, I=5.640510213, J=6.808691591, K=5.757360543, L=9.042558128, M=6.230902196, N=4.959105132
```
