# Substitute sounds: where each file comes from

These sounds stand in for samples that the Amiga version of Moonstone has and the DOS version lacks. None of them is
taken from, or modelled on, the original samples: each was made from a description of the sound, its length and the
rate the game plays it at. See `docs/amiga-audio-plan-2026-11-11.md`, section 5.2.

Format: mono, 8 bits, as many samples as the sample it stands in for, at the rate the game plays that sample.
One exception: `lion_den.wav` is 16 bits, quiet and much longer than its sample (see its row below).

## Synthesized

Made by `tools/make_substitute_sounds.py` (`python -I tools/make_substitute_sounds.py sounds chosen` writes exactly
these files; the random numbers are seeded, so the files come out the same every time). Three candidates of each were
made; the user chose these by ear on 12 Nov 2026.

Licence: **CC0 1.0** (public domain dedication, <https://creativecommons.org/publicdomain/zero/1.0/>): the nine
synthesized files may be used for anything, without credit. (The tool that makes them is under the project's
licence, like the other tools.)

| File | Stands in for | What it is | Candidate | Length |
|---|---|---|---|---|
| `beast_gallop.wav` | `BEASTGALLOP.SND` | one hoof beat of the war beast: a low, soft thud | a: one soft beat | 672 samples at 2,934 Hz (0.23 s) |
| `dragon_thud.wav` | `dragthud1c` | the dragon hits the ground: a heavy, deep thud | a: one deep thud | 4,008 at 4,655 Hz (0.86 s) |
| `trogg_bang.wav` | `bang2` | a dull bang | b: boomier | 1,832 at 4,395 Hz (0.42 s) |
| `troll_bash.wav` | `bash` | the troll's club lands: a thump with a crunch | b: heavier, less crunch | 6,670 at 11,084 Hz (0.60 s) |
| `balok_swish.wav` | `BALSWISH2b` | a big paw cuts the air: a short, heavy swish | b: heavier and lower | 1,872 at 9,852 Hz (0.19 s) |
| `guardian_sparks.wav` | `sparx2b` | sparks crackling, a steady texture | c: electric, buzzing hiss | 8,770 at 9,309 Hz (0.94 s), loops |
| `wind.wav` | `wind2` | wind over open ground | a: steady moor wind | 20,108 at 6,581 Hz (3.06 s), loops |
| `menu_click.wav` | `clik2` | a short click | b: a lower tock | 318 at 6,982 Hz (0.05 s) |
| `dice.wav` | `dice2c` | dice rattle on a table | b: wooden, fewer knocks | 2,226 at 5,533 Hz (0.40 s) |

## Recordings

Made by `tools/make_recorded_sounds.py` from recordings in the public domain: five that their authors released
under CC0 1.0 (public domain dedication) on Freesound, and one by the U.S. Fish and Wildlife Service, a work of the
U.S. federal government. The licence of each was read on its own page on 12 Nov 2026 (the thunder's on 15 Nov
2026). Each file is a piece of the
recording, cut to length, turned to mono, played slower where said, band-limited to the new rate, brought to full
scale and reduced to 8 bits. The source recordings themselves are not part of Moonstone Rebuilt.

Three candidates of each were made (`python -I tools/make_recorded_sounds.py sounds candidates`, with the sources in
`sounds/sources`); the user chose these by ear on 12 Nov 2026. The thunder was chosen the same way on 15 Nov 2026
from nine candidates (eight CC0 recordings from Freesound and one synthesized clap).

Licence of these six files: **CC0 1.0**, as the synthesized ones.

| File | Stands in for | Source | Author | Licence | Processing | Length |
|---|---|---|---|---|---|---|
| `dragon_grunt.wav` | `chimpgruntloB`, the dragon's low grunt | [Alligatorbellow1.ogg](https://commons.wikimedia.org/wiki/File:Alligatorbellow1.ogg) on Wikimedia Commons: an alligator bellowing, from the Service's sound page (`fws.gov/video/sound.htm`), uploaded there by Borisblue in 2007 | U.S. Fish and Wildlife Service | Public domain (work of the U.S. federal government, `PD-USGov-FWS`) | 1.27 s from 14.88 s | 8,332 samples at 6,581 Hz (1.27 s) |
| `lion_den.wav` | `lionatmos1`, the lions' den. The Amiga plays eight short parts of its sample back and forth; a recording cut that way clicks at every join, so this file is one stretch as long as the den's notes together and is played as one note (FIXES.md, D67) | [Lion.wav](https://freesound.org/people/GJ55GB/sounds/488348/): a lion growling, roaring and breathing | GJ55GB | CC0 1.0 (read on its page on 12 Nov 2026) | 9.24 s from 40.0 s; not brought to full scale: its loud moments are at 0.52 of it (RMS over 50 ms), the highest peaks rounded off, kept in 16 bits | 72,348 at 7,830 Hz (9.24 s) |
| `long_scream.wav` | `rolandscreamB`, the Guardian's long scream | [human male scream 5](https://freesound.org/people/JohnsonBrandEditing/sounds/243382/) | JohnsonBrandEditing | CC0 1.0 | 1.12 s from 0.12 s, faded out | 13,924 at 12,445 Hz (1.12 s) |
| `rat_bite.wav` | `ratbite1`, a ratman's bite | [ratty squeaks.wav](https://freesound.org/people/Reitanna/sounds/217767/) | Reitanna | CC0 1.0 | 0.60 s from 3.62 s | 8,396 at 13,982 Hz (0.60 s) |
| `strain.wav` | `Strain1d`, a grunt of effort | [strenuous_grunts](https://freesound.org/people/takareads/sounds/841313/) | takareads | CC0 1.0 | 0.40 s from 6.27 s | 5,132 at 12,855 Hz (0.40 s) |
| `thunder.wav` | `he.a`, the thunder at the henge's offering (program 157, FIXES.md D95) | [sfx_thunder blast.wav](https://freesound.org/people/bajko/sounds/399656/): a thunder blast on a beach | bajko | CC0 1.0 (read on its page on 15 Nov 2026) | 1.53 s from 0.39 s; high-passed at 250 Hz, the last 35 % faded out; not brought to full scale: RMS 0.168 of it, the highest peaks rounded off under 0.97 | 12,012 at 7,830 Hz (1.53 s) |

The other candidates (in `tools/make_recorded_sounds.py`, `PICKS`; all CC0 1.0 on Freesound): for the grunt a
pig's grunt by JarredGibb (233170) and a pig's growling grunt by TheKingOfGeeks360 (842313); for the den a lion's moan by roman_cgr (223978; the den of 0.9.0), a tiger by schots (439280) and a tom
cat's purr by PostProdDog (503755); for the scream HenKonen (682177) and gtrempe (542128); for the rat Zabuhailo
(143125) and a guinea pig by TheKingOfGeeks360 (815837); for the strain salemaudio (803168) and BranndyBottle
(464677); for the thunder loganzsound (840628), kvgarlic (501745), Dave Welsh (194364), foad (243614), Ionizing
(22033), TRP (616992) and davidhrivnak (328391), and a clap synthesized from noise.

## Sounds with no file here

Nine samples the DOS game lacks are played with another take of the same sound that it has (the beast's second and
third roar with the first, two of the dragon's muffled cries with the third, three of the Guardian's screams with
the fourth, the troll's second grunt and the mudmen's third voice with their others). The eleven instruments of the
Amiga's location music have no substitute: the pieces are compositions.

## The DOS sound set (`sounds/dos`, K44)

New samples of the fixed DOS game (FIXES.md K44, `tools/dos_samples.py`), each the exact bytes the game plays: mono,
8 bits, at the rate it is played, within a 16 KB page. The user chose each by ear from two to seven candidates on
30 Nov 2026 (`research/dos-sounds-2026-11-29` in the development folder). The recordings were found on Freesound with
its CC0 filter; each was cut to length, turned to mono, resampled to its rate (no filter), brought to full scale and
reduced to 8 bits. Licence of all twelve files: **CC0 1.0**, as above.

| File | Sound id | What it is | Source | Length |
|---|---|---|---|---|
| `guardian_sparks.wav` | 78 | the Guardian's sparks, a steady electric crackle | synthesis (`make_substitute_sounds.candidates('guardian_sparks')`, the third, made at 11,025 Hz), played at 9,000 Hz | 10,363 at 9,000 Hz (1.15 s) |
| `door_creak.wav` | 107 | a ratman hanging on: a creaking wooden door | [wooden door creak6](https://freesound.org/people/Alpaca_Audio/sounds/806585/) by Alpaca_Audio, CC0: its loudest 0.8 s | 8,820 at 11,025 Hz (0.80 s) |
| `rope_stretch.wav` | 106 | a ratman hanging on: a rope stretching | [Stretch - Short](https://freesound.org/people/NearTheAtmoshphere/sounds/676988/) by NearTheAtmoshphere, CC0: 0.6 s from just before its first loud moment, low-passed at 4.5 kHz | 6,607 at 11,025 Hz (0.60 s) |
| `menu_click.wav` | 156 | the menu click | the substitute `menu_click.wav` above | 318 at 6,982 Hz (0.05 s) |
| `dragon_growl.wav` | 28 | the dragon's low growl | a pig's growling grunt by TheKingOfGeeks360 (842313, CC0; the candidate of `dragon_grunt.wav` above) at 0.7 speed | 8,287 at 6,581 Hz (1.26 s) |
| `troll_club.wav` | 135 | the troll's club lands | synthesis (`candidates('troll_bash')`, the second, at 11,025 Hz) | 5,114 at 11,025 Hz (0.46 s) |
| `hoof.wav` | 146 | the war beast's hoof beat | synthesis (`candidates('beast_gallop')`, the second, at 11,025 Hz) | 2,535 at 11,025 Hz (0.23 s) |
| `trogg_bang.wav` | 55 | a trogg's blow lands: a low bang | synthesis (`candidates('trogg_bang')`, the first, at 11,025 Hz) | 4,630 at 11,025 Hz (0.42 s) |
| `long_scream.wav` | 74 (75-77) | the Guardian's long scream, with the Amiga's three echoes mixed in (0.3, 0.6 and 0.9 s later at 16, 8 and 4 of 60) | [Girl Screaming_01.wav](https://freesound.org/people/tomattka/sounds/400183/) by tomattka, CC0: 1.2 s from just before its first loud moment | 16,342 at 11,025 Hz (1.48 s) |
| `wind.wav` | 62 | a wind as the Guardian comes out of its whirlwind | the substitute `wind.wav` above, cut to 2.48 s, faded in (0.15 s) and out (0.8 s) | 16,342 at 6,581 Hz (2.48 s) |
| `mine.wav` | 171 | a mine of MINEFIELD explodes | [crunchy-explosion1.wav](https://freesound.org/people/DeltaCode/sounds/667660/) by DeltaCode, CC0: 1.8 s from just before its first loud moment | 15,634 at 9,000 Hz (1.74 s); Setup mixes `crush.wav` into it (from 0.06 s, 80 %) |
| `crush.wav` | 173 | a knight crushed into pieces (the troll's blow from above, the Balok's leap) | [Gore Impact - "LOT OF HEART"](https://freesound.org/people/magnuswaker/sounds/641046/) by magnuswaker, CC0: 1.45 s from just before its first loud moment | 11,746 at 11,025 Hz (1.07 s) |

Three more samples are made by Setup from the user's own game files and are not part of Moonstone Rebuilt: two of the
Guardian's death screams (the Amiga's programs 66+67 and 68+69 played with the game's FEMSCR and mixed) and the
mudmen's fourth scare voice (the game's CHEAP1B 40 % higher, its level evened out, repeated as a loop).
