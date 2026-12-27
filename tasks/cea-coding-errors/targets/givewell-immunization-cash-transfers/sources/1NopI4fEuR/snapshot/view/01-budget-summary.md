# Budget Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Provincial Scale-up of mCCTs for Immunization in low-coverage districts of Sindh, Pakistan"
[4] B="BUDGET SUMMARY (USD)"
[5] D="Q1" | E="Q2" | F="Q3" | G="Q4" | H="Year 1" | I="Year 2" | J="Year 3" | K="Year 1- 3 Total" | L="Year 4" | M="Year 5" | N="Year 6"
[6] D="Oct to Dec 21" | E="Jan to Mar 22" | F="Apr to June 22" | G="Jul to Sep 22" | H="Oct 21 to Sep 22" | I="Oct 22 to Sep 23" | J="Oct 23 to Sep 24" | L="Oct 24 to Sep 25" | M="Oct 25 to Sep 26" | N="Oct 26 to Sep 27"
[7] C="TOTAL INSTITUTION BUDGET in US Dollars"
    D:L  entered values: D=602892.5135, E=771414.0237, F=755804.768, G=772317.6572, H=2902428.962, I=2990477.228, J=3200542.347, K=9093448.537, L=3440404  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    M:N  entered values: M=3767392, N=4004694  fmt #,##0
[9] C="INCENTIVE COSTS - SCENARIO 1 (post-Covid19)"
[10] C="Total"
    H:K  entered values: H=1280600.128, I=2443886.849, J=2443886.849, K=6168373.827  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    M:N  entered values: M=3410828, N=3581369.29  fmt #,##0
    L  EMPTY (no value, no formula)
[12] C="INCENTIVE COSTS - SCENARIO 2 (pre-Covid19)"
[13] C="Total"
    H:K  entered values: H=1200475.339, I=2222703.079, J=2222703.079, K=5645881.496  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
[15] C="PHONES AND LAPTOP COSTS"
[16] C="Total"
    H,K  entered values: H=819677.4194, K=819677.4194  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
    M  entered values: M=987271  fmt #,##0
    I:J,L  EMPTY (no value, no formula)
[18] B="Source: full detailed budget provided by IRD"
[21] J="Calculations added by GiveWell"
[22] J="Total Y1-3" | M="Total Y5-6"
    K  =K7+average(K10,K13)+K16   <- as written in K22  (pattern 1 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=15820253.62
    N  =SUM(M7+N7+M10+N10)+M16   <- as written in N22  (pattern 2 of 2 in this row)  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: N=15751554.29
[26] J="Year 3"
    K  =J7+average(J10,J13)+K16/3   <- as written in K26  fmt _-* #,##0_-;\-* #,##0_-;_-* "-"??_-;_-@
        values: K=5807063.117
```
