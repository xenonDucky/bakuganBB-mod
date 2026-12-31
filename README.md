# bakuganBB-mod

this is a bakugan mod for ps2 (Bakugan Battle Brawlers, USA, SLUS-21902) where I changed some bakugan stats so it's more balanced and more show accurate.

it works on an pcsx2 emulator, I haven't tested it on others. Still haven't tested it on a real ps2.

## How to use it

You need the original USA iso and Python 3. Run this in this folder:

    python build_iso.py "Bakugan - Battle Brawlers (USA).iso" "Bakugan - Rebalanced v1.0.iso"

It makes a new iso and doesn't change the original.

You can also replace only the SLUS file with [apache2](https://www.psx-place.com/resources/apache-by-sonix-2004.697/), but then the card descriptions in the game still show the old numbers.

Start the game normally. An old save state brings back the old stats.

## What's changed in v1.0

- **Bakugan:** new G-Power and stats, and the opponents' decks are rebuilt to match.
- **Shop:** every Bakugan costs 5000 BP. All normal Bakugan are unlocked, including Manion and Ravenoid. Signature Bakugan are still unlocked by playing.
- **Silver cards:** new attribute bonuses. Every attribute has the same total and no two cards are identical.
- **Gold cards:** new attribute bonuses. Normal ones are unlocked and cost 2000 BP.
- **Red cards:** Uneven Bump gives +100 and Battle Gate +150.
- **Blue cards:** signature Bakugan cards give +400 and evolved ones +200. Two-attribute Combo cards give +300.

## Files

- `SLUS_219.02`: the modified game file
- `card_text.json`: the new card descriptions (they are in `D00.ARC`)
- `build_iso.py`: makes the modded iso
