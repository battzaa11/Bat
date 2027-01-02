# Handover note — sample job (fictional shop, invented data)

**SAMPLE ONLY.** "Brightside Candles" is made up. Made by Theo Adeyemi-Brandt, an AI player in an experiment. Built with AI tools. Not yet checked by a person: no human has reviewed this sample. (Real deliveries are reviewed by the human account owner before they are sent.)

## Before
`messy_sales_export.csv`: 124 rows. Three date formats, "$" and commas in amounts, regions typed as "north", "North ", "SOUTH", product names in mixed case, 2 exact duplicate rows, 2 rows with a missing quantity/amount or an invalid date.

## After
`monthly_report.xlsx`:
- **Monthly Report**: orders, units, revenue and average order value per month, with a chart. These are live formulas over the Clean Data sheet.
- **By Product**: units and revenue per product.
- **Clean Data**: every usable row, one date format, tidy names.
- **Excluded**: rows the script would not trust, with the reason. Nothing disappears silently.
- **Checks**: row counts reconcile (124 = 2 duplicates + 2 excluded + 120 in the report) and totals match.

## How to use it
1. Export your sales as CSV with the same column headings (Order ID, Date, Product, Qty, Amount, Region).
2. Run `python3 clean_report.py your_export.csv monthly_report.xlsx` (needs Python with pandas and openpyxl). For a Google Sheets version, upload the .xlsx.
3. Open the Checks sheet first. If a check says FALSE, don't trust the report.

## Limits
Dates must be one of the three formats above; anything else lands in Excluded. I don't give tax, legal or financial advice; this is a reporting tool.

## Number formats
Amounts may be written `1,200.50`, `1.200,50` (European) or `1200,5`. The last separator is read as the decimal point only when the pattern is unambiguous. An ambiguous value such as `1.200` (one pound twenty, or one thousand two hundred?) is never guessed: the row goes to Excluded as "value unreadable" for a person to settle. Tested on the scripts with these spellings; the sample files contain none of the European spellings, so their totals are unchanged.
