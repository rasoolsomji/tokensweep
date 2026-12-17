# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="PCV"
[4] A="Explainer"
[5] A="This section calculates % of under 5 deaths from lower respiratory infection (LRTI) that are due to S. pneumoniae (SP)"
[6] A="We rely on two difference sources of data to calculate the etiological fraction of LRTI and meningitis deaths that are due to SP"
[8] A="View-Hub"
[10] A="Explainer"
[11] A="To calculate the % of pneumococcal meningitis deaths due to SP, we divided pneumococcal meningitis death rate from View-Hub by the pneumococcal meningitis death rate from IHME"
[12] A="More explanation of why we rely on View-Hub for etiological fraction is in this write-up: https://docs.google.com/document/d/18FkjYLTVMRLHRXPwxh7lhiBsACKTWTGPozXCiZYKKwA/edit#"
[14] A="View-Hub"
[15] A="Pneumococcal meningitis mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=19.66
[17] A="GBD 2017 data, for the year 2015" [note]
[18] A="Pneumococcal meningitis - deaths per 100,000" [note] | C="https://ghdx.healthdata.org/record/ihme-data/gbd-2017-cause-specific-mortality-1980-2017"
    B  entered values: B=22.36
[19] A="% of deaths occuring before 1 month" | C="https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s/edit#gid=139563792"
    B  entered values: B=0.12  fmt 0%
[20] A="Pneumococcal meningitis - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B18*(1-B19)   <- as written in B20  fmt #,##0.00
        values: B=19.6768
[22] A="Pneumococcal meningitis in IHME vs. View-Hub" | C="Calculation"
    B  =B20/B15   <- as written in B22  fmt 0.00
        values: B=1.000854527
[24] A="CHAMPS"
[26] A="Explainer"
[27] A="To calculate the % of pneumococcal LRTI deaths due to SP, we relied on data from Mahtab et al. 2024, which was a study that analyzed post-mortem pneumonia deaths for children aged 1–59 months in sub-Saharan Africa and South Asia from 2016 to 2022"
[28] A="We place the most weight on data from countries with PCV3 vaccination rates most similar to Nigeria's during the period when the post-mortem data was analyzed (i.e. roughly from 2017 through 2022)"
[30] B="CHAMPS (Dec 2016-2022)" [note]
[31] A="Country" | B="Total pneumonia deaths" [note] | C="Share of pneumonia deaths due to SP" [note] | D="Weights based on pneumonia deaths in CHAMPS" | E="PCV3 vaccination rates (WUENIC, 2017-2022 average)" | F="Weights based on similarity of PCV3 coverage to Nigeria" [note]
[32] A="Ethiopia"
    B  entered values: B=20
    C  =9/B32   <- as written in C32  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.45
    D  =B32/SUM($B$32:$B$37)   <- as written in D32  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.04415011038
    E  =INDEX('WUENIC PCV3 coverage (2010-2022'!P:P,MATCH(A32,'WUENIC PCV3 coverage (2010-2022'!B:B,0))   <- as written in E32  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=64.33333333
    F  entered values: F=0.25  fmt 0%
[33] A="Kenya"
    B  entered values: B=78
    C  =22/B33   <- as written in C33  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.2820512821
    D  =B33/SUM($B$32:$B$37)   <- as written in D33  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.1721854305
    E  =INDEX('WUENIC PCV3 coverage (2010-2022'!P:P,MATCH(A33,'WUENIC PCV3 coverage (2010-2022'!B:B,0))   <- as written in E33  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=89.83333333
    F  =25/3/100   <- as written in F33  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.08333333333
[34] A="Mali"
    B  entered values: B=30
    C  =15/B34   <- as written in C34  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.5
    D  =B34/SUM($B$32:$B$37)   <- as written in D34  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.06622516556
    E  =INDEX('WUENIC PCV3 coverage (2010-2022'!P:P,MATCH(A34,'WUENIC PCV3 coverage (2010-2022'!B:B,0))   <- as written in E34  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=73.5
    F  entered values: F=0.25  fmt 0%
