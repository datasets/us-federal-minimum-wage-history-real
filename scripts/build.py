#!/usr/bin/env python3
"""Rebuild frozen monthly real federal minimum wage from saved official pages."""
import calendar, csv, datetime as dt, html, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = '2026-12-10'
LAST_MONTH = '2026-10-01'

def write(name, fields, rows):
    with (ROOT/'data'/name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader(); w.writerows(rows)

source = (ROOT/'archive/dol-history.html').read_text()
table = re.search(r'<table summary="A history.*?</table>', source, re.S).group()
rates = []
for tr in re.findall(r'<tr>(.*?)</tr>', table, re.S):
    cells = re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)
    if len(cells) != 4: continue
    # First rate column follows jobs originally covered by the 1938 Act.
    val = re.search(r'\$(\d+\.\d+)', cells[1])
    if not val: continue
    date_text = html.unescape(re.sub(r'<.*?>', '', re.sub(r'<a.*?</a>', '', cells[0]))).strip().replace('Jan.', 'Jan')
    date = dt.datetime.strptime(date_text, '%b %d, %Y').date().isoformat()
    rates.append({'effective_date':date,'nominal_hourly_usd':float(val.group(1)), 'coverage':'jobs_first_covered_1938_act' if date < '1978-01-01' else 'covered_nonexempt_general_rate'})
assert len(rates) == 23 and rates[-1]['effective_date']=='2009-07-24'
write('statutory-rates.csv', list(rates[0]), rates)

source = (ROOT/'archive/cpi-fred.html').read_text()
obs = re.findall(r'<th scope="row" class="pe-5">(\d{4}-\d{2}-\d{2})</th>\s*<td class="pe-5">\s*([\d.]+)</td>', source)
obs += re.findall(r'#(\d{4}-\d{2}-\d{2})\|\s*([\d.]+)', source)
cpi = {d:(float(v) if v != '.' else None) for d,v in obs if d <= LAST_MONTH}
expected_months = [f'{year:04d}-{month:02d}-01' for year in range(1913,2027) for month in range(1,13) if f'{year:04d}-{month:02d}-01' <= LAST_MONTH]
assert sorted(cpi) == expected_months
assert [d for d,v in cpi.items() if v is None] == ['2025-10-01']
assert all(v > 0 for v in cpi.values() if v is not None)
assert cpi['2009-07-01']==215.351 and cpi[LAST_MONTH]==337.511
write('cpi-monthly.csv', ['month','cpi_u_all_items_nsa'], [{'month':d,'cpi_u_all_items_nsa':v} for d,v in sorted(cpi.items())])

base = cpi[LAST_MONTH]
rows = []
for month, price in sorted(cpi.items()):
    if month < '1938-10-01': continue
    d=dt.date.fromisoformat(month); month_end=d.replace(day=calendar.monthrange(d.year,d.month)[1]).isoformat()
    rate=next(r for r in reversed(rates) if r['effective_date'] <= month_end)
    wage=rate['nominal_hourly_usd']
    rows.append({'month':month, 'nominal_hourly_usd_month_end':wage, 'cpi_u_all_items_nsa':price, 'real_hourly_usd_oct2026':wage*base/price if price else None, 'real_hourly_usd_jul2009':wage*cpi['2009-07-01']/price if price else None, 'july2009_floor_indexed_usd':7.25*price/cpi['2009-07-01'] if month>='2009-07-01' and price else None, 'coverage':rate['coverage']})
assert len(rows)==1057
write('monthly-real-wage.csv', list(rows[0]), rows)

freezes=[]
for i,r in enumerate(rates):
    end=rates[i+1]['effective_date'] if i+1<len(rates) else SNAPSHOT
    freezes.append({'start_date':r['effective_date'],'end_exclusive_or_asof':end,'nominal_hourly_usd':r['nominal_hourly_usd'], 'duration_days':(dt.date.fromisoformat(end)-dt.date.fromisoformat(r['effective_date'])).days,'ongoing':i==len(rates)-1})
write('rate-spells.csv', list(freezes[0]), freezes)
peak=max((r for r in rows if r['real_hourly_usd_oct2026'] is not None),key=lambda x:x['real_hourly_usd_oct2026'])
latest=rows[-1]
previous_lower=[r for r in rows[:-1] if r['real_hourly_usd_oct2026'] is not None and r['real_hourly_usd_oct2026']<=latest['real_hourly_usd_oct2026']]
stats={'snapshot':SNAPSHOT,'latest':latest,'peak':peak,'last_month_at_or_below_latest_before_current_spell':max((r for r in previous_lower if r['month'] < '2009-07-01'),key=lambda x:x['month']), 'buying_power_loss_since_july2009_pct':100*(1-cpi['2009-07-01']/base), 'fall_from_peak_pct':100*(1-latest['real_hourly_usd_oct2026']/peak['real_hourly_usd_oct2026']), 'longest_spells':sorted(freezes,key=lambda x:x['duration_days'],reverse=True)[:3]}
(ROOT/'scripts/statistics.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats,indent=2))
