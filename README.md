The US government paid $1.1 trillion in interest to its lenders in the 12 months to November 2026. That is $3 billion a day, and nearly three times as much as five years earlier. This dataset has the interest on the national debt for every month since May 2010, by kind of debt.

## What stands out

- **The bill has nearly tripled in five years**, from $388 billion in the year to November 2021 to $1,098 billion in the year to November 2026.
- **Short-term loans swing most.** Treasury bills, which run for up to a year, cost $4 billion in the 2021 budget year and $306 billion in 2024. In 2026 they cost $254 billion.
- **Longer loans are still catching up.** Interest on notes, which run for 2 to 10 years, rose by 17% in 2026, to $508 billion, even as bills got cheaper. There are more of them, and notes sold when rates were low are being replaced by dearer ones.
- **Counting what it pays itself, the total is $1.4 trillion.** The government also pays interest to its own funds, such as Social Security.

## Data

- `data/monthly.csv`: one row per month, with totals over 12 months.
- `data/yearly.csv`: one row per budget year (October to September) since 2010.

## Caveats

- **Two totals.** `to_lenders` is what goes to investors, foreign governments, savers and the Federal Reserve. `total` adds what the government pays to its own funds. Reports that quote $1.4 trillion mean the second. The split follows the type of debt, so it is not exact: government funds also hold a little ordinary debt, and some of the special debt for government funds counts as held by the public.
- **"Net interest" in the federal budget is close to `to_lenders` but not the same**: $1,052 billion in 2026. It leaves out most of what the government pays itself, and takes off interest it earns.
- **Interest as it builds up, not cash.** Interest to lenders counts in the month it is earned; interest to the government's own funds mostly when it is paid. Inflation-linked debt includes the rise in what is owed because of inflation.
- **Single months jump around**, above all in June and December, when the government pays its own funds. Use the 12-month totals to compare. In July 2012 the figure for own funds is far below zero (−$72 billion), because the Treasury collected $92 billion in premiums on new debt that month.
- **Not adjusted for inflation** or for the size of the economy.

## Source and licence

US Treasury, Fiscal Data, [Interest Expense on the Public Debt Outstanding](https://fiscaldata.treasury.gov/datasets/interest-expense-debt-outstanding/), figures to November 2026, retrieved 26 December 2026. [Free to use without restriction](https://fiscaldata.treasury.gov/api-documentation/#license-and-authorization). We added up the Treasury's 47 lines into eight kinds of debt.

See also [the average interest rate on US debt](https://datahub.io/core/us-debt-interest-rate), [US federal debt](https://datahub.io/core/us-federal-debt) and [US Treasury auctions](https://datahub.io/core/us-treasury-auctions).

## Upkeep

Updated monthly: the Treasury publishes in the first days of each month, with figures for the month before, and a job fetches and checks them. Figures quoted here and in the chart text are as of November 2026.
