# Inflammation index program cont

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Age group" | C="Year" | D="Malaria prevalence rate" | E="Proportion of population using safely managed drinking-water services (%)" | F="Proportion of population using improved sanitation facilities" | G="Schistosomiasis prevalence rate" | H="HIV prevalence in adults" | I="Obesity prevalence in adults" | J="Inflammation index rating" [note] | K="Total possible score" [note] | L="Inflammation index rating, as % of total possible score"
[2] A="India" | B="Under 20" | H:I="N/A"
    C,K  entered values: C=2021, K=9
    D  =filter('GBD data additional'!H:H,'GBD data additional'!D:D=A2,'GBD data additional'!C:C=B2,'GBD data additional'!G:G=C2,'GBD data additional'!A:A="Malaria")/100000   <- Google-only formula recovered from the export wrapper, as in D2; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.0037022422
    E:F  entered values: E=0.62, F=0.52  fmt 0%
    G  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A2,'GBD data additional'!C:C=B2,'GBD data additional'!G:G=C2,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in G2; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    J  =(IFS(D2<0.05, 0, AND(D2>=0.05,D2<0.15), 1, AND(D2>=0.15,D2<0.25), 2, D2>=0.25, 3) + average(IFS(E2>=0.9, 0, AND(E2>=0.76,E2<0.9), 1, AND(E2>=0.5,E2<0.76), 2, E2< 0.5, 3), IFS(F2>=0.9, 0, AND(F2>=0.76,F2<0.9), 1, AND(F2>=0.5,F2<0.76), 2, F2<0.5, 3))+ IFS(G2=0, 0, AND(G2>0,G2<0.1), 1, AND(G2>=0.1,G2<0.5), 2, G2>=0.5, 3))   <- as written in J2  (pattern 3 of 4 in this row)
        values: J=2
    L  =J2/K2   <- as written in L2  (pattern 4 of 4 in this row)  fmt 0%
        values: L=0.2222222222
[3] A="India" | B="20 and above"
    C,K  entered values: C=2021, K=15
    D  =filter('GBD data additional'!H:H,'GBD data additional'!D:D=A3,'GBD data additional'!C:C=B3,'GBD data additional'!G:G=C3,'GBD data additional'!A:A="Malaria")/100000   <- Google-only formula recovered from the export wrapper, as in D3; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt 0.00%
        values: D=0.0025543678
    E:F  entered values: E=0.62, F=0.52  fmt 0%
    G  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A3,'GBD data additional'!C:C=B3,'GBD data additional'!G:G=C3,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in G3; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=0
    H  =filter('GBD data additional'!H2:H998,'GBD data additional'!A2:A998="HIV/AIDS", 'GBD data additional'!C2:C998=B3,'GBD data additional'!D2:D998=A3,'GBD data additional'!E2:E998="Prevalence",'GBD data additional'!F2:F998="Rate (per 100,000)",'GBD data additional'!G2:G998=C3)/100000   <- Google-only formula recovered from the export wrapper, as in H3; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=0.002008559
    I  =filter('WHO obesity'!X2:X998,'WHO obesity'!H2:H998=A3,'WHO obesity'!J2:J998=C3,'WHO obesity'!M2:M998="Both sexes",'WHO obesity'!P2:P998="18+ years")/100   <- Google-only formula recovered from the export wrapper, as in I3; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=0.0682
    J  =(IFS(D3<0.05, 0, AND(D3>=0.05,D3<0.15), 1, AND(D3>=0.15,D3<0.25), 2, D3>=0.25, 3) + average(IFS(E3>=0.9, 0, AND(E3>=0.76,E3<0.9), 1, AND(E3>=0.5,E3<0.76), 2, E3< 0.5, 3), IFS(F3>=0.9, 0, AND(F3>=0.76,F3<0.9), 1, AND(F3>=0.5,F3<0.76), 2, F3<0.5, 3))+ IFS(G3=0, 0, AND(G3>0,G3<0.1), 1, AND(G3>=0.1,G3<0.5), 2, G3>=0.5, 3))+ IFS(H3<0.01, 0, AND(H3>=0.01,H3<0.1), 1, AND(H3>=0.1,H3<0.2), 2, H3>=0.2, 3)+ IFS(I3<0.2, 0, AND(I3>=0.2,I3<0.35), 1, AND(I3>=0.35,I3<0.5), 2, I3>=0.5, 3)   <- as written in J3  (pattern 5 of 6 in this row)
        values: J=2
    L  =J3/K3   <- as written in L3  (pattern 6 of 6 in this row)  fmt 0%
        values: L=0.1333333333
[4] A="India" | B="All ages"
    L  =L2*'GBD 2023 India population estim'!G6+L3*'GBD 2023 India population estim'!G7   <- as written in L4  fmt 0%
        values: L=0.1639128794
```
