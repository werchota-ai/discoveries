#!/usr/bin/env python3
"""Compare drainage areas: Missouri's own dam list (acres) against the National Inventory of Dams (square miles).

1. Download the full inventory as CSV from https://nid.sec.usace.army.mil/ ("Download data"), save it as nation.csv
2. python3 -I check_dams.py nation.csv
   (reads Missouri's public map service, about 5,300 dams; or give a saved copy as second argument)

Plain Python, no packages."""
import csv, json, sys, time, urllib.parse, urllib.request

URL = 'https://gis.dnr.mo.gov/host/rest/services/water/dams/MapServer/%d/query?'


def missouri(path=None):
    if path:
        with open(path) as f:
            return json.load(f)
    out = []
    for layer in (0, 1):
        start = 0
        while True:
            q = urllib.parse.urlencode(dict(where='1=1', outFields='ID_NO,OFFNAME,WTRSHED', returnGeometry='false',
                                            f='json', resultOffset=start, resultRecordCount=2000, orderByFields='OBJECTID'))
            req = urllib.request.Request(URL % layer + q, headers={'User-Agent': 'dam-units-check/1.0'})
            rows = json.load(urllib.request.urlopen(req, timeout=90)).get('features', [])
            out += [r['attributes'] for r in rows]
            if len(rows) < 2000:
                break
            start += 2000
            time.sleep(1)
    return out


def main(nation, saved=None):
    state = {}
    for r in missouri(saved):
        if r['WTRSHED']:
            state.setdefault(str(r['ID_NO']).strip(), float(r['WTRSHED']))
    n = same = right = other = 0
    with open(nation, encoding='utf-8-sig') as f:
        rows = csv.reader(f)
        next(rows)
        head = next(rows)
        i, d = head.index('NID ID'), head.index('Drainage Area (Sq Miles)')
        for r in rows:
            value = float(r[d].replace(',', '') or 0)
            if value > 0 and r[i] in state:
                n += 1
                q = value / state[r[i]]
                if abs(q - 1) < .01:
                    same += 1
                elif abs(q * 640 - 1) < .05:
                    right += 1
                else:
                    other += 1
    print(f'{n} dams in both lists\n{same} have the same number, so acres stand in the square-mile column'
          f'\n{right} were divided by 640, as they should be\n{other} are something else')


if __name__ == '__main__':
    main(*sys.argv[1:3])
