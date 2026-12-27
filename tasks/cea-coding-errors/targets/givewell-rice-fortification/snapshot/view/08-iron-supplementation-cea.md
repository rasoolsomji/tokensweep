# Iron supplementation CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | C="type" | D="India" | E="Source"
[2] A="Costs"
[3] A="GiveWell costs"
[4] B="Grant size" | C="input" | E="Arbitrary value"
    D  entered values: D=1000000  fmt "$"#,##0
[5] A="Cost breakdown"
[6] B="Percentage of total costs covered by the grantee" [note] | C="input" | E="GW assumption"
    D  entered values: D=1  fmt 0%
[7] A="Cost per person covered"
[8] B="Annual cost per person consuming IFA supplements" [note] | C="input" | E="Evidence Action IFA CEA (shared Feb 2022, unpublished)"
    D  entered values: D=0.42  fmt "$"#,##0.00
[9] A="Outputs"
[10] A="Number of individuals covered by iron supplementation program"
[11] B="Number of individuals consuming IFA supplements per year" | C="calc"
    D  =D4/(D6*D8)   <- as written in D11  fmt #,##0
        values: D=2380952.381
[12] A="Outcomes"
[13] A="Anemia morbidity averted"
[14] B="Annual anemia years lived with disability (YLDs) per 100,000 people, <20 year-olds" | C="supp" | E=""GBD 2021 estimates" sheet"
    D  =filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes", 'GBD 2021 estimates'!E4:E="Under 20",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="YLDs",'GBD 2021 estimates'!H4:H="Rate (per 100,000)")   <- Google-only formula recovered from the export wrapper, as in D14; the stored result is all the export keeps  fmt #,##0
        values: D=1414.424
[15] B="Risk ratio for anemia, supplementation with iron, Low et al. 2013" [note] | C="input" | E="Low et al. 2013"
    D  entered values: D=0.5
[16] B="Reduction in anemia prevalence" | C="calc"
    D  =1-D15   <- as written in D16  fmt 0%
        values: D=0.5
[17] A="Internal and external validity adjustments"
[18] B="Proportion of anemia YLDs attributed to dietary iron deficiency, <20 year-olds" | C="supp" | E=""GBD 2021 estimates" sheet"
    D  =filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="Dietary iron deficiency", 'GBD 2021 estimates'!E4:E="Under 20",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="YLDs",'GBD 2021 estimates'!H4:H="Number")/ filter('GBD 2021 estimates'!J4:J,'GBD 2021 estimates'!C4:C="All causes", 'GBD 2021 estimates'!E4:E="Under 20",'GBD 2021 estimates'!F4:F=D1,'GBD 2021 estimates'!G4:G="YLDs",'GBD 2021 estimates'!H4:H="Number")   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  fmt 0%
        values: D=0.6982196868
[19] B="Proportion of anemia YLDs attributed to dietary iron deficiency, trials included in Low et al. 2013" | C="supp" | E=""GBD 2021 estimates" sheet"
    D  ='Iron supplementation trials'!K10   <- as written in D19  fmt 0%
        values: D=0.5792468138
[20] B="Adjustment for differences in proportion of anemia YLDs attributed to dietary iron deficiency" | C="calc"
    D  =D18/D19-1   <- as written in D20  fmt 0%
        values: D=0.205392365
[21] B="% of program beneficiaries that are children <15" | C="supp" | E=""GBD 2021 estimates" sheet"
    D  =(QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '5-14 years'")+QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = 'Under 5'")) / QUERY('GBD 2021 estimates'!Z4:AH500, "SELECT AF WHERE Z = 'India' AND AB = '<20 years'")   <- Google-only formula recovered from the export wrapper, as in D21; the stored result is all the export keeps  fmt 0%
        values: D=0.7368191069
[22] B="% of program beneficiaries that are adults > 15" | C="calc"
    D  =1-D21   <- as written in D22  fmt 0%
        values: D=0.2631808931
[23] B="Assumed effect of inflammation on iron absorption" [note] | C="input" | E="GW estimate"
    D  entered values: D=0.2  fmt 0%
[24] B="Inflammation exposure index rating (as a % of max score) in program population" [note] | C="input" | E="GW inflammation index analysis"
    D  entered values: D=0.2222222222  fmt 0%
[25] B="Inflammation exposure index rating (as a % of max score) in study population" [note] | C="input" | E="GW inflammation index analysis"
    D  entered values: D=0.511  fmt 0%
[26] B="Adjustment for inflammation in program compared to study population" | C="calc"
    D  =((D25/D24-1)*D23)   <- as written in D26  fmt 0%
        values: D=0.2599
[27] B="Bioavailability-adjusted iron intake (relative to trial settings)" | C="input" | E="https://docs.google.com/spreadsheets/d/145-2SzApMbKGpeCSWCAcMKPBrMJ2KXRJsthBaM08xjk/edit?gid=1239383184#gid=1239383184&range=E89:F89"
    D  entered values: D=-0.2  fmt 0%
[28] B="Assumed effect of increased iron intake on anemia prevalence" | C="input" | E="GW estimate"
    D  entered values: D=0.5  fmt 0%
[29] B="Adjustment for weekly iron doseage, relative to trials" | C="calc"
    D  =D27*D28   <- as written in D29  fmt 0%
        values: D=-0.1
[30] B="Internal validity adjustment" | C="input" | E="GW iron supplementation and fortification intervention report"
    D  entered values: D=-0.1  fmt 0%
[31] B="External validity adjustment" | C="calc"
    D  =(1+D20)*(1+D26)*(1+D29)-1   <- as written in D31  fmt 0%
        values: D=0.3668064566
[32] A="Adjusted anemia morbidity averted"
[33] B="Adjusted reduction in anemia from iron supplementation" | C="calc"
    D  =D16*(1+D30)*(1+D31)   <- as written in D33  fmt 0%
        values: D=0.6150629055
[34] B="Annual anemia YLDs (all ages) averted by iron fortification" | C="calc"
    D  =D14*(D11/100000)*D33   <- as written in D34  fmt #,##0
        values: D=20713.32702
[35] B="Units of value assigned to 1 YLD averted" | C="input" | E="GW moral weights and discount rate"
    D  entered values: D=2.3
[36] B="Units of value from anemia YLDs averted" | C="calc"
    D  =D34*D35   <- as written in D36  fmt #,##0
        values: D=47640.65215
```
