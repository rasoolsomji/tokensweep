# Estimating counterfactual addit

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Family planning method use history:" | C="Never used" | D="Didn't use in the past 3 months but have used before" | E="Used in the past 3 months" | F="All users"
[2] A="Sierra Leone"
[3] A="% (based on client exit interviews)" [note]
    C  entered values: C=0.31  fmt 0%
    D  =1-E3-C3   <- as written in D3  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.16
    E  =1-0.47   <- as written in E3  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.53
[4] A="% who report knowing of another provider offering the method/service they obtained through the program" [note]
    C:E  entered values: C=0.3, D=0.5, E=0.55  fmt 0%
    F  =AVERAGE.WEIGHTED(C4:E4,C$3:E$3)   <- Google-only formula recovered from the export wrapper, as in F4; the stored result is all the export keeps  fmt 0%
        values: F=0.4645
[5] A="% who know of another provider offering any FP method/service they would accept"
    C:E  =C4+(1-C4)*0.5   <- as written in C5  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.65, D=0.75, E=0.775
    F  =AVERAGE.WEIGHTED(C5:E5,C$3:E$3)   <- Google-only formula recovered from the export wrapper, as in F5; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.73225
[6] A="Counterfactual: what % of this group would have used a method in the absence of the program?"
    C  =C5*0.5   <- as written in C6  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.325
    D  =D5*0.65   <- as written in D6  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.4875
    E  =E5*0.8   <- as written in E6  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.62
    F  =AVERAGE.WEIGHTED(C6:E6,C$3:E$3)   <- Google-only formula recovered from the export wrapper, as in F6; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.50735
[8] A="Product/service received" | B="% of client visits" | D="Years of contraception taken up per client visit"
[9] A="Injectable" | C="2024 client exit interviews from an implementer for SL outreach (unpublished)"
    B  entered values: B=0.19  fmt 0%
    D  entered values: D=0.25
[10] A="Implant" | C="2024 client exit interviews from an implementer for SL outreach (unpublished)"
    B  entered values: B=0.48  fmt 0%
    D  =average(2.5,3.8)   <- as written in D10
        values: D=3.15
[11] A="IUD" | C="2024 client exit interviews from an implementer for SL outreach (unpublished)"
    B  entered values: B=0.03  fmt 0%
    D  entered values: D=4.6
[12] A="Sterilization" | C="2024 client exit interviews from an implementer for SL outreach (unpublished)"
    B  entered values: B=0.03  fmt 0%
    D  entered values: D=10
[13] A="Oral pills" | C="2024 client exit interviews from an implementer for SL outreach (unpublished)"
    B  entered values: B=0.15  fmt 0%
    D  =0.25*0.9   <- as written in D13  fmt 0.000
        values: D=0.225
[14] A="Emergency contraception" | C="2024 client exit interviews from an implementer for SL outreach (unpublished)"
    B  entered values: B=0.05  fmt 0%
    D  entered values: D=0.25  fmt 0.000
[15] A="Condoms only" | C="Informed guess"
    B  entered values: B=0.045  fmt 0%
    D  =0.25*0.75   <- as written in D15  fmt 0.000
        values: D=0.1875
[16] A="Removal only" | C="2024 client exit interviews from an implementer for SL outreach (unpublished)"
    B  entered values: B=0.02  fmt 0.0%
    D  =average(D10,D11)*0.5*-1   <- as written in D16  fmt 0.0
        values: D=-1.9375
[17] A="No method, no removal" | C="An implementer told us that "across both Sierra Leone and Nigeria, roughly 1% of clients receive FP counselling but choose not to receive a FP method". We assume that half of these clients did receive a removal."
    B  entered values: B=0.005  fmt 0.0%
    D  entered values: D=0
[18] A="Check: Total"
    B  =sum(B9:B17)   <- as written in B18  fmt 0%
        values: B=1
[19] A="Weighted average years of contraception taken up per client visit"
    D  =AVERAGE.WEIGHTED(D9:D17,B9:B17)   <- Google-only formula recovered from the export wrapper, as in D19; the stored result is all the export keeps  fmt 0.0
        values: D=2.0134375
[21] A="For client visits that are counterfactually additional, % of years of contraception usage that is counterfactually additional" | C="Assumption - some of it may not be counterfactually additional because in the absence of the program, the client may have gotten it at a later date, rather than never at all"
    B  entered values: B=0.8  fmt 0%
[22] A="For client visits that are not counterfactually additional, % of years of contraception usage that is counterfactually additional" | C="Assumption - some of it may be counterfactually additional because even though in the absence of the program the client would have used some form of contraception, it may have been a shorter duration of use than with the program"
    B  entered values: B=0.2  fmt 0%
[23] A="All client visits, % of years of contraception that is counterfactually additional" | C="Calc"
    B  =B21*(1-F6)+B22*F6   <- as written in B23  fmt 0%
        values: B=0.49559
[25] A="Number of years of counterfactually additional protection per client visit, based on exit interviews" | C="Calc"
    B  =B23*D19   <- as written in B25  fmt 0.0
        values: B=0.9978394906
```
