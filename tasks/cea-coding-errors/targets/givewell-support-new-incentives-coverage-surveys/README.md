# Target: GiveWell's analysis of vaccination coverage found in New Incentives' coverage surveys [November 2024]

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1zPm8-bC2ku2pNeJxxvC1MmzAfrUrPjm7103B6GhINxc
- **Snapshot:** exported as .xlsx on 2026-12-17 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Vaccination coverage found in New Incentives' coverage surveys, by state and by cohort, and an adjustment for self-reporting based on BCG scars.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| New Incentives | `Inputs!N42`, `Inputs!AM42` | 12 | `Coverage by cohort!W43` |
| New Incentives | `Inputs!I48` | 0.5521 | `Coverage by state!H5` |
| New Incentives | `Inputs!J48` | 0.7284 | `Coverage by state!S5` |
| New Incentives | `Inputs!K48` | 0.6074 | `Coverage by state!U5` |
| New Incentives | `Inputs!L48` | 0.6377 | `Self-report bias!D22`, `Coverage by cohort!D20` and 1 more |
| New Incentives | `Inputs!M48` | 0.6149 | `Coverage by state!W5` |
| New Incentives | `Inputs!N48` | 0.4236 | `Coverage by state!X5` |
| New Incentives | `Inputs!O48` | 0.4004 | `Coverage by state!Y5` |
| New Incentives | `Inputs!P48` | 0.3495 | `Coverage by state!AK5`, `Coverage by state!AM9` |
| New Incentives | `Inputs!S48` | 0.8902 | `Coverage by state!E5` |
| New Incentives | `Inputs!AG48` | 0.77 | `Coverage by state!V5`, `Coverage by cohort!O31` and 6 more |
| New Incentives | `Inputs!AL48` | 0.6645 | `Coverage by state!AD5` |
| New Incentives | `Inputs!AM48` | 0.616 | `Self-report bias!D47`, `Coverage by cohort!D43` and 2 more |
| New Incentives | `Inputs!AN48` | 0.7582 | `Self-report bias!D39`, `Coverage by cohort!D37` and 1 more |
| New Incentives | `Inputs!AU48` | 0.7636 | `Coverage by state!AL5` |
| New Incentives | `Inputs!AV48` | 0.6278 | `Coverage by state!AM5` |
| New Incentives | `Inputs!I49` | 0.4931 | `Coverage by state!H6` |
| New Incentives | `Inputs!J49` | 0.6764 | `Coverage by state!S6` |
| New Incentives | `Inputs!K49` | 0.572 | `Coverage by state!U6` |
| New Incentives | `Inputs!L49` | 0.5973 | `Coverage by cohort!E20`, `Coverage by cohort!R20` |
| New Incentives | `Inputs!M49` | 0.5621 | `Coverage by state!W6` |
| New Incentives | `Inputs!N49` | 0.3916 | `Coverage by state!X6` |
| New Incentives | `Inputs!O49` | 0.3379 | `Coverage by state!Y6` |
| New Incentives | `Inputs!P49` | 0.2712 | `Coverage by state!AK6` |
| New Incentives | `Inputs!Q49` | 0.1376 | `Coverage by state!AN6`, `Coverage by cohort!E8` and 3 more |
| New Incentives | `Inputs!S49` | 0.8611 | `Coverage by state!E6` |
| New Incentives | `Inputs!AG49` | 0.74 | `Coverage by state!V6`, `Coverage by cohort!K30` and 3 more |
| New Incentives | `Inputs!AL49` | 0.6285 | `Coverage by state!AD6` |
| New Incentives | `Inputs!AM49` | 0.5652 | `Coverage by cohort!E43`, `Coverage by cohort!R43` |
| New Incentives | `Inputs!AN49` | 0.751 | `Coverage by cohort!E37`, `Coverage by cohort!R37` |
| New Incentives | `Inputs!AU49` | 0.7279 | `Coverage by state!AL6` |
| New Incentives | `Inputs!AV49` | 0.5899 | `Coverage by state!AM6` |
| New Incentives | `Inputs!I50` | 0.4471 | `Coverage by state!H7` |
| New Incentives | `Inputs!J50` | 0.6332 | `Coverage by state!S7` |
| New Incentives | `Inputs!K50` | 0.5154 | `Coverage by state!U7` |
| New Incentives | `Inputs!L50` | 0.507 | `Coverage by cohort!F20`, `Coverage by cohort!S20` and 3 more |
| New Incentives | `Inputs!M50` | 0.4824 | `Coverage by state!W7` |
| New Incentives | `Inputs!N50` | 0.374 | `Coverage by state!X7`, `Coverage by state!U9` |
| New Incentives | `Inputs!O50` | 0.2428 | `Coverage by state!Y7` |
| New Incentives | `Inputs!P50` | 0.2598 | `Coverage by state!AK7`, `Coverage by cohort!E23` and 1 more |
| New Incentives | `Inputs!Q50` | 0.1256 | `Coverage by state!AN7`, `Coverage by cohort!F8` and 3 more |
| New Incentives | `Inputs!S50` | 0.7904 | `Coverage by state!E7` |
| New Incentives | `Inputs!AL50` | 0.5276 | `Coverage by state!AD7` |
| New Incentives | `Inputs!AM50` | 0.4625 | `Coverage by cohort!F43`, `Coverage by cohort!S43` |
| New Incentives | `Inputs!AN50` | 0.6535 | `Coverage by cohort!F37`, `Coverage by cohort!S37` |
| New Incentives | `Inputs!AU50` | 0.6596 | `Coverage by state!AL7` |
| New Incentives | `Inputs!AV50` | 0.4777 | `Coverage by state!AM7`, `Coverage by cohort!D5` |
| New Incentives | `Inputs!I51` | 0.354 | `Coverage by state!H8` |
| New Incentives | `Inputs!J51` | 0.5015 | `Coverage by state!S8` |
| New Incentives | `Inputs!K51` | 0.3966 | `Coverage by state!U8` |
| New Incentives | `Inputs!L51` | 0.4094 | `Coverage by cohort!G20`, `Coverage by cohort!T20` |
| New Incentives | `Inputs!M51` | 0.3687 | `Coverage by state!W8` |
| New Incentives | `Inputs!N51` | 0.2963 | `Coverage by state!X8` |
| New Incentives | `Inputs!O51` | 0.1543 | `Coverage by state!Y8` |
| New Incentives | `Inputs!P51` | 0.1881 | `Coverage by state!AK8` |
| New Incentives | `Inputs!Q51` | 0.0876 | `Coverage by state!AN8`, `Coverage by cohort!G8` and 3 more |
| New Incentives | `Inputs!S51` | 0.6962 | `Coverage by state!E8` |
| New Incentives | `Inputs!AL51` | 0.3906 | `Coverage by state!AD8` |
| New Incentives | `Inputs!AM51` | 0.3363 | `Coverage by cohort!G43`, `Coverage by cohort!T43` |
| New Incentives | `Inputs!AN51` | 0.4955 | `Coverage by cohort!G37`, `Coverage by cohort!T37` |
| New Incentives | `Inputs!AU51` | 0.5581 | `Coverage by state!AL8` |
| New Incentives | `Inputs!AV51` | 0.3791 | `Coverage by state!AM8` |
| New Incentives | `Inputs!I52` | 0.3526 | `Coverage by state!H9` |
| New Incentives | `Inputs!J52` | 0.4886 | `Coverage by state!S9` |
| New Incentives | `Inputs!K52` | 0.3738 | `Coverage by state!U9` |
| New Incentives | `Inputs!L52` | 0.323 | `Coverage by state!W9`, `Coverage by cohort!H20` and 2 more |
| New Incentives | `Inputs!M52` | 0.3228 | `Coverage by state!W9`, `Coverage by cohort!O34` |
| New Incentives | `Inputs!N52` | 0.2629 | `Coverage by state!X9` |
| New Incentives | `Inputs!O52` | 0.2326 | `Coverage by state!Y9` |
| New Incentives | `Inputs!P52` | 0.2126 | `Coverage by state!AK9` |
| New Incentives | `Inputs!Q52` | 0.1405 | `Coverage by state!AN9`, `Coverage by cohort!H8` and 3 more |
| New Incentives | `Inputs!S52` | 0.5884 | `Coverage by state!E9` |
| New Incentives | `Inputs!AL52` | 0.3553 | `Coverage by state!AD9` |
| New Incentives | `Inputs!AM52` | 0.308 | `Coverage by cohort!H43`, `Coverage by cohort!U43` |
| New Incentives | `Inputs!AN52` | 0.4466 | `Coverage by cohort!H37`, `Coverage by cohort!U37` |
| New Incentives | `Inputs!AU52` | 0.5086 | `Coverage by state!AL9` |
| New Incentives | `Inputs!AV52` | 0.3495 | `Coverage by state!AM9`, `Coverage by state!AK5` |
| New Incentives | `Inputs!H55` | 0.00059 | `Self-report bias!D48` |

