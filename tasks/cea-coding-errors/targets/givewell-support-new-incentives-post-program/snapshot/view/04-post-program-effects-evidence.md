# Post-Program Effects Evidence

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Post-program effect estimates"
[2] A="Evidence" | B="Treatment Arm" | C="Weight" | D="% change in vaccination coverage for 1 subsequent sibling relative to the program-never-existed counterfactual" | E="IV adjustment" | F="EV adjustment" | G="IV/EV Adjusted"
[3] A="Our prior" | E:F="N/A"
    C  =1-SUM(C4:C8)   <- as written in C3  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.6
    D  entered values: D=0  fmt 0%
    G  =D3   <- as written in G3  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0
[4] A="Kagucia 2018" | B="SMS+200 KES" [note]
    C:F  entered values: C=0.1, D=-0.181, E=-0.6, F=0  fmt 0%
    G  =D4*(1+E4)*(1+F4)   <- as written in G4  fmt 0%
        values: G=-0.0724
[5] B="SMS+75 KES" [note]
    C:F  entered values: C=0.05, D=-0.217, E=-0.7, F=0  fmt 0%
    G  =D5*(1+E5)*(1+F5)   <- as written in G5  fmt 0%
        values: G=-0.0651
[6] A="Karing, Finetti, and Kuloszewski 2024" | B="Signaling Reward" [note]
    C  =25%*(1/5)   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.05
    D  ='Karing, Finetti, and Kuloszewsk'!F10   <- as written in D6  (pattern 2 of 3 in this row)  fmt 0%
        values: D=-0.03490471549
    E:F  entered values: E=-0.1, F=0.15  fmt 0%
    G  =D6*(1+E6)*(1+F6)   <- as written in G6  (pattern 3 of 3 in this row)  fmt 0%
        values: G=-0.03612638054
[7] B="Double Reward" [note]
    C  =25%*(2/5)   <- as written in C7  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1
    D  ='Karing, Finetti, and Kuloszewsk'!H10   <- as written in D7  (pattern 2 of 3 in this row)  fmt 0%
        values: D=-0.09922329075
    E:F  entered values: E=-0.1, F=0.15  fmt 0%
    G  =D7*(1+E7)*(1+F7)   <- as written in G7  (pattern 3 of 3 in this row)  fmt 0%
        values: G=-0.1026961059
[8] B="Initiation Reward" [note]
    C  =25%*(2/5)   <- as written in C8  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1
    D  ='Karing, Finetti, and Kuloszewsk'!J10   <- as written in D8  (pattern 2 of 3 in this row)  fmt 0%
        values: D=-0.05445819997
    E:F  entered values: E=-0.1, F=0.15  fmt 0%
    G  =D8*(1+E8)*(1+F8)   <- as written in G8  (pattern 3 of 3 in this row)  fmt 0%
        values: G=-0.05636423697
[10] C="Weighted average:"
    D  =sumproduct(C3:C8,D3:D8)   <- as written in D10  (pattern 1 of 2 in this row)  fmt 0%
        values: D=-0.04606338485
    G  =sumproduct(C3:C8,G3:G8)   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0%
        values: G=-0.02820735332
[12] A="See this section of our intervention report for more detail on these studies and other evidence we considered, but did not put weight on in our analysis."
```
