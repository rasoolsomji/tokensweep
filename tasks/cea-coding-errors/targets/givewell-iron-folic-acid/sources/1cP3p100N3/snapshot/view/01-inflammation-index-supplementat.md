# Inflammation index supplementat

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study name" | B="Country" | C="Age group reported in trial" | D="Closest GBD 2021 age group" | E="Year of trial" | F="Closest year in GBD estimates" | G="Closest year in WHO data" | H="Malaria prevalence rate (GBD)" | I="Proportion of population using safely managed drinking-water services (%) (WHO)" | J="Proportion of population using improved sanitation facilities (WHO)" [note] | K="Schistosomiasis prevalence rate (GBD)" | L="Inflammation index rating" [note] | M="Total possible score" [note] | N="Inflammation index rating, as % of total possible score" | O="Weight in meta-analysis"
[2] A="Berger et al. 1997" | B="Bolivia" | C="3.3–8.3 y old children" | D="5 to 9"
    E,M  entered values: E=1997, M=9
    F  =if(E2<1990,1990,E2)   <- as written in F2  (pattern 1 of 8 in this row)
        values: F=1997
    G  =if(E2<2000,2000,E2)   <- as written in G2  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D2,'GBD data'!$D$2:$D=B2,'GBD data'!$H$2:$H=F2)/100000   <- Google-only formula recovered from the export wrapper, as in H2; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.012587536
    I  ='WHO Water'!V508/100   <- as written in I2  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.7256838196
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A="Bolivia (Plurinational state of)",'WHO Sanitation'!$C$4:$C=G2), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A="Bolivia (Plurinational state of)",'WHO Sanitation'!$C$4:$C=G2), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A="Bolivia (Plurinational state of)",'WHO Sanitation'!$C$4:$C=G2))/100   <- Google-only formula recovered from the export wrapper, as in J2; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.5144396644
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D2,'GBD data'!$D$2:$D=B2,'GBD data'!$H$2:$H=F2)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K2; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H2<0.05, 0, AND(H2>=0.05,H2<0.15), 1, AND(H2>=0.15,H2<0.25), 2, H2>=0.25, 3) + average(IFS(I2>=0.9, 0, AND(I2>=0.76,I2<0.9), 1, AND(I2>=0.5,I2<0.76), 2, I2< 0.5, 3), IFS(J2>=0.9, 0, AND(J2>=0.76,J2<0.9), 1, AND(J2>=0.5,J2<0.76), 2, J2<0.5, 3))+ IFS(K2=0, 0, AND(K2>0,K2<0.1), 1, AND(K2>=0.1,K2<0.5), 2, K2>=0.5, 3))   <- as written in L2  (pattern 7 of 8 in this row)
        values: L=2
    N  =L2/M2   <- as written in N2  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.2222222222
    O  entered values: O=0.038  fmt 0.00%
[3] A="Berger et al. 2000" | B="Togo" | C="6–36-month-old children" | D="1 to 4"
    E,M  entered values: E=2000, M=9
    F  =if(E3<1990,1990,E3)   <- as written in F3  (pattern 1 of 8 in this row)
        values: F=2000
    G  =if(E3<2000,2000,E3)   <- as written in G3  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D3,'GBD data'!$D$2:$D=B3,'GBD data'!$H$2:$H=F3)/100000   <- Google-only formula recovered from the export wrapper, as in H3; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.43326423
    I  =filter('WHO Water'!$U$4:$U,'WHO Water'!$A$4:$A=B3,'WHO Water'!$C$4:$C=G3)/100   <- Google-only formula recovered from the export wrapper, as in I3; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.09960937284
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B3,'WHO Sanitation'!$C$4:$C=G3), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B3,'WHO Sanitation'!$C$4:$C=G3), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B3,'WHO Sanitation'!$C$4:$C=G3))/100   <- Google-only formula recovered from the export wrapper, as in J3; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.2774836652
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D3,'GBD data'!$D$2:$D=B3,'GBD data'!$H$2:$H=F3)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K3; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.0030292054
    L  =(IFS(H3<0.05, 0, AND(H3>=0.05,H3<0.15), 1, AND(H3>=0.15,H3<0.25), 2, H3>=0.25, 3) + average(IFS(I3>=0.9, 0, AND(I3>=0.76,I3<0.9), 1, AND(I3>=0.5,I3<0.76), 2, I3< 0.5, 3), IFS(J3>=0.9, 0, AND(J3>=0.76,J3<0.9), 1, AND(J3>=0.5,J3<0.76), 2, J3<0.5, 3))+ IFS(K3=0, 0, AND(K3>0,K3<0.1), 1, AND(K3>=0.1,K3<0.5), 2, K3>=0.5, 3))   <- as written in L3  (pattern 7 of 8 in this row)
        values: L=7
    N  =L3/M3   <- as written in N3  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.7777777778
    O  entered values: O=0.046  fmt 0.00%
[4] A="de Silva et al. 2003" | B="Sri Lanka" | C="5–10 year-old children" | D="5 to 9"
    E,M  entered values: E=2003, M=9
    F  =if(E4<1990,1990,E4)   <- as written in F4  (pattern 1 of 7 in this row)
        values: F=2003
    G  =if(E4<2000,2000,E4)   <- as written in G4  (pattern 2 of 7 in this row)
        values: G=2003
    H  entered values: H=0  fmt 0%
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B4,'WHO Water'!$C$4:$C=G4)/100   <- Google-only formula recovered from the export wrapper, as in I4; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.6167653538
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B4,'WHO Sanitation'!$C$4:$C=G4), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B4,'WHO Sanitation'!$C$4:$C=G4), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B4,'WHO Sanitation'!$C$4:$C=G4))/100   <- Google-only formula recovered from the export wrapper, as in J4; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.8982903345
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D4,'GBD data'!$D$2:$D=B4,'GBD data'!$H$2:$H=F4)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K4; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H4<0.05, 0, AND(H4>=0.05,H4<0.15), 1, AND(H4>=0.15,H4<0.25), 2, H4>=0.25, 3) + average(IFS(I4>=0.9, 0, AND(I4>=0.76,I4<0.9), 1, AND(I4>=0.5,I4<0.76), 2, I4< 0.5, 3), IFS(J4>=0.9, 0, AND(J4>=0.76,J4<0.9), 1, AND(J4>=0.5,J4<0.76), 2, J4<0.5, 3))+ IFS(K4=0, 0, AND(K4>0,K4<0.1), 1, AND(K4>=0.1,K4<0.5), 2, K4>=0.5, 3))   <- as written in L4  (pattern 6 of 7 in this row)
        values: L=1.5
    N  =L4/M4   <- as written in N4  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.1666666667
    O  entered values: O=0.045  fmt 0.00%
