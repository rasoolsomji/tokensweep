# Target: GiveWell's projection of Malaria Consortium's cost per SMC cycle administered in Uganda in 2025-2026 (April 2025) (public)

- **Publisher:** GiveWell
- **Source:** https://docs.google.com/spreadsheets/d/1ChmOSTq5sKZ13EG1zvyIo1NEQwG5BxLV-fq-KJ2B43Y
- **Snapshot:** exported as .xlsx on 2026-12-12 and kept as text; hash in `snapshot/meta.json`
- **Kind:** supporting workbook. A model copies numbers from it by hand. Read "Supporting workbooks" in `TASK.md`.

Malaria Consortium budget and coverage figures turned into a cost per chemoprevention cycle and a split of who pays. The `Source ...` tabs are pasted budgets to which GiveWell has added its own columns and totals; the analysis tab pulls from them. Covers Uganda, 2025 and 2026.

## Where it is used

Found by matching the typed numbers on the model rows that cite this workbook against its cells. A match on a round number may be a coincidence.

| Model | Model cell | Typed there | Matches here |
|---|---|---|---|
| chemoprevention | `Inputs!AB16` | 2.2566019 | `Uganda analysis (2026)!F29` |

**Output cells** (pass to `recalc.py --watch`): `Uganda analysis (2026)!F29`.

## Tabs

| Tab | Contents | Reads from |
|---|---|---|
| Uganda analysis (2026) | 19 formulas, 64 cells | Coverage Analysis, Source Uganda 2026 costs |
| Uganda analysis (2025) | 17 formulas, 58 cells | Coverage Analysis, Source Uganda 2025 costs |
| Coverage Analysis | 114 formulas, 157 cells | Source 2023 Coverage |
| Source 2023 costs | 130 formulas, 738 cells | - |
| Source Uganda 2025 costs | 122 formulas, 685 cells | - |
| Source Uganda 2026 costs | 120 formulas, 685 cells | - |

Pasted data or text, no calculations: Source 2023 Coverage (1,024 cells).

## Things to know

- The pasted 2023 country costs tab is a near copy of the one in `givewell-support-smc-cost-2023` (a few cells differ). `compare.py` works within one target only, so read the two side by side with `rows.py` if a line looks odd.
- The model takes its cost per cycle from this April 2025 version, but its cost shares match an earlier version (`targets/givewell-smc/sources/1UmQhCtO8P`).
- `recalc.py` reproduces all 522 formulas exactly.
- `sources/` holds snapshots of the public spreadsheets this workbook cites.
