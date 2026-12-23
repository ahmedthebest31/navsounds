# Contributing to navSounds

Thank you for helping improve navSounds. This guide covers development setup, the sound pack format, and how to send changes.

## Development setup

1. Python 3.11 or newer. The tests stub NVDA out, so they run on Windows, Linux
   or macOS, with no screen reader and no display; CI runs them on Ubuntu.
2. Install uv (https://docs.astral.sh/uv/).
3. Sync project tooling:

```
uv sync
```

4. Common commands:

- Lint: `uv run ruff check navsounds tests`
- Format: `uv run ruff format navsounds tests`
- Tests: `uv run pytest tests`

Continuous Integration runs lint, format check, tests, and an add-on build on every push to main and on pull requests. Please keep all of them green; pull requests cannot be merged while required checks fail.

## Sound pack format

A pack is a folder of `.wav` files. Packs live under one of two kinds:

```
navsounds/globalPlugins/NavigationSounds/effects/navsounds/<pack>/    navigation sounds
navsounds/globalPlugins/NavigationSounds/effects/typingsound/<pack>/  typing sounds
```

The folder name is the pack's name: it is what the settings window lists and
what the add-on remembers. The folder can hold as many or as few sounds as you
like.

Navigation packs name each file after the NVDA role it plays for:

- Pattern: `<role>.wav`, all lowercase, with the underscores removed.
- `button.wav` is `controlTypes.Role.BUTTON`, `editabletext.wav` is
  `EDITABLETEXT`, `checkmenuitem.wav` is `CHECKMENUITEM`.
- States work the same way: `checked.wav`, `pressed.wav`, `expanded.wav`,
  `readonly.wav`, `invalidentry.wav`. A state beats a role, so a checked
  checkbox plays `checked.wav` if the pack has one.
- A role or state with no file simply stays silent, so a pack can cover only
  what it cares about. Heading levels are the same: `heading1.wav` through
  `heading6.wav` give each level its own sound.

Typing packs are free-form: any file name works, and the add-on picks one at
random for each key press. Existing packs use `key1.wav` through `key4.wav`,
`space.wav` and `enter.wav`.

All wav files are decoded and converted at load time to stereo, 16-bit,
48000 Hz PCM, so any standard wav works whatever its original rate or channel
count. Keep clips short, a few hundred milliseconds, for the best experience.

Ship packs without metadata. A recording tool writes an author, a title, the
encoder and a date into the file; the store's build strips those chunks out and
`tools/strip_wav_metadata.py check <folder>` tells you whether a pack still has
them.

## Sending changes

1. Open an issue first for large features or behavior changes.
2. Create a focused branch per change.
3. Run lint, format, and tests locally before pushing.
4. Write commit messages in English using Conventional Commits style.

## Reporting bugs

Please include:

1. NVDA version and Windows version.
2. Exact steps to reproduce.
3. Whether the problem disappears when the add-on is disabled.
