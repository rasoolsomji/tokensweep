# Cost analysis (March 2024)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: IRD, Maternal Syphilis Liberia Y4-Y5 Top Up and Y6 Extension Proposal, pp. 5-6"
[3] B="Note: this table excludes the carry over costs from Y3, which total $51,861" | N="Variance between budgeted and spent (excluding contingency)" [note]
[4] C="Year 4 (Sept 2023-Aug 2024)" | F="Year 5 (Sept 2024-Aug 2025)" | I="If could have been anticipated, put "0"" | J="Amount we should cover" | K="Year 6 (September 2025-Aug 2026)" | L="What proportion should we cover?" [note] | M="Amount we should cover" | O="Y1"
    N  entered values: N=352997  fmt "$"#,##0
[5] C="Originally budgeted" | D="Projected spend" | E="variance" | F="Originally budgeted" | G="Projected spend" | H="variance" | K="New budget" | O="Y2"
    N  entered values: N=-67065  fmt "$"#,##0
[6] B="Global personnel and fringe" | O="Y3"
    C:D,F:G,K,N  entered values: C=30400, D=89508, F=30400, G=77792, K=104146, N=-33866  fmt "$"#,##0
    E,H  =C6-D6   <- as written in E6  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=-59108, H=-47392
    I  entered values: I=0  fmt #,##0
    J  =(E6+H6)*I6   <- as written in J6  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=0
    L  entered values: L=0.5
    M  =K6*L6   <- as written in M6  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=52073
[7] B="Regional personnel and fringe" | O="Y4"
    C:D,F:G,K  entered values: C=0, D=31960, F=0, G=30780, K=33006  fmt "$"#,##0
    E,H  =C7-D7   <- as written in E7  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: E=-31960, H=-30780
    I  entered values: I=0.5  fmt #,##0.0
    J  =(E7+H7)*I7   <- as written in J7  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: J=-31370
    L  entered values: L=0.5
    M  =K7*L7   <- as written in M7  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=16503
    N  =E17   <- as written in N7  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: N=-659865
[8] B="Local personnel and fringe" | O="Y5"
    C:D,F:G,K  entered values: C=244800, D=325990, F=244800, G=334463, K=355574  fmt "$"#,##0
    E,H  =C8-D8   <- as written in E8  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: E=-81190, H=-89663
    I  entered values: I=1  fmt #,##0
    J  =(E8+H8)*I8   <- as written in J8  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: J=-170853
    L  entered values: L=0.5
    M  =K8*L8   <- as written in M8  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=177787
    N  =H16   <- as written in N8  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: N=-423611
[9] B="Travel" | O="Total"
    C:D,F:G,K  entered values: C=33600, D=45668, F=33600, G=47498, K=54712  fmt "$"#,##0
    E,H  =C9-D9   <- as written in E9  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: E=-12068, H=-13898
    I  entered values: I=0  fmt #,##0
    J  =(E9+H9)*I9   <- as written in J9  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: J=0
    L  entered values: L=0.5
    M  =K9*L9   <- as written in M9  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: M=27356
    N  =SUM(N4:N8)   <- as written in N9  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: N=-831410
[10] B="Operations"
    C:D,F:G,K  entered values: C=10320, D=97879, F=10320, G=86961, K=92187  fmt "$"#,##0
    E,H  =C10-D10   <- as written in E10  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=-87559, H=-76641
    I  entered values: I=0.5  fmt #,##0.0
    J  =(E10+H10)*I10   <- as written in J10  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=-82100
    L  entered values: L=0.5
    M  =K10*L10   <- as written in M10  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=46093.5
[11] B="Program Implementation"
    C:D,F:G,K  entered values: C=71586, D=136967, F=71586, G=108319, K=98041  fmt "$"#,##0
    E,H  =C11-D11   <- as written in E11  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=-65381, H=-36733
    I  entered values: I=1  fmt #,##0
    J  =(E11+H11)*I11   <- as written in J11  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=-102114
    L  entered values: L=0.5
    M  =K11*L11   <- as written in M11  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=49020.5
[12] B="M&E"
    C:D,F:G,K  entered values: C=47955, D=146363, F=128455, G=92700, K=162875  fmt "$"#,##0
    E,H  =C12-D12   <- as written in E12  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=-98408, H=35755
    I  entered values: I=0.5  fmt #,##0.0
    J  =(E12+H12)*I12   <- as written in J12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=-31326.5
    L  entered values: L=0.5
    M  =K12*L12   <- as written in M12  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=81437.5
[13] B="Regional/Sub-regional pool" [note]
    C:D,F:G,K  entered values: C=19594, D=82952, F=23458, G=108071, K=112305  fmt "$"#,##0
    E,H  =C13-D13   <- as written in E13  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=-63358, H=-84613
    I  entered values: I=0  fmt #,##0
    J  =(E13+H13)*I13   <- as written in J13  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=0
    L  entered values: L=0.5
    M  =K13*L13   <- as written in M13  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=56152.5
[14] B="IDC @ 20%" [note]
    C:D,F:G,K  entered values: C=82486, D=191458, F=97671, G=177317, K=202569  fmt "$"#,##0
    E,H  =C14-D14   <- as written in E14  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=-108972, H=-79646
    I  entered values: I=1  fmt #,##0
    J  =(E14+H14)*I14   <- as written in J14  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: J=-188618
    L  entered values: L=0.5
    M  =K14*L14   <- as written in M14  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: M=101284.5
[16] B="Sub-total"
    E  =SUM(E6:E14)   <- as written in E16  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: E=-608004
    H,J  =SUM(H3:H14)   <- as written in H16  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: H=-423611, J=-606381.5
    K,M  =-(SUM(K6:K14))   <- as written in K16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: K=-1215415, M=-607707.5
    F:G,I,L  EMPTY (no value, no formula)
[17] C="Add the $51k carryover costs"
    E  =E16-51861   <- as written in E17  fmt "$"#,##0
        values: E=-659865
[18] C="Overall shortage from cost overruns in Y4-5"
    E  =SUM(E17+H16)   <- as written in E18  fmt "$"#,##0
        values: E=-1083476
[19] C="Add overruns from Y2-Y3"
    E  =N5+N6   <- as written in E19  fmt "$"#,##0
        values: E=-100931
[20] C="Add surplus from Y1"
    E  =N4   <- as written in E20  fmt "$"#,##0
        values: E=352997
[21] C="Total ask from EvAc Y4-5"
    E  =SUM(E18:E20)   <- as written in E21  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: E=-831410
    F  =E25-E21   <- as written in F21  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=-382679
[22] C="Total ask from EvAc Y6"
    E  =K16   <- as written in E22  fmt "$"#,##0
        values: E=-1215415
[24] C="Total ask from EvAc"
    E  =SUM(E21:E22)   <- as written in E24  fmt "$"#,##0
        values: E=-2046825
[25] C="Total amount GiveWell should fund"
    E  =J16+M16   <- as written in E25  fmt "$"#,##0
        values: E=-1214089
[27] C="Delta between EvAc request and GW grant"
    E  =abs(E24)-abs(E25)   <- as written in E27  fmt "$"#,##0
        values: E=832736
```
