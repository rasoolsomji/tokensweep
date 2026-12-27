# Inflammation index fortificatio

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | C="Age group" | D="Study name" | E="Year" | F="Year (GBD)" | G="Malaria prevalence rate" | H="Proportion of population using improved drinking water sources" | I="Proportion of population using improved sanitation facilities" | J="Schistosomiasis prevalence rate" | K="Inflammation index rating" [note] | L="Total possible score" [note] | M="Inflammation index rating, as % of total possible score" | N="Weight in meta-analysis" | O="Notes"
[2] A="Trials included in GiveWell's meta-analysis of wheat flour iron fortification programs"
[3] A="Brazil" | C="1 to 4" | D="Barbosa et al. 2012"
    E,L  entered values: E=2007, L=9
    G  =filter('GBD data additional'!H:H,'GBD data additional'!D:D=A3,'GBD data additional'!C:C=C3,'GBD data additional'!G:G=E3,'GBD data additional'!A:A="Malaria")/100000   <- Google-only formula recovered from the export wrapper, as in G3; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: G=0.0033129712
    H  =filter('WHO drinking water'!F:F,'WHO drinking water'!C:C=A3,'WHO drinking water'!E:E=E3)/100   <- Google-only formula recovered from the export wrapper, as in H3; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.78
    I  =filter('WHO sanitation additional'!F:F,'WHO sanitation additional'!C:C=A3,'WHO sanitation additional'!E:E=E3)/100   <- Google-only formula recovered from the export wrapper, as in I3; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.39
    J  =filter('GBD data additional'!H:H,'GBD data additional'!D:D=A3,'GBD data additional'!C:C=C3,'GBD data additional'!G:G=E3,'GBD data additional'!A:A="Schistosomiasis")/100000   <- Google-only formula recovered from the export wrapper, as in J3; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0.00%
        values: J=0.00010626914
    K  =(IFS(G3<0.05, 0, AND(G3>=0.05,G3<0.15), 1, AND(G3>=0.15,G3<0.25), 2, G3>=0.25, 3) + average(IFS(H3>=0.9, 0, AND(H3>=0.76,H3<0.9), 1, AND(H3>=0.5,H3<0.76), 2, H3< 0.5, 3), IFS(I3>=0.9, 0, AND(I3>=0.76,I3<0.9), 1, AND(I3>=0.5,I3<0.76), 2, I3<0.5, 3))+ IFS(J3=0, 0, AND(J3>0,J3<0.1), 1, AND(J3>=0.1,J3<0.5), 2, J3>=0.5, 3))   <- as written in K3  (pattern 5 of 7 in this row)
        values: K=3
    M  =K3/L3   <- as written in M3  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.3333333333
    N  =1.857253/100   <- as written in N3  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.01857253
    F  EMPTY (no value, no formula)
[4] A="India" | C="5 to 14" | D="Muthayya et al. 2012"
    E,L  entered values: E=2007, L=9
    G  =filter('GBD data additional'!H:H,'GBD data additional'!D:D=A4,'GBD data additional'!C:C=C4,'GBD data additional'!G:G=E4,'GBD data additional'!A:A="Malaria")/100000   <- Google-only formula recovered from the export wrapper, as in G4; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: G=0.01212673
    H  =I4   <- as written in H4  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.19
    I  =filter('WHO sanitation additional'!F:F,'WHO sanitation additional'!C:C=A4,'WHO sanitation additional'!E:E=E4)/100   <- Google-only formula recovered from the export wrapper, as in I4; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.19
    J  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A4,'GBD data additional'!C:C=C4,'GBD data additional'!G:G=E4,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in J4; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0.00%
        values: J=0
    K  =(IFS(G4<0.05, 0, AND(G4>=0.05,G4<0.15), 1, AND(G4>=0.15,G4<0.25), 2, G4>=0.25, 3) + average(IFS(H4>=0.9, 0, AND(H4>=0.76,H4<0.9), 1, AND(H4>=0.5,H4<0.76), 2, H4< 0.5, 3), IFS(I4>=0.9, 0, AND(I4>=0.76,I4<0.9), 1, AND(I4>=0.5,I4<0.76), 2, I4<0.5, 3))+ IFS(J4=0, 0, AND(J4>0,J4<0.1), 1, AND(J4>=0.1,J4<0.5), 2, J4>=0.5, 3))   <- as written in K4  (pattern 5 of 7 in this row)
        values: K=3
    M  =K4/L4   <- as written in M4  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.3333333333
    N  =13.224991/100   <- as written in N4  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.13224991
    F  EMPTY (no value, no formula)
