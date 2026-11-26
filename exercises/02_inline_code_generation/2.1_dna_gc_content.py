# In this exercise, we will use copilot to write a function that calculates the GC content
# of a DNA sequence. The GC content is the percentage of nucleotides in a DNA sequence that
# are either guanine (G) or cytosine (C).

# A) 
# irst, start typing "def gc_content(dna_sequence):" and let copilot suggest the rest of
# the function. Click Tab to accept the suggestion.



# B)
# Now generate a new function "def gc_content_v2(dna_sequence):" that does the same.
# Is the code the same as the one generated in the previous step? If not, what are the
# differences? Is it better or just different?



# C)
# Now do the same, but with the inline chat editor. Press Ctrl+I to open the inline chat
# editor, and type "Calculate the GC content of a DNA sequence." in the chat. Then, click
# 'Send' to let copilot suggest the function. Choose keep if you like the suggestion, or edit it if you want to make changes.
# You can also ask copilot to explain the code or suggest improvements. 




# Note: the code might be similar for small and generic functions, but for longer and more complex
# functions, you might get more diverse suggestions.

# D.
# Finally, test the functions with a sample DNA sequence. (Add comment lines to hint Copilot to write
# the test code, e.g., "Test the gc_content function with a sample DNA sequence.")





# E.
# Optional 1: improve the function to handle edge cases, such as an empty string or a string with
# invalid characters.

# Examples and assertions for cases handled by the functions:
# Empty input returns 0.0; uppercase, lowercase, and mixed-case sequences are accepted.


# The validating version raises an error for characters outside A, C, G, and T.
try:



# Optional 2: expand the pipeline with new functions that:
# - Transcribe DNA to RNA (replace T with U)
# - Give the reverse complement of a DNA sequence (replace A<->T, C<->G)


