# Change log: v142, Version 1.61.1, progress from every device is added together (2 January 2027, branch `sync-fix`)

The owner's report: 8 Prestige Points and 36 achievements on the laptop, 149 and 44 on the phone, one account. **Update required** (`required` is 142), because an older game can still put less online. The engine did not change. Build 141 is the Prestige Shop, which is not released: it has to be merged on top of this and needs a number above 142.

**What went wrong, both repeated on build 140 in a simulation**

- **An old tab.** Every `save()` wrote the whole progress from that tab's memory. A second tab of the same browser wrote its older progress over the newer one, and uploaded it with the newer `rev`, which both tabs share. The server took it, and other devices then took it over without a question, because nothing was new on them.
- **A log-in that had ended.** When another device logged in and this one's token was over an hour old, `token()` set `out` to 1 and the game went on. Nothing was uploaded, and only the button Log In Again said so.

**What is new, all in `BLEND` and `ACC`**

- **`BLEND.join(was, on, here)`** adds two versions up. `was` is the last save both came from, and each device keeps a copy of it (`-base-<account>`). With it, points are exact: what each side earned, less what each side spent, and a thing bought on both sides is paid once. Without it (the first time, or after an older game wrote), points are never below the higher of the two. Purchases, achievements, the Library and records are never lost. A run that was finished on two devices is paid once (`s` in the list of past runs is when it began). Two different runs are the only question left, and the other one is paid out like with New Run.
- **`BLEND.goesOn`**: an online save that lacks an achievement, a purchase, battles or points ever earned is not taken over any more, it is added up.
- **Two tabs:** `alone()` in `save()` sees that another tab saved, adds both up and starts that tab again. Never during a battle.
- **Not saving online:** a line on the main menu (`ACC.warn`), and a banner when a log-in ends during a run.
- **Log-in screen:** it shows the version (`VERSION_`, change it together with the one in `title`), and an update starts there too while nothing is typed. Before, that screen never updated by itself.
- **Log out without internet:** what was not online waits on the device (`-shelf-<account>`) for the next log-in there. The same when somebody else logs in.
- **A guest or an old save on the device, and an account with progress:** Add It or Leave It Out, instead of Replace It.
- **For a rescue by hand:** the last two saves that were replaced are in `witches-and-wizards-2-past` on that device.
- **Server, NOT RUN YET:** `accounts/history.sql` keeps older copies of every online save (`saves_past`), with `ww_past` and `ww_restore` for the team. The game works without it. Then `update public.ww_min set build = 142;` stops older games from saving.
- **Tests:** `tests/t142.js` (rules, and 400 random games on two devices), `tests/accounts/devices.js` (the real game on several simulated devices, tabs and mystix.games, needs jsdom), `tests/accounts/history.py`. **Not tested:** real phones, installed apps, the real server.
- **Way back:** build 140 is commit `4126a23` on `main`, under a number above 142. Saves of 142 open in 140.

# Change log: v140, Version 1.61, terms at sign-up (2 January 2027, branch `boosts`)

The owner's ask, same version number. The update is not required (`required` stays 139), the engine did not change. No database change, and not in the mail, because it isn't gameplay. mystix.games has the same since site commit `cd0a088`.

- **Sign-up:** a box that starts unticked, "By creating an account you agree to our Terms and Conditions and Privacy Policy", with links to both pages on mystix.games. Unticked, nothing is sent. It is in `register` and in the username step for new Google, Discord and GitHub players (`comeBack`).
- **Where:** `AGREE` and `agreed`, just above `register`. In a browser the links open a new tab. In the apps they use `_self`: the apps hand mystix.games addresses to the device's own browser, and the desktop app refuses new windows.
- **Only the form checks it.** The server does not, and nothing is stored.
- **Not tested:** installed apps, real phones, a real sign-up.
- **Way back:** build 139 is commit `f4d5876` on `main`, under a number above 140.

# Change log: v139, Version 1.61, a full family (2 January 2027, branch `boosts`)

The owner's ask, same version number, 1.61 mail edited in place. **Update required** (`required` is 139): the engine changed. No database change, no new save fields, nothing for the website.

- **Full family, for every class:** while all 8 cards of the battle deck are of one family, each has +4 on top of everything else. It ends with the first card that leaves the deck. Adopted counts as family. A Rogue's deck of 7 cannot have it. Underdog's fixed -10 stays. Computer opponents do not have it, other players do.
- **Where:** `KINFULL` (the numbers, and `only:1` would limit it to Family Reunion), `fullKin`, and `outfit`, which now wraps `outfitK`. It is worked out with the deck and never saved. `e.kinup` is for the line on the card's page. Library: the Families page and the Families list in How It Works.
- **Tests:** `tests/t132.js`, which also covers Family Reunion's -4 of build 133. **Not tested:** phones, installed apps, an online match.
- **Way back:** build 138 is the commit before this one on `main`, under a number above 139.

# Change log: v138, Version 1.61, public profiles (2 January 2027, branch `boosts`)

