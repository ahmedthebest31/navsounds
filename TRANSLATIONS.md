# Translations

The add-on ships ten languages. This file records what state each one is in, so
nobody has to guess how much of the interface a language really covers.

## How the strings work

English lives in the code, in `_()` calls under `navsounds/globalPlugins/`. The
other languages live in `navsounds/locale/<language>/LC_MESSAGES/`:

- `nvda.po` is what a translator edits.
- `nvda.mo` is what NVDA reads. The build ships this one.

After changing or adding a string in the code, run:

	python tools/update_catalog.py

It rewrites `locale/messages.pot`, drops entries whose string no longer exists,
refreshes the source references in every `.po`, and recompiles every `.mo`. It
needs nothing installed beyond Python, so it also works on the build machines.
Then translate the new entries in the `.po` files and run it again.

`navsounds/doc/<language>/readme.md` is the help page source and
`readme.html` is what the Add-on Store shows. Both are checked into the
repository, and every language uses the same seven sections in the same order.

## Where each language stands

Interface strings: 56 of the 57 strings in the code need a translation. The
57th is a fragment that only joins two other strings.

| Language | Interface strings | Help page | Written by |
| --- | --- | --- | --- |
| Arabic (`ar`) | complete | current | a speaker of the language |
| German (`de`) | 7 of 56 | current | machine-written, needs review |
| Spanish (`es`) | complete | current | machine-written, needs review |
| French (`fr`) | 12 of 56 | current | machine-written, needs review |
| Italian (`it`) | 7 of 56 | current (new page) | machine-written, needs review |
| Polish (`pl`) | 7 of 56 | current | machine-written, needs review |
| Brazilian Portuguese (`pt_BR`) | 12 of 56 | current | machine-written, needs review |
| Ukrainian (`uk`) | complete | current | machine-written, needs review |
| Vietnamese (`vi`) | complete | current | machine-written, needs review |
| Simplified Chinese (`zh_CN`) | 17 of 56 | current | machine-written, needs review |

"Complete" means every string has a translation. It does not mean a native
speaker has read it lately: only Arabic was written by someone who can stand
behind the wording.

## The nine pages that need a native review

Nine help pages were written without a native speaker at hand, to replace text
that described an add-on two releases old or, in Italian, no page at all. They
say only what the add-on does today and they carry no release notes, so they
should not go stale. What they need is a reader who can say "we do not say it
like that". In order of what to look at first:

- **`vi`**: the menu path. It says Tùy chọn, Cài đặt, Cử chỉ nhập for
  Preferences, Settings and Input gestures, and "tiện ích bổ sung" for add-on.
  Every one of those is a guess at NVDA's Vietnamese menu names.
- **`uk`**: the same for Параметри, Жести введення, Налаштування, and whether
  the wording drifts towards Russian.
- **`zh_CN`**: 首选项 for Preferences and 设置 for Settings, and whether a
  sound pack is better called 声音包 or 声音主题. The page uses 声音包.
- **`de`**: NVDA calls both the menu and the dialog Einstellungen, so the page
  spells out the path twice. Worth checking that it does not read as a mistake.
- **`pl`**, **`pt_BR`**, **`es`**, **`fr`**, **`it`**: mostly the term for a
  sound pack, which the older catalogs translated as "tema" or "thème". The
  pages use "zestaw", "pacote", "paquete", "pack" and "pacchetto".

## Interface strings

The German, French, Italian, Polish, Portuguese and Chinese catalogs were
inherited with the add-on and still translated strings that no longer exist
("open sounds folder", "say roles"). Those entries were removed and the missing
ones fall back to English rather than showing a wrong translation. Translating
them is the second job for a native speaker, after the help page.

## Adding a language

1. Copy `navsounds/locale/messages.pot` to
   `navsounds/locale/<language>/LC_MESSAGES/nvda.po` and translate it.
2. Run `python tools/update_catalog.py` to compile the `.mo`.
3. Add `doc/<language>/readme.md` and `readme.html`, then
   `locale/<language>/manifest.ini`.
4. The tests in `tests/test_localization.py` fail until the new language has a
   help page with the same seven sections, so nothing ships half-finished by
   accident.
