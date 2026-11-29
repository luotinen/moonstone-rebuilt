# Cheat codes

With custom rules on, `cheat_codes = yes` and speedrun mode off in `custom_rules.ini` (`[Rules]`, the default), these codes can be
typed in the game. Type a code in one go (a pause of more than a second starts it over). From its second letter on, the keys
of a code do not reach the game (so the E of HEREBEDRAGONS does not end the turn); the first letter does, except
in the first menu: there D, J, G and B (the dragon's and the Guardian's practice, the joystick set-up, the Black Knights) wait
two thirds of a second for a code's
next letter and only then act; within a second of a code's letters (a code mistyped or left unfinished) they do
nothing at all. A code typed whole plays the sword clash sound.

## In the item screen (Space on the map, or any item screen)

They act on the knight whose turn it is.

| Code | Effect |
|---|---|
| IDKFA | A full set of magic items as the item screen shows them: +4 healing potions, +4 Gems of Seeing, +3 Rings of Protection, +4 Talismans of the Wyrm and +2 of each scroll; also the Sword of Sharpness, the four keys, the four Moonstones, battle armour and 99 daggers (they run off the screen's edge) |
| WEPL | The four keys (as KEYMASTER; WEPL works on the map too) |
| ↑ ↑ ↓ ↓ ← → ← → B A | 99 lives |
| HESOYAM, ROSEBUD, KLAPAUCIUS, MOTHERLODE | +20 000 gold (at most 32 767) |
| POINTTAKEN | 99 daggers |
| TINMAN | The next better armour (again and again, up to battle armour) |
| SIRLOIN | The next better sword (up to the claymore; not the Sword of Sharpness) |
| HEADSROLL | The Sword of Sharpness |
| WYRMPROOF | +1 Talisman of the Wyrm |
| MINEALLMINE | +1 Scroll of Acquisition |
| KNIGHTRIDER | The Scroll of Haste's effect for good (from this turn on) |
| HASTALAVISTA | +1 Scroll of Haste |
| SPECIALDELIVERY | +1 Scroll of the Wyrm |
| NOTTODAY | +1 Scroll of Protection |
| FLYBYKNIGHT | +1 Scroll of the Hawk |
| KEYMASTER | The four keys |
| FULLMOONEY | The full-moon Moonstone |
| DARKSIDE | The new-moon Moonstone |
| COMINGSOON | The waxing half-moon Moonstone |
| GOINGGONE | The waning half-moon Moonstone |
| FLESHWOUND | +1 healing potion |
| PEEPINGTOM | +1 Gem of Seeing |
| LIVEANDLEARN | +10 experience |
| SIRLIFTSALOT | Strength 5 |
| BUILTTOLAST | Constitution 5 (max hit points follow) |
| AREWETHEREYET | Endurance 5 (movement follows) |
| DANUBLESS | Full hit points; at full hit points one life more (up to the life cap, `max_lives`, 5 as in the game); at full hit points and lives +1 healing potion |
| PUTARINGONIT | +1 Ring of Protection |
| MOONMAX | Strength, constitution and endurance 5 |

## In a fight (practice or the game)

Each stays on until typed again. They can also be typed beforehand: in the first menu for the next practice
fight only, or on the map for the next fight of the game only (if it applies there: IDDQD needs no human knights against each other).
Several can be typed that way; of codes that clash (THERECANBEONLYONE with JUSTFLESHWOUND or IDDQD, ABACABB with
FINISHHIM) the last one typed counts. A code typed beforehand that was on already stays as it was.
DARTS, DAGGERFALL, LIGHTSABER, GUNSHOT and BEATEMUP (on the map) last one fight only: typed in a fight, for the rest of it (typed again:
off); typed beforehand, for the next one. DAGGERFALL and BEATEMUP cannot be typed in a fight, only beforehand.

| Code | Effect |
|---|---|
| ROCKETMAN | The knights fly: hold the secondary button to rise, let go to fall; they walk and strike in the air |
| LUNAR | Moon physics: every blow sends the one hit flying a little away (a blow that flings: much farther), slowly as on the moon; the knights and the walking monsters move at half speed; the secondary button makes a knight jump (a long, floating moon jump). With ROCKETMAN on too: holding the secondary button flies, rising faster, and let go the knight floats down slowly |
| MINEFIELD | Ten mines (small black marks) at random places on the ground, across the whole width and from the screen's bottom up to as high as the knights' feet can go; none starts next to a knight. They show for five seconds, then can no longer be seen, but they still go off. A knight whose feet touch one, the Black Knights too, is blown up, as by the troll's crush, in its own colours (the plain death with gore off, K12, K16 or `death_animations = off`). A monster or computer knight that walks on one simply dies; the dragon and the Guardian do not set them off, nor does anything in the air. This fight only. |
| JUSTFLESHWOUND | The players' knights lose no hit points from hits (the instant kills of the monsters' special attacks still kill) |
| THERECANBEONLYONE | Every hit kills |
| FAIRFIGHT | The monsters still to come come at once (up to six on the screen) |
| YOUANDWHATARMY | Twice as many monsters in all |
| FORE | The knights' blows fling the knights they hit, as a troll's blow |
| ABACABB | Three times the blood at every hit (with blood on), and a knight dies at once by a death animation: by the blow (split, thrust, back strike, dagger), else the beheading. Gore = More in the first menu (D76) gives the same without the code, also with the cheat codes off |
| FINISHHIM | A knight that a blow kills dies at once by the death animation of that blow (else a knight's blow beheads it, a monster's leaves the game's fall) |
| DARTS | Endless daggers: every knight (the players' and the computer's) gets back each dagger it throws; one with none is lent one for the fight. This fight only |
| DAGGERFALL | Only in the first menu or on the map, for the next fight: daggers rain from the sky, two or three a second, each falling straight down, point first, at a random place where the knights walk. One that hits strikes as a thrown dagger does (the same hit, damage and reaction), to knights and monsters alike (not the dragon or the Guardian); Daggerward protects |
| BEATEMUP | Only in the first menu (then for every practice fight until the game is started again) or on the map (for the next fight): hit point bars at the top of the screen, below the practice score's line. The computer's side (all the monsters together, those still to come counted too, or the Purple, Black or white Knights, the dragon, the Guardian) has one yellow bar; each player's knight has its own bar in its colour, in the order the knights start from the left, or with teams each team one bar in its colour. A bar shortens as its side loses hit points. The practice score shows from the first fight on (0 - 0) |
| LIGHTSABER | Every knight's sword (the players' and the computer's) is a lightsaber: a straight white line one pixel wide along the blade's middle, the rest of the blade (and the swing's trail) a glow in a dark shade of the knight's own colour. A blow that lands kills at once: a knight by an overhead chop not dodged or riposted (split in two), by a normal attack not blocked (beheaded), by a thrust (run through); a mistimed block also saves it. A monster dies at once from any blow (not the dragon or the Guardian). With gore off, K12, K16 or `death_animations = off` the knight just dies (the plain fall); with `vanilla` it is beheaded. This fight only |
| GUNSHOT | Every knight (the players' and the computer's) fires a musket instead of throwing a dagger: no wind-up, the arm goes straight out with a bang (the whip's crack) and a small black ball flies three times as fast as a dagger. A ball that hits takes all the hit points of a knight, a ratman or a trogg; any other monster takes 10 a shot, as much as a new knight's overhead chop (the knight dies by the dagger's death animation, the plain fall with gore off); a ball hits what a thrown dagger would (the ratmen too) and never a knight that is dodging, whenever the dodge started; Daggerward still protects. Each shot spends a dagger as a throw does (with DARTS: endless shots). This fight only |

With one human knight in the fight:

| Code | Effect |
|---|---|
| IDDQD | Against monsters (and computer knights), every player's knight takes no damage from ordinary hits (special attacks that kill still kill), also in co-op; this fight only. With players' knights against each other it does nothing |

## On the map

| Code | Effect |
|---|---|
| WEPL | The four keys for the knight whose turn it is (also in the item screen) |
| MOONWALK | The moon goes on to its next phase |
| HOMESICK | The knight whose turn it is goes to its home village |
| SIRNEVERTIRED | No movement is used up this turn; end it with E or by doing something |
| HEREBEDRAGONS | The dragon lives again (if it was killed) and goes for a random knight |
| DRAGONSLAYER | The dragon lives again (if it was killed) and goes for the knight whose turn it is |
| FROGPRINCE | The knight becomes a frog (three days), or a frog a knight again |
| BACKFORSECONDS | All the lairs as at a new game (monsters, treasure and keys) |
| BLACKDEATH | The computer's knights become Black Knights: strength, constitution and endurance 5, the claymore (or a Sword of Sharpness they hold), battle armour, full hit points, and black in fights (until DOSBox-X is closed; their stats stay) |
| SIRWALKSALOT | Unlimited walking on the map for all human knights, on until typed again; end a turn with E or by doing something. Computer knights keep their own limit, or their turns might never end |
| IDROPPEDMYKEY (or IDROPPEDMYKEYS) | Shows who holds each of the four keys: a knight, the dragon, the High Temple or a lair. The lairs holding one glow on the map until the turn ends |
| SIRPICKSALOT | The Valley of the Gods opens with any number of keys, also none, on until typed again |
| LOADEDDICE (or LOADEDDIE) | Loaded dice: every throw in the tavern's dice game wins, until the knight leaves the tavern. Also typed in the tavern itself, where it holds from the throw being made on. Which win comes is still random, at the game's own odds (a triple is rarer than a pair); the bet and the payout are the game's |
| SIRCURSED | The knight whose turn it is gets the ratmen's curse, as from a ratman's bite: a life lost at each moon phase (with `ratmen_disease = on`, the default), until cured. Typed again, it takes the curse off (D166) |
| SIRBLESSED | Takes the ratmen's curse off the knight whose turn it is, as the healer does; nothing without the curse (D166) |
| SKIPCOMBAT | Fights are skipped, on until typed again (the same sound both times). A human knight entering a lair wins at once: no fight, straight to the chest, the lair counts as won (its monsters beaten; the chest's special items are rolled at this first look as after a fight), the catchup loot as after a win, the turn's movement used up as after a fight, but no experience. The dragon that catches a human knight is beaten at once: its hoard, the dragon dead, no experience, no Scroll of Protection used. Not skipped: a knight against a knight (human or computer), the Guardian in the Valley, computer knights' own lair fights and the practice. As SIRWALKSALOT, it stays on over a new game until typed again or DOSBox-X is restarted, and a save state keeps it as it was when saved (D122) |

## In the tavern (clicks on the picture)

With `cheat_codes = yes`, a click on two spots of the tavern's picture (x, y as `pointer_coordinates` shows them, D86):

| Spot | Effect |
|---|---|
| x 9-37, y 32-56 (top left) | Gold up to 999 (more is kept) |
| x 189-229, y 50-69 | +10 gold (at most 32 767) |

## In the first menu

| Code | Effect |
|---|---|
| HOTSTUFF | The dragon's fight: player 1 is the dragon. Arrows move it (left and right, nearer and farther); fire with forward (right) = the long, far fire; fire with forward and down = the short, near fire; fire alone (or with another direction) = claw and bite, which eats a knight it holds. It takes the keys when its last move is over, as it chose before by itself. A knight that comes close in front of it (also stepping up or down there) gets its paw at once, whatever the keys: a push away to the right, not the bite. |
| DIRTYRAT | The ratmen's fight (as key 1): player 1 is the ratman. A direction leaps that way (as the ratmen move, but quicker); fire = its swing; fire and down = its thrust; the secondary button = it leaps up into the tree. In the tree it stays as long as you like: the secondary button hangs the knight below it (that knight breaks free with fire and down, on its own keys), fire = it jumps down at its knight, a direction = a leap down that way. It takes the keys when its last move is over. |
| CLUBMEMBER | The trolls' fight (as key 9): player 1 is the troll; off the screen's edge it first walks back in by itself (fire still strikes). A direction steps that way (left and right also turn it); fire = its push (the club swing that flings); up and fire (also up, forward and fire) = its overhead blow. |
| JUMPSCARE | The Baloks' fight (as key 7): player 1 is the Balok. The Balok moves only by jumps: a direction hops that way (left and right also turn it; up and down farther and nearer). A hop up or down crushes a knight it comes down on at once, as the computer's Balok does (the dragon or the Guardian would take one blow instead); a hop only left or right crushes nobody. Fire = its swing, which flings; fire and down = its grab (then its bite or squeeze, as the game's); the secondary button = it grabs a knight in front of it (within its reach, level with it) and crushes it to death, or with none there it makes a big jump forward (with up or down also farther or nearer) that crushes a knight it comes down on. |
| TROGLIFE (or TROGGLIFE) | One of the troggs' fights at random (as key 3, 4 or 6): player 1 is the trogg. A direction steps that way (left and right also turn it); fire = its sideways blow; up and fire (also up, forward and fire) = its overhead blow; a spear trogg has its one thrust (fire, with or without down). |
| SWAMPTHING | The mudmen's fight (as key 8): player 1 is the mudman, once it has come up out of the mud. A direction steps that way; fire = its blow, and a knight it hits it holds for a moment (shorter than the computer's) and pulls under unless the knight breaks free (fire and down, on that knight's own keys); the secondary button (or fire and down) = it sinks into the mud and comes up beside the nearest knight (within 100, level with it), pulling it under; with no knight that near it just stands up again. Coming up out of the mud the first time it just stands up; only its own sinking grabs from below. When it has pulled a knight under it leaves, and player 1 is the next mudman. |
| TOOEASY | Harder fights, on until TOOHARD or JUSTRIGHT: a monster hit again within a third of a second does not flinch (no keeping it reeling with quick blows: it strikes back); in co-op the monsters go for a weaker knight before a stronger one; the dragon attacks without its pauses. Against the cheese: trolls, troggs, mudmen, the Guardian and the computer knights no longer walk up or down into a knight's blade (the trick of stepping off their level and striking as they come level): off its knight's level a monster keeps out of reach and comes in only once level, so it has to be fought face to face. Every fight, the game's and the practices. The anti-cheese part alone, without the rest of TOOEASY: `anticheese = true` in `custom_rules.ini`. Fights with Black Knights (the B key's practice, and once BLACKDEATH was typed, every fight with a computer knight) always use all of TOOEASY; after them the rules are again as before. |
| TOOHARD | Easier fights, on until TOOEASY or JUSTRIGHT: the players' knights lose half the hit points of an ordinary hit (rounded up; the instant kills of special attacks still kill), and in co-op the monsters go for a healthier knight before a weaker one. Fights with Black Knights use TOOEASY's rules anyway |
| JUSTRIGHT | The game's own fights again (TOOEASY and TOOHARD off) |

HOTSTUFF, DIRTYRAT, CLUBMEMBER, JUMPSCARE, TROGLIFE and SWAMPTHING start their practice fight at once. Player 1 (the arrows, Enter and
right Shift) is the fight's one monster once it has walked in (no other monster comes: when it falls, the knights have won); the number
of players chosen is the number of knights, each with an input of its own:

| Players chosen | Knights (their inputs) |
|---|---|
| 1 | knight 2 (W A S D, Tab, left Shift) |
| 2 | knights 2 and 3 (W A S D; joystick A) |
| 3 | knights 2-4 (W A S D; joystick A; joystick B) |
| 4 | knights 1-4 (knight 1 on the third key set: I J K L to move, B to attack, N the secondary button) |

So with 4 players five people play. Controllers past the second can be bound to the third key set (or to W A S D)
with a key mapper such as AntiMicroX or JoyToKey; DOSBox-X itself takes two controllers.

The *secondary button* is right Shift for player 1, left Shift for player 2, N on the third key set, or a
controller's second button (circle on a PlayStation pad, B on an Xbox pad); the first button is fire.
