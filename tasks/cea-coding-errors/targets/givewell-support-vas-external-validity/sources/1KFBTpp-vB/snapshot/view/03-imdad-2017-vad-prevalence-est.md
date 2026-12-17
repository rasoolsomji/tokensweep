# Imdad 2017 - VAD prevalence est

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study name" | B="Risk ratio (IV, Random-effects, 95% CI)" | C="Weight in random-effects model" | D="Area trial conducted in" | E="When trial conducted" | F="Baseline / control group rate of xerophthalmia" | G="Baseline / control group VAD prevalence estimate in population studied" | H="VAD prevalence estimate sources" | I="VAD prevalence estimate notes (see note on previous cell for sources)"
[2] A="Agarwal 1995" | B="1.22 [0.66, 2.25]" | D="Uttar Pradesh, India" | E="1990-1991" | H="Agarwal 1995; Stevens et al. 2015" [note] | I="Agarwal 1995 found that 3.2% of children participating in the study were diagnosed with xerophthalmia (see note on previous cell). Stevens et al. 2015 estimates that the prevalence of VAD among preschool-aged children in South Asia in 1991 was 47% (95% CI 14–78). Based on the relatively high xerophthalmia rates found among trial participants (see "WHO xerophthalmia prevalence criteria" sheet), we …"
    C,F  entered values: C=0.04, F=0.032  fmt 0.0%
    G  =average(78%,47%)   <- as written in G2  fmt 0.0%
        values: G=0.625
[3] A="Barreto 1994" | B="1.00 [0.14, 7.08]" | D="Serrinha, Brazil" | E="1990-1991" | F="Not reported" | I="The survey referenced in WHO Global Prevalence of Vitamin A Deficiency 1995 took place in 1989, and took place in the same region of Brazil as the VAS trial. It is not clear whether the children sampled for the VAD survey later participated in the VAS trial. We have not viewed documents on the original survey or investigated its methodology."
    C,G  entered values: C=0.005, G=0.547  fmt 0.0%
    H  =HYPERLINK("http://apps.who.int/iris/bitstream/10665/69060/1/WHO_NUT_95.3_eng.pdf","WHO Global Prevalence of Vitamin A Deficiency 1995")   <- as written in H3
        values: H=WHO Global Prevalence of Vitamin A Defic…
[4] A="Benn 1997" | B="0.46 [0.14, 1.47]" | D="Bissau, capital of Guinea-Bissau" | E="1993-1995" | H="Benn et al. 1997; WHO Global Prevalence of Vitamin A Deficiency 1995; Stevens et al. 2015" [note] | I="Benn et al. 1997 reports that no cases of xerophthalmia among program participants at baseline were found. WHO Global Prevalence of Vitamin A Deficiency 1995 does not include any data on Guinea-Bissau, but notes "VAD likely." We use the point estimate from Stevens et al. 2015 of the prevalence of VAD among preschool-aged children in sub-Saharan Africa as our estimate."
    C  entered values: C=0.014  fmt 0.0%
    F:G  entered values: F=0, G=0.45  fmt 0%
[5] A="Chowdhury 2002" | B="0.14 [0.03, 0.63]" | D="Urban slums of Chandigarh, India" | E="Unclear" | F="Not reported" | H="Stevens et al. 2015" [note] | I="We have not been able to find a full paper on Chowdhury et al. 2002. We use Stevens et al. 2015's point estimate for the prevalence of VAD in South Asia in 1991 as our estimate."
    C  entered values: C=0.009  fmt 0.0%
    G  entered values: G=0.47  fmt 0%
[6] A="Daulaire 1992" | B="0.74 [0.55, 0.99]" | D="Jumla district, Nepal" | H="Daulaire et al. 1992; Stevens et al. 2015." [note] | I="Daulaire et al. 1992 reports a very high rate of xerophthalmia in the region. We have used the high-end estimate for VAD prevalence in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C,F  entered values: C=0.089, F=0.132  fmt 0.0%
    E  entered values: E=1989
    G  entered values: G=0.78  fmt 0%
[7] A="DEVTA trial 2013" | B="0.96 [0.89, 1.03]" | D="Uttar Pradesh, India" | E="1999-2004" | F="Not reported" | H="DEVTA trial 2013" [note] | I="DEVTA reports that 64.8% of children in the control group who underwent biomedical visits were VAD (retinol <0.70 μmol/L) and 13.3% were severely VAD (retinol <0.35 μmol/L)."
    C,G  entered values: C=0.136, G=0.648  fmt 0.0%
[8] A="Dibley 1996" | B="0.33 [0.01, 7.99]" | D="Central Java, Indonesia" | F="Not reported" | H="Dibley 1996" [note] | I="Measured prevalence of VAD (serum retinol concentrations >0.70μmol/L) among placebo group participants."
    C  entered values: C=0.002  fmt 0.0%
    E  entered values: E=1989
    G  =49.4%+7.4%   <- as written in G8  fmt 0.0%
        values: G=0.568
[9] A="Donnen 1998" | B="0.60 [0.23, 1.55]" | D="South Kivu Province, DRC" | E="1991-1992" | F="Not reported" | H="Donnen 1998" [note] | I="Measured prevalence of VAD (serum retinol concentrations >0.70μmol/L) among control group participants at baseline."
    C  entered values: C=0.02  fmt 0.0%
    G  =19.1%+51.8%   <- as written in G9  fmt 0.0%
        values: G=0.709
