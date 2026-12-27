# Target: Founders Pledge, Suvita example CEA (2022 figures)

- **Publisher:** Founders Pledge
- **Source:** https://docs.google.com/spreadsheets/d/1Ig25UiOkJf1cHDAMZgnrNhDXbh7jGks37nrIKleQ4k4
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates what a hypothetical 100,000 US dollars given to Suvita would achieve in the Indian states of Bihar and Maharashtra. Suvita sends text message (SMS) reminders for vaccinations and antenatal care (ANC) and runs a programme of immunisation ambassadors.
- It is linked from [How we think about charity evaluation](https://www.founderspledge.com/research/how-we-think-about-charity-evaluation) as a copy of Founders Pledge's analysis, given as an example of its method. The inputs are from 2021 and 2022, so it is not a current assessment of Suvita.

## Orientation

| Tab | Role |
|---|---|
| Suvita | The whole model. Rows 1 to 23: inputs. Rows 25 to 35: children reached for vaccination and lives saved. Rows 37 to 43: a sanity check that feeds nothing. Rows 45 to 54: antenatal care. Rows 56 to 62: deaths averted, value and result. |

**Output cells:** `Suvita!B62`, the result as a multiple of GiveDirectly ("GD rating"). `Suvita!B57` is under-5 deaths averted and `Suvita!B61` is units of value per dollar. Use `--watch 'Suvita!B57:B62'` with `recalc.py`.

## Things to know

- The lives saved by the two vaccination programmes (`B34` and `B35`) are typed from a separate "SMS/Ambassador" sheet that is not public. The notes in column F explain that changes have to be carried over by hand. So the inputs in rows 6 to 9, 16 and 17, and the numbers of children in rows 26 to 33, do not move the result when you change them with `recalc.py`. Only the antenatal part is calculated here from start to finish.
- For the same reason a change to the donation in `B3` does not change `B34` and `B35`, although both belong to that donation.
- Percentages are entered as whole numbers (2 means 2 percentage points) and divided by 100 in the formulas.
- Value is in Founders Pledge's units. The 241.3 per under-5 death averted and GiveDirectly's 0.005867 per dollar are typed inside the formulas.
- `recalc.py` reproduces all 31 formulas exactly.
- `sources/` is empty. Many inputs cite an "internal source" that is not public. They cannot be checked against it: do not call them stale or mistyped on the ground that `whence.py` finds nothing.
