# EducationReturns

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study" | B="Extra years of education" | C="Increase in test scores (in standard deviations), min" | D="Increase in test scores (in standard deviations (stdev)), max" | E="Income increase, fractional (1=100%)" | F="Income increase per additional year" | G="Income increase per stdev, min" | H="Income increase per standard deviation, max" | I="Income increase per standard deviation, pooled value" | J="Number of years per stdev, min" | K="Number of years per stdev, max" | L="Number of years per stdev, avg or pooled"
[2] A="Psacharopoulos and Patrinos, 2018"
    F  entered values: F=0.08
[3] A="Duflo et al. 2017"
    B:E  entered values: B=1.26, C=0.12, D=0.15, E=0.24
    F  =E3/B3   <- as written in F3  (pattern 1 of 6 in this row)
        values: F=0.1904761905
    G  =E3/D3   <- as written in G3  (pattern 2 of 6 in this row)
        values: G=1.6
    H  =E3/C3   <- as written in H3  (pattern 3 of 6 in this row)
        values: H=2
    I,L  =AVERAGE(G3:H3)   <- as written in I3  (pattern 4 of 6 in this row)
        values: I=1.8, L=9.45
    J  =B3/D3   <- as written in J3  (pattern 5 of 6 in this row)
        values: J=8.4
    K  =B3/C3   <- as written in K3  (pattern 6 of 6 in this row)
        values: K=10.5
[4] A="Bettinger et al. 2014, Bettinger et al. 2017"
    C:E  entered values: C=0.2, D=0.2, E=0.08
    G  =E4/D4   <- as written in G4  (pattern 1 of 3 in this row)
        values: G=0.4
    H  =E4/C4   <- as written in H4  (pattern 2 of 3 in this row)
        values: H=0.4
    I  =AVERAGE(G4:H4)   <- as written in I4  (pattern 3 of 3 in this row)
        values: I=0.4
    F  EMPTY (no value, no formula)
[5] A="http://documents.worldbank.org/curated/en/830831468147839247/pdf/WPS7020.pdf"
    F  entered values: F=0.1
[6] A="https://www.nber.org/papers/w22657.pdf"
    G:I  entered values: G=0.1, H=0.45, I=0.2
[7] A="From combining two observational papers (.pdfs above)"
    J  =G6/F5   <- as written in J7  (pattern 1 of 3 in this row)
        values: J=1
    K  =H6/F5   <- as written in K7  (pattern 2 of 3 in this row)
        values: K=4.5
    L  =I6/F5   <- as written in L7  (pattern 3 of 3 in this row)
        values: L=2
[8] A="Sabbates et al., 2018, p11"
    J  =1/0.6   <- as written in J8  (pattern 1 of 2 in this row)
        values: J=1.666666667
    K  entered values: K=6.9
    L  =AVERAGE(J8:K8)   <- as written in L8  (pattern 2 of 2 in this row)
        values: L=4.283333333
[10] A="References and links to sources"
[11] A="Psacharopoulos G and Patrinos HA, 2018. Returns to investment in education: a decennial review of the global literature. World Bank Group."
[12] A="Bettinger et al. 2014: http://conference.nber.org/confer/2014/EDf14/Bettinger_Kremer_Kugler_Medina_Posso_Saavedra.pdf"
[13] A="Bettinger et al. 2017: unpublished; cited by Founders Pledge and GiveWell on their reports on education"
[14] A="Sabates, R., Rose, P., Delprato, M., Alcott, B., 2018. Cost-effectiveness with equity: Raising learning for marginalised girls through Camfed’s programme in Tanzania. Policy Paper No. 18/2. REAL Centre, University of Cambridge."
```
