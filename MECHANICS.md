# Carabs: how the game plays

Carabs is a browser game: `web/Carabs.html`, double-click to play.

## Game mechanics

* Three difficulty levels, chosen on the level start screen before every level (harder pays more: pay ×0.75 / ×1 / ×1.5): Shway Shway (Easy), Yalla Yalla (Medium, default), Allah Yustur (Hard). They change the time given, damage taken, how fast heat builds and fades, and how many, how fast and how aggressive the police are. Hard pays 30% more, Easy 20% less.
* Timed run: pick up your Carabs in order. The clock for each stretch is worked out from how far it really is along the streets, plus spare seconds (8 / 3.5 / 2.5 by difficulty). Each level asks for a slightly higher average speed than the one before (Medium: 9 m/s on level 1, about 12.8 by level 40).
* Parked cars are cleared from around every pickup and the destination.
* Carmuta Boost: women under a pink light give 7 seconds of extra speed (40% faster, no damage). They jump into the car and disappear inside; they do not count as Carabs.
* You count as 1; each Carab makes the car slightly heavier.
* A destination per level: 40 stories that then repeat. There are 10 hand-built buildings; stories 11 to 40 reuse one each (`lm` field in `DEST`) with their own sign text; reaching it with all your Carabs ends the level as a win, police or not (owner, 2026-12-17: "getting to the target should end the level"). Each star still on you at arrival takes 10% off the level pay (shown on the pay screen and next to the destination distance).
* Arcade car handling, handbrake, wall and car collisions.
* Damage: walls from 10 m/s, cars from 9 m/s, police from 8; multiplied by 0.4 / 0.6 / 0.85 by difficulty. Self-repair starts 2 s after the last hit (3.5 a second, 5 while limping); a pickup heals 25. Limp mode at zero health, wrecked on a big hit while limping.
* Visible damage: smoke from the bonnet below 40 health.
* Garages: repair, respray only when no cop sees you, cooldown.
* Cars (`CARS`, each with a `style` body shape): Abu's Sedan (free), Hot Hatch 700, Baba's Pickup 1100, Big Jeep 1600, Wedding Van 2400, Sheikh's SUV 3400, Gulf Special 5000. Upgrades: Engine, Tires, Armor, three steps each, bought per car.
* Looks, bought per car in the Garage: paint 150 a colour, stripe 100 a colour, underglow 600 a colour, aerial flag 200 a colour, spoiler 400, roof rack with luggage 400. They change nothing about how the car drives.
* All Carabs sit inside the car; nobody rides on the roof.
* Traffic on the road network, patrol cars, taxis.
* Pedestrians dodge, wait and cross; hitting one gives a star.
* Wanted: heat only from hitting people or from things a patrol car sees. Police cars per star on Medium 1 / 2 / 3 / 4 / 5. Police top speed is a share of yours that grows with the stars (Medium 78% at one star to 99% at five; never faster than you except on Hard). Busted after 3 s boxed in (4.5 Easy, 2.5 Hard), 15% fine. Line of sight; hiding cools you down (starts after 1.2 s hidden; 0.65 / 0.45 / 0.35 stars a second by difficulty, a third of that with the helicopter up); police search the last seen spot. While wanted, a pill just under the car says POLICE SEE YOU (red, with a red screen edge) or HIDDEN · clear in Ns (teal) with a meter that drains as the heat cools. Later levels start already wanted: 1 star from level 8, 2 from level 16, 3 from level 28 (one less on Easy); the clean-run bonus then means no heat beyond what you started with.
* On Medium cops ram and block roads from 3 stars (Easy 4, Hard 2), spike strips and helicopter from 4.
* Breakable poles, benches, bins; parked cars and hit traffic get shoved.
* Expressway barriers and elevated highway collisions.
* Credits, 3 cars, 3 upgrades, saved progress, best time per level.
* Mini-map.
* Radio: 20 live stations; clicking it pauses the game and opens the station panel.
* Sound effects and engine sound.

## Look

Bloom and colour grade, quality presets, title screen with logo, a hand-built landmark for each destination.
* Progress (level, credits, cars, upgrades, looks, difficulty) is kept in the browser (localStorage key `carabs-save`) and survives a refresh. A returning player sees "Kammel!" (Continue · Level N) and "Min el Awwal" (New game, asks "Akeed?" once before wiping); a new player sees "Yalla!".
* Garage has three tabs (Cars, Upgrades, Looks) so nothing needs a long scroll; Drive and Back stay at the bottom.
* Graphics quality: Auto (default), High, Medium, Light, Low, Lowest. A red notice on the main screen appears when the browser is drawing without the graphics chip. Auto steps down when the game runs below 50 frames a second and remembers the step for next time.
* No graphics chip: the game detects it, starts on Lowest and tunes the picture resolution by itself to stay smooth; a note on the main screen explains the simplified picture and how to turn on graphics acceleration in the browser settings for full quality.
