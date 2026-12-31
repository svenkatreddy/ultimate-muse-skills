---
name: data-cleanup
description: Clean, check and summarize spreadsheets, CSV files and messy data without quietly changing the numbers. Use for exports, lists, reports and data that came from somewhere else.
---

# Data cleanup

Data from elsewhere is guilty until checked.

## Before touching anything

1. Keep the original file untouched. Work on a copy, and say
   where the copy is.
2. Count rows, columns and blanks. Look at the first rows and
   the weird rows: totals mixed into data, headers repeated,
   dates in three formats.
3. Check for duplicates, missing values and values that
   cannot be right for this domain: negative ages, dates
   before the business existed. Zero prices and future dates
   are valid in some data, so plausibility rules come from
   the domain, not from habit.

## Cleaning

- One rule at a time, written down: trimmed spaces, dates to
  one format, duplicates removed by which key.
- Never silently drop rows. Report how many went and why.
- Money and counts get reconciled: totals before, totals
  after, difference explained.
- A cleaned file ships with its rules, so the next export can
  be cleaned the same way.

## Summarizing

Answer the question asked, with the numbers that support it.
Say what the data cannot tell you. A chart with no source
note is decoration.
