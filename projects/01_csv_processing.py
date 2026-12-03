#!/usr/bin/env python3

import csv
from collections import defaultdict

INPUT_FILE = "data/sample_data_exercise1.csv"
OUTPUT_FILE = "data/sample_means.csv"


def main():
    sample_values = defaultdict(list)

    invalid_rows = 0
    samples_with_invalid_values = set()

    # Read input file
    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)

        for row_number, row in enumerate(reader, start=2):  # header is line 1
            sample_id = row["sample_id"].strip().upper()
            value_str = row["value"].strip()

            # Missing value
            if value_str == "":
                invalid_rows += 1
                samples_with_invalid_values.add(sample_id)
                continue

            # Non-numeric value
            try:
                value = float(value_str)
            except ValueError:
                invalid_rows += 1
                samples_with_invalid_values.add(sample_id)
                continue

            sample_values[sample_id].append(value)

    # Report samples that had no valid numeric values
    all_samples = set(sample_values.keys()) | samples_with_invalid_values

    samples_without_valid_values = sorted(
        sample_id
        for sample_id in all_samples
        if len(sample_values.get(sample_id, [])) == 0
    )

    for sample_id in samples_without_valid_values:
        print(
            f"Warning: sample '{sample_id}' has no valid numeric values and will be excluded."
        )

    # Calculate means
    results = []

    for sample_id in sorted(sample_values):
        values = sample_values[sample_id]

        if not values:
            continue

        mean_value = round(sum(values) / len(values), 2)
        results.append((sample_id, mean_value))

    # Write output file
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.writer(outfile)

        writer.writerow(["sample_id", "mean_value"])

        for sample_id, mean_value in results:
            writer.writerow([sample_id, f"{mean_value:.2f}"])

    # Summary
    print(f"Skipped {invalid_rows} invalid row(s).")
    print(f"Wrote {len(results)} sample mean(s) to '{OUTPUT_FILE}'.")


if __name__ == "__main__":
    main()