[10] A="Fisker 2014" | B="0.93 [0.66, 1.31]" | D="Guinea-Bissau" | E="2007-2010" | F="Not reported" | H="WHO Global prevalence of vitamin A deficiency in populations at risk 2009" [note] | I="We use WHO's estimate of the prevalence of VAD among preschool-aged children in Guinea-Bissau, 1995-2005."
    C,G  entered values: C=0.079, G=0.547  fmt 0.0%
[11] A="Herrera 1992" | B="1.06 [0.82, 1.37]" | D="Northern Sudan" | E="1988-1990" | H="Herrera 1992; Stevens et al. 2015" [note] | I="Herrera et al. 1992 reports that 3% of preschool-aged children initially enrolled were diagnosed with xerophthalmia. Based on the relatively high xerophthalmia rates found among trial participants (see "WHO xerophthalmia prevalence criteria" sheet), we roughly guess that VAD rates were halfway between Stevens et al. 2015's point estimate and upper bound for the prevalence of VAD among preschool-ag…"
    C  entered values: C=0.098  fmt 0.0%
    F  entered values: F=0.03  fmt 0%
    G  =average(45%,60%)   <- as written in G11  fmt 0%
        values: G=0.525
[12] A="Lin 2008" | B="Not estimable" | D="Wuhan, China" | E="Unclear" | F:H="N/A" | I="Lin 2008 has no weight in the meta-analysis, so we have not attempted to find information on baseline VAD rates."
    C  entered values: C=0  fmt 0%
[13] A="Pant 1996" | B="0.57 [0.37, 0.88]" | D="Rural Nepal" | F="Not reported" | H="Stevens et al. 2015" [note] | I="No information on baseline or control group rates of xerophthalmia or serum retinol concentrations available in Pant 1996. No serum retinol surveys from Nepal reported in WHO Global Prevalence of Vitamin A Deficiency 1995. We use the point estimate for the prevalence of VAD among preschool-aged children in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.062  fmt 0.0%
    E  entered values: E=1992
    G  entered values: G=0.47  fmt 0%
[14] A="Rahmathullah 1990" | B="0.46 [0.30, 0.71]" | D="Trichy district of Tamil Nadu, India" | E="Unclear" | F="Not reported" | H="Stevens et al. 2015" | I="No information on baseline or control group rates of xerophthalmia or serum retinol concentrations available in Rahmathullah 1990. Rahmathullah 1990 does not state when the trial took place, but we would guess it occurred in the late 1980s. We use the point estimate for the prevalence of VAD among preschool-aged children in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.063  fmt 0.0%
    G  entered values: G=0.47  fmt 0%
[15] A="Ross 1993 HEALTH" | B="0.30 [0.12, 0.74]" | D="Guinea savannah area of Ghana" | E="1990-1991" | H="Ross et al. 1993" [note] | I="Ross et al 1993 reports measuring serum retinol levels at baseline."
    C,F  entered values: C=0.021, F=0.007  fmt 0.0%
    G  =15.8%+57.6%   <- as written in G15  fmt 0%
        values: G=0.734
[16] A="Ross 1993 SURVIVAL" | B="0.81 [0.67, 0.97]" | D="Ghana" | E="1989-1991" | H="Ross et al. 1993" [note] | I="Ross et al 1993 reports measuring serum retinol levels at baseline."
    C,F  entered values: C=0.115, F=0.015  fmt 0.0%
    G  =14.4%+42.5%   <- as written in G16  fmt 0%
        values: G=0.569
[17] A="Sommer 1986" | B="0.73 [0.54, 1.00]" | D="Rural Indonesia" | E="1982-1984" | H="Sommer et al. 1986" [note] | I="We have not seen any data on rates of vitamin A deficiency in Indonesia in the early 1980s. Given a high rate of xerophthalmia, we roughly guess that VAD rates may have been around 60%."
    C,F  entered values: C=0.087, F=0.023  fmt 0.0%
    G  entered values: G=0.6  fmt 0%
[18] A="Venkatarao 1996" | B="0.37 [0.10, 1.37]" | D="India" | E="1991-1993" | F="Not reported" | H="Stevens et al. 2015" | I="No information on baseline or control group rates of xerophthalmia or serum retinol concentrations available in Venkatarao 1990. We use the point estimate for the prevalence of VAD among preschool-aged children in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.011  fmt 0.0%
    G  entered values: G=0.47  fmt 0%
[19] A="Vijayaraghavan 1990" | B="1.02 [0.57, 1.82]" | D="Rural India" | E="1987-1989" | F="Not reported" | H="Stevens et al. 2015" | I="No information on baseline or control group rates of xerophthalmia or serum retinol concentrations available in Vijayaraghavan 1990. We use the point estimate for the prevalence of VAD among preschool-aged children in South Asia in 1991 from Stevens et al. 2015 as our estimate."
    C  entered values: C=0.043  fmt 0.0%
    G  entered values: G=0.47  fmt 0%
[20] A="West 1991" | B="0.70 [0.56, 0.88]" | D="Rural Nepal" | E="1989-1990" | H="Stevens et al. 2015"
    C,F  entered values: C=0.105, F=0.03  fmt 0.0%
    G  =average(47%,78%)   <- as written in G20  fmt 0%
        values: G=0.625
[21] A="Overall"
    G  =sumproduct('Imdad 2017 - VAD prevalence est'!G2:G20,'Imdad 2017 - VAD prevalence est'!C2:C20)/sum('Imdad 2017 - VAD prevalence est'!C2:C20)   <- as written in G21  fmt 0.00%
        values: G=0.5891851852
[23] B="Notes:"
[24] B="Cells highlighted in green are direct VAD prevalence measures of trial participants."
```
