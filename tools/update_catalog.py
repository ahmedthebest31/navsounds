"""Keep the translation catalogs in step with the code.

The add-on ships compiled .mo catalogs, and the build machines have no gettext
tooling, so this script does the four jobs a translator's toolchain would do:

* collect every string the add-on shows and write `locale/messages.pot`
* drop entries whose string no longer exists in the code
* rewrite the .po files with fresh source references
* compile every .po into the .mo that NVDA actually loads

Run it from the repository root after changing a user-facing string:

	python tools/update_catalog.py

Then translate the new entries in the .po files and run it again.
"""

from __future__ import annotations

import ast
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ADDON = ROOT / "navsounds"
PLUGINS = ADDON / "globalPlugins"
LOCALE = ADDON / "locale"
TEMPLATE = LOCALE / "messages.pot"
WRAP = 79
TRANSLATION_CALLS = {"_", "ngettext", "pgettext"}


def collect_strings() -> dict[str, list[str]]:
	"""Return every translatable string mapped to where it is used."""
	found: dict[str, list[str]] = {}
	for path in sorted(PLUGINS.rglob("*.py")):
		tree = ast.parse(path.read_text(encoding="utf-8"))
		for node in ast.walk(tree):
			if not isinstance(node, ast.Call):
				continue
			if not isinstance(node.func, ast.Name) or node.func.id not in TRANSLATION_CALLS:
				continue
			for argument in node.args[:1]:
				if isinstance(argument, ast.Constant) and isinstance(argument.value, str):
					reference = f"{path.relative_to(ROOT).as_posix()}:{node.lineno}"
					references = found.setdefault(argument.value, [])
					if reference not in references:
						references.append(reference)
	return found


def _unescape(text: str) -> str:
	out = []
	index = 0
	while index < len(text):
		char = text[index]
		if char == "\\" and index + 1 < len(text):
			following = text[index + 1]
			out.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\", "r": "\r"}.get(following, "\\" + following))
			index += 2
			continue
		out.append(char)
		index += 1
	return "".join(out)


def _escape(text: str) -> str:
	return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t")


def _join_quoted(lines: list[str]) -> str:
	parts = []
	for line in lines:
		stripped = line.strip()
		if stripped.startswith('"') and stripped.endswith('"'):
			parts.append(_unescape(stripped[1:-1]))
	return "".join(parts)


def parse_po(path: Path) -> tuple[dict, list[dict]]:
	header = None
	entries = []
	for block in path.read_text(encoding="utf-8").split("\n\n"):
		if not block.strip():
			continue
		comments: list[str] = []
		msgid_lines: list[str] = []
		msgstr_lines: list[str] = []
		target = None
		for line in block.split("\n"):
			if line.startswith("#"):
				comments.append(line)
			elif line.startswith("msgid "):
				target = "msgid"
				msgid_lines = [line[6:]]
			elif line.startswith("msgstr "):
				target = "msgstr"
				msgstr_lines = [line[7:]]
			elif line.startswith('"'):
				if target == "msgid":
					msgid_lines.append(line)
				elif target == "msgstr":
					msgstr_lines.append(line)
		entry = {"comments": comments, "msgid": _join_quoted(msgid_lines), "msgstr": _join_quoted(msgstr_lines)}
		if entry["msgid"] == "" and header is None:
			header = entry
		else:
			entries.append(entry)
	return header or {"comments": [], "msgstr": ""}, entries


def _emit(keyword: str, text: str) -> list[str]:
	escaped = _escape(text)
	single = f'{keyword} "{escaped}"'
	if len(single) <= WRAP:
		return [single]
	lines: list[str] = []
	current = ""
	for word in text.split(" "):
		candidate = word if not current else f"{current} {word}"
		if len(_escape(candidate)) + 2 > WRAP and current:
			lines.append(current)
			current = word
		else:
			current = candidate
	if current:
		lines.append(current)
	out = [f'{keyword} ""']
	for index, line in enumerate(lines):
		suffix = " " if index < len(lines) - 1 else ""
		out.append(f'"{_escape(line + suffix)}"')
	return out


def write_po(path: Path, header: dict, entries: list[dict]) -> None:
	chunks = []
	header_lines = list(header["comments"]) + ['msgid ""', 'msgstr ""']
	for line in header["msgstr"].split("\n"):
		if line:
			header_lines.append(f'"{_escape(line)}\\n"')
	chunks.append("\n".join(header_lines))
	for entry in entries:
		lines = list(entry["comments"])
		lines.extend(_emit("msgid", entry["msgid"]))
		lines.extend(_emit("msgstr", entry["msgstr"]))
		chunks.append("\n".join(lines))
	path.write_text("\n\n".join(chunks) + "\n", encoding="utf-8", newline="\n")