[5] A="Desai et al. 2003" | B="Kenya" | C="children aged 2–36 months" | D="Under 5"
    E,M  entered values: E=2003, M=9
    F  =if(E5<1990,1990,E5)   <- as written in F5  (pattern 1 of 8 in this row)
        values: F=2003
    G  =if(E5<2000,2000,E5)   <- as written in G5  (pattern 2 of 8 in this row)
        values: G=2003
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D5,'GBD data'!$D$2:$D=B5,'GBD data'!$H$2:$H=F5)/100000   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.14622156
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B5,'WHO Water'!$C$4:$C=G5)/100   <- Google-only formula recovered from the export wrapper, as in I5; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.2478990587
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B5,'WHO Sanitation'!$C$4:$C=G5), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B5,'WHO Sanitation'!$C$4:$C=G5), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B5,'WHO Sanitation'!$C$4:$C=G5))/100   <- Google-only formula recovered from the export wrapper, as in J5; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.4899650372
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D5,'GBD data'!$D$2:$D=B5,'GBD data'!$H$2:$H=F5)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K5; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.001348753
    L  =(IFS(H5<0.05, 0, AND(H5>=0.05,H5<0.15), 1, AND(H5>=0.15,H5<0.25), 2, H5>=0.25, 3) + average(IFS(I5>=0.9, 0, AND(I5>=0.76,I5<0.9), 1, AND(I5>=0.5,I5<0.76), 2, I5< 0.5, 3), IFS(J5>=0.9, 0, AND(J5>=0.76,J5<0.9), 1, AND(J5>=0.5,J5<0.76), 2, J5<0.5, 3))+ IFS(K5=0, 0, AND(K5>0,K5<0.1), 1, AND(K5>=0.1,K5<0.5), 2, K5>=0.5, 3))   <- as written in L5  (pattern 7 of 8 in this row)
        values: L=5
    N  =L5/M5   <- as written in N5  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.5555555556
    O  entered values: O=0.044  fmt 0.00%
[6] A="Gebresellasie 1996" | B="Ethiopia" | C="5-14 year-olds" | D="5 to 14"
    E,M  entered values: E=1996, M=9
    F  =if(E6<1990,1990,E6)   <- as written in F6  (pattern 1 of 8 in this row)
        values: F=1996
    G  =if(E6<2000,2000,E6)   <- as written in G6  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D6,'GBD data'!$D$2:$D=B6,'GBD data'!$H$2:$H=F6)/100000   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.01447495
    I  =filter('WHO Water'!$U$4:$U,'WHO Water'!$A$4:$A=B6,'WHO Water'!$C$4:$C=G6)/100   <- Google-only formula recovered from the export wrapper, as in I6; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.04975609066
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B6,'WHO Sanitation'!$C$4:$C=G6), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B6,'WHO Sanitation'!$C$4:$C=G6), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B6,'WHO Sanitation'!$C$4:$C=G6))/100   <- Google-only formula recovered from the export wrapper, as in J6; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.05032395979
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D6,'GBD data'!$D$2:$D=B6,'GBD data'!$H$2:$H=F6)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K6; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.21472403
    L  =(IFS(H6<0.05, 0, AND(H6>=0.05,H6<0.15), 1, AND(H6>=0.15,H6<0.25), 2, H6>=0.25, 3) + average(IFS(I6>=0.9, 0, AND(I6>=0.76,I6<0.9), 1, AND(I6>=0.5,I6<0.76), 2, I6< 0.5, 3), IFS(J6>=0.9, 0, AND(J6>=0.76,J6<0.9), 1, AND(J6>=0.5,J6<0.76), 2, J6<0.5, 3))+ IFS(K6=0, 0, AND(K6>0,K6<0.1), 1, AND(K6>=0.1,K6<0.5), 2, K6>=0.5, 3))   <- as written in L6  (pattern 7 of 8 in this row)
        values: L=5
    N  =L6/M6   <- as written in N6  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.5555555556
    O  entered values: O=0.05  fmt 0.00%
[7] A="Gopaldas and Kale 1985" [note] | B="India" | C="Not available" | D="N/A"
    E,M  entered values: E=1985, M=9
    F  =if(E7<1990,1990,E7)   <- as written in F7  (pattern 1 of 8 in this row)
        values: F=1990
    G  =if(E7<2000,2000,E7)   <- as written in G7  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C="Under 5",'GBD data'!$D$2:$D=B7,'GBD data'!$H$2:$H=F7)/100000   <- Google-only formula recovered from the export wrapper, as in H7; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.019215396
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B7,'WHO Water'!$C$4:$C=G7)/100   <- Google-only formula recovered from the export wrapper, as in I7; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.4000244074
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B7,'WHO Sanitation'!$C$4:$C=G7), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B7,'WHO Sanitation'!$C$4:$C=G7), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B7,'WHO Sanitation'!$C$4:$C=G7))/100   <- Google-only formula recovered from the export wrapper, as in J7; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.2016344535
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D7,'GBD data'!$D$2:$D=B7,'GBD data'!$H$2:$H=F7)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K7; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H7<0.05, 0, AND(H7>=0.05,H7<0.15), 1, AND(H7>=0.15,H7<0.25), 2, H7>=0.25, 3) + average(IFS(I7>=0.9, 0, AND(I7>=0.76,I7<0.9), 1, AND(I7>=0.5,I7<0.76), 2, I7< 0.5, 3), IFS(J7>=0.9, 0, AND(J7>=0.76,J7<0.9), 1, AND(J7>=0.5,J7<0.76), 2, J7<0.5, 3))+ IFS(K7=0, 0, AND(K7>0,K7<0.1), 1, AND(K7>=0.1,K7<0.5), 2, K7>=0.5, 3))   <- as written in L7  (pattern 7 of 8 in this row)
        values: L=3
    N  =L7/M7   <- as written in N7  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3333333333
    O  entered values: O=0.049  fmt 0.00%
