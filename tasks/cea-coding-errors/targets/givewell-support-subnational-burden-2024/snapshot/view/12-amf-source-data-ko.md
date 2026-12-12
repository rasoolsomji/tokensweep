# AMF Source Data - KO

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Zones sanitaires (adm2)" | B="Provinces (adm1)" | C="Population 2024" | D="Prevalence 2018 (GBD estimates) modelisée par MAP" | E="Incidence ajustée pour les tests et le rapportage (/1,000)" | F="Taux de mortalité liée au paludisme (/100,000)" | G="AMF score* = PREV*INC*MORT" | H="Risque de transmission (composite incidence, prévalence, mortalité)" | I="Priorité" | J="Rank in DRC"
[2] A="ke Miabi Zone de Santé" | B="Kasaï-Oriental" | H="1) Élevé 1" | I="Priorité 1a"
    C  entered values: C=207027  fmt #,##0
    D  entered values: D=0.3270547122  fmt 0%
    E:F  entered values: E=520, F=26.90471963  fmt 0
    G  =E2*D2*F2   <- as written in G2  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=4575.643973
    J  =RANK(G2,$H$5:$H$523)   <- as written in J2  (pattern 2 of 2 in this row)
        values: J=#N/A
[3] A="ke Kasansa Zone de Santé" | B="Kasaï-Oriental" | H="1) Élevé 1" | I="Priorité 1a"
    C  entered values: C=266100  fmt #,##0
    D  entered values: D=0.4057856327  fmt 0%
    E:F  entered values: E=298, F=28.99604265  fmt 0
    G  =E3*D3*F3   <- as written in G3  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=3506.320899
    J  =RANK(G3,$H$5:$H$523)   <- as written in J3  (pattern 2 of 2 in this row)
        values: J=#N/A
[4] A="ke Bibanga Zone de Santé" | B="Kasaï-Oriental" | H="1) Élevé 1" | I="Priorité 1a"
    C  entered values: C=210396  fmt #,##0
    D  entered values: D=0.3278251595  fmt 0%
    E:F  entered values: E=306.5, F=18.18462352  fmt 0
    G  =E4*D4*F4   <- as written in G4  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1827.162083
    J  =RANK(G4,$H$5:$H$523)   <- as written in J4  (pattern 2 of 2 in this row)
        values: J=#N/A
[5] A="ke Kabeya Kamwanga Zone de Santé" | B="Kasaï-Oriental" | H="1) Élevé 1" | I="Priorité 1a"
    C  entered values: C=274680  fmt #,##0
    D  entered values: D=0.3126425049  fmt 0%
    E:F  entered values: E=253, F=18.57684481  fmt 0
    G  =E5*D5*F5   <- as written in G5  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1469.401557
    J  =RANK(G5,$H$5:$H$523)   <- as written in J5  (pattern 2 of 2 in this row)
        values: J=#N/A
[6] A="ke Cilundu Zone de Santé" | B="Kasaï-Oriental" | H="1) Élevé 1" | I="Priorité 1a"
    C  entered values: C=246885  fmt #,##0
    D  entered values: D=0.3836346762  fmt 0%
    E:F  entered values: E=273.2, F=12.11837564  fmt 0
    G  =E6*D6*F6   <- as written in G6  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1270.114754
    J  =RANK(G6,$H$5:$H$523)   <- as written in J6  (pattern 2 of 2 in this row)
        values: J=#N/A
[7] A="ke Mukumbi Zone de Santé" | B="Kasaï-Oriental" | H="2) Élevé 2" | I="Priorité 1b"
    C  entered values: C=198583  fmt #,##0
    D  entered values: D=0.2786795999  fmt 0%
    E:F  entered values: E=105.6, F=29.1082599  fmt 0
    G  =E7*D7*F7   <- as written in G7  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=856.6143403
    J  =RANK(G7,$H$5:$H$523)   <- as written in J7  (pattern 2 of 2 in this row)
        values: J=#N/A
