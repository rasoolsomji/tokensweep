# Main calculation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculation - cost-effectiveness analysis Teaching at The Right Level"
[3] B="Pessimistic" | C="Middle" | D="Optimistic" | E="Source"
[4] A="Fractional increase in income per extra year of schooling" | E="Psacharopoulos and Patrinos, 2018"
    B:D  entered values: B=0.088, C=0.088, D=0.088  fmt 0.000
[5] A="Fractional increase in ln(income) per extra year of schooling" | E="Calculation"
    B:D  =LN(1+B4)-LN(1)   <- as written in B5  fmt 0.000
        values: B=0.08434114843, C=0.08434114843, D=0.08434114843
[6] A="Discount rate" | E="Range in GiveWell staff discount rate values in their cost-effectiveness analysis 2019 version 6"
    B:D  entered values: B=0.06, C=0.04, D=0.025  fmt 0.000
[7] A="1/(1+discount rate)" | E="Calculation"
    B:D  =1/(1+B6)   <- as written in B7  fmt 0.000
        values: B=0.9433962264, C=0.9615384615, D=0.9756097561
[8] A="Duration of benefits (years)" | E="Assume long-term benefits for 20 to 40 years"
    B:D  entered values: B=20, C=30, D=40  fmt 0
[9] A="Number of years until start of benefits" | E="Benefits received in grades 3 to 5. Time to benefits will depend on years in school, etc."
    B:D  entered values: B=8, C=5, D=3  fmt 0
[10] A="Discounted value of future ln(earnings) per extra year of schooling" | E="Calculation"
    B:D  =(B7^((B8+B9)+1)-B7)/(B7-1)*B5-(B7^((B9)+1)-B7)/(B7-1)*B5   <- as written in B10  fmt 0.000
        values: B=0.6069501501, C=1.198723107, D=1.966027773
[11] A="Standard deviation increase in test scores per 100 USD" | E="Discussion with J-PAL on TaRL studies in India"
    B:D  entered values: B=0.61, C=0.61, D=2.93  fmt 0.00
[12] A="Extra years of schooling for one standard deviation in test scores" | E="See EducationReturns worksheet, columns I and J"
    B  =EducationReturns!L7   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=2
    C  =EducationReturns!L8   <- as written in C12  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=4.283333333
    D  =EducationReturns!L3   <- as written in D12  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=9.45
[13] A="Extra years of schooling per 100 USD" | E="Calculation"
    B:D  =B11*B12   <- as written in B13  fmt 0.00
        values: B=1.22, C=2.612833333, D=27.6885
[14] A="Discounted value of future ln(earnings) per 100 USD spent" | E="Calculation"
    B:D  =B10*B13   <- as written in B14  fmt 0.00
        values: B=0.7404791831, C=3.132063691, D=54.43635998
[15] A="ln(income) net present value increase per USD" | E="Calculation"
    B:D  =B14/100   <- as written in B15  fmt 0.000
        values: B=0.007404791831, C=0.03132063691, D=0.5443635998
[16] A="Ratio to GiveDirectly value" | E="GiveDirectly value of 0.00238 from GiveWell 2019 version 6 cost-effectiveness analysis"
    B:D  =ROUND(B15/0.00238,0)   <- as written in B16  fmt 0
        values: B=3, C=13, D=229
```
