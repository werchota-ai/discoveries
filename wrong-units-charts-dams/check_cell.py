#!/usr/bin/env python3
"""List the bridge and cable clearances in a NOAA chart cell, and what they would be if the number were feet.

1. Download a cell, for example https://www.charts.noaa.gov/ENCs/US5BIXEC.zip, and unpack it.
2. python3 -I check_cell.py path/to/US5BIXEC.000
3. Add --depths for wrecks, rocks and obstructions, with the depth read as feet and as metres multiplied by 1.8288.

Plain Python, no packages. It reads the base file (.000) and does not apply updates (.001, .002 ...).
Not for navigation."""
import struct, sys

FT, UT = b'\x1e', b'\x1f'
NAMES = {181: 'fixed height', 182: 'closed height', 183: 'open height', 98: 'width'}
HIGH = {11: 'bridge', 21: 'cable'}
DEEP = {86: 'obstruction', 153: 'rock', 159: 'wreck'}


def records(b):
    p = 0
    while p + 24 <= len(b):
        n, base, r = int(b[p:p + 5]), int(b[p + 12:p + 17]), b[p:]
        a, c, t = int(chr(r[20])), int(chr(r[21])), int(chr(r[23]))
        w, d, fields = t + a + c, r[24:base - 1], {}
        for i in range(0, len(d) - w + 1, w):
            e = d[i:i + w]
            size, start = int(e[t:t + a]), int(e[t + a:w])
            fields.setdefault(e[:t].decode(), r[base + start:base + start + size])
        yield fields
        p += n


def attributes(raw):
    out, i, raw = {}, 0, raw.rstrip(FT)
    while i + 2 <= len(raw):
        j = raw.index(UT, i + 2)
        out[struct.unpack('<H', raw[i:i + 2])[0]] = raw[i + 2:j].decode('latin1')
        i = j + 1
    return out


def main(path, depths=False):
    with open(path, 'rb') as f:
        data = f.read()
    for k, r in enumerate(records(data)):
        if k == 0:
            continue
        if 'DSID' in r:
            s = r['DSID'][7:].split(UT)
            print('cell', s[0].decode(), 'edition', s[1].decode(), 'update', s[2].decode(), 'issued', s[3][8:16].decode())
        if 'DSPM' in r:
            print('height unit flag:', r['DSPM'][13], '(1 = metres)')
        if 'FRID' not in r:
            continue
        kind, a = struct.unpack('<H', r['FRID'][7:9])[0], attributes(r.get('ATTF', b''))
        if kind in HIGH:
            v = [(NAMES[c], float(a[c])) for c in NAMES if a.get(c)]
            if v:
                print(HIGH[kind] + ':', '; '.join(f'{n} {x:g} m (if this were feet: {x * 0.3048:.1f} m)' for n, x in v), '|', a.get(102, ''))
        if depths and kind in DEEP and a.get(179):                                # 179 = VALSOU, 148 = source
            x = float(a[179])
            print(f'{DEEP[kind]}: {x:g} m (if feet: {x * 0.3048:.1f} m; if multiplied once too often: {x / 1.8288:.1f} m) | {a.get(148, "")}')


if __name__ == '__main__':
    main(sys.argv[1], '--depths' in sys.argv)
