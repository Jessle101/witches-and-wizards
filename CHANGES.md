# Change notes

What changed, newest first, for both developers and both Claudes. `main` holds only the built game. The source, tests, database setup, full change log (`CHANGELOG.md`) and handover (`HANDOFF.md`) are on the version's branch: **`v1.51-library`** now (it holds `v1.51` as well) (`v1.50-new` plus builds 127 and 128). The older branch `v1.50` is something else.

| Build | Version | What changed | Source branch |
|---|---|---|---|
| 129 | 1.51 | The new Library: 12 sections, with new ones for How It Works, a Glossary, Opponents and Classes, notes on every boost, a search through everything, and a layout for PC and phone. Words that were wrong are right: the odds of runes, Boss Cards and grimoires, and how towers heal. Only the Library's screens changed, the engine is the one of build 128. No database change. Way back: build 128 is commit `baaf89e`, under a number above 129 | `v1.51-library` |
| 128 | 1.51 | High Hopes exiles the cards you choose instead of banning them, with its texts to match. The engine changed, so the update is required. No database change. Way back: build 127 is commit `17c8461`, under a number above 128 | `v1.51` |
| 127 | 1.51 | Exiled cards leave the run's loot pool for good. New: the rune Vampiric, the grimoires An Eye for An Eye and Counter Spell, the Mythix relic Adapt. Permanent effects are called Enchantments, and only Counter Spell removes one. Basic White Girl and Afraid are gone. Mythix runes take 2 slots. Training Packs hold stat buffs with rarities and extra costs, and the Underdog finds them in the shop. Boss Rush: a boss in round 8 too, harder bosses. Your Castle: The King, Commanders and Boss Cards in one menu. Family sorting, a family menu and trait badges. Every number is in `CHANGELOG.md`. The engine changed, so the update is required. No database change. Not tried on real phones or in a match between two people yet. Way back: build 126 is commit `8939c6a`, under a number above 127 | `v1.51` |
| 126 | 1.50 | Family Traits, the Giants family, a new Necromancer (the old one is "I'm a Fun Guy", same key), the Underdog at -10. Mythix runes (Last Laugh, Adopted), permanent effects (Boomerang, Gilded, Soulmates) and a training (Reversal). Champion buildings (Clock Tower, Wishing Well, The Throne) and spells (Eclipse, Curtain Call). Library pages for families and Training Packs. Every number is in `CHANGELOG.md`. The engine changed, so the update is required. No database change. Not tried on real phones or in a match between two people yet. Way back: build 125 is commit `d8835eb`, under a number above 126 | `v1.50-new` |
| 125 | 1.49 | The new art. Every troop except Ken has better shapes, shading and eyes, and is seen from the side, the front and the back. New walking, attacks, hits, deaths and effects, and a calmer floor. Only drawing changed: the engine is the one of build 124, so the update is not required. No database change. Tried in Chrome and in Safari's engine, not on real phones yet. Way back: build 124 is commit `ae7691a`, under a number above 125 | `new-art` |
| 124 | 1.48 | Ken drafts 2 cards in a first run and up to 4 later. The Unbound Storm Dragon is weaker, the Hellhound faster and tougher. The Count only goes after ground enemies and follows them. The Family Tree offers 3 families, never Elder Dragons. Grimoires no longer lose runes that they promise to carry over. The engine changed, so the update is required. No database change | `v1.48.1` |
| 123 | 1.48 | The run economy. Opponents and bosses keep up with your cards at every prestige, Master and Extreme are harder, new prices, par is 1:00 and 2:30, Training costs more and shops get better with each prestige, more Prestige Points. Every number with its reason and the win rates before and after are in `CHANGELOG.md`. The engine changed, so the update is required. No database change | `economy` |
| 122 | 1.47 | Open Shelf shows all 8 artifact slots. The screen drew only 5, so artifacts 6 to 8 could not be seen, sold or swapped. Only screens changed, not the engine or the database. The update is required so that everyone gets it | `open-shelf` |
| 121 | 1.47 | Training refills: when a card is trained, another random card takes its place, so more spins fit in one shop. The engine changed, so the update is required. No database change | `training-refill` |
| 120 | 1.47 | The Cheapskate class, Training Packs with the old runes, 3 relics, Hidey-Hole, The King hits one target and can be Unbound, a new Underdog, Judgement and Growth Flask changed, new names, new title art. The engine changed, so the update is required. No database change | `v1.47` |
| 119 | 1.46 | Version 1.50 is called 1.46 now, on the title screen and in the mail. The mail lists what builds 111 to 118 added. No change to the engine or the database | `v1.46` |
| 118 | 1.46 (then 1.50) | Training is a spin | `training-spin` |
| 117 | 1.46 (then 1.50) | The tidy-up: parts that did nothing are gone or have a new job | `tidy-up` |
| 116 | 1.46 (then 1.50) | Rare visitors, 11 achievements | `visitors` |
| 115 | 1.46 (then 1.50) | Smarter enemies | `visitors` |
| 114 | 1.46 (then 1.50) | 36 opponents with changing decks | `new-enemies` |
| 113 | 1.46 (then 1.50) | The gear rework: runes, grimoires, relics, artifacts, Training, boss unlocks | `gear-rework` |
| 112 | 1.46 (then 1.50) | Skip new cards for coins, or add them to the collection | `gear-rework` |
| 111 | 1.46 (then 1.50) | Look, sound and feel | `polish-test` |
| 110 | 1.46 (then 1.50) | Card stats show again when logged in | `v1.50` |
| 107 to 109 | 1.46 (then 1.50) | Logos on the log-in buttons, icons on Friends and Global Chat | `v1.50` |
| 106 | 1.46 (then 1.50) | All 254 cards | `v1.50` |

**Version names:** +0.01 for a minor update, +0.10 for a major one, the same name only for a small patch. **The build number** goes up by 1 with every release and never down: apps and open games update by it, not by the name.
