import sys

def analyze(protein):
    hydrophobic = ['M', 'A', 'V', 'L', 'I', 'P', 'F', 'W']
    count = 0
    for aa in protein:
        if aa in hydrophobic:
            count += 1
    
    print(f"Total amino acids: {len(protein)}")
    print(f"Hydrophobic count: {count}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        analyze(sys.argv[1])