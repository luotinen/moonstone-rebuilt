# Moonstone Rebuilt

An unofficial, fan-made enhancement of **Moonstone: A Hard Days Knight** (Mindscape, 1991; DOS version 1992) that
runs the original DOS game in DOSBox-X with bug fixes, automatic saves and better sound.

**This release contains no game files.** You need your own copy of the DOS version from GOG.com. The setup copies
your game files into this folder and patches the copies; your GOG installation is not changed.

> **A note for parents: graphic violence.** Moonstone's fights are bloody: blood sprays and pools, knights are
> beheaded, split in two or run through, and monsters eat them. Mindscape rated the game for ages 12 and up, but
> with the normal settings it is closer to **16 or even 18**; our own rating is **18** with the normal settings and
> about **12** with **gore off** (no blood at all; a small X shows where a blow lands). Gore is in the first menu:
> **Off**, **Less** (blood, but no fatalities or special deaths: about 16), **On** (the game) or **More** (as the
> ABACABB cheat code: more blood, every death a death animation); the game remembers the last choice. At the top of `custom_rules.ini`, `age_rating` sets the rating (then run
> `Custom_rules_on.bat`):
>
> | `age_rating` | What it allows |
> |---|---|
> | `K18` (the default) | Everything: Gore as chosen in the first menu (Off, Less, On or More), all the death animations. |
> | `K16` | Gore at most Less: blood (or Off), but no fatalities: the knights die as they do with gore off. |
> | `K12` | Gore off, whatever the menu says. |
> | `K16_permanent` | As K16, and the installation never goes above K16 again (K12 can still be chosen). |
> | `K12_permanent` | As K12, for good. |
>
> A permanent rating can only be lifted by installing Moonstone Rebuilt again in a new folder; until then the
> scripts that would turn the custom rules or the fixes off refuse. The limit is kept in `PARENTAL.LCK` in the
> game folder (the setup writes 18 there); deleting that file locks the game to K12. Start.bat refuses to
> launch until you set `age_rating = K12` and rebuild with Fixes_On.bat and Custom_rules_on.bat.

## Requirements

### Mandatory
| What | Notes |
|---|---|
| **Moonstone: A Hard Days Knight, DOS version, from GOG.com** | The unchanged GOG release. The setup checks all 280 game files by checksum and stops if any is missing or different. Other releases (CD, floppy, other stores) are not supported yet. |
| **Windows 10 or 11** | The scripts are Windows batch and PowerShell files. |
| **DOSBox-X** | Tested with version 2026.10.01. `Start.bat` looks for `C:\DOSBox-X\dosbox-x.exe`, then `%ProgramFiles%\DOSBox-X`, then the `PATH`. Download: <https://dosbox-x.com/> |
| **Python 3.8 or newer** | Only for the setup. If Python does not have the packages `unicorn` and `numpy`, the setup installs them with pip into the `_python` folder here (needs an internet connection). At the end Setup asks whether to remove the packages it installed: Enter removes them (the game does not need them; `AmigaSound_Setup.bat` and `AmigaMusic_Setup.bat` ask the same about what they install). Download: <https://www.python.org/downloads/> and tick *Add python.exe to PATH*. |

