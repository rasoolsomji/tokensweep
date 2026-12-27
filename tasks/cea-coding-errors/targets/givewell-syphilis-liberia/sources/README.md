# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `11gV817pXZ` | [Maternal syphilis Liberia program budget](https://docs.google.com/spreadsheets/d/11gV817pXZuQoWqO6BeCrtgXfxqXbZSVVHwnnP4mFSak) | Liberia (284) | Costs - optimistic!A1, Costs - pessimistic!A1 |
| `17ivGP0KAT` | [GiveWell CEA of Evidence Action technical assistance to Liberia for syphilis screening and treatment (public)](https://docs.google.com/spreadsheets/d/17ivGP0KATv32vfrUCLzXUuoerXAkMXKkciLv-B_WwE8) | Assumptions (211), Treatment effects (66), Benefits (372), Results (70), Benefits - pessimistic (327), Benefits - optimistic (327), Costs (435), Costs - pessimistic (410), Costs - optimistic (410). Links: gid 0 is "Assumptions" | Costs (March 2024)!B52, Results Overall!A5 |
| `1KlSzolcr1` | [GiveWell, EA maternal syphilis IV/EV adjustments (public)](https://docs.google.com/spreadsheets/d/1KlSzolcr1_6UO_n41qI9ugM-MnSWktafqhflBoo57Rg) | IV adjustments (47), Congenital syphilis results (25), EV adjustments (39) | Treatment effects!D18 |
| `1TWz3fVxCU` | [Reweighting of sentinel surveillance prevalence (public)](https://docs.google.com/spreadsheets/d/1TWz3fVxCUTKWakGFF9s0yiTNy-0lGMIf0nXnlU75L80) | Sheet1 (353). Links: gid 0 is "Sheet1" | Assumptions!E40 |
| `1Ybv7Nzo_-` | [[2020 external version] Global Fund Marginal Cost-Effectiveness](https://docs.google.com/spreadsheets/d/1Ybv7Nzo_-gkIe_y52wW2QiBpqxGZ28pf6D8kgRHdjoQ) | Result cost-effectiveness of GF (33), Global Fund units of value calc (12), Comparative cost-effectiveness  (93) | Results Overall!C26, Results Top-up!C25 |
| `1ZWoQhJwsS` | https://docs.google.com/spreadsheets/d/1ZWoQhJwsSkM01rvnDPrKd0wSG7aayK5RMiHdNAAKoL4 | Main calcs (240), Inputs (165). Links: gid 1266854728 is "Main calcs" | Results Overall!A39, Results Top-up!A38 |

Not included:

- https://docs.google.com/spreadsheets/d/18GWcVG5Z8XBJatiNcSITY2yFs_B9w3gzL9iCXEmaWIg: could not be downloaded (HTTP Error 401: Unauthorized)
