The US federal minimum wage of $7.25 has lost about 36% of its buying power since it was set in July 2009, and buys 54% less than at its 1968 peak. The US federal minimum wage has been $7.25 an hour since July 2009. This dataset follows its legal rates and purchasing power from 1938 to October 2026.

## What stands out

The federal floor lost about **36% of its purchasing power** between July 2009 and October 2026. Keeping the last increase's buying power would require about **$11.40 an hour** in October 2026, instead of $7.25.

The history follows the rate for jobs first covered by the 1938 Act before 1978, and the general covered, nonexempt rate thereafter. Earlier extensions of coverage sometimes had lower transitional rates. The series is not actual earnings, and it does not incorporate higher state or local floors or special federal rates and exemptions.

## Stories from this data

- [What happens when the minimum wage stops rising?](https://datahub.io/blog/frozen-minimum-wage): The federal minimum wage has been $7.25 since July 2009.

## Data

| File | Contents |
|---|---|
| [Monthly real wage](https://datahub.io/core/us-federal-minimum-wage-history-real/_r/-/data/monthly-real-wage.csv) | Month-end legal floor and monthly purchasing power, October 1938–October 2026; also the inflation-indexed continuation of the July 2009 floor. |
| [Statutory rates](https://datahub.io/core/us-federal-minimum-wage-history-real/_r/-/data/statutory-rates.csv) | The 23 effective dates and rates in DOL's original-1938-coverage column. |
| [Monthly CPI](https://datahub.io/core/us-federal-minimum-wage-history-real/_r/-/data/cpi-monthly.csv) | BLS CPI-U all items, US city average, not seasonally adjusted, January 1913–October 2026, via FRED. |
| [Rate spells](https://datahub.io/core/us-federal-minimum-wage-history-real/_r/-/data/rate-spells.csv) | The duration of each unchanged general rate; the current spell is measured through December 10, 2026. |

## Method

The real rate in October 2026 dollars equals the month-end nominal statutory rate multiplied by October 2026 CPI and divided by that month's CPI. This uses monthly price levels, not annual averages. A rate taking effect partway through a month is shown as that month's month-end rate; it is not represented as the rate paid throughout that month. The first observation is October 1938, when the law began on October 24.

The comparison indexed from July 2009 equals $7.25 multiplied by each month's CPI and divided by July 2009 CPI. It is an illustrative purchasing-power benchmark, not an enacted or proposed schedule. Full precision is retained in the data; display figures are rounded. October 2025 CPI is missing from the source following the federal shutdown: the CPI and dependent real-rate cells are blank, not interpolated. The statutory rate remains present.

This is a **frozen snapshot** captured on December 10, 2026. CPI ends in October 2026; 2026 is not a full year and there are no annual averages or forecasts. [The build script](https://github.com/datasets/us-federal-minimum-wage-history-real/blob/main/scripts/build.py) rebuilds the CSVs from the archived source pages without network access.

## Source and licence

[DOL's historical rate table](https://www.dol.gov/agencies/whd/minimum-wage/history/chart) supplies effective dates and nominal rates. [DOL's current FAQ](https://www.dol.gov/agencies/whd/minimum-wage/faq) confirms the general $7.25 rate remains in force. The price series is BLS's **Consumer Price Index for All Urban Consumers: All Items in U.S. City Average**, not seasonally adjusted, index 1982–1984=100, obtained from the [official FRED mirror](https://fred.stlouisfed.org/series/CPIAUCNS).

The data is US federal government work, labelled **US-PD**. [BLS permits reuse of its public-domain material with attribution](https://www.bls.gov/bls/linksite.htm); [DOL's public-domain policy](https://www.dol.gov/general/aboutdol/copyright) covers federal material while excluding third-party copyrighted content. No third-party photos, logos or illustrations are included in the data.
