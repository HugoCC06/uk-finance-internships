"""Rebuild README.md from Veleta Finance's public data feed."""
import json, urllib.request, datetime as D
URL = 'https://veletafinance.com/data/internships.json'
data = json.load(urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'uk-finance-internships'})))
rows = data['programmes']
def d(s):
    try: return D.date.fromisoformat(s).strftime('%-d %b %Y')
    except Exception: return s or '–'
def line(r):
    opens = ('~' if r['opens_is_estimate'] and r['status'] == 'Opening soon' else '') + d(r['opens']) if r['status'] == 'Opening soon' else ('Open now' if r['status'] == 'Open' else 'Closed')
    closes = d(r['closes']) if r['closes'] and r['closes'] != 'ongoing' else ('Rolling' if r['closes'] == 'ongoing' else '–')
    name = r['programme'].replace('|', '/') + (f" ({r['eligibility']})" if r['eligibility'] else '')
    link = f"[Details]({r['page']}?ref=github)"
    return f"| **{r['firm']}** | {name} | {r['sector']} | {opens} | {closes} | {link} |"
order = {'Open': 0, 'Opening soon': 1, 'Closed': 2}
def table(l):
    l = sorted(l, key=lambda r: (order[r['status']], r['opens'] if r['status'] == 'Opening soon' else (r['closes'] or '9999'), r['firm']))
    return '| Firm | Programme | Sector | Opens | Closes | Link |\n|---|---|---|---|---|---|\n' + '\n'.join(line(r) for r in l)
sp = [r for r in rows if r['type'] == 'Spring week']; su = [r for r in rows if r['type'] != 'Spring week']
cnt = lambda l, s: sum(1 for r in l if r['status'] == s)
out = f"""# UK finance spring weeks and internships 2027

Every UK finance **spring week** and **summer internship** we track: investment banks, boutiques, asset managers, hedge funds, private equity and trading firms. Opening dates, deadlines and links, updated every day from [Veleta Finance](https://veletafinance.com/?ref=github).

**{len(rows)} programmes** · {cnt(rows,'Open')} open now · {cnt(rows,'Opening soon')} opening soon · last checked {d(data['checked'])}

- Dates marked `~` are estimates based on when the programme opened last year.
- Many firms review applications on a rolling basis, so apply soon after a programme opens.
- Practise the online tests most firms use: [free numerical, verbal, critical thinking and mental maths practice](https://veletafinance.com/practice/?ref=github)
- Check your CV before you apply: [free finance CV checker](https://veletafinance.com/cv-checker/?ref=github)

Prefer a live, filterable board with alerts? Use **[veletafinance.com/internships](https://veletafinance.com/internships/?ref=github)**.

## Spring weeks ({len(sp)})

For first-year students (or second-years on four-year courses).

{table(sp)}

## Summer internships ({len(su)})

Usually for penultimate-year students.

{table(su)}

## Contributing

Spotted a wrong date or a missing programme? [Open an issue](../../issues) with the firm, programme and a link, and it will be added to the next update.

## Data

The full list is free to use with a link back: [JSON](https://veletafinance.com/data/internships.json) · [CSV](https://veletafinance.com/data/internships.csv). Maintained by [Veleta Finance](https://veletafinance.com/?ref=github).
"""
open('README.md', 'w').write(out)
print(len(rows), 'programmes')
