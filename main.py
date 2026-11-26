#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261125 (b16 dense variant).

The graded image is rendered at build time by gen.py (PIL) and committed
to this repository as entry.png. This program is deliberately tiny and
uses only the Python standard library, because the grader runs it in a
minimal environment with no third-party packages installed: importing
PIL, numpy or anything outside the standard library would fail there
with ModuleNotFoundError before a single byte was written.

What it does, step by step:
  1. Locate entry.png next to this file (the repository root), no matter
     which directory the grader invokes the program from.
  2. Read the output directory from MAKEFUN_OUTPUT_DIR (default "out"),
     create it if needed, and copy entry.png there byte for byte.
  3. Verify the copy: same size, same SHA-256, and a valid PNG header
     (the 8-byte PNG signature). A mismatch aborts with a nonzero exit.

Usage (from any working directory):
    MAKEFUN_OUTPUT_DIR=/output python3 main.py
The output file is always <MAKEFUN_OUTPUT_DIR>/entry.png.
"""
import hashlib
import os
import shutil
import sys

# Name of the image inside this repository, and of the file we produce.
SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"

# First eight bytes of every PNG file (RFC 2083). Checked before copying
# so a corrupt or accidentally replaced source fails loudly instead of
# silently shipping a broken entry to the judge.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Chunk size for the streaming hash: small enough to stay light, large
# enough that hashing a ~1 MiB image is a single quick pass.
HASH_CHUNK = 65536


def repository_root():
    """Absolute path of the directory holding this file (the repo root).

    __file__ may be relative when the grader calls us from elsewhere, so
    resolve it against the current working directory first, then take
    the parent directory. Never trust the cwd to be the repo root.
    """
    here = os.path.abspath(__file__)
    return os.path.dirname(here)


def output_path():
    """Absolute path of the entry file we must produce.

    MAKEFUN_OUTPUT_DIR is set by the grader; when it is absent (local
    runs, smoke tests) fall back to an "out" directory next to the repo
    root instead of writing beside main.py, where the grader is
    read-only and a write would raise PermissionError.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(os.getcwd(), out_dir)
    return os.path.join(out_dir, OUTPUT_NAME)


def sha256_of(path):
    """SHA-256 hex digest of a file, streamed so memory stays flat."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(HASH_CHUNK)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def check_png_signature(path):
    """Return True when the file starts with the PNG signature bytes."""
    with open(path, "rb") as handle:
        head = handle.read(len(PNG_SIGNATURE))
    return head == PNG_SIGNATURE


def copy_entry(source, destination):
    """Copy source to destination and verify the copy byte for byte.

    The destination directory is created first. After shutil.copyfile,
    size and SHA-256 of both files must match exactly; anything else
    means the copy is corrupt and the run must fail, not half-succeed.
    """
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, destination)
    if os.path.getsize(source) != os.path.getsize(destination):
        raise RuntimeError("size mismatch after copy: %s -> %s"
                           % (source, destination))
    if sha256_of(source) != sha256_of(destination):
        raise RuntimeError("SHA-256 mismatch after copy: %s -> %s"
                           % (source, destination))


def main(argv):
    """Copy entry.png to MAKEFUN_OUTPUT_DIR/entry.png and verify it."""
    if len(argv) > 1:
        sys.stderr.write("usage: main.py (no arguments)\n")
        return 2
    source = os.path.join(repository_root(), SOURCE_NAME)
    if not os.path.isfile(source):
        sys.stderr.write("missing source image: %s\n" % source)
        return 1
    if not check_png_signature(source):
        sys.stderr.write("source is not a PNG file: %s\n" % source)
        return 1
    destination = output_path()
    copy_entry(source, destination)
    sys.stdout.write("wrote %s (%d bytes, sha256 %s)\n"
                     % (destination, os.path.getsize(destination),
                        sha256_of(destination)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
