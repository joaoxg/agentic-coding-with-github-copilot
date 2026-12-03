import argparse

codon_table = {
    'UUU': 'F', 'UUC': 'F', 'UUA': 'L', 'UUG': 'L',
    'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S',
    'UAU': 'Y', 'UAC': 'Y', 'UAA': '*', 'UAG': '*',
    'UGU': 'C', 'UGC': 'C', 'UGA': '*', 'UGG': 'W',
    'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
    'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
    'CAU': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
    'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
    'AUU': 'I', 'AUC': 'I', 'AUA': 'I', 'AUG': 'M',
    'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
    'AAU': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
    'AGU': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',
    'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V',
    'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
    'GAU': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
    'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',
}


def translate(rna):
    """Translate a complete RNA coding sequence using the standard genetic code.

    Parameters
    ----------
    rna : str
        RNA sequence beginning with AUG and containing an in-frame stop codon.

    Returns
    -------
    str
        Protein sequence ending with a stop marker.

    Raises
    ------
    ValueError
        If the sequence is empty, invalid, incomplete, or lacks a start or stop.
    """
    rna = rna.upper()
    if not rna:
        raise ValueError("RNA sequence must not be empty")
    if set(rna) - set("ACGU"):
        raise ValueError("RNA sequence must contain only A, C, G, and U")
    if len(rna) % 3:
        raise ValueError("RNA sequence length must be divisible by 3")
    if not rna.startswith("AUG"):
        raise ValueError("RNA sequence must start with AUG")

    protein = []
    for i in range(0, len(rna), 3):
        codon = rna[i:i+3]
        amino_acid = codon_table[codon]
        protein.append(amino_acid)
        if amino_acid == '*':
            return "".join(protein)
    raise ValueError("RNA sequence must contain an in-frame stop codon")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Translate an RNA coding sequence.")
    parser.add_argument("rna", help="RNA sequence to translate")
    args = parser.parse_args()
    try:
        print(translate(args.rna))
    except ValueError as exc:
        parser.error(str(exc))