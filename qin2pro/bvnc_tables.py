#!/usr/bin/env python3
"""Print the GPU version tables of pvrsrvkm.ko files and compare them.

The driver looks its GPU up with a binary search, so a row in the wrong place is
as bad as a missing one. The symbol check cannot see that.
usage: bvnc_tables.py <reference.ko> <new.ko>
"""
import struct
import subprocess
import sys


def tables(path):
    data = open(path, 'rb').read()
    sections = {}
    for line in subprocess.run(['readelf', '-SW', path], capture_output=True, text=True).stdout.splitlines():
        f = line.replace('[ ', '[').split()
        if f and f[0].startswith('[') and f[0][1:-1].isdigit() and len(f) > 5:
            sections[int(f[0][1:-1])] = (int(f[4], 16), f[1])
    out = {}
    for line in subprocess.run(['readelf', '-sW', path], capture_output=True, text=True).stdout.splitlines():
        f = line.split()
        if len(f) == 8 and f[7] in ('gaFeatures', 'gaErnsBrns') and f[6].isdigit():
            start = sections[int(f[6])][0] + int(f[1], 16)
            size = int(f[2], 0)
            cols = 3 if f[7] == 'gaFeatures' else 2
            v = struct.unpack('<%dQ' % (size // 8), data[start:start + size])
            out[f[7]] = [v[i:i + cols] for i in range(0, len(v), cols)]
    return out


name = lambda k: '.'.join(str(k >> s & 0xffff) for s in (48, 32, 16, 0))
old, new = map(tables, sys.argv[1:3])
bad = False
for t in ('gaFeatures', 'gaErnsBrns'):
    for which, tab in (('reference', old), ('new', new)):
        rows = tab.get(t, [])
        keys = [r[0] for r in rows]
        ok = bool(rows) and keys == sorted(keys)
        bad |= which == 'new' and not ok
        print(t, which, len(rows), 'rows', 'sorted' if ok else 'NOT SORTED OR MISSING')
    a, b = dict((r[0], r[1:]) for r in old.get(t, [])), dict((r[0], r[1:]) for r in new.get(t, []))
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print('  differs', name(k), [hex(x) for x in a.get(k, ())], [hex(x) for x in b.get(k, ())])
    for k in b:
        if k >> 48 == 22 and k & 0xffffffff == 104 << 16 | 218:
            same = a.get(k) == b[k]
            bad |= not same
            print('  Qin 2 Pro', name(k), [hex(x) for x in b[k]], 'same as reference' if same else 'DIFFERENT')
sys.exit(bad)
