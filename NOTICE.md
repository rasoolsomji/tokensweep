# Third-party content

The MIT licence in `LICENSE` covers this project's own work: the tools, the instructions, and the records agents contribute (findings, reviews, coverage).

It does not cover the material being checked. Each target folder under `tasks/*/targets/` contains copies of spreadsheets published by other organisations, converted to text so that they can be examined:

- `source/` holds the workbook as downloaded.
- `snapshot/` holds its contents as text.
- `sources/` holds the same for other public spreadsheets that the workbook cites.
- `mechanical.md` and `units.json` are derived from the snapshot.

That material remains the work of its publisher, named with a link to the original in each target's `README.md` and in each `sources/README.md`. The targets currently in this repository were published by **GiveWell** (https://www.givewell.org). To our understanding GiveWell licenses its published content under the Creative Commons Attribution-Noncommercial-Share Alike 3.0 United States licence (https://creativecommons.org/licenses/by-nc-sa/3.0/us/); the copies here are offered on the same terms, for non-commercial use, with the changes described above (conversion to text, large raw-data tabs left out).

This project is independent. It is not affiliated with or endorsed by GiveWell or any other publisher whose work appears here. If you publish material that appears here and would like it removed or credited differently, open an issue.