[8] A="Hettiarachchi et al. 2008" | B="Sri Lanka" | C="12-16 year-olds" | D="10 to 14"
    E,M  entered values: E=2008, M=9
    F  =if(E8<1990,1990,E8)   <- as written in F8  (pattern 1 of 7 in this row)
        values: F=2008
    G  =if(E8<2000,2000,E8)   <- as written in G8  (pattern 2 of 7 in this row)
        values: G=2008
    H  entered values: H=0  fmt 0%
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B8,'WHO Water'!$C$4:$C=G8)/100   <- Google-only formula recovered from the export wrapper, as in I8; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.6598770354
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B8,'WHO Sanitation'!$C$4:$C=G8), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B8,'WHO Sanitation'!$C$4:$C=G8), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B8,'WHO Sanitation'!$C$4:$C=G8))/100   <- Google-only formula recovered from the export wrapper, as in J8; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.9242716529
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D8,'GBD data'!$D$2:$D=B8,'GBD data'!$H$2:$H=F8)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K8; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H8<0.05, 0, AND(H8>=0.05,H8<0.15), 1, AND(H8>=0.15,H8<0.25), 2, H8>=0.25, 3) + average(IFS(I8>=0.9, 0, AND(I8>=0.76,I8<0.9), 1, AND(I8>=0.5,I8<0.76), 2, I8< 0.5, 3), IFS(J8>=0.9, 0, AND(J8>=0.76,J8<0.9), 1, AND(J8>=0.5,J8<0.76), 2, J8<0.5, 3))+ IFS(K8=0, 0, AND(K8>0,K8<0.1), 1, AND(K8>=0.1,K8<0.5), 2, K8>=0.5, 3))   <- as written in L8  (pattern 6 of 7 in this row)
        values: L=1
    N  =L8/M8   <- as written in N8  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.1111111111
    O  entered values: O=0.046  fmt 0.00%
[9] A="Hieu et al. 2012" | B="Vietnam" | C="6-9 year-old children" | D="5 to 9"
    E,M  entered values: E=2012, M=9
    F  =if(E9<1990,1990,E9)   <- as written in F9  (pattern 1 of 8 in this row)
        values: F=2012
    G  =if(E9<2000,2000,E9)   <- as written in G9  (pattern 2 of 8 in this row)
        values: G=2012
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D9,'GBD data'!$D$2:$D=B9,'GBD data'!$H$2:$H=F9)/100000   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.0018243134
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A="Viet Nam",'WHO Water'!$C$4:$C=G9)/100   <- Google-only formula recovered from the export wrapper, as in I9; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.8895540117
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A="Viet Nam",'WHO Sanitation'!$C$4:$C=G9), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A="Viet Nam",'WHO Sanitation'!$C$4:$C=G9), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A="Viet Nam",'WHO Sanitation'!$C$4:$C=G9))/100   <- Google-only formula recovered from the export wrapper, as in J9; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.7894281308
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D9,'GBD data'!$D$2:$D=B9,'GBD data'!$H$2:$H=F9)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K9; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H9<0.05, 0, AND(H9>=0.05,H9<0.15), 1, AND(H9>=0.15,H9<0.25), 2, H9>=0.25, 3) + average(IFS(I9>=0.9, 0, AND(I9>=0.76,I9<0.9), 1, AND(I9>=0.5,I9<0.76), 2, I9< 0.5, 3), IFS(J9>=0.9, 0, AND(J9>=0.76,J9<0.9), 1, AND(J9>=0.5,J9<0.76), 2, J9<0.5, 3))+ IFS(K9=0, 0, AND(K9>0,K9<0.1), 1, AND(K9>=0.1,K9<0.5), 2, K9>=0.5, 3))   <- as written in L9  (pattern 7 of 8 in this row)
        values: L=1
    N  =L9/M9   <- as written in N9  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.1111111111
    O  entered values: O=0.019  fmt 0.00%
[10] A="Hop and Berger 2005" | B="Vietnam" | C="6-12 month-old children" | D="6-11 months"
    E,M  entered values: E=2005, M=9
    F  =if(E10<1990,1990,E10)   <- as written in F10  (pattern 1 of 8 in this row)
        values: F=2005
    G  =if(E10<2000,2000,E10)   <- as written in G10  (pattern 2 of 8 in this row)
        values: G=2005
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D10,'GBD data'!$D$2:$D=B10,'GBD data'!$H$2:$H=F10)/100000   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.0018594853
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A="Viet Nam",'WHO Water'!$C$4:$C=G10)/100   <- Google-only formula recovered from the export wrapper, as in I10; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.7478535858
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A="Viet Nam",'WHO Sanitation'!$C$4:$C=G10), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A="Viet Nam",'WHO Sanitation'!$C$4:$C=G10), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A="Viet Nam",'WHO Sanitation'!$C$4:$C=G10))/100   <- Google-only formula recovered from the export wrapper, as in J10; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.6529522406
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D10,'GBD data'!$D$2:$D=B10,'GBD data'!$H$2:$H=F10)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K10; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H10<0.05, 0, AND(H10>=0.05,H10<0.15), 1, AND(H10>=0.15,H10<0.25), 2, H10>=0.25, 3) + average(IFS(I10>=0.9, 0, AND(I10>=0.76,I10<0.9), 1, AND(I10>=0.5,I10<0.76), 2, I10< 0.5, 3), IFS(J10>=0.9, 0, AND(J10>=0.76,J10<0.9), 1, AND(J10>=0.5,J10<0.76), 2, J10<0.5, 3))+ IFS(K10=0, 0, AND(K10>0,K10<0.1), 1, AND(K10>=0.1,K10<0.5), 2, K10>=0.5, 3))   <- as written in L10  (pattern 7 of 8 in this row)
        values: L=2
    N  =L10/M10   <- as written in N10  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.2222222222
    O  entered values: O=0.037  fmt 0.00%
