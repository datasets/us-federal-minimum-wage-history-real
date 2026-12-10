# Independent fact-check packet

Public release is pending an independent reviewer. No repository has been created or published by the writer.

## Striking number

README: “The federal floor lost about 36% of its purchasing power between July 2009 and October 2026. Keeping the last increase's buying power would require about $11.40 an hour in October 2026, instead of $7.25.”

Recompute directly from `data/cpi-monthly.csv`: July 2009 CPI = 215.351; October 2026 CPI = 337.511. Buying-power loss = `100 × (1 − 215.351 / 337.511)` = **36.194375887008135%**. Required dollar floor = `7.25 × 337.511 / 215.351` = **11.3626347219191**. The first is a loss of purchasing power, not a price inflation rate; the percentage increase required to catch up uses a different denominator.

## Other checks for the story

- February 1968 nominal rate = $1.60; CPI = 34.2. Real October 2026 dollars = `1.60 × 337.511 / 34.2` = **15.789988304093566**. Today's rate is **54.084829827768566% below** that peak; it is not correct to say the old peak was 54% above today's level.
- Current spell from July 24, 2009 to December 10, 2026 = **6,348 days**. Previous longest (September 1, 1997–July 24, 2007) = **3,613 days**. These are date intervals, not a claim about CPI coverage.
- Source history has **23** rate changes including initial enactment. Monthly derived file has **1,057** rows, October 1938–October 2026. CPI file has **1,366** month rows with **one missing value**, October 2025. All dependent price-adjusted fields are blank that month.
- Before 1978 the nominal series is explicitly DOL's **1938 Act** coverage column. It must not be described as applying equally to all workers through history. State/local floors and actual earnings are not represented.
- Real values use month-end statutory wage and monthly CPI; this is not an annual-average reconstruction. In July 2009 the new rate applied from July 24, not from July 1. The month is used as the price reference for that increase.
- An internal scan finds December 1949 as the last pre-current-spell month at or below today's purchasing power. This is intentionally omitted from the story, owing to changed coverage and limited added reader value.

## Evidence and reproduction

`archive/dol-history.html` is the primary DOL effective-date table; `archive/dol-faq.html` confirms the current rate. `archive/cpi-fred.html` is FRED's official mirror of BLS CPIAUCNS, metadata last updated November 10, 2026, through October 2026. The first 1,000 observations are an HTML table; the remainder is in its `extra-rows` data block. The build parses both and retains the missing-value marker as a blank cell.

Run `python3 scripts/build.py` to regenerate the four CSVs and print every statistic. For an independent check, parse the CSVs separately rather than trusting that output. Run `node scripts/validate-datapackage.mjs .` and DataPressr `scripts/dataset-check.mjs <dir> --new --prepublish` for structural checks.

Licence: DOL and BLS federal data, US-PD. BLS copyright page states its publications are in the public domain except previously copyrighted photographs and illustrations; the data contains neither. DOL policy saved at `archive/dol-copyright.html`; its federal data is public domain. The archived full HTML pages are evidence and excluded from DataHub git sync.

## Second-agent release check

Reviewer: astra-stories root, independent of the dataset writer, 10 December 2026. Headline calculations independently recomputed from source JSON (consumer prices) or the separate CPI CSV (minimum wage), with source definitions and BLS public-domain terms checked. Verdict: PASS for dataset release. Deterministic Core checker rerun by reviewer: zero errors and zero warnings, including name availability. No story-publication approval is implied.
