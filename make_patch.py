"""Make patch.json from an original and a modded ISO (only for mod developers).

Usage: python make_patch.py "original.iso" "modded.iso"
Both ISOs are only read. Only changed bytes are stored.
"""
import json, os, sys

from build_iso import HERE, find, sha256

FILES = ('SLUS_219.02', 'D00.ARC')
CHUNK = 1 << 20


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
    return [[o, d.hex()] for o, d in out]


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
            c = changes(f, fa, g, ga, size)
            patch.append({'file': name, 'size': size,
                          'original_sha256': sha256(f, fa, size),
                          'modded_sha256': sha256(g, ga, size),
                          'changes': c})
            print(name, sum(len(d) // 2 for _, d in c), 'bytes changed')
    with open(os.path.join(HERE, 'patch.json'), 'w') as f:
        f.write(json.dumps(patch).replace('], [', '],\n[').replace('}, {', '},\n{') + '\n')


if __name__ == '__main__':
    main()
