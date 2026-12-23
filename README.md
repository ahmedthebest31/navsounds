# Navigation Sounds

[![downloads: 63k](https://img.shields.io/github/downloads/ahmedthebest31/navsounds/total)](https://github.com/ahmedthebest31/navsounds/releases)
[![build: passing](https://github.com/ahmedthebest31/navsounds/actions/workflows/build_addon.yml/badge.svg)](https://github.com/ahmedthebest31/navsounds/actions/workflows/build_addon.yml)
[![License: GPL v2](https://img.shields.io/badge/License-GPL%20v2-blue.svg)](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html)
[![NVDA: 2019.3+](https://img.shields.io/badge/NVDA-2019.3%2B-brightgreen.svg)](https://www.nvaccess.org/download/)

NVDA add-on that plays sounds when you move between elements and when you type. Different roles and states get different sounds, and you can swap the whole sound set.

## Why navsounds?

A screen reader tells you what an element is by saying it. That is accurate, and it is slow: a dialog with twenty controls costs twenty sentences, and by the fifteenth you stop listening.

A sound says the same thing in a fraction of a second. A button sounds like a button, a heading like a heading, a checked box like a checked box, an edit field like an edit field. You learn the shape of a window by ear instead of by counting words, and the one thing that is different is the one thing that sounds different.

What it changes in practice:

- A list of forty items can be skimmed in seconds, because every item sounds like an item and the selected one sounds selected.
- You can tell a checkbox from a button without waiting for the word.
- Typing has a sound, so you hear a key register, and a different one when a field refuses it.
- Hovering the mouse plays the same sounds, so you are just as fast with it.
- The whole app gets faster to use, not just shorter to hear: you reach what you want in one sound instead of one sentence.

This add-on does not replace speech. NVDA says everything it always said; the sound arrives with it, so you can move quickly and still have the words when you need them.

The add-on is very customizable. Every group has its own switch: roles, states, mouse hover, and the typing sound. And because the sound already tells you the type and the state, you can turn off the spoken role and state in the settings, so the same thing does not reach you twice.

The sounds come from packs you can swap or make yourself.

## Features

- Play a sound for the role and state of the element you land on (buttons, links, headings, checkboxes, and so on).
- Play typing sounds while you type, with several keyboard sound packs.
- Toggle object sounds and typing sounds with NVDA+alt+n.
- Settings page under NVDA menu, Preferences, Settings, Navigation Sounds: pick a pack, set volume, toggle mouse hover and arrow-key sounds.
- Import your own sound packs from a .zip file.
- Browse and download community packs from the sound store.
- Runs on NVDA 2019.3 and newer on Windows.
- Translated into Arabic, French, German, Italian, Polish, Portuguese, Spanish, Ukrainian, Vietnamese and Simplified Chinese.

## Installation

### Direct Installation (NVDA Version 2023.2+)

For users on NVDA 2023.2 or newer:
- Navigate to the Add-on store.
- Search for "Navigation Sound Effects" and install.

### Manual Installation (For Older Versions)

1. Visit the [Releases](https://github.com/ahmedthebest31/navsounds/releases/) section and download the latest release.
2. Open the downloaded add-on file and confirm the installation with "OK".
3. NVDA will restart automatically. Enjoy the enhanced audio feedback with Navigation Sounds!


## On Linux

There is a port of this add-on for the Orca screen reader:
[navsounds-orca](https://github.com/ahmedthebest31/navsounds-orca). It is a
separate project with its own installer and its own settings window, and it
ships the same sound packs.

## Sound Store

**[Open the sound store](https://ahmedthebest31.github.io/navsounds/store/)**

The store is a simple page that lists downloadable sound packs. Every pack shows
its name, a description, who made it, an audio preview you can play right on the
page, and a download link. You can filter the list down to navigation sounds only,
typing sounds only, or show everything.

Packs come from two places:

- **Bundled with the add-on**: the sound effects that ship with Navigation Sounds.
- **Submitted by the community**: anyone can send a pack in, see below.

The archives on the store are built from the packs in this repository, with the
wav metadata stripped out, so a pack you download carries no author, encoder or
date tags.

### Installing a pack from the store

1. Install the add-on first, using the steps above.
2. Download the pack you want from the store. You get a single `.zip` file.
3. Open `NVDA menu > Preferences > Settings > Navigation Sounds`.
4. Press **import sound theme...**, pick the downloaded `.zip`, and confirm the
   kind of pack you are importing.
5. Choose the new pack in the **select sound** or **select typing sound** list,
   then save.

### Your own packs survive add-on updates

Imported packs are installed into your own NVDA configuration directory, inside
`navsounds_themes`. The add-on never modifies or deletes that folder, and never
overwrites a pack that already ships with the add-on. Updating Navigation Sounds
therefore leaves your imported packs untouched, and they stay selected. If you
later install a newer version of a pack you imported yourself, it is added
alongside the older copy rather than replacing it, so you can always go back.

The only thing an update can change is the list of packs that come with the
add-on itself. If a bundled pack is ever renamed or removed in a future version,
an imported copy of the same name under a different folder name keeps working.

### Submitting a pack

Packs are contributed through GitHub issues, so sending one needs a GitHub
account and nothing else; downloading a pack needs no account at all.

1. Open
   [a new sound pack issue](https://github.com/ahmedthebest31/navsounds/issues/new?template=sound_theme_submission.yml).
2. Fill in the pack name, a short description, and which kind it is.
3. Drag your `.zip` file into the archive field, and optionally a single sound
   file to use as the store preview.
4. Confirm you tested the pack on your own machine, and give your NVDA version
   and add-on version.
5. Tick that you have the right to share the sound files.

If you want the store to show a name other than your GitHub account name, fill in
the credit field with the name you want printed on the pack card.

Once the pack is reviewed and tested it is added to the store, and you are
credited on its card.


## Development

The add-on is plain Python and the tests do not need NVDA, a display or an audio
device.

- Python 3.11 or newer, and [uv](https://docs.astral.sh/uv/).
- `uv sync` installs the tooling.
- `uv run pytest tests` runs the suite.
- `uv run ruff check navsounds tests` and `uv run ruff format navsounds tests`
  keep it clean.

Continuous integration runs the lint, the format check, the tests and an add-on
build on every push and pull request, and a tag starting with `v` publishes the
built add-on as a release. [CONTRIBUTING.md](./CONTRIBUTING.md) covers the setup,
the sound pack format and how to send a change.

## Contributing

Contributions are welcome! Whether you've found a bug, have an improvement idea, or want to contribute in any other way, check out our [Contributing Guide](./CONTRIBUTING.md) for details on how to get started.

## License

This project is licensed under the [GNU General Public License, version 2](LICENSE) (GPL-2.0), not under any later version.