"""Build the modded Bakugan Battle Brawlers (USA) ISO.

Usage: python build_iso.py "original.iso" "modded.iso"
The original ISO is only read. Needs Python 3.6+ and nothing else.
"""
import json, os, shutil, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SECTOR = 2048


def find(f, name):
    """Return (byte offset, size) of a file in the ISO's root folder."""
    f.seek(16 * SECTOR)
    pvd = f.read(SECTOR)
    lba, = struct.unpack('<I', pvd[158:162])
    size, = struct.unpack('<I', pvd[166:170])
    f.seek(lba * SECTOR)
    d = f.read(size)
    i = 0
    while i < len(d):
        if d[i] == 0:
            i = (i // SECTOR + 1) * SECTOR
            continue
        if d[i + 33:i + 33 + d[i + 32]] == name + b';1':
            start, = struct.unpack('<I', d[i + 2:i + 6])
            length, = struct.unpack('<I', d[i + 10:i + 14])
            return start * SECTOR, length
        i += d[i]
    sys.exit('%s not found: is this the USA version?' % name.decode())


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1:]
    if os.path.exists(dst):
        sys.exit('Output file already exists: ' + dst)
    with open(os.path.join(HERE, 'SLUS_219.02'), 'rb') as f:
        slus = f.read()
    with open(os.path.join(HERE, 'card_text.json'), encoding='utf-8') as f:
        edits = json.load(f)

    # Check everything against the original before writing anything.
    with open(src, 'rb') as f:
        slus_at, slus_len = find(f, b'SLUS_219.02')
        arc_at, _ = find(f, b'D00.ARC')
        if slus_len != len(slus):
            sys.exit('SLUS_219.02 has an unexpected size')
        for off, old, new in edits:
            f.seek(arc_at + off)
            a, b = old.encode('utf-16le'), new.encode('utf-16le')
            size = max(len(a), len(b)) + 2
            if f.read(size) != a.ljust(size, b'\0'):
                sys.exit('Card text at %#x is not the original text' % off)

    print('Copying the ISO...')
    shutil.copyfile(src, dst)
    with open(dst, 'r+b') as f:
        f.seek(slus_at)
        f.write(slus)
        for off, old, new in edits:
            size = max(len(old), len(new)) * 2 + 2
            f.seek(arc_at + off)
            f.write(new.encode('utf-16le').ljust(size, b'\0'))
    print('Done:', dst)


if __name__ == '__main__':
    main()
