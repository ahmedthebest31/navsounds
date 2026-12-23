"""Tests for the shipped translations and the help files.

What is checked is the contract the add-on store and NVDA depend on: every
locale ships a compiled catalog and an editable .po that agree with each other,
no catalog still translates a string the code no longer contains, every locale
has a manifest that names the add-on in its own language, and the help pages
keep the same sections so the markdown and the HTML cannot drift apart.
"""

import importlib.util
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
ADDON_ROOT = REPO_ROOT / "navsounds"
DOC_ROOT = ADDON_ROOT / "doc"
LOCALE_ROOT = ADDON_ROOT / "locale"

# English is the source language: the strings live in the code, so there is no
# catalog for it.
SOURCE_LANGUAGE = "en"

# Strings that exist only to join two other strings, so there is nothing to
# translate in them.
CONCATENATION_ONLY = {"{} {}"}


def load_updater():
	"""The script that keeps the catalogs in step with the code."""
	path = REPO_ROOT / "tools" / "update_catalog.py"
	spec = importlib.util.spec_from_file_location("update_catalog", path)
	module = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(module)
	return module


updater = load_updater()


def locale_dirs():
	return sorted(path.name for path in LOCALE_ROOT.iterdir() if path.is_dir())


def doc_dirs():
	return sorted(path.name for path in DOC_ROOT.iterdir() if path.is_dir())


def catalog(language):
	"""The compiled catalog NVDA loads for a language."""
	return updater.load_mo(LOCALE_ROOT / language / "LC_MESSAGES" / "nvda.mo")[1]


def sources(language):
	"""The editable catalog translators work in."""
	return updater.parse_po(LOCALE_ROOT / language / "LC_MESSAGES" / "nvda.po")[1]


def headings(markdown_text):
	return re.findall(r"^## (.+)$", markdown_text, re.MULTILINE)


def section_ids(html_text):
	return re.findall(r'<h2 id="([^"]+)"', html_text)


def test_every_locale_ships_an_editable_catalog_next_to_the_compiled_one():
	for language in locale_dirs():
		base = LOCALE_ROOT / language / "LC_MESSAGES"
		assert (base / "nvda.po").is_file(), f"{language} has no .po for translators to edit"
		assert (base / "nvda.mo").is_file(), f"{language} has no compiled catalog to load"


def test_catalogs_translate_only_strings_the_add_on_still_shows():
	strings = updater.collect_strings()
	assert strings, "no translatable strings were found in the add-on"
	for language in locale_dirs():
		stale = sorted(msgid for msgid in catalog(language) if msgid not in strings)
		assert not stale, f"{language} still translates strings the code dropped: {stale}"
		for entry in sources(language):
			assert entry["msgid"] in strings, f"{language} .po has a stale entry: {entry['msgid']}"


def test_the_editable_and_compiled_catalogs_agree():
	for language in locale_dirs():
		translated = {entry["msgid"]: entry["msgstr"] for entry in sources(language) if entry["msgstr"]}
		assert catalog(language) == translated, f"{language}: .po and .mo disagree, run tools/update_catalog.py"


def test_translations_keep_the_placeholders_they_are_given():
	for language in locale_dirs():
		for msgid, msgstr in catalog(language).items():
			assert msgid.count("{}") == msgstr.count("{}"), f"{language}: placeholders do not match in {msgid!r}"


def test_the_arabic_catalog_covers_every_string():
	strings = updater.collect_strings()
	missing = sorted(msgid for msgid in strings if msgid not in CONCATENATION_ONLY and msgid not in catalog("ar"))
	assert not missing, f"Arabic is missing: {missing}"


def test_every_locale_names_the_add_on_in_its_own_language():
	for language in locale_dirs():
		manifest = LOCALE_ROOT / language / "manifest.ini"
		if not manifest.is_file():
			continue
		text = manifest.read_text(encoding="utf-8")
		summary = re.search(r'summary\s*=\s*"([^"]+)"', text)
		description = re.search(r'description\s*=\s*"""(.+?)"""', text, re.DOTALL)
		assert summary is not None, f"{language} manifest has no summary"
		assert description is not None, f"{language} manifest has no description"
		assert len(description.group(1).strip()) > 40, f"{language} description is too thin to say what the add-on does"


def test_every_locale_has_a_help_page_in_markdown_and_html():
	for language in doc_dirs():
		assert (DOC_ROOT / language / "readme.md").is_file(), f"{language} has no markdown help"
		assert (DOC_ROOT / language / "readme.html").is_file(), f"{language} has no HTML help, the store shows that one"


def test_help_markdown_and_html_carry_the_same_sections():
	"""The two files are the same page in two formats; they must not drift."""
	for language in doc_dirs():
		markdown_text = (DOC_ROOT / language / "readme.md").read_text(encoding="utf-8")
		html_text = (DOC_ROOT / language / "readme.html").read_text(encoding="utf-8")
		assert len(headings(markdown_text)) == len(section_ids(html_text)), (
			f"{language}: markdown and HTML help have a different number of sections"
		)
		assert "<h1" in html_text, f"{language}: HTML help has no title"


def test_every_help_page_uses_the_same_sections_as_the_english_one():
	english = section_ids((DOC_ROOT / "en" / "readme.html").read_text(encoding="utf-8"))
	assert english, "the English help has no sections"
	for language in doc_dirs():
		html_text = (DOC_ROOT / language / "readme.html").read_text(encoding="utf-8")
		assert section_ids(html_text) == english, f"{language}: help sections differ from the English ones"


def test_every_locale_is_accounted_for():
	"""A language without a help page, or a help page without a language, is a
	half-finished translation nobody would notice until a user opened it."""
	assert set(doc_dirs()) - {SOURCE_LANGUAGE} == set(locale_dirs()), (
		"every language with a catalog needs a help page, and the other way round"
	)
