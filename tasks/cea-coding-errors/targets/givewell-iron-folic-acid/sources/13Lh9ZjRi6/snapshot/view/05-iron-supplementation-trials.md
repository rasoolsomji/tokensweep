# Iron supplementation trials

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study name" | B="Participants" | C="Location" | D="Description of intervention" | E="Iron compound" | F="Anemia risk ratio" | G="Weight in anemia prevalence analysis in Low et al. 2013" [note] | H="Date of the study" [note] | I="Source" | J="Supplementation elemental iron intake per day (mg)" | K="Days taken per week" | L="Additional mg per week" | M="Adjustment relative to NaFeEDTA" | N="NaFeEDTA-equivalent additional mg per week"
[2] A="Ayoya 2012" | B="7-12 year-old anemia children infected with Schistosoma haemotobium. 105 in iron group and 97 in control group." | C="Mali" | D="Ferrous sulfate 100 mg 5 times per week + treatment for schistosomiasis vs. treatment for schistosomiasis only, 12 weeks" | E="Ferrous sulfate 100 mg" | F="0.67 [95% CI 0.57 to 0.79]" | I="Low et al. 2013, Pg e794-e796, Table 1 and Ayoya 2012, Pg 235."
    G  entered values: G=0.227  fmt 0.00%
    H,K  entered values: H=2010, K=5
    J  =60/3   <- as written in J2  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=20
    L,N  =J2*K2   <- as written in L2  (pattern 2 of 2 in this row)
        values: L=100, N=100
    M  entered values: M=1  fmt 0.00
[3] A="Berger 1997" | B="3.3-8.3 year-old anemic children. 58 in iron group, 57 in placebo group" | C="Bolivia" | D="3-4 mg elemental iron per kg body weight, 5 days per week or 1 day per week, 16 weeks" | E="Ferrous sulfate" | F="0.18 [95% CI 0.10 to 0.32]" | I="Low et al. 2013, Pg e794-e796, Table 1."
    G  entered values: G=0.142  fmt 0.00%
    H,K  entered values: H=1995, K=5
    J  =3.5*18   <- as written in J3  (pattern 1 of 2 in this row)  fmt #,##0
        values: J=63
    L,N  =J3*K3   <- as written in L3  (pattern 2 of 2 in this row)
        values: L=315, N=315
    M  entered values: M=1  fmt 0.00
[4] A="de Silva 2003" | B="5-10 year-old children" | C="Sri Lanka" | D="60 mg elemental iron for 8 weeks" | E="Ferrous sulfate" | F="0.85 [95% CI 0.63 to 1.15]" | I="Low et al. 2013, Pg e794-e796, Table 1."
    G  entered values: G=0.201  fmt 0.00%
    H,K  entered values: H=2001, K=7
    J  entered values: J=60  fmt #,##0
    L,N  =J4*K4   <- as written in L4
        values: L=420, N=420
    M  entered values: M=1  fmt 0.00
[5] A="Gebreselassie 1996" | B="5 to 14 year-old children" | C="Ethiopia" | D="300 mg ferrous sulfate (60 mg elemental iron); daily for 7 weeks" | E="Ferrous sulfate" | F="0.54 [95% CI 0.47 to 0.61]" | I="Low et al. 2013, Pg e794-e796, Table 1."
    G  entered values: G=0.232  fmt 0.00%
    H,K  entered values: H=1994, K=7
    J  entered values: J=60  fmt #,##0
    L,N  =J5*K5   <- as written in L5
        values: L=420, N=420
    M  entered values: M=1  fmt 0.00
[6] A="Gopaldas 1985" | B="Not available" | C="India" | D:E="Not available" | F="0.54 [95% CI 0.46 to 0.64]" | I="Low et al. 2013, Pg e794-e796, Table 1."
    G  entered values: G=0  fmt 0%
    H,K,N  entered values: H=1990, K=0, N=0
    J,L:M  EMPTY (no value, no formula)
[7] A="Seshadri 1989 (study 4)" | B="8-15 year-old children" | C="India" | D="60 mg elemental iron for 12 months" | E="Unknown" | F="0.33 [95% CI 0.23 to 0.48]" | I="Low et al. 2013, Pg e794-e796, Table 1."
    G  entered values: G=0.185  fmt 0.00%
    H,K  entered values: H=1987, K=7
    J  entered values: J=60  fmt #,##0
    L,N  =J7*K7   <- as written in L7
        values: L=420, N=420
    M  entered values: M=1  fmt 0.00
[8] A="Sungthong 2002" | B="6-13 year-old children" | C="Thailand" | D="Ferrous sulfate 60 mg + albendazole for 16 weeks" | E="Ferrous sulfate" | F="0.06 [95% CI 0.00 to 1.02]" | I="Low et al. 2013, Pg e794-e796, Table 1."
    G  entered values: G=0.013  fmt 0.00%
    H,K  entered values: H=1999, K=7
    J  entered values: J=60  fmt #,##0
    L,N  =J8*K8   <- as written in L8
        values: L=420, N=420
    M  entered values: M=1  fmt 0.00
[10] A="Weighted average"
    N  =AVERAGE.WEIGHTED(N2:N8,G2:G8)   <- Google-only formula recovered from the export wrapper, as in N10; the stored result is all the export keeps
        values: N=332.45
[11] A="Evidence Action India"
    J:K  entered values: J=60, K=1
    L,N  =J11*K11   <- as written in L11
        values: L=60, N=60
    M  entered values: M=1  fmt 0.00
```
