# Target: Founders Pledge, AfH CEA (Action for Happiness, 2019 to 2020)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1AVbQ4uV18A8DbFQACCI6vkqWBNYlKWpIIMyZDzKLkcM
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what it costs to improve mental health by funding a scale-up of the course run by Action for Happiness, a UK charity. It starts from the results of one trial.
- It is linked from Founders Pledge's [report on Action for Happiness](https://www.founderspledge.com/downloads/fp-action-for-happiness) (PDF). Founders Pledge's own summary page, updated in November 2022, says the report was last updated in 2020 and refers to outdated programmes. The exchange rate in the model is that of 1 December 2019. Read it as a judgement of that time.

## Orientation

| Tab | Role |
|---|---|
| Main CEA | The model: benefits per participant (rows 3 to 14), extra participants (17 to 26), cost of the scale-up and discounts (29 to 36), and the results (38 to 41). |
| Output of BA | Turns effect sizes (standard deviations) into points on each scale: the prior, the discounted Bayesian estimate and the study taken at face value. Feeds Main CEA. |
| Subjective CEA inputs | Guesses by two researchers (AG and SH) for retention and discounts, and the median of the two, which Main CEA uses. |
| Discounting Bayesian update | Discounts for weaknesses of the study, applied to the Bayesian estimate. Feeds Output of BA. |
| Bayesian update | Combines the study result with the prior. Feeds Discounting Bayesian update. |
| Hyperparameters of prior | Mean and standard deviation of the prior: the median of two methods by two researchers. Feeds Bayesian update, Discounting Bayesian update and Output of BA. |
| Hyperparameters of prior Method | Method 1 for the prior: probabilities given to multiples of the effect size of another programme, Enhance. Feeds Hyperparameters of prior. |
| Sheet12 | Method 2 for the prior: quartiles guessed by each researcher. Feeds Hyperparameters of prior. |
| Total discount calculations | Combines the separate discounts into one. Reads them from Discounting Bayesian update and returns the total there. |

**Output cells:** `Main CEA!B38:E41`, all in US dollars: cost per DALY-equivalent averted (row 38), per year of severe major depressive disorder prevented (39), per happiness point-year (40) and per life satisfaction point-year (41). Use `--watch 'Main CEA!B38:E41'` with `recalc.py`.

## Things to know

- In `Main CEA`, columns B, C and D are the conservative, best guess and optimistic estimates. Column E is set up to be comparable with the StrongMinds model in `targets/founders-pledge-womens-empowerment` and is not a fourth scenario. An input that is the same for all is entered in column C.
- The conservative column uses the prior alone, the best guess the discounted Bayesian estimate, and the optimistic column and column E the study at face value.
- Depression (PHQ-9) is a score where lower is better, so its effect sizes are negative until `Main CEA` row 3 turns the sign. Happiness and life satisfaction ("LS") are positive.
- `Discounting Bayesian update` and `Total discount calculations` read each other. This is not a loop: the separate discounts go one way and the total comes back.
- With two researchers, `median` gives the same as the average, so the heading "Average" on a `median` formula makes no difference.
- The study's effect sizes are typed twice, in `Output of BA` column G and `Bayesian update` column B. To test a change, set both.
- The standard deviations in `Sheet12!M2:N4` were solved outside the sheet, as their notes explain, and are typed in.
- The participant numbers cite the charity's own growth model, which is not included.
- `recalc.py` reproduces all 324 formulas exactly.
- `sources/` is empty: the workbook cites no public spreadsheets. The models in `targets/founders-pledge-maps` and `targets/founders-pledge-usona` cite this one.
