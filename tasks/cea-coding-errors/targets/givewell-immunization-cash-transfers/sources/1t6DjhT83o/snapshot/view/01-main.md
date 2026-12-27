# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="PCV"
[4] A="Explainer"
[5] A="This section calculates % of under 5 deaths from lower respiratory infection (LRTI) that are due to SP"
[6] A="To calculate % of LRTI deaths due to SP, we divide number of pneumococcal pneumonia deaths from View-Hub by number of total LRTI deaths from IHME in the same year."
[7] A="To calculate % of pneumococcal meningitis deaths due to SP, we divided pneumococcal meningitis death rate from View-Hub by the pneumococcal meningitis death rate from IHME"
[8] A="More explanation of why we rely on View-Hub for etiological fraction is in this write-up: https://docs.google.com/document/d/18FkjYLTVMRLHRXPwxh7lhiBsACKTWTGPozXCiZYKKwA/edit#"
[10] A="View-Hub"
[11] A="Pneumococcal pneumonia mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=51.13
[12] A="Pneumococcal meningitis mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=6.47
[13] A="Other pneumococcal mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=2.03
[15] A="GBD 2019 data, for the year 2015"
[16] A="LRTI - deaths per 100,000" | C="IHME, GBD Results, "<5 death rate from lower respiratory infections in Pakistan, 2015""
    B  entered values: B=186.73
[17] A="% of deaths occuring before 1 month" | C="https://vizhub.healthdata.org/gbd-results/?params=gbd-api-2019-permalink/966f3e7aca8ff13bfa0cd330046d9ded"
    B  entered values: B=0.3250640254  fmt 0%
[18] A="LRTI - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B16*(1-B17)   <- as written in B18  fmt #,##0.00
        values: B=126.0307945
[19] A="Pneumococcal meningitis - deaths per 100,000" [note] | C="IHME, GBD Results 2017, "Death rate from lower respiratory infections and pneumococcal meningitis in Pakistan, 2015""
    B  entered values: B=3.91
[20] A="% of deaths occuring before 1 month" | C="https://gbd2017.healthdata.org/gbd-results/?params=gbd-api-2017-permalink/3de58a499d66dd2a4bc4027ae011b47d"
    B  entered values: B=0.1104299073  fmt 0%
[21] A="Pneumococcal meningitis - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B19*(1-B20)   <- as written in B21  fmt #,##0.00
        values: B=3.478219062
[23] A="All LRTI vs. pneumonia due to SP" | C="Calculation"
    B  =(B11+B13)/B18   <- as written in B23  fmt #,##0.00
        values: B=0.4218016731
[24] A="Pneumococcal meningitis in IHME vs. View-Hub" | C="Calculation"
    B  =B21/B12   <- as written in B24  fmt 0.00
        values: B=0.537591818
[26] A="HiB"
[28] A="Explainer"
[29] A="This section calculates % of under 5 deaths from lower respiratory infection (LRTI) that are due to HiB"
[30] A="To calculate % of LRTI deaths due to HiB, we divide number of HiB pneumonia deaths from View-Hub by number of total LRTI deaths from IHME in the same year."
[31] A="To calculate % of HiB meningitis deaths due to SP, we divided HiB meningitis death rate from View-Hub by the pneumococcal meningitis death rate from IHME"
[32] A="More explanation of why we rely on View-Hub for etiological fraction is in this write-up: https://docs.google.com/document/d/18FkjYLTVMRLHRXPwxh7lhiBsACKTWTGPozXCiZYKKwA/edit#"
[34] A="View-Hub"
[35] A="HiB pneumonia mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=0.41
[36] A="HiB meningitis mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=0.12
[37] A="Other HiB mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=0  fmt 0.00
[39] A="GBD 2019 data, for the year 2015"
[40] A="LRTI - deaths per 100,000" | C="IHME, GBD Results, "<5 death rate from lower respiratory infections in Pakistan, 2015""
    B  entered values: B=186.73
[41] A="% of deaths before 1 month" | C="https://vizhub.healthdata.org/gbd-results/?params=gbd-api-2019-permalink/966f3e7aca8ff13bfa0cd330046d9ded"
    B  entered values: B=0.3250640254  fmt 0%
[42] A="LRTI - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B40*(1-B41)   <- as written in B42  fmt #,##0.00
        values: B=126.0307945
[43] A="HiB meningitis - deaths per 100,000" [note] | C="IHME, GBD Results 2017, "Death rate from lower respiratory infections and H influenzae type B meningitis in Pakistan, 2015""
    B  entered values: B=23.31
[44] A="% of deaths before 1 month" | C="https://gbd2017.healthdata.org/gbd-results/?params=gbd-api-2017-permalink/3de58a499d66dd2a4bc4027ae011b47d"
    B  entered values: B=0.109381066  fmt 0%
[45] A="HiB meningitis - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B43*(1-B44)   <- as written in B45  fmt #,##0.00
        values: B=20.76032735
[47] A="All LRTI vs. pneumonia due to HiB" | C="Calculation"
    B  =(B35+B37)/B42   <- as written in B47  fmt #,##0.00
        values: B=0.003253173175
[48] A="HiB meningitis in IHME vs. View-Hub" | C="Calculation"
    B  =B36/B45   <- as written in B48  fmt 0.00
        values: B=0.005780255676
```
