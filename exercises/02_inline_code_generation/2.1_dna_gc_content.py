# In this exercise, we will use copilot to write a function that calculates the GC content
# of a DNA sequence. The GC content is the percentage of nucleotides in a DNA sequence that
# are either guanine (G) or cytosine (C).

# A) 
# First, start typing "def gc_content(dna_sequence):" and let copilot suggest the rest of
# the function. Click Tab to accept the suggestion.
def gc_content(dna_sequence):
    if not dna_sequence:
        return 0.0
    gc_count = sum(1 for nucleotide in dna_sequence if nucleotide in 'GCgc')
    return (gc_count / len(dna_sequence)) * 100


# B)
# Now generate a new function "def gc_content_v2(dna_sequence):" that does the same.
# Is the code the same as the one generated in the previous step? If not, what are the
# differences? Is it better or just different?
def gc_content_v2(dna_sequence):
    if not dna_sequence:
        return 0.0
    gc_count = sum(1 for nucleotide in dna_sequence if nucleotide.upper() in 'GC')
    return (gc_count / len(dna_sequence)) * 100

# C)
# Now do the same, but with the inline chat editor. Press Ctrl+I to open the inline chat
# editor, and type "Calculate the GC content of a DNA sequence." in the chat. Then, click
# 'Send' to let copilot suggest the function. Choose keep if you like the suggestion, or edit it if you want to make changes.
# You can also ask copilot to explain the code or suggest improvements. 
def gc_content_v3(dna_sequence):
    """Return the percentage of G and C nucleotides in a DNA sequence."""
    sequence = dna_sequence.upper()
    invalid_nucleotides = set(sequence) - set("ACGT")
    if invalid_nucleotides:
        raise ValueError(f"Invalid DNA nucleotide(s): {', '.join(sorted(invalid_nucleotides))}")
    if not sequence:
        return 0.0
    return sum(nucleotide in "GC" for nucleotide in sequence) / len(sequence) * 100



# Note: the code might be similar for small and generic functions, but for longer and more complex
# functions, you might get more diverse suggestions.

# D.
# Finally, test the functions with a sample DNA sequence. (Add comment lines to hint Copilot to write
# the test code, e.g., "Test the gc_content function with a sample DNA sequence.")
sample_sequence = "ATGCGC"
assert gc_content(sample_sequence) == 4 / 6 * 100
assert gc_content_v2(sample_sequence.lower()) == 4 / 6 * 100
assert gc_content_v3(sample_sequence) == 4 / 6 * 100

# E.
# Optional 1: improve the function to handle edge cases, such as an empty string or a string with
# invalid characters.

# Examples and assertions for cases handled by the functions:
# Empty input returns 0.0; uppercase, lowercase, and mixed-case sequences are accepted.


# The validating version raises an error for characters outside A, C, G, and T.
#try:



# Optional 2: expand the pipeline with new functions that:
# - Transcribe DNA to RNA (replace T with U)
# - Give the reverse complement of a DNA sequence (replace A<->T, C<->G)