[8] A="ke Tshilenge Zone de Santé" | B="Kasaï-Oriental" | H="3) Élevé 3" | I="Priorité 3a"
    C  entered values: C=386176  fmt #,##0
    D  entered values: D=0.310620364  fmt 0%
    E:F  entered values: E=215.1, F=4.774323687  fmt 0
    G  =E8*D8*F8   <- as written in G8  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=318.9937649
    J  =RANK(G8,$H$5:$H$523)   <- as written in J8  (pattern 2 of 2 in this row)
        values: J=#N/A
[9] A="ke Tshishimbi Zone de Santé" | B="Kasaï-Oriental" | H="3) Élevé 3" | I="Priorité 3a"
    C  entered values: C=259902  fmt #,##0
    D  entered values: D=0.3045098747  fmt 0%
    E:F  entered values: E=247.7, F=2.316605894  fmt 0
    G  =E9*D9*F9   <- as written in G9  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=174.7348551
    J  =RANK(G9,$H$5:$H$523)   <- as written in J9  (pattern 2 of 2 in this row)
        values: J=#N/A
[10] A="ke Citenge Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 4"
    C  entered values: C=307475  fmt #,##0
    D  entered values: D=0.2786046073  fmt 0%
    E:F  entered values: E=124.9, F=2.472991401  fmt 0
    G  =E10*D10*F10   <- as written in G10  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=86.05445108
    J  =RANK(G10,$H$5:$H$523)   <- as written in J10  (pattern 2 of 2 in this row)
        values: J=#N/A
[11] A="ke Dibindi Zone de Santé" | B="Kasaï-Oriental" | H="3) Élevé 3" | I="Priorité 5"
    C  entered values: C=358328  fmt #,##0
    D  entered values: D=0.2143760662  fmt 0%
    E:F  entered values: E=292.6, F=9.376523685  fmt 0
    G  =E11*D11*F11   <- as written in G11  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=588.155922
    J  =RANK(G11,$H$5:$H$523)   <- as written in J11  (pattern 2 of 2 in this row)
        values: J=#N/A
[12] A="ke Bonzola Zone de Santé" | B="Kasaï-Oriental" | H="3) Élevé 3" | I="Priorité 5"
    C  entered values: C=236244  fmt #,##0
    D  entered values: D=0.264662594  fmt 0%
    E:F  entered values: E=235.6, F=8.42030416  fmt 0
    G  =E12*D12*F12   <- as written in G12  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=525.043916
    J  =RANK(G12,$H$5:$H$523)   <- as written in J12  (pattern 2 of 2 in this row)
        values: J=#N/A
[13] A="ke Mpokolo Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 5"
    C  entered values: C=352467  fmt #,##0
    D  entered values: D=0.2367065785  fmt 0%
    E:F  entered values: E=181, F=2.712894387  fmt 0
    G  =E13*D13*F13   <- as written in G13  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=116.2309506
    J  =RANK(G13,$H$5:$H$523)   <- as written in J13  (pattern 2 of 2 in this row)
        values: J=#N/A
[14] A="ke Muya Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 5"
    C  entered values: C=395052  fmt #,##0
    D  entered values: D=0.2570835394  fmt 0%
    E:F  entered values: E=132.5, F=3.024826262  fmt 0
    G  =E14*D14*F14   <- as written in G14  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=103.036378
    J  =RANK(G14,$H$5:$H$523)   <- as written in J14  (pattern 2 of 2 in this row)
        values: J=#N/A
[15] A="ke Lukelenge Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 5"
    C  entered values: C=358880  fmt #,##0
    D  entered values: D=0.2732936963  fmt 0%
    E:F  entered values: E=185.4, F=1.223316411  fmt 0
    G  =E15*D15*F15   <- as written in G15  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=61.98379265
    J  =RANK(G15,$H$5:$H$523)   <- as written in J15  (pattern 2 of 2 in this row)
        values: J=#N/A
