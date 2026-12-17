# Studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Notes: Many of the studies were identified from this meta-analysis of CCTs by the World Bank."
[3] A="NB: Effect sizes and coverage are reported in terms of full immunization coverage, since this was the outcome metric commonly reported across (virtually) all studies."
[4] A="Study, Year" | B="Journal" | C="Location" | D="RCT?" | E="Intervention" | F="Effect size (full immunization coverage)" | G="Control group coverage" | H="Size of incentive" | I="FIC definition" | J="# of visits required for FIC" | K="Incentive conditional on anything other than vaccination?" | L="Bundled?" | M="Qualitative impression of study quality"
[5] A="IDinsight 2022" | B="Unpublished" | C="Nigeria" | D="Yes" | E="CCT" | F="27pp" [note] | G="25% fully immunized" [note] | I="BCG, 3x Penta, 1x measles" [note] | K="No - caregiver just needs to get their kid vaccinated, and gets payments with each vaccine" | L="No" | M="High"
    H  entered values: H=11  fmt "$"#,##0
    J  entered values: J=5
[6] A="Chandir et al. 2022" | B="Lancet Discovery Science" | C="Pakistan" | D="Yes" | E="mCCT" | F="6pp" [note] | G="55.5% fully immunized" [note] | H="$4-$12" [note] | I="BCG, 3x Penta, 1x measles, PCV & OPV" [note] | K="No - caregiver just needs to get their kid vaccinated, and gets payments with each vaccine" [note] | L="Yes - but this is the cash-only effect" | M="High"
    J  entered values: J=5
[7] A="Banerjee et al. 2021" | B="NBER Working Paper" | C="India" | D="Yes" | E="mCCT" | F="5pp" [note] | G="39.7% fully immunized" [note] | H="$4-7" [note] | I="BCG, 3x Penta, 3x polio, 1x measles" [note] | K="No - caregiver just needs to get their kid vaccinated, and gets payments with each vaccine" [note] | L="Yes - but this is the cash-only effect" | M="High"
    J  entered values: J=5
[8] A="Banerjee et al. 2010" | B="BMJ" | C="India" | D="Yes" | E="In-kind transfer" | F="21pp" [note] | G="6% fully immunized" [note] | H="$7-10" [note] | I="BCG, 3x Penta, 3x polio, 1x measles" [note] | K="No - caregiver just needs to get their kid vaccinated, and gets payments with each vaccine" [note] | L="Yes - bundled with immunization camps - but this is the pure cash effect" | M="High"
    J  entered values: J=5
[9] A="Gibson et al. 2017" | B="Lancet Global Health" | C="Kenya" | D="Yes" | E="mCCT" | F="8pp" [note] | G="82% fully immunized" [note] | I="BCG, 3x Penta, 3x polio, 1x measles" [note] | K="No - caregiver just needs to get their kid vaccinated, though I think payments were only attached to the measles and penta vaccine" [note] | L="Yes - bundled with SMS messages" | M="High"
    H  entered values: H=9  fmt "$"#,##0
    J  entered values: J=5
[10] A="Robertson et al. 2013" | B="Lancet" | C="Zimbabwe" | D="Yes" | E="CCT" | F="1.8pp" [note] | G="75% fully immunized" [note] | I="BCG, 3x DPT, 1x measles" [note] | K="Yes - caregiver also required to get birth certificates, attend growth monitoring clinics, and be in school (if they had school-age kids)" [note] | L="Yes - CCTs for vaccines were bundled together with CCTs for other things" | M="High"
    H  entered values: H=154  fmt "$"#,##0
    J  entered values: J=5
[11] A="Cahyadi et al. 2020" | B="AEJ: Policy" | C="Indonesia" | D="Yes" | E="CCT" | F="4.8pp" [note] | G="78.6% fully immunized" [note] | H="$970 (average)" [note] | I:J="Unclear" | K="Yes - caregiver also required to gives kids vitamin A capsules and get them to growth monitoring check-ups" [note] | L="Yes - CCTs for vaccines were bundled together with CCTs for other things" | M="High"
[12] A="Kusama et al. 2017" | B="World Development" | C="Indonesia" | D="No" | E="CCT" | F="7.2pp" [note] | G="18% fully immunized" [note] | H="$280-$600" [note] | I="BCG, 3x DPT, 3x polio, 3x Hep B, 1x measles" [note] | K="No - caregiver gets a separate payment for vaccines, even though other behaviours are also incentivized" [note] | L="Yes - CCTs for vaccines were bundled together with CCTs for other things" | M="Medium"
    J  entered values: J=5
