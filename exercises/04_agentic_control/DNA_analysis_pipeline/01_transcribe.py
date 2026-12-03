import argparse


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcribe DNA to RNA.")
    parser.add_argument("dna", help="DNA sequence to transcribe")
    args = parser.parse_args()
    print(args.dna.replace("T", "U"))