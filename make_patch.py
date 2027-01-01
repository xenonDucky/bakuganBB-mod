"""Make patch.json from an original and a modded ISO (only for mod developers).

Usage: python make_patch.py "original.iso" "modded.iso"
Both ISOs are only read. Only changed bytes are stored. Game data that was moved
is stored as a copy instruction (from where, how long), not as data.
"""
import json, os, sys

from build_iso import HERE, find, sha256

FILES = ('SLUS_219.02', 'D00.BIN', 'D00.ARC')
CHUNK = 1 << 20
KEY = 32        # bytes that must match to recognise moved data
STEP = 512      # the original is indexed every STEP bytes
NEAR = 12       # the same, right after the previous moved piece
REGION = 256    # shorter changes are always stored as bytes


def changes(f, fa, g, ga, size):
    out = []
    end = -1
    for base in range(0, size, CHUNK):
        n = min(CHUNK, size - base)
        f.seek(fa + base)
        g.seek(ga + base)
        a, b = f.read(n), g.read(n)
        if a == b:
            continue
        for i in range(n):
            if a[i] != b[i]:
                if base + i == end:
                    out[-1][1].append(b[i])
                else:
                    out.append([base + i, bytearray([b[i]])])
                end = base + i + 1
    return out


def regions(runs):
    """Join changes that are close together: [start, end]."""
    out = []
    for o, d in runs:
        if out and o - out[-1][1] <= 64:
            out[-1][1] = o + len(d)
        else:
            out.append([o, o + len(d)])
    return out


def split(f, fa, g, ga, size, runs):
    """Return (copies, changes): moved game data as [to, from, length], the rest as bytes."""
    big = [x for x in regions(runs) if x[1] - x[0] >= REGION]
    if not big:
        return [], [[o, d.hex()] for o, d in runs]
    f.seek(fa)
    old = f.read(size)
    index = {}
    for i in range(0, size - KEY, STEP):
        k = old[i:i + KEY]
        if len(set(k)) > 4:
            index.setdefault(k, i)
    copies, left = [], []
    for start, end in big:
        g.seek(ga + start)
        new = g.read(end - start)
        i = lit = near = 0
        while i < len(new):
            # First look just after the previous piece, then in the whole file.
            j = old.find(new[i:i + NEAR], near, near + 4096) if near and i + NEAR <= len(new) else -1
            if j < 0:
                j = index.get(new[i:i + KEY])
            if j is None:
                i += 1
                continue
            a = b = 0
            while i - a > lit and j - a > 0 and new[i - a - 1] == old[j - a - 1]:
                a += 1
            while i + b < len(new) and j + b < size and new[i + b] == old[j + b]:
                b += 1
            if lit < i - a:
                left.append([start + lit, new[lit:i - a].hex()])
            copies.append([start + i - a, j - a, a + b])
            i = lit = i + b
            near = j + b
        if lit < len(new):
            left.append([start + lit, new[lit:].hex()])
    small = [[o, d.hex()] for o, d in runs if not any(x[0] <= o < x[1] for x in big)]
    return copies, sorted(small + left)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    patch = []
    with open(sys.argv[1], 'rb') as f, open(sys.argv[2], 'rb') as g:
        for name in FILES:
            fa, size = find(f, name)
            ga, size2 = find(g, name)
            if size != size2:
                sys.exit(name + ' has a different size in the two ISOs')
            copies, c = split(f, fa, g, ga, size, changes(f, fa, g, ga, size))
            patch.append({'file': name, 'size': size,
                          'original_sha256': sha256(f, fa, size),
                          'modded_sha256': sha256(g, ga, size),
                          'copies': copies, 'changes': c})
            print(name, sum(len(d) // 2 for _, d in c), 'bytes changed,',
                  sum(x[2] for x in copies), 'bytes moved')
    with open(os.path.join(HERE, 'patch.json'), 'w') as f:
        f.write(json.dumps(patch).replace('], [', '],\n[').replace('}, {', '},\n{') + '\n')


if __name__ == '__main__':
    main()
