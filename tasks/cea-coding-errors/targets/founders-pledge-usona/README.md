# Target: Founders Pledge, Usona CEA (psilocybin-assisted therapy for depression, 2020)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1xDLJujVJNWORmSRY7aaY8N_6qFra176zKcSE0HM54Xo
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the value of filling the Usona Institute's funding gap by the end of 2020. The money would bring forward the approval in the US of psilocybin-assisted therapy for major depressive disorder (MDD).
- It is linked from the full report behind [Psychedelic-assisted mental health treatments](https://www.founderspledge.com/research/psychedelic-assisted-mental-health-treatments-executive-summary) (September 2020), which gives the same result: $2,012 per DALY. The page says some details may be out of date. Read the model as a forecast made in 2020. `targets/founders-pledge-maps` is its sibling, from the same report.

## Orientation

| Tab | Role |
|---|---|
| CEA FDA approval | The model: patients reached, treatment cost, discounts for uncertainty and for other donors, and the result. |
| CEA treatment | DALYs averted per person treated, and the cost-effectiveness of paying for treatment directly. Feeds CEA FDA approval. |
| Guesstimate CEA Output | Results of ten runs of a Guesstimate model, typed in, with their mean and standard deviation. Feeds nothing. |
| Non-Bayesian effect size | Four researchers' probabilities for the true effect size, and a typed row of results computed in R (row 9). Row 9 feeds CEA treatment and CEA FDA approval. |
| Bayesian effect size | Results of a Bayesian analysis computed in R and typed in, and the conversion from standard deviations to points on the HAM-D scale (row 25). Feeds CEA treatment and CEA FDA approval. |
| Prior inputs BA | Seven people's guesses for the prior, and the median. No formula reads it: it went into the R code. |
| BA discounts | Four researchers' discounts for two studies, and the median. No formula reads it, for the same reason. |

**Output cells:** `CEA FDA approval!C42:C43`. C42 is in DALYs-equivalent averted per million dollars (higher is better) and C43 in dollars per DALY-equivalent (lower is better). Direct treatment is in `CEA treatment!C20`, in DALYs per million dollars. Use `--watch 'CEA FDA approval!C42:C43'` with `recalc.py`.

## Things to know

- Only column C, the best guess, is calculated through to a result. The 90% bounds in columns B and D are inputs for the Guesstimate model, which is outside the workbook and linked in the notes.
- Because the Guesstimate and R results are typed in, changing an input does not move `Guesstimate CEA Output`, and changing `Prior inputs BA` or `BA discounts` does not move anything else. The R code is linked in the note on `Bayesian effect size!A2`.
- The two methods for the effect size are combined with `median` of two values, which is the same as their average.
- Most quantities are conditional on a true effect of at least 0.3 standard deviations ("d >= 0.3"). The probability of that comes in near the end, in row 39.
- The cost per treatment is typed separately in `CEA treatment` and `CEA FDA approval`.
- `recalc.py` reproduces all 89 formulas exactly.
- `sources/` holds the two public spreadsheets that the workbook cites: the Action for Happiness model (also `targets/founders-pledge-action-for-happiness`) and GiveWell's 2019 cost-effectiveness analysis. The third, linked as "MAPS CEA", is not public. It is listed at the end of `sources/README.md`. A typed value cited to it cannot be checked against its source, so it should not be called stale or mistyped on the ground that `whence.py` finds nothing. `targets/founders-pledge-maps` is a published workbook with the same name but a different address, so it may not be the same version.
