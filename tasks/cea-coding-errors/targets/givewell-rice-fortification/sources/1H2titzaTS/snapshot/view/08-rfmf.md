# RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="India population figures"
[2] B="Population, 2011, crore (ten million)" | C="Population, 2011" [note] | D="Population, 2020" [note] | E="Population, 2020, 6 months to 19 years old" [note]
[3] A="Rajasthan" | F="Calc"
    B  entered values: B=6.86
    C  =B3*10000000   <- as written in C3  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=68600000
    D  =C3*RFMF!$B$10   <- as written in D3  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=75734400
    E  =D3*RFMF!$B$12   <- as written in E3  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=26220331.2
[4] A="Madhya Pradesh" | F="Calc"
    B  entered values: B=7.27
    C  =B4*10000000   <- as written in C4  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=72700000
    D  =C4*RFMF!$B$10   <- as written in D4  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=80260800
    E  =D4*RFMF!$B$12   <- as written in E4  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=27787435.54
[5] A="Jharkhand" | F="Calc"
    B  entered values: B=3.3
    C  =B5*10000000   <- as written in C5  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=33000000
    D  =C5*RFMF!$B$10   <- as written in D5  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=36432000
    E  =D5*RFMF!$B$12   <- as written in E5  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=12613278.86
[6] A="Haryana" | F="Calc"
    B  entered values: B=2.54
    C  =B6*10000000   <- as written in C6  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=25400000
    D  =C6*RFMF!$B$10   <- as written in D6  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=28041600
    E  =D6*RFMF!$B$12   <- as written in E6  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=9708402.514
[7] A="Uttarakhand" | F="Calc"
    B  entered values: B=1.01
    C  =B7*10000000   <- as written in C7  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=10100000
    D  =C7*RFMF!$B$10   <- as written in D7  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=11150400
    E  =D7*RFMF!$B$12   <- as written in E7  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=3860427.771
[8] A="Total, target states" | F="Calc"
    D:E  =sum(D3:D7)   <- as written in D8  fmt #,##0
        values: D=231619200, E=80189875.89
[10] A="India, % population growth, 2011-2020" [note] | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=IN"
    B  =1.38/1.25   <- as written in B10  fmt 0.00%
        values: B=1.104
[11] A="India, % population ages 0-14, 2020" | C="https://data.worldbank.org/indicator/SP.POP.0014.TO.ZS?locations=IN"
    B  entered values: B=0.262  fmt 0.00%
[12] A="India, % population ages 6 months to 19 years old, 2020" [note] | C="Calc"
    B  =B11/14*(19-0.5)   <- as written in B12  fmt 0.00%
        values: B=0.3462142857
[13] A="India, total population, 2020" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=IN"
    B  =1380004*1000   <- as written in B13  fmt #,##0
        values: B=1380004000
[15] A="RFMF, current states in India (Rajasthan, Madhya Pradesh, Jharkhand, Haryana, Uttarakhand)"
[16] A="Expected program duration, intense engagement, years" | C=""We propose that our engagement in a given state would last for around 6-7 years: ~4-5 years of more intense engagement with dedicated support at the state and sub-state levels. This would include the presence of field staff to support with addressing delivery challenges. ~2 years of less intense engagement, focused on state-level technical and implementation support. We expect that the budget wou…"
    B  entered values: B=5
[17] A="Expected program duration, light touch engagement, years" | C=""We propose that our engagement in a given state would last for around 6-7 years: ~4-5 years of more intense engagement with dedicated support at the state and sub-state levels. This would include the presence of field staff to support with addressing delivery challenges. ~2 years of less intense engagement, focused on state-level technical and implementation support. We expect that the budget wou…"
    B  entered values: B=2
[18] A="Cost of program per year, intense engagament" | C="Source: IFA budget"
    B  ='Cost and RFMF'!B28   <- as written in B18  fmt "$"#,##0
        values: B=2696669
[19] A="Cost of program per year, light touch engagement" | C=""We propose that our engagement in a given state would last for around 6-7 years: ~4-5 years of more intense engagement with dedicated support at the state and sub-state levels. This would include the presence of field staff to support with addressing delivery challenges. ~2 years of less intense engagement, focused on state-level technical and implementation support. We expect that the budget wou…"
    B  =average('Cost and RFMF'!G28:H28)   <- as written in B19  fmt "$"#,##0
        values: B=1752834.85
[20] A="Current grant, timeline covered, years" | C="“For this program, we’d like to have a 1.5 year transition period, if GiveWell decides not to continue funding this program. Given we’re expecting to have a decision point ("endline" analysis for our test at scale evaluation) in Q3 2024 based on our current planned data collection timelines, this should allow for GiveWell to reach a decision on continuation funding for the program by end 2024. We …"
    B  entered values: B=4
[21] A="Additional costs, intense engagement" | C="Calc"
    B  =(B16-B20)*B18   <- as written in B21  fmt "$"#,##0
        values: B=2696669
[22] A="Additional costs, light touch engagement" | C="Calc"
    B  =B19*B17   <- as written in B22  fmt "$"#,##0
        values: B=3505669.7
[23] A="Additional costs, total" | C="Calc"
    B  =sum(B21:B22)   <- as written in B23  fmt "$"#,##0
        values: B=6202338.7
[25] A="RFMF, additional states"
[27] A="States EvAc will work with at scale, % of total India population" | C="Subjective guess" [note]
    B  entered values: B=0.3  fmt 0%
[28] A="States EvAc will work with at scale (excluding currently supported states), total population" | C="Calc"
    B  =(B13-D8)*B27   <- as written in B28
        values: B=344515440
[29] A="States EvAc currently supports, total project cost (seven years)" | C="Calc"
    B  =B23+ 'Grant size'!B2   <- as written in B29  fmt "$"#,##0
        values: B=16989009.7
[30] A="Additional states EvAc plans to support at scale, total project cost (seven years)" | C="Calc" [note]
    B  =B29*(B28/D8)   <- as written in B30  fmt "$"#,##0
        values: B=25269822.85
[32] A="Total RFMF in India" [note] | C="Calc"
    B  =sum(B23,B30)   <- as written in B32  fmt "$"#,##0
        values: B=31472161.55
```