[11] A="Kashyap and Gopaldas 1987" | B="India" | C="8-15 year-olds" | D="5 to 14"
    E,M  entered values: E=1987, M=9
    F  =if(E11<1990,1990,E11)   <- as written in F11  (pattern 1 of 8 in this row)
        values: F=1990
    G  =if(E11<2000,2000,E11)   <- as written in G11  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D11,'GBD data'!$D$2:$D=B11,'GBD data'!$H$2:$H=F11)/100000   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.020062376
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B11,'WHO Water'!$C$4:$C=G11)/100   <- Google-only formula recovered from the export wrapper, as in I11; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.4000244074
    J  =filter('WHO Sanitation'!$X$4:$X,'WHO Sanitation'!$A$4:$A=B11,'WHO Sanitation'!$C$4:$C=G11)/100   <- Google-only formula recovered from the export wrapper, as in J11; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.06582622414
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D11,'GBD data'!$D$2:$D=B11,'GBD data'!$H$2:$H=F11)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K11; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H11<0.05, 0, AND(H11>=0.05,H11<0.15), 1, AND(H11>=0.15,H11<0.25), 2, H11>=0.25, 3) + average(IFS(I11>=0.9, 0, AND(I11>=0.76,I11<0.9), 1, AND(I11>=0.5,I11<0.76), 2, I11< 0.5, 3), IFS(J11>=0.9, 0, AND(J11>=0.76,J11<0.9), 1, AND(J11>=0.5,J11<0.76), 2, J11<0.5, 3))+ IFS(K11=0, 0, AND(K11>0,K11<0.1), 1, AND(K11>=0.1,K11<0.5), 2, K11>=0.5, 3))   <- as written in L11  (pattern 7 of 8 in this row)
        values: L=3
    N  =L11/M11   <- as written in N11  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3333333333
    O  entered values: O=0.043  fmt 0.00%
[12] A="Leenstra et al. 2009" | B="Kenya" | C="12-18 year-olds" | D="10 to 19"
    E,M  entered values: E=2009, M=9
    F  =if(E12<1990,1990,E12)   <- as written in F12  (pattern 1 of 8 in this row)
        values: F=2009
    G  =if(E12<2000,2000,E12)   <- as written in G12  (pattern 2 of 8 in this row)
        values: G=2009
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D12,'GBD data'!$D$2:$D=B12,'GBD data'!$H$2:$H=F12)/100000   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.046798874
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B12,'WHO Water'!$C$4:$C=G12)/100   <- Google-only formula recovered from the export wrapper, as in I12; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.2767666338
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B12,'WHO Sanitation'!$C$4:$C=G12), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B12,'WHO Sanitation'!$C$4:$C=G12), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B12,'WHO Sanitation'!$C$4:$C=G12))/100   <- Google-only formula recovered from the export wrapper, as in J12; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.5205660601
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D12,'GBD data'!$D$2:$D=B12,'GBD data'!$H$2:$H=F12)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K12; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.23561874
    L  =(IFS(H12<0.05, 0, AND(H12>=0.05,H12<0.15), 1, AND(H12>=0.15,H12<0.25), 2, H12>=0.25, 3) + average(IFS(I12>=0.9, 0, AND(I12>=0.76,I12<0.9), 1, AND(I12>=0.5,I12<0.76), 2, I12< 0.5, 3), IFS(J12>=0.9, 0, AND(J12>=0.76,J12<0.9), 1, AND(J12>=0.5,J12<0.76), 2, J12<0.5, 3))+ IFS(K12=0, 0, AND(K12>0,K12<0.1), 1, AND(K12>=0.1,K12<0.5), 2, K12>=0.5, 3))   <- as written in L12  (pattern 7 of 8 in this row)
        values: L=4.5
    N  =L12/M12   <- as written in N12  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.5
    O  entered values: O=0.049  fmt 0.00%
[13] A="Lind et al. 2003" | B="Indonesia" | C="6-12 month-old children" | D="6-11 months"
    E,M  entered values: E=2003, M=9
    F  =if(E13<1990,1990,E13)   <- as written in F13  (pattern 1 of 8 in this row)
        values: F=2003
    G  =if(E13<2000,2000,E13)   <- as written in G13  (pattern 2 of 8 in this row)
        values: G=2003
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D13,'GBD data'!$D$2:$D=B13,'GBD data'!$H$2:$H=F13)/100000   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.006557301
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B13,'WHO Water'!$C$4:$C=G13)/100   <- Google-only formula recovered from the export wrapper, as in I13; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.5989071944
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B13,'WHO Sanitation'!$C$4:$C=G13), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B13,'WHO Sanitation'!$C$4:$C=G13), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B13,'WHO Sanitation'!$C$4:$C=G13))/100   <- Google-only formula recovered from the export wrapper, as in J13; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.5936606252
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D13,'GBD data'!$D$2:$D=B13,'GBD data'!$H$2:$H=F13)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K13; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=4.560515e-09
    L  =(IFS(H13<0.05, 0, AND(H13>=0.05,H13<0.15), 1, AND(H13>=0.15,H13<0.25), 2, H13>=0.25, 3) + average(IFS(I13>=0.9, 0, AND(I13>=0.76,I13<0.9), 1, AND(I13>=0.5,I13<0.76), 2, I13< 0.5, 3), IFS(J13>=0.9, 0, AND(J13>=0.76,J13<0.9), 1, AND(J13>=0.5,J13<0.76), 2, J13<0.5, 3))+ IFS(K13=0, 0, AND(K13>0,K13<0.1), 1, AND(K13>=0.1,K13<0.5), 2, K13>=0.5, 3))   <- as written in L13  (pattern 7 of 8 in this row)
        values: L=3
    N  =L13/M13   <- as written in N13  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3333333333
    O  entered values: O=0.047  fmt 0.00%