[35] A="Mozambique"
    B  entered values: B=90
    C  =38/B35   <- as written in C35  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.4222222222
    D  =B35/SUM($B$32:$B$37)   <- as written in D35  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.1986754967
    E  =INDEX('WUENIC PCV3 coverage (2010-2022'!P:P,MATCH(A35,'WUENIC PCV3 coverage (2010-2022'!B:B,0))   <- as written in E35  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=69.83333333
    F  entered values: F=0.25  fmt 0%
[36] A="Sierra Leone"
    B  entered values: B=84
    C  =16/B36   <- as written in C36  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.1904761905
    D  =B36/SUM($B$32:$B$37)   <- as written in D36  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.1854304636
    E  =INDEX('WUENIC PCV3 coverage (2010-2022'!P:P,MATCH(A36,'WUENIC PCV3 coverage (2010-2022'!B:B,0))   <- as written in E36  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=91.66666667
    F  =25/3/100   <- as written in F36  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.08333333333
[37] A="South Africa"
    B  entered values: B=151
    C  =23/B37   <- as written in C37  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.1523178808
    D  =B37/SUM($B$32:$B$37)   <- as written in D37  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.3333333333
    E  =INDEX('WUENIC PCV3 coverage (2010-2022'!P:P,MATCH(A37,'WUENIC PCV3 coverage (2010-2022'!B:B,0))   <- as written in E37  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=84.33333333
    F  =25/3/100   <- as written in F37  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.08333333333
[38] A="Weighted-average:"
    D  =AVERAGE.WEIGHTED(C32:C37,D32:D37)   <- Google-only formula recovered from the export wrapper, as in D38; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.2715231788
    F  =AVERAGE.WEIGHTED(C32:C37,F32:F37)   <- Google-only formula recovered from the export wrapper, as in F38; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.3951260017
[41] A="HiB"
[43] A="Explainer"
[44] A="This section calculates % of under 5 deaths from lower respiratory infection (LRTI) that are due to HiB"
[45] A="To calculate the % of LRTI deaths due to HiB, we divide number of HiB pneumonia deaths from View-Hub by number of total LRTI deaths from IHME in the same year."
[46] A="To calculate the % of HiB meningitis deaths due to SP, we divided HiB meningitis death rate from View-Hub by the pneumococcal meningitis death rate from IHME"
[47] A="More explanation of why we rely on View-Hub for etiological fraction is in this write-up: https://docs.google.com/document/d/18FkjYLTVMRLHRXPwxh7lhiBsACKTWTGPozXCiZYKKwA/edit#"
[49] A="View-Hub"
[50] A="HiB pneumonia mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=9.6
[51] A="HiB meningitis mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=2.71
[52] A="Other HiB mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=0.01
[54] A="GBD 2021 data, for the year 2015" [note]
[55] A="LRTI - deaths per 100,000" | C="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2021-permalink/ff7ef6aba842688c50e1caf73677586d"
    B  entered values: B=465.04
[56] A="% of deaths before 1 month" | C="https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s/edit#gid=139563792"
    B  entered values: B=0.2758053755  fmt 0%
[57] A="LRTI - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B55*(1-B56)   <- as written in B57  fmt #,##0.00
        values: B=336.7794682
[58] A="HiB meningitis - deaths per 100,000" [note] | C="https://gbd2017.healthdata.org/gbd-search?params=gbd-api-2017-permalink/6f02af31e506645adc62bcf9834a03e6"
    B  entered values: B=27.04
[59] A="% of deaths before 1 month" | C="https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s/edit#gid=139563792"
    B  entered values: B=0.11  fmt 0%
[60] A="HiB meningitis - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B58*(1-B59)   <- as written in B60  fmt #,##0.00
        values: B=24.0656
[62] A="All LRTI vs. pneumonia due to HiB" | C="Calculation"
    B  =(B50+B52)/B57   <- as written in B62  fmt #,##0.00
        values: B=0.02853499369
[63] A="HiB meningitis in IHME vs. View-Hub" | C="Calculation"
    B  =B51/B60   <- as written in B63  fmt 0.00
        values: B=0.1126088691
```
