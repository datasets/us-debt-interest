# Provenance

`interest_expense.csv.gz` (sha256 9406830b1b50942622075f1e7b55c79ffcbe99b36a16951d2f19e32150b6884e): every row of the table "Interest Expense on the Public Debt Outstanding" (six columns), from the Treasury's Fiscal Data service, https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/interest_expense . Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence (https://fiscaldata.treasury.gov/api-documentation/#license-and-authorization): "The data is offered free, without restriction, and available to copy, adapt, redistribute, or otherwise use for non-commercial or commercial purposes."

Changes made: the Treasury's 47 lines added up into eight kinds of debt (the list is in `scripts/build.py`); interest, discounts and premiums on the same kind of debt are added together; dollars turned into billions. The yearly file uses the Treasury's running total for the budget year in September. For 2010 that includes the months before May 2010, which the monthly table doesn't have.
