# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

The one spreadsheet this target cites is a target of its own.

Not included:

- https://docs.google.com/spreadsheets/d/1KFi1YrBzwXIgcs-Q_epufZKOWV2LgJ5PcrtBT0GyZHQ (Charity Entrepreneurship's "VAWG CEA"): not repeated here; its snapshot is in `targets/aim-violence-against-women`
