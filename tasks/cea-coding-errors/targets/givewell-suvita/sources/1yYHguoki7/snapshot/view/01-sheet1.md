# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Chad (national-level)" | D="Chad (weighted average of regions)" | E="Batha" | F="Hadjer Lamis" | G="Salamat" | H="Sila" | I="Chari Bagrumi" | J="Mayo Kebbi Est" | K="Mayo Kebbi Ouest" | L="Source"
[2] A="Number of bed nets to be distributed" | L="https://givewell.app.box.com/file/814683516564"
    E:K  entered values: E=443900, F=582350, G=281550, H=453250, I=550200, J=742150, K=524950  fmt #,##0
[4] A="Under-5 mortality per 1,000 live births, 2004" | L="https://vizhub.healthdata.org/lbd/under5#"
    C,E:K  entered values: C=172.7, E=125.3, F=172.3, G=181.2, H=141.4, I=188.9, J=179.1, K=182.9
    D  =AVERAGE.WEIGHTED(E4:K4,$E$2:$K$2)   <- Google-only formula recovered from the export wrapper, as in D4; the stored result is all the export keeps  fmt #,##0.0
        values: D=168.7736485
[5] A="Under-5 mortality per 1,000 live births, 2017" | L="https://vizhub.healthdata.org/lbd/under5#"
    C,E:H,J:K  entered values: C=117.1, E=90.9, F=120.4, G=109.8, H=97.6, J=126.1, K=124.5
    D  =AVERAGE.WEIGHTED(E5:K5,$E$2:$K$2)   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  fmt #,##0.0
        values: D=117.2007853
    I  entered values: I=136  fmt 0.0
[7] A="P falciparum prevalence, 2-10 year-olds, 2019" | L="https://malariaatlas.org/trends/country/TCD"
    C  entered values: C=0.10651  fmt 0.0%
    D  =AVERAGE.WEIGHTED(E7:K7,$E$2:$K$2)   <- Google-only formula recovered from the export wrapper, as in D7; the stored result is all the export keeps  fmt 0.0%
        values: D=0.1175577914
    E:K  entered values: E=0.0789656, F=0.157396, G=0.145628, H=0.111537, I=0.130176, J=0.0860109, K=0.127515  fmt 0.00%
[9] A="Death rate per 100,000 people from malaria, 2019"
    C,E:K  entered values: C=43.7021, E=18.8591, F=48.6634, G=49.4178, H=42.9897, I=58.75, J=62.8325, K=75.7637
    D  =AVERAGE.WEIGHTED(E9:K9,$E$2:$K$2)   <- Google-only formula recovered from the export wrapper, as in D9; the stored result is all the export keeps  fmt #,##0.0
        values: D=52.77205773
[11] A="Baseline 1-59 month-old all-cause mortality in AMF countries before mass distribution of nets (per 1,000 child-years, GBD 2004)"
    C  entered values: C=31.47599562  fmt 0.0
    D  =AVERAGE.WEIGHTED(E11:K11,$E$2:$K$2)   <- Google-only formula recovered from the export wrapper, as in D11; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: D=30.76038575
    E:K  =$C$11*(E4/$C$4)   <- as written in E11  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=22.83695571, F=31.40309232, G=33.02519054, H=25.77131314, I=34.42857887, J=32.64244826, K=33.33502952
[12] A="1-59 month-old all-cause mortality (per 1,000 child-years, GBD 2019)"
    C  entered values: C=18.38064919  fmt 0.0
    D  =AVERAGE.WEIGHTED(E12:K12,$E$2:$K$2)   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0
        values: D=18.39646899
    E:K  =$C$12*(E5/$C$5)   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=14.26815552, F=18.89863503, G=17.23480171, H=15.31982375, I=21.34729538, J=19.79333785, K=19.5421932
```
