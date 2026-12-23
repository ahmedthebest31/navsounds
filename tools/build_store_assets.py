#!/usr/bin/env python3
"""Rebuilds the store's downloads and previews from the packs the add-on ships.

The store used to be maintained by hand, and it drifted: the typewriter zip was
still the version from before the packs were re-encoded in April 2026, so the
store handed out sounds the add-on no longer had. Everything here is generated
from `navsounds/globalPlugin*/NavigationSounds/effects` instead, so the store
cannot disagree with the add-on unless nobody runs this.

For each pack it writes:

- `store/packs/<slug>/<slug>.zip`, the pack's wav files at the top level of the
  archive, with provenance metadata stripped, and a fixed timestamp so the same
  input always produces the same archive;
- `store/packs/<slug>/sample.wav`, a preview made only of the pack's own audio:
  the sounds one after another with a short silence between them, repeated if
  the pack is very short, at the pack's own sample rate, mono upmixed to stereo
  by copying the channel. Nothing is resampled, so every frame of the preview
  comes from the pack.

It then writes the download size into the page, into the span that carries
`data-for="<archive path>"`.

    python3 tools/build_store_assets.py
"""

import io
import os
import struct
import sys
import wave
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import strip_wav_metadata  # noqa: E402

STORE = os.path.join(REPO_ROOT, "store")
PAGE = os.path.join(STORE, "index.html")
EFFECTS = os.path.join(REPO_ROOT, "navsounds", "globalPlugins", "NavigationSounds", "effects")

#: slug -> the pack in the add-on it is built from.
PACKS = {
	"voiceover": os.path.join(EFFECTS, "navsounds", "voiceover"),
	"classic-typewriter": os.path.join(EFFECTS, "typingsound", "Classic Typewriter"),
}

#: Seconds of silence between two sounds in a preview.
GAP_SECONDS = 0.25
#: A preview shorter than this is repeated until it is at least this long.
MIN_PREVIEW_SECONDS = 6.0
#: A preview never runs longer than this; the store's own rule is 30 seconds.
MAX_PREVIEW_SECONDS = 25.0
#: Fixed timestamp for every archive entry, so builds are reproducible.
ZIP_DATE = (1980, 1, 1, 0, 0, 0)


def source_for(slug):
	"""The pack folder a store slug is built from, or None."""
	return PACKS.get(slug)


def pack_files(source):
	"""[(file name, stripped wav bytes)] for one pack, in a stable order."""
	files = []
	for name in sorted(os.listdir(source)):
		if not name.lower().endswith(".wav"):
			continue
		with open(os.path.join(source, name), "rb") as handle:
			data, _removed = strip_wav_metadata.strip_bytes(handle.read())
		files.append((name, data))
	return files


def zip_entries(source):
	"""The entries a store archive must have: the pack's files, at the top."""
	return pack_files(source)


def build_zip(source):
	"""The archive bytes for one pack."""
	buffer = io.BytesIO()
	with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
		for name, data in zip_entries(source):
			info = zipfile.ZipInfo(name, date_time=ZIP_DATE)
			info.compress_type = zipfile.ZIP_DEFLATED
			info.external_attr = 0o644 << 16
			archive.writestr(info, data)
	return buffer.getvalue()


def _read(path):
	with wave.open(path, "rb") as handle:
		return (
			handle.getnchannels(),
			handle.getsampwidth(),
			handle.getframerate(),
			handle.readframes(handle.getnframes()),
		)


def _to_stereo(channels, data):
	"""Mono becomes stereo by copying the channel; nothing is resampled."""
	if channels == 2:
		return data
	if channels != 1:
		raise ValueError(f"unsupported channel count {channels}")
	frames = len(data) // 2
	samples = struct.unpack(f"<{frames}h", data[: frames * 2])
	out = bytearray()
	for sample in samples:
		out += struct.pack("<hh", sample, sample)
	return bytes(out)


def sample_bytes(source):
	"""A preview wav made only of the pack's own audio."""
	sounds = []
	rate = None
	width = None
	for name, _data in zip_entries(source):
		channels, sampwidth, samplerate, frames = _read(os.path.join(source, name))
		if width is None:
			rate, width = samplerate, sampwidth
		if samplerate != rate or sampwidth != width:
			raise ValueError(f"{name} is not in the same format as the rest")
		sounds.append(_to_stereo(channels, frames))
	if not sounds:
		raise ValueError("the pack has no sounds")

	gap = b"\x00" * int(rate * GAP_SECONDS) * 2 * width
	cycle = b"".join(sound + gap for sound in sounds)
	cycle_seconds = len(cycle) / (2.0 * width * rate)

	body = b""
	while True:
		body += cycle
		seconds = len(body) / (2.0 * width * rate)
		if seconds >= MIN_PREVIEW_SECONDS:
			break
		if seconds + cycle_seconds > MAX_PREVIEW_SECONDS:
			break
	if len(body) / (2.0 * width * rate) > MAX_PREVIEW_SECONDS:
		keep = int(MAX_PREVIEW_SECONDS * rate) * 2 * width
		body = body[:keep]

	buffer = io.BytesIO()
	with wave.open(buffer, "wb") as handle:
		handle.setnchannels(2)
		handle.setsampwidth(width)
		handle.setframerate(rate)
		handle.writeframes(body)
	return buffer.getvalue()


def human_size(count):
	"""A size the page can show: 200 KB, 1.2 MB."""
	if count < 1024:
		return f"{count} bytes"
	if count < 1024 * 1024:
		return f"{round(count / 1024.0)} KB"
	return f"{count / (1024.0 * 1024.0):.1f} MB"


def build(slug):
	"""Writes the archive and the preview for one pack. Returns their sizes."""
	source = source_for(slug)
	if source is None or not os.path.isdir(source):
		raise ValueError(f"no pack in the add-on for {slug!r}")
	folder = os.path.join(STORE, "packs", slug)
	os.makedirs(folder, exist_ok=True)
	archive_path = os.path.join(folder, slug + ".zip")
	sample_path = os.path.join(folder, "sample.wav")
	archive_bytes = build_zip(source)
	with open(archive_path, "wb") as handle:
		handle.write(archive_bytes)
	with open(sample_path, "wb") as handle:
		handle.write(sample_bytes(source))
	return os.path.getsize(archive_path), os.path.getsize(sample_path)


def update_page(sizes):
	"""Writes each archive's size into the span that names it."""
	with open(PAGE, encoding="utf-8") as handle:
		source = handle.read()
	for slug, (archive_size, _sample_size) in sorted(sizes.items()):
		marker = f'data-for="packs/{slug}/{slug}.zip"'
		index = source.find(marker)
		if index < 0:
			raise ValueError(f"the page has no size span for {slug}")
		start = source.index(">", index) + 1
		end = source.index("</span>", start)
		source = source[:start] + human_size(archive_size) + source[end:]
	with open(PAGE, "w", encoding="utf-8") as handle:
		handle.write(source)


def main():
	sizes = {}
	for slug in sorted(PACKS):
		archive_size, sample_size = build(slug)
		sizes[slug] = (archive_size, sample_size)
		print(f"{slug}: archive {human_size(archive_size)}, preview {human_size(sample_size)}")
	update_page(sizes)
	print("the page now shows those sizes")
	return 0


if __name__ == "__main__":
	sys.exit(main())