[13] A="von Haaren et al. 2020" | B="Working paper" | C="India" | D="No" | E="CCT" | F="5pp" [note] | G="59% fully immunized" [note] | I="BCG, 3x DPT, 3x polio" [note] | K="Yes - caregiver also required to gives kids IFA capsules and attend a nutrition and counselling session etc." [note] | L="Yes - CCTs for vaccines were bundled together with CCTs for other things" | M="Medium"
    H  entered values: H=41  fmt "$"#,##0
    J  entered values: J=4
[14] A="Adubra et al. 2019" | B="American Journal of Clinical Nutrition" | C="Mali" | D="Yes" | E="CCT" | F="1.3pp" [note] | G="82% fully immunized" [note] | I="BCG, 3x DPT, 3x polio, hep B, yellow fever, measles" [note] | K="No - caregiver gets a separate payment for vaccines, even though other behaviours are also incentivized" [note] | L="No" | M="Medium"
    H  entered values: H=12  fmt "$"#,##0
    J  entered values: J=45084  fmt m/d
[15] A="Morris et al. 2004" | B="Lancet" | C="Honduras" | D="Yes" | E="CCT" | F="3.4pp - measles and DTP" [note] | G="77% measles and DTP coverage" [note] | I:K="Unclear" | L="Yes - CCTs for vaccines were bundled together with CCTs for other things" | M="Medium"
    H  entered values: H=75  fmt "$"#,##0
[16] A="Barham and Maluccio 2009" | B="Journal of Health Economics" | C="Nicaragua" | D="No" | E="mCCT" | F="12pp" [note] | G="54% fully immunized" [note] | I="BCG, 3x DPT, 3x polio, 1x measles" [note] | K="No - behaviour technically not conditional on getting vaccinated" [note] | L="No" | M="Medium"
    H  entered values: H=296  fmt "$"#,##0
    J  entered values: J=5
[17] A="Gilligan et al. 2006" | B="International Food Policy" | C="Turkey" | D="No" | E="CCT" | F="13.6pp" [note] | G="43.8% fully immunized" [note] | I:K="Unclear" | L="Yes - CCTs for vaccines were bundled together with CCTs for other things" | M="Low"
    H  entered values: H=152  fmt "$"#,##0
[19] A="IV adjustment calculation"
[20] C="Notes"
[21] A="Prior about effect size given coverage (pp)" | C="From eyeballing the graph to the right, I think a sensible prior for the New Incentives RCT would have been a 16pp increase in FIC rates. This seems in keeping with (i) the range of effect sizes of studies conducted elsewhere and (ii) the relationship observed between effect size and baseline coverage"
    B  entered values: B=16
[22] A="Actual effect size (pp)" | C=""When using the strict definition of full immunization (BCG vaccine, Penta vaccine 1-3, Measles 1 vaccine), the likelihood of being fully immunized was 27 percentage points (95% CI: 23, 31, p-value < 0.001) higher among children in the treatment areas", IDi (2022), page 28"
    B  entered values: B=27
[23] A="Weight on RCT" | C="How much weight to put on the RCT vs. our prior is debatable, but I think we should be placing quite a lot of weight on the RCT result because (i) it is most directly relevant evaluation of the New Incentives program, and (ii) we had oversight of the implementation, data collection, and analysis process, so feel confident that this was a well-conducted trial."
    B  entered values: B=0.7  fmt 0%
[24] A="Weight on prior" | C="Calculation"
    B  =1-B23   <- as written in B24  fmt 0%
        values: B=0.3
[25] A="Updated estimate (pp)" | C="Calculation"
    B  =AVERAGE.WEIGHTED(B21,B24,B22,B23)   <- Google-only formula recovered from the export wrapper, as in B25; the stored result is all the export keeps  fmt 0
        values: B=23.7
[26] A="IV adjustment" | C="Calculation"
    B  =B25/B22   <- as written in B26  fmt 0%
        values: B=0.8777777778
```
