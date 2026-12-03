---
name: sequence-analyzer
description: Orchestrates running the bioinformatics pipeline scripts to transcribe, translate, and analyze DNA sequences. Use this when asked to analyze a DNA sequence.
allowed-tools: shell
---

When you are asked to analyze a DNA sequence, you must act autonomously by executing terminal commands to run the bioinformatics pipeline. Perform these steps in order:

1. Read the input sequence from the provided file or context.
2. Run the `01_transcribe.py` script provided in this skill's directory, passing the sequence as an argument.
3. Take the output from step 2, and pass it as an argument to the `02_translate.py` script provided in this skill's directory.
4. Take the output from step 3, and pass it as an argument to the `03_analyze.py` script provided in this skill's directory.

Do not just give the user the code to run it themselves; use your shell execution abilities to run the commands and report the final analysis results.