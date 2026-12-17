# Target: GiveWell, Helen Keller Intl cost per supplement, 2024 v2 (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1pRFiPGPqKOgY14MNgHWbKbCXDE7J4rYifS6pasfPbjw
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Helen Keller Intl's cost per child per round of vitamin A supplementation in each country and Nigerian state where it works, and the share of the costs paid by each contributor. The vitamin A model's cost inputs for those locations (`Inputs` rows 11 to 18) come from `Summary`.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| vitamin A | `Inputs!J11` | 0.74 | `Summary!D18`, `Cameroon!C36` and 2 more |
| vitamin A | `Inputs!L11`, `Inputs!AK11` | 0.68 | `Summary!AE18`, `Summary!F18` and 6 more |
| vitamin A | `Inputs!P11` | 0.63 | `Summary!J18`, `Niger!C36` |
| vitamin A | `Inputs!X11` | 0.72 | `Summary!R18`, `Ekiti!C36` and 3 more |
| vitamin A | `Inputs!AA11` | 0.67 | `Summary!U18`, `Nasarawa!C36` and 1 more |
| vitamin A | `Inputs!P12` | 0.17 | `Summary!J19`, `Summary!Z10` and 5 more |
| vitamin A | `Inputs!AA12` | 0.13 | `Summary!U19`, `Nasarawa!C37` and 2 more |
| vitamin A | `Inputs!I14` | 0.15 | `Summary!C21`, `Cote dIvoire!C32` and 4 more |
| vitamin A | `Inputs!I18` | 1.5410928 | `Summary!C13`, `Summary!C17` |
| vitamin A | `Inputs!J18` | 1.1662827 | `Summary!D13`, `Summary!D17` |
| vitamin A | `Inputs!K18` | 0.86052252 | `Summary!E13`, `Summary!E17` |
| vitamin A | `Inputs!L18` | 0.56816097 | `Summary!F13`, `Summary!F17` |
| vitamin A | `Inputs!M18` | 1.3611689 | `Summary!G13`, `Summary!G17` |
| vitamin A | `Inputs!N18` | 0.82897486 | `Summary!H13`, `Summary!H17` |
| vitamin A | `Inputs!O18` | 0.87228985 | `Summary!I13`, `Summary!I17` |
| vitamin A | `Inputs!P18` | 0.4866139 | `Summary!J13`, `Summary!J17` |
| vitamin A | `Inputs!Q18` | 0.75765352 | `Summary!K13`, `Summary!K17` |
| vitamin A | `Inputs!R18` | 0.73 | `Summary!L13`, `Summary!L17` and 2 more |
| vitamin A | `Inputs!T18` | 0.78745379 | `Summary!N13`, `Summary!N17` |
| vitamin A | `Inputs!V18` | 0.93891566 | `Summary!P13`, `Summary!P17` |
| vitamin A | `Inputs!AA18` | 0.58539705 | `Summary!U13`, `Summary!U17` |
| vitamin A | `Inputs!AE18` | 0.84051992 | `Summary!Y13`, `Summary!Y17` |
| vitamin A | `Inputs!AF18` | 0.58680213 | `Summary!Z13`, `Summary!Z17` |
| vitamin A | `Inputs!AG18` | 0.64547839 | `Summary!AA13`, `Summary!AA17` |
| vitamin A | `Inputs!AH18` | 0.70776974 | `Summary!AB13`, `Summary!AB17` |
| vitamin A | `Inputs!AI18` | 0.72305442 | `Summary!AC13`, `Summary!AC17` |
| vitamin A | `Inputs!AJ18` | 0.74286914 | `Summary!AD13`, `Summary!AD17` |
| vitamin A | `Inputs!AK18` | 0.61302064 | `Summary!AE13`, `Summary!AE17` |

**Output cells** (pass to `recalc.py --watch`): `Summary!D18`, `Summary!AE18`, `Summary!J18`, `Summary!R18`, `Summary!U18`, `Summary!J19`, `Summary!U19`, `Summary!C21`, `Summary!C13`, `Summary!D13`, `Summary!E13`, `Summary!F13`, `Summary!G13`, `Summary!H13`, `Summary!I13`, `Summary!J13`, `Summary!K13`, `Summary!L13`, `Summary!N13`, `Summary!P13`, `Summary!U13`, `Summary!Y13`, `Summary!Z13`, `Summary!AA13`, `Summary!AB13`, `Summary!AC13`, `Summary!AD13`, `Summary!AE13`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Summary | 373 formulas, 542 cells | Forward-looking adjustment (202, Burkina Faso, Cameroon, Cote dIvoire, DRC, Guinea, Madagascar, Mali, Niger, Nigeria (national), Adamawa, Akwa Ibom, Benue, Ebonyi, Ekiti, Nasarawa, Taraba, FCT (Abuja) |
| Forward-looking adjustment (202 | 314 formulas, 417 cells | Helen Keller spending, Burkina Faso, Cameroon, Cote dIvoire, DRC, Guinea, Mali, Niger, Adamawa, Benue, Ebonyi, Nasarawa, Taraba |
| Helen Keller spending | 298 formulas, 1,415 cells | Supplements delivered |
| Supplements delivered | 840 formulas, 2,099 cells | Calcs for Supplements Delivered |
| Budgets of other organizations | 27 formulas, 291 cells | - |
| Burkina Faso | 50 formulas, 170 cells | Helen Keller spending, Supplements delivered, Budgets of other organizations, Inflation adjustment |
| Cameroon | 22 formulas, 93 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Cote dIvoire | 22 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| DRC | 22 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Guinea | 22 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Madagascar | 19 formulas, 93 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Mali | 22 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Niger | 22 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Nigeria (national) | 22 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Adamawa | 20 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Akwa Ibom | 18 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Benue | 20 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Ebonyi | 20 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Ekiti | 18 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Nasarawa | 20 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Taraba | 20 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| FCT (Abuja) | 20 formulas, 89 cells | Helen Keller spending, Supplements delivered, Inflation adjustment |
| Inflation adjustment | 3 formulas, 503 cells | - |
| Calcs for Supplements Delivered | 6 formulas, 1,254 cells | - |

## Things to know

- One tab per location, all on the same template (Burkina Faso to FCT (Abuja)). `Summary` gathers them: row 13 (repeated in row 17) is the cost per supplement and rows 18 to 22 the shares of costs paid by each contributor. The same row in another location tab is the natural comparison.
- `Helen Keller spending`, `Supplements delivered` and `Budgets of other organizations` hold figures from Helen Keller Intl and other funders, with GiveWell's calculations added.
- The model's costs for Angola, Chad, Togo and Uganda come from Nutrition International's workbooks, not from this one.
- `recalc.py` reproduces 2,238 of the 2,240 formulas exactly. The other 2 (`Supplements delivered!H293` and `H296`) apply `ISTEXT` to a whole range inside `IF`, which it does not evaluate; they keep their stored values.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
