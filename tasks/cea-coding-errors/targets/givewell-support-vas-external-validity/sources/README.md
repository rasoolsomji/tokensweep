# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1KFBTpp-vB` | [Vitamin A deficiency and vitamin A fortification [2019]](https://docs.google.com/spreadsheets/d/1KFBTpp-vBZzBTq3dWz9pFku9JsDKPRTVIfYgb3C_4QU) | VAD where HKI works (or plans t (121), VAD in other countries in sub-S (72), Imdad 2017 - VAD prevalence est (183), WHO xerophthalmia prevalence cr (13), Sources (32). Links: gid 1901792181 is "Imdad 2017 - VAD prevalence est" | External validity!AG5 |
| `1o-9HAURCz` | [All Nigerian states - Final Model of VAD in Nigeria [public]](https://docs.google.com/spreadsheets/d/1o-9HAURCzXVJhDazZK0EixLLiwe0AmVo4jyBHDEpJe8) | Estimated adjustment and VAD ra (505), Nutrition and poverty data (607) | External validity!AA5, External validity!L5, External validity!M5, External validity!N5, External validity!O5, External validity!P5 and 9 more |
| `1ylj8FA-QA` | [VAS country-level vitamin a deficiency stress testing (public)](https://docs.google.com/spreadsheets/d/1ylj8FA-QA4yZBbikWXQ3gI1KS6ThEnkY2TtbN61DHFg) | VAD best guesses (38), VMNIS VAD survey data (37). Links: gid 1761793593 is "VAD best guesses" | External validity!AE5, External validity!AF5 |

Not included:

- https://docs.google.com/spreadsheets/d/1D61UmQfoRETwM0mq3jmXOgcLx-73y4Dkha_PLgx5mLM: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1ODMZueUbUZHaZAuvQgjgLs87WsfReAbJvI063vPuLvQ: could not be downloaded (HTTP Error 401: Unauthorized)