def load_mo(path: Path) -> tuple[str, dict[str, str]]:
	data = path.read_bytes()
	magic, _version, count, ids_offset, strs_offset = struct.unpack("<5I", data[:20])
	if magic != 0x950412DE:
		raise ValueError(f"{path} is not a GNU .mo file")
	catalog: dict[str, str] = {}
	for index in range(count):
		id_length, id_start = struct.unpack("<2I", data[ids_offset + index * 8 : ids_offset + index * 8 + 8])
		str_length, str_start = struct.unpack("<2I", data[strs_offset + index * 8 : strs_offset + index * 8 + 8])
		key = data[id_start : id_start + id_length].decode("utf-8")
		catalog[key] = data[str_start : str_start + str_length].decode("utf-8")
	metadata = catalog.pop("", "")
	return metadata, catalog


def write_mo(path: Path, metadata: str, catalog: dict[str, str]) -> None:
	items = sorted(catalog.items())
	keys = [""] + [key for key, _ in items]
	values = [metadata] + [value for _, value in items]
	count = len(keys)
	ids_offset = 28
	strs_offset = ids_offset + count * 8
	data_start = strs_offset + count * 8
	ids_table = b""
	strs_table = b""
	blob = b""
	for text in keys:
		encoded = text.encode("utf-8")
		ids_table += struct.pack("<2I", len(encoded), data_start + len(blob))
		blob += encoded + b"\x00"
	for text in values:
		encoded = text.encode("utf-8")
		strs_table += struct.pack("<2I", len(encoded), data_start + len(blob))
		blob += encoded + b"\x00"
	header = struct.pack("<7I", 0x950412DE, 0, count, ids_offset, strs_offset, 0, data_start)
	path.write_bytes(header + ids_table + strs_table + blob)


def write_template(strings: dict[str, list[str]]) -> None:
	header = {
		"comments": [
			"# Translation template for navSounds.",
			"# Generated by tools/update_catalog.py; do not edit by hand.",
		],
		"msgstr": (
			"Project-Id-Version: navSounds\n"
			"MIME-Version: 1.0\n"
			"Content-Type: text/plain; charset=UTF-8\n"
			"Content-Transfer-Encoding: 8bit\n"
		),
	}
	entries = [
		{"comments": [f"#: {reference}" for reference in strings[msgid]], "msgid": msgid, "msgstr": ""}
		for msgid in sorted(strings, key=str.lower)
	]
	write_po(TEMPLATE, header, entries)


def update_locale(language: str, strings: dict[str, list[str]]) -> tuple[int, int]:
	base = LOCALE / language / "LC_MESSAGES"
	po_path = base / "nvda.po"
	mo_path = base / "nvda.mo"
	if po_path.exists():
		header, entries = parse_po(po_path)
	elif mo_path.exists():
		# A locale that only ever shipped a compiled catalog: give translators a
		# .po they can actually edit.
		metadata, catalog = load_mo(mo_path)
		header = {"comments": [f"# navSounds translations for {language}."], "msgstr": metadata}
		entries = [{"comments": [], "msgid": key, "msgstr": value} for key, value in catalog.items()]
	else:
		return 0, 0
	live = [entry for entry in entries if entry["msgid"] in strings]
	removed = len(entries) - len(live)
	for entry in live:
		entry["comments"] = [f"#: {reference}" for reference in strings[entry["msgid"]]]
	live.sort(key=lambda entry: entry["msgid"].lower())
	write_po(po_path, header, live)
	write_mo(mo_path, header["msgstr"], {entry["msgid"]: entry["msgstr"] for entry in live if entry["msgstr"]})
	return len(live), removed


def main() -> int:
	strings = collect_strings()
	if not strings:
		print("No translatable strings found.", file=sys.stderr)
		return 1
	write_template(strings)
	print(f"messages.pot: {len(strings)} strings")
	for directory in sorted(LOCALE.iterdir()):
		if not directory.is_dir():
			continue
		kept, removed = update_locale(directory.name, strings)
		if not kept and not removed:
			continue
		translated = sum(1 for entry in parse_po(directory / "LC_MESSAGES" / "nvda.po")[1] if entry["msgstr"])
		print(f"{directory.name}: {translated}/{len(strings)} translated, {removed} stale entries removed")
	return 0


if __name__ == "__main__":
	sys.exit(main())
