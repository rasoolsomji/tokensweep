# Target: Ambitious Impact, Road traffic safety CEAs (2022)

- **Publisher:** [Ambitious Impact](https://www.ambitiousimpact.com) (AIM, formerly Charity Entrepreneurship). The workbook is its work, copied here only so that it can be checked; see [`NOTICE.md`](../../../../NOTICE.md)
- **Source:** https://docs.google.com/spreadsheets/d/1pyJrEvdkiys81-DZ6nZSuxHJZzlD0mn9ncTvLxpsCa8
- **Snapshot:** exported as .xlsx on 2026-12-27; hash in `snapshot/meta.json`
- The model estimates the cost-effectiveness of a new charity that gets a road-safety law passed or improved. There are six cases, each in one country: seat belts (Egypt, Mexico), child restraints (Sudan), drink driving (Indonesia) and speed limits (Brazil, without and with speed bumps).
- It is linked from AIM's report "Road Traffic Safety" (January 2022, https://zenodo.org/records/22142595). Its layout is shared with `aim-tobacco-tax`.

## Orientation

| Tab | Role |
|---|---|
| Summary | Cost per DALY for each case. For four of them column I scales it to a country of 25 million people. The last rows hold typed results of two sister workbooks and a typed figure for an alcohol tax. |
| Seat belts - Improved law | Egypt. Its two charity costs (`B3:B4`) feed the five other cases. |
| Seat belts - New law | Mexico. Front and rear seats are calculated separately. |
| Child restraints - New law | Sudan. The government's cost includes buying child seats. |
| Drink driving - Improved law | Indonesia. |
| Speed limit-Improved law (witho | Brazil, without traffic calming. |
| Speed limits - Improved law (wi | Brazil, with speed bumps, at a cost to the government and with a lower probability of success. |
| Calculations | Wearing rates, cost of enforcement, cost of child seats and speed bumps, effect of a lower alcohol limit. Feeds all six cases. |
| Future growth rates | Pasted growth rates from the International Monetary Fund, 1980 to 2026, with the 2023 to 2026 average in column A. Each case looks up its country in it. |

**Output cells:** `Summary!C2:D7`, dollars per DALY averted, for the charity's cost alone (C) and with the government's cost (D). Use `--watch 'Summary!C2:D7'` with `recalc.py`.

## Things to know

- Lower is better. The cost per DALY counts health only, although the Summary heads it "per DALY equivalent". The economic benefit enters the benefit-cost ratios at the foot of each case.
- Each case has the same parts: inputs, a 50-year timeline, results. The number of input rows differs, so the same item is on a different row in each tab. Compare by label, not by row.
- The cost of enforcement (`Calculations!B14`) is worked out for Egypt and used in all six cases.
- Both Brazil cases have the same burden, speed limits and growth, typed in each tab.
- `Summary!C8:D9` are typed from the publisher's Egypt and Brazil sheets, which are both in `sources/`. `C11`, for an alcohol tax in an average country in Sub-Saharan Africa, is typed without a source; the publisher's model of that is the target `aim-alcohol-tax`.
- Some cell notes mention alcohol. They were carried over from an earlier model.
- `Seat belts - Improved law!B66:B67` repeat the labels of `B56:B57` with the economic benefit counted in. The Summary reads `B56:B57`.
- Three averages in Future growth rates (Lebanon, Syria and Venezuela) show `#DIV/0!`, because those countries have no forecast. No result reads them.
- `recalc.py` reproduces all 1,651 formulas exactly.
- `sources/` holds snapshots of three public spreadsheets. Four more that the workbook cites are not public; they are listed at the end of `sources/README.md` and are cited for wearing rates, child restraint use and the effect of a lower alcohol limit, in Calculations and in `Seat belts - Improved law!C17`. A typed value whose row cites one of those cannot be checked against its source: do not call it stale or mistyped on the ground that `whence.py` finds nothing.