### Optional
| What | What it adds |
|---|---|
| **Your own Amiga Moonstone disk 1** as an ADF image | Richard Joseph's Amiga intro and ending music instead of the DOS tunes, with AdLib or General MIDI music (Setup builds them with numpy). See [Amiga music](#amiga-music-optional). |
| **Your own three Amiga Moonstone disks** as ADF images | The same effects with the Amiga's own samples for every sound. |
| **Roland MT-32 ROMs** (`MT32_CONTROL.ROM`, `MT32_PCM.ROM`, or the CM-32L ones) | The best DOS music. Put them in `mt32-roms`, then run `Music_MT32.bat`. Tested with MT-32 v1.07 (SHA-1 of `MT32_CONTROL.ROM`: `b083518fffb7f66b03c23b7eb4f868e62dc5a987`). They are Roland's copyright; obtain them legally. |
| **A General MIDI SoundFont of your own** | Not needed: Moonstone Rebuilt comes with *GeneralUser GS* 2.0.3 by S. Christian Collins (`soundfonts\GeneralUser-GS.sf2`, see [Credits](#credits-and-legal)), and `Music_GM.bat` plays the General MIDI music with it. To use another SoundFont, save it as `soundfonts\default.sf2`; it is then used instead. The GM profile uses the reverb and chorus settings the GeneralUser GS author recommends for DOSBox-X. |

The setup picks the music for you: MT-32 if the ROMs are there (the music was written for it), else General MIDI
(with your `soundfonts\default.sf2`, or the GeneralUser GS that comes with it). Put the files in place before running `Setup.bat`, or switch later with the `Music_*.bat` files.

## Installation

1. Install the game from GOG.com, DOSBox-X and Python 3.
2. Download this release and unpack it to a folder of its own, e.g. `C:\Games\Moonstone Rebuilt`.
3. Optional: put your Amiga disk image in the `amiga` folder (see below).
4. Run **`Setup.bat`**. It finds the GOG installation by itself (GOG Galaxy or the usual folders). If it does not,
   give the folder: `Setup.bat "D:\Games\GOG\Moonstone"`. At the end it asks whether to remove the Python packages
   it installed into the `_python` folder: press Enter to remove them.
5. Start the game with **`Start.bat`**.

`Setup.bat` can be run again at any time, e.g. after adding the Amiga disk image. It leaves your saves (`save`),
ROMs and SoundFont alone.

## Amiga music (optional)

The Amiga version has two pieces of music, the intro and the ending, both on **disk 1**. They replace the DOS intro
and ending tunes; the music inside the game stays as chosen.

* **File name and place:** save the image of your Amiga Moonstone **disk 1** as

  ```
  amiga\Moonstone_Disk1.adf
  ```

  inside this folder (the `amiga` folder is already there). Disks 2 and 3 are not needed.
* **Format:** a standard 880 KB AmigaDOS disk image (`.adf`), made from your own original disk, e.g. with a
  Greaseweazle or KryoFlux. The setup finds the music on the disk and reports if it differs from the known version.
* **Setup:** run `Setup.bat` (or `AmigaMusic_Setup.bat` if the game is already set up).
* **On and off:** `AmigaMusic_On.bat` / `AmigaMusic_Off.bat`.

The two tunes are stored in the SoundFont of the [Amiga sound effects](#amiga-sound-effects-optional) and play
inside DOSBox-X: Setup plays the Amiga modules with the Amiga's own player routine and stores each tune as a left
and a right sound. This needs the Python package numpy, which Setup installs.

* **Which music:** AdLib or General MIDI music, with the DOS or the Amiga sound effects. With the DOS effects
  DOSBox-X loads the SoundFont for the two tunes alone; General MIDI music then plays from the SoundFont merged with
  the effects' one, as it does with the Amiga effects (see below; made by Setup and the switches, which needs Python).
  **MT-32 music** keeps its own Roland intro and ending tunes (the MT-32 is then the MIDI device), and so does the
  **original game** (`Fixes_Off.bat`), whose intro program cannot keep the Amiga pace.
* **In step with the pictures:** the intro starts its music where the Amiga version does, early in the first scene,
  20 seconds sooner than the DOS tunes. The Amiga shows its pictures more slowly than the DOS game, and its music is
  written to that pace (the thunder comes with the lightning), so from the first lightning on the pictures run
  slower: the intro lasts about 9 seconds longer, and the ending about half again as long.

The music stops when you skip the intro.

## Amiga sound effects (optional)

The Amiga version's sound effects are fuller than the DOS game's: every sound has its own pitch and loudness, some
are made of several notes (a lion's roar and then the rumble of its den), and up to four play at once. Moonstone
Rebuilt can play the effects the way the Amiga's sound driver does, in the DOS game.

* **Without any Amiga files:** Setup builds the effects from the DOS game's own samples (48 of the Amiga's samples
  are in it), with sounds of our own for the 15 it lacks: nine synthesized ones (wind, sparks, thuds, dice, the menu
  click) and six made from public-domain recordings (the dragon's low grunt, the lions' den, the Guardian's long
  scream, a rat's bite, a grunt of effort, the henge's thunder). See `sounds/SOURCES.md`. Nine more play another take of the
  same sound.
* **With the images of your own three Amiga disks** in the `amiga` folder (any names ending in `.adf`; disk 1 can
  keep the name `Moonstone_Disk1.adf`), Setup uses the Amiga's own samples for everything instead. The images stay
  on your machine.
* **Setup:** `Setup.bat` builds them (`AmigaSound_Setup.bat` does it again, for example after adding the disk
  images). It needs the Python package numpy, which `AmigaSound_Setup.bat` installs into the `_python` folder here
  if Python does not have it, and at its end offers to remove it again (Enter = yes). The effects are saved as
  a SoundFont (`_music\amiga\amiga.sf2`, about 27 MB). With
  your Amiga disk 1 in the `amiga` folder the SoundFont also holds the Amiga intro and ending music (36 MB more;
  see [Amiga music](#amiga-music-optional)).
* **On and off:** `AmigaSound_On.bat` / `AmigaSound_Off.bat`. The effects and the music have switches of their own:
  turning the effects on or off keeps the music, and a `Music_*.bat` keeps the effects.
* **Music:** AdLib (original) or General MIDI can play with the Amiga effects; MT-32 cannot (the effects are played
  by DOSBox-X's SoundFont synthesizer, which is then the MIDI device). `Music_MT32.bat` turns the Amiga effects off,
  and `AmigaSound_On.bat` with MT-32 music chosen switches the music to AdLib; both say so.
* **General MIDI with the Amiga effects:** both play from one SoundFont, the GM SoundFont merged with the effects'
  (`_music\amiga\amiga_gm.sf2`, made on your machine by Setup and the switches, about 59 MB, or 87 MB with the disk
  images; it is made again when either SoundFont changes, which needs Python). The music is 6 dB quieter there than
  on its own, so that the two suit one mixer level. With the disk images, the places still play the Amiga's own music
  (below), so the GM music is heard in the first menu and the ending (when the Amiga intro and ending music is off)
  and in the scenes without the disk images. DOSBox-X's SoundFont synthesizer has reverb and chorus but not the
  settings of the GM profile, so GeneralUser GS sounds a little different here than with General MIDI alone.
* **Loudness:** the line `mixer synth 600:600` near the end of `moonstone-dosbox-x.conf` sets the effects' level.

* **Loops:** the dragon's breath and fire, the mudmen's mud (very quiet) and the lions' den after a Balok's roar
  keep sounding as on the Amiga: the breath and the fire until the dragon stops, the mud until the fight ends, the
  den until other sounds take its voice. Every effect stops when a fight ends. Without the disk images the den is
  a recording of a lion growling low.
* **Two at once:** where the Amiga plays two sounds together, both are heard: the mudmen's voice and its second
  voice, the Guardian's screams and their echoes, a troll's two grunts.
* **Dice and thunder:** the tavern's dice rattle as on the Amiga (the DOS game plays a thud), and the offering at
  Stonehenge has its thunder clap (the DOS game is silent there; without the disk images it is a thunder
  recording of our own).
* **Music of the places (with the disk images only):** the tavern, the henge, the wizard, Mythral and the healer
  play the Amiga's own music instead of the DOS tune. It is built from your disk images into the same SoundFont
  (about 54 MB then), and `_music\amiga\amiga.music` beside it says so; without the disk images there is no such
  music (it is the Amiga's composition, and only your disks have it) and the DOS tunes play as before. The
  message screen before a fight or the wizard ("The Gods pause for a moment...", "Beware of the Ratmen during a
  full moon", ...) plays the Amiga's drums of that screen until the fight starts; the DOS game is silent there.

Not yet done: the wind is never heard (the DOS game does not ask for it). Without the disk images eight of the
Amiga's 140 effect programs are silent (they use the instruments of the location music and the healer's sample).

## Playing

* **Start:** `Start.bat`.
* **Rules:** [GUIDE.md](GUIDE.md) is a player's guide written for Moonstone Rebuilt: the manual's topics plus the
  rules the manual leaves out, with notes where the manual and the game disagree.
* **Skip the intro:** any key (not Ctrl, Alt, Shift or the lock keys). **Skip the ending:** Enter, Space or Esc.
* **Gold:** a knight can carry at most 150 gold. Anything above that is lost, and the game does not warn you.
* **Controls:** the arrow keys move; Enter + a direction attacks (when the knight faces right):

  | Direction + Enter | Move |
  |---|---|
  | up | overhead chop |
  | forward + up | upward thrust |
  | forward | swing |
  | forward + down | lunge |
  | down | sidestep (dodges thrusts and overhead chops) |
  | back + down | block |
  | back | backward thrust |
  | back + up | dagger throw |

  Back + up and back + down can be pressed in any order: back alone waits a moment (`input_chord`) before it turns
  the knight, and an attack with up or down within a quarter of a second of a turn still counts from the way the
  knight faced before. A direction let go just before fire still counts with it. `input_log = on` (custom rules)
  writes `INPUT.LOG` after every fight; `python -I tools/input_log.py INPUT.LOG` shows what the game read and when.

  Secondary button (D77, custom rules): right Shift for player 1, left Shift for player 2, N for player 3, the
  second button on a controller. In fights it throws a dagger at once, without the back + up + fire chord (back
  + up + fire still throws too). `secondary_button` in `custom_rules.ini` can make it another move instead: the
  swing, the overhead chop, the lunge, either thrust, the block, the special defence, or nothing. While GUNSHOT or
  DARTS is on it always throws (fires); with ROCKETMAN and LUNAR it keeps their rise and jump.

  Second player: W, A, S and D (up, left, down, right) plus Tab. The original used X for down; Moonstone Rebuilt
  changes it to S (D9).

  Third player (D70): with 3 or 4 players chosen, player 3 uses I J K L (up,
  left, down, right), B (attack) and N (the secondary button; player 1's is right Shift, player 2's left Shift).
  Each player then keeps their own keys in every fight, also when two knights fight each other, on the map (the
  arrows and Enter still work there for everyone) and on the item screen. A controller still plays for player 1 (the first) and player 2
  (the second), and player 3 can also use the first. A fourth player has no keys of their own. Many keyboards
  cannot report every combination of six or more keys held at once; if a key seems to drop, use a controller.
* **Quick start** (D163): **PgUp** in the first menu starts a game of two players alone at once, blue and orange with
  their own names, with no knight screen (made for the automatic save check; the saved Players choice is kept).
* **Computer knights from the first menu** (D81): *Players* goes *1 + CPU* (the start), *2 + CPU*, *3 + CPU*,
  *4*, *3*, *2*, *1* with right (left goes back), and round again after *1* (D129). With *+ CPU* the knights nobody plays are computer knights, as
  in the original; *3*, *2* and *1* alone start a campaign with only the players' knights and no computer knights
  on the map. The choice is remembered (`SAVEHOOK.PLY`). It works also without the custom rules; with
  `computer_knights = off` the menu offers only *4*, *3*, *2* and *1*. A practice is the same with or without *+ CPU*.
* **Practice:** with 1 player chosen in the menu, *Practice* is you against a Black Knight played by the computer
  (D11); with 2 players it is two players against each other, as in the original. With 3 or 4 players (D12-D14),
  players 3 and 4 use the game controllers that are connected, and one of them can use the keys I J K L (move),
  B (attack) and N instead; with 4 players chosen and no controller, three knights fight:
  * **Enter** on *Practice*: everyone against everyone until one knight is left, each in its own colour (blue,
    green, orange, red; with custom rules the colours of `[Knight1_blue]`, `[Knight3_green]`, `[Knight2_orange]` and `[Knight4_red]`).
  * **Space**, anywhere in the first menu: two teams, player 1 (arrows + Enter) with controller 1 against player 2
    (W A S D + Tab) with controller 2 (with 3 players: 2 against 1), each team in its keyboard player's colour;
    teammates cannot hurt each other. With 1 or 2 players Space starts the normal practice (the Black Knight, or
    the two players against each other).
* **Practice against monsters** (D14, D15): in the first menu press a number. The monsters come as in their lair,
  several at a time. With 2-4 players chosen all the knights fight on the same side (players 3-4 as above): they cannot hurt each other, every monster goes for the knight nearest to it, and the
  fight goes on while one knight stands; the knights' strength and hit points are added up, so more monsters come
  at a time. Esc ends a practice fight. `custom_rules.ini`, `[Practice]`, can give each key another lair (the list is there) and set whether
  knights or daggers hurt each other:

  | Key | Monsters | Key | Monsters |
  |---|---|---|---|
  | 1 | ratmen, 10 | 6 | spear troggs, 5 |
  | 2 | ratmen, 14 | 7 | Baloks, 3 |
  | 3 | wasteland troggs, 10 | 8 | mudmen, 5 |
  | 4 | axe troggs, 10 | 9 | trolls, 6 |
  | 5 | war beasts, 9 | 0 | the Black Knight |

  **0** with 2-4 players (D19): the knights fight together against as many Black Knights, each a copy of one of
  them; every Black Knight goes for the knight nearest to it, and they cannot hurt each other. Daggers are on their thrower's side: in a
  team practice they hurt only the other team, and against monsters or Black Knights a knight's dagger never hurts
  another knight.

  Two controllers: see *Game controllers*.
* **Give up (Game Over):** Esc on the map. In the original game this was Q, next to the second player's keys, so a
  game could end by accident; Moonstone Rebuilt moves it to Esc (fix K5). It does not ask first.
* **Quit DOSBox-X:** Ctrl+F9 (asks first) or close the window.

### Game controllers

The DOS game reads the PC joystick port, and DOSBox-X turns a modern USB or Bluetooth controller (Xbox, PlayStation,
most generic gamepads) into that joystick. Nothing needs installing:

1. Run the script for your controllers, once:
   * `Controller_PlayStation.bat`: PlayStation pads (tested with PS3 pads; their stick reports up and down reversed,
     which this turns round).
   * `Controller_Standard.bat`: Xbox and most other pads.

   Both turn the D-pad on as well as the left stick and give each player a controller of their own (player 1 the
   first, player 2 the second; also for 3-4 player practice). `Controller_Default.bat` goes back to DOSBox-X's own
   bindings, with one controller for both players (its right stick and its third and fourth buttons are player 2).
2. Connect the controllers **before** `Start.bat`; DOSBox-X looks for controllers only when it starts.
3. Each player moves with the left stick or the D-pad and attacks with the first or second button (A or B on an Xbox
   pad; cross or circle on a PlayStation pad). With custom rules on, only the first button attacks; the second is
   a *secondary button* (as right Shift for player 1 and left Shift for player 2 on the keyboard), which the game
   itself does not use; in fights it throws a dagger, or does the move `secondary_button` chooses (D77). The keyboard keeps working alongside.
4. If the knight drifts or ignores a direction, calibrate: on the game's first menu press **J**, then follow the
   two screens (stick to the top left + button, stick to the bottom right + button). If up and down are the wrong
   way round, run the other of the two scripts.

The scripts copy a file from `controllers` to `moonstone.map` (DOSBox-X's bindings) and set `joysticktype` in
`moonstone-dosbox-x.conf`; a `moonstone.map` of your own is kept as `moonstone.map.bak`.

**Your own bindings.** DOS games see only the sticks (two axes and two buttons per controller); everything else is
bound in DOSBox-X's mapper: start the game, press **F11+M** (*Main → Mapper editor*), click an arrow of joystick 1
or 2 or a key, then **Add** and press the controller's button or direction (**Del** removes the selected binding).
Click **Save**, then **Exit**; the bindings stay in `moonstone.map`. This way the other buttons can do Space (the
inventory) or E (end the turn). If the stick still drifts, raise `joy1deadzone1` (default 0.25) under `[joystick]`.

### Saving and loading
* **Your own saves:** F11+S saves and F11+L loads, using the slot chosen under *Capture → Select save slot*
  (slot 1 by default; there are 100).
* **Automatic saves:** the game pauses for about a second and saves
  * at the start of every human player's turn on the map: slots **91–94**, shown as `TURN1`–`TURN4`
  * at the start of every fight: slots **96–100**, shown as `FIGHT1`–`FIGHT5` (not for the menu's practice fights).

  Computer knights' turns are not saved. Each kind goes round its slots in turn and takes one slot each time, so
  slots 91–94 hold the last four turns and 96–100 the last five fights (`SAVEHOOK.SLT` remembers which is next).
  Slot 95 is not used (DOSBox-X allows nine names).
  DOSBox-X packs each save as it writes it (`compresssaveparts = true` in `moonstone-dosbox-x.conf`); `false`
  makes the pause shorter, but each save file is then about 41 MB instead of about 2 MB.
* **Resume Game:** when automatic saves exist, the first menu shows *RESUME GAME: F11+L* right of Select Knight.
  Press F11+L there to load the newest automatic save. The menu selects that slot for you; your own slot comes
  back for F11+S at the next turn or fight (`SAVEHOOK.RSM` keeps it until then; a save made before this version
  cannot do it, so choose your slot again under *Capture*). Not shown with `save_mode = none`.
* **Game Over deletes the automatic saves** when no human player's knight has a life left (all dead, or Esc
  pressed then): they are only for going on with a game that was cut short. Esc while a knight still has a life
  keeps them, and your own saves (other slots) are never touched. To keep them always, set
  `hardcore_autosave_mode = off` in `custom_rules.ini` (custom rules on).
* **Loading an automatic save:** *Capture → Select save slot* → go to the last page (slots 91–100) → pick the newest
  slot by its time → *Capture → Load state* (or F11+L). Before saving by hand again, select slot 1 (or another slot
  below 91), or the next automatic save will overwrite yours.

## Options

| File | Does |
|---|---|
| `Music_AdLib.bat` / `Music_GM.bat` / `Music_MT32.bat` | Music version; the sound effects stay as they are (MT-32 turns the Amiga effects off). If the ROMs or the SoundFont are missing, `Start.bat` falls back to AdLib. |
| `AmigaSound_On.bat` / `AmigaSound_Off.bat` | The Amiga version's sound effects or the DOS game's (after `Setup.bat` or `AmigaSound_Setup.bat` has built them); the music stays as it is (MT-32 becomes AdLib). |
| `SoundCard_SoundBlaster.bat` / `SoundCard_AdLib.bat` | Sound effects as digitised samples (Sound Blaster, default) or on the AdLib synthesiser. |
| `Fixes_On.bat` / `Fixes_Off.bat` | All fixes (default) or the original game: the original programs (only unpacked, so that they run in DOSBox-X) and sound files. Saves do not carry over between the two. In original mode there are no automatic saves. |
| `AmigaMusic_On.bat` / `AmigaMusic_Off.bat` | Amiga intro and ending music on or off (after it has been set up), with AdLib or General MIDI music; MT-32 music keeps its Roland tunes. |
| `Custom_rules_on.bat` / `Custom_rules_off.bat` / `Custom_rules_reset.bat` | Use the custom rules in `custom_rules.ini`, use the default rules (the normal game), or restore `custom_rules.ini` to the default state (`custom_rules-default.ini`) (D10). Restart DOSBox-X after a change. `Custom_rules_on.bat` needs Python. |
| `custom_rules.ini` | The custom rules: each knight's starting abilities, life points, hit points, gold, weapon, armour and items, what happens when it dies, the computer knights' extras, and global rules (disease, curses, gold and life caps, home village, E key, moon, weapon damage, armour hit points). Every setting is explained in the file. |
| `Terrain_editor.bat` | The map tool (needs Python 3 with Pillow): paint the terrain zones, move the places, lairs and starts, import your own map picture, apply it to the game, *Restore original map*; projects as ZIP files ([guide](GUIDE.md#the-map-tool-rebuilt), D133-D135). `tools/map_palette.png`: the map's 32 colours as squares, to paint your own map with. |
| `moonstone-dosbox-x.conf` | DOSBox-X settings: window size, shader, speed, saves. |

### Custom rules (`custom_rules.ini`)

`custom_rules.ini` changes the game without touching the fixes. It comes with the normal game's values: edit it, run `Custom_rules_on.bat` and restart DOSBox-X. `Custom_rules_off.bat` goes back to the default rules, and `Custom_rules_reset.bat` restores `custom_rules.ini` to the default state from `custom_rules-default.ini` (leave that file as it is). Every setting lists its allowed values; values above the normal game's limits are allowed, and the bounds only keep the game from breaking. `Custom_rules_on.bat` checks every value before it changes anything. Keep a copy of your `custom_rules.ini` when you install a newer Moonstone Rebuilt over this folder. The main settings:

* **Per knight** (`[Knight1_blue]`–`[Knight4_red]` in the order of the selection screen: Sir Godber, Sir Richard, Sir Jeffrey and Sir Edward; `[Black]` for every knight the computer plays): the home village (where the knight starts, respawns and is healed; two knights can share one), strength, constitution, endurance, life points, extra hit points, gold, experience, daggers, weapon, armour, how many of each magic item and keys, which of the four Moonstones it carries (one line each, 0 or 1), and its colour: blue, orange, green, red, black or any colour as `#RGB` (e.g. `#80F`). The colour is only how the knight is drawn, so any combination works; on the map a `#RGB` knight shows as the nearest of the five named colours, and the selection screen keeps the original portraits.
* **Death mode per knight:** `permadeath` (the original), `reincarnation` (starts again from its starting values at its start), `respawn` (back at its start with full life points, keeps the rest) or `invulnerable` (never loses the last life point; a winner still takes items).
* **Saves:** `save_mode` = `autosave_and_manual` (as before), `autosave_only`, `manual_only` or `none`. DOSBox-X still takes F11+S, but with `autosave_only` or `none` loading such a save stops the game at the next turn, fight or roll, with LOADAUTO or NOSAVES in the title bar. The same happens if the check file `SAVEHOOK.CHK` cannot be read or written (a read-only folder, or a damaged file: delete it). `prevent_savescumming = on`: loading a save does not change how the tavern dice, Math, Mythral and the scroll curses turn out.
* **Computer knights:** experience every moon phase, the free visit to Math the Wizard, experience for a duel win.
* **Global:** ratmen disease, curse chances (Hawk, Protection, Haste, Wyrm), gold and life caps, home village healing (`below_3`, `below_max`, `full`; only in the knight's own village or in any village), full hit points with the E key, days per moon phase, experience per ability point, the damage each weapon adds and the hit points each armour and Ring of Protection adds (as in the game, armour does not reduce damage), the base damage of each move including the dagger throw, the dagger limit per knight.
* **Treasure, Math and Mythral:** the dragon's hoard (`grows` with its victories, `reset` each game, or `keep` as the original), what the lairs hold (gold, magic items or both), the gold amount, the chance of each magic item (lairs, Math, the dragon's hoard and the High Temple's stock), what Math the Wizard gives and his frog days and irritation, and Mythral's chance of success for each size of donation. Tables the game could roll on forever (for example only one kind of magic item) are refused.
* **Map:** `custom_terrain` (the zones of `tools/terrain_zones.csv`, painted with `Terrain_editor.bat`), `terrain_cells` (4 x 4 cells or the original 8 x 8), `terrain_probe` (the zone under the middle of the knight's icon, or below its feet as the original), `custom_places` (the places and lairs where the map tool put them).
* **Practice:** what each practice key 1-0 starts (monster type or the Black Knight, the lair's ground, monsters to defeat, how many at once), whether knights' blows and daggers hurt other knights, and whether monsters go for the nearest knight or the first.
* **Parents:** `age_rating` (see the note at the top).
* **Harder fights:** `anticheese = true`: the monsters no longer fall for the usual repeated tricks (stepping off
  their level and striking as they come level; running in under the dragon's head during its long fire), but the
  fights stay winnable face to face.
* **Catch-up** (`catchup = yes`, the default): in the game (not practice) a human knight well behind the leading
  human knight finds more in a lair's chest the first time it wins it (gold, magic items, and when far behind a
  Scroll of Acquisition), and a knight on its last life or low on hit points sometimes finds a healing potion.
  At most +50 % gold, one healing potion at most and only for a knight without
  one, a Scroll of Acquisition only for a knight without one.
* **Fight speed:** DOSBox-X's speed on the map and in the menus (`default_cycles`, 4000), in a fight with 1, 2, 3 and 4 knights (`fight_cycles`: 2600, 3250, 3500, 3750), as fights with several knights need more; given one number, each knight past the first adds `additional_cycles_per_knight` (650). The default speed and all four expanded fight speeds must be 100-65535.
* **Smooth animation** (`smooth_animation = 6`; 1, 2, 3 or 6 pictures for each tick of a fight's logic, 1 = the original): the extra pictures show what moves without changing its picture (thrown daggers, the dragon's body parts, pushed figures) part of the way between two ticks, up to 54.6 pictures a second; a walking knight is shown in poses in between, which Setup makes from the game's own walk pictures (`SAVEHOOK.INB`), one step behind where the game has it, and so is every blow of a knight (the swing, the chop, the lunge, the thrusts, the dagger throw, the block and the dodge, also a move begun straight from a held block, dodge or throw; made from the game's attack pictures), while hit reactions look as before; the logic, the rules and the pace stay the game's. While it is above 1 every fight runs at `smooth_fight_cycles` (`auto`, a number, or 0 = keep `fight_cycles`). Speedrun mode uses 1.
* **Speedrun mode** (`speedrun_mode = on`): every other setting in the file is ignored. The game runs with the default rules and all the fixes, except where runs rely on the game's own behaviour: every hit on the dragon and the Guardian counts, the dragon's target can be rerolled from the item screen, the extra-turn glitch, the healing potion after the Guardian, the Moonstone damage bonus as in the original, and the dragon's hoard kept from game to game. Scrolls are never cursed in speedrun mode, so bad luck cannot spoil a run, and there is no catch-up loot or anti-cheese (the game's own exploits stay) and no enchantments or special items. Records still need the unmodified game.
* **Monsters:** the hit recovery of the dragon and the Guardian (fix K6: after a hit, further hits do not count for this long), the hit points and damage of every monster, the ratmen by moon phase, the Guardian and the dragon, and the least damage the dragon does against Talismans of the Wyrm.
* **Prices:** the weapon and armour shops (the computer knights pay the same), the healer and every High Temple item. The prices on screen follow; selling at the temple pays half, as in the game.
* **Selling at the merchant** (`merchant_selling = on`): click one of your daggers, your weapon or your armour on the merchant screen to sell it for half its price, rounded down. You get the long sword or padded armour back for free; armour takes its hit points with it, and chain mail and battle armour their extra movement. Magic items, the Sword of Sharpness included, are not bought there.

The starting values apply to a new game; a running game or a save state keeps the knights it has. The custom rules work only with the fixes on (`Fixes_On.bat`).

## What is changed

All changes are listed with details in **[FIXES.md](FIXES.md)**. In short:

* **Bug fixes:** the hidden ratmen disease that took a life point every four days is gone; duel loot no longer
  duplicates the Sword of Sharpness; the game no longer ends
  when Q is pressed by accident (Game Over is now on Esc); Math the Wizard
  and Mythral raise the right stats and say the right thing; fights can no longer run
  out of object slots; the sound effects play at their real speed; a sound that never played now
  plays; ratmen grow stronger with the moon as the manual says.
* **Improvements:** optional custom rules in `custom_rules.ini` (starting values per knight, death modes, caps and more); automatic saves before every fight and turn; the intro and ending can be skipped; the intro
  works in DOSBox-X; MT-32, General MIDI or AdLib music; optional Amiga intro and ending music; DOSBox-X settings
  from the GOG community (speed, joystick, black screen); 4:3 picture with crisp pixels; gore off without any blood
  (a hit marker instead) and a parental lock for it; quicker controls (no lost key taps, an attack pressed during a
  move follows it); knights turn in place and walk up close; faster drawing in fights with several knights; optional
  rest healing, catch-up loot and anti-cheese rules.

The original difficulty and rules are kept.

## Known limitations

* Some fixes are worked out from the game code and not yet confirmed in play; [FIXES.md](FIXES.md) says which.
* The pace of the Amiga intro's pictures is set for the shipped speed setting (`cycles`); at another speed the
  lightning no longer falls on the thunder.
* The mouse is turned off: the game does not use it, and a captured mouse disturbed the intro's keyboard handling.

## Troubleshooting

| Problem | What to do |
|---|---|
| *The GOG installation of Moonstone was not found* | Give the folder: `Setup.bat "path\to\Moonstone"`. |
| *game files are missing or different* | Verify or reinstall the game in GOG Galaxy. Only the unchanged GOG DOS release works. |
| *Python 3.8 or newer is needed* | Install Python 3 with *Add python.exe to PATH* ticked, then run `Setup.bat` again. The setup tries the `py` launcher first and then `python`, and uses the first that starts. |
| *custom_rules.ini: ... Nothing was changed* | `Setup.bat` checks the custom rules before it changes anything: correct the value it names (or run `Custom_rules_off.bat` or `Custom_rules_reset.bat`), then run `Setup.bat` again. |
| *DOSBox-X was not found* | Install DOSBox-X to `C:\DOSBox-X` or add it to the `PATH`. |
| No music | Normal on the map and in fights: the game only has music in the intro, the ending and five places. If it is silent there too, run `Music_AdLib.bat`. |
| No sound effects as samples | Run `SoundCard_SoundBlaster.bat`. |
| The game freezes at the first fight or turn, or when taking a weapon after a duel | `SAVEHOOK.COM` is not running; run `Setup.bat` again. As a workaround, `Fixes_Off.bat`. |
| *custom_rules.ini: ... must be ...* when running `Custom_rules_on.bat` | A value in `custom_rules.ini` is out of bounds, misspelt or missing; the message names it and its allowed values. Nothing was changed. `Custom_rules_reset.bat` starts again from the defaults. |
| The game stops and the title bar says LOADAUTO or NOSAVES | `custom_rules.ini` has `save_mode = autosave_only` or `none`, and a save made with F11+S was loaded. Load the newest automatic save (slots 91–100) with `autosave_only`; with `none` start a new game. |
| *The setup did not finish* | `Setup.bat` stopped half way, so the game files may be a mix of old and new. `Custom_rules_on.bat` and `Fixes_On.bat` refuse too. Close DOSBox-X and run `Setup.bat` again. |
| *A change of the game's programs did not finish* | `Custom_rules_on.bat` stopped half way. Close DOSBox-X and run `Custom_rules_on.bat` (or `Setup.bat`) again. |
| *The custom rules are on, but MAIN.EXE or SAVEHOOK.COM is not theirs* | The files come from different builds. Run `Custom_rules_on.bat`. |
| *The music files could not be set up* | `Start.bat` could not copy the music it needs from `_music`. Run `Setup.bat` again. |
| The game freezes when a new game starts, after `Custom_rules_on.bat` | DOSBox-X was not restarted, so the old `SAVEHOOK.COM` is still running. Restart DOSBox-X. |

## Credits and legal

*Moonstone: A Hard Days Knight* was designed by Rob Anderson and Todd Prescott, with music by Richard Joseph,
published by Mindscape; the DOS version is sold by GOG.com. Moonstone Rebuilt is an unofficial fan project and is
not affiliated with or endorsed by the rights holders. It contains only its own scripts, settings and tools; all game
files come from your own copy, and the Amiga music only from your own disk image. Do not share the game folder after
setup: it then contains the game's files.

The General MIDI SoundFont *GeneralUser GS* 2.0.3 (`soundfonts\GeneralUser-GS.sf2`) is by S. Christian Collins,
© 1997–2025, and is included unchanged under its own license, the GeneralUser GS License v2.0
(`soundfonts\GeneralUser-GS-LICENSE.txt`); updates and more are on its author's website,
<https://www.schristiancollins.com>. It is not covered by Moonstone Rebuilt's license. With the Amiga sound effects
and General MIDI music on, Setup and the switches merge it with the effects into a file of your own
(`_music\amiga\amiga_gm.sf2`), which is not part of the release and is not to be shared.

## License

Copyright (C) 2026 Lauri Uotinen.

Moonstone Rebuilt's own files (scripts, settings, tools and documentation) are free software under the
**GNU General Public License v3.0**; see [LICENSE](LICENSE). The license does not cover the game itself or any file
that the setup copies or builds from your copy of the game.
