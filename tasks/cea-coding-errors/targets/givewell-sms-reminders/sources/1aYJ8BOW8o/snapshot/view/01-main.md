# Main

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="PCV"
[4] A="Explainer"
[5] A="This section calculates % of under 5 deaths from lower respiratory infection (LRTI) that are due to S. pneumoniae (SP)"
[6] A="To calculate % of LRTI deaths due to SP, we divide number of pneumococcal pneumonia deaths from View-Hub by number of total LRTI deaths from IHME in the same year."
[7] A="To calculate % of pneumococcal meningitis deaths due to SP, we divided pneumococcal meningitis death rate from View-Hub by the pneumococcal meningitis death rate from IHME"
[8] A="More explanation of why we rely on View-Hub for etiological fraction is in this write-up: https://docs.google.com/document/d/18FkjYLTVMRLHRXPwxh7lhiBsACKTWTGPozXCiZYKKwA/edit#"
[10] A="View-Hub"
[11] A="Pneumococcal pneumonia mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=165.8
[12] A="Pneumococcal meningitis mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=19.66
[13] A="Other pneumococcal mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=6.18
[15] A="GBD 2019 data, for the year 2015" [note]
[16] A="LRTI - deaths per 100,000" | C="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/16ec69385038baa9b9c3db7c3f8c9154"
    B  entered values: B=471.04
[17] A="% of deaths occuring before 1 month" | C="https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s/edit#gid=139563792"
    B  entered values: B=0.2758053755  fmt 0%
[18] A="LRTI - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B16*(1-B17)   <- as written in B18  fmt #,##0.00
        values: B=341.1246359
[19] A="Pneumococcal meningitis - deaths per 100,000" [note] | C="https://gbd2017.healthdata.org/gbd-search/?params=gbd-api-2017-permalink/c4cb89dc24576af94c480ed5811d3f45"
    B  entered values: B=22.36
[20] A="% of deaths occuring before 1 month" | C="https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s/edit#gid=139563792"
    B  entered values: B=0.12  fmt 0%
[21] A="Pneumococcal meningitis - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B19*(1-B20)   <- as written in B21  fmt #,##0.00
        values: B=19.6768
[23] A="All LRTI vs. pneumonia due to SP" | C="Calculation"
    B  =(B11+B13)/B18   <- as written in B23  fmt #,##0.00
        values: B=0.5041559064
[24] A="Pneumococcal meningitis in IHME vs. View-Hub" | C="Calculation"
    B  =B21/B12   <- as written in B24  fmt 0.00
        values: B=1.000854527
[26] A="HiB"
[28] A="Explainer"
[29] A="This section calculates % of under 5 deaths from lower respiratory infection (LRTI) that are due to HiB"
[30] A="To calculate % of LRTI deaths due to HiB, we divide number of HiB pneumonia deaths from View-Hub by number of total LRTI deaths from IHME in the same year."
[31] A="To calculate % of HiB meningitis deaths due to SP, we divided HiB meningitis death rate from View-Hub by the pneumococcal meningitis death rate from IHME"
[32] A="More explanation of why we rely on View-Hub for etiological fraction is in this write-up: https://docs.google.com/document/d/18FkjYLTVMRLHRXPwxh7lhiBsACKTWTGPozXCiZYKKwA/edit#"
[34] A="View-Hub"
[35] A="HiB pneumonia mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=9.6
[36] A="HiB meningitis mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=2.71
[37] A="Other HiB mortality rate per 100,000 children 1-59 months" | C="https://drive.google.com/file/d/1naRoA7DtbSZNW6VJi1T4ZCGYsVtFbGYJ/view?usp=sharing"
    B  entered values: B=0.01
[39] A="GBD 2019 data, for the year 2015"
[40] A="LRTI - deaths per 100,000" | C="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/16ec69385038baa9b9c3db7c3f8c9154"
    B  entered values: B=471.04
[41] A="% of deaths before 1 month" | C="https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s/edit#gid=139563792"
    B  entered values: B=0.2758053755  fmt 0%
[42] A="LRTI - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B40*(1-B41)   <- as written in B42  fmt #,##0.00
        values: B=341.1246359
[43] A="HiB meningitis - deaths per 100,000" [note] | C="https://gbd2017.healthdata.org/gbd-search?params=gbd-api-2017-permalink/6f02af31e506645adc62bcf9834a03e6"
    B  entered values: B=27.04
[44] A="% of deaths before 1 month" | C="https://docs.google.com/spreadsheets/d/1Y4mfEplnI6kngyv7CeMqVCKMU8gQU-_vxSaJocohy7s/edit#gid=139563792"
    B  entered values: B=0.11  fmt 0%
[45] A="HiB meningitis - deaths per 100,000, adjusted for deaths after 1 month" | C="Calculation"
    B  =B43*(1-B44)   <- as written in B45  fmt #,##0.00
        values: B=24.0656
[47] A="All LRTI vs. pneumonia due to HiB" | C="Calculation"
    B  =(B35+B37)/B42   <- as written in B47  fmt #,##0.00
        values: B=0.02817152146
[48] A="HiB meningitis in IHME vs. View-Hub" | C="Calculation"
    B  =B36/B45   <- as written in B48  fmt 0.00
        values: B=0.1126088691
```
