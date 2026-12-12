# Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="Coverage" | L="Notes and sources" | O="Weighted average coverage"
[2] A="Study" | C="Number of courses" | D="Assigned to intervention" | E="1st course" | F="2nd course" | G="3rd course" | H="4th course" | I="5th course" | J="6th course" | K="Overall coverage" | L="Notes" | M="Source" | N="Weight in meta-analysis" | O="Rescaled weight in meta-analysis to remove Dicko 2008" | P="Weighted average coverage"
[3] A="Cisse 2006" | B="#" | L="Only those who received first course were included in ITT analysis" | M="See Trial profiles; "13 children were not included in the intention-to-treat analysis, which was restricted to children who received a first dose of antimalarial or placebo.""
    C:G  entered values: C=3, D=542, E=535, F=522, G=500
[4] B="%"
    E:G  =E3/$E$3   <- as written in E4  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=1, F=0.9757009346, G=0.9345794393
    K  =AVERAGEA(E4:J4)   <- as written in K4  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.9700934579
    N  entered values: N=0.154  fmt 0.00%
    O  =N4/sum($N$4,$N$7,$N$9,$N$11,$N$12,$N$14)   <- as written in O4  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.1831153389
    H:J,L:M  EMPTY (no value, no formula)
[5] A="Dicko 2008" | E:G="Not reported" | L="Coverage not reported"
    C  entered values: C=2
    N  entered values: N=0.16  fmt 0.00%
[6] A="Dicko 2011" | B="#" | L="ITT included all children assigned to intervention" | M="See Trial profiles"
    C:G  entered values: C=3, D=1509, E=1457, F=1438, G=1424
[7] B="%"
    E:G  =E6/$D$6   <- as written in E7  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.9655400928, F=0.9529489728, G=0.9436713055
    K  =AVERAGEA(E7:J7)   <- as written in K7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.954053457
    N  entered values: N=0.18  fmt 0.00%
    O  =N7/sum($N$4,$N$7,$N$9,$N$11,$N$12,$N$14)   <- as written in O7  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.2140309156
    H:J,L:M  EMPTY (no value, no formula)
[8] A="Konate 2011" | B="#" | L="ITT included all children assigned to intervention" | M="See Trial profiles; "Treatment courses were given in August, September, and October during the peak malaria transmission season, with 1 mo intervals between treatments.""
    C:G  entered values: C=3, D=1509, E=1167, F=1289, G=1300
[9] B="%"
    E:G  =E8/$D$8   <- as written in E9  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=0.773359841, F=0.8542080848, G=0.8614976806
    K  =AVERAGEA(E9:J9)   <- as written in K9  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.8296885355
    N  entered values: N=0.187  fmt 0.00%
    O  =N9/sum($N$4,$N$7,$N$9,$N$11,$N$12,$N$14)   <- as written in O9  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.2223543401
    H:J,L:M  EMPTY (no value, no formula)
[10] A="Kweku 2008" | B="#" | L="Only those who received first course were included in ITT analysis" | M="See Trial profiles; "Analysis of the primary and secondary outcomes was carried out on an intention-to-treat basis in which all randomised who received the first dose of IPTc children were included until completion or exit from the study due to withdrawal of consent, loss to follow up or death.""
    C:J  entered values: C=6, D=626, E=626, F=607, G=597, H=600, I=595, J=594
[11] B="%"
    E:J  =E10/$D$10   <- as written in E11  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=1, F=0.9696485623, G=0.9536741214, H=0.9584664537, I=0.9504792332, J=0.9488817891
    K  =AVERAGEA(E11:J11)   <- as written in K11  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.9635250266
    N  entered values: N=0.157  fmt 0.00%
    O  =N11/sum($N$4,$N$7,$N$9,$N$11,$N$12,$N$14)   <- as written in O11  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.1866825208
    L:M  EMPTY (no value, no formula)
[12] A="Sesay 2011" | B="%" | M=""A high rate of coverage was achieved throughout the trial. Among the 1277 study subjects enrolled in the study, 98.8% in each group received treatment 1, 96.1% and 96.7% in the SP/AQ and the control groups respectively received treatment 2, and 95.3% and 96.2% in the SP/AQ and placebo groups respectively received treatment 3. The most common reasons for missing a dose were travelling out of the s…"
    C  entered values: C=3
    E:G,N  entered values: E=0.998, F=0.961, G=0.953, N=0.019  fmt 0.00%
    K  =AVERAGEA(E12:J12)   <- as written in K12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: K=0.9706666667
    O  =N12/sum($N$4,$N$7,$N$9,$N$11,$N$12,$N$14)   <- as written in O12  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.0225921522
    D,H:J,L  EMPTY (no value, no formula)
[13] A="Tagbor 2016" | B="#" | L="ITT included all children assigned to intervention" | M="See Trial profiles"
    C:I  entered values: C=5, D=800, E=800, F=555, G=468, H=535, I=670
[14] B="%"
    E:I  =E13/$D$13   <- as written in E14  (pattern 1 of 3 in this row)  fmt 0.00%
        values: E=1, F=0.69375, G=0.585, H=0.66875, I=0.8375
    K  =AVERAGEA(E14:J14)   <- as written in K14  (pattern 2 of 3 in this row)  fmt 0.00%
        values: K=0.757
    N  entered values: N=0.144  fmt 0.00%
    O  =N14/sum($N$4,$N$7,$N$9,$N$11,$N$12,$N$14)   <- as written in O14  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.1712247325
    J,L:M  EMPTY (no value, no formula)
[16] A="Total"
    P  =SUMPRODUCT(O4:O14,K4:K14)   <- as written in P16  fmt 0.00%
        values: P=0.8977406264
```