[14] A="López de Romaña et al. 2005" | B="Peru" | C="6-12 month-old children" | D="6-11 months"
    E,M  entered values: E=2005, M=9
    F  =if(E14<1990,1990,E14)   <- as written in F14  (pattern 1 of 8 in this row)
        values: F=2005
    G  =if(E14<2000,2000,E14)   <- as written in G14  (pattern 2 of 8 in this row)
        values: G=2005
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D14,'GBD data'!$D$2:$D=B14,'GBD data'!$H$2:$H=F14)/100000   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.008226498
    I  =filter('WHO Water'!$U$4:$U,'WHO Water'!$A$4:$A=B14,'WHO Water'!$C$4:$C=G14)/100   <- Google-only formula recovered from the export wrapper, as in I14; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.4689492675
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B14,'WHO Sanitation'!$C$4:$C=G14), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B14,'WHO Sanitation'!$C$4:$C=G14), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B14,'WHO Sanitation'!$C$4:$C=G14))/100   <- Google-only formula recovered from the export wrapper, as in J14; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.7578719167
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D14,'GBD data'!$D$2:$D=B14,'GBD data'!$H$2:$H=F14)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K14; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H14<0.05, 0, AND(H14>=0.05,H14<0.15), 1, AND(H14>=0.15,H14<0.25), 2, H14>=0.25, 3) + average(IFS(I14>=0.9, 0, AND(I14>=0.76,I14<0.9), 1, AND(I14>=0.5,I14<0.76), 2, I14< 0.5, 3), IFS(J14>=0.9, 0, AND(J14>=0.76,J14<0.9), 1, AND(J14>=0.5,J14<0.76), 2, J14<0.5, 3))+ IFS(K14=0, 0, AND(K14>0,K14<0.1), 1, AND(K14>=0.1,K14<0.5), 2, K14>=0.5, 3))   <- as written in L14  (pattern 7 of 8 in this row)
        values: L=2.5
    N  =L14/M14   <- as written in N14  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.2777777778
    O  entered values: O=0.035  fmt 0.00%
[15] A="Mwanri et al. 2000" | B="Tanzania" | C="9-12 year-olds" | D="10 to 14"
    E,M  entered values: E=2000, M=9
    F  =if(E15<1990,1990,E15)   <- as written in F15  (pattern 1 of 7 in this row)
        values: F=2000
    G  =if(E15<2000,2000,E15)   <- as written in G15  (pattern 2 of 7 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D15,'GBD data'!$D$2:$D=B15,'GBD data'!$H$2:$H=F15)/100000   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: H=0.31740433
    I  entered values: I=0  fmt 0%
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A="United Republic of Tanzania",'WHO Sanitation'!$C$4:$C=G15), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A="United Republic of Tanzania",'WHO Sanitation'!$C$4:$C=G15), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A="United Republic of Tanzania",'WHO Sanitation'!$C$4:$C=G15))/100   <- Google-only formula recovered from the export wrapper, as in J15; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.07728555285
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D15,'GBD data'!$D$2:$D=B15,'GBD data'!$H$2:$H=F15)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K15; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: K=0.3772802
    L  =(IFS(H15<0.05, 0, AND(H15>=0.05,H15<0.15), 1, AND(H15>=0.15,H15<0.25), 2, H15>=0.25, 3) + average(IFS(I15>=0.9, 0, AND(I15>=0.76,I15<0.9), 1, AND(I15>=0.5,I15<0.76), 2, I15< 0.5, 3), IFS(J15>=0.9, 0, AND(J15>=0.76,J15<0.9), 1, AND(J15>=0.5,J15<0.76), 2, J15<0.5, 3))+ IFS(K15=0, 0, AND(K15>0,K15<0.1), 1, AND(K15>=0.1,K15<0.5), 2, K15>=0.5, 3))   <- as written in L15  (pattern 6 of 7 in this row)
        values: L=8
    N  =L15/M15   <- as written in N15  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.8888888889
    O  entered values: O=0.031  fmt 0.00%
[16] A="Paganini et al. 2017" | B="Kenya" | C="6.5–9.5 months" | D="6-11 months"
    E,M  entered values: E=2017, M=9
    F  =if(E16<1990,1990,E16)   <- as written in F16  (pattern 1 of 8 in this row)
        values: F=2017
    G  =if(E16<2000,2000,E16)   <- as written in G16  (pattern 2 of 8 in this row)
        values: G=2017
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D16,'GBD data'!$D$2:$D=B16,'GBD data'!$H$2:$H=F16)/100000   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.03843342
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B16,'WHO Water'!$C$4:$C=G16)/100   <- Google-only formula recovered from the export wrapper, as in I16; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.3162764588
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B16,'WHO Sanitation'!$C$4:$C=G16), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B16,'WHO Sanitation'!$C$4:$C=G16), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B16,'WHO Sanitation'!$C$4:$C=G16))/100   <- Google-only formula recovered from the export wrapper, as in J16; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.5642288161
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D16,'GBD data'!$D$2:$D=B16,'GBD data'!$H$2:$H=F16)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K16; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=9.642263e-06
    L  =(IFS(H16<0.05, 0, AND(H16>=0.05,H16<0.15), 1, AND(H16>=0.15,H16<0.25), 2, H16>=0.25, 3) + average(IFS(I16>=0.9, 0, AND(I16>=0.76,I16<0.9), 1, AND(I16>=0.5,I16<0.76), 2, I16< 0.5, 3), IFS(J16>=0.9, 0, AND(J16>=0.76,J16<0.9), 1, AND(J16>=0.5,J16<0.76), 2, J16<0.5, 3))+ IFS(K16=0, 0, AND(K16>0,K16<0.1), 1, AND(K16>=0.1,K16<0.5), 2, K16>=0.5, 3))   <- as written in L16  (pattern 7 of 8 in this row)
        values: L=3.5
    N  =L16/M16   <- as written in N16  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3888888889
    O  entered values: O=0.039  fmt 0.00%
[17] A="Palupi et al. 1997" | B="Indonesia" | C="Preschool-aged children" | D="1 to 4"
    E,M  entered values: E=1997, M=9
    F  =if(E17<1990,1990,E17)   <- as written in F17  (pattern 1 of 8 in this row)
        values: F=1997
    G  =if(E17<2000,2000,E17)   <- as written in G17  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D17,'GBD data'!$D$2:$D=B17,'GBD data'!$H$2:$H=F17)/100000   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.009793975
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B17,'WHO Water'!$C$4:$C=G17)/100   <- Google-only formula recovered from the export wrapper, as in I17; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.5803877334
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B17,'WHO Sanitation'!$C$4:$C=G17), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B17,'WHO Sanitation'!$C$4:$C=G17), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B17,'WHO Sanitation'!$C$4:$C=G17))/100   <- Google-only formula recovered from the export wrapper, as in J17; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.5268868673
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D17,'GBD data'!$D$2:$D=B17,'GBD data'!$H$2:$H=F17)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K17; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=2.1139316e-07
    L  =(IFS(H17<0.05, 0, AND(H17>=0.05,H17<0.15), 1, AND(H17>=0.15,H17<0.25), 2, H17>=0.25, 3) + average(IFS(I17>=0.9, 0, AND(I17>=0.76,I17<0.9), 1, AND(I17>=0.5,I17<0.76), 2, I17< 0.5, 3), IFS(J17>=0.9, 0, AND(J17>=0.76,J17<0.9), 1, AND(J17>=0.5,J17<0.76), 2, J17<0.5, 3))+ IFS(K17=0, 0, AND(K17>0,K17<0.1), 1, AND(K17>=0.1,K17<0.5), 2, K17>=0.5, 3))   <- as written in L17  (pattern 7 of 8 in this row)
        values: L=3
    N  =L17/M17   <- as written in N17  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3333333333
    O  entered values: O=0.032  fmt 0.00%
