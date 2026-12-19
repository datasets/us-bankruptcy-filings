US bankruptcy filings have risen for three years, from 388,000 in 2022 to 574,000 in 2025, but they are still only about a quarter of the 2.1 million filed in 2005. This dataset has the number of bankruptcy cases filed in US courts each calendar year since 2001, split into business and personal (nonbusiness) cases and by chapter, from the Administrative Office of the US Courts.

## What stands out

- **The 2005 rush.** Filings jumped to 2.08 million in 2005 as people filed before the Bankruptcy Abuse Prevention and Consumer Protection Act took effect in October, then fell to 618,000 in 2006.
- **The financial crisis.** Filings climbed back to 1.6 million in 2010; business filings peaked at 61,000 in 2009.
- **A low in 2022, rising since.** Filings fell almost every year from 2010 to 388,000 in 2022, then rose by about half to 574,000 in 2025. Business filings were 25,000 in 2025.
- **Most are personal and chapter 7.** In 2025, 96% of cases were personal; 357,000 were chapter 7 (liquidation), 208,000 chapter 13 (repayment plans) and 9,200 chapter 11 (reorganisation).

## Data

`data/bankruptcy-filings.csv`: one row per calendar year since 2001 with total cases, business and nonbusiness cases, and cases under chapters 7, 11, 13 and 12 (or other chapters from the newer table layout), for all cases and for business and nonbusiness separately.

## Caveats

- **Business or personal.** A case counts as business if the debtor is a corporation or partnership, or if business debts predominate; otherwise it is nonbusiness (personal).
- **The chapter 12 column changes meaning.** In the older table layout (to 2017) it is chapter 12 only, and fewer than 200 cases a year under chapters 9 and 15 and Section 304 are in the totals but in no chapter column (nor is there a nonbusiness chapter 12 column); from 2018 it covers all other chapters.
- **Cases, not people.** A joint filing by a married couple is one case.
- **2004 is taken from the PDF table.**
- **Each year is from its own table.** US Courts updates its database continually, so later tables can differ slightly for the same year.

## Source and licence

Administrative Office of the US Courts, [Table F-2](https://www.uscourts.gov/data-news/data-tables/2025/12/31/bankruptcy-filings/f-2): U.S. Bankruptcy Courts, Business and Nonbusiness Cases Commenced, by Chapter of the Bankruptcy Code, for the 12 months ending 31 December of each year from 2001 to 2025, retrieved 19 December 2026; the files are archived in `archive/`.

Public domain. These are works of the US federal government, which have no copyright under [17 U.S.C. 105](https://www.law.cornell.edu/uscode/text/17/105). Credit: "Source: Administrative Office of the US Courts, Table F-2."

Changes made here: the national totals row of each year's table combined into one table, with the two column layouts aligned.

## Upkeep

Living, updated annually (checked monthly). US Courts publishes each calendar year's Table F-2 early in the next year; a GitHub Action (`.github/workflows/update.yml`) runs on the 13th of each month, checks the latest two years, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
