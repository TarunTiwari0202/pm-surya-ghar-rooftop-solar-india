PM Surya Ghar: Muft Bijli Yojana — analytics-ready dataset

Files
- pib_pm_surya_ghar_analytics_ready.csv: one row per State/UT plus the published total.

Source
- Press Information Bureau release ID 2204466, published 2025-12-16.
- The table reports progress as of 2025-12-09.
- Source URL: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2204466&reg=6&lang=1

Columns
- record_type: 'state' for State/UT rows; 'published_total' for the source's Total row. Filter to record_type == 'state' for state-level charts.
- serial_no: source table serial number.
- state_ut: normalized State/UT name; wrapped names have been joined.
- rts_installations_nos: RTS installations count as printed in the table. Blank where the source export did not provide a value.
- households_benefitted_nos: source table count.
- consumers_zero_electricity_bill_nos: source table count for consumers reported with zero energy charges.
- source_metric_4, source_metric_5, source_metric_6: source table's remaining numeric columns. Their multi-line headers are fragmented in the export, so these neutral names are used rather than guessing meanings. Verify against the original formatted annexure before interpreting or charting them.
- data_as_of, source_release_date, release_id: source metadata.

Data handling / cautions
- Indian digit-grouping commas were removed and values converted to integers for analysis.
- Blank cells are missing/not supplied in the exported source; '-' was also converted to missing. Neither is treated as zero.
- The source export has an apparent column omission/alignment issue for rows 20–36: RTS installation values are blank. They are left blank rather than shifting other metrics into that column.
- The published Total row is preserved as printed, but the source export's multi-line headers are damaged. Validate column labels and totals against the original PIB annexure before making official claims.
- Do not sum the published_total row together with state rows.

Quick pandas example
  import pandas as pd
  df = pd.read_csv('pib_pm_surya_ghar_analytics_ready.csv')
  states = df.query("record_type == 'state'")
  states.plot(kind='bar', x='state_ut', y='households_benefitted_nos', legend=False)
