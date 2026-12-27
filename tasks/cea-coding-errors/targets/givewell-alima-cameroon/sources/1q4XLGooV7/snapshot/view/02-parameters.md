# Parameters

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone"
    A  =importrange(Notes!A9,"Parameters!A1:Z3")   <- Google-only formula recovered from the export wrapper, as in A1; the stored result is all the export keeps
        values: A=Parameters
    N:W  entered values: N=1, O=2, P=3, Q=4, R=5, S=1, T=2, U=3, V=4, W=5
[2] A="Shared"
[3] A="Discount rate" [note] | S="Based on general returns to investment" | T="Low-end of commonly used discount rates" | U="No discount" | X="Former Research Analyst Emma Trefethen wrote an internal document about discount rates that many staff found very helpful. You can view it here."
    B:C,E:L,N:P  entered values: B=0.06, C=0.06, E=0.04, F=0.03, G=0.03, H=0.045, I=0.06, J=0.04, K=0.04, L=0.06, N=0.05, O=0.015, P=0  fmt 0.0%
    D  entered values: D=0.045  fmt 0.00%
    M  EMPTY (no value, no formula)
```