Same version number, the update is not required, the engine did not change. In `see()`: no Global Chat comments on a public profile any more, a View All button after the last achievement, and the dates of achievements are right (they showed 1970). **Database:** migration `v161_profile` (`mx_page` in the website's `pages.sql`: `chat` is gone, `all` is new). The website has the same. **Way back:** build 137 is commit `f617794` on `main`.

# Change log: v137, Version 1.61, skip runes and grimoires (2 January 2027, branch `boosts`)

The owner's request: rune packs and grimoires can be skipped, like card packs, but without coins. Built on top of build 136. **Update required** (`required` is 137).

| What | Was | Now |
|---|---|---|
| Rune Packs and Grimoire Packs | You had to choose | Skip, for free and for no coins. With 2 to choose, you can also stop after the first (I'm Done) |
| A single random rune or grimoire | Discard: the first of each kind was free in a run, then 5 coins | Skip, always free |

- Card packs still pay for a skip, and Training Packs work as before.
- In the code: `canPass` is true for every `pick` of a rune or a grimoire, and `pass` ends it. `canBin` is left for anything else that comes on its own.
- **Tests:** `tests/t138.js` is new and in `run_all.sh`. `t81` now names its boss, because the curse of Ken the Great could change the towers that it measures.
- To go back: build 136 is commit `a2af323` on `main`. It needs a build number above 137.

---

# Change log: v136, Version 1.60, boosts that scale and boss curses (2 January 2027, branch `boosts`)

The owner's request: sort every boost into four tiers, turn simple flat boosts into ones that grow, make separate multipliers multiply each other, add repeats and conversions, and weight what is offered by how far the run is. Built on top of build 135. **Update required** (`required` is 136): the engine changed.

**New (12)**

| Boost | Tier | What it does |
|---|---|---|
| Notches (`notch`, rare) | 2 | Each card gains +1 for every 6 enemies it has beaten this run |
| Battle Rhythm (`rhythm`, epic) | 2 | Win without losing a tower: troops move and attack 4% faster for good, up to 100% |
| Fat Purse (`purse`, rare) | 2 | 1% more troop damage for every 2 coins held when a battle starts, up to 200% |
| Upper Hand (`upperhand`, rare) | 3 | X1.5 damage to troops above half health |
| Motley Crew (`motley`, epic) | 3 | X1.15 damage for each different family in play |
| Extra Helping (`helping`, epic) | 3 | Cards that bring 3 or more troops bring X1.5 as many |
| Kingslayer (`kingslayer`, legendary) | 3 | Deck cards are X1.05 stronger, and X1.05 again for every boss beaten |
| Opening Act (`firstact`, rare) | 4 | The first card of every battle is played twice. Not champions |
| Last Words (`lastwords`, epic) | 4 | What your troops and buildings do at death happens twice |
| Double Tap (`doubletap`, epic) | 4 | Every 3rd attack of each troop is made twice |
| Iron Heart (`ironheart`, relic) | 4 | Troops add 10% of their bonus health and shields to each attack. They walk 10% slower |
| Mana Engine (`engine`, relic) | 4 | Mana 10% faster, and 2% more troop damage for every 1% of extra Mana speed. Towers have 15% less health |

**Changed**

| What | Was | Now |
|---|---|---|
| Whetstone | Retired. Melee troops dealt 12% more damage | Back. 12 more damage, a number and not a percent, for each melee attack, and 1 more for every 3 enemies beaten by melee |
| Long Quiver | Ranged troops reach half a tile further | The same, and 1 more damage for every 4 enemies beaten by ranged |
| Wide Brim Hat | Retired. Spells covered 15% more area | Back. Spells cover 15% more area, and gain +1 for every 10 cast |
| Mason's Trowel | Retired. Buildings lasted 40% longer | Back. Buildings last 40% longer, and each one standing at a win gives all of them 30 more health |
| Deep Breath | Retired. 2 more Mana at the start | Back. Start with 2 more Mana, and 1 more for every boss beaten, up to 5 |
| Oak Shield | Troops that cost 5 or more ignore the first hit | The same, and 1 more hit for every 2 bosses beaten |
| Bone Collector | Up to +10 | No limit |
| Grand Finale | The text left out that troops are X2 stronger from 2:00 | The text says it. Nothing else changed |
| How boosts add up | Each boost was worked out where it was used | One fixed order, and every X multiplies every other X |
| What is offered | Any boost of a rarity was equally likely | The rarity is rolled first, as before. Within it, the weight depends on the tier and the stage (`WEIGH`). Repeats and conversions never come before round 7 |
| Endless | Opponents grew by the same step every prestige | The same until Prestige 4. From Prestige 5, their troops, buildings and castles also get a health multiplier (`TOUGH`): X2.5 at Prestige 5 on Apprentice, X2.65, X2.98, X3.51, X5.37 at Prestige 10, X25.4 at Prestige 15. Their damage does not change |
| Boss fights in Endless | The boss, its restriction, its helpers and its marks | The same, and a curse of its own, for that fight only (below). From Prestige 5 a second boss joins, with its restriction and its curse |
| The round before a boss | The boss showed when you got there | From Prestige 1, the shop and the screen before the fight also show the next boss, its second boss, restrictions and curses, one round early |

**Boss curses (12 new, `BANES`)**

From Prestige 1, only in the fight with that boss, never in the first run and never in a match. They get stronger every prestige and stop growing at Prestige 8. Nothing in them is random.

| Boss | Curse | What it does | Prestige 1 | Prestige 5 | Prestige 8 |
|---|---|---|---|---|---|
| The Bone Warden | Thin Bones | Your troops have less health | 6% | 20% | 33% |
| The Mimic | Stolen Treasure | Your last artifacts do nothing. Boss artifacts do not count | 1 | 2 | 2 |
| The Executioner | Tallest First | Your strongest cards lose half of their bonus | 1 | 3 | 5 |
| The Weaver | Sticky Floor | Your troops walk slower | 10% | 33% | 50% |
| The Glutton | Crumbs | Your Mana fills slower | 5% | 15% | 27% |
| The Minotaur | Closed Paths | After you play a troop or building, its lane is shut to you. Spells still work | 3 s | 7.5 s | 12 s |
| The Hydra | Cold Blood | Your troops attack slower | 10% | 29% | 45% |
| The Puppet King | Long Strings | Your troops and buildings take longer to get ready | 0.8 s | 2.4 s | 4 s |
| The Court of Shades | Fading Memories | Every card you play makes your next ones weaker, down to 35% | 1% | 4% | 8% |
| The Clockmaker | Ticking Down | Your towers lose some of their full health every second | 0.4% | 1.5% | 2.1% |
| The Dealer | House Cut | Every 3rd card you play costs more Mana, up to 10 | +1 | +2 | +4 |
| Ken the Great | Tiny Towers | Your towers have less health and do less damage | 20% | 60% | 85% |

- **The wall:** whole runs on Apprentice from the start of Prestige 4 until they lose (36 each, weak, average, good and top builds). Past Prestige 4: 31, 61, 86, 92%. Past Prestige 5: 0, 17, 44, 44%. Past Prestige 7: 0, 3, 11, 17%. In build 135, 71% of weak runs got past Prestige 4 and 58% past Prestige 5 (24 runs).
- **How close they are in power:** the same strong builds against the same bosses, with one curse at a time. At the strength of Prestige 6 each costs 4 to 12 points of win rate, at Prestige 8 3 to 14 (96 fights each, give or take 4).
- **Second boss (`secondOf`):** from Prestige 5, always one of the six bosses of rounds 3 and 6, rolled with the run's opponents, so it does not change when you reload. It brings its restriction and its curse, not its body. The Court of Shades already brings two bosses, so it gets the curse of the first one and nothing else.
- **Ken the Great:** everything he had is unchanged. Tiny Towers and the second boss come on top.

- **How a number is made now:** base, then flat additions, then percent added together, then every multiplier, then conversions. Repeats run last (`AGAIN`, `again`). The order is written above `stat` in the code.
- **Counters** (`S.feats`, `S.slain`) are kept during a battle and banked once, in `banked`. A lost battle banks nothing for Battle Rhythm.
- **Not changed:** multiplayer matches. The new and returned artifacts are not offered there (`SOLOART`), and the chances there are even.
- **Saves:** runs saved in build 135 open and go on.
- **Tests:** `tests/t136.js` (boosts) and `tests/t137.js` (curses, second bosses, Endless health) are new and in `run_all.sh`. `t81`, `t110`, `t111`, `t113`, `t123` and `t94` were changed where numbers changed on purpose.
- **Simulated runs** (computer player, Apprentice, 20 runs, 60 boss fights for each prestige): with the new boosts 91, 98, 95, 83, 83, 70, 60, 58 and 41% won from the first run to Prestige 8. Without them 90, 98, 91, 63, 31 and 16% up to Prestige 5. Build 135 (30 runs): 86, 90, 92, 84, 73 and 65%. Kingslayer alone won 22 of 24 at X1.1, and 17 of 24 at X1.05; no boost won 6 of 24.
- **Not tested:** real phones, the installed apps, logged-in play, and matches between two people online. Screens were checked in WebKit, the engine of Safari, at phone and PC size.
- To go back: build 135 is commit `7a72a7c` on `main`. It needs a build number above 136.

# Change log: v135, Version 1.52, chests that froze (1 January 2027, branch `chest-fix`)

Reported by the owner: a run on one account was stuck on a chest with a reward called "undefined". Built on top of build 134 with everything in it kept. Only screens changed: the engine is the one of build 134, and no numbers changed. **Update required** (`required` is 135), so that everyone gets it. No database change, nothing for the website.

| What | Was | Now | Where in `index.html` |
|---|---|---|---|
| The Collector's Cards in a chest (since build 116) | The chest screen had no name and no picture for this reward (`stash`). It showed "undefined", and the missing picture stopped the screen: the bonus could not be turned over and Continue never came. Loading the run again led back to the same screen | It has its name and a picture of its own: his sack with three cards. The pack that opens after it and the summary use the same picture | `SP.stash`, `SHORT` |
| Any opened chest after a reload (since build 116 or earlier) | If you closed or reloaded the game between opening a chest and Continue, the rewards came back without a Continue button. The screen asked where the chest stands before it was drawn | Continue is there | `chest`, `spoils` |
| A picture or short name that is missing | Stopped the whole screen, or showed "undefined" | The space stays empty, the console says which picture it is, and the reward shows its full name | `NA.icon`, `SHORT` |

- **Runs that are stuck go on.** A run saved on that screen by build 134 opens in this build with all of its rewards, and nothing has to be changed in the save. The coins of the chest were already paid.
- **Tests:** `tests/t135.js` is new and in `run_all.sh`. It checks that everything a chest can hold has a name and a picture. It fails on build 134.
- **Not tested:** a real browser, real phones, the installed apps and logged-in play. The screens were run in a simulated page (jsdom).
- To go back: build 134 is commit `21ec6ea` on `main`. It needs a build number above 135.

# Change log: v134, Version 1.52, the bosses (1 January 2027, branch `bosses`)

The owner's request: refine the seven bosses' rules, arena effects, goons, marks and level scaling, and add new bosses for diversity. **Update required** (`required` is 134): the engine changed. No database change. Built on top of build 133 with everything in it kept, and with the -4 of Family Reunion, which the second of the two builds 133 had overwritten on `main` (`dd089a4`). Runs saved by build 133 play on (`node tests/oldsave.js index.html old.html`): a boss that was already waiting keeps its first goons.

**Five new bosses, 12 in all.** Every number below is for a level 3 boss.

| Boss | Where | Restriction | Arena effect | Boss Mark | Artifacts |
|---|---|---|---|---|---|
| The Weaver (`weaver`) | Rounds 3, 6 | Sticky Hands: a played troop or building webs its place in the hand shut for 8 s. A spell tears every web. 3 webs at once: 2 Spiderlings | Cobwebs: every 16 s a web on both bridges. The first troop to walk in is stuck for 4.5 s | Egg Sac | Silk Thread, Long Legs |
| The Glutton (`glutton`) | Rounds 3, 6 | Feed Me: every 18 s he eats the cheapest card in play. Nothing there: he bites 8% off the healthiest side tower | The Roast: every 20 s, on the left and right bridge in turn. Whoever gets there first is healed fully and 30% faster for 10 s | Gorging | Carving Knife, Covered Dish |
| The Minotaur (`minotaur`) | Rounds 3, 6 | Seeing Red: every 15 s a ghost bull charges down the lane of your last card. 680 damage. A building stops it | The Maze Turns: every 22 s all troops are in the other lane | Stubborn | Broken Horn, Ball of String |
| The Clockmaker (`clockmaker`) | Round 9 | The Clock Strikes: with every 6th card, your side stands still for 4 s | Two Clocks: one lane 30% faster, the other 30% slower. They swap every 20 s | Wound Up | Stopped Watch, Hour Hand |
| The Dealer (`dealer`) | Round 9 | The Contract: sign 1 of 3 before the fight (`PACTS`, 9 kinds). They take something for this fight, and pay 0, 20 or 40 coins for a win | High Stakes: every 25 s, all troops do 12% more damage, up to 5 times | Aced | Red Quill, Ace Up Your Sleeve |

Each one also has a body with three views in the new art, a portrait with faces, a voice, a dialogue box, an entrance, music (a theme, an entrance and a farewell), a story in three parts, three waves of goons and a Boss Card.

**The seven older ones, and all of them together**

| What | Was | Now | Why | Where in `index.html` |
|---|---|---|---|---|
| The Executioner's sentence | A random card out of the 3 most expensive | The card you have held the longest. Your hand marks it "Next", and the strip above the arena counts down | You could not plan for it | `nextUp`, `curse` |
| The Mimic's chests | Your towers opened both by themselves: 2 Mana and 3 Snappers, every time. Fights went the same way with or without them (81% won both ways) | Towers leave them shut (`sealed`). A troop, building or spell has to open them, so you pick a lane. The trapped one shows its teeth now and then, and holds 4 Snappers at level 2, up to 7 at level 8 | Nobody ever had to choose | `canAim`, `snaps`, `OVERX` |
| The Bone Warden's rot | Only stopped you from deploying there. Fights went the same way with or without it (65 and 64% won) | Your troops on foot also lose 3 to 6% of their health a second while they cross it. Breaking a grave still wins a row back | An arena effect has to matter, and so does breaking a grave | `gnaw`, `torment` |
| The Puppet King's drawbridge | The first bridge to go up was random | Always the left one first | Something you can learn | `torment` |
| The Court of Shades | Two out of three echoes | Any two of the six bosses of rounds 3 and 6 | It had 3 pairs. Now it has 15 | `echoes` |
| The Court in the dark | | Warnings and clocks are drawn on top of the dark | A warning you cannot see is not one | `bossOver` |
| Goons | The same groups every time | Two or three possible groups for each wave, rolled with the opponents. The screen before the fight shows the ones that are coming | Replay value | `more`, `groupsOf`, `gangOf`, `crewOf` |
| Levels | 5. Nothing got worse after that | 8. New numbers for levels 6 to 8 | On Extreme, bosses stood still from Prestige 1 on | `TOPLV`, `numbers` |
| Boss Fury | | From level 6, once one of its side towers falls, everything it does on a timer comes round 25% faster. Warnings stay as long as they were. Not for Ken | The end of a late fight had nothing of its own | `FURY`, `wrath`, `raging` |
| Who is waiting | Random, with the last final boss left out | The bosses you have not fought for the longest are first in line: 2 of the first 4 in rounds 3 and 6, 1 of the first 3 in round 9 | The same two kept turning up | `drawBoss`, `FRESH`, `RECALL.boss`, saved in `ui.lords` |
| Strength: how fast their Mana fills | Mimic 0.76, Executioner 1.08, Court 0.77, Puppet King 0.54, Hydra 0.88, Bone Warden 1 | 0.92, 0.93, 0.9, 0.48, 0.85, 0.93 | See the table below | `ease` |
| Boss Marks of the older ones | | The same. Leaving them out made a fight 5 to 13 points easier, about as much as leaving out the goons | They do their job | `MARKS` |
| The Executioner's blade at level 2 | Every 13 s, 780 damage | Every 14 s, 740 damage | Round 6 was the hardest fight of a first run | `numbers` |
| Achievements "Set Free" and "The Whole Story" | Beat all 7 bosses, and 3 times each | Beat 7 different bosses, and 3 times each | So that new bosses do not take them away from anybody or make them harder | `ACHS` |
| Library | 5 levels, one list of goons | 8 levels, every possible group, Boss Fury. New in the glossary: Boss Fury and Contract. Good to Know notes for six of the new artifacts | | `dossier`, `guide`, `KNOW` |
| Boss Rush | | The same rounds and bonuses as since build 127. Who waits there follows the same rule: the bosses you have not fought for the longest come first | | `rollFoes` |

**How hard they are.** The same 450 runs, fought in build 126 and in this one by quick computer players on Apprentice, 4,590 fights. A number is good to about 5 points.

| Won against | First run, round 3 | Round 6 | Round 9 | Prestige 1, round 6 | Prestige 2, round 9 |
|---|---|---|---|---|---|
| The Mimic | 93 to 84% | 90 to 89% | | 67 to 49% | |
| The Bone Warden | 82 to 86% | 91 to 88% | | 53 to 53% | |
| The Executioner | 67 to 72% | 51 to 59% | | 34 to 46% | |
| The Weaver | 71% | 76% | | 66% | |
| The Minotaur | 69% | 78% | | 68% | |
| The Glutton | 71% | 78% | | 49% | |
| The Court of Shades | | | 81 to 64% | 76 to 67% | 20 to 16% |
| The Puppet King | | | 47 to 56% | 48 to 56% | 18 to 16% |
| The Hydra | | | 64 to 64% | 59 to 57% | 13 to 23% |
| The Clockmaker | | | 70% | 62% | 22% |
| The Dealer, small contract | | | 68% | 67% | 18% |
| **From easiest to hardest** | 26 to 17 points | 40 to 30 | 34 to 14 | 42 to 22 | 7 to 7 |
| **Average, all of them** | 6 points harder | 1 easier | the same | 2 easier | 2 easier |

- **Measured again on top of build 132**, because six other releases came in between: 160 runs, 1,720 fights. On average 1 point harder in round 3, 1 easier in round 6, 1 harder in round 9 and 2 easier in round 6 of Prestige 1, good to 4 points.
- **Strong computer players** won the last fight of a first run as often as before (2 points more, good to 5, on 28 runs fought in both versions, before the last changes to the contracts, the rot and the chests).
- **What a contract costs**, in towers of health against not signing: small 0.1, fair 0.3, steep 0.6 on average. Peace and Quiet is the hardest one (0.9). The first version of "Voice" took spells out of the deck, which made it stronger, so it makes them cost more instead.

- **Ken the Great is not changed.** He does turn up less often, because he now shares round 9 with five others instead of three.
- **New in the save:** `ui.lords` (bosses fought, the latest last), `run.pact`, and `gang` and `deal` on an opponent. Old saves work without them.
- **New step before a fight:** the queue item `pact`, in `step1()` and `pactPick`.
- **Not changed:** profile pictures and the lists on the website. Its text for the two achievements still says "all 7 bosses".
- **With builds 126 to 133:** nobody who sits on The Throne can be eaten or moved by the maze, Last Laugh troops are not worth a bite, and the contract "Luck" covers Mythix runes and Vampiric too. Enchantments still work under it.
- **Tests:** `tests/bosses_test.js` (37 tests) and `tests/browser/bosses12.py` are new. `t70` and `t84` count the bosses and were updated.
- **Still open:** nobody has played it on a real phone yet. They are computer players in the tables, not people.
- To go back: build 133 is commit `0de1dae` on `main`. It needs a build number above 134.

# Change log: v133, Version 1.51, add Google, Discord and GitHub to an account (1 January 2027, branch `v1.51`)

Same version number, the update is not required, the engine did not change. A player can add Google, Discord and GitHub to an existing account in the website's profile, and then log in with them in the game too. Only two texts changed here. The work is in the website's repo: `link` in `login.js`, migration `v151_link`, and Allow manual linking is on in Supabase. **Way back:** build 132 is commit `dbb93c1` on `main`.

# Change log: v132, Version 1.51, Family Reunion and the Gambler (1 January 2027, branch `v1.51-family-reunion`, also on `v1.51`)

A patch the owner asked for, same version number, 1.51 mail edited in place. **Update required** (`required` is 132): the engine changed. No database change, no new save fields, nothing to change on the website.

- **New class, Family Reunion** (`reunion`, flag `kin`): 6 decks from 6 different families (`kinDeck`, in `newRun`). Every family can turn up, Spells and Elder Dragons too. A family with fewer than 8 cards (today only the Giants, 5) gives all it has, and random cards of any family fill the rest. Everything random rolls its rarity with `DEAL`, the odds of every other starting deck. 1 champion at most. No promise of a spell or a win condition; decks are redrawn up to 40 times to be playable (`sensible`). The family's own cards come first in the deck, so `famOf(d[0])` names it on the deck screen (`deckName`).
- **Gambler** (flag `wild`, in `classDeck`): each card is as likely as any other, whatever its rarity, with 1 champion at most. Was: card pack odds by rarity. Still 6 decks, all Lucky.
- **Also:** portrait `SP.reunion`, color in `TINT`, the Library's Starting Decks page. The Library's class page comes by itself. Jack of All Trades counts one class more. Multiplayer offers the class like every other.
- **Tests:** new `tests/t132.js`; `t79`, `t80`, `t82` know the class. Run: those and the starting deck and class tests, plus picking the class and a deck in a simulated browser. **Not run:** the whole suite, real phones, the installed apps, an online match.
- **Way back:** build 131 is commit `2174d8b` on `main`, under a number above 132.

# Change log: v131, Version 1.51, log-in and accounts (1 January 2027, branch `v1.51`)

A patch the owner asked for, same version number. The game's rules and cards did not change, but the update is required (`required` is 131), so that everyone has the same log-in. **Database: migration `v151_login`** = `.github/server/login.sql` in the website's repo. The website has the same changes (its `.github/CHANGES.md`).

- **Google, Discord, GitHub:** a new player only chooses a username (`comeBack`, `ww_finish`, whose date of birth is optional now).
- **Add Email and Password:** in the profile of an account without a password (`mx_login` says so). `addLogin` sends a 6-digit code, `prove` checks it, and only then is the password set, on the same account. The same address as the account has gets a log-in code (`/otp`), another address an email change (`PUT /user`, then `/verify`). Inside mystix.games the button opens the website's profile. After that, both ways in work.
- **Date of birth:** no longer asked on the main menu. It is asked when a player without one opens Friends or Global Chat (`age`, `pullF`). The server has the same rule: `mx_friends` answers `age: false` and empty lists, `mx_friend` answers `age`. Sign-up with an email still asks for it. Ages did not change: 4 to 125 is accepted, Global Chat and messages are for 18 and over, friends and friendly battles for everyone with a date of birth.
- **Email sign-up:** the code screen is back in use, because **Confirm email** is on again in Supabase (Sign In / Providers). Emails go through Purelymail (`noreply@mystix.games`). The template "Magic link or OTP" holds the 6-digit code now, like the others.
- **One account per person:** a Google, Discord or GitHub log-in still never joins an account with a password (`mx_no_join`). New: a sign-up nobody verified no longer blocks the real owner of the address. What was typed there is thrown away.
- **Tested:** the flows above in the real pages with a stand-in server and a real Postgres. **Not tested:** the installed apps and real phones.
- **Way back:** build 130 is commit `6f248da` on `main`, under a number above 131. Turn Confirm email off only together with that.

# Change log: v130, Version 1.51, Mythix items last in the Library (1 January 2027, branch `v1.51-library`)

The owner's ask, same version number. Only the Library's order changed: every Mythix item closes its group, as the Mythix grimoires did already, so Adapt now comes after Black Belt. A to Z and Z to A stay by name, and High First starts with Mythix. In `order` (`base`). The engine is the one of build 128, so the update is not required. No database change. **Way back:** build 129 is commit `91f26c0` on `main`, under a number above 130.

# Change log: v129, Version 1.51, the new Library (1 January 2027, branch `v1.51-library`)

A patch to 1.51: same version, same mail. **Only the Library's screens and words changed.** The engine is the one of build 128, letter for letter, so the update is not required. No database change, no new save fields. Built on top of build 128 with everything in it kept.

| What | Was | Now | Where in `index.html` |
|---|---|---|---|
| Sections | 8 | 12, under three headings: Collection, The Dungeon, The Rules. New: Opponents, Classes, How It Works, Glossary. Each has a picture, and the ones with things to unlock show how many you have | `SHELF`, `AISLES`, `SIGN`, `share` |
| How It Works | | More than 30 pages in 5 tabs: Battles, Troops and Spells, Deck and Collection, Runes and Strength, Runs and Shop | `KNOW` (`battle`, `field`, `deckPage`, `power`, `runs`) |
| Glossary | | About 80 words in 5 groups, and Banned, Discarded, Sold, Skipped and Exiled side by side. Players who type "discord" find Discard | `KNOW` (`WORDS`, `LOSS`) |
| Words that explain themselves | | The first time a word like "exile" stands in a text it is underlined, and a tap or the mouse explains it | `GLOSS`, `gloss` |
| Opponents | | All 36, with their plan, the answer to it, their cards and your record, and the 6 rare visitors | `KNOW` (`foes_`, `guests_`) |
| Classes | | Every class with its numbers and cards, and the 4 difficulties side by side | `KNOW` (`classes_`, `modes_`) |
| Good to Know | | On the pages of runes, artifacts, relics, grimoires and stat buffs: what their own text leaves out, such as which cards suit a rune, which relics clash, prices and the boss that unlocks it | `KNOW.more`, `NOTES` |
| Families | Trait and cards | The family's artifact as well | `KNOW.kinMore` |
| Multiplayer | One text, and Competitive "Coming soon" | 6 folds: how to play, battles, the rules, runs, Competitive and medals, friends and chat | `duels`, `MP.book` |
| Search | Cards and boosts | Also words and every page | `leaves`, `LEAVES` |
| On a PC | One narrow column | The sections at the side, pages in up to 3 columns, and a panel beside the cards that shows what you point at | `.libs_`, `.side_`, `#sheet` |
| On a phone | | 3 rows of 4 sections, compact pages that fold | `<style id="libs">` |
| Speed | Every picture was drawn at once | Pictures inside a closed fold wait until it is opened | `paint`, `shut_` |

**Words that were wrong or incomplete, set right by the code:**

- New cards and Rune Packs said that all runes are equally likely. Invisible is 4 times rarer, and only unlocked runes turn up.
- The Enhanced Grimoire Pack left out The Wish, which is rarer than the other Mythix grimoires.
- "All towers are restored after a boss, unless Warlock or Extreme": those get half, and fallen towers stay down. With Glass Castle nothing heals.
- A Boss Card's page gave it the odds of Lucky and Rich cards (50% for 1 Mana, 3 coins a win). It is 20% for 1 Mana each time it walks out, and 1 in 32 for 20 coins after a win.
- Starting Decks left out the Cheapskate.
- Multiplayer called Competitive "Coming soon".

**Where the numbers come from:** the pages read them from `E` while they are drawn, so a later change of a price or a chance shows by itself. What the rules keep nowhere as a number is written by hand, and `tests/library.js` plays those facts out. When it fails after a change of the rules, the page named in the test needs new words.

**When you add something:** a new card, rune, grimoire, artifact, relic, stat buff, class, opponent or difficulty turns up in the Library by itself. A new rule or word needs a line in `KNOW`, above `const SHELF`.

- **Tested:** `tests/library.js` (24 facts), every page, entry, link and search new and revealed in a simulated browser, and `tests/browser/library.py` in Chrome at 340, 390, 1180 and 1600 pixels wide: no errors, nothing runs off the screen.
- **Not tested:** real phones and the installed apps.
- **Seen on the way, not changed:** a boss shakes off some stuns 40% sooner and others 60% sooner, depending on what stuns it.
- **Way back:** build 128 is commit `baaf89e` on `main`, under a number above 129.

# Change log: v128, Version 1.51, High Hopes exiles (1 January 2027, branch `v1.51`)

A patch the owner asked for, same version number. **Update required** (`required` is 128): the engine changed. No database change.

- **High Hopes** exiles the cards you choose instead of banning them, so they leave the run's loot pool like every exiled card. They count for Vampiric and An Eye for An Eye, and Insurance pays for them. Its description, its screens and the 1.51 mail say so. In `step1` (`hopes`), `hopesPick`, `RUNES.highhopes`.
- **Tests:** `tests/t127.js` checks it. **Way back:** build 127 is commit `17c8461` on `main`, under a number above 128.

# Change log: v127, Version 1.51, exile for good, stat buffs, Enchantments and Your Castle (1 January 2027, branch `v1.51`)

The owner's list. **Update required** (`required` is 127): the engine changed. No database change. Runs saved by build 126 play on. Built on top of build 126 (`v1.50-new`, f741d59) with everything in it kept.

| What | Was | Now | Where in `index.html` |
|---|---|---|---|
| Exile | An exiled card could come back with Time Loop, Boomerang or from packs in some ways | It leaves the run's loot pool for good. Time Loop, Boomerang, Twin Pages, the Griffin Egg, packs and the shop never bring it back. Only An Eye for An Eye does | `lostOf`, `homing`, `run.gone` |
| Rune: Vampiric (`vampiric`) | | +1 for every 3 exiled cards. A normal rune. Not in matches | `EXTRA.vampiric`, `VAMP`, `vampOf`, `outfit` |
| Grimoire: An Eye for An Eye (`gr_eye`) | | Choose an exiled card: back in the collection and the loot pool. 2 random cards with 2 or more runes are banned. Only offered with 1 exiled card and 2 such cards | `exiledOf`, `laden`, `canRead`, `rite` |
| Grimoire: Counter Spell (`gr_counter`) | | Takes all stat changes, runes and Enchantments off one card. Negative stat changes too, so it helps an Underdog | `altered`, `counter_` |
| Enchantments | Called permanent effects: Indestructible, Locked, Consistency, Insurance, Boomerang, Gilded, Soulmates | New name. Only Counter Spell takes one off. A ban leaves them on (Consistency keeps its streak), and a card that is discarded, sold or exiled and comes back still has them. They take no rune slot, as before | `PERMS`, `STAYS`, `keepEnch`, `run.ench`, `run.enchOwn`, `setBan`, `tidy` |
| Basic White Girl (`whitegirl`) and Afraid (`afraid`) | Basic White Girl was in no pack any more. Afraid could still be had in matches, from Vigilance, and the Library showed both to players who had met them | Removed. Vigilance (matches only) gives +6 and nothing else. The old rune Insure gives Insurance only. `sync` cleans old runs | `sync`, `GRIMS`, `FX` |
| Mythix runes (Last Laugh, Adopted) | 1 rune slot | 2 slots, and they count as 2 runes wherever runes are counted (Runic Buff, Promotion, An Eye for An Eye). A card from an older run that is past the limit keeps what it has, and a new rune only replaces as much as it needs | `runeSize`, `runesOn`, `crampedBy` |
| Choosing a card for a rune | | A red "(!) FULL" or "(!) NO ROOM" across the card, and a line that says how many slots are taken | `.brim_`, `tight` |
| Mythix relic: Adapt (`adapt`) | | Becomes any relic that can work in the run. The first choice is free. Then once in every shop it can change for 300 coins. As rare as the other Mythix finds: among the 3 relics after a boss, or as a Mythix bonus in a chest | `RELICT.adapt`, `ADAPT`, `adaptable`, `adaptStop`, `become_`, `changeAdapt`, `run.adapt`, `run.adapted` |
| Boss Rush | A boss every 2nd round | One more boss, in round 8. Every boss is 5% harder and the Final Boss 10%: health and hits of boss and towers, a bonus on every card, more runes and a better chance of Unbound cards. Only in runs with the relic. Boss rounds already rolled in a 1.50 run stay until the next prestige | `RUSHAT`, `RUSH`, `rushed` |
| Training Packs | 6, 10 and 16 coins | 9, 15 and 24. Each stat buff you take costs extra by rarity: 1, 2, 3, 4, and 20 for Mythix. You can go below 0. You can take one or none | `ITEM.train*`, `STATCOST`, `statFee`, `canPass`, `pass` |
| Rarity of stat buffs | | The odds of Card Packs (50, 30, 15, 5), and Mythix 3 times as rare as a champion. A Special pack has at least one rare, an Enhanced pack at least one epic | `STATS`, `STATODDS`, `rollStat` |
| New stat buffs | | Random Buff, Common Buff, Rare Buff, Runic Buff | `step1` |
| Changed stat buffs | | Overpowered is epic: +5 on one card, -1 on 5 others. High Hopes: ban any number, then 1 of 4 cards gets +2 for each. Wise Buff: any card, +2. Promotion: only stat changes carry over, +1 for each rune the old card had | `hopeful`, `step1` |
| Common Ground, Unlocked, Unlocked 3x, Unban Bonanza | In Training Packs | Out of them. They still work if an old run has one waiting | `TRAINS` |
| Underdog | Single cards in the shop | Stat buffs in their place, at the prices and odds of single cards. Mythix is 3 times as rare as a champion and costs twice as much. Rerolls cost 4, then 8, 16, 32 | `statShop`, `STATONE`, `rerollCost` |
| Opponents | | They use Random Buff and the new Overpowered | `FOE_ARMS` and the deck roll |
| Family sorting | | In the Library, in Settings (Card Order) and in the collection (By Family) | `orderNow`, `byKin`, `kinName` |
| Family Traits menu | | In the collection, under Your Castle: each family in your deck, the cards you own, the others in gray, and an info button for the trait | `kinMenu`, `kinRows` |
| Active traits | In words on a card's page | A badge on the card, like a rune. In a battle: a badge under the opponent's name (phone) or the full text (PC). Also on the pause and round screens | `fxOf` (`kin`), `kinBar`, `kinBox` |
| Your Castle | Your Commanders, and a separate part for Boss Cards | One menu: The King, the Commanders, the Boss Cards. Tap a Boss Card you own to put it in charge. Ones you have not won are gray and cannot be bought. Boss Cards and The King show all their numbers | `castleMenu`, `lordInfo`, `kingInfo`, `lordRows` |
| Words | "in your deck or collection" | "that you own" | all over |

- **New save fields:** `run.adapt`, `run.adapted`, `run.ench`, `run.enchOwn`, the card flag `vampiric`, and the shop ware `{p:'stat',k,cost}`. `mx_stats` and `mx_ach` read nothing that changed.
- **Changed tests, because the rules changed:** `t49`, `t78`, `t79`, `t95`, `t111`, `t112`, `t113`, `t120`, `t123`, `t125`, `t126`, `chest_test`, `rite.js`. New: `tests/t127.js`.
- **Tested:** all rule tests, 400 runs saved by build 126, random runs in every class, and the new screens in Chrome at 320, 390 and 1440 pixels wide.
- **Not tested:** real phones, the installed apps, logged-in play and a match between two people.
- **For the Library:** its words were only changed where this version made them wrong. The full overhaul is a separate piece of work on branch `v1.51-library`.
- **Way back:** build 126 is commit `8939c6a` on `main`, under a number above 127.

# Change log: v126, Version 1.50, Giants, Family Traits, a new Necromancer and ten Mythix and champion ideas (1 January 2027, branch `v1.50-new`)

The owner's list. **Update required** (`required` is 126): the engine changed. No database change. Runs saved by build 125 play on. Built on top of build 125 with everything in it kept.

| What | Was | Now | Where in `index.html` |
|---|---|---|---|
| Family Traits | | With 4 or more cards of a family in your deck, all of them have its trait. A deck of 8 can have 2. The family's spells cover 10% more area instead (Spells: 25%). One trait for each of the 22 families. Only your own side has them, or both players in a match. Computer opponents have none, so the numbers of build 123 still hold for them | `TRAIT`, `TRAITMIN`, `traitsOf`, `famUp`, `famTake`, `famHit`, `famFall`, `outfit`, `gearOf` (`fam`, `fam2`) |
| Oak (`giant`), now Giant | 3340 health, 232 damage, 2 Saplings when he falls | 4175 health (+25%), 197 damage (-15%). When he falls, the ground shakes: 110 damage and a push. New drawing. Unbound: Big Shadow, the same healing as before | `REMAKE.giant`, `SP.giant`, `giantly` |
| Runewood (`runegiant`), now Mama Rune Giant | 2790 health, 138 damage | 3348 health (+20%), 128 damage (-7.5%). Whoever she powers up also gets +1 for the rest of the battle, once. New drawing. Ken's lines use the new name | `REMAKE.runegiant` (`rune.up`), `runeUp`, `SP.runegiant` |
| New family: Giants | Both were Trees | Giant, Mama Rune Giant and 3 new cards. No artifact of its own yet | `FAMILY.Giants` |
| Tiny (`gitiny`) | | Common troop, 3 Mana. Jumps in with a stomp. Unbound: after 8 seconds he grows, +50% | `C`, `EVOS` |
| Belly Flop (`giflop`) | | Rare spell, 4 Mana. 400 damage and a second of stun on the ground. Unbound: a Tiny joins | `C`, `EVOS`, `FLY` |
| Beanstalk (`gistalk`) | | Epic building, 6 Mana. A Tiny right away and another every 13 seconds. Unbound: a half-strength Giant when it breaks | `C`, `EVOS` |
| Underdog | The first 8 cards at -15 | The first 8 at -10, and every new card from packs, chests and the shop at -10. New runs only: cards in a running run keep what they have | `CLASSES.underdog.low`, `green` |
| Magistra | A long text | A short one that says the same | `CLASSES.magistra` |
| Necromancer (key `necromancer`) | | Called "I'm a Fun Guy", with a new portrait. Same key, deck and numbers, so runs and records stay | `CLASSES.necromancer` |
| New class: Necromancer (key `lich`) | | Decks of 4 Demons and 4 Ghosts or 4 Night Court cards, so two traits from the start. Troops that you sell, discard or exile go to the Graveyard, which starts with 2. After 20 seconds and then every 40, one rises as a spirit with half its health for 15 seconds. 2 rise from 6 troops, 3 from 12. Towers have 20% less health. Works in matches too | `CLASSES.lich`, `RISEN`, `graveOf`, `graveKit`, `classDeck`, `EVERY` |
| Mythix runes | | **Last Laugh** (troops): when its health runs out it fights on for 4 seconds, nothing can hurt or save it. **Adopted** (any card): belongs to every family, for traits and family artifacts. A card holds 1 Mythix rune at most, and it fills a rune space | `MYTHS`, `MYRUNES`, `hurt`, `famUp`, `clanUp` |
| Mythix permanent effects | | **Boomerang**: back after the next win when banned, exiled or discarded, with +3, up to +15 in total. **Gilded**: +1 for every 20 coins when a battle starts, up to +10. **Soulmates** (2 cards): after you play one, the other costs 2 less Mana, and a ban takes both. Basic White Girl and Afraid remove them | `MYPERMS`, `homing`, `flung`, `outfit`, `mated`, `setBan` |
| Mythix training | | **Reversal**: choose 2 cards, their bonuses turn around (-5 becomes +5, +10 becomes -10) | `RUNES.reversal`, `choose` |
| Where they turn up | | As a Mythix bonus in a chest, in the same draw as the 4 older Mythix items, with the same total odds. Each rune in an Enhanced Rune Pack and each training in any Training Pack has the chance that a grimoire has (`ONLY`). Never in a match, and never as a random rune | `MYTHKEY`, `mysteries`, `rollPick` |
| Clock Tower (`clocktower`) | | Champion building, 6 Mana, Steamworks. Your troops move and attack 30% faster for 5 seconds, every 10. Unbound: freezes enemy troops for 2 seconds at its end | `ACT.clock` |
| Wishing Well (`wishingwell`) | | Champion building, 5 Mana, Leprechauns. For every 6 Mana of enemies that fall within 5 tiles, the last troop you lost (no champions) is back with half its health. Unbound: full health and +2 | `ACT.well`, `wished` |
| The Throne (`emptythrone`) | | Champion building, 4 Mana, Armour. The first troop to touch it sits down: 40% faster attacks, 3 tiles more reach, cannot be hurt or aimed at. Troops that only go for buildings walk on. Unbound: heals fully and +4 when it breaks | `ACT.throne`, `SAT` |
| Eclipse (`eclipse`) | | Champion spell, 6 Mana, Night Court. For 5 seconds enemy troops and towers see 2 tiles. Unbound: your troops hit 30% harder | `ACT.eclipse`, `b.dim`, `b.noon` |
| Curtain Call (`curtaincall`) | | Champion spell, 7 Mana, Spells. The last 3 troop cards you played come out again at half health, no champions. Unbound: 30% faster attacks for 5 seconds | `ACT.curtain`, `S.acts` |
| Encore | Every 3rd spell | The same, but not for champion spells | `spun` |
| The new art | | The Giants are tagged for it (head, hands, feet, hat), turn to the front and back, and everything new has the new shading | `giantly`, `gitiny` |
| Library | | Families: every family, its trait and its cards. Boosts has Training Packs with their 12 runes. A card's page names its family's trait. "All" counts them, so the total went up | `SHELF`, `kins`, `every`, `USED.r` |
| Your Cards, card pages | | Show the active traits. A Necromancer sees the Graveyard | `collection`, `perks` |

**The traits**, and how often a deck with the trait beat the same deck without it (simple computer players, 120 battles each, good to about 9%; 50% means no difference):

| Family | Trait | Won |
|---|---|---|
| Leprechauns | Attack 15% faster | 58% |
| Shrooms | Slow enemies around them by 25% for 2 seconds when they fall | 47% |
| Trolls | Heal 2% a second | 58% |
| Gargoyles | 30% less damage from spells | 46% |
| Armour | A shield worth 8% of their health | 69% at 12%, so it was cut to 8% |
| Giants | 10% less damage, which goes back as thorns (the owner's numbers) | 71% |
| Trees | 10% more health, cannot be pushed or pulled | 61% |
| Riders | Move 20% faster | 47% |
| Flasks | 12% more damage | 57% |
| Sky Beasts | 20% less damage from towers | 55% |
| Great Beasts | Heal 12% with every kill | 52% |
| Steamworks | 8% faster, buildings last 25% longer | 63% |
| Demons | Wings, move and attack 10% faster (the owner's numbers) | 78% |
| Pirates | 15% more damage to towers | 48% |
| Snowfolk | Hits slow by 15% for 1.5 seconds | 51% |
| Night Court | Heal by 15% of their damage | 56% |
| Hive | Hits poison for 2 seconds, 12% of the hit a second | 57% |
| Ghosts | Invisible for the first 2 seconds | 60% |
| Arcana | First hit does 50% more | 72% with double, so it was cut to 50% more |
| Elder Dragons | 15% more health and damage | 60% |
| Coven | Half a tile more reach | 53% |
| Spells | 25% more area | 50% |

- **Classes against normal opponents** (first run, simple computer player, 110 battles each): Squire 73%, I'm a Fun Guy 79%, Necromancer 88%, with a Graveyard filled a little faster than most people will. If he turns out too strong, change `RISEN` or his `wall`.
- **Fixed on the way:** Buff 2x stopped the run when only one card could take it (seen once in random test runs). That card gets both now.
- **Champion cards and Mythix items were not balanced against each other.** They are meant to be strong.
- **Tests:** `tests/t125.js` and `tests/t126.js` are new. `t107`, `t111` and `t120` were changed where the rules changed on purpose. The last line of `t107` ("plays nearly all of them") is random and also fails now and then on build 124.
- **Not tested:** a real browser, phones, the installed apps, logged-in play, a match between two people, and how it feels to a person.

# Change log: v125, Version 1.49, the new art (1 January 2027, branch `new-art`)

The owner's request: better shapes and faces, front and back views for all troops, walking, attacks, getting hit, dying, effects for every kind of troop, and a simpler floor. **Only drawing changed.** The engine script is byte for byte the one of build 124, so saves, online matches, balance and the database are not affected. No database change. **The update is not required** (`required` stays 124), because the rules are the same. The website shows it to everyone at once, and the apps fetch it on the next start.

| What | Was | Now | Where in `index.html` |
|---|---|---|---|
| Shapes | Flat colours, one black line of the same width everywhere | One crisp shadow and one light edge on every shape, thick lines outside and thin ones inside, in a dark tone of the shape's own colour. Also on cards, towers and buildings | `NA.pa`, `NA.el`, switched on by `NL` |
| Eyes | A white ball with a dot | Eyes with lids, a glint and a mood: plain, angry, evil, sleepy, wide | `NA.eyeAt`, `NA.MOOD` |
| Views | From the side only | Side, front and back. A troop faces where it walks, or whom it fights | `NA.parts`, `NA.FRONT`, `NA.BACK` |
| Arcana from behind | | The back of a tarot card | `card` |
| Walking | One short loop, the same for standing, walking and fighting | Feet lift and land, the body bounces, head and weapon follow | `limbs`, `NA.tick` |
| Attacks | A slide and a tilt | Drawn back before the blow lands, then swing, stab, bite, slam, spin, cast or shoot, with a short stop on impact | `ST`, `styleOf` |
| Getting hit | A white blink | A flash, a shove and a wobble. Heavy blows shake the screen a little | `NA.tick` |
| Dying | A puff | Flung, toppled, broken into its parts, shattered, splatted or faded away | `DIE` |
| Effects | Mostly the same sparks | 21 kinds, for hits, shots, landings and deaths | `EL`, `PAL`, `SHAPE` |
| Floor | Checkered, with cracks, moss, bones and candles | Large quiet slabs, soft lanes and light, in the colours of each arena | `NA.floor` |

- **Ken is not changed** in any form: `NA.KEEP`.
- **When a blow lands is still up to the engine.** The wind-up only looks at the time left until the next blow.
- **Speed:** on a computer slowed down four times, with 34 to 44 troops, a frame took 6 ms (2 ms before), and the slowest 5% took 14 ms (5 ms before). In Safari's engine (WebKitGTK), 43 bodies ran at 61 frames a second, and all 262 troops and buildings fought without errors. Not tried on a real phone yet. With more than 46 bodies, or with the setting "Battery Saver" on, small troops are drawn as one picture.
- **The mail** has a letter for 1.49.
- **Still open:** the checklist by hand on an iPhone, an Android phone and a PC was not done before the release. Look at the FPS counter with about 50 troops first. The Phantom, the Siren and the Glider look much the same from the front as from the side.
- **Tests:** `tests/browser/newart.py` is new. With `sheet` behind it, it also saves a picture of everybody from three sides.
- To go back: build 124 is commit `ae7691a` on `main`. It needs a build number above 125.

# Change log: v124, Ken's draft, four cards and the grimoires (1 January 2027)

The owner's list. **Update required** (`required` is 124): the engine changed. No database change. Runs saved by build 123 play on.

| What | Was | Now | Where in `index.html` |
|---|---|---|---|
| Ken the Great drafts | 4 cards, always | 2 in the first run. All 4 from Prestige 2 on Master and Extreme, Prestige 3 on Apprentice and Prestige 4 on Novice, with 3 on the way there. The text on the map names the number | `DRAFT`, `draftSize`, `rulesFor` |
| Storm Dragon, Unbound | Friends within 3 tiles could not be hurt, and lightning struck every enemy outside for full damage | Friends take 30% less damage, and the lightning does 30% of its damage | `REALM.calm`, `REALM.gale` |
| Hellhound | 1150 health, medium speed, 10% faster for each hit, up to 8 hits | 1350 health, fast, 20% faster for each hit, up to 5 hits | `dehound`, `ACT.hound` |
| Family Tree | Any family | 1 of 3 random families, and never the Elder Dragons | `RITE.tree`, `kinOf`, `read_` |
| The Count | Flew at the weakest enemy, flyers included, and landed on nothing if it had died by then. The landing bite did not heal him | Only ground enemies, which are all he can bite. He follows his prey, and turns to the next one if it falls first. The landing bite heals him | `ACT.count.prey`, `fly`, `dash`, `ABIL.swarm` |
| Runes that carry over | Promotion, Peasant Purge, Trading Post, New Story and Soul Trade dropped every rune that the new card could not use: 10 to 15% of all runes, in up to 9 of 10 uses | None is lost. New cards are picked from those that can take the runes. If there is no such card, a rune becomes a random one that fits. New Story gives each old card's boosts and runes to the new card that can use most of them, and keeps what the Feast for Kings gave | `takers`, `handOver`, `become`, `swaps`, `rite` |
| Skipping a new card | Already fed the Feast for Kings, but its text did not say so | The text says it. Tested for packs, chests and a full collection | `GEMS.kingsfeast` |

Won against an average card of the same cost, with the same 7 other cards on both sides (computer players, about 215 to 260 battles each, good to about 6%):

| | Before | Now |
|---|---|---|
| Storm Dragon, Unbound | 86% | 64% |
| Hellhound | 40% | 52% |
| Count | 42% | 41% |
| Count, Unbound | 80% | 71% |
| For comparison: Moon Dragon 84%, Wind Dragon 82%, Ash Dragon 73%, Stone Dragon 62%, Colossus 50%, all Unbound | | |

- **Ken in a first run:** a strong computer player beat him in 15% of 150 fights with 4 cards drafted, and in 34% with 2.
- **Tests:** `tests/t124.js` and `tests/browser/v124.py` are new. `t60`, `t97` and `t106` were changed where the rules changed on purpose.
- To go back: build 123 is commit `84752b5` on `main`. It needs a build number above 124.

# Change log: v123, Version 1.48, the run economy (1 January 2027)

Castles, opponents, shop prices, Training, par times and Prestige Points, set again from measurements. **Update required** (`required` is 123): the engine changed, and online matches only work between identical engines. No database change. Runs saved by build 122 play on (`node tests/oldsave.js index.html old.html`).

**Why.** Computer players played whole runs against the real opponents, shopping as they went. After the first run the game never got harder: cards grew by 37 to 45% with every prestige (Training is new), while opponents were still set for 25%. Now every prestige is a step up.

| Won on Apprentice, strong player | First run | Prestige 1 | 2 | 3 | 4 | Battles |
|---|---|---|---|---|---|---|
| Normal rounds, build 122 | 100% | 100% | 100% | 100% | 100% | 5,400 |
| Normal rounds, build 123 | 100% | 100% | 100% | 99% | 96% | 3,600 |
| Bosses, build 122 | 90% | 93% | 90% | 93% | 86% | |
| Bosses, build 123 | 88% | 87% | 84% | 65% | 56% | |

| Bosses won, 122 to 123 | First run | Prestige 1 | 2 | 3 |
|---|---|---|---|---|
| Novice, strong player | 90 to 93% | 93 to 92% | 93 to 88% | 93 to 84% |
| Master, strong player | 90 to 88% | 89 to 87% | 91 to 72% | 90 to 59% |
| Extreme, strong player | 82 to 78% | 90 to 78% | 85 to 57% | 85 to 44% |
| Apprentice, average player | 88 to 83% | 85 to 79% | 88 to 74% | 89 to 57% |
| Apprentice, beginner | 61 to 67% | 43 to 40% | | |
| Novice, beginner | 68 to 78% | 58 to 65% | | |

They are computer players, not people. 24,322 battles are behind these two tables. A boss number is good to about 7% for the strong player and 12% for the other two.

| What | Was | Now | Why | Where in `index.html` |
|---|---|---|---|---|
| Castles of normal opponents, first run | 30% in every round | 30% in round 1, then 2.5% more each round, 48% in round 8 | Wins got faster every round while your deck grew | `YARD`, `foeHp(p,boss,mode,at)` |
| The same, with each prestige | +10%, and +7% from Prestige 3 | As much more as a boss castle: +20% on Apprentice | They fell behind your towers, which gain 20% | `foeHp` |
| Strength of opponents' cards | Bosses +4, +8, +11 in Prestige 1, 2, 3. Normal opponents a third of that | Bosses +6, +10, +15. Normal opponents three quarters of that | They have to keep up with Training | `MIGHT.each`, `MIGHT.small` |
| Runes on opponents' cards | 0.8 to 1.1 each for bosses, a third for the others | 1 to 2.3 in Prestige 1 to 3, never more than 3. Three quarters for the others | You have 2 to 2.8 on every card | `MIGHT.magic`, `MIGHT.most` |
| Normal opponents in rounds 7 and 8 of the first run | Nothing | +1 on every card | The last step before the final boss | `MIGHT.warm` |
| Mana of bosses | 6% faster with each prestige, up to yours | 14% faster, up to that of a normal opponent | Bosses were slower than the opponents before them | `MIGHT.flow` |
| Mana of normal opponents | Exactly yours from Prestige 1 | 94% of yours at the start of Prestige 1, 1% more each round, up to 150% in Prestige 8 | The curve was flat | `paceOf`, `MIGHT.pace` |
| Master | | Normal opponents have 10% more castle health. Bosses 10% stronger, and their Mana 11% faster | It paid 4 times the points and was no harder than Apprentice | `MODES.master` |
| Extreme | Castles of normal opponents +15% | +25%. Bosses 17% stronger, and their Mana 18% faster | It paid 8 times the points and was hardly harder | `MODES.extreme` |
| Special and Enhanced Card and Training Packs | 12 and 20 coins | 10 and 16 | Fair for what they do | `ITEM` |
| Special and Enhanced Rune Packs | 18 and 25 | 16 and 22 | | `ITEM` |
| Grimoire, Special, Enhanced | 20, 30, 50 | 14, 26, 44 | A single grimoire was the worst buy in the shop | `ITEM` |
| Single cards | Epic 9 to 17, legendary 18 to 38, champion 39 to 65 | 8 to 14, 14 to 26, 28 to 45 | Over 9,163 battles, a legendary card won no more than a common one, and a champion hardly more. Rarity buys something special, not strength | `ONE` |
| Hire a Commander | 80 | 55 | | `ITEM.hire` |
| Commanders in the Collection | Rare 65, epic 80, legendary 125 | 50, 70, 90. Champion stays 500 | The legendary ones, Hag and Juggler, won less than the rare Pyro | `CMD_PRICE` |
| Training | 8, 12, 16 at every prestige | The same in the first run, then 10, 15, 20 in Prestige 1, 12, 18, 24 in Prestige 2, and so on | Half of all coins went here, because it never got dearer while everything else did its job | `TRAIN.rise`, `trainFrom`, `trainStep` |
| Shops between bosses | The same odds at every prestige | Each prestige moves packs and artifacts a quarter of the way to the odds after a boss. Equal from Prestige 4 | Coins piled up from Prestige 3, with little left to buy | `SHOP.grow`, `stockOdds` |
| Par | 1:30, and 3:00 against a boss | 1:00 and 2:30 | From round 4 a strong player beat it in 9 of 10 wins, so the bonus and the free reroll came by themselves. Now it is 7 or 8 of 10, and about 5 for an average player | `PACE` |
| Merchant | 40 coins, Regular Chests hold 5 fewer | 60 coins, 3 fewer | He earned hardly more than anyone else, and less later | `CLASSES.merchant` |
| Prestige Points | Times 1, 4 and 8 on Apprentice, Master and Extreme | Times 2, 8 and 20. Novice still pays 1 | Runs end sooner now. This way an hour of play pays about the same | `MODES.points`, `pay()` |

- **Left alone, because the numbers were right:** coins in chests and which chest you get (a normal round pays 41 coins, a boss 73), rerolls (2, 3, 5, 8, 12: hunting with them adds 5% at most), interest (saving 50 and spending everything come out even), repairs, Greedy, artifact prices, Rune Packs, basic Card Packs, Hire odds, Boss Cards.
- **Ken the Great is untouched**, as is the Ken Commander (500 coins). `MIGHT.ken` holds the numbers Ken's fight had before.
- **Screens:** Shop Odds, Speed Bonus, Making Cards Stronger, Might, Castle Health and Prestige Points in the Library, the difficulty texts, the Merchant, the map and the Stats page read the new numbers from the engine. The mail has a letter for 1.48.
- **Tests:** `tests/t123.js` and `tests/browser/v123.py` are new, and `t120` and `t123` are in `run_all.sh`. `t81`, `chest_test` and `shelf_test` were changed where the numbers changed on purpose.
- **Not tested:** real phones, the installed apps, logged-in play, a match between two people, and how it feels to a person. The computer players do not fall for a boss's tricks the way people do.
- To go back: build 122 is commit `3a93939` on `main`. It needs a build number above 123.

# Change log: v122, Open Shelf shows all its slots (31 December 2026)

A bug fix. **With the relic Open Shelf you now see and use all 8 artifact slots.** Tested in `tests/browser/v122.py`.

- **What was wrong:** the rules gave you 8 slots, but `rack()` always drew 5 for each boss slot. The 6th to 8th artifact could be bought and worked in battle, but you could not see, sell, swap or triple them.
- **Where it showed:** the shop, the New Artifact screen, and the screen for what a beaten boss leaves. All three use `rack()`, so all three are fixed. Artifact Galore with Open Shelf (16 slots and 2 for bosses) had the same problem and is fixed too.
- **Phones and tablets:** two rows of 4, next to a tall boss slot. **PC, from 1240 px wide:** one row of 8 and the boss slot. Without Open Shelf nothing looks different.
- A bought artifact flies to its own slot (`purchase`), however many slots there are.
- `rack()` counts with `slotsOf` and `seatsOf` now, so a change of `PRICES.slots` shows by itself.
- No change to the engine, saves, prices or the database. Runs that already hold more than 5 artifacts show them all again. `required` is 122 so that everyone gets the fix: online matches would also work between 121 and 122.
- To go back: build 121 is commit `97b1c8f` on `main`. It needs a build number above 122.

# Change log: v121, Training refills (31 December 2026)

When a card is trained, another random card takes its place at once, so there is always a full set to choose from. Tested in `tests/t117.js`.

- The new card is one you own that is not on show and has not trained in this shop. It is saved with the run (`drill.on`), so leaving or reloading never changes it.
- Each card still trains once per shop. With no other card left, the trained one stays, marked with what it gained.
- **More spins are possible in one shop:** before, 3 cards on show meant 3 spins at most. Now only coins and the size of the collection limit it. Odds and prices are unchanged: 8 coins, then 4 more each time.
- The screen says which card came in. The Library text says the same.
- To go back: build 120 is commit `069c2f7` on `main`. It needs a build number above 121.

# Change log: v120, Version 1.47 (31 December 2026)

A minor update from the owner's list. **Update required** (`required` is 120): the engine changed, and online matches only work between identical engines. No database change: `ww_min` stays 103. Runs saved by build 119 play on (`node tests/oldsave.js index.html old.html`).

| What | Now | Where in `index.html` |
|---|---|---|
| Names | Fire Wizard is Sorcerer, Doubles is Copy, The King Commander is The King, Mystic is Mythix. **Only the words changed, every id is the same** (`wizard`, `clone`, `k:king`, `mystic`) | card tables, `ledger`, `RAR` |
| Demon Dragons | Were already in the Demons family since build 106. Nothing to change | `FAMILY` |
| Loss screen | Shows the artifacts and relics of the run under Final Deck | `ended`, `relics()` |
| Title screen | The witch and the wizard are the champion cards, drawn with depth: `LIT` gives every shape light, a bevel and a shadow. `hero()` adds the disc and the glow. The cards themselves look as before | `LIT`, `SP.herowitch`, `SP.herowizard` |
| Cheap as Chips (relic) | The owner's exact words, so don't edit them. +10% Mana. Cards that cost 1 to 3 only. Cards you own that cost 0 or more than 3 are exiled, unless Indestructible. Only offered if you would keep 4 cards. Not for Ken's Grasp | `RELICT.cheap`, `cheap_`, `poolOf`, `takeRelic` |
| Unfazed (relic) | No Boss Marks, 15% less Mana for the rest of the run | `faze`, `marksOf`, `manaUp` |
| Hidey-Hole (artifact, epic) | No Boss Marks while in play, 20% less Mana while in play, and you ban 1 of 4 cards after every boss. Never offered together with Unfazed | `HIDE`, `faze`, `boons` |
| Black Belt (relic) | Every card pack in the shop is a Training Pack, with the same odds and price. After every win you exile 1 of 4 cards, or 2 if time ran out. Never under 4 cards. Single cards in the shop and packs in chests stay | `stock`, `boons`, `aim` with `x:'exile'` |
| Training Packs | 6, 12 and 20 coins, and 1 random, 1 of 3 and 2 of 7, like card packs. They hold 12 of the 16 old runes: all but Enchant, UnEnchant, Insure and Last Chance, which give or take enchantments | `ITEM.train`, `trainS`, `trainE`, `TIERS.train`, `TRAINS`, `rollPick` |
| Underdog | The 8 starting cards begin at -15 and can be trained. New cards are normal. The shop sells Training Packs, not runes and grimoires. The Underdog artifact is only in runs from before 1.47: those keep it, and their old shop | `CLASSES.underdog.low`, `wares` |
| Cheapskate (class) | 100 coins, the Cheap as Chips relic, 6 decks of cards that cost 1 to 3, and 2 purchases in each shop. A free Boss Card, repairs, rerolls and Training do not count | `CLASSES.cheapskate`, `buysLeft`, `blocked` = `'limit'`, `run.bought` |
| The King | One target, no area damage, on both sides. **Unbound:** hits an area (1.4 tiles, as he did before) and takes half damage from spells (`b.magic`). Troops that a spell brings do full damage | `KEEPER`, `CROWNED`, `hurt` |
| The King, Unbound | Only where Commanders are random: in a chest, or Hire a Commander. He counts as one of the legendary Commanders. Command Tower and Confidence can't do it | `findable`, `enlist`, `run.king` |
| Mythix odds | 1.5 times on Novice and Apprentice. It was 1 before Version 1.26 and 2 since. Master and Extreme never had the doubling, so they are as they were | `MODES.more` |
| Judgement | The horn waits 9 seconds as before, then sounds on its next hit on a troop, building or tower. 990 health and 154 damage (were 900 and 140) | `horn`, `strike`, `fateTick` |
| Growth Flask | 4 Mana (was 3). Its troop also gets +4 (20%) until it dies | `ACT.growth` |

- **New saved fields:** `run.king`, `run.bought`, `run.faze`, and `buff:-75` on an Underdog's first cards. Nothing old changed its meaning.
- **New relics and Hidey-Hole are open from the start.** They are not in `LATER`, so nobody has to beat bosses for them.
- **Tests:** `tests/t120.js` is new. Older tests were changed where the rules changed on purpose. All rule tests pass. `t107` can fail now and then by chance, in build 119 too. The screens were checked without a browser (jsdom).
- **Not tested:** real phones, the installed apps, logged-in play, a multiplayer match between two people, and how balanced the new class and relics are.
- **Website:** released together, see `.github/CHANGES.md` in `mystix-site`.
- **To go back:** build 119 is commit `f9b122f` on `main`. It needs a build number above 120.

# Change log: v119, Version 1.46 (31 December 2026)

**The version players see is 1.46 now. It was called 1.50.** Same game as build 118: no change to the engine, cards, balance or saves.

- **Why:** the owner's rule for version names. A minor update (and sometimes a larger patch) adds 0.01, a major update adds 0.10, so the big update after 1.36 is 1.46. The name stays the same only for a small patch that changes a few things at once.
- **Name:** changed on the title screen (`<p class="beta">`) and in the mail. Entries below, branches and commits up to build 118 still say 1.50. That is the same version: builds 106 to 118 are "1.50", now 1.46.
- **Nothing compares version names.** The game, the apps and the server compare the build number only (`BUILD` in `index.html`, `game` in `apps/version.json`, `app.json` on `main`, `ww_min` in the database). So 1.46 after 1.50 is safe, as long as the build goes up.
- **Mail:** the 1.50 post in `MAIL` is now the 1.46 post, with what builds 111 to 118 added. Its `id` is `1.46`, so everyone sees it as unread once. Players who read the old post have `1.50` in `ui.mail`: when a real Version 1.50 comes, give its post another `id` (for example `1.50-new`), or it will look already read to them.
- **Icons on Friends and Global Chat:** they are in the game since build 109 (`ICO_` and `buttons()`, styles `.soc_`) and show on the Multiplayer screen. The owner did not see them at first: build 109 went live without raising `required`, so games that were open or cached stayed on the old build. Nothing was wrong in the drawing code.
- **Update required** (`required` is 119), so that everyone gets this build. Matches would also work between 118 and 119.
- **Backend:** no change to the database. `ww_min` stays 103.
- **Website:** released together, see `.github/CHANGES.md` in the `mystix-site` repo (the 11 achievements of build 116 are on the site now).
- To go back: build 118 is commit `3c993ff` on `main`. It needs a build number above 119.

# Change log: v118, the Training spin (31 December 2026)

Training no longer lets you pick any card. **You pay for a spin, see how many levels it is, and then choose which of a few random cards gets it.** Tested in `tests/t117.js`.

| Roll | Chance | Levels |
|---|---|---|
| Common | 44.9% | +1 |
| Rare | 30% | +2 |
| Epic | 18% | +3 |
| Legendary | 7% | +5 |
| Mystic | 0.1% | +20 |

- **Cards to choose from:** 3 random cards you own, from your deck and collection. The first 2 bosses each add 1, then every round 9 boss adds 1, up to 10. They stay the same until the next round, and a reroll of the shop does not change them.
- **Each card can train once per shop.**
- **The price is unchanged:** 8 coins, then 4 more each time in the same shop. A spin is worth +1.96 on average, where Training always gave +2.
- **Loaded Dice** doubles the chance of Epic, Legendary and Mystic. Common makes room.
- The result is saved before the window starts to roll, so leaving or reloading never changes it. If you try to leave the shop with levels still to give, the Training screen opens first.
- A tap stops the window early. With reduced motion on, it does not roll.
- New picture for Training: a dummy. The old one said +2.
- **Update required** (`required` is 118), because online matches only work between identical engines. Runs saved by build 117 play on.
- For the team: `TRAIN` has every number. `run.drill` holds the cards of this shop, who has trained, and a spin that is waiting.

# Change log: v117, the tidy-up (31 December 2026)

Parts that no longer did anything useful after the gear rework are gone or have a new job. Tested in `tests/t116.js` and `tests/browser/v116.py`.

| Part | What was wrong | Now |
|---|---|---|
| Multiplayer grimoires | 10 of the 12 only gave 1 rune, the same as a cheaper rune pack | Promotion, Family Tree, Peasant Purge, Trading Post, New Story, Soul Trade and Thin Book, with Spectrum and Vigilance kept. They never bring a champion. Bots use them too |
| Dark Pendant | Only worked with Dark Echo or Shapeshifter | Your Boss Card walks out every 45 seconds instead of 60. Boss Cards from your hand still cost 5. Only turns up if you have a Boss Card or one of those two cards |
| Black Book | Almost nothing bans cards any more | After every win, you may ban 1 of 4 cards. Still 1 more starting Mana for each banned card, up to 5. It stops asking at 5, or when a ban would leave your deck short |
| Boss Reveal | Only showed the bosses of rounds 3 and 6 | Also starts every boss restriction 45 seconds late |
| Simple Chaos Orb | Only 5 artifacts to turn into | Any rarity: common 50%, rare 40%, epic 9%, legendary 1% |
| Artifact odds in the shop | 42% common, with only 6 common artifacts left. New players saw Tripwire in 4 of 5 shops | Usual: 24, 54, 18, 4 (was 42, 40, 15, 3). After a boss: 12, 46, 32, 10 (was 20, 42, 28, 10) |
| First artifacts | Tripwire was the only common one for new players | Long Quiver, Coupon Book, Stamp Collection and Command Tower are open from the start. Spellslinger and Vow of Silence (1 boss), Full Court (3) and Clean Streak (4) take their places |
| Artifacts with nothing to do | Could still be offered | No Coupon Book or Monk's Purse with Closed Market, no Are You Interested? with Crossroads, no Command Tower when all your Commanders are Unbound |
| Relics without a price | Runesmith has no grimoires in the shop, Archivist no cards | Library Card is not offered to Runesmith, nor Noble Blood to Archivist |
| Library | Insurance and Afraid could not be found any more, so nobody new could finish it or earn Enlightened | Only shown to players who had them |
| Help pages | Named old relics that are gone | List what raises your odds today. Loaded Dice names what it really doubles |

- Fixed: Twin Fates could list a card that had just left your deck, and get stuck.
- "Enchanted" cards from packs are "with a rune" now, as everywhere else.
- Artifacts, runes and grimoires that were retired before still work in runs that hold them. Their code has to stay.
- **Update required** (`required` is 117): multiplayer kits and battles changed.
- For the team: `DUELBOOKS` lists the multiplayer grimoires, `idle_` says when an artifact can do nothing, `sells` what a class has in its shop, and `ANYORB` the odds of the Simple Chaos Orb.

# Change log: v116, rare visitors (31 December 2026)

**Now and then someone else is waiting.** 10% chance in each of rounds 4, 5, 7 and 8, at most once in every nine rounds, so about 1 set in 3 has one. Never in multiplayer.

| Visitor | The rule | If you win |
|---|---|---|
| The Shadow | Plays your cards with your Commander, without your runes, boosts and artifacts. | A Special Card Pack as well. |
| The Dragon Keeper | Brings one Elder Dragon, and trolls to guard it. | A Pristine Chest or better, with an Enhanced Card Pack. |
| The Gambler | Any 8 cards in the game. | Double coins in the chest. |
| Quick Nick | Cards of 3 Mana or less, and 25% faster Mana. | 15 more coins in the chest. |
| The Duke of Four | Only 4 cards, each with +8 (40% stronger). | An Enhanced Card Pack in the chest. |
| The Collector | Plays the cards you skipped, sold or banned in this run. He needs at least 3. | Take 1 of his cards. |

- Visitors you have not fought come first, and never the same one twice in a row. Nothing extra if the time runs out.
- The map says "Rare Visitor", their rule and what a win brings. The Opponents stats have a list of them.
- A run now remembers the cards you skipped and sold (`run.nope`). Runs in progress start remembering from this version on.
- **11 new achievements, 66 in all:** New Faces, Unexpected Guest, Speed Limit, Clean Bill of Health, My Own Worst Enemy, Let Sleeping Dragons Lie, Called Your Bluff, Second Thoughts, Four of a Kind, The Guest List and Who's Who. They give no reward. Wins since stats were counted already count. The website needs the new `reference/achievements.json`.
- Fixed, from the gear rework: when two artifacts gave a rune after the same win and both went to one card, the second could open a choice with nothing in it, and the run was stuck. It now asks for another card. A run that is stuck there already goes on.
- **Update required** (`required` is 116): the engine changed.

Tested in `tests/t115.js` and `tests/browser/visitors.py`.

# Change log: v115, smarter enemies (31 December 2026)

Made in another chat and merged here: enemies defend their towers, kite and go for ranged troops first, save Mana for what comes next, and get sharper through the run. Enemy Mana in normal rounds is a little lower. See commit `398a181` on `main`.

# Change log: v114, 36 opponents (30 December 2026, on top of the gear rework)

- **24 new opponents**, 8 for each part of a run, each with a portrait, a color, a title and lines of their own. With the first 12 that makes 36: 12 for rounds 1 and 2, 12 for rounds 4 and 5, 12 for rounds 7 and 8.
- **Decks change every time.** Everyone has 4 cards they always bring (`core`) and 4 places that each take 1 of 3 cards of the same rarity (`pick`): 81 decks each, instead of 2. Always 5 commons, 2 rares and 1 epic, and always at least 2 cards besides spells that can hit flyers.
- **No repeats.** New faces come first, across all runs. Once you have fought everyone in a group, it picks 2 of the 6 you fought longest ago. Saved as `ui.faced`.
- From Prestige 1, better cards take the 4 changing places only. Their own 4 cards never change. That means at most 4 legendaries and champions in a deck, where it could be 5 from Prestige 6.
- Opponents now play Arcana, Ghosts, Hive, Night Court, Snowfolk and Pirates.
- Old Marrow moved from rounds 1 and 2 to rounds 4 and 5, because he was much stronger than the others there.
- The plan and answer of the first 12 were shortened, so they fit every deck they can bring.
- Runs in progress keep the opponents they already have.
- **Update required** (`required` is 114): the engine changed, and online matches need identical engines.

Tested in `tests/t114.js`.

# Change log: v113, the gear rework (30 December 2026)

Runes, grimoires, relics and artifacts each have a job of their own now. Merged with the live build 112. The four parts are below.

- **Runes** change how one card works. **Grimoires** change which cards you have. **Relics** change the rules of the run, at a price. **Artifacts** reward how you build and play. Plus points come from **Training** in the shop.
- **Bosses unlock gear:** each one you beat adds 5 more things to every run.
- **Update required** (`required` is 113): online matches only work between identical engines.
- Runs saved by build 112 play on. Tested with 400 of them (`node tests/oldsave.js index.html old.html`).

# Change log: relics and unlocking (30 December 2026, on top of the grimoires, released in v113)

Last part of the gear rework. **A relic changes the rules of the run, and always has a price.** Merged with the live build 112. Tested in `tests/t113.js`.

## Relics
- **After every boss you choose 1 of 3, for free,** or leave them all. A relic lasts the whole run and takes no slot.
- The shop does not sell relics any more. The 9 old ones are gone. Runs that already have one keep it.
- Relics that would cancel each other out are never offered together, or while you hold the other.

| Relic | What it does | The price |
|---|---|---|
| Closed Market | Every chest is at least Pristine. | No more shops. |
| Greedy | Chests hold double coins. | Running out of time ends your run. Bosses get a 4:00 limit too. |
| Blindfold | Every chest holds a bonus item. | You cannot see enemy decks before a fight. |
| Rune Storm | Every chest holds a rune. | Shops never sell runes. |
| Library Card | Read a free grimoire after every boss. Choose from 3. | Shops never sell grimoires. |
| Blood Money | Gain 20 coins after every win. | Your towers lose 5% health after every win. |
| Noble Blood | No new common cards ever appear. | Card packs cost 5 more coins. |
| Double Crown | Your deck can hold 2 champions. | Your towers have 10% less health. |
| Big Binder | Your collection has no limit. | You cannot sell cards. |
| Open Shelf | You have 8 artifact slots instead of 5. | Artifacts cost double. |
| Headstart | Start every battle with 3 more Mana. | New cards from packs arrive banned. |
| Mana Collection | Once 2X Mana starts, yours fills at 2.5X. | Start every battle with 4 less Mana. |
| Glass Castle | Your towers deal double damage. | Your towers never heal. |
| Crossroads | Choose 1 of 2 opponents before every normal round. | You earn no interest. |
| Boss Rush | Every boss leaves a Supernova Chest. | A boss waits every 2nd round. |
| Second Chance | Lose a battle and you can fight it again. | It then breaks and takes all your coins. |

- Headstart, Greedy, Blindfold, Blood Money, Mana Collection and Second Chance were artifacts. Now they are relics. Runs that already hold one as an artifact keep it.
- Closed Market: the shop, the repair bench and Training are all gone. You can still change your deck, and take a free Boss Card.
- Boss Rush: bosses wait in rounds 2, 4, 6, 8 and 9. No boss comes twice.
- Glass Castle: a boss does not restore your towers either, and a fallen one stays down.

## Unlocking
- **New players start with 8 runes, 6 grimoires, 12 artifacts and 6 relics.** Each boss they beat adds 5 more things to every run, so 16 bosses unlock everything. Family and boss artifacts work as before.
- Bosses you have already beaten count, and anything you have already had stays unlocked.
- After a boss, a screen shows what is new. The Library says how many bosses are left for each thing.
- Multiplayer is not affected.

| Bosses | Unlocks |
|---|---|
| 1 | Doubled, Mender, Long Quiver, Coupon Book, Bare Bones |
| 2 | Peasant Purge, The Flock, Chain Reaction, Second Chance, Rich |
| 3 | Stamp Collection, Echo Chamber, Heavy, Trading Post, Boss Reveal |
| 4 | Return, Peasant Uprising, Command Tower, Royal Summons, Rune Storm |
| 5 | Simple Chaos Orb, Monk's Purse, Chill, Purple Reign, Ban Hammer |
| 6 | Taunt, Giant Slayer, Hoarder, Library Card, Bone Collector |
| 7 | New Story, Buy 1 Get 1 Free, Trophy Rack, Middle Class, Rare Chaos Orb |
| 8 | Mana Drain, Speed Demon, Head Hunter, Noble Blood, Soul Trade |
| 9 | King's Guard, Living Legend, Cursed, Spellbinder, Open Shelf |
| 10 | Grand Finale, Feast or Famine, Time Loop, Invisible, Epic Chaos Orb |
| 11 | Double Crown, Lone Wolf, Dark Pendant, Twin Pages, Overdressed |
| 12 | Wild, Twin Fates, Black Book, Crossroads, Melting Crown |
| 13 | Wings, Last Chance, Mana Collection, Twin Thrones, Legendary Chaos Orb |
| 14 | Cursed Throne, Loaded Dice, Glass Castle, The One and Only, Feast for Kings |
| 15 | Looking Glass, Jester's Mask, Boss Rush, Artifact Galore, Flight School |
| 16 | The Wish |

## For the team
`RELICT` has the texts, `PRICES` the numbers, `CLASH` the pairs that never go together. `holds_(run,k)` says if a run has a relic, and `takeRelic` gives one. `LATER` is the unlock order and `OPENS` how many a boss adds. `isBoss` takes the run as well now, because Boss Rush moves the bosses.

# Change log: grimoires (30 December 2026, on top of the runes, released in v113)

Third part of the gear rework. **A grimoire is read once and changes which cards you have.** There are 18, and none of them has a button in battle. Tested in `tests/t112.js`.

| Grimoire | What it does |
|---|---|
| Promotion | Trade a card for one that is a rarity higher, up to legendary. Choose from 3 |
| Family Tree | Choose a family and 3 of its cards. Give up 3 of yours |
| Peasant Purge | Every common you own turns into a rare. You see the new cards first |
| New Story | Choose 1 of 3 full decks. It takes the place of yours |
| Trading Post | Trade any number of your cards for others of the same rarity. You see the new ones first |
| Ban Hammer | Unchanged |
| Blessed | Choose 1 of 3 new cards. It arrives with 2 runes |
| Steal a Page | Copy 1 card from your next opponent's deck |
| Royal Summons | Choose 1 of 3 champions. Give up 2 of your cards |
| Twin Pages | You own two of a card, runes and all. Not for champions |
| Pardon | Unban up to 3 cards of your choice |
| Time Loop | Every card you have lost this run can come back, exiled or not |
| Thin Book | Your deck holds 1 card less for the rest of the run. Once per run |
| Soul Trade | Move every rune from one card to another, past the limit. You lose the first card |
| Last Chance | Your deck becomes Lucky. You lose every other card, and can never hold any besides your deck |
| The Wish (Mystic) | Choose any card in the game. Give up 2 cards from your deck |
| The One and Only (Mystic) | Unchanged |
| Artifact Galore (Mystic) | Unchanged |

- **Boosts and runes carry over** in Promotion, Peasant Purge, Trading Post and New Story, if they suit the new card.
- **The Wish is 4 times rarer** than the other Mystic items (`WISHED`): about 1 in 56 Enhanced Grimoire Packs, and it never appears in the other two packs.
- **Every grimoire except Last Chance and Ban Hammer can be put away** on its own screen. Nothing changes, but it is used up.
- A grimoire that could do nothing for you cannot be chosen.
- **Gone from packs:** every other old grimoire. Runs that still hold one can use it. Multiplayer packs still use the old ones.
- For the team: IDs start with `gr_`. `RITE` has the numbers, `canRead` says when one is offered, `read_` opens it, `rite` answers it, and `rites` draws the screens. A second copy has the card's ID plus `_2`. `run.ever` lists every card a run has owned, and `run.thin` marks a thin deck.

# Change log: runes (30 December 2026, on top of the artifact rework, released in v113)

Second part of the gear rework. **A rune changes how one card works.** Enchantments are called runes everywhere now, and rune packs hold them. Merged with the live build 111. Tested in `tests/t111.js`.

- **Rune packs:** choose 1 of 3 (12 coins), 1 of 5 (18) or 2 of 7 (25). You can put a rune on any card it suits, not only 1 of 4.
- **2 runes on a card.** Buy 1 Get 1 Free counts like the others now. On a full card, the new rune takes the place of one you choose.
- **6 new runes:** Swift (40% faster), Heavy (cannot be pushed, pulled, slowed, stunned or frozen), Taunt (enemy troops within 4 tiles attack it first, and 10% more health), Chill (enemies it hits walk and attack 35% slower for 1 second), Burst (explodes for 40 damage for each Mana it costs), Return (when it dies, it is the next card to come back to your hand).
- **Changed:** Lucky has a 50% chance of 1 Mana each time you play the card (was 20%). Doubled works every 3rd play (was 10%). Rich pays 3 coins after every win (was 1 in 32 for 20). Hungry heals 20% for each enemy it beats. Cursed costs 1 less Mana and takes 3% of your weakest tower.
- **Gone from packs:** the 16 old runes. Plus points come from Training. Promotion, Last Chance and Unlocked (now Pardon) are grimoires. Ethereal and Heroic are not given out any more.
- **Grimoires that only gave one enchantment** no longer turn up. The rest wait for their own rework.
- **Old runs:** cards keep every rune they have, and the plus points of old Hungry and Cursed cards.
- "Permanent enchantment" is "permanent effect" now.
- For the team: `RUNEN` has the numbers, `RUNE20` the list, and `rx` on a body says which runes it carries. Opponents still get plus points from the old rune list. The profile's favorite runes (`EN20`) are unchanged, because the server has to accept new ones first.

# Change log: artifact rework and Training (30 December 2026, on top of 1.50, released in v113)

Runes, grimoires, relics and artifacts each get their own job. This is the first part: artifacts reward how you build and play, and plain plus points come from Training. Runes, grimoires and relics are unchanged for now. The full plan is in the owner's card sheet, tabs Gear plan, Gear list and Gear removed. Tested in `tests/t110.js`.

## New
- **Training** in the shop: choose a card, it gains +2. 8 coins, then 4 more each time in the same shop.

## Reworked artifacts
| Artifact | Now |
|---|---|
| Full Court | Play a common, a rare, an epic and a legendary in a row, any order: the next card is free |
| Rule of Three | Every 3rd 3-Mana card is free |
| Purple Reign | 2 epics in a row: the next card costs 2 less |
| Bare Bones | Cards with no runes and no enchantments cost 1 less the first time in a battle |
| The Flock | When one of your flyers dies, the next flyer costs 1 less |
| Clean Streak | Win without losing a tower: the first card of the next battle is free |
| Grand Finale | At 2:00 the hand is free for 5 seconds |
| Cursed Throne | All cards cost 1 less. Towers still have half health |
| Twin Fates | You choose the 2 cards, and can choose again in the shop |
| Hoarder | 5 cards in hand |
| Peasant Uprising | Commons come back 2 cards sooner |
| Overdressed | 1 more enchantment on each card |
| Middle Class | With 4 rares the Mana bar holds 15, and you start with 3 more |
| Speed Demon | Beat par: the next battle starts with 2X Mana for 20 seconds |
| Black Book | 1 more starting Mana for each banned card, up to 5 |
| Vow of Silence | With no spells, troops stun enemies where they land |
| Spellslinger | The ground burns where spells land |
| Living Legend | A lone legendary comes back once a battle |
| King's Guard | Troops near a champion cannot be stunned, slowed or pushed |
| Lone Wolf | A lone win condition is safe for 3 seconds after the river |
| Giant Slayer | A boss at half health is stunned for 5 seconds, once a battle |
| Bone Collector | +1 for every 50 enemies (was 100), up to +10 |
| Trophy Rack | Every 6 towers: choose a card and any enchantment |
| Stamp Collection | 1 coin a rarity (was 2) |

## No longer turn up
33 artifacts, listed in `RETIRED`. Runs that already hold one keep it and it still works. They are out of the Library, Chaos Orbs and multiplayer too.

## For the team
- `KNACKS` lists the artifacts that work for both sides of a duel. A side reads its own from `S.art`. `discount()` and `counted()` change what a card costs, `NEWS` holds the numbers.
- The Mana bar is `S.brim` now, not always 10. The hand can hold 5.
- Headstart, Greedy, Mana Collection, Blindfold, Blood Money and Second Chance stay artifacts until the relics are built.

# Change log: v110, Version 1.50 (30 December 2026)

- Fixed: when logged in, the icons with a card's numbers (packs, shop, collection) showed "0m NaNs". The countdown for a Global Chat ban, new in 1.36, wrote into every element with `data-t`, which the stat icons and Library filters also use. It now has its own `data-until`. Test: `tests/browser/marks.py`.

# Change log: v106, Version 1.50 (30 December 2026)

**Every card is in the game: 254, of which 107 are new.** Everything below down to "first beta" is part of this release.

- 5 new families (Ghosts, Hive, Night Court, Snowfolk, Pirates) with an artifact each, and new cards for 9 older families.
- The first cards, the Commanders, the Main Castle and 45 Unbound forms have their new numbers and rules. Ken is unchanged.
- Arcana cards do one thing each, the same in both lanes.
- Everything from Version 1.36 (up to build 105) is kept: public profiles, friends, messages, Global Chat, status circles, player counts.
- A news post about 1.50 in the mail.

# Change log: merged with 1.35 (30 December 2026, on top of 1.50, released in v106)

- Everything from Version 1.35 is in: profiles, name colors, mail and lobbies. 1.35 took build 100, so 1.50 is build **101**.
- Gargoyles' Dive Bomb now always finds the nearest enemy within 6 tiles.

# Change log: Unbound forms (30 December 2026, on top of 1.50, released in v106)

**Unbound forms now follow the same rule as the cards: learn one once and you are always right.** None counts hits, builds up or rolls dice any more. Tested in `tests/t109.js`.

| Card | Unbound form | What it does now | Before |
|---|---|---|---|
| Students | Split Spark | Each shot also hits a second enemy for half damage. | Every third shot also hits a second enemy. |
| Gargoyles | Dive Bomb | When one dies, it crashes into the nearest enemy for 150 damage. | Their first hit does triple damage. |
| Demon Dragons | Reborn | The first time each one dies, it comes back 3 seconds later. | When one dies, it has a 50% chance to come back 2 seconds later. This can repeat. |
| Slingers | Heavy Shoes | Each hit slows by 45%. | Each hit slows by 15%, up to 45%. |
| Whelp | Tantrum | Attacks 40% faster. | Each hit makes the next 6% faster, up to 60%. Ends after 3 seconds without a hit. |
| Spark Flask | Round Two | The chain goes round again for half damage. | If it hits 5 or more, the chain goes round again. |
| Flintwings | Bloodsuckers | Each bite heals it by half the damage. | Each kill heals them all and adds one more, up to 7. |
| Lucky Seven | Lucky Nine | Two more Leprechauns join 5 seconds later. | If all survive 5 seconds, two more Leprechauns join. |
| Kettle | Stowaway | Every shell leaves a Sporeling. | Every second shell leaves a Leprechaun. |
| Trolls | Mob Rule | Move and attack 30% faster. | 30% faster while 3 or more are alive. |
| Oak | Shade | Heals your troops behind it by 40 a second. | Your troops behind it take 30% less damage. |
| Duellist | Long Shot | Shoots 2 tiles further. | Her first 3 shots have double range and do 50% more damage. |
| Stove | Stoked | Sends Fire Flasks 60% faster. | Sends Fire Flasks twice as fast when enemies are near. |
| Fiddler | Earworm | Each shot poisons its target for 3 seconds. | Each shot adds poison that builds up. |
| Ironwing | Thick Iron | Starts with a 400 shield. | Ignores the first hit from each enemy. |
| Pilot | Barrel Roll | Dodges the first two hits. | Dodges one shot every 5 seconds. |
| Boot House | Live Music | A Fiddler comes out when it breaks, not a Slinger. | Every fourth troop out is a Fiddler. |
| Piston | Haymaker (was Win Streak) | Every punch hits everyone close to it. | Each kill gives it +4, up to 5 times. |
| Whirler | Whirlwind | Every spin pulls enemies in. | Every third spin pulls enemies in and hits again. |
| Tin Mice | Linked Up | Each shot jumps to a second enemy. | While close together, their shots jump to a second target. |
| Starfall | Crater | Leaves a crater for 6 seconds. Enemies in it walk half as fast. | Leaves a crater for 6 seconds. Enemies in it take 25% more damage. |
| Stinkhorns | Big Stink | Each one leaves a cloud that burns for 3 seconds. | If one dies, the others hit for double. |
| Brambles | Long Vines (was Thorns) | Holds 3 more enemies. | Held enemies share 30% of the damage they take with others nearby. |
| Scatter Mage | Tangle Hex | Every shot holds its target for half a second. | Every fourth shot holds its target for 2 seconds. |
| Skittler | Strike | The boulder rolls back for half damage. | If the boulder hits 5 or more, it rolls back and hits again. |
| Roc | Storm Front | Its lightning does 30% more damage. | Each jump does 20% more damage. |
| Stormpine | Overload | Each bolt jumps on to 1 more enemy for half damage. | Every 5 bolts, it blasts everything within 4 tiles. |
| Colossus | Punt | Every hit kicks small and medium troops back 2 tiles. | Every third hit kicks small and medium troops back 4 tiles. |
| Jailer | Tight Chains | Hooked enemies are stunned for 2.5 seconds. | Hooked enemies are stunned for 1.5 seconds and take 25% more damage for 4. |
| Frost Wizard | Cold Snap | Freezes enemies near him for 1.5 seconds when he lands, and again when he dies. | His fifth hit on an enemy freezes it for 1.5 seconds. |
| Storm Wizard | Short Circuit | Drains 1 enemy Mana when he lands. | Every tenth hit drains 1 enemy Mana. |
| Fencer | Riposte | Anyone who hits him up close takes 300 damage back instead of 185. | Also blocks a close hit every 4 seconds. After a block, his next hit does triple damage and heals him. |
| Spore King | Head Start | Starts with 6 souls and brings 2 Shelfcaps. | Starts with 6 souls. Every tenth soul raises a Shelfcap. |
| Wizard | Open Book | Casts Comet, Snap and Thunder in turn instead, one every 5 seconds. | Casts a random spell every 5 seconds instead. |
| Magnum | Pop the Cork | When it breaks, the cork flies across the arena at the nearest tower for 900 damage. | Every hit shakes it. After every 15th, the cork flies across the arena at the nearest tower for 450 damage. |
| Vials | Chemistry Set | They pour into each other and make a Gas Flask. | They pour into each other and make a big Flask: Acid, Gas, Growth or Love. |
| Harpooner | Gone Fishing | Sits down by the river and pulls out four Swabbies every 10 seconds. | Sits down by the river and pulls out a random troop of 3 Mana or less every 10 seconds. |
| Snow Owl | Special Delivery | Your next card is a free Winter. | Your next card is a free random spell. |
| Sled | Presents | Every 3 seconds one of your troops gets a present: more health. One each. | Every 3 seconds one of your troops gets a present: more health, more damage or more speed. One each. |
| Bumble | Pollen Cloud | Enemies it flies over sneeze, and attack half as fast. | Enemies it flies over sneeze, and miss every other attack. |
| Cold Hand | High Five | Every friend it touches gets a shield of 250, once. | Every friend it touches does double damage with its next hit. |
| Seance | Special Guest | The Bone Warden sits down with them and fights for you for 8 seconds. | A random boss sits down with them and fights for you for 8 seconds. |
| Wheel of Fortune | Last Spin (was Spin Again) | When it breaks, it explodes for 800 damage. | When it breaks, it spins once more. It comes back whole, explodes for 800 damage or pays you 3 Mana. |
| Dragon Egg | Mother Is Coming | If anyone breaks the egg, an Unbound Storm Dragon comes looking for them. | If anyone breaks the egg, a random Unbound Elder Dragon comes looking for them. |
| Sinner | Good Deed (was Shared Pain) | While protected, he heals nearby friends by 100 a second. | While protected, nearby friends take 30% less damage. |

Broom's Clean Sweep now always throws enemies the same way.

# Change log: card and Commander balance (29 December 2026, on top of 1.50, released in v106)

**Every card that started with Clash Royale's numbers now has its own numbers and its own way of working, and it works the same way every time.** Learn a card once and you are always right: no hit is different from the one before, nothing builds up during a fight, and no card changes how much damage the others do or take. Bigger, situational effects belong to artifacts. Mana, names, art, rarity and IDs are unchanged, and old saves keep working.

This replaces the first version of the card balance (commit 72cd60d), whose rules counted hits and built up.

- **Troop counts:** Sporelings 4, Students 3, Gargoyles 2, Flock 4, Trolls 4, Flintwings 4, Scooters 3, Tin Mice 4, Stinkhorns 3, Rustguards 5, Truants 1 and 3.
- **Runewood** adds the same damage to every hit of two troops, not to every third.
- **Fairy Ring** no longer picks random spots: its Sporelings rise in the same order every time.
- **Ken is exactly as he was**, his own Leprosy and Brew included (`KENKIT`).
- Changed Unbound forms: Hot Trail, Last Swing, Riposte, Big Stink. Fourth Wave is now Last Wave. The Unbound forms were then reworked, see above.

## Commanders and the Main Castle

| | What it does now | Health | Damage | Hit speed |
|---|---|---|---|---|
| Sentry | Slow, strong arrows at air and ground. | 3052 -> 2960 | 109 -> 178 | 0.8 -> 1.3 |
| Pyro | Slow fireballs that hit groups and set them on fire for 2 seconds. | 2747 -> 2680 | 304 -> 262 | 3.3 -> 2.95 |
| Gardener | Waters groups, and the mud slows them. Grows a Sporeling behind each tower every 11 seconds. | 3205 -> 3090 | 87 -> 83 | 0.96 -> 0.94 |
| Cook | Feeds your most hurt troop stew. It heals 30% and gets +2. Slower while attacking or after losing a tower. Stops if both fall. | 2703 -> 2760 | 109 -> 104 | 1 -> 0.95 |
| Gunner | Slow, heavy shots with a short stun. The cannonball hits a small area. | 2616 -> 2700 | 320 -> 221 | 2.2 -> 2 |
| Hag | Quick, light curses. Enemies her towers beat become your Toads. | 2899 -> 2840 | 109 -> 78 | 0.8 -> 0.6 |
| Juggler | Throws 4 heavy knives, then picks them up one by one. | 2768 -> 2700 | 107 -> 186 | 0.5 -> 0.55 |
| Main Castle | Every shot hits a small area | 4824 -> 4760 | 109 -> 122 | 1 -> 1.25 |

## Cards

| Card | Mana | What it does now | Health | Damage | Hit speed |
|---|---|---|---|---|---|
| Husk | 3 | A tough fighter with a long sword that reaches further than most. | 1766 -> 1640 | 202 -> 192 | 1.2 -> 1.15 |
| Longbow | 3 | Very long range and a very wide shot, but very low health. | 261 -> 290 | 168 -> 152 | 3 -> 2.8 |
| Crate | 3 | Lands on your side, knocks enemies away and drops a Rustguard. |  | 437 -> 415 |  |
| Phantom | 3 | Invisible until it attacks. Hits a wide area. Crosses the river. | 1152 -> 1090 | 263 -> 248 | 1.8 -> 1.6 |
| Lantern | 4 | Its light heals nearby troops all the time. | 1920 -> 2010 | 268 -> 255 | 2 -> 1.6 |
| Whirler | 4 | Spins and hits everything in a very wide circle. | 1907 -> 1880 | 266 -> 228 | 1.5 -> 1.55 |
| Lancer | 4 | Fast and shielded. Hits groups and charges for double damage. | 1200 -> 1130 | 266 -> 242 | 1.4 -> 1.3 |
| Cadet | 4 | Quick, steady crossbow. On Deploy: calls Nanny. Repeats. | 698 -> 680 | 110 -> 91 | 1.2 -> 0.65 |
| Headsman | 5 | His axe flies far, and hits going out and coming back. | 1280 -> 1360 | 168 -> 150 | 2.4 -> 2.3 |
| Jouster | 5 | Charges for double damage and throws his target back. Jumps the river. | 1920 -> 1810 | 391 -> 352 | 1.4 -> 1.45 |
| Goldplate | 5 | Fast, light sword. On Deploy: dashes from enemy to enemy. Repeats. | 1799 -> 1750 | 184 -> 134 | 0.9 -> 0.6 |
| Colossus | 7 | Crashes down. Every hit shakes the ground, hurting and slowing everyone close. | 3993 -> 4310 | 268 -> 254 | 1.7 -> 1.6 |
| Rustguards | 7 | Five shielded fighters in a wide line. | 547 -> 715 | 133 -> 148 | 1.3 -> 1.25 |
| Students | 3 | Three shooters. Hit air and ground. | 304 -> 236 | 112 -> 74 | 0.9 -> 0.95 |
| Firework | 3 | Her rocket bursts into seven sparks behind the target. | 304 -> 325 | 64 -> 56 | 3 -> 2.7 |
| Frost Wizard | 3 | Every hit slows by half. Freezing burst when he lands. | 688 -> 645 | 89 -> 98 | 1.7 -> 1.6 |
| Duellist | 4 | Slow, heavy shots from very far away. | 721 -> 735 | 217 -> 236 | 1 -> 1.35 |
| Scatter Mage | 4 | Fires a spread. Pushes back anyone too close. | 885 -> 830 | 84 -> 92 | 2.2 -> 2.05 |
| Storm Wizard | 4 | Stuns three enemies at once. Shocks when he lands. | 714 -> 670 | 115 -> 76 | 1.8 -> 1.65 |
| Beam Mage | 4 | Her wide beam hits every enemy in its path. | 529 -> 560 | 135 -> 108 | 1.1 -> 1.05 |
| Hex Witch | 4 | Curses groups. Any that die cursed become your Toads. | 529 -> 495 | 133 -> 112 | 1 -> 1.05 |
| Bell Witch | 4 | Her bell hits groups up close. Summons Flintwings. | 906 -> 860 | 314 -> 234 | 1.3 -> 1.2 |
| Fire Wizard | 5 | Wide fireballs that burn groups in the air or on the ground. | 755 -> 705 | 304 -> 268 | 1.4 -> 1.3 |
| Spore Witch | 5 | Hits groups and summons three Sporelings at a time. | 839 -> 790 | 135 -> 121 | 1.1 -> 1.15 |
| Truants | 5 | One tough Bully and three Inkers. | 1832 -> 1700 | 217 -> 195 | 1.5 -> 1.4 |
| Enchantress | 6 | Shoots two enemies at once. On Deploy: turns invisible and attacks much faster. Repeats. | 1000 -> 930 | 232 -> 112 | 1.2 -> 1.1 |
| Three Duellists | 9 | Three Duellists in one card. | 906 -> 735 | 217 -> 236 | 1.3 -> 1.35 |
| Imp | 3 | Dashes for double damage and steals half a Mana. Cannot be hit while dashing. | 906 -> 860 | 194 -> 176 | 1 -> 0.95 |
| Jailer | 3 | Hooks enemies from very far away and drags them in. | 870 -> 930 | 194 -> 187 | 1.1 -> 1.05 |
| Fiend | 3 | Bursts up anywhere, stunning enemies around him. Weak against towers. | 1210 -> 1120 | 194 -> 178 | 1.3 -> 1.2 |
| Demon Dragons | 4 | Two flyers that hit groups. Their fire keeps burning for 2 seconds. | 560 -> 525 | 151 -> 137 | 2 -> 1.8 |
| Fencer | 5 | Anyone who hits him up close takes 185 damage back, every time. | 1779 -> 1820 | 371 -> 352 | 1.3 -> 1.2 |
| Driller | 5 | Drill hits everyone in front, and gets stronger on one target. Retaliate: leaves a bomb and switches lanes. Repeats. | 2250 -> 2120 | 40 -> 40 | 0.4 -> 0.45 |
| Sinner | 6 | Every hit pushes his target back. On Deploy: takes less damage and reflects shots. Repeats. | 2214 -> 2080 | 140 -> 196 | 0.8 -> 0.9 |
| Broker | 7 | Dashes from far away for double damage. Retaliate: vanishes and moves back. Repeats. | 2624 -> 2520 | 245 -> 236 | 1.1 -> 1.05 |
| Frost Flask | 1 | Jumps in and freezes everyone in a wide area. | 215 -> 190 | 110 -> 101 |  |
| Fire Flask | 1 | Jumps in and burns a group, then burns again a second later. | 215 -> 190 | 215 -> 165 |  |
| Spark Flask | 1 | Jumps in and stuns up to seven enemies for a long moment. | 215 -> 190 | 99 -> 104 |  |
| Heal Flask | 1 | Jumps in and heals your nearby troops. Also cures slows, freezes and burns. | 215 -> 190 | 110 -> 92 |  |
| Flintwings | 2 | Four tiny, very fast flyers. | 81 -> 112 | 81 -> 79 | 1.2 -> 1.1 |
| Gargoyles | 3 | Two heavy stone flyers. | 230 -> 325 | 107 -> 161 | 1.2 -> 1.25 |
| Ironwing | 3 | One tough iron flyer. Too heavy to push, slow or stun. | 837 -> 945 | 312 -> 274 | 1.5 -> 1.45 |
| Grotesque | 4 | Tough flyer that only attacks buildings. Its spit also hits troops around them. | 1817 -> 1960 | 153 -> 166 | 1.7 -> 1.6 |
| Flock | 5 | Four Gargoyles. | 230 -> 325 | 107 -> 161 | 1.2 -> 1.25 |
| Mammoth | 2 | Heads for buildings. Enemies near it walk slower. | 1228 -> 1290 | 84 -> 72 | 2.5 -> 2.3 |
| Bogback | 3 | Splits twice. Each piece beaten heals your troops near it, but gives the enemy Mana. | 1569 -> 1430 | 253 -> 225 | 1.1 -> 1.2 |
| Tarasque | 7 | Huge flyer that hits buildings. Leaves five Hatchlings. | 3581 -> 3200 | 71 -> 82 | 1.5 -> 1.4 |
| Behemoth | 8 | Extremely tough. Explodes and leaves three Calves. | 5120 -> 4610 | 312 -> 282 | 2.5 -> 2.4 |
| Leprechauns | 2 | Four fast hammer fighters. They hit buildings 20% harder. | 202 -> 214 | 125 -> 107 | 1.1 -> 1 |
| Slingers | 2 | Three fast throwers with a very long throw. | 133 -> 138 | 81 -> 75 | 1.6 -> 1.5 |
| Clover | 2 | Sneaks up on the closest enemy, then three Sprigs jump out. | 81 -> 120 |  |  |
| Leprosy | 2 | Hurts and slows enemies. Any that die inside become Leprechauns. |  | 35 -> 44 |  |
| Lucky Seven | 3 | Three hammers in front, four long throwers behind. | 202 -> 214 | 125 -> 107 | 1.1 -> 1 |
| Fiddler | 3 | Fast, with long-range notes that each hit a small area. | 261 -> 285 | 143 -> 139 | 0.8 -> 0.85 |
| Rainbow | 3 | Drops two Leprechauns anywhere. A third slides down a second later. |  |  |  |
| Gold Pot | 4 | Lures enemies. Breaks with a flash that stuns, and frees the Collector. | 780 -> 805 |  |  |
| Tinker | 4 | Throws kettles. At half health he drops his pack, which explodes, and fights on faster. | 1300 -> 1330 | 186 -> 199 | 1.1 -> 1.2 |
| Boot House | 4 | Sends out Slingers when enemies are near. Kicks enemies away when it breaks. | 1180 -> 1115 |  |  |
| Burrow | 4 | Opens anywhere and lets out Leprechauns. Caves in at the end, hurting and slowing enemies. | 1313 -> 1180 |  |  |
| Stamper | 5 | His punches hit everyone in front of him. Fires coins from range. | 2265 -> 2380 | 232 -> 186 | 1.2 -> 1.1 |
| Trenchcoat | 6 | Heads for buildings and throws one heavy horseshoe at a time. Three Slingers jump out when he falls. | 3110 -> 3280 | 176 -> 205 | 1.5 -> 1.6 |
| Banker & Vault | 6 | Banker stuns, Vault hits buildings. On Deploy: the chain between them burns enemies. Repeats. | 721 -> 760 | 135 -> 122 | 1.8 -> 1.7 |
| Wheeler | 4 | Fast. Jumps the river, hits buildings and runs over ground troops on the way. | 1697 -> 1560 | 317 -> 290 | 1.6 -> 1.5 |
| Pilot | 4 | Long-range flyer with low health. Every shot hits a small area. | 614 -> 575 | 179 -> 150 | 1.1 -> 1 |
| Buggy | 5 | Ploughs troops aside and charges buildings. The gunner slows nearby troops. | 1861 -> 1740 | 271 -> 246 | 1.7 -> 1.6 |
| Scooters | 5 | Three heavy riders that jump the river and hit buildings. | 837 -> 1030 | 74 -> 118 | 1.2 -> 1.15 |
| Wagon | 5 | A moving gun. Loses its wheels at half health, then fires much faster. | 1809 -> 1740 | 202 -> 214 | 0.9 -> 1 |
| Sporelings | 1 | Four tiny shrooms. | 81 -> 76 | 81 -> 71 | 1.1 -> 1 |
| Puffer | 2 | Throws puffballs at ground troops. Each leaves a cloud of spores for 2 seconds. | 304 -> 330 | 212 -> 184 | 1.8 -> 1.7 |
| Stinkhorns | 2 | Three runners that explode on buildings. | 330 -> 248 | 302 -> 192 |  |
| Deadwood | 3 | Spawns Sporelings one at a time, and five more when it breaks. | 529 -> 705 |  |  |
| Bloom | 3 | A crowd of twelve Sporelings. Eight more come up 2 seconds later. | 81 -> 76 | 81 -> 71 | 1.1 -> 1 |
| Pod | 3 | Floats to a building and bursts. Six Sporelings fall out and the spores slow enemies. | 532 -> 580 |  |  |
| Shelfcaps | 3 | Three shielded fighters. A breaking shield knocks enemies back. | 81 -> 96 | 117 -> 122 | 1 -> 1.05 |
| Toadstool | 4 | Bombs ground troops and slows them. Leaves a Spore when it falls. | 1356 -> 1240 | 222 -> 196 | 1.8 -> 1.6 |
| Puffball | 5 | Floats to buildings. Its heavy bombs also hurt troops around them. | 1676 -> 1740 | 640 -> 622 | 2 -> 2.1 |
| Fairy Ring | 5 | Fourteen Sporelings rise around the ring, always in the same order. Play it anywhere. |  |  |  |
| Spore King | 5 | Hits groups and slows them. Retaliate: raises Sporelings, more for each fallen troop. Repeats. | 2298 -> 2430 | 222 -> 230 | 1.6 -> 1.5 |
| Rotcap | 6 | Rots as he walks, hurting everyone near him. Leaves a big Spore when he dies. | 3361 -> 3580 | 276 -> 235 | 1.3 -> 1.4 |
| Siren | 3 | Her song makes nearby enemies walk slower. With enough Mana, she flies in on a serpent. | 1121 -> 1040 | 320 -> 285 | 1.2 -> 1.15 |
| Griffin | 4 | Tough flyer with a wide breath that hits groups. | 1152 -> 1130 | 168 -> 158 | 1.5 -> 1.35 |
| Cockatrice | 4 | Hurts more the longer it stares, and slows its target. | 1295 -> 1200 | 35 -> 40 | 0.4 -> 0.45 |
| Firebird | 4 | Burns enemies close to it. Explodes when it dies and leaves a Nest. | 1052 -> 1000 | 217 -> 202 | 1 -> 0.95 |
| Roc | 5 | Its lightning jumps between four enemies with a short stun. | 1049 -> 1075 | 192 -> 152 | 2.1 -> 1.9 |
| Echo | 1 | Copies your last card, at +2, for 1 more Mana. Copied troops are ready twice as fast. |  |  |  |
| Snow Globe | 2 | Light hit that pushes back. The snow stays for 4 seconds and slows. |  | 179 -> 206 |  |
| Snap | 2 | Quick hit on a small area with a long stun. |  | 192 -> 186 |  |
| Cauldron | 2 | Rolls forward, pushes ground troops back and covers them in slow, sticky stew. |  | 268 -> 250 |  |
| Needles | 3 | Five light waves over a wide area. Each slows a little. |  | 122 -> 58 |  |
| Stomp | 3 | Three stomps that wreck buildings. Ground troops stumble at each one. |  | 81 -> 92 |  |
| Doubles | 3 | Copies your troops. Copies die in one hit, and burst when they do. |  |  |  |
| Broom | 3 | Pulls enemies to the middle and leaves them dizzy. |  | 84 -> 72 |  |
| Brambles | 3 | Holds the four healthiest enemies while the thorns hurt them. Grounds flyers. |  | 153 -> 118 |  |
| Comet | 4 | Heavy blast that pushes troops back and leaves the ground burning. |  | 688 -> 612 |  |
| Nightshade | 4 | Strong poison that lasts 5 seconds. |  | 92 -> 138 |  |
| Winter | 4 | Freezes everything in a very wide area. |  | 148 -> 120 |  |
| Maw | 5 | Three bites, each bigger than the last. Stronger against fewer enemies. |  | 696 -> 640 |  |
| Starfall | 6 | Slow, with huge damage. Pulls enemies to the middle as it lands. |  | 1484 -> 1390 |  |
| Thunder | 6 | Hits and stuns the three healthiest enemies. Each bolt jumps to one more for less. |  | 1057 -> 930 |  |
| Steam Gun | 3 | Cheap, quick-firing defence against ground troops. | 824 -> 765 | 202 -> 94 | 1 -> 0.5 |
| Coil | 4 | Hides underground. Its shock also hits a second enemy. | 1182 -> 1090 | 220 -> 158 | 1.1 -> 1.05 |
| Stove | 4 | Shoots fire that hits a small area and sends out Fire Flasks. | 727 -> 835 | 179 -> 156 | 1.7 -> 1.6 |
| Kettle | 4 | Long-range shells that leave boiling water. Cannot hit up close. | 1369 -> 1240 | 266 -> 214 | 4.7 -> 4.4 |
| Piston | 4 | Fast, with two quick fists. | 1390 -> 1335 | 755 -> 391 | 1.6 -> 0.75 |
| Tin Mice | 4 | Four machines that stun. | 529 -> 392 | 117 -> 77 | 2.3 -> 2.4 |
| Lens | 5 | Its long beam gets stronger on one target. | 1748 -> 1620 | 43 -> 48 | 0.4 -> 0.45 |
| Mint | 5 | Slowly earns coins until it runs out. | 1070 -> 960 |  |  |
| Mana Pump | 5 | Gives 1 Mana when it lands, then more over time. | 1070 -> 960 |  |  |
| Riveter | 6 | Slow to set up. Fires fast across the arena and slows whoever it hits. | 1600 -> 1480 | 61 -> 54 | 0.4 -> 0.37 |
| Blaster | 6 | Charges up, then fires a massive, wide blast. Stuns reset it. | 1451 -> 1490 | 1331 -> 1120 | 4 -> 3.7 |
| Boiler | 7 | Slow, tough and hits very hard. Steam from every punch burns everyone in front of it. | 3891 -> 4010 | 867 -> 735 | 1.8 -> 1.7 |
| Runewood | 4 | Attacks buildings. Two nearby troops do 75 more damage with every hit. | 2816 -> 2790 | 153 -> 138 | 1.5 -> 1.4 |
| Oak | 5 | Slow and very tough. Only attacks buildings. Two Saplings grow where he falls. | 3968 -> 3340 | 253 -> 232 | 1.5 -> 1.6 |
| Willow | 6 | Throws rocks at buildings from range. They also hit troops around them. | 3164 -> 2980 | 307 -> 276 | 1.8 -> 1.7 |
| Stormpine | 7 | Attacks buildings. Its lightning strikes the closest enemy every 1.4 seconds. | 3952 -> 4180 | 184 -> 165 | 1.8 -> 1.7 |
| Whelp | 2 | Small, fast and always biting. Heals with every bite. | 896 -> 820 | 102 -> 99 | 0.6 -> 0.55 |
| Roller | 2 | Rolls a long way over ground troops, then a Troll gets up and fights. |  | 230 -> 222 |  |
| Brew | 2 | Your troops inside move and attack faster. Covers a wide area and does no damage. |  |  |  |
| Loggers | 4 | Ram a building and stun it for a second. Then two Trolls fight on. | 967 -> 1040 | 286 -> 242 |  |
| Chopper | 4 | Very fast. His axe hits everyone in front of him. | 1282 -> 1140 | 256 -> 226 | 0.8 -> 0.75 |
| Trolls | 5 | Four big, tough fighters. | 716 -> 865 | 192 -> 212 | 1.4 -> 1.45 |
| Skittler | 5 | Rolls a very wide boulder that pushes ground troops back. | 2081 -> 1960 | 289 -> 276 | 2.5 -> 2.3 |
| Brutes | 6 | Two fast, strong fighters with planks for shields. | 1341 -> 1070 | 384 -> 352 | 1.4 -> 1.3 |
| Troll Bridge | 6 | Keeps sending out Trolls. Enemies near the bridge walk slower. | 1164 -> 1370 |  |  |
| Troll King | 8 | His club hits groups. Gets angry after enough enemy cards. Retaliate: pulls troops in and smashes them. Repeats. | 3520 -> 3600 | 419 -> 348 | 1.4 -> 1.3 |

---

# Change log: v99, Version 1.50 (29 December 2026, first beta)

Made from Version 1.33. Old saves and runs keep working: no ID was renamed or removed.

**107 new cards, 5 new artifacts and a reworked Arcana. The game now has 254 cards.** The average cost is 3.9 Mana. Every new card has its own drawing, detail lines and Unbound form.

## Arcana: left and right are gone

An Arcana card now has one job, whoever plays it and wherever. Nothing depends on the lane any more. **Cut the Deck is now Full Spread** (same ID `cutdeck`, so runs that own it keep it): Your Arcana cards show their other side as well. Each gains a second effect, shown on the card.

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| The Fool (Common) | 2 | Enemies ignore him until he attacks. That first hit does triple damage. | **Leap of Faith:** When he dies, he leaps into the other lane and starts over, once. |
| The Chariot (Rare) | 3 | Races to buildings and knocks enemies out of its way. | **No Brakes:** Runs over every ground troop in its way, however big, for 300 damage each. |
| The Star (Epic) | 3 | Its shots also heal your weakest troop nearby. | **Falling Star:** When it dies, it crashes into the healthiest enemy troop for 500 damage, or into a tower for 200. |
| Judgement (Epic) | 4 | Its horn brings back your last fallen troop, again and again. | **Last Trumpet:** When it dies, it brings back your last 2 fallen troops and finishes every enemy near it with less than half its health. |
| The Lovers (Epic) | 4 | Enemies inside fight for you for 3 seconds. | **Till Death:** The enemy closest to the middle stays yours for good. |
| Strength (Epic) | 5 | She and friends near her do 30% more damage. | **Lionheart:** The first time a friend near her would die, it holds on with 1 health and cannot be hurt for 2 seconds. |
| Wheel of Fortune (Epic) | 5 | Rolls to buildings. Each hit is stronger than the last. | **Spin Again:** When it breaks, it spins once more. It comes back whole, explodes for 800 damage or pays you 3 Mana. |
| Death (Legendary) | 2 | Enemy troops inside with less than 35% health die at once. | **Death's Due:** Each troop it takes pays you 1 Mana, up to 3. |
| The Hanged Man (Legendary) | 4 | Half the damage he takes also hurts every enemy near him. | **Trading Places:** Whoever beats him hangs in his place for 6 seconds and takes 600 damage, or 200 if it is a tower. |
| The Tower (Legendary) | 4 | Two Pages jump out with every third of its health it loses. | **Lightning Strikes Twice:** When it breaks, lightning hits every enemy within 5 tiles for 500 damage. The first time, the tower stands up again at half health. |
| The Sun (Legendary) | 6 | Burns every enemy in its lane. | **High Noon:** After 8 seconds it stands at its highest. From then on it burns both lanes and heals your side too. |
| The World (Legendary) | 6 | Every 5 seconds it pulls in every enemy near it and hurts them. | **World's End:** When it dies, its lane breaks open: 1000 damage to every enemy there, and 350 to towers. |

## Five new families

### Ghosts

**Haunting** (Epic artifact): An enemy troop that beats one of your Ghosts fights for you for 2 seconds. At most once every 10 seconds.

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Wisps (Common) | 1 | Two floating lights. Enemies go for them first. | **Wrong Way:** Each of them leads the first enemy that comes close off into the other lane. |
| Cold Hand (Rare) | 2 | Comes up under the nearest enemy and holds it by the ankle. | **High Five:** Every friend it touches does double damage with its next hit. |
| Sheets (Common) | 3 | Four ghosts in bedsheets. The first hit only takes off the sheet. | **Laundry Day:** When a sheet comes off, it lands on the closest enemy, who cannot see to fight for 2 seconds. |
| Mourner (Rare) | 3 | Enemies near her cannot heal or gain shields. | **Inheritance:** When she dies, your next troop gets half her health on top of its own. |
| Banshee (Epic) | 4 | Her scream hits a wide cone and stops charges, beams and abilities. | **Choir:** Every 6 seconds all your troops scream with her. Enemies near any of them are pushed back and take 120 damage. |
| Poltergeist (Epic) | 4 | Throws enemies at other enemies. | **Moving Day:** Every 5 seconds furniture flies out of the enemy castle and onto the strongest enemy troop for 220 damage, or onto a tower for 80. |
| Ferryman (Legendary) | 6 | Picks up friends who die near him. They come back as ghosts when he reaches a tower, or when he falls. | **Take You With Me:** Each friend who dies near him takes an enemy of the same cost or less along. |
| Reaper (Champion) | 5 | Finishes enemies under 20% health. **On Deploy:** marks the strongest enemy. If it dies, he heals fully. Repeats. | **Day Off:** No friend can die near him. They hang on at 1 health. |
| Haunted House (Epic) | 4 | Quiet until attacked. A Ghost floats out for every fifth of its health it loses. | **Open House:** Every enemy who comes close has to walk through it, and comes out with half the health. |
| Hush (Common) | 1 | Enemies inside cannot charge, summon or use abilities. | **Library Rules:** For 8 seconds nobody in the arena can charge, summon or use abilities. Not even you. |
| Fog (Epic) | 3 | Hides your troops inside until they attack. That first hit does double damage. | **Lost:** Enemies who walk in come out in front of their own castle. |
| Seance (Legendary) | 4 | Everyone who died there in the last 10 seconds comes back as your ghost. Ghosts take the empty chairs. | **Special Guest:** A random boss sits down with them and fights for you for 8 seconds. |

### Hive

**Honeycomb** (Rare artifact): Each Hive card that survives 10 seconds pays back 1 Mana.

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Larva (Common) | 1 | Fat, slow and hungry. Gets in the way. | **Cocoon:** Wraps up the first friend near it that is about to die. It hatches 4 seconds later with half its health. |
| Wasps (Common) | 2 | Two in each lane. Their stings keep hurting. | **Picnic:** They buzz round the enemy towers, which shoot at them and nothing else. Each can take 4 hits. |
| Worker Bees (Common) | 3 | Three busy flyers. Each leaves honey where it dies, which heals a friend. | **Building Site:** They repair your weakest tower for 20 seconds instead of fighting. |
| Bumble (Rare) | 4 | Big and bouncy. Bumps enemies backwards. | **Pollen Cloud:** Enemies it flies over sneeze, and miss every other attack. |
| Dragonfly (Epic) | 3 | Too quick for ground troops to hit. Attacks flyers first. | **Wingman:** Flies circles round your strongest troop and takes the shots meant for it, at half the damage. |
| Wax Maker (Epic) | 4 | Gives your troops nearby a wax shield every few seconds. | **Candlelight:** Friends near her burn like candles: twice as fast, but slowly melting. |
| Hornet (Legendary) | 5 | Flies at a building and stings once for huge damage. Then the sting is gone. | **Sting Operation:** Goes into hiding, and stings the next troop or building your opponent plays as it lands. |
| Honey Bear (Epic) | 6 | Carries a honey pot. It breaks at half health, and everyone near him gets stuck. | **Sweet Tooth:** Only eats buildings and towers, twice as fast. Each one he finishes makes him 50% bigger and heals him. |
| Queen Bee (Champion) | 5 | **On Deploy:** calls 3 Worker Bees to guard her. Repeats. | **Royal Jelly:** Feeds your weakest troop near her until it has three times the health and damage. Then the next one. |
| Beehive (Rare) | 4 | Nothing comes out until it is hit. Then the Wasps do. | **Honey Jar:** Also fills with honey while nobody hits it. When it breaks or its time is up, you get up to 4 Mana. |
| Honey (Rare) | 2 | Sticky ground. Enemies move and attack a third slower. | **Bait:** Pours it all on the strongest enemy inside. Everyone in the lane attacks it for 4 seconds, both sides. |

### Night Court

**Feeding Time** (Epic artifact): Play a Night Court troop on top of one of your troops to eat it. It gains all of its health and half of its damage. Its health stops at double its own.

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Thralls (Common) | 1 | Two pale servants. When one dies, your nearest troop heals. | **Moving Up:** Any that survive 10 seconds become Vampires. |
| Leeches (Common) | 2 | Cling to an enemy and drain it. What they drink heals your weakest tower. | **Bloodline:** For 7 seconds they tie your strongest troop to the strongest enemy troop. What would hurt your troop hurts the enemy instead. |
| Fledglings (Rare) | 4 | Two young vampires on foot. Below half health they turn into bats and fly. | **Uninvited:** Nobody sees them until they knock on the enemy Main Castle. They do 40% more damage there. |
| Coffin (Epic) | 4 | Slides along the ground to a building. When it breaks, a Vampire climbs out. | **Buried Alive:** Also shuts on the first enemy troop it meets and sinks into the ground with it for 10 seconds. |
| Butler (Epic) | 3 | Gives his own health to your hurt troops nearby, until he has none left. | **Spotless:** Also tidies away every enemy zone, trap and cloud on the ground, wherever it is. |
| Vampire Bat (Epic) | 5 | A huge bat that heals for half the damage it does. | **Upside Down:** Every 5 seconds the world around it flips. Enemy flyers fall and have to walk, and ground troops float helplessly for 2 seconds. |
| Countess (Legendary) | 4 | Each hit steals some of the target's strength. | **Portrait:** Paints the strongest enemy troop every 12 seconds. Your troops can hit the painting to hurt it, wherever it is. |
| Ancient (Legendary) | 7 | Huge, fast and starving. Loses health all the time, and wins it back with every bite. | **Old Blood:** While he lives, you pay for cards with his health instead of Mana. |
| Count (Champion) | 5 | Heals with every bite. **On Deploy:** becomes a cloud of bats and lands on the weakest enemy. Repeats. | **Never Dies:** Leaves a tomb by your castle. Whenever he dies he climbs out of it again, until the tomb is broken. |
| Chalice (Legendary) | 3 | Drinks the first friend of 3 Mana or less that touches it. Your next card costs 2 less Mana. | **Cheers:** Also makes all your troops in the lane share their health out equally. |
| Blood Moon (Legendary) | 4 | Your troops inside heal for half the damage they do. Enemies inside cannot heal. | **Full Moon:** Your troops inside turn into werewolves until it sets: faster, stronger and tougher. |

### Snowfolk

**Frostbite** (Rare artifact): Snowfolk hits add frost. 3 of them freeze an enemy for 2 seconds. Then it is safe from frost for 2.5 seconds.

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Snowlings (Common) | 2 | Five tiny snowmen who slowly melt. | **Snowball Fight:** Stay by your tower and throw slowing snowballs for as long as they live. They never melt. |
| Penguins (Common) | 2 | One in each lane. They slide in on their bellies and knock their first target back. | **Huddle:** Gather round your strongest troop in their lane. It cannot be slowed, stunned or frozen. |
| Snowman (Common) | 3 | His hits slow. When he breaks, two Snowlings are left. | **Snow Castle:** Turns into a snow copy of your Main Castle. Enemy troops in the lane attack that instead of anything else. |
| Snow Owl (Rare) | 3 | Slows flyers so much that they can barely move. | **Special Delivery:** Your next card is a free random spell. |
| Skater (Epic) | 4 | Skates circles round enemies and leaves ice they slip on. | **Figure Eight:** Everything inside each loop she finishes freezes for 1.2 seconds. |
| Sled (Rare) | 4 | Four dogs pull it at a building, faster and faster. If it breaks, the dogs run on. | **Presents:** Every 3 seconds one of your troops gets a present: more health, more damage or more speed. One each. |
| Krampus (Legendary) | 5 | Stuffs the first enemy troop he hits into his sack. It stays there until he falls. | **Naughty List:** Your opponent cannot play their favorite card for 20 seconds. |
| Yeti (Epic) | 6 | Rolls a snowball as he walks. It grows until he throws it at the first enemy he meets. | **Blurry Photo:** Only towers and spells can hurt him. Troops never believe he is there. |
| Snow Queen (Champion) | 5 | Her hits slow. **On Deploy:** raises a wall of ice in front of her. Repeats. | **Cold Heart:** A splinter of her mirror makes the strongest enemy troop fight for you for 6 seconds. |
| Icicle (Rare) | 4 | A cold beam that slows its target more and more until it freezes solid. | **Chandelier:** Hangs over the lane, where nobody can reach it. Drops on 2 enemies at once, or on one of 4 Mana or more, for 1000 damage. From then on it works as usual. |
| Blizzard (Rare) | 4 | Enemies inside attack 40% slower. | **Whiteout:** For 6 seconds nobody in the arena can shoot further than 2 tiles. |
| Avalanche (Epic) | 6 | Snow pours down one whole lane and buries everything for a moment. | **Ski Lift:** Also carries all your troops in the lane up to the river. |

### Pirates

**Jolly Roger** (Rare artifact): When a Pirate hits a tower, it steals 1 Mana from your opponent. At most once every 3 seconds.

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Swabbies (Common) | 2 | Four cheerful sailors with mops. Not very good at fighting. | **Mutiny:** They pile onto the strongest enemy troop. If they hold on for 6 seconds, it joins you for good. |
| Parrot (Rare) | 2 | Copies the attack of the friend it flies beside, at half strength. | **Polly Wants Two:** Your next troop arrives with a tiny second copy of itself. |
| Peg Leg (Common) | 3 | Every third hit is a kick that sends the target flying back. | **Dig Here:** Digs up a chest every 8 seconds: health for everyone near him, then 1 Mana, then a bomb, and so on. |
| Powder Keg (Rare) | 3 | Rolls a barrel at a building. If he falls, the barrel keeps rolling. | **Hot Potato:** Straps the keg to the first enemy troop he reaches, who runs home with it. It goes off after 3 seconds for double damage. |
| Harpooner (Rare) | 4 | Pins flyers to the spot. | **Gone Fishing:** Sits down by the river and pulls out a random troop of 3 Mana or less every 10 seconds. |
| Smuggler (Legendary) | 3 | Nobody sees him until he attacks. Your next troop of 4 Mana or less can be played right beside him. | **Black Market:** Swaps the cheapest card in your hand for the most expensive one in your opponent's, for the rest of the battle. |
| Airship (Legendary) | 7 | A flying ship that drops two Swabbies every few seconds. | **Broadside:** Turns side-on at the river and fires every gun it has at whoever is closest, until it falls. |
| Captain (Champion) | 4 | **On Deploy:** calls three cannon shots onto the enemies near him. Repeats. | **Join the Crew:** Every enemy troop he beats comes back as part of his crew, with half its health. |
| Crow's Nest (Common) | 3 | Only shoots flyers, from very far away. | **Zip Line:** Your ground troops who come near climb up and slide down a rope to the river. |
| Plank (Common) | 2 | Pushes enemies back 2 tiles. | **Springboard:** The plank stays for 10 seconds. Play a troop on it, and every enemy within 4 tiles is flung 6 tiles back for 200 damage. |
| Treasure Map (Legendary) | 1 | Marks a spot on the enemy side. Stand a troop on it for 4 seconds to get 3 Mana. | **Fake Map:** Enemy troops in the lane run to dig it up, and find a bomb after 3 seconds. |


## New cards for the older families

### Flasks

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Magnum (Epic) | 6 | Catches enemy shots near it. When it breaks, it throws that damage back. | **Pop the Cork:** Every hit shakes it. After every 15th, the cork flies across the arena at the nearest tower for 450 damage. |
| Gas Flask (Rare) | 3 | Floats over enemies and leaks gas on everything below it. | **Laughing Gas:** Enemies below laugh too hard to fight for 2 seconds, once each. |
| Acid Flask (Rare) | 3 | Walks to a building and bursts on it. The acid keeps burning. | **Rust:** The building it hits also works at half speed for 10 seconds. |
| Growth Flask (Epic) | 3 | Your nearest troop drinks it and grows 50% bigger and stronger. | **Two Heads:** Your troop also grows a second head and attacks two enemies at once. |
| Love Flask (Legendary) | 4 | Bursts on an enemy troop, which follows your nearest troop around like a puppy. | **Heartbreak:** Splits up a push. Every enemy troop within 3 tiles walks off to the lane it did not want, heartbroken, for 4 seconds. |
| Vials (Common) | 2 | Three tiny bottles. One burns, one slows and one stings. | **Chemistry Set:** They pour into each other and make a big Flask: Acid, Gas, Growth or Love. |
| Flask Launcher (Epic) | 4 | Lobs a random Flask over the river every 7 seconds. | **Vending Machine:** Also makes your next card a free Flask, every 10 seconds. |
| Acid Rain (Epic) | 4 | Enemies inside take 30% more damage. | **Clean Slate:** Also washes every shield, boost and enchantment off the enemies inside. |

### Trees

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Acorns (Common) | 1 | Two acorns. Any that live 8 seconds grow into Saplings. | **Squirrel:** A squirrel buries one by each enemy side tower. 8 seconds later they come up as Saplings. |
| Palm (Common) | 3 | Throws coconuts that hit flyers twice as hard. | **Coconut Crabs:** Every coconut cracks open and a small crab climbs out. |
| Tumbleweed (Rare) | 3 | Rolls into buildings and bounces off, a little faster every time. | **Ricochet:** Flies from one enemy tower to the next, over and over, until it falls apart. |
| Maple (Epic) | 4 | Drips sticky sap. Enemies near her move half as fast. | **Autumn:** For 15 seconds she drops her leaves over your troops near her. Nobody can see them unless they are fighting. |
| Mistletoe (Epic) | 3 | Floats over two enemies and makes them stop to kiss. | **Truce:** Floats over the bridge for 20 seconds. Enemies there forget how to fight. |
| Redwood (Legendary) | 8 | The tallest thing in the arena. When it falls, it crushes everything in front of it. | **Evergreen:** Grows back from its stump at half size each time it falls, three times. |
| Thornwall (Common) | 3 | A short hedge. Pushes back anything that hits it up close. | **Overgrowth:** Grows wider every 3 seconds until it closes off the whole lane. |

### Great Beasts

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Hedgehog (Common) | 2 | A tiny tank. Anything that hits it up close gets spiked. | **Acupuncture:** Also pricks your troops near it, healing them and clearing every slow and stun. |
| Armadillo (Rare) | 4 | Rolls at buildings. Curls up when hurt and takes half damage. | **Cannonball:** Your Main Castle fires it at an enemy tower for 300 damage. Then it runs home and goes again. |
| Crab (Legendary) | 4 | Walks sideways to whichever enemy tower is weaker, crossing lanes on the way. | **Hermit:** Rips a new shell out of every enemy building or tower it reaches: 700 damage, and a shield just as big for the Crab. Once each. |
| Sloth (Epic) | 4 | Hugs the first enemy it reaches. Neither can do anything until the hug ends. | **Nap Time:** Falls asleep for 30 seconds. Its snoring makes every enemy in the lane attack 40% slower, towers too. |
| Snail (Legendary) | 7 | Has a stone tower on its shell, which shoots while the Snail crawls to a building. | **Moving House:** Picks up your side tower in its lane and carries it along. Nothing can hurt the tower while it rides, and it goes home when the Snail dies. The Snail has half the health. |
| Worm (Legendary) | 7 | Travels underground, safe from everything. Comes up to swallow one troop whole. | **Guard Worm:** Circles under your castle and eats the first three enemy troops to come near it, whatever their size. |
| Tar Pit (Rare) | 3 | Ground troops inside move much slower, and small ones sink. | **Fossil:** Also digs up a Bone Beast, stronger for every troop that has died this battle. |

### Gargoyles

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Pebbles (Common) | 2 | Four little stones, two in each lane. | **Skipping Stones:** They skip four times on the way, hitting whatever they bounce on for 100 damage. |
| Spout (Common) | 3 | Sprays rain that nudges its target back. | **Rooftop Rain:** Flies home for 25 seconds and rains on your towers. They heal, and nothing can burn or curse them. |
| Buttress (Rare) | 4 | A tough flyer. Takes half damage from whatever it is facing. | **Sky Shield:** Hovers over your weakest side tower with twice the health. Takes every spell meant for your towers, at half the damage. |
| Lookout (Epic) | 4 | Shoots flyers first, from very far away. Can see invisible enemies. | **Spy:** Shows you the cards in your opponent's hand while it lives. |
| Stone King (Legendary) | 6 | Flies up and drops onto the biggest group of enemies nearby, again and again. | **Monument:** Turns to stone for 30 seconds. Every enemy troop and shot in the lane has to go for him first, for a third of the damage. |
| Steeple (Epic) | 5 | Drops a heavy stone on the strongest enemy close by. Slow, but it crushes tanks. | **Sundial:** Also casts a shadow that sweeps round it. Each touch takes a tenth of an enemy troop's full health. |
| Downpour (Rare) | 3 | Flyers inside fall to the ground and have to walk. | **Mudslide:** The ground slides away as well, and carries enemies back to their side. |

### Riders

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Unicycle (Common) | 2 | Fast and wobbly. Dodges the first hit. | **Tightrope:** Rides on a rope high above the ground until he starts to fight. Only what can hit flyers reaches him up there. |
| Pogo (Rare) | 3 | Bounces to buildings and over the river. Cannot be hit in the air. | **Springs:** Leaves springs behind. Your troops that step on one jump 3 tiles forward. |
| Glider (Epic) | 4 | Flies to a building and crashes into it. Fights on foot after that. | **Leaflets:** Also drops leaflets every 8 seconds. Your opponent's next card costs 1 more Mana. |
| Tow Truck (Legendary) | 4 | Hooks your slowest troop and tows it along at full speed. | **Clamped:** Also clamps every enemy building he reaches and drags it off the field. |
| Steamroller (Epic) | 7 | Flattens small troops in its way. Nothing can push it. | **Pancake Day:** Whoever it rolls over is flat for 3 seconds and cannot fight. |
| Oil Slick (Rare) | 2 | Enemies inside slide backwards and cannot charge. | **Slip and Slide:** Also slides your own troops forward, at triple speed. |

### Sky Beasts

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Sylphs (Common) | 2 | Three tiny wind fairies. Each hit nudges its target back. | **Lift Off:** They hold the strongest enemy ground troop near them up in the air. It cannot fight while one of them lives. |
| Pegasus (Rare) | 4 | Gallops on the ground, then takes off at the river and flies. | **Rescue:** Carries your most hurt troop home and heals it by half, again and again. |
| Manticore (Epic) | 5 | Fires a fan of tail spikes. Best against crowds. | **Spike Field:** Its spikes stay in the ground for 4 seconds and hurt whoever walks over them. |
| Sphinx (Legendary) | 5 | Asks the nearest enemy a riddle. It stands still, thinking. | **Wrong Answer:** Every riddle makes your next card 1 Mana cheaper. |
| Chimera (Legendary) | 6 | Three heads, three targets. One burns, one bites and one butts. | **Break Up:** When it dies, the three heads go on as three smaller beasts. |
| Gust (Common) | 1 | Your troops inside move 40% faster. | **Do It Again:** Your troops inside also use their On Deploy or landing ability again. |

### Demons

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Hellhound (Rare) | 3 | Runs at buildings, faster every time it is hurt. | **Fetch:** Runs to the enemy castle and back. If it gets home, you gain 3 Mana. |
| Cerberus (Legendary) | 6 | Each time it loses a third of its health, a Hellhound jumps out. | **Stay:** Sits on the bridge in its lane. No enemy ground troop can cross while it lives. It also has 60% more health. |
| Pit (Legendary) | 3 | Your opponent cannot play cards near it. | **No Refunds:** Lets your opponent play there, and swallows the next card of 4 Mana or less. |
| Leash (Epic) | 2 | Drags one enemy 4 tiles towards your side. | **New Collar:** The enemy runs to your castle and guards it for 6 seconds instead. |

### Trolls

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Boulder Sling (Rare) | 5 | Two Trolls throw boulders over the river. Slow and heavy. | **Rock Garden:** The boulders stay where they land for 12 seconds and block the way. |
| Big Club (Epic) | 5 | One giant whack on the strongest enemy inside. | **Whack-a-Mole:** Whacks eight times, each time at the strongest enemy there, for 300 damage. |
| Bear Traps (Rare) | 3 | Buries three traps. Each one grabs the first enemy to step on it. | **Actual Bears:** An angry bear climbs out of each trap that snaps shut. |

### Coven

| Card | Mana | What it does | Unbound |
|---|---|---|---|
| Witch (Champion) | 5 | **On Deploy:** curses the strongest enemy. Its pain is shared with every enemy near it. Repeats. | **Cauldron Queen:** Keeps every spell you play while she lives. After three, she pours them all out over the arena again. |
| Wizard (Champion) | 4 | **On Deploy:** casts your last spell again, for free. Repeats. | **Open Book:** Casts a random spell every 5 seconds instead. |


## What else changed

- The shop offers a family's artifact once you own 2 of its cards, as before.
- The computer knows how to use the new spells, and it lays Bear Traps and Treasure Maps where they make sense.
- While you drag a card, the arena shows what matters for it: who Feeding Time would eat, where a Smuggler lets you play, who a Seance can bring back.
- *Choices: numbers were set with test battles, each card against one of the same cost with the same other seven cards. Most land between 40 and 60%. Pirates are a little weaker on purpose until you own Jolly Roger.*
- *Choices: a free card (Special Delivery, Vending Machine) is the next card you draw. It costs nothing, is gone once played, and there is only one from the Vending Machine at a time.*
- *Choices: bosses, and troops that cannot be moved, shrug off most tricks. Champions think, love and hug for half as long. Elder Dragons never come back as ghosts, are never eaten, fed or grown.*
- *Choices: the new family artifacts do not work in multiplayer, like the other family artifacts. The cards do, and both players see the same battle.*

---
# Change log: v104, Version 1.36 (30 December 2026)

Added to Version 1.36. The rules are in `presence.sql` of the website.

- **Status circles** on profile pictures: online, idle (an active session, nothing touched for an hour) and invisible (no active session). Your Profile > Online Status: always appear invisible.
- **One game log-in and one website log-in** for each account. `mx_sit` is called every 30 seconds, a new log-in takes the place, and `ww_save` refuses the older one.
- **Friends** sort by online first unless the player picked another order.
- **Google, Discord and GitHub** log-in on the web, once they are on in Supabase (`oauth.sql` of the website). Not in the apps.
- **Player counts** are on Casual and Competitive.
- **VIP** shows by itself, like Mystix Developer, next to the chosen flair.

# Change log: v102, Version 1.36 (30 December 2026)

Made from Version 1.35. Old saves keep working. The website and the server changed with it.

- **Friends,** above Casual and Competitive: add players by name, accept or decline requests, favorites at the top, remove and block. Sort by medals (then achievements), achievements, name, online first or newest.
- **Friendly battles:** Battle opens a private lobby and invites that friend. One invite a minute, and it lasts 5 minutes. The invite waits until they are on the main menu or in Multiplayer.
- **Private lobbies of your friends** are at the top of the lobby list, with their code.
- **Direct messages** between friends who are both 18 or over. A mute or a temporary ban doesn't stop them, a permanent ban does, in both directions.
- **Global Chat** in the game: the same chat as on mystix.games. The newest 1000 messages are kept, however old they are.
- **Moderation:** team accounts and the moderators they choose can mute and ban for any time in days, hours, minutes and seconds, or ban permanently. Every button asks first. A banned player sees a countdown on the gray button and where to appeal.
- **Date of birth** at sign-up, in the game and on the website. 3 or younger and 100 or older are asked again, and 126 or older is refused. An account without one has to give it before the main menu shows. Guests are not asked: they can still play, without friends, chat or messages.
- **Under 18:** no Global Chat button and no messages. Friends and friendly battles work.
- **Emails that can't be sent:** sign-up and Forgot Password say so clearly, nothing is lost, and trying again works.
- **Security:** limits on how often someone can chat, message, ask or report, and a captcha for sign-up, login and password emails that is off until the server has a key.
- **Website:** Friends page with messages, name colors, "Live chat" is now Global Chat, and an Admin page for the team (players, totals, reports, a log and a private chat).

*Choices: blocking works for chat, messages and friends together. A friend you can't message shows no Message button, without a reason, so nobody's age is given away. Friends show whether they have the game open.*

For developers: `SOC` (friends, chat, messages) and `yn` in index.html; `age`, `BORN`, `bornSure`, `auth` in `ACC`; `friendly`, `pals`, `hosting` in `MP`. The engine did not change. Server: names.sql, then social.sql of the website, **before** the website and the game. chat.sql there is the chat as it was, to go back. Tests: tests/accounts/social.sql, tests/browser/v136 (node). **The unreleased v1.50 branch says build 101: it has to become 103, and 1.36 has to be merged into it.**

**The captcha:** put the public Turnstile site key in `public.settings` (key `captcha`), and only then switch the captcha on in Supabase. The check is mystix.games/check.html, so the widget needs the host name mystix.games. The Android and desktop apps show the same page and need no new app file. Installed iPhone apps can't show it until they get a new app file (`apps/ios/main.swift` is ready): without that, log-in and sign-up fail there while the switch is on.

# Change log: v100, Version 1.35 (30 December 2026)

Made from Version 1.34. Old saves keep working. The first half of 1.35: the profile editor and name colors are in the section below.

- **Casual lobbies are Public or Private.** Public ones are in a scrolling list on the Casual screen with their code. One tap joins.
- **Lobby mode:** Custom (the lobby as it was) or Endless (the rules of Casual Endless).
- **Players Online** on the Multiplayer screen: red for 0 or 1, green from 2. Below it, how many are in multiplayer: a match, a lobby or a search.
- **The extra player:** while one person is in multiplayer, a bot turns up with a 1% chance every second. It joins their public lobby or random search as a player, without the word Bot. 20% chance to leave every minute, never during a match, and 30 seconds until it may return.
- **Cancel** on a Competitive search goes back to Competitive.
- **Mail** in the top right corner of the main menu, with a letter for every numbered update. Add one to `MAIL` with each release.
- Fixed: a host who tapped a player's name in the lobby caused an error.

**Not in this release, all of it needs the database:** name colors on the website (run names.sql of the website), date of birth at sign-up, friends (list, requests, friendly battles, their private lobbies), direct messages, Global Chat in the game, the 1000-message limit, mutes and bans. The live chat's rules (chat.sql, reviews.sql) are not in either repository. **The unreleased v1.50 branch also says build 100: it has to become 101, and 1.35 has to be merged into it.**

For developers: `world`, `note_`, `tally`, `lobbies`, `ph`, `extra_`, `kind_`, `comp` in `MP`; `MAIL`, `mail`. Every open game now holds one Supabase Realtime connection. Test: tests/browser/lobbies35.py. tests/browser/lobby.py works again with the login screen.

# Change log: profile editor and name colors (part of Version 1.35)

- **Your Profile.** Tap your name on the main menu. Change your profile picture, flair and name color, and everything else from the website's profile: public page, achievements to show, multiplayer bots, and the team's own picture. Email and password stay on the website. Guests can only change their name color.
- **Name colors you own moved to the profile.** The Prestige Shop only shows the ones you don't own.
- **Free name colors:** Black, White, Red, Dark Blue and Yellow. Parchment stays free too.
- **New players** start with a black or white name at random, and the New! flair as before. Existing players keep their color.
- **14 static colors for 1 Prestige Point each,** in a drop-down in the shop: Orange, Teal, Purple, Light Blue, Light Red, Cyan, Pink, Green, Lime, Magenta, Peach, Lavender, Brown, Gray.
- **On mystix.games**, once names.sql has been run, names show their color in the chat, reviews, leaderboard, search and profiles, and the profile page can change it.

For developers: `ACC.profile`, `ink_`, `setInk`, `STATIC`. New save fields `ui.inkNew` (a random color not chosen yet) and `ui.inkSeen` (the last website choice taken over). Run `names.sql` of the website on the server **first**. Without it the game works, but colors are not shared with the website. Tests: tests/browser/profile.py, tests/accounts/names.py.

# Change log: v99, Version 1.34 (29 December 2026)

Made from Version 1.33. Old saves keep working: no ID was renamed or removed.

- **Login screen.** The game now opens on the login screen everywhere. Logged in: Play as "your name" or Play as Guest. New here: log in, create an account, or Or Play as Guest.
- **Guests.** A guest gets a made-up name (Guest_1234). Their progress lasts until the tab or app is closed, and moves into a new account if they register. They can play Casual Multiplayer. Competitive needs an account. Dark red CAUTION notes say so. Progress saved on a device before this version is kept, and a guest starts from a copy of it.
- **Updates happen by themselves,** on the main menu or login screen, or right after a won battle. After a battle the run carries on with its unopened chest or satchel. Otherwise you return to the login screen, still logged in. After a lost battle it updates on the main menu.
- **Update screen.** A green bar takes at least 3 seconds to reach 100%, then Installing takes at least 5.
- **Apps.** The play time, achievement and review goals are gone. Everyone can play, logged in or not, and updates no longer log you out.
- The notes about bots are gone from Create Account and the Library.

For developers: `gate`, `beGuest`, `update` and `bar_` in `ACC`. Session keys `ww-guest`, `ww-guest-on`, `ww-in`, `ww-gate`, `ww-run`, `ww-over`, `ww-tried`; a guest's save is `witches-and-wizards-2-tab` in sessionStorage. Test: tests/browser/login34.py. tests/browser/lock.py is out of date: the lock is gone. **The unreleased v1.50 branch also says build 99: it has to become 100.**

# Change log: v98, Version 1.33 (29 December 2026)

- **Enchanter:** "You always keep at least 4" is gone. The exile can take your last cards.
- **Empty deck rule, for every class and mode:** with 0 cards in your deck you can't start the next round. The game says "You can't continue without any cards in your deck!" with Go Back and Forfeit Run, and Forfeit Run asks again if you are sure.
- In a multiplayer match, forfeiting leaves the match. If your deck is still empty when the time for a duel runs out, you are out of the match and the others play on.

# Change log: v97, Version 1.32 (29 December 2026)

Made from Version 1.31. Old saves and runs keep working.
- **20 new cards:** the Arcana and Elder Dragons families. **16 new artifacts** and the Invisible enchantment. Details are in the sections below.
- **Strength on cards:** a card with a change shows it at the bottom, +2 in lime green or -1 in red, in place of the enchantment's name or the rarity. It is never in the top right corner any more. Cards without a strip at the bottom, such as your hand in a battle, show it in the bottom right corner. The enchantment's icon and color stay.

# Change log: Arcana and Elder Dragons (29 December 2026)

Two new families, 20 new cards and 2 new artifacts. The game now has 147 cards. Also in this version: the 14 family artifacts, Invisible and Main Castle, which were finished after 1.30 went live.

## Arcana, a new family

**12 new cards. Each does one thing on the left and the opposite on the right.** Played on your left, a card is upright and gold. On your right it is reversed and violet. In multiplayer both players use their own left and right. While you drag one, the arena shows both halves and says what it will do.

| Card | Mana | Left | Right | Unbound |
|---|---|---|---|---|
| The Fool (Common) | 2 | Nobody sees him until he attacks | Every enemy near him chases him | **Leap of Faith:** when he dies, he gets up in the other lane as the other Fool |
| The Chariot (Rare) | 3 | Friends near it keep up | Knocks enemies out of its way | **No Brakes:** runs over every ground troop for 300 damage each |
| The Star (Epic) | 3 | Its shots also heal your weakest troop nearby | Its shots slow enemies | **Falling Star:** crashes into the healthiest enemy troop for 500 |
| Judgement (Epic) | 4 | Brings back your last fallen troop | Finishes enemies under 25% health | **Last Trumpet:** when it dies, 2 troops come back and enemies near it under half health die |
| The Lovers (Epic) | 4 | Friends inside take half damage for 6 seconds | Enemies inside fight for you for 4 seconds | **Till Death:** the friend in the middle comes back once, or the enemy in the middle stays yours |
| Strength (Epic) | 5 | Friends near her do 30% more damage | Enemies near her do 30% less | **Lionheart:** friends near her survive the first deadly hit |
| Wheel of Fortune (Epic) | 5 | Each hit is stronger than the last | The first hit does triple damage | **Spin Again:** comes back whole, explodes or pays 3 Mana |
| Death (Legendary) | 2 | Friends inside cannot die for 4 seconds | Enemy troops under 30% health die | **Death's Due:** 1 Mana for each, up to 3 |
| The Hanged Man (Legendary) | 4 | Half the damage he takes heals your weakest tower | Half of it hurts enemies near him | **Trading Places:** whoever beats him hangs for 6 seconds and takes 600 |
| The Tower (Legendary) | 4 | Armed Pages jump out as it loses health | Burning Pages jump out | **Lightning Strikes Twice:** 500 to enemies near it, and it stands up again once |
| The Sun (Legendary) | 6 | Heals your troops and towers in its lane | Burns enemies in its lane | **High Noon:** after 8 seconds, both lanes and both effects |
| The World (Legendary) | 6 | Pushes enemies near it away | Pulls them in | **World's End:** 1000 damage to every enemy in its lane when it dies |

- **Cut the Deck**, a new Epic artifact: an Arcana card played in the other lane than your last one pays back 1 Mana. The shop offers it from 2 Arcana cards.
- *Choices: Judgement never brings back Elder Dragons, Pages or a troop that already came back once. The Main Castle belongs to neither lane, so The Sun only reaches it once High Noon lights both lanes, and World's End never does. Boss Cards cannot be taken by Death or The Lovers. Cut the Deck does not work in multiplayer, like the other family artifacts.*

## Elder Dragons, a new family


**8 new cards, all Legendary.** While a dragon lives, it has a power over the whole arena. Only one of each dragon can be out at a time: the card comes back once the dragon is gone.

| Card | Mana | Health | Damage | What it does | Unbound |
|---|---|---|---|---|---|
| Ash Dragon | 7 | 3500 | 250 | The river burns. Enemies who cross it take 80 a second for 4 seconds | **Volcano:** when it dies, it becomes a volcano. For 15 seconds the river keeps burning and rocks rain on the enemy side |
| Stone Dragon | 8 | 6600 | 420 | Your towers take 40% less damage | **Mountain Range:** at half health it lies down across the whole arena and crushes everything in its way. No enemy can walk past for 15 seconds. Then it gets up fully healed |
| Storm Dragon | 6 | 2600 | 200 | Lightning hits a random enemy every 3 seconds for 200, or 60 on towers | **Eye of the Storm:** friends within 3 tiles cannot be hurt, and every enemy outside the eye is struck |
| Gold Dragon | 6 | 3800 | 350 | Both players make Mana 50% faster | **Hoard:** +1 for every coin you own, up to +40. Each enemy it beats pays 1 coin, up to 8 a battle |
| Moon Dragon | 5 | 1600 | 190 | It is night. Enemy towers see 2 tiles less | **Eclipse:** every enemy stops to look up for 10 seconds. The hit that wakes one does triple damage. Repeats every 25 seconds |
| Wind Dragon | 5 | 1500 | 230 | Your troops move 20% faster, enemies 20% slower | **Hurricane:** twice the health. Circles the arena, drags enemy troops along and batters towers |
| Dragon Egg | 5 | 1300 | none | Friends within 4 tiles attack 25% faster. After 30 seconds a Drake hatches (2000 health, 200 damage, flies) | **Mother Is Coming:** if anyone breaks the egg, a random Unbound Elder Dragon comes |
| Dragonfire | 6 | none | 1000 | A beam that splits at every enemy it hits, up to 3 times. Each split does half. 250 to towers | **Forge:** splits no longer weaken it. All your troops get a shield as big as their health and hit 50% harder for 10 seconds |

- **Dragon Crown**, a new Legendary artifact: when an Elder Dragon dies, its arena power stays for the rest of the battle. The shop offers it from 2 Elder Dragons.
- **The arena changes:** lava in the river, stone around towers, storm clouds, falling gold, night, wind. Small round pictures at the right edge show whose powers are at work.
- Card details show each dragon's Arena Power and the limit of one at a time.
- *Choices: stats were raised or lowered after test battles, so some differ from the card sheet (Stone, Gold and Dragonfire went up). Opponents count as owning 20 coins for Hoard, and so does everybody in a Casual match. Like the other family artifacts, Dragon Crown does not work in multiplayer.*

---

# Change log: card redesign, step 13: family artifacts, Invisible and Main Castle (29 December 2026)

- **14 family artifacts**, one for each card family: Jackpot, Mulch, Troll Blood, Stone Drop, Shield Wall, Old Growth, Joyride, Mixology, Wild Weather, Stampede, Full Steam, Fine Print, Witching Hour and Encore. All are Rare. The shop only offers one when you own at least 2 cards it works with. Every number is in `KIT_`.
- **Invisible**, a new enchantment: enemies cannot target the card until it attacks. Area damage still hits it. It turns up a quarter as often as other enchantments (`VEILODDS`).
- Card details now show the card's family.
- "King Tower" is now "Main Castle" everywhere.
- Ken's two jokes about fool's gold now say Leprosy.

---

# Change log: v96, Version 1.31 (29 December 2026, live)

A bug fix patch on Version 1.30. Old saves and runs keep working.

- **Coil:** when its time ran out while it was hidden underground, it stayed in the arena, invisible, and nothing could be placed on its space. Now it leaves and the space is free. The same fix covers Coil dying underground from poison-like damage over time.
- **Lucky Seven:** a 4th thrower, so it is really 7 troops (3 hammers and 4 throwers). Its picture shows all 7. The Mana cost is still 3. Unbound, it now becomes 9, as its name Lucky Nine says, and all 7 have to survive the 5 seconds.
- **The Unbind grimoire is now called Unbound.** What it does did not change.

# Change log: v95, Version 1.30, release (29 December 2026)

Everything for 1.30 in one version. The details are in the sections below.
- **Card redesign:** new names, texts and pictures for the cards and Commanders. Nothing about how they play changed with it, and old saves keep working.
- **Multiplayer:** Standard, Boss Mode and Endless with medals, Casual Endless, and Add Bot in Casual lobbies.
- **Card strength** in +1 and -1 instead of levels and %, and Color Blind Mode.
- **The Magistra** and random starting decks (already live in 1.27).
- **The apps** ask for the VIP goals.

# Change log: card redesign, step 12: last old names (29 December 2026, branch card-redesign)

Labels and code notes only. No rules changed.

- "Crown Tower Damage" is now "Tower Damage".
- Ken's stats say "Leprosy" instead of "Fool's Gold". Nothing else about Ken changed.
- Notes in the code use the new card names. IDs keep the old ones, because saves depend on them.
- HANDOFF.md explains the new art helpers, the spell flights and the renamed Commanders.
- Merged with the latest v1.30: Casual Endless, Add Bot, the VIP goals and card strength in points are all kept. Echo, Cook, Win Streak and Loud Echo use the new names with the new points.

---

# Change log: card redesign, step 11: Commanders (29 December 2026, branch card-redesign)

Drawings and two labels. No rules changed. Ken is unchanged.

- New art for the Sentry, Pyro, Gardener, Cook, Gunner, Hag and Juggler.
- The Hag has her own picture. She shares the ID `motherwitch` with the Hex Witch card and used to share its drawing. `cmdPic()` picks the right one.
- The Gardener's shots are water drops, and the Cook serves bowls of stew.
- On a tower, the Juggler's knives are the counter above the tower.
- The Juggler's "Daggers" label now says "Knives", to match the card text.

---

# Change log: card redesign, step 10: Spells, Demon Dragons and Leprosy (29 December 2026, branch card-redesign)

Names, text and drawings. No rules, damage or timing changed.

- Harpies are now Demon Dragons, in the Demons family. New art and fire, and embers instead of ice when Unbound ones fall. Their Unbound form is now Reborn (was Thaw).
- Fool's Gold is now Leprosy, with new art. Ken's text uses the new name.
- New art for all 16 Spells.
- Spells now visibly leave the caster's castle and fly to the target (`throwSpell()`, `FLY`). They used to drop from above. They land at the same moment as before, because `flight()` already counted from the castle. Ken's spells leave from his own tower.
- The Cauldron and Roller still start where they are played. A flash from the castle now marks the throw.
- New ground effects for Nightshade, Leprosy, Stomp, Broom and Maw.

---

# Change log: card redesign, step 9: Coven and Shapeshifter (29 December 2026, branch card-redesign)

Drawings only. No rules or text changed.

- New art for the 14 Coven cards, the Bully, the Inker, the Toad and the Shapeshifter.
- New shots for the Students, Duellists, Spore Witch, Hex Witch, Enchantress and Inkers.
- Pictures that borrow these drawings change with them: the wizard and witch Commanders, the opponent Barry and the Shapeshifter class.
- Shared parts: `caster()`, `crook()`, `wand_()` and `mote()`.

---

# Change log: card redesign, step 8: Steamworks and Demons (29 December 2026, branch card-redesign)

Drawings only. No rules or text changed.

- New art for the 12 Steamworks and 7 Demons.
- Changing looks kept: the Blaster's gauge climbs as it charges, the Lens and Driller heat up, the Coil rises from its hatch, the Mana Pump's tank fills, the Fencer's blade glints when a block is ready.
- The Kettle fires boiling water, the Riveter fires rivets, and the Jailer's hook line is steel.
- Shared parts: `gauge_()`, `bolts()`, `steam()`, `devil()`, `horns_()` and `emberEye()`.

---

# Change log: card redesign, step 7: Sky Beasts and Great Beasts (29 December 2026, branch card-redesign)

Drawings, and one word in a tip. No rules changed.

- New art for the 6 Sky Beasts, 4 Great Beasts and all their pieces.
- Griffin blows gusts of wind, Harpies fire icicles, and the Cockatrice has a stone-gray beam. Lens and Driller keep the hot one.
- When Unbound Harpies fall, they leave ice instead of bones.
- The tip about an "inferno beam" now just says "beam".
- Shared bodies: `plume()`, `hulk()` and `balloonBag()`.

---

# Change log: card redesign, step 6: Trees, Riders and Flasks (29 December 2026, branch card-redesign)

Drawings only. The engine is unchanged.

- New art for the 4 Trees, 5 Riders and 4 Flasks.
- Willow throws a rock and Buggy fires a harpoon.
- Tobb's friend Gerald is now an Oak, to match his title.
- Shared bodies: `trunk()`, `racer()`, `wheel()` and `bottle()`.

---

# Change log: card redesign, step 5: Gargoyle and Armour art (29 December 2026, branch card-redesign)

Drawings only. The engine is unchanged.

- New art for the 5 Gargoyle cards. Their spit is now water, and so is the Hydra Heads', because they share that shot.
- New art for the 13 Armour cards, Rustguard and Nanny. Headsman throws a crescent axe.
- The Squire class keeps the old knight picture as a drawing of its own.
- Trolls: the rock is now held low, away from the face.
- `hollowSuit()` and `barding()` are the shared bodies for Armour.

---

# Change log: card redesign, step 4: Troll art and a new Puffball (28 December 2026, branch card-redesign)

Drawings only. The engine is unchanged.

- New art for the 10 Troll cards and the single Troll. `trl()` is the shared body for this family.
- Puffball has a new design: a floating, jellyfish-like shroom with a sleepy face.
- Brew is a broken clay jug. Its froth stays purple, to match Ken the Great's potion and his fight.

---

# Change log: card redesign, step 3: Shroom art (28 December 2026, branch card-redesign)

Drawings only. The engine is unchanged.

- New art for the 12 Shroom cards and their 2 pieces. Bombs are now puffballs, for Puffer, Toadstool, Puffball and everything else that drops one.
- Fairy Ring glows mint. The Bone Warden and Madam Hollow now have Sporelings, because they share that drawing.
- Gold Pot: the hand is gone, and there is more gold.
- `shr()` is the shared body for this family.

---

# Change log: card redesign, step 2: Leprechaun art (28 December 2026, branch card-redesign)

Drawings only. The engine is unchanged.

- New art for the 14 Leprechaun cards and their 4 pieces, and for Pip Nettlefoot.
- New shots: horseshoes (Slingers, Trenchcoat), music notes (Fiddler), kettles (Tinker) and coins (Stamper). Firework keeps the rocket.
- Fool's Gold makes a golden cloud. Rainbow lands with a golden flash.
- `lep()` replaces `gob()` as the shared body for this family.

---

# Change log: card redesign, step 1: names and text (28 December 2026, branch card-redesign)

Made from v1.30 (0d414f5). Text only. No stats, costs, counts, behavior or art changed. Old saves and runs keep working, because every ID is the same.

- **Cards:** new names for 125 of 127 cards (Mana Pump and Shapeshifter keep theirs) and all their summoned pieces. New, shorter card text.
- **Commanders:** Sentry, Pyro, Gardener, Cook, Gunner, Hag, Juggler and Ken. The word "Commander" is no longer part of their names.
- **"Evolved" is now "Unbound":** 92 of the 127 forms have new names, and all have new text. The effects are the same.
- **Everything that mentions a card:** opponents, bosses and their lines, artifacts, classes, made decks, tips, tutorial, Library, stats and achievements. Dragon Egg is now Griffin Egg, Goblin Gift is Leprechaun Gift, Goblin Draft is Leprechaun Draft. The achievement Natural Selection is now Break Free (same ID).
- **Under the hood:** `isGoblin` looked for "goblin" in a card's name. It now uses a fixed list of IDs, `LEPRECHAUNS`, with exactly the same cards. A new Leprechaun troop must be added to that list. New helper `many()` for plurals (Calves, Echoes).

**Known and left for later:** the art is still the old art. Lucky Seven still has 6 troops. The Bone Warden raises Sporelings, because he shares that ID with the cards.

---

# Change log: v95, Version 1.30 (28 December 2026)

Made from v93 (Version 1.26). The build number is 95, because Version 1.27 is 94. Version 1.27 (the Magistra and the random starting decks) is already live and is included here. Old saves and runs keep working. **The doubled Mystic odds on Novice and Apprentice from Version 1.26 are included** and did not change again.

## Three new multiplayer modes, in Competitive and in Casual lobbies
Everyone plays a run of their own at the same time. Your own solo run waits and comes back untouched. A match never changes it and pays no Prestige Points.
- **Standard:** 9 rounds, with duels in rounds 3, 6 and 9, and 2 lives. When you lose a life, your towers get exactly the health your opponent's towers had when they won.
- **Boss Mode:** 9 rounds with bosses, then the Finale against each other. If you lose your castle before the Finale: your coins go to 0, you exile 2 random cards for each time you have fallen so far, and you go on with towers at 10% and castle at 20% health.
- **Endless:** up to 10 players, 2 lives, and the last one standing wins. Everyone has the same class, starting deck, difficulty and extra perk: a locked, indestructible Command Tower, a champion of choice, or the same random Boss Card.
- **Casual lobbies** now hold up to 10 players (was 8). New rules: format, time before a duel, difficulty, class and deck, extra perk and extra coins.

## Card strength is now +1 and -1 instead of levels and %
- Every card starts at 0, which is not shown. Each 5% of extra health and damage is now +1, and each 5% less is -1. The badge shows +X in lime green or -X in red.
- **Overpowered:** the chosen card gets +10 and every other card gets -1.
- The Percent or Levels choice in Settings is gone. New there, under Screen: **Color Blind Mode**, which turns pluses blue and minuses orange.
- Strengths that were not a multiple of 5% were rounded up first:
  - Common Ground, Spellslinger: 8% to 10% (+2). Purple Reign, Giant Slayer, Overdressed: 6% to 10% (+2).
  - Full Court: 12% to 15% (+3).
  - Peasant Uprising, Black Book: 4% to 5% (+1). Empty Shelf, Clean Streak, Bookworm: 3% to 5% (+1).
  - Hungry: 2% to 5% (+1) for each card eaten.
  - Hoarder: 1% to 5% (+1) for each card. Bone Collector: 1% to 5% (+1) for every 100 troops.
  - Melting Crown still starts at +6, but now loses 1 each round (was 3%).
- Boosts during a battle (evolved Mini P.E.K.K.A., Royal Chef, Mirror) are now added to a card's strength instead of multiplied.
- Cards in old runs keep their strength, rounded to whole points. Saves are not changed.
- The achievement for a 100% stronger card now reads "Get a card to +20." It needs the same strength as before.
- Not changed: percentages that are not card strength, such as chances, Mana and attack speed, tower health and "12% more damage" artifacts. Boss levels and opponents stay too.

## Starting decks are random again
- Every class that chose from the 6 made decks now chooses from 6 random ones. Each has exactly one win condition and one spell, and the rest are random troops and buildings.
- The odds for each card are the old ones, from v0.85: Common 50%, Rare 35%, Epic 12%, Legendary 2.9%, Champion 0.1%.
- Rogue's decks have 7 cards. Gambler, Dark Mirror, You're a Wizard Barry!, Shapeshifting, Necromancer and Ken's Grasp keep their own starts.

## New class: Magistra
- After the Squire in the list, with her own picture. There are now 17 classes, and Jack of All Trades asks for all 17. Players who already earned it keep it.
- Only she can choose the 6 made decks. All 8 cards start with Consistency: Locked, Indestructible, and stronger after every round you win.
- *What follows from that:* new cards only ever go to your collection, and never into your deck. Nothing can ban, discard or exile her deck, and the Executioner cannot lock its cards from the start. Commanders and Boss Cards can still change.

## Bots in Casual lobbies
- **Casual Endless:** a new button in Casual. Everyone who presses it lands in the same open lobby. The first player in starts a 5 minute clock that everyone sees, and anyone can join until it hits 0. Then bots fill the empty places up to 10 and the match starts. A full lobby also waits for 0. Anyone who comes after that starts the next lobby.
- **Add Bot:** a button under the player list, only for the host of a custom Casual lobby. Up to 8 bots, on top of the player limit, so a lobby can hold 18. They are marked "Bot" in the lobby and can be removed. They play in all four formats and by the rules of the lobby.
- Bots use registered players' names, pictures and flairs by the same rules as before, and never the same name twice in a lobby. When not enough players are eligible, the rest get invented names.
- Each bot is Hard (55%), Excruciating (35%) or Impossible (10%), as before.
- *Choices made:* you play against a bot on your own device, so its moves have no delay. Two bots who meet don't play a battle: a result is drawn, and the better bot wins more often, so that battle can't be watched. Their battles against the computer aren't played either. A bot loses one on the way to a duel 20%, 8% or 2% of the time, by its difficulty, but its chests, coins and cards are real. Bots get ready soon after the last player is.
- Casual Endless is on Apprentice, with the same class and deck for everyone and a random extra perk.

## For the website's VIP
- The game now counts wins over a Final Boss as the Underdog on Apprentice, Master or Extreme. Players who already have such a win start at 1.
- The new VIP flair shows next to names.
- **The installed apps** now ask for the same goals as VIP: 20 hours of play time, 25 achievements, a win over a Final Boss as the Underdog on Apprentice or higher, and a review with any number of stars. Before: 24 hours, 200 discoveries and 4 stars. Doing them once opens the apps for good, and players who already unlocked them keep access. The server decides this.

## Medals (Competitive)
- Everyone starts at 0. Wins give medals and losses cost some, more against stronger players and in longer modes. A win always gives at least 5, and nobody goes below 0.
- Ranks: Novice from 0, Apprentice from 200, Master from 500, Extreme from 900 medals. The average of a match's players sets its difficulty.
- The server counts them, only when the players' results agree. Bots never play in Competitive, only in Casual, and the Library and the Create Account screen now say so. The same two players count at most 5 times a day.
- Leaving a Competitive match counts as a loss.

## Stats and 5 new achievements (55 in total)
- New Multiplayer tab in Stats: medals, rank, matches, wins, and results by mode.
- **Medalist:** win a Competitive match. Flair, picture, Podium Gold name, Medal Shower victory effect.
- **Flawless:** win a Standard match without losing a life. Flair, picture, Clear Crystal name, Glacier castle.
- **Finale Fury:** win a Boss Mode match without losing your castle before the Finale. Flair, picture, Inferno name, The Finale card back.
- **Last One Standing:** win an Endless match. Flair, picture, Battle Bronze name, Warband castle.
- **Grand Duelist:** reach the Extreme rank, 900 medals. Flair, picture, Crossed Blades name, Crossed Swords card back.
- All five need a Competitive match. The new cosmetics can't be bought.

## Choices I made
- "You gain from wins and loses" is read as: wins give medals, losses cost medals.
- Standard: whoever wins round 9 wins the match, unless they are still behind on lives.
- In Standard and Endless, losing to a computer opponent also costs a life, and you play that round again.
- The winner of a duel gets the boss chest. The loser gets a Satchel, and so does everyone after a draw or a round without an opponent.
- Every class is open in multiplayer. In Standard and Boss Mode you choose your own class and deck.
- Time before a duel: 12 minutes, 2 more before the first one. Boss Mode: 45 minutes before the Finale. Casual lobbies can change both.
- Boss Mode: one lost duel in the Finale knocks you out.
- Competitive Endless starts with 10 players, or with 2 or more after a minute when nobody new has joined for 20 seconds. Otherwise few people would ever get a match.

---

# Change log: v93, Version 1.26 (28 December 2026)

Made from v92 (Version 1.25). Old saves and runs keep working. Only the Mystic odds changed, no other rules or cards.

## Mystic items are twice as likely on Novice and Apprentice
- **Chests, after any round:** Regular 1 in 1,250 (was 1 in 2,500), Pristine 1 in 63 (was 1 in 125), Supernova 1 in 13 (was 1 in 25). The Squire's second Regular Chest has the doubled chance too.
- **Enhanced Grimoire Pack:** each grimoire has a 1% chance (was 0.5%) to be The One and Only, and the same for Artifact Galore.
- **Shop:** each artifact for sale has a 1% chance (was 0.5%) to be Flight School, once you have 3 artifacts.
- **Master and Extreme did not change,** and are still ahead after bosses: 3 and 6 times the old chance, and more with each prestige.
- The Library and the descriptions of Master and Extreme show the new chances. Runs in progress get them too.

## Wider screens on PC
- The game now uses the width of a PC window, from 1000 x 520 pixels and up. Phones, tablets held upright and small windows look exactly as before.
- **Before a battle:** the opponent is on the left and their deck, with bigger cards, on the right.
- **Shop:** your artifacts and the artifacts for sale are on the left, the cards, packs and Repair Bench on the right.
- **Deck and collection:** the Battle Deck stays in view on the left while you scroll your collection on the right.
- **Packs of 7:** all seven in one row, and bigger.
- **Library:** up to 15 cards in a row, with all section tabs on one line.
- **Class selection, Achievements and Tutorial:** three columns. **Settings and Stats:** up to three columns. **Prestige Shop:** the full width.
- **Multiplayer:** bigger buttons on the first screens. In a lobby, the code and players are on the left and the rules on the right. In the deck builder, your deck and the buttons stay on the left while you scroll the cards.
- *Choices: very wide windows stop growing at 1,720 pixels so lines stay readable. Log In, Register, chests and single rewards stay narrow in the middle. Battles already had their own PC layout and did not change.*

---

# Change log: v92, Version 1.25 (28 December 2026)

Made from v91 (Version 1.13). Old saves and runs keep working.

## Achievements
- New Achievements button on the main menu, next to the Library. The four big buttons are now two rows of two on phones, with a new trophy icon.
- The Achievements screen shows all 50, with your progress, the reward, the date you unlocked each one, and tabs for All, Unlocked and Locked.
- A banner at the top tells you when you earn one. It waits until a battle is over.
- *Existing players get credit for what their records already prove, the first time they open Version 1.25, with one banner for all of them. Three can't be proven by old records and have to be earned from now on: New Beginnings (Tutorial), Good Game (multiplayer) and Who's the Final Boss Now?*
- *Choices: guests can earn achievements too. Watch a Bot never counts. "A final boss" means any boss that the game calls Final Boss, also when one turns up in round 3 or 6. A win against a multiplayer bot counts for Good Game. Resetting your stats does not take achievements away.*

## Rewards
- 10 achievements give a flair, 10 a profile picture and 10 a new cosmetic. The other 20 give nothing besides the achievement.
- Flairs and profile pictures are chosen on mystix.games, and the game shows them next to your name and to your opponents.
- The 10 cosmetics are in the Prestige Shop and cannot be bought with points. They are only for show and change nothing in battle: 4 name colors, 3 victory effects, 2 card backs and 1 castle color. *Which achievement gives what is my choice and the website thread's.*

## The 50 achievements
Named by the owner: New Beginnings, Bossy, Knighted, Master Strategist, Abovedog, Who's the Final Boss Now?, Enlightened. The other 43 are my own suggestions.

1. **New Beginnings**: Complete the Tutorial.
2. **First Blood**: Win your first battle.
3. **Bossy**: Defeat your first boss.
4. **Retail Therapy**: Buy 10 things in the shop.
5. **Treasure Hunter**: Open 10 chests.
6. **A Touch of Magic**: Use your first grimoire.
7. **Rune Reader**: Use 10 runes.
8. **Beat the Clock**: Win a battle faster than its par time.
9. **Not a Scratch**: Win a battle without losing a tower.
10. **Natural Selection**: Own an Evolution.
11. **Good Game**: Win a Casual multiplayer match.
12. **Multiclass**: Win a battle with 5 different classes.
13. **Curious**: Unlock 100 entries in the Library.
14. **Finders Keepers**: Get 25 artifacts.
15. **Prestigious**: Reach Prestige 1.
16. **Knighted**: Beat a final boss as a Squire. *(profile picture)*
17. **Monster Slayer**: Beat 1,000 enemies. *(profile picture)*
18. **Deep Pockets**: Hold 250 coins at once.
19. **On a Roll**: Win 10 battles in a row. *(Victory Effect "Confetti")*
20. **Too Close**: Win with your King Tower below 5% health.
21. **Is That All?**: Beat a boss in less than a minute.
22. **Lightweight**: Win with an average Mana Cost of 2.2 or less. *(profile picture)*
23. **Heavyweight**: Win with an average Mana Cost of 5 or more. *(profile picture)*
24. **Stargazer**: Open a Supernova Chest. *(flair [Stargazer])*
25. **Centurion**: Win 100 battles. *(Name Color "Legion Steel")*
26. **Boss Hunter**: Beat 25 bosses. *(profile picture)*
27. **Hiring Spree**: Unlock 10 Commanders.
28. **Into the Void**: Exile 50 cards. *(flair [Voidwalker])*
29. **Demolition Crew**: Destroy 250 towers. *(Victory Effect "Fireworks")*
30. **Overpowered**: Make a card 100% stronger.
31. **Set Free**: Beat all 7 bosses. *(Castle Color "Spirit Light")*
32. **Heavy Hitter**: Deal 1,000,000 damage. *(Victory Effect "Rising Embers")*
33. **Dragon's Hoard**: Earn 10,000 coins. *(profile picture)*
34. **The House Loses**: Beat a final boss as a Gambler. *(profile picture)*
35. **Magnum Opus**: Beat a final boss as an Enchanter. *(profile picture)*
36. **Master's Degree**: Beat a final boss on Master. *(profile picture)*
37. **Myth Confirmed**: Find a Mystic bonus in a chest. *(Name Color "Mythic")*
38. **Unstoppable**: Win 25 battles in a row. *(flair [Unstoppable])*
39. **The Whole Story**: Beat all 7 bosses 3 times each. *(Name Color "Ghost Ink")*
40. **Scholar**: Unlock 300 entries in the Library. *(Card Back "Old Tome")*
41. **Dungeon Regular**: Win 500 battles. *(Name Color "Candlelight")*
42. **One-Wizard Army**: Beat 25,000 enemies. *(profile picture)*
43. **Boss of Bosses**: Beat 100 bosses. *(flair [Boss of Bosses])*
44. **Deep Diver**: Reach Prestige 5. *(Card Back "The Deep")*
45. **Extreme Measures**: Beat a final boss on Extreme. *(flair [Extreme])*
46. **Jack of All Trades**: Beat a final boss with every class. *(flair [Jack of All])*
47. **Master Strategist**: Reach Prestige 10 on Master or Extreme. *(flair [Master Strategist])*
48. **Abovedog**: Reach Prestige 5 on Extreme as an Underdog. *(flair [Abovedog])*
49. **Who's the Final Boss Now?**: Beat Ken the Great on Extreme without any of your towers taking damage. *(flair [Final Boss])*
50. **Enlightened**: Perfect your Library: unlock everything. *(flair [Enlightened])*

## Choosing a deck on a PC
- On a wide screen, all 6 starting decks now fit on the screen at once, three next to each other in two rows. They grow and shrink with the window.
- Clicking a card shows its details in a floating panel, away from the card. Clicking anywhere else on the decks closes it.
- *Choice: this starts at a window at least 1000 wide and 520 high. Smaller windows and phones keep the scrolling list.*

## Leaderboard flairs
- The top 3 players on the website's achievements leaderboard get an extra flair: [#1 🏆] in gold, [#2 🥈] in silver and [#3 🥉] in bronze. The game shows it before their other flairs, on the main menu and in multiplayer, so up to 3 flairs at once. The server decides who has them, and the game never stores them.
- With 2 or 3 flairs, the name box in battle is wider and the flairs are a little smaller.

## For the website
- The save now holds `ui.ach` (achievement id and unlock time in seconds). The list is in `reference/achievements.json`.

---

# Change log: v91, Version 1.13 (28 December 2026)

Made from v90 (Version 1.12). Old saves and runs keep working.

## Decks
- Every class that picks a starting deck now chooses from all 6 decks. The Gambler chooses from 6 random decks.
- Unchanged: You're a Wizard Barry!, Shapeshifting, Necromancer and Ken's Grasp (own cards), and Dark Mirror (2 decks). *Choice: Dark Mirror stays at 2.*

## Squire
- New ability: when a won round gives you a Regular Chest, a second Regular Chest opens after it. Never more than one extra per round. The second chest has its own rolls.
- New drawback: you discard 1 card of your choice at the very start of the run. It can come back later.
- *Choice: runs that already started as a Squire also get the second chests, without the discard.*

## New class: Enchanter
- Each time you enchant a card, another random card gets a random enchantment for free. Free enchantments never set off more.
- If you enchant nothing between two battles, 4 random cards from your deck or collection are exiled as the next battle begins.
- *Choices: free enchantments are never Cursed, Wild, Heroic or Mana Drain. Cards that arrive already enchanted don't count. Nothing is exiled before the first battle, and you always keep at least 4 cards.*

## New Rare artifact: The Depths
- Every 4th card you exile enchants another random card for free.

## Library
- "Reveal Everything in Library" is at the bottom of every Library page and asks "Are You Sure?" first. It only shows things: nothing is unlocked or saved, and leaving the Library hides it again.
- The Multiplayer section now explains Casual, bots and the opt-out. Competitive says Coming Soon.
- Starting Decks lists the 6 real decks.

## Casual multiplayer: bots
- If Random Opponent finds nobody, a bot joins at a random moment between 31 and 65 seconds.
- It appears under a registered player's name, picture and flair. The server picks that player: mostly from the 15% who have been away longest, sometimes from the 15% with the least playtime. Never you, someone with your name, someone online or seen in the last 2 hours, or someone who opted out.
- *Choices: admins and banned players are never used either. If nobody fits, the bot gets an invented name that no account has.*
- Difficulty: Hard 55%, Excruciating 35%, Impossible 10%. *Choice: only its judgement and speed change. It never gets stronger cards or more Mana.*
- 75% of its decks are well-known ones (22 decks from RoyaleAPI, Pocket Gamer and GAMES.GG), 25% are random.
- Bot matches run on your device only and change nothing on the other player's account.
- The Create Account screen has a notice about this, and says where to opt out (profile settings on mystix.games).

---

# Change log: v90, Version 1.12 (28 December 2026)

Internal build 90. Old saves still work, and the apps must update.

## Library
- Fixed: opening the Library from the main menu showed everything as unlocked, for every player. The menu button accidentally switched the full reveal on. Anything you have not obtained in a run is now gray, with ??? as its name and text.
- At every start the game checks the save. A list that the old permanent "Reveal All" button filled (v0.86 and earlier, including lists from the first versions, which v1.11 missed) goes back to what your records show. New finds are now recorded (`ui.got`), so they always stay.

## Profile pictures and flairs
- Your website profile picture is left of your name and your flairs are right of it, on the main menu and in multiplayer. Admins can show two. If a row is too narrow, the flairs go under the name.
- Every multiplayer opponent shows theirs too: in the lobby, in the match list and during the battle.
- They are looked up on the server each time you press Multiplayer, never taken from another player's game. A slow or failed lookup shows initials and never holds up a match.

# Change log: v89, Version 1.11 (28 December 2026)

Internal build 89. Old saves still work, and the apps must update.

- Libraries that were fully unlocked for good by "Reveal All in Library" (v0.86 and earlier) go back to gray and ??? once. What stays: cards, artifacts, runes, grimoires, relics, Commanders and bosses in your play records, and everything from the run in progress. Enchantments and evolutions had no records, so they are found again by playing. The old list is kept in the save (`ui.gray`), so it can be undone.
- Every other save keeps its Library exactly as it was. New saves start gray, as before.
- The temporary reveal button is now called "Reveal Everything". It is at the bottom of the Library's All tab and in search, and lasts until you leave the Library.

# Change log: v88, Version 1.1 (28 December 2026)

Internal build 88. Older builds are called v0.86, v0.87 and so on. Old saves still work. Released together with the website, and the apps must update before they can be played again. The v0.87 changes below are part of this release.

## Bosses
- Every boss round on the line of rounds has a white skull. Hover or tap it: "Boss Level", or "Final Boss" for round 9.
- Nothing shows which bosses are coming: Bosses This Set, the boss pictures in the shop, the shopkeeper's line with the boss's name, and the hint before a boss round are gone. The Executioner's locked card and Ken the Great's Goblins only show once you are in the boss round.
- Before a boss, Next Round in the shop is dark red with white text. It asks "Are you ready to fight the Boss?" or "Are you ready to fight the Final Boss?", with "Yes, bring it!" and "No, I need more time to prepare."
- After "Yes, bring it!" you cannot go back to the shop.
- New Rare artifact, Boss Reveal: "Round 3 and 6 bosses are now always visible." The skulls of rounds 3 and 6 become faces, with a small blue button for one hint. The line of rounds then also shows in the shop.
- From Prestige 1, rounds 3 and 6 each have a 15% chance of a boss that usually waits in round 9. Round 9 is always one of those, and no boss comes twice in a set.
- The Court of Shades brings back the bosses you beat in this set. If they were not round 3 or 6 bosses, or it comes early, it picks from the Bone Warden, the Mimic and the Executioner.

## Chests
- New Supernova Chest: a real 3D box in gold and galaxy glass, with a star for a lock.
- Rewards are always centered, also while they appear, with equal gaps.
- The summary comes after you open everything. It shows the cards you picked and which cards were buffed, weakened, banned or gone.

## Website
- On mystix.games you can play as your account, without logging in to the game, or as a guest. Each keeps its own progress.

## Accounts, apps and multiplayer
- Multiplayer needs an account. Guests see "You need to be logged in to play Multiplayer." with Dismiss, SIGN UP and LOGIN.
- Without internet, or with an outdated version, multiplayer shows its own error with one Dismiss button.
- Every update logs the phone and desktop apps out. Progress stays on the device and is saved online after the next login.

## Other
- The title screen says Version 1.1.

---

# Change log: v87 (28 December 2026)

Made from v86. Old saves still work. Released together with the website update. The apps must update before they can be played again.

## Library
- Reset Library is gone from Settings.
- Reveal Entire Library moved from Settings to the very bottom of the Library's All tab. You can also find it by searching for its name.
- It asks once instead of twice.
- The reveal is only something you see. It never unlocks, counts or saves anything, and it ends when you leave the Library or close the game. The Unlocked count at the top always shows your real number.

## Chests
- The Regular Chest and the Satchel are smaller, so the Pristine Chest stands out. The Pristine Chest is the same size as before.
- The Supernova Chest is about 45% bigger and no longer has crystals. Black holes open and close behind it.
- Fixed: the small chest pictures were missing in v86, for example in the Loot Pool and in the Tutorial's short version. Pictures listed after them could be missing too.

## Starter decks
- Goblin Barrel Bait has an Inferno Tower instead of a Tesla.

## For the website
- The game now remembers how often you beat the round 9 boss at each prestige (`ui.finals`). The Prestige flairs need it. Counting starts with this version. Multiplayer, the tutorial and Watch a Bot never count.

---

# Change log: v86 (28 December 2026)

Made from v85. Old saves still work. This is the multiplayer update (v1.1 on GitHub). The apps must update before they can be played again.

## Multiplayer
- New Multiplayer button on the main menu. It opens Casual and Competitive.
- Competitive shows Standard on top, with Boss Battle and Endless below. All three are gray and say Coming Soon. They do nothing yet.
- Casual has three ways to play: Random Opponent, Create a Lobby, and Join a Lobby with a 4 digit code. The person who creates a lobby gets the code, and everyone else types the same one.
- How a Casual match goes: build a deck from every card, open your packs, get your random artifact, then fight live.
- You can watch the other battles while you wait for your next one.

### Lobby rules the host can change
- Players 2 to 8, Lives 1 to 3, Battle Time 2 to 5 minutes.
- Decks: Build Your Own, Random, or Same for All.
- Champions per Deck, Evolved Cards, Grimoire Packs, Rune Packs, Random Artifacts, Commander (Any or Tower Princess), Boss Card (None or Random) and Mana Speed (1X to 3X).
- Three ready-made sets: Classic, Just Decks and Chaos.

## Choices Claude made while the owner was away (all easy to change)
- Random Opponent is always 1v1 with the Classic rules: 1 life, 3 minutes, 1 Champion per deck, 2 Enhanced Grimoire Packs, 2 Enhanced Rune Packs and 1 random artifact.
- Chaos: 3 Champions, 2 Evolved Cards, 3 packs of each kind, 3 artifacts, a Boss Card and 2X Mana. Just Decks: no packs and no artifact.
- With more than 2 players, everyone is paired up for 1v1 battles each round. The loser loses a life, and the last player standing wins. With an odd number, one player sits the round out and goes straight through.
- When time runs out, the player with more towers wins, then the one with the healthier castle. Otherwise it is a draw. Three draws in a row cost both players a life.
- Everyone has 5 minutes to get ready. After that the game finishes the deck for them.
- Leaving loses the match. So does losing the connection for about 25 seconds. If the host leaves, the next player takes over the lobby.
- No account is needed. Without one you are called Guest and a number.
- Multiplayer never changes your own run, stats or Library, and gives no rewards.
- A random Boss Card is the same one for every player.
- Runes, grimoires, enchantments and artifacts that only make sense in a solo run (coins, shops, rerolls) are left out. 36 artifacts can appear.
- Everyone needs the same version of the game to meet.

## Card colors
- The background now shows what a card is, in the colors of the heart emojis: light blue for troops, lime green for spells, yellow for buildings, white for Commanders. Shapeshifter fades from light blue to lime green to yellow.
- The diamond at the bottom shows the rarity. It is slightly bigger, and new on cards in the collection, on Commanders and on Boss Cards.
- Boss Cards keep their look and get a red heart diamond.
- Names on the new backgrounds are dark, so they are easy to read.
- A card you tap keeps its color and gets a white ring. It used to turn yellow, which now means building.
- Unchanged: the rarity glow around cards when you open a pack, the rarity buttons in the Library, purple Evolutions, and gray for cards you have not found or cannot buy yet.

## Starter decks
- New runs now start from six fixed decks, each with its own way to win: Giant Balloon, X-Bow Siege, Miner Poison, Goblin Barrel Bait, Hog Earthquake and Battle Ram. No champions, Mega Knight, Bandit or Electro Giant.
- You are offered two different ones to choose from (Squire gets three). Each deck shows its name. Rogue's smaller deck leaves out one card.
- Classes with their own special deck keep it.

## Card order
- Cards are now sorted by type everywhere: troops, then spells, then buildings. Within a type, the cheapest Mana comes first.
- New setting: Settings, Screen, Card Order. Choose Type, Rarity or Mana.
- The Library's Cards tab has a new "Type: Troops First" order and uses it by default. Boosts still start sorted by rarity.

## Chests
- The Regular, Pristine and Supernova Chests are redrawn as treasure chests seen from the front in slight 3D, with a curved lid that swings open. Their small icons match.
- Rewards now fly out and stand large in the middle of the chest.
- Bonuses (a bonus pack, a Commander or a Mystic) lie face down. Tap one to flip it.
- A summary then lists everything you won. It stays until you press Continue.
- Bonuses are now opened last.

---

# Change log: v85 (28 December 2026)

Made from v84. Old saves still work. The game on the website works as before, including playing as a guest.

## Phone and desktop apps
- The apps now open on the Log In page, and nobody can play in them without logging in.
- To play in an app, an account needs the same three goals as the Download page: 24 hours of play time, 200 Library discoveries and a review of 4 stars or higher.
- If a goal is missing, the player stays on the Log In page. A message lists what is missing with their own numbers, and links to www.mystix.games to play there.
- The goals are checked every time an app starts, and again after logging in. If a review drops below 4 stars, the app locks again.
- Without internet, only a player who was let in at the last check can play. The 3-day limit still applies.
- On the app's Create Account page, the button at the top says Back and leads to Log In.

## Mystix team

---

# Change log: v84 (28 December 2026)

Made from v83. Old saves still work, and people can keep playing as a guest.

## Accounts
- New Register and Log In buttons at the top of the main menu. Once logged in, your name and a Log Out button are there instead.
- Register asks for a username, email, password and confirmed password. A 6-digit code goes to the email and has to be entered once. Until then the game shows the code screen, with Resend Email (once a minute) and Abandon Account Creation.
- Usernames: 3 to 15 characters. Letters A to Z, numbers, Chinese, Japanese, Korean and one space, which counts as a character and cannot be first or last. Not only numbers, and not a reserved name such as Admin or Support. No two people can have the same one, and capital letters make no difference ("the owner" = "jessie").
- Passwords: at least 8 characters, with a small letter, a capital letter, a number and a symbol. Not your email, and not a famous one such as Password123!.
- One account per email address.
- Log in with email and password. Forgot Password sends a 6-digit code, then asks for a new password.
- Error messages under each box, and for wrong passwords, wrong or old codes, too many tries and no connection.

## Saves
- A logged-in player's save is copied to the account a few seconds after every change, and comes back on any device they log in on.
- A guest's progress moves into the account they create. Logging in to an account that already has progress asks before replacing a guest's progress.
- Log Out sends the newest progress first, then puts the device back to the very beginning. The account keeps its save. If the save cannot be sent, the game warns you before it logs out.
- If two devices both have new progress, the game asks which one to keep.
- The game still works without internet and catches up later.

## Main menu
- Tutorial and Watch a Bot moved from the top to the bottom row, next to Spectate and Settings.

## Prestige Shop
- New section, Name Colors: Parchment (free), Ruby 1, Jade 1, Azure 2, Violet 2, Frostbite 4, Gilded 5, Living Flame 8, Prismatic 10, Stardust 15. The last four move, unless Less Motion is on. They show on your name on the main menu.

---

# Change log: v83 (28 December 2026)

Made from v82. Old saves still work.

## Collection
- Cards are 25% shorter (138 to 104 pixels on a phone, 168 to 126 on a PC). Width, picture and text stay readable. This also applies when you look at your collection from inside a pack. The Commander and Boss Card at the top are shorter too, but a bit less than 25%.
- New Swap icon: two cards changing places. New Sell icon: a gold $ coin. Both buttons are slightly bigger and move a little when you point at or press them.
- Your Commanders is folded away by default. Tap it to open it. It shows how many you own, and folds up again when you leave the collection.
- Fixed: on glowing cards, the rarity was pushed to the left.

---

# Change log: v82 (28 December 2026)

Made from v81. Old saves still work. Not published to GitHub.

## Collection
- Tapping a card shows two buttons at the top right of its description: two opposite arrows to swap, and a green $ to sell.
- With a mouse, hovering shows "Swap Card" or "Sell: Goblins for 1 Coin" (the real card and price). On a touch screen the first tap shows that text and the second tap does it.
- After Swap, the description shrinks to one line, the cards you can swap with glow, and the screen scrolls to them. The X cancels.
- The old Sell button at the bottom of the description is gone. If Settings asks before selling, it still asks.
- Swap is hidden for cards that cannot move (Locked, Banned) or when there is nothing to swap with. As before, only cards outside your deck can be sold.
- Tapping one card and then another still swaps them, without the button.

## Balance
- Towers of normal opponents gain half as much damage per prestige as boss towers, instead of a third. On Apprentice that is 5% per prestige, with bosses at 10%.

---

# Change log: v81 (28 December 2026)

Made from v80. Old saves still work. Not published to GitHub.

## Towers
- **Yours:** every prestige adds 20% health and 10% damage to all your towers. Prestige 5 has twice the health, prestige 10 three times.
- **Bosses:** every prestige adds 15% health on Novice, 20% on Apprentice, 22% on Master and 25% on Extreme. This replaces the single +25% from prestige 2.
- **Normal opponents:** still 30%, 40% and 50% of a full castle for the first run, prestige 1 and prestige 2. After that they gain a third of what bosses gain, so on Apprentice they reach 70% at prestige 5 and 103% at prestige 10.
- Boss towers gain damage at half the rate they gain health. Towers of normal opponents gain a third of that.

## Boosts of bosses and opponents
- Before, final bosses were 2 to 3 times as strong as a well-built deck from prestige 1. Now they follow what a computer player's deck has at the same prestige. Averages on Apprentice, final boss: about 35% extra strength at prestige 1 (was 117%), 130% at prestige 5 (was 285%) and 260% at prestige 10 (was 516%). The computer player had 39%, 135% and 277%.
- Enchantments per boss card: about 1 at prestige 1 and 3 to 4 at prestige 10 (was up to 8.6).
- Novice starts at about two thirds of Apprentice and catches up slowly. Master and Extreme are higher.
- Bosses get 1 more rune each prestige, but a grimoire only every second and an artifact only every third prestige. This also stops their Mana from running up to 50% faster.
- Normal opponents now get the same kind of boosts, at a third of a boss's.
- Boss Marks: each prestige adds 1 mark instead of 2.

## Better cards for opponents
- Evolutions from prestige 1 (up to 5 cards), 1 to 3 legendaries from prestige 2, and a champion from prestige 3. On Master and Extreme they are one prestige ahead.
- Bosses with random decks roll more epics and legendaries from prestige 4 and again from prestige 6.

## Mystic items
- After a boss, a Mystic item is 3 times as likely on Master and 6 times on Extreme, plus a quarter more with each prestige, up to 50%. Example: a Pristine Chest on Extreme goes from 0.8% to 4.8%, and to 9.6% at prestige 4. Novice, Apprentice and normal wins are unchanged.

## Main menu
- Tutorial and Watch a Bot are small buttons at the top of the screen: left and right corner on a phone, top right on a PC.
- Library, Stats and Prestige Shop share one row. Spectate and Settings stay below. The dark box around the Prestige Shop icon is gone.

## Texts
- Library, How Bosses Work: new Might and Castle Health tables. Loot Pool and the difficulty descriptions mention the new rules.
- During a run, tower health and damage of Commanders include your prestige bonus. The tower screen says how big it is.

---

# Change log: v80 (28 December 2026)

Made from v79. Old saves still work. Not published to GitHub.

## Classes
- **You're a Wizard Barry!** starts with 4 cards. Wizard: Fireball or Void, Furnace, Fire Spirit. Ice Wizard: Freeze or Giant Snowball, Ice Golem, Ice Spirit. Electro Wizard: Zap or Lightning, Zappies, Electro Spirit. The spell is picked at random before you choose.
- **Dark Mirror** starts with 2 Dark Mirrors, 1 Mirror and 5 completely random cards. You choose from 2 decks. The Dark Pendant stays.
- Both descriptions are rewritten. Dark Mirror moved before Shapeshifting and Ken's Grasp, so the order now ends: Underdog, You're a Wizard Barry!, Dark Mirror, Shapeshifting, Ken's Grasp.

## Artifacts
- **Drill Whistle:** a Goblin runs out every time you defeat a goblin troop, instead of every 3 enemies. Each body counts: Goblins, Spear Goblins, Dart Goblin, Goblin Demolisher, Goblin Giant, Goblin Machine, Bush Goblins, Goblin Brawler, Goblinstein and his Monster.

## Decks
- Every deck is centered in rows of 4: choosing a deck, your deck, the opponent's deck, the pause screen, the collection and the end of a run.
- The Commander and your assigned Boss Card are part of the deck, at the top. Opponents show theirs too. Tap one to read about it.
- An evolved Commander has the same Evolved icon as a card. Locked and Indestructible artifacts and Commanders have the same icons as cards.
- Cards that start Locked, Indestructible or evolved already show it while you choose a deck.

## Shop
- Reroll is a bright orange button with dice and its price. The Collection button is now a blue "My Deck and Collection" button.

## Main menu
- New layout with separate phone and PC versions: Tutorial, Library, Stats and Prestige Shop, with Spectate, Watch a Bot and Settings below.
- Stats moved out of Settings. During a run you can still open it from the pause screen.
- How to Play is now part of Tutorial.
- New main menu music. It keeps playing in the Library, Stats, Settings and class choice. Browsers only allow sound after your first tap.
- **Spectate** hides the menu so you can watch the battle behind it. Tap anywhere to come back.
- **Watch a Bot** plays a full run by itself at 1x, 2x or 4x speed. Nothing it does is saved, and your own run, Library, stats, records and points stay exactly as they were.

## Tutorial
- After the practice fight you open a chest, pick a card, buy something, reroll, swap a card into your deck, and learn about Commanders, bosses and tower damage. Nothing from it is kept.
- Brand-new players are asked once if they want it when they start their first run. If they say no, they are told it is on the main menu.

## Fixed
- Tapping to skip a boss entrance while Boss Talk was set to Never could freeze the game.

## Choices made where the request did not say
- Only the wizard is Locked and Indestructible in Wizard Barry, not the other 3 cards. In Dark Mirror, only the 3 mirrors are.
- The 5 random Dark Mirror cards are all equally likely, with at most 1 champion.
- Goblin buildings and the Suspicious Bush itself do not count for Drill Whistle, but the goblins that come out of them do.
- The bot plays on Apprentice, with a random class you own.

# Change log: v79 (28 December 2026)

Made from v78. Old saves still work. Not published to GitHub.

## Chests
- **Mystic bonus (new).** A chest can hold a Mystic grimoire or artifact: 1 in 2,500 Regular, 1 in 125 Pristine, 1 in 25 Supernova. It replaces every other bonus in that chest. New kinds of Mystic items can be added later.
- **Free Commander.** 1 in 125 Regular, 1 in 25 Pristine, 1 in 6 Supernova. Before, only Supernova Chests had one, at 1 in 20.

## Gold Mine
- It collects its coins by itself: 1 every 30 seconds, or 2 when evolved. No more tapping.
- It pays 1 more coin when it is destroyed or wears out.

## Classes, simplest to most complicated
Squire, Merchant, Paladin, Warlock, Runesmith, Archivist, Packrat, Necromancer, Gambler, Rogue, Underdog, You're a Wizard Barry!, Shapeshifting, Ken's Grasp, Dark Mirror.

## Library
- Loot Pool: both chances are listed under Regular, Pristine and Supernova Chest. The Commander, Grimoire Packs and Shop Odds texts are updated too.
- The Gold Mine card and its evolution have new texts.

## Stats
- New **Commanders** tab, for all time and for this run: Commanders used, best win rate, hardest hitter, hired or bought, found in chests, tower damage, enemies beaten, towers lost, evolved battles, time, and a line for each Commander.
- New record: most damage by Commander towers. New count under Loot: Mystic bonuses found.

## Choices made where the request did not say
- A Supernova Chest keeps its usual packs and artifacts with a Mystic bonus. Only the free Commander is replaced.
- Satchels (a round that ran out of time) hold neither bonus.
- Flight School from a chest works just like buying it, so it exiles your other artifacts. You can sell it for 100 coins instead. It does not need 3 artifacts or a free slot.
- Loaded Dice doubles both chances. Winning fast does not change them.
- A Gold Mine still standing when you win still pays its last coin.
- The new Commander numbers start from this version. Battles and wins from before still count.

# Change log: v78 (28 December 2026)

Made from v77. Old saves still work. Multiplayer items are not started. Not published to GitHub.

## New classes
- **You're a Wizard Barry!** Choose Wizard, Ice Wizard or Electro Wizard: it is your only card, Locked and Indestructible. An evolved Wizard Commander holds your towers. Packs, chests and the shop only give spells. Spells cost 1 less Mana while 2 or more of your wizards are in play.
- **Shapeshifting.** Start with 4 Shapeshifters and no other cards. They are Locked and Indestructible, and evolved on Novice only. Each one changes separately.
- **Dark Mirror.** Start with 8 Dark Mirrors and Dark Pendant, all Locked and Indestructible. The cards are evolved on Novice only.

## Enchantments
- **Insurance** (new, permanent): 1 extra coin when the card is sold or discarded, 10 coins if it is exiled.
- **Afraid** (new, permanent): removes the card's other permanent enchantments and keeps new ones away.
- **Flying** is no longer permanent. It was called Wings in the Library.

## Runes and grimoires
- **Insure** (new rune): a random card gets Insurance and becomes Afraid.
- **Vigilance** (new grimoire): choose 1 or 2 of 4 cards. They become Afraid and gain 30%.
- **Basic White Girl** (changed): removes every enchantment from one card, permanent ones too, then sets your coins to 0. It uses your full text.
- **Artifact Galore** (new, Mystic): exiles all your cards, sets coins to -100, gives 4 blessed cards (5 enchantments each), and gives 10 artifact slots and 2 boss slots. It then leaves the run for good.
- Library: The One and Only and Artifact Galore are now last or first when sorted by rarity.

## Cards and artifacts
- **Shapeshifter** can become any champion or boss. It counts as a troop, spell and building, and shows under all three in the Library.
- **Dark Pendant** now reads "Boss Cards cost 5 Mana instead of 10" and works for Shapeshifter and Dark Mirror.
- **Flight School** (new, Mystic, 200 coins): When Bought, it exiles your other artifacts and fills your collection with random cards. Passive Ability: all your troops fly. It needs 3 artifacts to appear, can be bought with full slots, and stops you selling artifacts while it is in the shop.

## Choices made where the list did not say
- The Insure rune gives Afraid and Insurance together, so Insurance is the one exception to Afraid.
- Artifact Galore has the same 0.5% chance as The One and Only. Flight School has 0.5% for each artifact on the shelf.
- Indestructible cards survive Artifact Galore. Locked and Indestructible starting artifacts survive Flight School.
- With negative coins you can still take free things, and you earn no interest.
- Flight School lifts troops only, not spells or buildings. It sells for 100.
- Bosses from Shapeshifter cost 10 Mana, or 5 with Dark Pendant.
- In the Barry class, Shapeshifter counts as a spell, so it can turn up.
- Ken's Grasp cards keep Locked and Indestructible against Basic White Girl and Afraid.
- Flying now uses an enchantment space and can turn up at random like the others.
- In the Dark Mirror class all 8 deck places are Locked, so new cards go to the collection. You cannot play until your opponent does.
- A deck with only Shapeshifters or mirrors shows "?" as its average Mana.