[16] A="ke Bipemba Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 5"
    C  entered values: C=458096  fmt #,##0
    D  entered values: D=0.2283079997  fmt 0%
    E:F  entered values: E=196.1, F=0.9011586648  fmt 0
    G  =E16*D16*F16   <- as written in G16  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=40.34595367
    J  =RANK(G16,$H$5:$H$523)   <- as written in J16  (pattern 2 of 2 in this row)
        values: J=#N/A
[17] A="ke Diulu Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 5"
    C  entered values: C=470334  fmt #,##0
    D  entered values: D=0.2122764675  fmt 0%
    E:F  entered values: E=145.7, F=0.6795878979  fmt 0
    G  =E17*D17*F17   <- as written in G17  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=21.01875752
    J  =RANK(G17,$H$5:$H$523)   <- as written in J17  (pattern 2 of 2 in this row)
        values: J=#N/A
[18] A="ke Nzaba Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 5"
    C  entered values: C=377216  fmt #,##0
    D  entered values: D=0.1937699541  fmt 0%
    E:F  entered values: E=145.2, F=0.5755097578  fmt 0
    G  =E18*D18*F18   <- as written in G18  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=16.1921957
    J  =RANK(G18,$H$5:$H$523)   <- as written in J18  (pattern 2 of 2 in this row)
        values: J=#N/A
[19] A="ke Lubilanji Zone de Santé" | B="Kasaï-Oriental" | H="3) Élevé 3" | I="Priorité 5"
    C  entered values: C=317336  fmt #,##0
    D  entered values: D=0.2055750513  fmt 0%
    E:F  entered values: E=222.1, F=0.3284104605  fmt 0
    G  =E19*D19*F19   <- as written in G19  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=14.99463669
    J  =RANK(G19,$H$5:$H$523)   <- as written in J19  (pattern 2 of 2 in this row)
        values: J=#N/A
[20] A="ke Kansele Zone de Santé" | B="Kasaï-Oriental" | H="4) Modéré" | I="Priorité 5"
    C  entered values: C=332972  fmt #,##0
    D  entered values: D=0.2138956277  fmt 0%
    E:F  entered values: E=197.1, F=0.3301921058  fmt 0
    G  =E20*D20*F20   <- as written in G20  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=13.92051227
    J  =RANK(G20,$H$5:$H$523)   <- as written in J20  (pattern 2 of 2 in this row)
        values: J=#N/A
[22] A="Province wide"
    C  =SUM(C2:C20)   <- as written in C22  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=6014149
    D  =AVERAGE.WEIGHTED(D2:D20,C2:C20)   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.266329729
    E  =AVERAGE.WEIGHTED(E2:E20,C2:C20)   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0
        values: E=214.0990685
    F  =AVERAGE.WEIGHTED(F2:F20,C2:C20)   <- Google-only formula recovered from the export wrapper, as in F22; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0
        values: F=7.199019728
    G  =AVERAGE.WEIGHTED(G2:G20,C2:C20)   <- Google-only formula recovered from the export wrapper, as in G22; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0
        values: G=636.7778864
[23] A="HZ 4-5"
    C  =sum(C10:C20)   <- as written in C23  (pattern 1 of 5 in this row)  fmt #,##0
        values: C=3964400
    D  =AVERAGE.WEIGHTED(D10:D20,C10:C20)   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: D=0.2325841697
    E  =AVERAGE.WEIGHTED(E10:E20,C10:C20)   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0
        values: E=184.3476731
    F  =AVERAGE.WEIGHTED(F10:F20,C10:C20)   <- Google-only formula recovered from the export wrapper, as in F23; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0
        values: F=2.487992307
    G  =AVERAGE.WEIGHTED(G10:G20,C10:C20)   <- Google-only formula recovered from the export wrapper, as in G23; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0
        values: G=128.4021385
[24] A="As % of provincial average"
    C:G  =C23/C22   <- as written in C24  fmt 0.00%
        values: C=0.6591788797, D=0.8732940573, E=0.8610391177, F=0.3456015403, G=0.2016435264
```
