# Parameters

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Andrew" | C="Caitlin" | D="Chelsea" | E="Chris" | F="Elie" | G="Holden" | H="Isabel" | I="James" | J="Josh" | K="Natalie" | L="Sophie" | M="Anyone" | N="Conventional"
    A  =importrange(Notes!A9,"'User inputs'!A1:Z3")   <- Google-only formula recovered from the export wrapper, as in A1; the stored result is all the export keeps
        values: A=User inputs
    O:X  entered values: O=1, P=2, Q=3, R=4, S=5, T=1, U=2, V=3, W=4, X=5
[2] A="Shared"
[3] A="Discount rate" [note] | T="Based on general returns to investment" | U="Low-end of commonly used discount rates" | V="No discount" | Y="Former Research Analyst Emma Trefethen wrote an internal document about discount rates that many staff found very helpful. You can view it here."
    B:C,E:L,N:Q  entered values: B=0.06, C=0.06, E=0.04, F=0.03, G=0.03, H=0.045, I=0.06, J=0.04, K=0.04, L=0.06, N=0.045, O=0.05, P=0.015, Q=0  fmt 0.0%
    D  entered values: D=0.045  fmt 0.00%
    M  EMPTY (no value, no formula)
[6] A="Community-based management of acute malnutrition"
[7] A="Duration of long-term benefits of increased early-life growth" [note] | X="[Additional info or link to a useful source]"
    B:L  entered values: B=40, C=40, D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40
[8] A="Years between CMAM intervention and benefits" [note] | X="[Additional info or link to a useful source]"
    B:L  entered values: B=14, C=14, D=14, E=14, F=14, G=14, H=14, I=14, J=14, K=14, L=14
[9] A="Likelihood of timely weight-for-height regain in the absence of treatment" [note]
    B:L  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5
[10] A="Adjustment for the fact that control groups in RCTs received substantial nutrition" [note]
    B:L  entered values: B=2, C=2, D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2
[11] A="Replicability adjustment for RCT evidence" [note]
    B:L  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[12] A="External validity adjustment for RCT evidence" [note]
    B:L  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
[13] A="Replicability adjustment for observational evidence" [note]
    B:L  entered values: B=0.7, C=0.7, D=0.7, E=0.7, F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7
[14] A="External validity adjustment for observational evidence" [note]
    B:L  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8
```