[5] A="Philippines" | C="5 to 14" | D="Cabalda et al. 2009"
    E,L  entered values: E=2003, L=9
    G  =filter('GBD data additional'!H:H,'GBD data additional'!D:D=A5,'GBD data additional'!C:C=C5,'GBD data additional'!G:G=E5,'GBD data additional'!A:A="Malaria")/100000   <- Google-only formula recovered from the export wrapper, as in G5; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: G=0.0012810933
    H  =filter('WHO drinking water'!F:F,'WHO drinking water'!C:C=A5,'WHO drinking water'!E:E=E5)/100   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.43
    I  =filter('WHO sanitation additional'!F:F,'WHO sanitation additional'!C:C=A5,'WHO sanitation additional'!E:E=E5)/100   <- Google-only formula recovered from the export wrapper, as in I5; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.47
    J  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A5,'GBD data additional'!C:C=C5,'GBD data additional'!G:G=E5,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in J5; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0.00%
        values: J=0.005466077
    K  =(IFS(G5<0.05, 0, AND(G5>=0.05,G5<0.15), 1, AND(G5>=0.15,G5<0.25), 2, G5>=0.25, 3) + average(IFS(H5>=0.9, 0, AND(H5>=0.76,H5<0.9), 1, AND(H5>=0.5,H5<0.76), 2, H5< 0.5, 3), IFS(I5>=0.9, 0, AND(I5>=0.76,I5<0.9), 1, AND(I5>=0.5,I5<0.76), 2, I5<0.5, 3))+ IFS(J5=0, 0, AND(J5>0,J5<0.1), 1, AND(J5>=0.1,J5<0.5), 2, J5>=0.5, 3))   <- as written in K5  (pattern 5 of 7 in this row)
        values: K=4
    M  =K5/L5   <- as written in M5  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.4444444444
    N  =13.618581/100   <- as written in N5  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.13618581
    F  EMPTY (no value, no formula)
[6] A="Pakistan" | C="10 to 19" | D="Dad et al. 2017"
    E,L  entered values: E=2017, L=9
    G  =filter('GBD data additional'!H:H,'GBD data additional'!D:D=A6,'GBD data additional'!C:C=C6,'GBD data additional'!G:G=E6,'GBD data additional'!A:A="Malaria")/100000   <- Google-only formula recovered from the export wrapper, as in G6; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: G=0.0086245295
    H  =filter('WHO drinking water'!F:F,'WHO drinking water'!C:C=A6,'WHO drinking water'!E:E=E6)/100   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.45
    I  =H6   <- as written in I6  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.45
    J  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A6,'GBD data additional'!C:C=C6,'GBD data additional'!G:G=E6,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in J6; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0.00%
        values: J=0
    K  =(IFS(G6<0.05, 0, AND(G6>=0.05,G6<0.15), 1, AND(G6>=0.15,G6<0.25), 2, G6>=0.25, 3) + average(IFS(H6>=0.9, 0, AND(H6>=0.76,H6<0.9), 1, AND(H6>=0.5,H6<0.76), 2, H6< 0.5, 3), IFS(I6>=0.9, 0, AND(I6>=0.76,I6<0.9), 1, AND(I6>=0.5,I6<0.76), 2, I6<0.5, 3))+ IFS(J6=0, 0, AND(J6>0,J6<0.1), 1, AND(J6>=0.1,J6<0.5), 2, J6>=0.5, 3))   <- as written in K6  (pattern 5 of 7 in this row)
        values: K=3
    M  =K6/L6   <- as written in M6  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.3333333333
    N  =17.070806/100   <- as written in N6  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.17070806
    F  EMPTY (no value, no formula)
[7] A="Sri Lanka" | C="All Ages" | D="Nestel et al. 2004"
    E,L  entered values: E=1998, L=9
    G  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A7,'GBD data additional'!C:C=C7,'GBD data additional'!G:G=E7,'GBD data additional'!A:A="Malaria")/100000,0)   <- Google-only formula recovered from the export wrapper, as in G7; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: G=0
    H  =filter('WHO drinking water'!F:F,'WHO drinking water'!C:C=A7,'WHO drinking water'!E:E=2000)/100   <- Google-only formula recovered from the export wrapper, as in H7; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.45
    I  =H7   <- as written in I7  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.45
    J  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A7,'GBD data additional'!C:C=C7,'GBD data additional'!G:G=E7,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in J7; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0.00%
        values: J=0
    K  =(IFS(G7<0.05, 0, AND(G7>=0.05,G7<0.15), 1, AND(G7>=0.15,G7<0.25), 2, G7>=0.25, 3) + average(IFS(H7>=0.9, 0, AND(H7>=0.76,H7<0.9), 1, AND(H7>=0.5,H7<0.76), 2, H7< 0.5, 3), IFS(I7>=0.9, 0, AND(I7>=0.76,I7<0.9), 1, AND(I7>=0.5,I7<0.76), 2, I7<0.5, 3))+ IFS(J7=0, 0, AND(J7>0,J7<0.1), 1, AND(J7>=0.1,J7<0.5), 2, J7>=0.5, 3))   <- as written in K7  (pattern 5 of 7 in this row)
        values: K=3
    M  =K7/L7   <- as written in M7  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.3333333333
    N  =23.427259/100   <- as written in N7  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.23427259
    F  EMPTY (no value, no formula)
