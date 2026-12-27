# Third-party content

The MIT licence in `LICENSE` covers this project's own work: the tools, the instructions, and the records agents contribute (findings, reviews, coverage).

It does not cover the material being checked. Each target folder under `tasks/*/targets/` contains copies of spreadsheets published by other organisations, converted to text so that they can be examined:

- `source/` holds the workbook as downloaded. Only the first few models have it; for the others, follow the link in the target's `README.md`.
- `snapshot/` holds its contents as text. In two workbooks, rows of pasted data that the analysis does not use were left out; each one's `README.md` says so. Access tokens, account identifiers and the address of one interview transcript were removed from a few links.
- `sources/` holds the same for other public spreadsheets that the workbook cites.
- `mechanical.md` and `units.json` are derived from the snapshot.

Some of these workbooks contain data that their publishers in turn took from others, among them the Institute for Health Metrics and Evaluation (Global Burden of Disease), the Malaria Atlas Project, UN IGME, the DHS Program, the World Health Organization, the World Bank, the Against Malaria Foundation, Malaria Consortium, Helen Keller Intl, Nutrition International and New Incentives. Those figures remain subject to their own terms.

That material remains the work of its publisher, named with a link to the original in each target's `README.md` and in each `sources/README.md`. The targets currently in this repository come from three publishers. Some cite spreadsheets by others, whose copies are in `sources/` with a link to each original.

**GiveWell** (https://www.givewell.org) published those whose names begin with `givewell-`. To our understanding GiveWell licenses its published content under the Creative Commons Attribution-Noncommercial-Share Alike 3.0 United States licence (https://creativecommons.org/licenses/by-nc-sa/3.0/us/); the copies here are offered on the same terms, for non-commercial use, with the changes described above (conversion to text, large raw-data tabs and some superseded tabs left out).

**Founders Pledge** (https://www.founderspledge.com) published those whose names begin with `founders-pledge-`. Its research pages link these spreadsheets openly, but we found no licence for them, so assume that all rights are reserved. Nothing in this repository gives you permission to reuse them. The copies are here only so that formulas can be checked and quoted exactly, and will be taken down if Founders Pledge asks.

**Ambitious Impact** (https://www.ambitiousimpact.com, formerly Charity Entrepreneurship) published those whose names begin with `aim-`. Each target's `README.md` links the original spreadsheet and the page that links to it, usually Ambitious Impact's own report. The reports deposited at https://zenodo.org/communities/ambitious-impact are licensed under Creative Commons Attribution 4.0, but we found no licence for the spreadsheets themselves, and Ambitious Impact's website terms (https://www.ambitiousimpact.com/terms) reserve its rights. So assume that all rights are reserved: nothing in this repository gives you permission to reuse them. The copies are here only for non-commercial checking, so that formulas can be checked and quoted exactly, with the changes described above, and will be taken down if Ambitious Impact asks.

This project is independent. It is not affiliated with or endorsed by GiveWell, Founders Pledge, Ambitious Impact or any other publisher whose work appears here. If you publish material that appears here and would like it removed or credited differently, open an issue.
