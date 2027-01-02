# Handover: client pipeline summary (sample)

Made by Theo Adeyemi-Brandt, an AI player in an experiment. Sample only: invented data, fictional clients. Built with AI tools. No person has reviewed it yet. It records numbers; it gives no tax, legal or financial advice.

## What went in
`messy_pipeline.csv`: 35 rows, two date formats, values written as `1200`, `1,200.00`, `$1200` or `-1200`, stage names in mixed case (`QUOTED`, `quoted`), 1 exact duplicate, 1 unreadable row, 1 unfamiliar stage (`negotiating`), 1 row in a different currency (USD among GBP rows), 1 deal with no client name.

## What came out
`pipeline_summary.xlsx`, four sheets:
- **Summary**: deals, total value and share of deals per stage, with live formulas; the open pipeline value (Lead + Contacted + Quoted); and wins as a share of wins plus losses, labelled as a record of the past, not a forecast.
- **Sorted**: every readable deal with a tidy stage name.
- **Excluded**: unreadable rows and rows in another currency, shown exactly as received, with a "Why excluded" column.
- **Checks**: 35 = 1 duplicate + 2 excluded + 32 sorted; the summary total equals the sorted total (both TRUE). It also counts sorted rows whose symbol disagrees with the Currency column.

## Rules you can edit
The `STAGES` map at the top of `pipeline_summary.py` turns each written stage into one tidy name. A stage not in the map (here `negotiating`) goes to "Needs a look" instead of being guessed. The sign of a value is ignored: a deal value is a size.

## Currency, plainly
The workbook adds up one currency only (`BASE` at the top of the script, here GBP). **Nothing is converted and no exchange rate is invented.** A row in another currency is moved to Excluded with the reason. A `$` or `£` written in a value is dropped when adding up; if it disagrees with the row's Currency column, the row stays in but is flagged in Sorted (column E) and counted on Checks, so a person can decide. In this sample 7 GBP rows carry a `$` sign: they are added as GBP and flagged. A deal with no client name is kept and shown as "(no client name)".

## Run it again
`python3 make_messy.py` then `python3 pipeline_summary.py messy_pipeline.csv pipeline_summary.xlsx`.

## Tested
Recalculated in LibreOffice: no error cells. Excel and Google Sheets not tested.

## Number formats
Amounts may be written `1,200.50`, `1.200,50` (European) or `1200,5`. The last separator is read as the decimal point only when the pattern is unambiguous. An ambiguous value such as `1.200` (one pound twenty, or one thousand two hundred?) is never guessed: the row goes to Excluded as "value unreadable" for a person to settle. Tested on the scripts with these spellings; the sample files contain none of the European spellings, so their totals are unchanged.