[18] A="Roschnik et al. 2004" | B="Philippines" | C="7-12 year-olds" | D="5 to 14"
    E,M  entered values: E=2004, M=9
    F  =if(E18<1990,1990,E18)   <- as written in F18  (pattern 1 of 8 in this row)
        values: F=2004
    G  =if(E18<2000,2000,E18)   <- as written in G18  (pattern 2 of 8 in this row)
        values: G=2004
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D18,'GBD data'!$D$2:$D=B18,'GBD data'!$H$2:$H=F18)/100000   <- Google-only formula recovered from the export wrapper, as in H18; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.001181983
    I  =filter('WHO Water'!$U$4:$U,'WHO Water'!$A$4:$A=B18,'WHO Water'!$C$4:$C=G18)/100   <- Google-only formula recovered from the export wrapper, as in I18; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.4264556247
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B18,'WHO Sanitation'!$C$4:$C=G18), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B18,'WHO Sanitation'!$C$4:$C=G18), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B18,'WHO Sanitation'!$C$4:$C=G18))/100   <- Google-only formula recovered from the export wrapper, as in J18; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.8399432689
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D18,'GBD data'!$D$2:$D=B18,'GBD data'!$H$2:$H=F18)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K18; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.005465916
    L  =(IFS(H18<0.05, 0, AND(H18>=0.05,H18<0.15), 1, AND(H18>=0.15,H18<0.25), 2, H18>=0.25, 3) + average(IFS(I18>=0.9, 0, AND(I18>=0.76,I18<0.9), 1, AND(I18>=0.5,I18<0.76), 2, I18< 0.5, 3), IFS(J18>=0.9, 0, AND(J18>=0.76,J18<0.9), 1, AND(J18>=0.5,J18<0.76), 2, J18<0.5, 3))+ IFS(K18=0, 0, AND(K18>0,K18<0.1), 1, AND(K18>=0.1,K18<0.5), 2, K18>=0.5, 3))   <- as written in L18  (pattern 7 of 8 in this row)
        values: L=3
    N  =L18/M18   <- as written in N18  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3333333333
    O  entered values: O=0.048  fmt 0.00%
[19] A="Seshadri and Gopaldas 1989" | B="India" | C="5-8 year-olds" | D="5 to 9"
    E,M  entered values: E=1989, M=9
    F  =if(E19<1990,1990,E19)   <- as written in F19  (pattern 1 of 8 in this row)
        values: F=1990
    G  =if(E19<2000,2000,E19)   <- as written in G19  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D19,'GBD data'!$D$2:$D=B19,'GBD data'!$H$2:$H=F19)/100000   <- Google-only formula recovered from the export wrapper, as in H19; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.020710625
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B19,'WHO Water'!$C$4:$C=G19)/100   <- Google-only formula recovered from the export wrapper, as in I19; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.4000244074
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B19,'WHO Sanitation'!$C$4:$C=G19), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B19,'WHO Sanitation'!$C$4:$C=G19), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B19,'WHO Sanitation'!$C$4:$C=G19))/100   <- Google-only formula recovered from the export wrapper, as in J19; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.2016344535
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D19,'GBD data'!$D$2:$D=B19,'GBD data'!$H$2:$H=F19)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K19; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H19<0.05, 0, AND(H19>=0.05,H19<0.15), 1, AND(H19>=0.15,H19<0.25), 2, H19>=0.25, 3) + average(IFS(I19>=0.9, 0, AND(I19>=0.76,I19<0.9), 1, AND(I19>=0.5,I19<0.76), 2, I19< 0.5, 3), IFS(J19>=0.9, 0, AND(J19>=0.76,J19<0.9), 1, AND(J19>=0.5,J19<0.76), 2, J19<0.5, 3))+ IFS(K19=0, 0, AND(K19>0,K19<0.1), 1, AND(K19>=0.1,K19<0.5), 2, K19>=0.5, 3))   <- as written in L19  (pattern 7 of 8 in this row)
        values: L=3
    N  =L19/M19   <- as written in N19  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3333333333
    O  entered values: O=0.04  fmt 0.00%
[20] A="Stoltzfus et al. 2004" | B="Tanzania" | C="6-71 month-olds" | D="Under 5"
    E,M  entered values: E=2004, M=9
    F  =if(E20<1990,1990,E20)   <- as written in F20  (pattern 1 of 8 in this row)
        values: F=2004
    G  =if(E20<2000,2000,E20)   <- as written in G20  (pattern 2 of 8 in this row)
        values: G=2004
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D20,'GBD data'!$D$2:$D=B20,'GBD data'!$H$2:$H=F20)/100000   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.22178423
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A="United Republic of Tanzania",'WHO Water'!$C$4:$C=G20)/100   <- Google-only formula recovered from the export wrapper, as in I20; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.01720732719
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A="United Republic of Tanzania",'WHO Sanitation'!$C$4:$C=G20), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A="United Republic of Tanzania",'WHO Sanitation'!$C$4:$C=G20), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A="United Republic of Tanzania",'WHO Sanitation'!$C$4:$C=G20))/100   <- Google-only formula recovered from the export wrapper, as in J20; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.1551152761
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D20,'GBD data'!$D$2:$D=B20,'GBD data'!$H$2:$H=F20)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K20; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.009025934
    L  =(IFS(H20<0.05, 0, AND(H20>=0.05,H20<0.15), 1, AND(H20>=0.15,H20<0.25), 2, H20>=0.25, 3) + average(IFS(I20>=0.9, 0, AND(I20>=0.76,I20<0.9), 1, AND(I20>=0.5,I20<0.76), 2, I20< 0.5, 3), IFS(J20>=0.9, 0, AND(J20>=0.76,J20<0.9), 1, AND(J20>=0.5,J20<0.76), 2, J20<0.5, 3))+ IFS(K20=0, 0, AND(K20>0,K20<0.1), 1, AND(K20>=0.1,K20<0.5), 2, K20>=0.5, 3))   <- as written in L20  (pattern 7 of 8 in this row)
        values: L=6
    N  =L20/M20   <- as written in N20  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.6666666667
    O  entered values: O=0.051  fmt 0.00%
