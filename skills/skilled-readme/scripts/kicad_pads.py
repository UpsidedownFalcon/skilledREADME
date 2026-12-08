#!/usr/bin/env python3
"""List the pad-to-net map of footprints in a KiCad .kicad_pcb file.

Usage:
    python3 kicad_pads.py BOARD.kicad_pcb            # list all footprint references
    python3 kicad_pads.py BOARD.kicad_pcb H1 U1      # pad -> net table for these references

The script only reads the file. It prints Markdown tables to stdout.
It reads the s-expression directly, so it needs no KiCad installation.
"""
import re
import sys


def parse(text):
    """Tiny s-expression parser: returns nested lists of atoms (str)."""
    tok = re.compile(r'\(|\)|"(?:\\.|[^"\\])*"|[^\s()]+')
    stack, cur = [], []
    for m in tok.finditer(text):
        t = m.group(0)
        if t == '(':
            stack.append(cur)
            cur = []
        elif t == ')':
            done = cur
            cur = stack.pop()
            cur.append(done)
        else:
            cur.append(t[1:-1] if t.startswith('"') else t)
    return cur[0]


def children(node, name):
    return [c for c in node if isinstance(c, list) and c and c[0] == name]


def footprints(root):
    out = {}
    for fp in children(root, 'footprint'):
        ref = value = None
        for p in children(fp, 'property'):
            if len(p) > 2 and p[1] == 'Reference':
                ref = p[2]
            if len(p) > 2 and p[1] == 'Value':
                value = p[2]
        pads = []
        for pad in children(fp, 'pad'):
            net = children(pad, 'net')
            name = ''
            if net:
                # KiCad <= 9: (net 3 "GND"); KiCad 10: (net "GND")
                name = net[0][-1]
            pads.append((pad[1], name))
        if ref:
            out[ref] = (value, pads)
    return out


def natural(s):
    return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', s)]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding='utf-8') as f:
        fps = footprints(parse(f.read()))
    refs = sys.argv[2:]
    if not refs:
        print('| Reference | Value | Pads |')
        print('| --- | --- | --- |')
        for ref in sorted(fps, key=natural):
            value, pads = fps[ref]
            print(f'| {ref} | {value} | {len(pads)} |')
        return
    for ref in refs:
        if ref not in fps:
            print(f'{ref}: not found', file=sys.stderr)
            continue
        value, pads = fps[ref]
        print(f'\n**{ref}** ({value})\n')
        print('| Pad | Net |')
        print('| --- | --- |')
        seen = set()
        for num, net in sorted(pads, key=lambda p: natural(p[0])):
            if (num, net) in seen:
                continue
            seen.add((num, net))
            print(f'| {num} | {net or "(no net)"} |')


if __name__ == '__main__':
    main()
