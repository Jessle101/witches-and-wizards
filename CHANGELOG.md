# Change log: v105, Version 1.36 (30 December 2026)

Added to Version 1.36. The rules are in `presence.sql` of the website.

- **Status circles** on profile pictures: online, idle (an active session, nothing touched for an hour) and invisible (no active session). Your Profile > Online Status: always appear invisible.
- **One game log-in and one website log-in** for each account. `mx_sit` is called every 30 seconds, a new log-in takes the place, and `ww_save` refuses the older one.
- **Friends** sort by online first unless the player picked another order.
- **Google, Discord and GitHub** log-in on the web, once they are on in Supabase (`oauth.sql` of the website). Not in the apps.
- **Public profiles** open when a name is pressed, with a line about being online (`mx_line`). A log-in nobody touched for a day ends.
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
