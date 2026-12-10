# Provenance

Retrieved December 10, 2026. Source archives are in the dataset repository’s `archive/`; the CSVs in `data/` are frozen copies. Dataset sources are federal government data, US-PD. Full HTML is saved as evidence and excluded from DataHub git sync. BLS copyright policy was verified through browsing at https://www.bls.gov/bls/linksite.htm; a direct HTTP download returned 403, so no failed response is saved as source evidence.

| Archive | Primary source URL | SHA-256 |
|---|---|---|
| dol-history.html | https://www.dol.gov/agencies/whd/minimum-wage/history/chart | 3fae11b47ec2391875e41723d0f597fb7922d4af41cf534563f4cef77d65ad7d |
| dol-faq.html | https://www.dol.gov/agencies/whd/minimum-wage/faq | 6807d9e1093dffe7e75cc1550a947e8acb3cc2c8e7462d565314c5e081520f47 |
| dol-states.html | https://www.dol.gov/agencies/whd/mw-consolidated | 7ae7a4bdf550381f19567e6792e0190ca694b58988bf003ebf1b94f81c4a79a6 |
| cpi-fred.html | https://fred.stlouisfed.org/data/CPIAUCNS | c4598d0420459dfcb4f464fbf18076663c49f423a983f69ef8940c18c73a8e06 |
| dol-copyright.html | https://www.dol.gov/general/aboutdol/copyright | 72b7d472e2d45d2fee6857031d0464ea9fcf9c89cb5d93657b964a7b927e99dc |
| crs-indexation.pdf | https://www.congress.gov/crs_external_products/R/PDF/R44667/R44667.3.pdf | b7a43101ccefd55c82620872f10f9509e8331fb39238043cadf1511b120fae30 |

## Frozen CSVs

| File | SHA-256 |
|---|---|
| cpi-monthly.csv | 4748001de76d73e9a4a38517d7cd94cb1e97f9a572a6d2e63391b3237d126e2b |
| monthly-real-wage.csv | 43ce055550531cfd89ff98a4d5961d9f1da860a23f879d5fa35016dbe28784de |
| rate-spells.csv | c1933430271a181ef4c68c72196f11c638254ea514e533eb2daee39c85666d79 |
| statutory-rates.csv | a401e4c431e964b1c99e3c084d1b4f4560f084197252376b49f91a1276e458c0 |

CPI metadata: CPIAUCNS; monthly; not seasonally adjusted; index 1982–1984=100; last updated November 10, 2026 in the saved FRED page; last reference month October 2026. October 2025 is missing. FRED is the official Federal Reserve mirror of the primary BLS series.

DOL historical rates are effective dates, not annual averages. The parser selects the first rate column, for jobs first covered by the 1938 Act. DOL FAQ verifies the current general rate on the retrieval date. DOL state context is dated September 30, 2026 and is cited as such. CRS indexation report is dated October 26, 2016, used for the statutory mechanism only; current rate status is independently verified with DOL.
