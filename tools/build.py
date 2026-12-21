#!/usr/bin/env python3
"""Build the Super Bombliss DX English patch.

usage: python3 tools/build.py ORIGINAL.gbc ENGLISH.gbc

Writes the patched ROM to ENGLISH.gbc, and the IPS and BPS patches to patch/.
"""

import hashlib
import struct
import sys
import zlib
from pathlib import Path

ORIGINAL_SHA1 = "44070e77eb2b56b67f979e444d404e56b67edbb0"
PATCH_DIR = Path(__file__).resolve().parent.parent / "patch"
PATCH_NAME = "super-bombliss-dx-english"


def encode_font(text: str) -> bytes:
    """Encode ASCII text into Super Bombliss DX's native tile font table."""
    out = bytearray()
    for ch in text:
        if "0" <= ch <= "9":
            out.append(0x04 + ord(ch) - ord("0"))
        elif "A" <= ch <= "Z":
            out.append(0x0E + ord(ch) - ord("A"))
        elif "a" <= ch <= "z":
            out.append(0x28 + ord(ch) - ord("a"))
        elif ch == ".":
            out.append(0x42)
        elif ch == "+":
            out.append(0x43)
        elif ch == "!":
            out.append(0x44)
        elif ch == "?":
            out.append(0x45)
        elif ch == "-":
            out.append(0x46)
        elif ch == '"':
            out.append(0x47)
        elif ch == " ":
            out.append(0x00)
        else:
            raise ValueError(f"Unsupported character in native font: {ch!r}")
    return bytes(out)


# (rom_offset, expected_original_text, replacement_english_text)
# All offsets are in Bank 08's main string table (pointer table at 0x21C03).
TRANSLATIONS = [
    # Debug Mode string (ID 08, 0x21A48): "URA" (裏 = hidden/alternate) -> "ALT"
    (0x21A71, "URA",      "ALT"),

    # Fight Mode enemy/boss names (IDs 12-19, 8-char fixed slots)
    # Mapped 1-to-1 to the official Tetris Blast English boss names:
    (0x21A8E, " UROURO ", " CUBIT  "),  # UROURO  (うろうろ) -> CUBIT
    (0x21A97, "  GABA  ", "DUG GRUB"),  # GABA    (ガバ)     -> DUG GRUB
    (0x21AA0, "  GUU   ", "SQUIDLY "),  # GUU     (グウ)     -> SQUIDLY
    (0x21AA9, "  NORO  ", " CREEPA "),  # NORO    (のろ)     -> CREEPA
    (0x21AB2, "YURALIN ", " GLOOP  "),  # YURALIN (ゆらりん) -> GLOOP
    (0x21ABB, "  KAPO  ", "SNAPTOR "),  # KAPO    (カポ)     -> SNAPTOR
    (0x21AC4, " EMUDY  ", " SHADOW "),
    (0x21ACD, "Mr.Bombl", " B-BOY  "),
]


def fix_gb_checksum(rom: bytearray) -> None:
    """Recalculate and write the 16-bit big-endian Game Boy global checksum."""
    total = (sum(rom) - rom[0x014E] - rom[0x014F]) & 0xFFFF
    rom[0x014E] = (total >> 8) & 0xFF
    rom[0x014F] = total & 0xFF


def build_ips(src: bytes, dst: bytes) -> bytes:
    out = bytearray(b"PATCH")

    i = 0
    n = len(src)
    while i < n:
        if src[i] != dst[i]:
            start = i
            while i < n and (src[i] != dst[i] or (i + 1 < n and src[i + 1] != dst[i + 1])):
                i += 1
                if i - start >= 0xFFFF:
                    break
            chunk = dst[start:i]
            out.extend(start.to_bytes(3, "big"))
            out.extend(len(chunk).to_bytes(2, "big"))
            out.extend(chunk)
        else:
            i += 1
    out.extend(b"EOF")
    return bytes(out)


def _bps_varint(val: int) -> bytes:
    out = bytearray()
    while True:
        x = val & 0x7F
        val >>= 7
        if val == 0:
            out.append(0x80 | x)
            break
        out.append(x)
        val -= 1
    return bytes(out)


def build_bps(src: bytes, dst: bytes) -> bytes:
    """Create a standard BPS patch from src -> dst using SourceRead/TargetRead."""
    out = bytearray(b"BPS1")
    out.extend(_bps_varint(len(src)))
    out.extend(_bps_varint(len(dst)))
    out.extend(_bps_varint(0))

    i = 0
    n = len(src)
    while i < n:
        if src[i] == dst[i]:
            start = i
            while i < n and src[i] == dst[i]:
                i += 1
            length = i - start
            out.extend(_bps_varint(((length - 1) << 2) | 0))
        else:
            start = i
            while i < n and src[i] != dst[i]:
                i += 1
            length = i - start
            out.extend(_bps_varint(((length - 1) << 2) | 1))
            out.extend(dst[start:i])

    out.extend(struct.pack("<I", zlib.crc32(src)))
    out.extend(struct.pack("<I", zlib.crc32(dst)))
    out.extend(struct.pack("<I", zlib.crc32(out)))
    return bytes(out)


def apply_translations(src: bytes) -> bytes:
    rom = bytearray(src)
    for offset, orig_str, new_str in TRANSLATIONS:
        orig_bytes = encode_font(orig_str)
        new_bytes = encode_font(new_str)
        if len(orig_bytes) != len(new_bytes):
            raise ValueError(f"Length mismatch at 0x{offset:05X}: {orig_str!r} vs {new_str!r}")
        actual = bytes(rom[offset : offset + len(orig_bytes)])
        if actual != orig_bytes:
            raise ValueError(
                f"Unexpected bytes at 0x{offset:05X}: expected {orig_bytes.hex()} ({orig_str!r}), "
                f"found {actual.hex()}"
            )
        rom[offset : offset + len(new_bytes)] = new_bytes

    fix_gb_checksum(rom)
    return bytes(rom)


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(f"usage: {sys.argv[0]} ORIGINAL.gbc ENGLISH.gbc")

    patched_path = Path(sys.argv[2])
    src = Path(sys.argv[1]).read_bytes()
    sha = hashlib.sha1(src).hexdigest()
    if sha != ORIGINAL_SHA1:
        sys.exit(f"The ROM's SHA-1 is {sha}, but the patch is made for {ORIGINAL_SHA1}.")

    dst = apply_translations(src)

    PATCH_DIR.mkdir(exist_ok=True)
    ips_path = PATCH_DIR / f"{PATCH_NAME}.ips"
    bps_path = PATCH_DIR / f"{PATCH_NAME}.bps"

    patched_path.write_bytes(dst)
    ips_path.write_bytes(build_ips(src, dst))
    bps_path.write_bytes(build_bps(src, dst))

    print(f"Patched ROM: {patched_path} (SHA-1: {hashlib.sha1(dst).hexdigest()})")
    print(f"IPS patch:   {ips_path} ({ips_path.stat().st_size} bytes)")
    print(f"BPS patch:   {bps_path} ({bps_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
