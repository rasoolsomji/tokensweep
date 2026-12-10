# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Source" | D="Notes"
[2] A="Estimated population size of children aged 1-59 months in PMI states" [note] | C="Calculation" [note]
    B  entered values: B=9922172.502  fmt #,##0
[3] A="Estimated population size of children aged 1-59 months in Global Fund states" [note] | C="Calculation" [note]
    B  entered values: B=16012637.57  fmt #,##0
[5] A="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC) (2020), Global Fund states, targeted by Global Fund" | C="Malaria Consortium SMC philanthropy report 2020, Pg 16, Table 7" [note]
    B  entered values: B=6450000  fmt #,##0
[6] A="Target population of 3-59 month-olds for seasonal malaria chemoprevention programs (SMC) (2020), PMI states, targeted by PMI" | C="Malaria Consortium SMC philanthropy report 2020, Pg 16, Table 7" [note]
    B  entered values: B=960000  fmt #,##0
[8] A="Target population of 3-59 month-olds for SMC (2021), philanthropic funding, Bauchi" | C="Malaria Consortium, 2021 SMC Target Population Nigeria" [note] | D="PMI state" [note] | E="We rely on data from 2021 for these states because it is based on campaign micro-planning information, rather than census figures. Our guess is that campaign micro-planning information is more likely to be accurate." [note]
    B  entered values: B=1529895  fmt #,##0
[9] A="Target population of 3-59 month-olds for SMC (2021), philanthropic funding, Borno" | C="Malaria Consortium, 2021 SMC Target Population Nigeria" [note] | D="PMI state" [note]
    B  entered values: B=2051770  fmt #,##0
[10] A="Target population of 3-59 month-olds for SMC (2021), philanthropic funding, Kebbi" | C="Malaria Consortium, 2021 SMC Target Population Nigeria" [note] | D="PMI state" [note]
    B  entered values: B=1230326  fmt #,##0
[11] A="Target population of 3-59 month-olds for SMC (2021), philanthropic funding, Kogi" | C="Malaria Consortium, 2021 SMC Target Population Nigeria" [note] | D="Islamic Development Bank state" [note]
    B  entered values: B=384155  fmt #,##0
[12] A="Target population of 3-59 month-olds for SMC (2021), philanthropic funding, Nasarawa" | C="Malaria Consortium, 2021 SMC Target Population Nigeria" [note] | D="PMI state" [note]
    B  entered values: B=952480  fmt #,##0
[13] A="Target population of 3-59 month-olds for SMC (2021), philanthropic funding, Plateau" | C="Malaria Consortium, 2021 SMC Target Population Nigeria" [note] | D="PMI state" [note]
    B  entered values: B=787803  fmt #,##0
[14] A="Target population of 3-59 month-olds for SMC (2021), philanthropic funding, Sokoto" | C="Malaria Consortium, 2021 SMC Target Population Nigeria" [note] | D="PMI state" [note]
    B  entered values: B=1197839  fmt #,##0
[16] A="Target population of 3-59 month-olds for SMC (2022), philanthropic funding, FCT" | C="Malaria Consortium, 2022 SMC Target Population Nigeria" [note] | D="Islamic Development Bank state" [note] | E="We rely on data from 2022 for these states because data from 2021 is not available. See Malaria Consortium, 2021 SMC Target Population Nigeria" [note]
    B  entered values: B=1107681  fmt #,##0
[17] A="Target population of 3-59 month-olds for SMC (2022), philanthropic funding, Oyo" | C="Malaria Consortium, 2022 SMC Target Population Nigeria" [note] | D="PMI state" [note]
    B  entered values: B=250830  fmt #,##0
[19] A="Total population of 3-59 month-olds targeted for seasonal malaria chemoprevention programs (SMC), PMI states" | C="Calculation"
    B  =B6+sumif(D8:D17,"PMI state",B8:B17)   <- as written in B19  fmt #,##0
        values: B=8960943
[20] A="Total population of 3-59 month-olds targeted for seasonal malaria chemoprevention programs (SMC), Global Fund states" | C="Calculation"
    B  =B5+sumif(D8:D17,"Global Fund state",B8:B17)   <- as written in B20  fmt #,##0
        values: B=6450000
[21] A="% of children aged 1-59 months targeted for seasonal malaria chemoprovention programs (SMC), PMI states" | C="Calculation"
    B  =B19/B2   <- as written in B21  fmt 0%
        values: B=0.9031230809
[22] A="% of children aged 1-59 months targeted for seasonal malaria chemoprovention programs (SMC), Global Fund states" | C="Calculation"
    B  =B20/B3   <- as written in B22  fmt 0%
        values: B=0.4028068437
```