[21] A="Teshome et al. 2017" | B="Kenya" | C="12-36 months" | D="1 to 4"
    E,M  entered values: E=2017, M=9
    F  =if(E21<1990,1990,E21)   <- as written in F21  (pattern 1 of 8 in this row)
        values: F=2017
    G  =if(E21<2000,2000,E21)   <- as written in G21  (pattern 2 of 8 in this row)
        values: G=2017
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D21,'GBD data'!$D$2:$D=B21,'GBD data'!$H$2:$H=F21)/100000   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.0445282
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B21,'WHO Water'!$C$4:$C=G21)/100   <- Google-only formula recovered from the export wrapper, as in I21; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.3162764588
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B21,'WHO Sanitation'!$C$4:$C=G21), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B21,'WHO Sanitation'!$C$4:$C=G21), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B21,'WHO Sanitation'!$C$4:$C=G21))/100   <- Google-only formula recovered from the export wrapper, as in J21; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.5642288161
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D21,'GBD data'!$D$2:$D=B21,'GBD data'!$H$2:$H=F21)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K21; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.001214239
    L  =(IFS(H21<0.05, 0, AND(H21>=0.05,H21<0.15), 1, AND(H21>=0.15,H21<0.25), 2, H21>=0.25, 3) + average(IFS(I21>=0.9, 0, AND(I21>=0.76,I21<0.9), 1, AND(I21>=0.5,I21<0.76), 2, I21< 0.5, 3), IFS(J21>=0.9, 0, AND(J21>=0.76,J21<0.9), 1, AND(J21>=0.5,J21<0.76), 2, J21<0.5, 3))+ IFS(K21=0, 0, AND(K21>0,K21<0.1), 1, AND(K21>=0.1,K21<0.5), 2, K21>=0.5, 3))   <- as written in L21  (pattern 7 of 8 in this row)
        values: L=3.5
    N  =L21/M21   <- as written in N21  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3888888889
    O  entered values: O=0.047  fmt 0.00%
[22] A="Untoro et al. 2005" | B="Indonesia" | C="6-12 months" | D="6-11 months"
    E,M  entered values: E=2005, M=9
    F  =if(E22<1990,1990,E22)   <- as written in F22  (pattern 1 of 8 in this row)
        values: F=2005
    G  =if(E22<2000,2000,E22)   <- as written in G22  (pattern 2 of 8 in this row)
        values: G=2005
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D22,'GBD data'!$D$2:$D=B22,'GBD data'!$H$2:$H=F22)/100000   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.0061097327
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B22,'WHO Water'!$C$4:$C=G22)/100   <- Google-only formula recovered from the export wrapper, as in I22; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.6088926366
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B22,'WHO Sanitation'!$C$4:$C=G22), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B22,'WHO Sanitation'!$C$4:$C=G22), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B22,'WHO Sanitation'!$C$4:$C=G22))/100   <- Google-only formula recovered from the export wrapper, as in J22; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.6368979441
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D22,'GBD data'!$D$2:$D=B22,'GBD data'!$H$2:$H=F22)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K22; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=4.583479e-09
    L  =(IFS(H22<0.05, 0, AND(H22>=0.05,H22<0.15), 1, AND(H22>=0.15,H22<0.25), 2, H22>=0.25, 3) + average(IFS(I22>=0.9, 0, AND(I22>=0.76,I22<0.9), 1, AND(I22>=0.5,I22<0.76), 2, I22< 0.5, 3), IFS(J22>=0.9, 0, AND(J22>=0.76,J22<0.9), 1, AND(J22>=0.5,J22<0.76), 2, J22<0.5, 3))+ IFS(K22=0, 0, AND(K22>0,K22<0.1), 1, AND(K22>=0.1,K22<0.5), 2, K22>=0.5, 3))   <- as written in L22  (pattern 7 of 8 in this row)
        values: L=3
    N  =L22/M22   <- as written in N22  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.3333333333
    O  entered values: O=0.038  fmt 0.00%
[23] A="Zavaleta, Respicio, and Garcia 2000" | B="Peru" | C="12-18 year-olds" | D="10 to 19"
    E,M  entered values: E=2000, M=9
    F  =if(E23<1990,1990,E23)   <- as written in F23  (pattern 1 of 8 in this row)
        values: F=2000
    G  =if(E23<2000,2000,E23)   <- as written in G23  (pattern 2 of 8 in this row)
        values: G=2000
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D23,'GBD data'!$D$2:$D=B23,'GBD data'!$H$2:$H=F23)/100000   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.0075660986
    I  =filter('WHO Water'!$U$4:$U,'WHO Water'!$A$4:$A=B23,'WHO Water'!$C$4:$C=G23)/100   <- Google-only formula recovered from the export wrapper, as in I23; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.449972141
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B23,'WHO Sanitation'!$C$4:$C=G23), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B23,'WHO Sanitation'!$C$4:$C=G23), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B23,'WHO Sanitation'!$C$4:$C=G23))/100   <- Google-only formula recovered from the export wrapper, as in J23; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.7113396575
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D23,'GBD data'!$D$2:$D=B23,'GBD data'!$H$2:$H=F23)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K23; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H23<0.05, 0, AND(H23>=0.05,H23<0.15), 1, AND(H23>=0.15,H23<0.25), 2, H23>=0.25, 3) + average(IFS(I23>=0.9, 0, AND(I23>=0.76,I23<0.9), 1, AND(I23>=0.5,I23<0.76), 2, I23< 0.5, 3), IFS(J23>=0.9, 0, AND(J23>=0.76,J23<0.9), 1, AND(J23>=0.5,J23<0.76), 2, J23<0.5, 3))+ IFS(K23=0, 0, AND(K23>0,K23<0.1), 1, AND(K23>=0.1,K23<0.5), 2, K23>=0.5, 3))   <- as written in L23  (pattern 7 of 8 in this row)
        values: L=2.5
    N  =L23/M23   <- as written in N23  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.2777777778
    O  entered values: O=0.034  fmt 0.00%
