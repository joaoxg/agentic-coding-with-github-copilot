# Simplified Variant-Calling Pipeline

This exercise contains pieces of an unfinished DNA variant-calling pipeline. It is intended for exploring an unfamiliar codebase with GitHub Copilot: understand what each script does, document and debug the code, then build a small end-to-end workflow from the available functions.

The scripts cover reading FASTQ data, aligning reads to a reference sequence, identifying differences, filtering variant calls, and writing results in VCF format. The `main.py` driver connects these components with synthetic input.

## Scripts

- `fastq_reader.py` reads FASTQ records into `(header, sequence, quality)` tuples. It also provides a helper to calculate average Phred+33 quality, which `main.py` reports for the synthetic reads.
- `read_aligner.py` builds a k-mer index for a reference and aligns a read by checking candidate positions. It permits up to one mismatch after the exact k-mer seed, but does not support insertions or deletions.
- `variant_caller.py` compares successfully aligned reads against the reference and groups differing bases by reference position.
- `variant_filter_vcf.py` filters variant positions by the number of observations and writes the remaining calls to a VCF file.
- `main.py` creates synthetic FASTQ reads and a reference, then runs the complete workflow and writes a VCF.

## Intended workflow

1. Generate and read synthetic FASTQ records with `main.py` and `fastq_reader.py`.
2. Build a reference k-mer index and align each read with `read_aligner.py`.
3. Pass the reference and read alignments to `variant_caller.py`.
4. Filter the calls and write the VCF with `variant_filter_vcf.py`.

Run the workflow from this directory:

```bash
python main.py
```

By default, this writes `variants.vcf` in the current directory. Choose a different path with `python main.py --output path/to/results.vcf`.

## Known limitations

- The filter currently deletes dictionary entries while iterating over the dictionary, which can raise a runtime error.
- Alignment uses an exact k-mer seed, so reads with a variant inside that seed may fail to align. Reads without a suitable candidate are marked with position `-1`.
- The VCF writer uses the fixed chromosome name `chr1` and writes the pipeline's zero-based positions directly, whereas VCF positions are one-based.
- For a position with multiple observed alternate bases, the writer reports only the first observation's alternate base.
