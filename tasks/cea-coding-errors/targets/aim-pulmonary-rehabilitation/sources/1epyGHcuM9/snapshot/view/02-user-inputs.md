# User inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Active" | C="Staff aggregate" | D="Amar" | E="Andrew" | F="Caitlin" | G="Dan" | H="Elie" | I="Holden" | J="Isabel" | K="James" | L="Josh" | M="Natalie" | N="Nicole" | O="Olivia" | P="Stephan" | Q="Anyone"
    A  =importrange(Notes!A9,"'User inputs'!A1:Q3")   <- Google-only formula recovered from the export wrapper, as in A1; the stored result is all the export keeps
        values: A=User inputs
[2] A="Shared"
[3] A="Discount rate" [note]
    B:N,P  entered values: B=0.04175, C=0.04175, D=0.0613, E=0.06, F=0.06, G=0.0415, H=0.04175, I=0.03, J=0.055, K=0.04, L=0.04, M=0.04, N=0.05, P=0.04  fmt 0.0%
    O  entered values: O=0.042  fmt 0%
[4] A="^Edit with caution. The discount rate is pulled from the linked CEA (see the Notes tab) via the formula in A1 of this tab."
[6] A="Iron supplementation effect on anemia"
[7] A="Internal validity adjustment for iron deficiency" [note]
    B  entered values: B=0.9  fmt 0%
[8] A="External validity adjustment for iron deficiency" [note]
    B  entered values: B=1  fmt 0%
[10] A="Iron supplementation effect on IQ"
[11] A="Internal validity adjustment for IQ (children)" [note]
    B  entered values: B=0.8  fmt 0%
[12] A="External validity adjustment for IQ (children)" [note]
    B  entered values: B=1  fmt 0%
[13] A="Internal validity adjustment for IQ (adults)" [note]
    B  entered values: B=0.65  fmt 0%
[14] A="External validity adjustment for IQ (adults)" [note]
    B  entered values: B=1  fmt 0%
[15] A="Percent of cognitive benefit that is retained into adulthood" [note]
    B  entered values: B=0.33  fmt 0%
[17] A="Miscellaneous"
[18] A="Multiplier for resource sharing" [note]
    B  entered values: B=2
[19] A="Relative risk of clinical malaria with iron supplementation" [note]
    B  entered values: B=0.97
```