[8] A="Bangladesh" | C="5 to 14" | D="Rahman et al. 2015"
    E,L  entered values: E=2002, L=9
    G  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A8,'GBD data additional'!C:C=C8,'GBD data additional'!G:G=E8,'GBD data additional'!A:A="Malaria")/100000,0)   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: G=0.009857715
    H  =filter('WHO drinking water'!F:F,'WHO drinking water'!C:C=A8,'WHO drinking water'!E:E=E8)/100   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.55
    I  =filter('WHO sanitation additional'!F:F,'WHO sanitation additional'!C:C=A8,'WHO sanitation additional'!E:E=E8)/100   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.12
    J  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A8,'GBD data additional'!C:C=C8,'GBD data additional'!G:G=E8,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in J8; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0.00%
        values: J=0
    K  =(IFS(G8<0.05, 0, AND(G8>=0.05,G8<0.15), 1, AND(G8>=0.15,G8<0.25), 2, G8>=0.25, 3) + average(IFS(H8>=0.9, 0, AND(H8>=0.76,H8<0.9), 1, AND(H8>=0.5,H8<0.76), 2, H8< 0.5, 3), IFS(I8>=0.9, 0, AND(I8>=0.76,I8<0.9), 1, AND(I8>=0.5,I8<0.76), 2, I8<0.5, 3))+ IFS(J8=0, 0, AND(J8>0,J8<0.1), 1, AND(J8>=0.1,J8<0.5), 2, J8>=0.5, 3))   <- as written in K8  (pattern 5 of 7 in this row)
        values: K=2.5
    M  =K8/L8   <- as written in M8  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.2777777778
    N  =11.679766/100   <- as written in N8  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.11679766
    F  EMPTY (no value, no formula)
[9] A="Cameroon" | C="1 to 4" | D="Tetanye et al. 2020"
    E,L  entered values: E=2017, L=9
    G  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A9,'GBD data additional'!C:C=C9,'GBD data additional'!G:G=E9,'GBD data additional'!A:A="Malaria")/100000,0)   <- Google-only formula recovered from the export wrapper, as in G9; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt 0.00%
        values: G=0.20333646
    H  =filter('WHO drinking water'!F:F,'WHO drinking water'!C:C="Nigeria",'WHO drinking water'!E:E=E9)/100   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.26
    I  =filter('WHO sanitation additional'!F:F,'WHO sanitation additional'!C:C="Nigeria",'WHO sanitation additional'!E:E=E9)/100   <- Google-only formula recovered from the export wrapper, as in I9; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.29
    J  =iferror(filter('GBD data additional'!H:H,'GBD data additional'!D:D=A9,'GBD data additional'!C:C=C9,'GBD data additional'!G:G=E9,'GBD data additional'!A:A="Schistosomiasis")/100000,0)   <- Google-only formula recovered from the export wrapper, as in J9; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0.00%
        values: J=0.002411029
    K  =(IFS(G9<0.05, 0, AND(G9>=0.05,G9<0.15), 1, AND(G9>=0.15,G9<0.25), 2, G9>=0.25, 3) + average(IFS(H9>=0.9, 0, AND(H9>=0.76,H9<0.9), 1, AND(H9>=0.5,H9<0.76), 2, H9< 0.5, 3), IFS(I9>=0.9, 0, AND(I9>=0.76,I9<0.9), 1, AND(I9>=0.5,I9<0.76), 2, I9<0.5, 3))+ IFS(J9=0, 0, AND(J9>0,J9<0.1), 1, AND(J9>=0.1,J9<0.5), 2, J9>=0.5, 3))   <- as written in K9  (pattern 5 of 7 in this row)
        values: K=6
    M  =K9/L9   <- as written in M9  (pattern 6 of 7 in this row)  fmt 0%
        values: M=0.6666666667
    N  =19.121342/100   <- as written in N9  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.19121342
    F  EMPTY (no value, no formula)
[10] A="Weighted average"
    M  =AVERAGE.WEIGHTED(M3:M9,N3:N9)   <- Google-only formula recovered from the export wrapper, as in M10; the stored result is all the export keeps  fmt 0%
        values: M=0.4057141392
```
