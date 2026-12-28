> [!IMPORTANT]
> ## Branch `v1.30`: work in progress, not released
> The live game is still Version 1.26 on `main`. **Never push or merge to `main` without the owners' yes:** it goes live at once, and every installed app updates.
>
> **This branch** is Version 1.30 (internal build 94), made from Version 1.26 (build 93). It has the whole source. What is new is at the top of [CHANGELOG.md](CHANGELOG.md).
>
> ### Adding your own Version 1.30 work (for developers and their Claude)
> 1. Make your own branch from `v1.30`, for example `v1.30-yourname`. Don't push to `v1.30` itself.
> 2. Open a pull request **into `v1.30`**, not into `main`. List every change in it.
> 3. If your work was made from another build, say which one. Don't upload a whole `index.html` over this one: bring over only your changes, or the work here is lost. Nearly all code is in that one file, with very long lines, so keep changes small and pull often.
>
> ### Never break these
> - The save key `witches-and-wizards-2`, any existing ID, and the meaning of a saved field. Players would lose progress. The save version `run.v` stays 11.
> - Names in the code can mislead: `executioner` is the boss, the card Executioner is `axeman`. Look them up in [reference/IDS.md](reference/IDS.md).
> - Inside a battle, chance comes only from `rand` and `shuf`, and maths from `hyp`, `sn`, `cs` and `at2`. Otherwise two players see different battles.
> - Keep it smooth on an iPhone.
> - Never commit signing keys, passwords, secret keys or `test.html`. This repository is public.
>
> ### Start here
> Read only the sections of [HANDOFF.md](HANDOFF.md) that you need: 2 (how it is built), 4 (saving), 5 (rules), 7 (testing), 9b (multiplayer). Search `index.html` instead of opening it whole. After a change run `python3 tools/check_syntax.py` and `bash tests/run_all.sh` (needs only Node). The browser tests need `python3 tools/make_test.py` first, plus Playwright and Chrome at `/usr/bin/google-chrome`. After changing `index.html`, run `python3 tools/make_site.py` and copy `index.html` and `app.json` from `site/` to the root: the apps check that the two match.
>
> Remove this note before anything goes to `main`.

<p align="center"><img src="icon-512.png" width="140" alt="Witches and Wizards logo"></p>

# Witches and Wizards

A single-player fantasy card battler and roguelike. Drag witches, wizards, beasts and spells onto a two-lane dungeon arena, knock down the enemy towers, and build your deck between fights with packs, runes, grimoires and artifacts. Rounds come in sets of nine, with a boss at rounds 3, 6 and 9.

### [▶ Play free in your browser](https://jessle101.github.io/witches-and-wizards/)

No account is needed on the website. With a free account, your progress is saved online and follows you to every device.

![The main menu](apps/screenshot.jpg)

## Download the apps

**[Get the newest version](https://github.com/Jessle101/witches-and-wizards/releases/latest)** for Android, iPhone and iPad, Windows, Mac or Linux. The release page explains how to install each one.

To play in an app, log in with an account that has:
- 20 hours of play time
- 25 achievements
- a win over a Final Boss as the Underdog, on Apprentice or higher
- a review, with any number of stars

Until then, play on the website. The apps update the game by themselves and need the internet at least once every 3 days.

## On iPhone without the app

Open the game in Safari, tap Share, then Add to Home Screen.

## For developers

- `index.html` is the whole game: code, art, music and text.
- `apps/` holds the phone and desktop apps, and `app.json` tells them about updates. Change `index.html` and `app.json` together.
- GitHub builds the apps with the "Apps" workflow, and an owner releases them with the "Release" workflow.

## License

[GPL-3.0](LICENSE)
