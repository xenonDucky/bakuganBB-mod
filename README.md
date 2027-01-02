# bakuganBB-mod

this is a bakugan mod for ps2 (Bakugan Battle Brawlers, USA, SLUS-21902) where I changed some bakugan stats so it's more balanced and more show accurate.

it works on an pcsx2 emulator, I haven't tested it on others. Still haven't tested it on a real ps2.

## How to use it

You need your own original, unmodified USA iso and [Python 3](https://www.python.org/downloads/). This repo has no game files, only the changes. Download it and run this in its folder:

    python build_iso.py "Bakugan - Battle Brawlers (USA).iso" "Bakugan - Rebalanced v1.9.iso"

It checks your iso, makes a new modded one and doesn't change the original. You need about 4 GB of free space.

Start the game normally. An old save state brings back the old stats.

## What's changed in v1.9

- **Naga:** a Bakugan whose model is on the disc, but who was never used in the game. He is now a playable Darkus Bakugan with a white and purple ball and his own pictures. He moves like Dragonoid.
- **Final battle:** Marduk now has three Nagas, with the same G-Power and stats as the Battle Ax Vladitors they replace.
- **Marduk's deck 6:** the same Naga with a level 1 Battle Ax Vladitor and a level 1 Vladitor. You can pick it in the battle arena. In the last story tournament Marduk uses deck 5 instead.
- **Hard story mode:** your opponents and partners in the story's tournaments and fixed battles always play on Hard. The tutorial hasn't changed, and in free battles you still pick the difficulty yourself.
- **Not tested yet:** the final battle with Naga, and the whole story on Hard.

## What's changed in v1.8

The opponents are harder: 79 of the 101 decks have changed.

- **Partner decks:** most level 10 decks now have two or three of the character's partner Bakugan. The Gate and Ability Cards on levels 9 and 10 suit their decks better.
- **Attribute combos:** Billy, Klaus, Chan Lee, Julio and Komba have a +300 card against the attribute they beat, on every level. Klaus has +400 combos instead in his two decks with three attributes.
- **Shuji:** a heavyweight with high G-Power, who blocks the Ability Cards of the weaker side. Warius leads all his decks.
- **Akira:** a thief with weak Bakugan, who swaps G-Power with you. Centipoid leads all his decks.
- **Jewls:** attribute combos, roulette cards, and the Subterra and Darkus Preyas that the original game has but never uses.
- **Jenny:** mixed attributes, with Gate Cards that reward three different ones. Siege leads all her decks.
- **Final battle:** Marduk has his three Battle Ax Vladitors from the original game again, instead of three Omega Leonidas.
- **Centipoid:** 340 G instead of 400, with better stats. Centipoids you already own probably keep their old values.
- **Upgrades:** fixed opponents' Bakugan that were too strong or too weak for their level.

## What's changed in v1.7

- **Alice's victories and special throw:** she now moves like Jewls when she wins a battle, wins with two Bakugan on one card or uses a special throw.
- **New line:** when she wins a battle she catches her Bakugan, winks and says "You missed your chance!" instead of laughing.
- **Rare victory:** if all your Bakugan are standing at the start of your turn, you pick one, and you win its card if it's still standing on your next turn. She now moves like Runo there and says "You haven't seen anything yet!".
- **Eyes:** her blinks and winks close all the way in the animations she got from Jewls.

## What's changed in v1.6

- **Alice replaces Masquerade:** he uses her model in battle and in the story, because she is Masquerade after all. She moves like Runo and has Jenny's battle ending, but keeps Masquerade's name, portrait and voice.
- **Lip-sync:** her mouth follows Masquerade's lines. "Gate Card, Open!" is now in sync too, in the original game his mouth started too late.
- **Not tested yet:** story cutscenes 16, 17, 19 and 21 still use animations made for Masquerade, so she may look odd there.

## What's changed in v1.5

- **Warius:** now available from the start in Pyrus, Aquos and Darkus, with 360 G and his own Gold card. He is Shuji's new favorite and leads four of his decks.
- **Silver cards in decks:** 57 decks got a Silver card that suits their attribute, so some opponents are harder.
- **Shuji:** deck 2 is now Aquos and deck 3 is Pyrus.
- **Deck fixes:** replaced ability cards that could never work in their deck, and gave the Preyas forms in one of Jewls' decks the right values.

## What's changed in v1.1

- **Battle arena:** all six decks are unlocked for every character.

## What's changed in v1.0

- **Bakugan:** new G-Power and stats, and the opponents' decks are rebuilt to match.
- **Shop:** every Bakugan costs 5000 BP. All normal Bakugan are unlocked, including Manion and Ravenoid. Signature Bakugan are still unlocked by playing.
- **Silver cards:** new attribute bonuses. Every attribute has the same total and no two cards are identical.
- **Gold cards:** new attribute bonuses. Normal ones are unlocked and cost 2000 BP.
- **Red cards:** Uneven Bump gives +100 and Battle Gate +150.
- **Blue cards:** signature Bakugan cards give +400 and evolved ones +200. Two-attribute Combo cards give +300.

## Files

- `build_iso.py`: patches the original iso
- `patch.json`: the changed bytes, and which parts of your own iso to reuse in another place
- `make_patch.py`: makes a new `patch.json` from an original and a modded iso (only needed to develop the mod)
