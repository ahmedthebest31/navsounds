#!/usr/bin/env python3
"""Removes provenance metadata from the bundled wav files, without the audio.

A wav file is a RIFF container: a header, then a chain of chunks. `fmt `
describes the audio and `data` holds it; any other chunk carries whatever the
tool that wrote the file wanted to record, which for the packs here means an
author, a title, the encoder that produced the file, a date, or the name of a
site it passed through.

Those chunks are dropped and everything else is kept byte for byte, so the
frames a player reads are exactly the same. A file that is not RIFF/WAVE, or
whose chunk chain does not add up, is left exactly as it is rather than risked.

Usage:

    python3 tools/strip_wav_metadata.py check navsounds   # report, change nothing
    python3 tools/strip_wav_metadata.py strip navsounds   # rewrite the files

`check` exits 1 when it finds metadata, so it can be used as a guard.
"""

import os
import struct
import sys

RIFF = b"RIFF"
WAVE = b"WAVE"
INFO = b"INFO"

METADATA_CHUNKS = frozenset(
	(
		b"LIST",  # INFO lists: IART, INAM, IPRD, IGNR, ITCH, ICRD, ISFT, ...
		b"id3 ",
		b"ID3 ",
		b"bext",  # broadcast wave description, names the recorder
		b"iXML",
		b"XMP ",
	)
)


def chunks(data):
	"""Returns [(chunk_id, payload, whole_chunk_bytes)] or None if malformed."""
	if len(data) < 12 or data[0:4] != RIFF or data[8:12] != WAVE:
		return None
	found = []
	offset = 12
	total = len(data)
	while offset + 8 <= total:
		chunk_id = data[offset : offset + 4]
		size = struct.unpack("<I", data[offset + 4 : offset + 8])[0]
		start = offset + 8
		end = start + size
		if end > total:
			return None
		padded_end = end + (size & 1)
		if padded_end > total:
			padded_end = end
		found.append((chunk_id, data[start:end], data[offset:padded_end]))
		offset = padded_end
	return found


def metadata_in(data):
	"""Names of the metadata chunks a file carries."""
	parsed = chunks(data)
	if parsed is None:
		return []
	found = []
	for chunk_id, payload, _whole in parsed:
		if chunk_id not in METADATA_CHUNKS:
			continue
		if chunk_id == b"LIST" and payload[0:4] != INFO:
			continue
		found.append(chunk_id.decode("latin1").strip())
	return found


def strip_bytes(data):
	"""Returns (new_bytes, removed_chunk_names). The audio is preserved."""
	parsed = chunks(data)
	if parsed is None:
		return data, []
	kept = []
	removed = []
	for chunk_id, payload, whole in parsed:
		if chunk_id in METADATA_CHUNKS:
			if chunk_id == b"LIST" and payload[0:4] != INFO:
				kept.append(whole)
				continue
			removed.append(chunk_id.decode("latin1").strip())
			continue
		kept.append(whole)
	if not removed:
		return data, []
	body = b"".join(kept)
	return RIFF + struct.pack("<I", 4 + len(body)) + WAVE + body, removed


def wav_files(root):
	for base, dirs, names in os.walk(root):
		dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
		for name in sorted(names):
			if name.lower().endswith(".wav"):
				yield os.path.join(base, name)


def check(root):
	tagged = 0
	for path in wav_files(root):
		with open(path, "rb") as handle:
			names = metadata_in(handle.read())
		if names:
			tagged += 1
			print(f"{path}: {', '.join(names)}")
	if tagged:
		print(f"{tagged} file(s) carry metadata")
		return 1
	print("no wav file carries metadata")
	return 0


def strip(root):
	files = 0
	names = []
	for path in wav_files(root):
		with open(path, "rb") as handle:
			data = handle.read()
		stripped, removed = strip_bytes(data)
		if not removed:
			continue
		with open(path, "wb") as handle:
			handle.write(stripped)
		files += 1
		names.extend(removed)
		print(f"{path}: removed {', '.join(removed)}")
	print(f"{files} file(s) changed, {len(names)} chunk(s) removed")
	return 0


def main(argv):
	if len(argv) != 3 or argv[1] not in ("check", "strip"):
		print(__doc__.strip())
		return 2
	action, root = argv[1], argv[2]
	if not os.path.isdir(root):
		print(f"{root} is not a folder")
		return 2
	return check(root) if action == "check" else strip(root)


if __name__ == "__main__":
	sys.exit(main(sys.argv))
