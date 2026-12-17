# Imdad 2017 - VAD prevalence est

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study name" [note] | B="Risk ratio [95% CI]" [note] | C="Weight in random-effects model" [note] | D="Area trial conducted in" | E="When trial conducted" | F="Baseline / control group VAD prevalence estimate in population studied" [note] | G="VAD prevalence estimate sources" | H="VAD prevalence estimate notes (see note on previous cell for sources)"
[2] A="Agarwal 1995" | B="1.22 [0.66, 2.25]" | D="Uttar Pradesh, India" [note] | E="1990-1991" [note] | G="Agarwal 1995; Stevens et al. 2015, WHO Global Prevalence of Vitamin A Deficiency 1995" [note] | H="Agarwal 1995 found that 3.2% of children participating in the study were diagnosed with xerophthalmia (see note on previous cell). Stevens et al. 2015 estimates that the prevalence of VAD among preschool-aged children in South Asia in 1991 was 47% (95% CI 14–78). Based on the relatively high xerophthalmia rates found among trial participants (see classification of xerophthalmia prevalence on Table…"
    C  entered values: C=0.0385941  fmt 0.0%
    F  =average(78%,47%)   <- as written in F2  fmt 0.0%
        values: F=0.625
[3] A="Daulaire 1992" | B="0.74 [0.55, 0.99]" | D="Jumla district, Nepal" [note] | G="Daulaire et al. 1992; Stevens et al. 2015." [note] | H="Daulaire et al. 1992 reports a very high rate of xerophthalmia in the region. We have used the high-end estimate for VAD prevalence in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.0961523  fmt 0.0%
    E  entered values: E=1989
    F  entered values: F=0.78  fmt 0%
[4] A="DEVTA trial 2013" | B="0.96 [0.89, 1.03]" | D="Uttar Pradesh, India" [note] | E="1999-2004" [note] | G="DEVTA trial 2013" [note] | H="DEVTA reports that 64.8% of children in the control group who underwent biomedical visits were VAD (retinol <0.70 μmol/L) and 13.3% were severely VAD (retinol <0.35 μmol/L)."
    C,F  entered values: C=0.1649903, F=0.648  fmt 0.0%
[5] A="Fisker 2014" | B="0.93 [0.66, 1.31]" | D="Guinea-Bissau" [note] | E="2007-2010" [note] | G="WHO, Global prevalence of vitamin A deficiency in populations at risk 1995–2005, 2009" [note] | H="We use WHO's estimate of the prevalence of VAD among preschool-aged children in Guinea-Bissau, 1995-2005."
    C,F  entered values: C=0.0828745, F=0.547  fmt 0.0%
[6] A="Herrera 1992" | B="1.06 [0.82, 1.37]" | D="Northern Sudan" [note] | E="1988-1990" [note] | G="Herrera 1992; Stevens et al. 2015, WHO Global Prevalence of Vitamin A Deficiency 1995" [note] | H="Herrera et al. 1992 reports that 3% of preschool-aged children initially enrolled were diagnosed with xerophthalmia. Stevens et al. 2015 estimates that the prevalence of VAD among preschool-aged children in Sub-Saharan Africa in 1991 was 45% (95% CI 29–60). Based on the relatively high xerophthalmia rates found among trial participants (see classification of xerophthalmia prevalence on Table 5, Pg…"
    C  entered values: C=0.1075068  fmt 0.0%
    F  =average(45%,60%)   <- as written in F6  fmt 0%
        values: F=0.525
[7] A="Pant 1996" | B="0.57 [0.37, 0.88]" | D="Rural Nepal" [note] | G="Stevens et al. 2015" [note] | H="No information on baseline or control group rates of xerophthalmia or serum retinol concentrations available in Pant 1996. No serum retinol surveys from Nepal reported in WHO Global Prevalence of Vitamin A Deficiency 1995. We use the point estimate for the prevalence of VAD among preschool-aged children in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.0631944  fmt 0.0%
    E  entered values: E=1992
    F  entered values: F=0.47  fmt 0%
[8] A="Rahmathullah 1990" | B="0.46 [0.30, 0.71]" | D="Trichy district of Tamil Nadu, India" [note] | E="Unclear" | G="Stevens et al. 2015" | H="No information on baseline or control group rates of xerophthalmia or serum retinol concentrations available in Rahmathullah 1990. Rahmathullah 1990 does not state when the trial took place, but we would guess it occurred in the late 1980s. We use the point estimate for the prevalence of VAD among preschool-aged children in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.0636537  fmt 0.0%
    F  entered values: F=0.47  fmt 0%
[9] A="Ross 1993 SURVIVAL" | B="0.81 [0.67, 0.97]" | D="Guinea savannah area of Ghana" [note] | E="1989-1991" [note] | G="Ross et al. 1993" [note] | H="Ross et al 1993 reports measuring serum retinol levels at baseline."
    C  entered values: C=0.13144  fmt 0.0%
    F  =14.4%+42.5%   <- as written in F9  fmt 0%
        values: F=0.569
[10] A="Sommer 1986" | B="0.73 [0.54, 1.00]" | D="Rural Indonesia" [note] | E="1982-1984" [note] | G="Sommer et al. 1986" [note] | H="We have not seen any data on rates of vitamin A deficiency in Indonesia in the early 1980s. Given a high rate of xerophthalmia, we roughly guess that VAD rates may have been around 60%."
    C  entered values: C=0.092099  fmt 0.0%
    F  entered values: F=0.6  fmt 0%
[11] A="Vijayaraghavan 1990" | B="1.02 [0.57, 1.82]" | D="Rural India" [note] | E="1987-1989" [note] | G="Stevens et al. 2015" [note] | H="No information on baseline or control group rates of xerophthalmia or serum retinol concentrations available in Vijayaraghavan 1990. We use the point estimate for the prevalence of VAD among preschool-aged children in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.0419856  fmt 0.0%
    F  entered values: F=0.47  fmt 0%
[12] A="West 1991" | B="0.70 [0.56, 0.88]" | D="Rural Nepal" [note] | E="1989-1990" [note] | G="Stevens et al. 2015, WHO Global Prevalence of Vitamin A Deficiency 1995" [note] | H="West 1991 found that 3.0% of children participating in the study were diagnosed with xerophthalmia (see note on previous cell). Stevens et al. 2015 estimates that the prevalence of VAD among preschool-aged children in South Asia in 1991 was 47% (95% CI 14–78). Based on the relatively high xerophthalmia rates found among trial participants (see classification of xerophthalmia prevalence on Table 5,…"
    C  entered values: C=0.1175092  fmt 0.0%
    F  =average(47%,78%)   <- as written in F12  fmt 0%
        values: F=0.625
[13] A="Overall"
    C  =SUM(C2:C12)   <- as written in C13  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.9999999
    F  =sumproduct(F2:F12,C2:C12)/sum(C2:C12)   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.5906511505
[15] B="Notes:"
[16] B="Cells highlighted in green are direct VAD prevalence measures of trial participants."
```
