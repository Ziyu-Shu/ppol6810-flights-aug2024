# August 2024 in U.S. Skies

A Quarto website for the PPOL 6810 (Relational Database Systems & SQL) mini-project at Georgetown University.

It tells a data story about 619,025 U.S. domestic flights from August 2024 (BTS Reporting Carrier On-Time Performance), loaded into MySQL on AWS RDS and analyzed with SQL.

- `index.qmd`: the story and charts
- `pipeline.qmd`: how the data was loaded (star schema, EC2, `mysqlimport`)
- `sql.qmd`: the SQL queries and their results
- `viz.py`: shared data loading and chart styling

The charts read the query-result CSVs and the `.sql` file from the parent folder (not included in this repository).
