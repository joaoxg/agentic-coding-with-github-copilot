def build_kmer_index(reference, k=15):
    index = {}
    for i in range(len(reference) - k + 1):
        kmer = reference[i:i+k]
        if kmer not in index:
            index[kmer] = []
        index[kmer].append(i)
    return index

def align_read(read_seq, reference, kmer_index, k=15, max_mismatches=1):
    read_kmer = read_seq[:k]
    if read_kmer in kmer_index:
        for pos in kmer_index[read_kmer]:
            reference_segment = reference[pos:pos+len(read_seq)]
            if len(reference_segment) == len(read_seq) and sum(
                read_base != reference_base
                for read_base, reference_base in zip(read_seq, reference_segment)
            ) <= max_mismatches:
                return pos
    return -1
