# Notes: Non-Bayesian effect size

- **A1**: Goldberg et al. 2020 is a meta-analysis of studies on psilocybin as a treatment for depression and anxiety. As explained in the report, there are strong reasons to think that even meta-analyses overstate the effect sizes of interventions, compared to high-quality, large sample studies. We provide estimates for the probability that the true effect size is between 25*n% and 25*(n+1)% of the depression effect size reported in Goldberg et al. 2020, for n = 0, 1, 2, 3.
- **F1**: We use these probability to approximate a probability distribution for the effect size, computed in R: these probabilities define 5 points of the CDF, we interpolate an increasing cubic between these points to approximate the continuous CDF, from which we derive the PDF.
- **A6**: This mean calculated using the mid-points of the 'buckets'. The actual means of the PDFs computed in R differ slightly.
- **B8**: The calculations in this table from column B onward were computed in R. The code can be found here: https://github.com/aidangoth/Founders-Pledge-Psychedelic-assisted-Mental-Health-Treatments
- **A9**: Goldberg et al. 2020 reports a controlled effect size of 0.83 (N=97).
