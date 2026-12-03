"""Transcribe plain sequence files without loading them into memory."""

import argparse
from pathlib import Path
from typing import BinaryIO


CHUNK_SIZE = 64 * 1024


def transcribe(source: BinaryIO, destination: BinaryIO) -> None:
    """Transcribe sequence data from source to destination in bounded chunks.

    Parameters
    ----------
    source : BinaryIO
        Binary stream containing the input sequence.
    destination : BinaryIO
        Binary stream to receive the transcribed sequence.

    Returns
    -------
    None
    """
    while True:
        chunk = source.read(CHUNK_SIZE)
        if not chunk:
            break
        destination.write(chunk.replace(b"T", b"U"))


def main() -> None:
    """Parse command-line arguments and transcribe an input file.

    Returns
    -------
    None
    """
    parser = argparse.ArgumentParser(description="Transcribe DNA to RNA.")
    parser.add_argument("input", type=Path, help="input sequence file")
    parser.add_argument("output", type=Path, help="output sequence file")
    args = parser.parse_args()

    try:
        with args.input.open("rb") as source:
            if args.output.exists() and args.input.samefile(args.output):
                parser.error("input and output must be different files")
            with args.output.open("wb") as destination:
                transcribe(source, destination)
    except OSError as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    main()