**Output cells** (pass to `recalc.py --watch`): `Coverage by cohort!W43`, `Coverage by state!H5`, `Coverage by state!S5`, `Coverage by state!U5`, `Self-report bias!D22`, `Coverage by state!W5`, `Coverage by state!X5`, `Coverage by state!Y5`, `Coverage by state!AK5`, `Coverage by state!E5`, `Coverage by state!V5`, `Coverage by state!AD5`, `Self-report bias!D47`, `Self-report bias!D39`, `Coverage by state!AL5`, `Coverage by state!AM5`, `Coverage by state!H6`, `Coverage by state!S6`, `Coverage by state!U6`, `Coverage by cohort!E20`, `Coverage by state!W6`, `Coverage by state!X6`, `Coverage by state!Y6`, `Coverage by state!AK6`, `Coverage by state!AN6`, `Coverage by state!E6`, `Coverage by state!V6`, `Coverage by state!AD6`, `Coverage by cohort!E43`, `Coverage by cohort!E37`, `Coverage by state!AL6`, `Coverage by state!AM6`, `Coverage by state!H7`, `Coverage by state!S7`, `Coverage by state!U7`, `Coverage by cohort!F20`, `Coverage by state!W7`, `Coverage by state!X7`, `Coverage by state!Y7`, `Coverage by state!AK7`, `Coverage by state!AN7`, `Coverage by state!E7`, `Coverage by state!AD7`, `Coverage by cohort!F43`, `Coverage by cohort!F37`, `Coverage by state!AL7`, `Coverage by state!AM7`, `Coverage by state!H8`, `Coverage by state!S8`, `Coverage by state!U8`, `Coverage by cohort!G20`, `Coverage by state!W8`, `Coverage by state!X8`, `Coverage by state!Y8`, `Coverage by state!AK8`, `Coverage by state!AN8`, `Coverage by state!E8`, `Coverage by state!AD8`, `Coverage by cohort!G43`, `Coverage by cohort!G37`, `Coverage by state!AL8`, `Coverage by state!AM8`, `Coverage by state!H9`, `Coverage by state!S9`, `Coverage by state!U9`, `Coverage by state!W9`, `Coverage by state!X9`, `Coverage by state!Y9`, `Coverage by state!AK9`, `Coverage by state!AN9`, `Coverage by state!E9`, `Coverage by state!AD9`, `Coverage by cohort!H43`, `Coverage by cohort!H37`, `Coverage by state!AL9`, `Coverage by state!AM9`, `Self-report bias!D48`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Self-report bias | 184 formulas, 273 cells | Coverage by cohort |
| Coverage by state | 185 formulas, 265 cells | Coverage by cohort |
| Coverage by cohort | 800 formulas, 1,047 cells | Cohort Coverage NI |

Pasted data or text, no calculations: Cohort Coverage NI (4,160 cells).

## Things to know

- `Coverage by state` rows 5 to 9 hold coverage by vaccine for each state; the New Incentives model types them into `Inputs` rows 48 to 52. The columns for single cohorts (Kaduna cohort 17 and the Niger cohorts) come from `Coverage by cohort`.
- `Cohort Coverage NI` is New Incentives' data, pasted. Many formulas in `Coverage by cohort` select from it with Google's `QUERY`.
- `recalc.py` reproduces 725 of the 1,169 formulas exactly. The other 444 use Google's `QUERY`, which it does not evaluate; they keep their stored values.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