[24] A="Zhao et al. 2004" [note] | B="China" | C="Unclear" | D="N/A"
    E,M  entered values: E=2004, M=9
    F  =if(E24<1990,1990,E24)   <- as written in F24  (pattern 1 of 7 in this row)
        values: F=2004
    G  =if(E24<2000,2000,E24)   <- as written in G24  (pattern 2 of 7 in this row)
        values: G=2004
    H  entered values: H=0  fmt 0%
    I  =filter('WHO Water'!$V$4:$V,'WHO Water'!$A$4:$A=B24,'WHO Water'!$C$4:$C=G24)/100   <- Google-only formula recovered from the export wrapper, as in I24; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: I=0.7343240511
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B24,'WHO Sanitation'!$C$4:$C=G24), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B24,'WHO Sanitation'!$C$4:$C=G24), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B24,'WHO Sanitation'!$C$4:$C=G24))/100   <- Google-only formula recovered from the export wrapper, as in J24; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.6765222101
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D24,'GBD data'!$D$2:$D=B24,'GBD data'!$H$2:$H=F24)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K24; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: K=0
    L  =(IFS(H24<0.05, 0, AND(H24>=0.05,H24<0.15), 1, AND(H24>=0.15,H24<0.25), 2, H24>=0.25, 3) + average(IFS(I24>=0.9, 0, AND(I24>=0.76,I24<0.9), 1, AND(I24>=0.5,I24<0.76), 2, I24< 0.5, 3), IFS(J24>=0.9, 0, AND(J24>=0.76,J24<0.9), 1, AND(J24>=0.5,J24<0.76), 2, J24<0.5, 3))+ IFS(K24=0, 0, AND(K24>0,K24<0.1), 1, AND(K24>=0.1,K24<0.5), 2, K24>=0.5, 3))   <- as written in L24  (pattern 6 of 7 in this row)
        values: L=2
    N  =L24/M24   <- as written in N24  (pattern 7 of 7 in this row)  fmt 0%
        values: N=0.2222222222
    O  entered values: O=0.04  fmt 0.00%
[25] A="Zlotkin et al. 2013" | B="Ghana" | C="6-35 months" | D="1 to 4"
    E,M  entered values: E=2013, M=9
    F  =if(E25<1990,1990,E25)   <- as written in F25  (pattern 1 of 8 in this row)
        values: F=2013
    G  =if(E25<2000,2000,E25)   <- as written in G25  (pattern 2 of 8 in this row)
        values: G=2013
    H  =filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Malaria",'GBD data'!$C$2:$C=D25,'GBD data'!$D$2:$D=B25,'GBD data'!$H$2:$H=F25)/100000   <- Google-only formula recovered from the export wrapper, as in H25; the stored result is all the export keeps  (pattern 3 of 8 in this row)  fmt 0%
        values: H=0.34048733
    I  =filter('WHO Water'!$U$4:$U,'WHO Water'!$A$4:$A=B25,'WHO Water'!$C$4:$C=G25)/100   <- Google-only formula recovered from the export wrapper, as in I25; the stored result is all the export keeps  (pattern 4 of 8 in this row)  fmt 0%
        values: I=0.2992900722
    J  =sum(filter('WHO Sanitation'!$AC$4:$AC,'WHO Sanitation'!$A$4:$A=B25,'WHO Sanitation'!$C$4:$C=G25), filter('WHO Sanitation'!$AD$4:$AD,'WHO Sanitation'!$A$4:$A=B25,'WHO Sanitation'!$C$4:$C=G25), filter('WHO Sanitation'!$AE$4:$AE,'WHO Sanitation'!$A$4:$A=B25,'WHO Sanitation'!$C$4:$C=G25))/100   <- Google-only formula recovered from the export wrapper, as in J25; the stored result is all the export keeps  (pattern 5 of 8 in this row)  fmt 0%
        values: J=0.6669977974
    K  =iferror(filter('GBD data'!$I$2:$I,'GBD data'!$A$2:$A="Schistosomiasis",'GBD data'!$C$2:$C=D25,'GBD data'!$D$2:$D=B25,'GBD data'!$H$2:$H=F25)/100000,0)   <- Google-only formula recovered from the export wrapper, as in K25; the stored result is all the export keeps  (pattern 6 of 8 in this row)  fmt 0%
        values: K=0.0073824446
    L  =(IFS(H25<0.05, 0, AND(H25>=0.05,H25<0.15), 1, AND(H25>=0.15,H25<0.25), 2, H25>=0.25, 3) + average(IFS(I25>=0.9, 0, AND(I25>=0.76,I25<0.9), 1, AND(I25>=0.5,I25<0.76), 2, I25< 0.5, 3), IFS(J25>=0.9, 0, AND(J25>=0.76,J25<0.9), 1, AND(J25>=0.5,J25<0.76), 2, J25<0.5, 3))+ IFS(K25=0, 0, AND(K25>0,K25<0.1), 1, AND(K25>=0.1,K25<0.5), 2, K25>=0.5, 3))   <- as written in L25  (pattern 7 of 8 in this row)
        values: L=6.5
    N  =L25/M25   <- as written in N25  (pattern 8 of 8 in this row)  fmt 0%
        values: N=0.7222222222
    O  entered values: O=0.052  fmt 0.00%
[26] A="Weighted average"
    N  =AVERAGE.WEIGHTED(N2:N25,O2:O25)   <- Google-only formula recovered from the export wrapper, as in N26; the stored result is all the export keeps  fmt 0%
        values: N=0.4035
[28] I="No data on "Proportion of population using safely managed drinking-water services (%)." Using "Proportion of population using improved water supplies accessible on premises" as proxy indicator."
```
