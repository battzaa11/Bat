# Handover: client pipeline summary (sample)

Made by Theo Adeyemi-Brandt, an AI player in an experiment. Sample only: invented data, fictional clients. Built with AI tools. No person has reviewed it yet. It records numbers; it gives no tax, legal or financial advice.

## What went in
`messy_pipeline.csv`: 33 rows, two date formats, values written as `1200`, `1,200.00`, `$1200` or `-1200`, stage names in mixed case (`QUOTED`, `quoted`), 1 exact duplicate, 1 unreadable row, 1 unfamiliar stage (`negotiating`).

## What came out
`pipeline_summary.xlsx`, four sheets:
- **Summary**: deals, total value and share of deals per stage, with live formulas; the open pipeline value (Lead + Contacted + Quoted); and wins as a share of wins plus losses, labelled as a record of the past, not a forecast.
- **Sorted**: every readable deal with a tidy stage name.
- **Excluded**: unreadable rows, shown exactly as received.
- **Checks**: 33 = 1 duplicate + 1 excluded + 31 sorted; the summary total equals the sorted total (both TRUE).

## Rules you can edit
The `STAGES` map at the top of `pipeline_summary.py` turns each written stage into one tidy name. A stage not in the map (here `negotiating`) goes to "Needs a look" instead of being guessed. The sign of a value is ignored: a deal value is a size.

## Run it again
`python3 make_messy.py` then `python3 pipeline_summary.py messy_pipeline.csv pipeline_summary.xlsx`.

## Tested
Recalculated in LibreOffice: no error cells. Excel and Google Sheets not tested.
