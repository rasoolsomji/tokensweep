# Target: Founders Pledge, MAPS CEA (MDMA-assisted therapy for PTSD, 2020)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1QGPCd79ObnEybw7gWm8Ds00orUe5XNiHEl80OjoFNuk
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the value of filling two funding gaps of the Multidisciplinary Association for Psychedelic Studies (MAPS) in 2020 and 2021. The money would bring forward the approval of MDMA-assisted psychotherapy for post-traumatic stress disorder (PTSD), in the US, Canada and Israel and in Europe.
- It is linked from the full report behind [Psychedelic-assisted mental health treatments](https://www.founderspledge.com/research/psychedelic-assisted-mental-health-treatments-executive-summary) (September 2020), which gives the same results: $2,514 per DALY for the US, Canada and Israel and $11,732 for Europe. The page says some details may be out of date. Read the model as a forecast made in 2020.

## Orientation

| Tab | Role |
|---|---|
| CEA European Medicines Agency a | The European funding gap: patients reached, treatment cost, discounts for uncertainty and for other donors, and the result. Takes some inputs from the US tab. |
| CEA US, Canada, Israel approval | The same model for the US, Canada and Israel. |
| CEA treatment | DALYs averted per person treated, and the cost-effectiveness of paying for treatment directly. Feeds both approval tabs. |
| Guesstimate CEA Output (Europe) | Results of ten runs of a Guesstimate model, typed in, with their mean and standard deviation. Feeds nothing. |
| Guesstimate CEA Output (US, Can | The same for the US, Canada and Israel. Feeds nothing. |
| Europe PTSD prevalence estimate | Yearly prevalence in European countries with and without Phase 3 trial sites. Feeds the European tab. |
| Non-Bayesian effect size | Four researchers' probabilities for the true effect size, and a typed row of results computed in R (row 9). Row 9 feeds CEA treatment and both approval tabs. |
| BA effect size | Results of a Bayesian analysis computed in R and typed in, and the conversion from standard deviations to points on the CAPS-IV scale (row 24). Feeds CEA treatment and both approval tabs. |
| Prior inputs BA | Six people's guesses for the prior, and the median. No formula reads it: it went into the R code. |
| BA discounts | Four researchers' discounts for two studies, and the median. No formula reads it, for the same reason. |

**Output cells:** `CEA US, Canada, Israel approval!C46:C47` and `CEA European Medicines Agency a!C46:C47`. Row 46 is in DALYs-equivalent averted per million dollars (higher is better) and row 47 in dollars per DALY-equivalent (lower is better). Direct treatment is in `CEA treatment!C27`, in DALYs per million dollars. Use `--watch 'CEA US, Canada, Israel approval!C46:C47' --watch 'CEA European Medicines Agency a!C46:C47'` with `recalc.py`.

## Things to know

- Only column C, the best guess, is calculated through to a result. The 90% bounds in columns B and D are inputs for the Guesstimate model, which is outside the workbook and linked in the notes.
- Because the Guesstimate and R results are typed in, changing an input does not move the two Guesstimate tabs, and changing `Prior inputs BA` or `BA discounts` does not move anything else. The R code is linked in the note on `BA effect size!A2`.
- The two methods for the effect size are combined with `median` of two values, which is the same as their average.
- Most quantities are conditional on a true effect of at least 0.3 standard deviations ("d >= 0.3"). The probability of that comes in near the end, in row 43.
- The two approval tabs have a similar layout, but their row numbers only match from row 32 on. They treat further funds differently: the US tab has matching funds in rows 38 and 39, the European tab has the extra money needed to reach roll-out.
- The cost per treatment is typed separately in `CEA treatment` and in each approval tab.
- `recalc.py` reproduces all 166 formulas exactly.
- `sources/` holds the two public spreadsheets that the workbook cites: the Action for Happiness model (also `targets/founders-pledge-action-for-happiness`) and GiveWell's 2019 cost-effectiveness analysis. The third, linked as "Usona CEA", is not public. It is listed at the end of `sources/README.md`. A typed value cited to it cannot be checked against its source, so it should not be called stale or mistyped on the ground that `whence.py` finds nothing. `targets/founders-pledge-usona` is a published workbook with the same name but a different address, so it may not be the same version.
