import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.fastq_reader import calculate_average_quality, read_fastq
from scripts.read_aligner import align_read, build_kmer_index
from scripts.variant_caller import call_variants
from scripts.variant_filter_vcf import filter_high_quality_variants, write_vcf


REFERENCE = "ACGTTGCAAGTCGATCGTACGGTACCTAGGCTA"
READ_START = 4
READ_LENGTH = 24
VARIANT_POSITION = 20
MIN_VARIANT_DEPTH = 5


def create_synthetic_fastq() -> str:
    reference_read = REFERENCE[READ_START:READ_START + READ_LENGTH]
    variant_offset = VARIANT_POSITION - READ_START
    alternate_base = "A" if REFERENCE[VARIANT_POSITION] != "A" else "C"
    variant_read = (
        reference_read[:variant_offset]
        + alternate_base
        + reference_read[variant_offset + 1:]
    )

    fastq_lines = []
    sequences = [variant_read] * MIN_VARIANT_DEPTH + [reference_read] * 2
    for read_number, sequence in enumerate(sequences, start=1):
        fastq_lines.extend(
            (f"@read{read_number}", sequence, "+", "I" * len(sequence))
        )
    return "\n".join(fastq_lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the simplified synthetic variant-calling pipeline."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("variants.vcf"),
        help="Path for the output VCF (default: variants.vcf)",
    )
    args = parser.parse_args()

    with TemporaryDirectory() as temporary_directory:
        fastq_path = Path(temporary_directory) / "synthetic_reads.fastq"
        fastq_path.write_text(create_synthetic_fastq(), encoding="utf-8")
        reads = read_fastq(fastq_path)

    average_quality = sum(
        calculate_average_quality(quality) for _, _, quality in reads
    ) / len(reads)

    kmer_index = build_kmer_index(REFERENCE)
    alignments = [
        (sequence, align_read(sequence, REFERENCE, kmer_index))
        for _, sequence, _ in reads
    ]
    variants = call_variants(REFERENCE, alignments)
    filtered_variants = filter_high_quality_variants(
        variants, min_depth=MIN_VARIANT_DEPTH
    )
    write_vcf(filtered_variants, args.output)

    print(f"Processed {len(reads)} reads (average quality: {average_quality:.1f}).")
    print(
        f"Aligned {sum(position != -1 for _, position in alignments)} reads; "
        f"retained {len(filtered_variants)} variant(s)."
    )
    print(f"Wrote VCF to {args.output}.")


if __name__ == "__main__":
    main()
