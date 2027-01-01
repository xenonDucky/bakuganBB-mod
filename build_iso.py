"""Patch an original Bakugan Battle Brawlers (USA) ISO with this mod.

Usage: python build_iso.py "original.iso" ["modded.iso"]

The original ISO is only read. The modded ISO is a new file; without a second
name it is saved next to the original as "Bakugan - Rebalanced.iso".
Needs patch.json next to this script, Python 3.6+ and nothing else.
"""
import hashlib, json, os, shutil, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SECTOR = 2048


def find(f, name):
    """Return (byte offset, size) of a file in the ISO's root folder."""
    f.seek(16 * SECTOR)
    pvd = f.read(SECTOR)
    if pvd[1:6] != b'CD001':
        sys.exit('This is not a PS2 ISO file.')
    lba, = struct.unpack('<I', pvd[158:162])
    size, = struct.unpack('<I', pvd[166:170])
    f.seek(lba * SECTOR)
    d = f.read(size)
    i = 0
    while i < len(d):
        if d[i] == 0:
            i = (i // SECTOR + 1) * SECTOR
            continue
        if d[i + 33:i + 33 + d[i + 32]] == name.encode() + b';1':
            start, = struct.unpack('<I', d[i + 2:i + 6])
            length, = struct.unpack('<I', d[i + 10:i + 14])
            return start * SECTOR, length
        i += d[i]
    sys.exit('%s not found: is this the USA version of the game?' % name)


def sha256(f, start, size):
    h = hashlib.sha256()
    f.seek(start)
    while size:
        b = f.read(min(size, 1 << 20))
        if not b:
            break
        h.update(b)
        size -= len(b)
    return h.hexdigest()


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) == 3 else os.path.join(
        os.path.dirname(os.path.abspath(src)), 'Bakugan - Rebalanced.iso')
    if os.path.exists(dst):
        sys.exit('Output file already exists: ' + dst)
    with open(os.path.join(HERE, 'patch.json')) as f:
        patch = json.load(f)

    # Check the original before writing anything.
    with open(src, 'rb') as f:
        for p in patch:
            p['at'], size = find(f, p['file'])
            if size != p['size'] or sha256(f, p['at'], size) != p['original_sha256']:
                sys.exit('%s is not the original file. Use an unmodified USA ISO.' % p['file'])

    print('Copying the ISO...')
    try:
        shutil.copyfile(src, dst)
        with open(src, 'rb') as o, open(dst, 'r+b') as f:
            for p in patch:
                # Game data used in a second place comes from your own ISO.
                for to, start, length in p.get('copies', []):
                    o.seek(p['at'] + start)
                    f.seek(p['at'] + to)
                    f.write(o.read(length))
                for offset, data in p['changes']:
                    f.seek(p['at'] + offset)
                    f.write(bytes.fromhex(data))
            f.flush()
            for p in patch:
                if sha256(f, p['at'], p['size']) != p['modded_sha256']:
                    raise IOError('%s did not come out right' % p['file'])
    except BaseException:
        if os.path.exists(dst):
            os.remove(dst)
        raise
    print('Done:', dst)


if __name__ == '__main__':
    main()
